# Current State (maintained by zero)

Reviewed: 2026-09-26 (zero AUTO)   Branch: dev (origin/dev at 613e5df)   Dirty files: uncommitted AUTO work (see git status)
Tests: backend test_rag ok; test_db ok; skill test_search_projects ok; frontend tsc + eslint clean
Report checks: every API report runs normalize() + stray() + check(); leftover problems shown in the UI banner
Eval: retrieval Pinecone P@5 0.53 P@10 0.36 R@10 0.81 | BM25 0.46/0.31/0.70 | RRF 0.53/0.35/0.80 (draft labels, not confirmed)
Generation: hotel via API 245 s, 1 problem (paraphrased quote) after no-repair + table facts (was 728 s with repair; 559-618 s before normalize)
Iteration: all 8 done for the local-only scope. Claude comparison dropped by user decision (no Anthropic key).

## Decisions
- 2026-09-26: local Ollama only (qwen2.5:3b, CPU). No ANTHROPIC_API_KEY. The Claude path stays, hidden unless a key is set.
- The model writes sections 1-9; code builds headings and Sources (a 3B model gets them wrong).
- One local report at a time (503 when busy). Ollama on CPU runs requests one after another.

## Active tasks
| Task | Status | Next step |
|---|---|---|
| dev/memory/build-rag-2026-09-26.md | done (local scope) | commit AUTO work on user request; decide on quote handling |

## Proposed next
1. Done: clean timing (245 s) and the eval results fix. Commit when the user asks.
2. Paraphrased "verbatim" quotes are the one remaining checker failure. Option: code could keep only quotes that verify and drop the others with a marker (deterministic, honest). Needs the user's OK: it removes model text.
3. Supervisors confirm the labels in backend/eval/queries.json (set confirmed: true), then re-run `make eval`.
4. Weak spot: language-heavy topics drift (fakenews R@10 0.33). Try query rewriting or a reranker after the labels are confirmed.
5. Speed: a 7-8B model on a GPU host via OLLAMA_BASE_URL, or qwen2.5:1.5b for speed at a quality cost.

## Blockers / decisions needed
- Department approval for Pinecone cloud storage (or a self-hosted store)
- Project PDFs for methodology/outcome chunks
- Supervisor sign-off on the eval labels
