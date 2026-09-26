"""Retrieved projects -> grounded prior-work report, via Claude or a local Ollama model behind one interface."""
import os
from functools import lru_cache

from app.archive import by_id, check, title_only
from app.config import CLAUDE_MODEL, OLLAMA_BASE_URL, OLLAMA_MODEL, SKILL_DIR

PREAMBLE = """You write prior-work reports for DWIT (Deerwalk Institute of Technology) students.
A student describes a proposed project; the user message gives it together with the past projects
retrieved from DWIT's ProjectHub archive. Those retrieved projects are your only evidence: never cite
or describe any other project. You cannot run searches, save files or run scripts; ignore any such
instructions below. Output only the markdown report, starting with the "# Prior-work report" heading.
Judge relevance yourself: retrieval order is only a hint, and weak matches are Low or left out.

The report format and rules, from the archive team's guide:
"""


@lru_cache(maxsize=1)
def system_prompt():
    """The skill's report format + grounding rules, so the API and the skill share one definition."""
    s = open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8").read()
    fmt = s[s.index("## 2. Write the report"):s.index("## Other requests")]
    fmt = fmt[fmt.index("Use this structure"):]  # drop the save-to-file / chat-reply instructions
    rules = s[s.index("## Grounding rules"):s.index("Before you reply")]
    return PREAMBLE + "\n" + fmt + "\n" + rules.strip()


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


def chat_model(name):
    if name == "claude":
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(model=CLAUDE_MODEL, max_tokens=16000, timeout=600, max_retries=2)
    if name == "ollama":
        from langchain_ollama import ChatOllama
        # ponytail: 3B model on CPU; num_ctx 8192 fits ~10 abstracts plus the prompt.
        return ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, num_ctx=8192, temperature=0.2,
                          client_kwargs={"timeout": 900})
    raise ValueError(f"unknown model {name!r}")


def text(msg):
    """Reply text, minus thinking blocks and the ```markdown fence small models like to add."""
    c = msg.content
    t = (c if isinstance(c, str) else "".join(b.get("text", "") for b in c if b.get("type") == "text")).strip()
    if t.startswith("```") and t.endswith("```") and t.count("\n") >= 2:
        t = t.split("\n", 1)[1].rsplit("\n", 1)[0]
    return t.strip()


def generate(topic, rows, model="claude", searched="", llm=None, archive=None):
    """Returns {report_md, check}. check lists grounding problems left after one repair turn ([] = clean)."""
    from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
    llm = llm or chat_model(model)
    archive = archive or by_id()
    sys_content = system_prompt()
    if model == "claude":  # cache the long, fixed system prompt across requests
        sys_content = [{"type": "text", "text": sys_content, "cache_control": {"type": "ephemeral"}}]
    msgs = [SystemMessage(content=sys_content), HumanMessage(content=context(topic, rows, searched))]
    report = text(llm.invoke(msgs))
    problems = check(archive, report)
    if problems:
        msgs += [AIMessage(content=report), HumanMessage(content=(
            "A checker compared your report against the archive and found these problems:\n- "
            + "\n- ".join(problems) + "\nFix them and return the full corrected report only."))]
        report = text(llm.invoke(msgs))
        problems = check(archive, report)
    return {"report_md": report, "check": problems}
