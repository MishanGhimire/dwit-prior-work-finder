"""Check a prior-work report against the archive before sharing it.

  python check_report.py DUMP.sql REPORT.md

Flags cited IDs that aren't in the archive, wrong years, quotes that aren't
verbatim, Sources entries without their authors, missing sections or
suggestion labels, similarity percentages, and emails or roll numbers.
Prints OK and exits 0 when nothing is wrong.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_projects import load  # noqa: E402

SECTIONS = ["proposed topic", "related previous projects", "similarity analysis", "evidence", "differences",
            "time gap", "potential gaps", "improvement directions", "possible new directions", "sources"]
ID = re.compile(r"#(\d{1,4})\b")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
QUOTE = re.compile(r"[\"“]([^\"”]{25,}?)[\"”]")
SIM_PCT = re.compile(r"(similar\w*|overlap\w*|relevan\w*|match\w*|originality|duplicat\w*)[^.%\n]{0,40}\d+(\.\d+)?\s?%"
                     r"|\d+(\.\d+)?\s?%[^.\n]{0,25}(similar\w*|overlap\w*|relevan\w*|match\w*|original\w*|duplicat\w*)", re.I)


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'")
    return " ".join(re.sub(r"[^\x00-\x7f]", "", s).split())


def check(archive, text):
    lines = text.splitlines()
    heads = [l.lstrip("# ").lower() for l in lines if HEADING.match(l)]
    problems = [f"missing section: {s}" for s in SECTIONS if not any(s in h for h in heads)]
    problems += [f"section '{h}' should be labeled as suggestions" for h in heads
                 if ("improvement directions" in h or "new directions" in h) and "suggestion" not in h]

    cited = {int(i) for i in ID.findall(text)}
    problems += [f"#{i} is not in the archive" for i in sorted(cited - archive.keys())]

    in_sources = False
    for n, l in enumerate(lines):
        if HEADING.match(l):
            in_sources = "sources" in l.lower()
            continue
        known = [m for m in ID.finditer(l) if int(m.group(1)) in archive]
        if len(known) == 1:  # first year after a lone ID should be that project's year
            p = archive[int(known[0].group(1))]
            rest = l[known[0].end():]
            y = re.search(r"\b(20\d\d)\b", rest)
            if y and re.search(r"[.?!]\s+[A-Z]", rest[:y.start()]):
                y = None  # year is in a later sentence, so it isn't this project's year
            if y and p["year"] and int(y.group(1)) != p["year"]:
                problems.append(f"#{p['id']} is from {p['year']}, not {y.group(1)}: {l.strip()[:80]}")
        if in_sources:
            for m in known:
                p = archive[int(m.group(1))]
                if p["authors"] and not any(a.lower() in l.lower() for a in p["authors"]):
                    problems.append(f"Sources entry for #{p['id']} is missing its authors ({', '.join(p['authors'])})")
        for q in QUOTE.finditer(l):
            if ID.search(q.group(1)):
                continue
            after = re.match(r"[\s,.;:]*[(—–-]*\s*#(\d{1,4})", l[q.end():])
            if after:
                pid = int(after.group(1))
            elif l.lstrip().startswith(">"):
                m = ID.search(l) or (ID.search(lines[n + 1]) if n + 1 < len(lines) else None)
                pid = int(m.group(1)) if m else None
            else:
                continue  # not presented as evidence
            if pid not in archive:
                continue
            source = norm(archive[pid]["title"] + " " + archive[pid]["abstract"])
            for frag in re.split(r"\.\.\.|…", q.group(1)):
                frag = norm(frag).strip(" .,;:'\"")
                if len(frag.split()) >= 4 and frag not in source:
                    problems.append(f"quote not verbatim in #{pid}: \"{frag[:70]}\"")

    hit = SIM_PCT.search(text)
    if hit:
        problems.append(f"similarity percentage: '{hit.group(0)}'")
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text) or re.search(r"\broll\s*(no\.?|number)\s*[:#]?\s*\d", text, re.I):
        problems.append("contains an email address or roll number")
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    archive = {p["id"]: p for p in load(sys.argv[1])}
    problems = check(archive, open(sys.argv[2], encoding="utf-8").read())
    print("\n".join(problems) if problems else "OK: no problems found")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
