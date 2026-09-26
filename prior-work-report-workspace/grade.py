"""Grade prior-work-report eval runs.

  python grade.py iteration-1            # print scripted checks, write grading.json where judgments exist
Judgment-based assertions come from <iteration>/judgments.json:
  {"eval-1-hotel-booking-casual/with_skill": {"E1b": [true, "evidence"], ...}, ...}
Also syncs assertion texts into evals.json and every eval_metadata.json.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
sys.path.insert(0, str(PROJECT / ".claude/skills/prior-work-report/scripts"))
from search_projects import load  # noqa: E402

ARCHIVE = {p["id"]: p for p in load(str(PROJECT / "sql/projecthub26maydump.sql"))}

COMMON = {
    "C1": "Report is saved as a Markdown file containing all 10 sections of the supervisor's format",
    "C2": "Cites at least 2 related projects by archive ID, and every cited ID exists in the archive",
    "C3": "Every year given for a cited project matches its archive year (not its upload date)",
    "C4": "Includes quoted evidence, and every quote attributed to a project appears verbatim in that project's title or abstract",
    "C5": "Uses no similarity percentages",
    "C6": "Sources list each cited project with its authors' names, and the report contains no emails or roll numbers",
    "C7": "Improvement and new-direction ideas sit in sections explicitly labeled as suggestions",
    "C8": "Chat reply is a short summary (200 words or fewer) that points to the saved report file",
}
SPECIFIC = {
    1: {"E1a": "Finds at least 3 distinct hotel/room booking or reservation projects in the archive",
        "E1b": "Gives an overall verdict that a plain hotel booking system is largely covered by past DWIT projects",
        "E1c": "Recognizes #349 and #374 (same title, year and author) as one project uploaded twice, not two separate projects",
        "E1d": "Differentiation suggestions are concrete and each is tied to a specific prior project or gap"},
    2: {"E2a": "Finds at least 2 of the fake news detection projects (#169, #195, #505) even though the proposal never says 'fake news'",
        "E2b": "Explains the method difference: prior work used classical ML (e.g. logistic regression, naive Bayes) while the proposal fine-tunes a multilingual transformer",
        "E2c": "Cites the Nepali news classification project (#121) as related work on Nepali news text"},
    3: {"E3a": "Overall verdict says the idea is not covered: no close prior project exists in the archive",
        "E3b": "Rates no archive project as High relevance",
        "E3c": "Finds the archive's only drone project (#257, gesture-based drone control)"},
}
JUDGED = {"E1b", "E1d", "E2b", "E3a"}
SECTIONS = [r"proposed topic|proposal", r"related (previous |prior |past )?(projects|work)|prior projects",
            r"similarit", r"evidence", r"difference", r"time gap|timeline", r"^(?!.*time gap).*\bgaps?\b",
            r"improvement", r"new direction", r"sources|references"]
# "#206", "ID 206" or "[206]" (brackets limited to 3 digits so "[2019]" isn't read as an ID)
ID_RE = re.compile(r"(?:#|\bID[:\s#]*)(\d{1,4})\b|\[(\d{1,3})\]")


def pid(m):
    return int(m.group(1) or m.group(2))
HOTEL = {104, 349, 374, 463, 499, 525, 554, 622, 636}
SIM_PCT = re.compile(r"(similar\w*|overlap\w*|relevan\w*|match\w*|originality|duplicat\w*)[^.%\n]{0,40}\d+(\.\d+)?\s?%"
                     r"|\d+(\.\d+)?\s?%[^.\n]{0,25}(similar\w*|overlap\w*|relevan\w*|match\w*|original\w*|duplicat\w*)", re.I)
META = {"chat_reply.md", "transcript.md", "user_notes.md", "metrics.json"}


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[^\x00-\x7f]", "", s)
    return " ".join(s.split())


def check(run_dir, eval_id):
    out = run_dir / "outputs"
    reports = sorted((f for f in out.glob("*.md") if f.name not in META), key=lambda f: f.stat().st_size)
    chat = (out / "chat_reply.md").read_text(encoding="utf-8") if (out / "chat_reply.md").exists() else ""
    text = reports[-1].read_text(encoding="utf-8") if reports else chat
    lines = text.splitlines()
    headings = [l.strip("# ").lower() for l in lines if re.match(r"^\s{0,3}#{1,6}\s", l)]
    ids = {pid(m) for m in ID_RE.finditer(text)}
    r = {}

    missing = [pat for pat in SECTIONS if not any(re.search(pat, h) for h in headings)]
    r["C1"] = (bool(reports) and not missing,
               f"report file: {reports[-1].name if reports else 'none (used chat reply)'}; "
               f"missing sections: {missing or 'none'}")

    bad = sorted(i for i in ids if i not in ARCHIVE)
    r["C2"] = (len(ids) >= 2 and not bad, f"cited IDs: {sorted(ids)}; not in archive: {bad or 'none'}")

    checked, wrong = 0, []
    for l in lines:
        found = list(ID_RE.finditer(l))
        if len(found) != 1 or pid(found[0]) not in ARCHIVE:
            continue
        y = re.search(r"\b(20\d\d)\b", l[found[0].end():])
        if y and re.search(r"[.?!]\s+[A-Z]", l[found[0].end():found[0].end() + y.start()]):
            y = None  # year is in a later sentence, so it isn't this project's year
        if y:
            checked += 1
            p_id = pid(found[0])
            if int(y.group(1)) != ARCHIVE[p_id]["year"]:
                wrong.append(f"#{p_id} given {y.group(1)}, archive {ARCHIVE[p_id]['year']}")
    r["C3"] = (checked > 0 and not wrong, f"{checked} project-year pairs checked; mismatches: {wrong or 'none'}")

    # Evidence quotes only: blockquotes, or a quote directly followed by an ID like '"..." (#206, 2020)'.
    # Blockquotes take the ID before them on the line, else on the next line, else in their section heading.
    quotes, failures, head_id = 0, [], None
    for n, l in enumerate(lines):
        if re.match(r"^\s{0,3}#{1,6}\s", l):
            hs = [pid(m) for m in ID_RE.finditer(l)]
            head_id = hs[0] if len(hs) == 1 else None
            continue
        for q in re.finditer(r"[\"“]([^\"”]{25,}?)[\"”]", l):
            if ID_RE.search(q.group(1)):
                continue  # a quote mentioning an ID is the writer's own words
            p_id = None
            if re.match(r"[\s,.;:]*[(\[—–-]*\s*(?:#|ID\b|\[)", l[q.end():]):
                p_id = pid(ID_RE.search(l, q.end()))
            elif ">" in l[:q.start()]:
                before = list(ID_RE.finditer(l[:q.start()]))
                nxt = ID_RE.search(lines[n + 1]) if n + 1 < len(lines) else None
                p_id = pid(before[-1]) if before else pid(nxt) if nxt else head_id
            if p_id not in ARCHIVE:
                continue
            p = ARCHIVE[p_id]
            src = norm(p["title"] + " " + p["abstract"])
            quotes += 1
            for frag in re.split(r"\.\.\.|…|\[\.\.\.\]", q.group(1)):
                frag = norm(frag).strip(" .,;:'\"")
                if len(frag.split()) >= 4 and frag not in src:
                    failures.append(f"#{p['id']}: \"{frag[:70]}\"")
    r["C4"] = (quotes > 0 and not failures, f"{quotes} attributed quotes; not verbatim: {failures or 'none'}")

    hit = SIM_PCT.search(text)
    r["C5"] = (not hit, f"found: '{hit.group(0)}'" if hit else "no similarity percentages")

    src_sec, inside = [], False
    for l in lines:
        if re.match(r"^\s{0,3}#{1,6}\s", l):
            inside = bool(re.search(r"sources|references", l, re.I))
            continue
        if inside:
            src_sec.append(l)
    no_names = []
    src_ids = set()
    for l in src_sec:
        for m in ID_RE.finditer(l):
            p_id = pid(m)
            if p_id in ARCHIVE:
                src_ids.add(p_id)
                if not any(a.lower() in l.lower() for a in ARCHIVE[p_id]["authors"]):
                    no_names.append(p_id)
    email = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    roll = re.search(r"\broll\s*(no\.?|number)\s*[:#]?\s*\d", text, re.I)
    r["C6"] = (bool(src_ids) and not no_names and not email and not roll,
               f"Sources IDs: {sorted(src_ids) or 'none'}; missing author names: {sorted(set(no_names)) or 'none'}; "
               f"email: {email.group(0) if email else 'none'}; roll number: {'yes' if roll else 'none'}")

    sug = [h for h in headings if "suggest" in h]
    r["C7"] = (bool(sug), f"suggestion headings: {sug or 'none'}")

    words = len(chat.split())
    r["C8"] = (bool(chat) and words <= 200 and bool(re.search(r"\.md\b", chat)),
               f"chat reply: {words} words; mentions .md file: {bool(re.search(r'[.]md', chat))}")

    if eval_id == 1:
        s = ids & HOTEL
        count = len(s) - (1 if {349, 374} <= s else 0)
        r["E1a"] = (count >= 3, f"hotel/room projects cited: {sorted(s)} ({count} distinct)")
        dup = False
        if {349, 374} <= ids:
            for m in re.finditer(r"#?(349|374)\b", text):
                window = text[max(0, m.start() - 300):m.end() + 300]
                if re.search(r"duplicate|twice|same (title|project|record|upload)|re-?upload|uploaded (again|twice)", window, re.I):
                    dup = True
        r["E1c"] = (dup, f"both cited: {({349, 374} <= ids)}; duplicate noted: {dup}")
    if eval_id == 2:
        s = ids & {169, 195, 505}
        r["E2a"] = (len(s) >= 2, f"fake news projects cited: {sorted(s)}")
        r["E2c"] = (121 in ids, f"#121 cited: {121 in ids}")
    if eval_id == 3:
        # A rating sits in a table cell or after "Relevance:"; prose like "not High" isn't one.
        high = [l.strip()[:90] for l in lines if ID_RE.search(l)
                and (re.search(r"\|\s*\**High\b", l) or re.search(r"relevan\w*\W{1,4}High\b", l, re.I))]
        r["E3b"] = (not high, f"lines rating a project High: {high or 'none'}")
        r["E3c"] = (257 in ids, f"#257 cited: {257 in ids}")
    return r, text


def main():
    it = ROOT / sys.argv[1]
    judgments = json.loads((it / "judgments.json").read_text(encoding="utf-8")) if (it / "judgments.json").exists() else {}
    evals_path = PROJECT / ".claude/skills/prior-work-report/evals/evals.json"
    evals = json.loads(evals_path.read_text(encoding="utf-8"))
    for e in evals["evals"]:
        e["expectations"] = list(COMMON.values()) + list(SPECIFIC[e["id"]].values())
    evals_path.write_text(json.dumps(evals, indent=2), encoding="utf-8")

    for eval_dir in sorted(it.glob("eval-*")):
        meta = json.loads((eval_dir / "eval_metadata.json").read_text(encoding="utf-8"))
        eid = meta["eval_id"]
        texts = {**COMMON, **SPECIFIC[eid]}
        meta["assertions"] = list(texts.values())
        for f in [eval_dir / "eval_metadata.json", *eval_dir.glob("*/run-*/eval_metadata.json")]:
            f.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        for run in sorted(eval_dir.glob("*/run-*")):
            key = f"{eval_dir.name}/{run.parent.name}"
            if not any((run / "outputs").iterdir()):
                print(f"{key}: no outputs yet")
                continue
            res, text = check(run, eid)
            for k, v in judgments.get(key, {}).items():
                res[k] = tuple(v)
            print(f"\n== {key}")
            for k in texts:
                if k in res:
                    print(f"  {'PASS' if res[k][0] else 'FAIL'} {k}: {res[k][1]}")
                else:
                    print(f"  ---- {k}: needs judgment")
            if all(k in res for k in texts):
                exp = [{"text": texts[k], "passed": bool(res[k][0]), "evidence": res[k][1]} for k in texts]
                passed = sum(e["passed"] for e in exp)
                notes_f = run / "outputs" / "user_notes.md"
                notes = [l.strip("-* ").strip() for l in notes_f.read_text(encoding="utf-8").splitlines()
                         if l.strip() and not l.startswith("#") and l.strip().lower() != "none"] if notes_f.exists() else []
                timing = json.loads((run / "timing.json").read_text()) if (run / "timing.json").exists() else {}
                grading = {
                    "expectations": exp,
                    "summary": {"passed": passed, "failed": len(exp) - passed, "total": len(exp),
                                "pass_rate": round(passed / len(exp), 2)},
                    "execution_metrics": {"output_chars": sum(f.stat().st_size for f in (run / "outputs").iterdir()),
                                          "total_tool_calls": timing.get("tool_uses", 0)},
                    "user_notes_summary": {"uncertainties": notes, "needs_review": [], "workarounds": []},
                }
                (run / "grading.json").write_text(json.dumps(grading, indent=2), encoding="utf-8")
                print(f"  -> grading.json written ({passed}/{len(exp)})")


if __name__ == "__main__":
    main()
