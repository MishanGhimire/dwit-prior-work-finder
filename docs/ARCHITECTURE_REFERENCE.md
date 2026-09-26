# DWIT Prior-Work RAG - Architecture Reference

**Last Updated:** 2026-09-26   **Branch:** `main`   **Iteration:** 8 of 8 - refinement (iteration 4 Claude run blocked on `ANTHROPIC_API_KEY`)

## Open blockers
| # | Blocker | Blocks | Owner | How to close |
|---|---|---|---|---|
| 1 | `ANTHROPIC_API_KEY` is empty in `.env` | Iteration 4 (live Claude report) and the Claude vs local comparison in iteration 7. Claude code paths are unit-tested but have never called the API. | Project team | Add the key to `.env`, then run `docker compose restart api` and `docker compose exec api python -m eval.run --gen 3`. Claude reports should come back with `check: []`. |
| 2 | Relevance labels are drafts (judged from titles by the build agent) | Trustworthy Precision@K / Recall@K in iteration 7 | Supervisors | Review `backend/eval/queries.json`, fix `relevant` ids, set `"confirmed": true`, re-run `make eval`. |
| 3 | Pinecone is a cloud service; the brief wants on-premise storage | Production use of the abstracts index | Department | Approve Pinecone, or switch to a self-hosted vector store (only `backend/app/retrieve.py` and `backend/app/ingest.py` change). |
| 4 | Project PDFs are not available (only title, abstract, tags) | Methodology/outcome chunks from the brief's objective 2 | Archive / department | Provide the `pdfs/` folder referenced by `projects.content_path`; add extraction and index the chunks under new `section` values. |
| 5 | Local model quality and speed (qwen2.5:3b on CPU) | Usable local-only deployment | Department (hardware) | The hotel report still had 3 checker problems after repair, and each report takes ~10 min. Test a 7-8B model on a GPU server by pointing `OLLAMA_BASE_URL` at it. |
| ~~6~~ | ~~`make` is not installed~~ Resolved 2026-09-26: installed `ezwinports.make` 4.4.1 via winget (open a new terminal to pick up PATH). | - | - | - |

## Built vs planned
| Component | Status | Where |
|---|---|---|
| Archive search | Pinecone semantic search (built); BM25 skill script kept as eval baseline | `backend/app/retrieve.py`, `.claude/skills/prior-work-report/scripts/search_projects.py` |
| MySQL | running: MariaDB 11 in Docker, dump auto-imported | `docker-compose.yml`, `backend/sql/views.sql` |
| Embeddings | Pinecone-hosted `llama-text-embed-v2`, 1024-d, cosine | `backend/app/ingest.py` |
| LLM | Claude `claude-opus-5` (env `CLAUDE_MODEL`) / Ollama `qwen2.5:3b` (CPU) | `backend/app/generate.py` |
| API | FastAPI | `backend/app/api.py` |
| Frontend | Next.js 16, Tailwind 4, react-markdown (host, not Docker) | `frontend/` |
| PDF sections (methodology/outcomes) | planned: PDFs not available | would add `section` values in the same index |
| Self-hosted vector store | planned only if Pinecone is not approved | would replace `retrieve.py`, `ingest.py` |

## Data stores
### MySQL
Env: `MYSQL_HOST` (`db` in compose), `MYSQL_DATABASE` (`projecthub`), `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_ROOT_PASSWORD`. MariaDB 11. On first start the entrypoint runs `sql/projecthub26maydump.sql` (as `01-dump.sql`), then `backend/sql/views.sql` (as `99-views.sql`). `make db-reset` drops the volume and reimports.

| Table / view | Purpose | Key columns |
|---|---|---|
| `projects` | corpus | id, title, abstract, project_type_id, semester, content_path |
| `project_meta` (view) | derived metadata | id, year (from content_path), canonical_id (min id per normalized title + year) |
| `project_types` | type names | id, name |
| `tags`, `project_tag` | tags | tag_id, project_id |
| `authors`, `author_project`, `streams` | author names, stream | firstname, lastname, stream_id. `email` and `roll_number` are never selected |

620 projects, 581 after folding duplicate uploads, years 2017-2026.

