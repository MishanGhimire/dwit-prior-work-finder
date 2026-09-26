# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A RAG system to help DWIT (Deerwalk Institute of Technology) students find prior academic work. A student describes a proposed project, the system retrieves related past projects from the institutional ProjectHub archive, and an LLM writes a grounded prior-work report. The spec is in `docs/`: `AI_Agent_Tools_and_Methodology_Report.docx` (architecture, stack and evaluation plan) and the original project brief PDF.

Planned stack (none of it is built yet): Python + FastAPI backend, LangChain orchestration, MySQL for structured metadata, Pinecone for vectors (a self-hosted store if on-premise storage is required), Claude API as the primary LLM, and Ollama for comparing against a local model. Frontend framework is still undecided.

## What exists today

- `sql/projecthub26maydump.sql`: MariaDB dump of the ProjectHub archive. This is the corpus. Key tables: `projects` (title, abstract, `content_path`), `project_types`, `tags`/`project_tag`, `authors`/`author_project`.
- `.claude/skills/prior-work-report/`: a Claude Code skill that produces the prior-work report today. It is a stand-in for the RAG pipeline. `scripts/search_projects.py` parses the `.sql` dump directly (no DB server) and ranks projects with BM25 over title x3, tags x2 and abstract, with prefix matching for words of 5+ letters. When the real retriever exists, it replaces this script. `scripts/check_report.py` checks a finished report against the archive: cited IDs exist, years are right, quotes are verbatim, Sources list authors, all 10 sections and suggestion labels are present, and there are no percentages or emails. `SKILL.md` defines the report format and grounding rules. Reports go to `reports/<YYYY-MM-DD>-<topic-slug>.md`.
- `prior-work-report-workspace/`: skill eval runs. `grade.py` scores each `iteration-N/` (with and without the skill) against scripted checks plus `judgments.json`, writes `grading.json`, and syncs assertion text into `evals/evals.json`.

## Commands

No pytest is installed. Tests are plain `assert` scripts that print `ok`.

```
python .claude/skills/prior-work-report/scripts/test_search_projects.py
python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql "fake news misinform detect" --top 25
python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql --ids 169,195
python .claude/skills/prior-work-report/scripts/check_report.py sql/projecthub26maydump.sql reports/<file>.md
python prior-work-report-workspace/grade.py iteration-1
```

`search_projects.py` also accepts `--from YEAR`, `--to YEAR`, `--type final` and `--stream csit|bca`.

`PINECONE_API_KEY` is in `.env`, which is gitignored. The Pinecone plugin's MCP server reads the key from the shell environment, not from `.env`, so export it before starting Claude Code. Project-scoped plugins (`pinecone`, `deepeval`, `pyright-lsp`) are enabled in `.claude/settings.json`.

## Data quirks (these affect any retrieval or report code)

- Project year comes from the 4-digit year in `projects.content_path`. Author graduation years in the DB are placeholders.
- Some projects were uploaded twice under different IDs with the same title and year. Treat them as one project.
- Some abstracts are empty (title only). Most records list only the uploader as author, even for group projects.
- `authors.email` and `roll_number` are private. Output only author names.

## Report and grounding rules (from the spec, graded by `grade.py`)

- Cite only retrieved projects, by archive ID. Quotes must be verbatim from the title or abstract.
- Show no similarity percentages. Use High/Medium/Low relevance with a reason, because a vector score is not a plagiarism measure.
- Keep evidence sections (2-7) separate from suggestions (8-9), and label the suggestions as such.
- Evaluation targets: Precision@K and Recall@K for retrieval; groundedness and source traceability for generation. When comparing Claude with a local LLM, give both the same retrieved context.
