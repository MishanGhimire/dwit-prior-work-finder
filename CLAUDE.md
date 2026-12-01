# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A RAG system to help DWIT (Deerwalk Institute of Technology) students find prior academic work. A student describes a proposed project, the system retrieves related past projects from the institutional ProjectHub archive, and an LLM writes a grounded prior-work report. The spec is in `docs/`: `AI_Agent_Tools_and_Methodology_Report.docx` (architecture, stack and evaluation plan) and the original project brief PDF.

Stack (built): FastAPI backend in Docker with MariaDB and Ollama (`docker-compose.yml`), LangChain for the chat models and text splitting, Pinecone integrated index for vectors (the department still has to approve cloud storage; a self-hosted store would replace only `retrieve.py` and `ingest.py`), and Ollama (qwen2.5:3b, CPU) as the only LLM in use: the user decided not to use an Anthropic key (the Claude path remains, offered only when `ANTHROPIC_API_KEY` is set). Frontend is Next.js 16, run on the host, not in Docker. Only abstracts are indexed: the project PDFs are not available yet. Architecture details are in `docs/ARCHITECTURE_REFERENCE.md`.

## What exists today

- `backend/`: FastAPI app. `app/archive.py` reads projects from MySQL in the same shape as the skill's `load()`, and imports the skill's `check()` and BM25 `search()` (the skill dir is mounted at `/skill` in the container). `app/ingest.py` chunks canonical projects into Pinecone (`p{id}#{n}`, namespace `abstracts`). `app/retrieve.py` searches Pinecone with metadata filters and groups chunks by project; only ranks leave it, never scores. `app/generate.py` builds the system prompt from the skill's `SKILL.md` (format + grounding rules, one source of truth), has the model write sections 1-9, then `normalize()` fixes headings, takes the table's year/type and the whole Sources section from archive records (a 3B model gets these wrong), `stray()` flags citations outside the retrieved set, and `check()` runs. Only non-local models get a repair turn; for qwen it never helped and doubled the wait. `sql/views.sql` defines the view `project_meta` (year, `canonical_id` for duplicate uploads). `eval/run.py` scores Precision@K/Recall@K (Pinecone vs BM25) against `eval/queries.json` and generates reports with the available models.
- `frontend/`: Next.js app (topic form, filters, retrieved projects shown immediately, local-model report with elapsed timer, project pages; Claude/Compare appear only if a key is set). Its `AGENTS.md` warns that Next.js 16 differs from older versions; read `node_modules/next/dist/docs/` before changing it.
- `sql/projecthub26maydump.sql`: MariaDB dump of the ProjectHub archive. This is the corpus. Key tables: `projects` (title, abstract, `content_path`), `project_types`, `tags`/`project_tag`, `authors`/`author_project`.
- `.claude/skills/prior-work-report/`: a Claude Code skill that produces the prior-work report today. It is a stand-in for the RAG pipeline. `scripts/search_projects.py` parses the `.sql` dump directly (no DB server) and ranks projects with BM25 over title x3, tags x2 and abstract, with prefix matching for words of 5+ letters. When the real retriever exists, it replaces this script. `scripts/check_report.py` checks a finished report against the archive: cited IDs exist, years are right, quotes are verbatim, Sources list authors, all 10 sections and suggestion labels are present, and there are no percentages or emails. `SKILL.md` defines the report format and grounding rules. Reports go to `reports/<YYYY-MM-DD>-<topic-slug>.md`.
- `prior-work-report-workspace/`: skill eval runs. `grade.py` scores each `iteration-N/` (with and without the skill) against scripted checks plus `judgments.json`, writes `grading.json`, and syncs assertion text into `evals/evals.json`.

## Commands

No pytest is installed. Tests are plain `assert` scripts that print `ok`. The root `Makefile` wraps the backend commands (`make` is not preinstalled on Windows: `winget install ezwinports.make`, or run the commands it lists directly).

```
make up                 # docker compose up -d --build: db (imports the dump on first start), api :8000, ollama :11434
make ingest             # chunk + upsert into Pinecone (idempotent)
make pull-model         # qwen2.5:3b into the ollama container
make test               # backend/tests/test_rag.py (no network), test_db.py (MySQL vs dump parity), skill tests
make eval               # retrieval eval; add generation with: docker compose exec api python -m eval.run --gen 2
make fe-install && make fe-dev   # Next.js on :3000, talks to NEXT_PUBLIC_API_URL (default http://localhost:8000)
make db-reset           # drop the db volume and reimport the dump
python .claude/skills/prior-work-report/scripts/test_search_projects.py
python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql "fake news misinform detect" --top 25
python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql --ids 169,195
python .claude/skills/prior-work-report/scripts/check_report.py sql/projecthub26maydump.sql reports/<file>.md
python prior-work-report-workspace/grade.py iteration-1
```

`search_projects.py` also accepts `--from YEAR`, `--to YEAR`, `--type final` and `--stream csit|bca`.

Secrets live in `.env` (gitignored; names in `.env.example`): `PINECONE_API_KEY`, `ANTHROPIC_API_KEY`, MySQL credentials. Compose's `env_file` needs `KEY=value` with no spaces around `=`. The api caches the archive in memory, so restart it after reimporting the dump. The Pinecone plugin's MCP server reads the key from the shell environment, not from `.env`, so export it before starting Claude Code. Project-scoped plugins (`pinecone`, `deepeval`, `pyright-lsp`) are enabled in `.claude/settings.json`.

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
