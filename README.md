# DWIT Prior-work Finder

A student describes a proposed project. The system retrieves related past projects from DWIT's ProjectHub archive (Pinecone semantic search + MySQL metadata) and has a local LLM (Ollama, qwen2.5:3b) write a grounded prior-work report. Every cited project is a real archive ID, quotes are verbatim, and there are no similarity percentages.

## Run it

Needs Docker Desktop, Node 20+, and `make` (`winget install ezwinports.make` on Windows).

1. `cp .env.example .env` and fill in `PINECONE_API_KEY` and the MySQL passwords. (`ANTHROPIC_API_KEY` is optional and unused by default; setting it adds Claude to the UI.)
2. `make up`: starts MariaDB (imports `sql/projecthub26maydump.sql` on first run), the API on :8000 and Ollama on :11434.
3. `make ingest`: embeds the 581 projects into Pinecone (one-time; safe to re-run).
4. `make pull-model`: downloads qwen2.5:3b, the model that writes the reports.

On a laptop CPU a report takes about 4 minutes. The UI shows the related projects within a second and the report when it is ready.
5. `make fe-install && make fe-dev`, then open http://localhost:3000.

`make test` runs the checks, and `make eval` runs the retrieval evaluation (results in `backend/eval/results.md`).

## Layout

- `backend/`: FastAPI app, MySQL view, Pinecone ingest/retrieval, LLM generation, tests, evaluation.
- `frontend/`: Next.js UI.
- `.claude/skills/prior-work-report/`: report format, grounding checker and BM25 baseline, reused by the backend.
- `docs/`: project brief, methodology report, architecture reference.