### Pinecone
Index `dwit-projects` (env `PINECONE_INDEX`), serverless aws us-east-1, integrated embedding `llama-text-embed-v2` (field_map `text -> chunk_text`), cosine, 1024-d. Namespace `abstracts`. 692 records.
- Vector ID: `p{canonical_id}#{n}`.
- Fields: `chunk_text` (title + tags + abstract chunk), `project_id`, `year`, `type`, `stream`, `title`, `section` (`abstract`), `title_only`.
- No author data is stored in Pinecone.
- Approval: cloud storage still needs department sign-off.

## Pipelines
Offline indexing: `make ingest` runs `archive.projects()` (MySQL, load()-shaped), then `ingest.chunks()` (canonical projects only; `RecursiveCharacterTextSplitter(1200, 150)`; title-only projects get a title+tags chunk), then `upsert_records` in batches of 96.

Online query:
1. topic + filters (year range, type/stream substring) become a Pinecone metadata filter.
2. Search the top 40 chunks, group by project, keep k=10 (rank only, no scores).
3. Hydrate the projects from MySQL.
4. Build the prompt from the `SKILL.md` format + grounding rules, with context lines `#id | year | stream | type | title | duplicate uploads`, plus authors, tags and abstract.
5. Call ChatAnthropic or ChatOllama with the same context.
6. Run `check_report.check()`. If it finds problems, do one repair turn with them, then return `{report_md, check, sources}`.

## API endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | db, pinecone, ollama reachability |
| GET | `/api/facets` | types, streams, year range for filters |
| GET | `/api/search?q=&year_from=&year_to=&type=&stream=&k=` | retrieval only, ranked projects |
| POST | `/api/analyze` `{topic, filters, model: claude\|ollama, k}` | report + checker result + sources |
| POST | `/api/compare` `{topic, filters, k}` | one retrieval, both models; a failing model returns `{error}` |
| GET | `/api/projects/{id}` | project detail, author names only |

## LLM prompts
`generate.system_prompt()` = a short preamble plus these sections sliced from `.claude/skills/prior-work-report/SKILL.md`: the report template from "Use this structure", and "Grounding rules". The API and the Claude Code skill therefore share one format definition.
- Enforced rules: cite retrieved IDs only, verbatim quotes, High/Medium/Low relevance with no percentages, evidence (2-7) separate from labeled suggestions (8-9), author names only.
- For Claude, the system prompt carries `cache_control: ephemeral`.
- Output fences that small models add are stripped.

## Environment variables (names only)
PINECONE_API_KEY= PINECONE_INDEX=
ANTHROPIC_API_KEY= CLAUDE_MODEL=
OLLAMA_MODEL= OLLAMA_BASE_URL= (set by compose to http://ollama:11434)
MYSQL_HOST= MYSQL_DATABASE= MYSQL_USER= MYSQL_PASSWORD= MYSQL_ROOT_PASSWORD=
SKILL_DIR= DUMP_PATH= (set by compose)
Frontend: NEXT_PUBLIC_API_URL= (default http://localhost:8000)

## Commands
`make up | down | logs | db-reset | ingest | pull-model | test | eval | fe-install | fe-dev | fe-build`. Also the skill commands in `CLAUDE.md`.

## Evaluation
2026-09-26, 22 topics, **draft labels** (pooled from Pinecone + BM25 candidates, judged on titles; supervisors must confirm). Results in `backend/eval/results.md`.
| | P@5 | P@10 | R@10 |
|---|---|---|---|
| Pinecone | 0.53 | 0.36 | 0.81 |
| BM25 baseline | 0.46 | 0.31 | 0.70 |
| RRF hybrid (tested, not adopted) | 0.53 | 0.35 | 0.80 |

Known weak spot: long topics that stress a language ("Nepali") drift toward generic Nepali-NLP projects (fakenews R@10 0.33).

Generation (2 topics, ollama qwen2.5:3b, same context): hotel 3 checker problems left after repair (missing sections 8-9, one non-verbatim quote), 559 s; fakenews 0 problems, 618 s; no cited ids outside the retrieved set. Claude pending API key.

## Key boundaries
| Component | Does | Never |
|---|---|---|
| MySQL | facts, verbatim text, the canonical archive | semantic search |
| Pinecone | vectors + small metadata | sole copy of text; personal data |
| LLM | writes the report from retrieved evidence | source of project facts |
| `check()` | verifies IDs, years, quotes, sections, no %/emails | judge relevance |
