"""Retrieval and generation evaluation. Writes eval/results.md.

  python -m eval.run                 # Precision@K / Recall@K, Pinecone vs BM25 baseline
  python -m eval.run --gen 3         # + reports for the first 3 topics (Ollama; also Claude if ANTHROPIC_API_KEY is set)
  python -m eval.run --gen 3 --faithfulness   # + deepeval Faithfulness, Claude as judge
"""
import argparse
import json
import os
import re
import time

from app.archive import bm25, by_id, projects
from app.generate import context, generate, system_prompt
from app.retrieve import retrieve

HERE = os.path.dirname(__file__)


def canon(ids):
    return list(dict.fromkeys(by_id()[i]["canonical_id"] for i in ids))


def bm25_top(topic, k):
    rows = [p for p in projects() if p["id"] == p["canonical_id"]]
    ranked, _ = bm25(rows, topic)
    return [rows[i]["id"] for i, _ in ranked[:k]]


def prf(got, relevant, k):
    hit = len(set(got[:k]) & relevant)
    return hit / k, hit / len(relevant)


def cited(report):
    return {int(i) for i in re.findall(r"#(\d{1,4})\b", report)}


def faithfulness(topic, rows, report):
    from deepeval.metrics import FaithfulnessMetric
    from deepeval.models import AnthropicModel
    from deepeval.test_case import LLMTestCase
    m = FaithfulnessMetric(model=AnthropicModel(model=os.getenv("JUDGE_MODEL", "claude-sonnet-5")), include_reason=False)
    m.measure(LLMTestCase(input=topic, actual_output=report, retrieval_context=[context(topic, rows, "")]))
    return m.score


def kept_generation(path):
    """The previous run's generation section, so a retrieval-only run doesn't erase slow-to-rebuild results."""
    try:
        old = open(path, encoding="utf-8").read()
    except FileNotFoundError:
        return []
    i = old.find("\n## Generation")
    return ["", "_Generation results below are from an earlier run (this run was retrieval-only)._",
            *old[i:].strip("\n").splitlines()] if i >= 0 else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", type=int, default=0, help="topics to run through both LLMs")
    ap.add_argument("--faithfulness", action="store_true")
    a = ap.parse_args()
    queries = json.load(open(os.path.join(HERE, "queries.json"), encoding="utf-8"))

    out = ["# Evaluation results", "",
           f"{len(queries)} topics; relevance labels are "
           + ("supervisor-confirmed." if all(q.get("confirmed") for q in queries) else
              "**drafts, not yet confirmed by supervisors**."), "",
           "## Retrieval (projects, duplicates folded)", "",
           "| Topic | Pinecone P@5 | P@10 | R@10 | BM25 P@5 | P@10 | R@10 |", "|---|---|---|---|---|---|---|"]
    tot = [0.0] * 6
    for q in queries:
        rel = set(canon(q["relevant"]))
        pc = [p["id"] for p in retrieve(q["topic"], 10)]
        bm = bm25_top(q["topic"], 10)
        row = [*prf(pc, rel, 5)[:1], *prf(pc, rel, 10), *prf(bm, rel, 5)[:1], *prf(bm, rel, 10)]
        tot = [t + r for t, r in zip(tot, row)]
        out.append(f"| {q['key']} | " + " | ".join(f"{r:.2f}" for r in row) + " |")
    out.append("| **mean** | " + " | ".join(f"**{t / len(queries):.2f}**" for t in tot) + " |")

    if a.gen:
        out += ["", "## Generation (same retrieved context for every model)", "",
                "| Topic | Model | Checker problems | Cited ids outside retrieved set | Faithfulness | Seconds |",
                "|---|---|---|---|---|---|"]
        for q in queries[:a.gen]:
            rows = retrieve(q["topic"], 10)
            allowed = {i for p in rows for i in [p["id"], *p["duplicates"]]}
            for model in ["ollama"] + (["claude"] if os.getenv("ANTHROPIC_API_KEY") else []):
                t = time.time()
                try:
                    r = generate(q["topic"], rows, model, "eval")
                except Exception as e:
                    out.append(f"| {q['key']} | {model} | error: {str(e)[:80]} | | | |")
                    continue
                secs = time.time() - t
                stray = sorted(cited(r["report_md"]) - allowed)
                f = f"{faithfulness(q['topic'], rows, r['report_md']):.2f}" if a.faithfulness else "-"
                out.append(f"| {q['key']} | {model} | {len(r['check'])} | {stray or 'none'} | {f} | {secs:.0f} |")
                os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
                open(os.path.join(HERE, "reports", f"{q['key']}-{model}.md"), "w", encoding="utf-8").write(r["report_md"])
        out += ["", f"System prompt: {len(system_prompt())} chars, shared by every model."]
    else:
        out += kept_generation(os.path.join(HERE, "results.md"))

    open(os.path.join(HERE, "results.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
