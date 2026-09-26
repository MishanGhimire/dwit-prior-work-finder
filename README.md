# DWIT Prior-work Finder

A student describes a proposed project. The system retrieves related past projects from DWIT's ProjectHub archive (Pinecone semantic search + MySQL metadata) and has an LLM (Claude, or a local Ollama model on the same context) write a grounded prior-work report. Every cited project is a real archive ID, quotes are verbatim, and there are no similarity percentages.

## Run it

Needs Docker Desktop, Node 20+, and `make` (`winget install ezwinports.make` on Windows).

1. `cp .env.example .env` and fill in `PINECONE_API_KEY`, `ANTHROPIC_API_KEY` and the MySQL passwords.
2. `make up`: starts MariaDB (imports `sql/projecthub26maydump.sql` on first run), the API on :8000 and Ollama on :11434.
3. `make ingest`: embeds the 581 projects into Pinecone (one-time; safe to re-run).
4. `make pull-model`: downloads qwen2.5:3b for the local model (optional).
5. `make fe-install && make fe-dev`, then open http://localhost:3000.

`make test` runs the checks, and `make eval` runs the retrieval evaluation (results in `backend/eval/results.md`).

## Layout

- `backend/`: FastAPI app, MySQL view, Pinecone ingest/retrieval, LLM generation, tests, evaluation.
- `frontend/`: Next.js UI.
- `.claude/skills/prior-work-report/`: report format, grounding checker and BM25 baseline, reused by the backend.
- `docs/`: project brief, methodology report, architecture reference.
