"""No db, index or LLM needed: chunking, grouping, filters, prompt and the check/repair loop. Prints ok."""
from app import retrieve
from app.generate import context, generate, system_prompt
from app.ingest import chunks

P = dict(duplicates=[], semester="7", stream="BSc.CSIT", type="Final Project", year=2020, authors=["Bandana Aryal"],
         tags=["fake news detection"])
A = {**P, "id": 195, "canonical_id": 195, "title": "FAKE NEWS DETECTION USING SUPERVISED LEARNING",
     "abstract": "This web application detects the fake news present on an online medium. " * 40}
B = {**P, "id": 700, "canonical_id": 195, "title": A["title"], "abstract": A["abstract"]}  # duplicate upload
C = {**P, "id": 12, "canonical_id": 12, "title": "HOTEL BOOKING", "abstract": "", "tags": []}

# chunks: long abstracts split with overlap, duplicates skipped, title-only projects still indexed
recs = chunks([A, B, C])
ids = [r["_id"] for r in recs]
assert all(i.startswith(("p195#", "p12#")) for i in ids) and len(ids) == len(set(ids))
assert sum(i.startswith("p195#") for i in ids) > 1
assert all(len(r["chunk_text"]) <= 1200 + len(A["title"]) + 40 for r in recs)
assert all(r["chunk_text"].startswith(A["title"]) for r in recs if r["project_id"] == 195)
(c,) = [r for r in recs if r["project_id"] == 12]
assert c["title_only"] and c["chunk_text"] == "HOTEL BOOKING"
assert all(v is not None for r in recs for v in r.values())  # Pinecone rejects null metadata

# group: best chunk decides project order, k caps the list
hits = [{"fields": {"project_id": x}} for x in (195.0, 12.0, 195.0, 7.0)]
assert retrieve.group(hits, 10) == [195.0, 12.0, 7.0] and retrieve.group(hits, 1) == [195.0]

# filters: substring match against known values
retrieve.projects = lambda: [A, C, {**C, "type": "Project I", "stream": "BCA"}]
assert retrieve.pinecone_filter() is None
assert retrieve.pinecone_filter(year_from=2019) == {"year": {"$gte": 2019}}
assert retrieve.pinecone_filter(type="final", stream="bca") == {"type": {"$in": ["Final Project"]},
                                                                  "stream": {"$in": ["BCA"]}}

# prompt: the skill's 10-section format and grounding rules, without the file-saving instructions
sp = system_prompt()
for s in ("## 1. Proposed topic", "## 7. Potential gaps", "## 10. Sources", "No similarity percentages",
          "Cite only projects you retrieved"):
    assert s in sp, s
assert "reports/<YYYY-MM-DD>" not in sp and "check_report.py" not in sp
ctx = context("fake news", [A, C], "581 archived projects")
assert "#195 | 2020 |" in ctx and "(none, title only)" in ctx and "Bandana Aryal" in ctx


# generate: a report the checker rejects gets exactly one repair turn
class Fake:
    def __init__(self, *replies):
        self.replies, self.calls = list(replies), []

    def invoke(self, msgs):
        self.calls.append(msgs)
        return type("Msg", (), {"content": self.replies.pop(0)})()


GOOD = open(__file__.replace("test_rag.py", "good_report.md"), encoding="utf-8").read()
archive = {195: A, 12: C}
bad = GOOD.replace("#195", "#999", 1)
llm = Fake(bad, GOOD)
out = generate("fake news", [A], "ollama", llm=llm, archive=archive)
assert out == {"report_md": GOOD.strip(), "check": []}, out["check"]
assert len(llm.calls) == 2 and "#999 is not in the archive" in llm.calls[1][-1].content
assert isinstance(Fake(GOOD).invoke([]).content, str)

llm = Fake(bad, bad)
assert generate("x", [A], "ollama", llm=llm, archive=archive)["check"] == ["#999 is not in the archive"]

llm = Fake([{"type": "thinking", "thinking": ""}, {"type": "text", "text": GOOD}])  # Claude block content
out = generate("x", [A], "claude", llm=llm, archive=archive)
assert out["check"] == [] and llm.calls[0][0].content[0]["cache_control"] == {"type": "ephemeral"}

llm = Fake("```markdown\n" + GOOD + "\n```")  # fenced output from a small local model
assert generate("x", [A], "ollama", llm=llm, archive=archive) == {"report_md": GOOD.strip(), "check": []}
print("ok")
