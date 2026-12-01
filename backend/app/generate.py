"""Retrieved projects -> grounded prior-work report, via a local Ollama model (or Claude) behind one interface.

The model writes the analysis (sections 1-9). Code owns the bookkeeping a small model gets wrong:
canonical headings, the Sources section built from archive records, and flagging citations
outside the retrieved set.
"""
import os
import re
from functools import lru_cache

from app.archive import by_id, check, title_only
from app.config import CLAUDE_MODEL, OLLAMA_BASE_URL, OLLAMA_MODEL, SKILL_DIR

PREAMBLE = """You write prior-work reports for DWIT (Deerwalk Institute of Technology) students.
A student describes a proposed project; the user message gives it together with the past projects
retrieved from DWIT's ProjectHub archive. Those retrieved projects are your only evidence: never cite
or describe any other project. You cannot run searches, save files or run scripts; ignore any such
instructions below. Output only the markdown report, starting with the "# Prior-work report" heading.
Judge relevance yourself: retrieval order is only a hint, and weak matches are Low or left out.
Write sections 1 to 9 only, with exactly the headings shown. Do not write section 10 (Sources) or the
"Searched ..." line: they are added automatically from the archive records.

The report format and rules, from the archive team's guide:
"""


@lru_cache(maxsize=1)
def _skill():
    s = open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8").read()
    fmt = s[s.index("## 2. Write the report"):s.index("## Other requests")]
    fmt = fmt[fmt.index("Use this structure"):]  # drop the save-to-file / chat-reply instructions
    rules = s[s.index("## Grounding rules"):s.index("Before you reply")]
    headings = dict((int(n), t.strip()) for n, t in re.findall(r"^## (\d+)\. (.+)$", fmt, re.M))
    return fmt, rules, headings


def system_prompt():
    """The skill's report format + grounding rules, so the API and the skill share one definition."""
    fmt, rules, _ = _skill()
    return PREAMBLE + "\n" + fmt + "\n" + rules.strip()


def headings():
    """{1: "Proposed topic", ..., 10: "Sources"} from the SKILL.md template."""
    return _skill()[2]


def context(topic, rows, searched):
    lines = [f"Proposed topic: {topic}", "",
             f"Retrieved {len(rows)} projects from the archive ({searched}), best match first:", ""]
    for p in rows:
        abstract = "(none, title only)" if title_only(p) else p["abstract"]
        dup = f" | duplicate uploads: {', '.join('#%d' % i for i in p['duplicates'])}" if p["duplicates"] else ""
        lines.append(f"#{p['id']} | {p['year']} | {p['stream']} | {p['type']} | {p['title']}{dup}\n"
                     f"authors: {', '.join(p['authors']) or '-'}\ntags: {', '.join(p['tags']) or '-'}\n"
                     f"abstract: {abstract}\n")
    return "\n".join(lines)


HEAD = re.compile(r"^\s{0,3}#{1,6}\s+\**\s*(?:(\d{1,2})\s*[.):-]?)?\s*(.*?)\**\s*$")
BOLD_HEAD = re.compile(r"^\s{0,3}\*\*\s*(?:(\d{1,2})\s*[.):-]?)?\s*([^*]+?)\s*:?\s*\*\*\s*:?\s*$")  # **1. Proposed topic**


def _section_of(line):
    """Section number for a heading line (markdown or a whole-line bold heading), by its number or else its
    words; None for other lines."""
    m = HEAD.match(line) if line.lstrip().startswith("#") else BOLD_HEAD.match(line)
    if not m:
        return None
    if m.group(1) and 1 <= int(m.group(1)) <= 10:
        return int(m.group(1))
    words = m.group(2).lower()
    return next((n for n, t in headings().items() if t.lower().split(" (")[0] in words), None)


def sources(body, rows, searched, archive):
    """Section 10 from archive records of the projects the analysis cites. Titles, years and authors come
    from the archive, never from the model."""
    by = {i: p for p in rows for i in (p["id"], *p["duplicates"])}
    cited = list(dict.fromkeys(by[i]["id"] for i in map(int, re.findall(r"#(\d{1,4})\b", body)) if i in by))
    out = [f"## 10. {headings()[10]}"]
    for i in cited:
        p = by[i]
        note = "; title only, no abstract in the archive" if title_only(p) else ""
        out.append(f"- #{p['id']}: {p['title']} ({p['year']}, {p['type']}), by {', '.join(p['authors']) or 'unknown'}{note}")
        for d in p["duplicates"]:
            out.append(f"- #{d}: duplicate upload of #{p['id']}, by {', '.join(archive[d]['authors']) or 'unknown'}")
    if not cited:
        out.append("- No archived project was cited.")
    out += ["", f"Searched {searched} using the proposal text as the query."]
    return "\n".join(out)


