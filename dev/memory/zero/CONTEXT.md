# Project Context (maintained by zero)

Updated: 2026-09-26   Branch: dev

## Stack
- Backend (Docker, `docker-compose.yml`): python:3.11-slim FastAPI `api`, `db` mariadb:11 (dump auto-imported + `backend/sql/views.sql`), `ollama` (CPU, qwen2.5:3b).
- Pinecone integrated index `dwit-projects`, model llama-text-embed-v2, field_map text->chunk_text, namespace `abstracts`.
- LLM: ChatOllama qwen2.5:3b on CPU is the only model in use (user decision 2026-09-26, no Anthropic key). ChatAnthropic (`CLAUDE_MODEL`) is kept but offered only when ANTHROPIC_API_KEY is set. About 10 min per report; one at a time (503 when busy).
- Frontend: Next.js 16 (App Router, Tailwind 4 + typography, react-markdown) in `frontend/`, run on host. Shows retrieved projects immediately (/api/search), then the report with an elapsed timer; model picker hidden unless Claude is available.
- Root `Makefile`. make 4.4.1 installed via winget; ~/.bash_profile loads ~/.bashrc, which adds it to PATH.

## Pipeline flow
Offline: MySQL project_meta (year, canonical_id) -> archive.projects() (load()-shaped) -> ingest.chunks() -> Pinecone upsert.
Online: topic + filters -> Pinecone top 40 chunks -> group by project (k=10) -> hydrate from MySQL -> model writes sections 1-9 (SKILL.md format as system prompt) -> normalize() (canonical headings, Sources built from archive records) -> stray() + check() -> one repair turn if needed -> report.

## Modules
| Module | Role | Notes |
|---|---|---|
| backend/app/archive.py | MySQL records, imports skill's check()/search() | lru_cache; restart api after reimport |
| backend/app/ingest.py | chunks + Pinecone upsert | ids p{id}#{n}; dups skipped |
| backend/app/retrieve.py | search + filter + group | only rank leaves, no scores |
| backend/app/generate.py | prompt, chat models, normalize/sources/stray, repair loop | prompt + headings sliced from SKILL.md |
| backend/app/api.py | routes, local_busy lock, models() | CORS localhost:3000 |
| backend/eval/run.py | P@K/R@K vs BM25, generation compare | labels in eval/queries.json |

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | /api/health | db, pinecone, ollama |
| GET | /api/facets | types, streams, year range, available models |
| GET | /api/search | retrieval only |
| POST | /api/analyze | report from one model |
| POST | /api/compare | both models, same context |
| GET | /api/projects/{id} | detail, names only |

## Conventions & boundaries
Cite ProjectHub ids only; verbatim quotes; no similarity %; names only (never email/roll_number); same retrieved context for every model. Code, not the model, writes headings and Sources.

## Open decisions / backlog
- Department approval for Pinecone (cloud).
- PDFs unavailable: abstracts only. Methodology/outcome chunks later under `section` metadata.
- Supervisor confirmation of eval labels.
- Claude vs local comparison dropped (local-only decision); /api/compare only works if a key is ever added.
