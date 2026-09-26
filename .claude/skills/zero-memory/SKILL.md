---
name: zero-memory
description: Persistent task memory for the DWIT prior-work RAG project. Keeps one markdown file per task in dev/memory/, read before each step and updated after each action so work survives context resets, and maintains docs/ARCHITECTURE_REFERENCE.md (MySQL schema, Pinecone index, embedding model, LLMs, API endpoints, env vars) as a living document. Use when starting, resuming or listing a task, or when the user says "zero-memory", "remember this task", "resume task", or asks to refresh the architecture doc. zero delegates to this skill.
---

# /zero-memory - Persistent task memory

## Checklist for every action

```
BEFORE each step:  read dev/memory/<task>-<date>.md
AFTER each action: update Progress Log, Current Step, Files Modified
                   did I change deps, routes, schema, Pinecone index, embedding model,
                   prompts or env vars?  YES -> update docs/ARCHITECTURE_REFERENCE.md now
```

## Commands

```
/zero-memory start <task-name>     # new memory file
/zero-memory continue <task-name>  # resume the newest matching file
/zero-memory status                # list tasks and their Status
/zero-memory arch-status           # architecture doc: exists? last updated?
/zero-memory arch-refresh          # rescan the repo and rewrite the architecture doc
```

## Locations

| What | Where | Git |
|---|---|---|
| Task memory | `dev/memory/<task-name>-<YYYY-MM-DD>.md` (template: `TEMPLATE.md`) | ignored (add `dev/memory/` to `.gitignore` if missing) |
| Architecture doc | `docs/ARCHITECTURE_REFERENCE.md` | committed |
| zero's own files | `dev/memory/zero/` | ignored, owned by the `zero` skill |

`docs/` also holds the project spec (methodology report and brief). Don't edit those; they're source documents.

## Session start

1. If `docs/ARCHITECTURE_REFERENCE.md` is missing, run **arch-refresh** first.
2. Read or create the task file.
3. Resume from **Current Step**.

## Architecture doc

Describe what is **actually built**, and list planned-but-not-built parts separately so nobody mistakes the plan for the system. Never write real secret values.

```markdown
# DWIT Prior-Work RAG - Architecture Reference

**Last Updated:** <ISO timestamp>   **Branch:** `<branch>`   **Iteration:** <n of 8 - name>

## Built vs planned
| Component | Status | Where |
|---|---|---|
| Archive search | BM25 stand-in / Pinecone | `.claude/skills/prior-work-report/scripts/search_projects.py` / ... |
| MySQL | not set up / running | |
| Embeddings | not chosen / <model, dimension> | |
| LLM | Claude <model id> / Ollama <model> | |
| API | none / FastAPI | |
| Frontend | undecided / <framework> | |

## Data stores
### MySQL
Host/port/db from env (`MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_DATABASE`), engine/version, how the ProjectHub dump is imported.
| Table | Purpose | Key columns |
|---|---|---|

### Pinecone
Index name, metric, dimension, namespace(s), vector ID format, metadata fields. Approval status (cloud vs self-hosted).

## Pipelines
Offline indexing: <steps, scripts, commands>
Online query:     <steps from topic to checked report>

## API endpoints
| Method | Path | Purpose |
|---|---|---|

## LLM prompts
Where the system prompt lives, which grounding rules it enforces, how retrieved context is formatted.

## Environment variables (names only)
PINECONE_API_KEY=
ANTHROPIC_API_KEY=
OLLAMA_HOST=
MYSQL_HOST= MYSQL_PORT= MYSQL_DATABASE= MYSQL_USER= MYSQL_PASSWORD=

## Commands
<test, search, check_report, grade, run server, ingest>

## Evaluation
Latest Precision@K / Recall@K, groundedness, skill benchmark pass rates, with dates.

## Key boundaries
| Component | Does | Never |
|---|---|---|
| MySQL | facts, verbatim text | semantic search |
| Pinecone | vectors + small metadata | sole copy of text; personal data |
| LLM | writes report from retrieved evidence | source of project facts |
```

### Update triggers

| You changed | Update section |
|---|---|
| `requirements.txt`, `pyproject.toml` | Built vs planned, Commands |
| FastAPI routers / `app/**` routes | API endpoints |
| `sql/**`, migrations, table DDL | MySQL |
| Pinecone index, namespace, metadata, vector IDs | Pinecone |
| Embedding model or chunking settings | Built vs planned, Pinecone, Pipelines |
| Prompt files, LLM model id, Ollama model | LLM prompts, Built vs planned |
| `.env.example`, new env var | Environment variables |
| New script under `scripts/` or skill `scripts/` | Commands |
| New eval results | Evaluation |

After updating: bump **Last Updated** and add a row to the task file's **Architecture Changes** table.

## Command details

- **start**: arch doc check → copy `TEMPLATE.md` to `dev/memory/<task>-<date>.md` → ask for the objective if it isn't clear → "Memory initialized."
- **continue**: arch doc check → newest file matching the task → read it fully → resume from Current Step.
- **status**: list `dev/memory/*.md` (not `zero/`) with Status and Last Updated.
- **arch-status**: report existence and Last Updated, or "missing - run /zero-memory arch-refresh".
- **arch-refresh**: read `CLAUDE.md`, dependency files, routes, schema/migrations, Pinecone/embedding config, prompt files, `.env.example`, and the latest `prior-work-report-workspace/iteration-*/benchmark.md`; rewrite every section; log it in the active task file.

## Rules

- The **Architecture Changes** row is written after every action, even if it's "No".
- Trust the repo over the doc: if they disagree, fix the doc.
- Memory files never contain secrets, author emails or roll numbers.