def table_facts(lines, rows):
    """In the related-projects table, the project, year and type cells come from the archive record."""
    by = {i: p for p in rows for i in (p["id"], *p["duplicates"])}
    out = []
    for line in lines:
        cells = line.strip().strip("|").split("|")
        m = re.match(r"\s*#(\d{1,4})\b", cells[0]) if len(cells) >= 5 else None
        if m and int(m.group(1)) in by:
            p = by[int(m.group(1))]
            cells[:3] = [f" #{p['id']} {p['title']} ", f" {p['year']} ", f" {p['type']} "]
            line = "|" + "|".join(cells) + "|"
        out.append(line)
    return out


def normalize(report, topic, rows, searched, archive):
    """Canonical headings for sections 1-9 (a missing one is marked, not invented), archive facts in the
    related-projects table, code-built Sources."""
    title, parts, cur, loose = [], {}, None, []
    for line in report.splitlines():
        n = _section_of(line)
        if n is None and cur is None:
            if line.startswith("# ") and not title:
                title = [line]
            else:
                loose.append(line)  # text before the first recognised section
            continue
        if n == 10:
            break  # the model was told not to write Sources; drop whatever it wrote from here on
        if n:
            cur = n
            parts.setdefault(n, [])
        else:
            parts[cur].append(line)
    if 1 not in parts:  # a restated topic without its heading is still section 1; else show the proposal itself
        parts[1] = loose if "\n".join(loose).strip() else [f"As submitted: {' '.join(topic.split())}"]
    if 2 in parts:
        parts[2] = table_facts(parts[2], rows)
    out = title or [f"# Prior-work report: {topic[:60]}"]
    for n in range(1, 10):
        body = "\n".join(parts.get(n, [])).strip()
        out += ["", f"## {n}. {headings()[n]}", body or "_The model did not write this section._"]
    body = "\n".join(out)
    return body + "\n\n" + sources(body, rows, searched, archive)


def stray(report, rows):
    """Cited ids that were not among the retrieved projects: the model went beyond its evidence."""
    allowed = {i for p in rows for i in (p["id"], *p["duplicates"])}
    ids = dict.fromkeys(int(i) for i in re.findall(r"#(\d{1,4})\b", report))
    return [f"#{i} is cited but was not among the retrieved projects" for i in ids if i not in allowed]


def chat_model(name):
    if name == "ollama":
        from langchain_ollama import ChatOllama
        # ponytail: 3B model on CPU; num_ctx 8192 fits ~10 abstracts plus the prompt.
        return ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, num_ctx=8192, temperature=0.2,
                          client_kwargs={"timeout": 1800})
    if name == "claude":
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(model=CLAUDE_MODEL, max_tokens=16000, timeout=600, max_retries=2)
    raise ValueError(f"unknown model {name!r}")


def text(msg):
    """Reply text, minus thinking blocks and the ```markdown fence small models like to add."""
    c = msg.content
    t = (c if isinstance(c, str) else "".join(b.get("text", "") for b in c if b.get("type") == "text")).strip()
    if t.startswith("```") and t.endswith("```") and t.count("\n") >= 2:
        t = t.split("\n", 1)[1].rsplit("\n", 1)[0]
    return t.strip()


def generate(topic, rows, model="ollama", searched="", llm=None, archive=None, repair: "bool | None" = None):
    """Returns {report_md, check}. check lists grounding problems still left ([] = clean).

    repair (default: every model except the local one) sends the problems back for one more pass.
    ponytail: off for qwen2.5:3b, which never fixed its problems on repair in our runs and doubled a
    ~6-minute wait; the problems are shown to the reader instead. Revisit with a bigger local model."""
    from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
    llm = llm or chat_model(model)
    archive = archive or by_id()
    sys_content = system_prompt()
    if model == "claude":  # cache the long, fixed system prompt across requests
        sys_content = [{"type": "text", "text": sys_content, "cache_control": {"type": "ephemeral"}}]
    msgs = [SystemMessage(content=sys_content), HumanMessage(content=context(topic, rows, searched))]

    def attempt():
        raw = text(llm.invoke(msgs))
        report = normalize(raw, topic, rows, searched, archive)
        return raw, report, stray(report, rows) + check(archive, report)

    raw, report, problems = attempt()
    if problems and (model != "ollama" if repair is None else repair):
        msgs += [AIMessage(content=raw), HumanMessage(content=(
            "A checker compared your report against the archive and found these problems:\n- "
            + "\n- ".join(problems) + "\nFix them and return the full corrected report (sections 1-9) only."))]
        raw, report, problems = attempt()
    return {"report_md": report, "check": problems}
