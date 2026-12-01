"""No db, index or LLM needed: chunking, grouping, filters, prompt, report normalizing and the check/repair loop.
Prints ok."""
from app import retrieve
from app.archive import check
from app.generate import context, generate, headings, normalize, system_prompt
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
          "Cite only projects you retrieved", "Do not write section 10"):
    assert s in sp, s
assert "reports/<YYYY-MM-DD>" not in sp and "check_report.py" not in sp
assert list(headings()) == list(range(1, 11)) and headings()[9] == "Possible new directions (suggestions)"
ctx = context("fake news", [A, C], "581 archived projects")
assert "#195 | 2020 |" in ctx and "(none, title only)" in ctx and "Bandana Aryal" in ctx


class Fake:
    def __init__(self, *replies):
        self.replies, self.calls = list(replies), []

    def invoke(self, msgs):
        self.calls.append(msgs)
        return type("Msg", (), {"content": self.replies.pop(0)})()


GOOD = open(__file__.replace("test_rag.py", "good_report.md"), encoding="utf-8").read()
archive = {195: A, 12: C, 700: B}
S = "581 archived projects"
EXPECTED = normalize(GOOD, "fake news", [A], S, archive)
assert ("## 10. Sources\n- #195: FAKE NEWS DETECTION USING SUPERVISED LEARNING (2020, Final Project), "
        "by Bandana Aryal") in EXPECTED
assert check(archive, EXPECTED) == [] and EXPECTED.count("## 10.") == 1


def run(*replies, model="ollama", repair: "bool | None" = True):
    llm = Fake(*replies)
    return generate("fake news", [A], model, S, llm=llm, archive=archive, repair=repair), llm


# normalize: renamed/unnumbered headings fixed, a missing section marked (not invented), model's Sources replaced
messy = (GOOD.replace("## 9. Possible new directions (suggestions)", "## 9. Suggestions")
         .replace("## 4. Evidence", "### Evidence")
         .replace("## 6. Time gap\nSix years have passed (general context, not archive evidence).\n", "")
         .replace("by Bandana Aryal", "by Someone Else").replace("(2020, Final Project)", "(2019, Final Project)"))
fixed = normalize(messy, "fake news", [A], S, archive)
assert "## 9. Possible new directions (suggestions)" in fixed and "## 4. Evidence" in fixed
assert "## 6. Time gap\n_The model did not write this section._" in fixed
skipped = normalize(GOOD.replace("## 1. Proposed topic\nA web tool that flags fake news articles.\n", ""),
                    "Detect  fake news\nin Nepali", [A], S, archive)
assert "## 1. Proposed topic\nAs submitted: Detect fake news in Nepali" in skipped
assert "Someone Else" not in fixed and "by Bandana Aryal" in fixed
assert [h for h in fixed.splitlines() if h.startswith("## ")] == [f"## {n}. {t}" for n, t in headings().items()]
# bold headings count; a restated topic with no heading stays section 1 instead of being dropped
bold = GOOD.replace("## 1. Proposed topic\n", "").replace("## 5. Differences", "**5. Differences**")
fixed = normalize(bold, "fake news", [A], S, archive)
assert "## 1. Proposed topic\nA web tool that flags fake news articles." in fixed
assert "## 5. Differences\nThe abstract does not name its dataset." in fixed and "**5." not in fixed
# the related-projects table takes project, year and type from the archive
wrong = GOOD.replace("| #195 FAKE NEWS DETECTION USING SUPERVISED LEARNING | 2020 | Final Project |", "| #195 | 2019 | Final Year Project |")
fixed = normalize(wrong, "fake news", [A], S, archive)
assert "| #195 FAKE NEWS DETECTION USING SUPERVISED LEARNING | 2020 | Final Project | High | Same problem |" in fixed
assert "Final Year Project" not in fixed and check(archive, fixed) == []
dup = normalize(GOOD, "x", [{**A, "duplicates": [700]}], S, archive)
assert "- #700: duplicate upload of #195, by Bandana Aryal" in dup

# generate: a report the checker rejects gets exactly one repair turn
bad = GOOD.replace("#195", "#999", 1)
out, llm = run(bad, GOOD)
assert out == {"report_md": EXPECTED, "check": []}, out["check"]
assert len(llm.calls) == 2 and "#999 is not in the archive" in llm.calls[1][-1].content
out, _ = run(bad, bad)
assert out["check"] == ["#999 is cited but was not among the retrieved projects", "#999 is not in the archive"]
out, llm = run(GOOD.replace("#195", "#12", 1), GOOD)  # a real archive id, but not one that was retrieved
assert out["check"] == [] and "#12 is cited but was not among the retrieved projects" in llm.calls[1][-1].content

out, llm = run([{"type": "thinking", "thinking": ""}, {"type": "text", "text": GOOD}], model="claude")
assert out["check"] == [] and llm.calls[0][0].content[0]["cache_control"] == {"type": "ephemeral"}

# the local model gets no repair turn by default: problems are reported, not retried
out, llm = run(bad, GOOD, repair=None)
assert len(llm.calls) == 1 and "#999 is not in the archive" in out["check"]
out, llm = run(bad, GOOD, model="claude", repair=None)
assert len(llm.calls) == 2 and out["check"] == []

out, _ = run("```markdown\n" + GOOD + "\n```")  # fenced output from a small local model
assert out == {"report_md": EXPECTED, "check": []}
print("ok")
