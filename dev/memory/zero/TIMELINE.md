# Project Timeline (maintained by zero)

## 2026-09-26 - bf914e9
- Initial commit: DWIT prior-work RAG project (dump, prior-work-report skill stand-in, eval workspace).

## 2026-09-26 - zero session
- Planned the full build from the brief PDF + methodology report (plan: ~/.claude/plans/majestic-sniffing-eclipse.md).
- Decisions: Pinecone integrated index, abstracts only, backend/ FastAPI dockerized (db, api, ollama), frontend/ Next.js on host, qwen2.5:3b, root Makefile.
- Started AUTO execution at iteration 0.
- Iter 0-1: compose stack (db/api/ollama), view project_meta. Fixed: MariaDB has no LATERAL; '\s' in SQL literal broke whitespace folding, now [[:space:]]. test_db: 620 rows, 581 canonical, parity with dump parser.
- Iter 2-3: Pinecone index dwit-projects (llama-text-embed-v2), 692 chunks / 581 projects, idempotent. Search + filters verified (#195, #169 top 2).
- Iter 5: API routes + Next.js 16 UI; build, lint, SSR project page, CORS verified.
- Iter 6: qwen2.5:3b local report passed check() in ~7 min on CPU; added stripping of ```markdown fences.
- Iter 7: 22 draft-labeled topics. Pinecone P@5 .53 / R@10 .81 vs BM25 .46 / .70; RRF hybrid no gain (not adopted).
- Iter 8: CLAUDE.md, README, docs/ARCHITECTURE_REFERENCE.md.
- Blocked: iteration 4 Claude run needs ANTHROPIC_API_KEY (empty in .env).
- Generation eval finished: ollama hotel 3 checker problems, fakenews 0, ~10 min each, no stray citations. Claude rows = auth error.
- 2026-09-26: committed 82a49ef on dev (not pushed).
- Local-only decision: API/UI default ollama, Claude hidden without key; normalize() fixes headings + builds Sources from archive; stray() check; UI shows sources first + timer; one-local-report-at-a-time lock (503). Clean timing still to do (contended run killed).
- 2026-09-26: committed 613e5df on dev (local-only, normalize, busy lock); pushed to origin/dev.
- Memory refreshed: STATE (dev branch, local-only decision, next steps), CONTEXT (LLM, frontend, pipeline, endpoints), task file.

## 2026-09-26 - zero AUTO session
- Stack was down; brought it up again. All tests ok, health ok.
- eval.run keeps the earlier generation section when run without --gen (kept_generation()).
- Clean timing, hotel topic via API: 728 s with repair turn (1 problem left; section 1 lost; table type invented).
- Fixes: bold/unnumbered headings, heading-less topic kept as section 1 (else "As submitted: <topic>"), table project/year/type from archive, no repair turn for the local model. Re-timed: 245 s, 1 problem (paraphrased quote).
