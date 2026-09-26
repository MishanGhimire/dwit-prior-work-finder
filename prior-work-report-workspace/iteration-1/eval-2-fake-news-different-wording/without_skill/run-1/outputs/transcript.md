## Eval Prompt

My final year project proposal: a browser extension that flags misleading or unreliable Nepali online news articles and rates how credible the source is, using a fine-tuned multilingual transformer (mBERT or XLM-R). Before I send it to my supervisor, can you check it against past DWIT projects?

## Steps

1. `Get-ChildItem D:\RAG`: found `docs/`, `sql/`, `prior-work-report-workspace/` and `.claude/`. Decision: do not read `.claude/` (per instructions) or other eval runs' outputs (to keep the baseline clean).
2. `Get-ChildItem` on `docs/` and `sql/` (recursive), plus the workspace directory tree. Found `sql/projecthub26maydump.sql` (1.5 MB MariaDB dump) and two project docs. Confirmed the output folder was empty.
3. `Get-Content -TotalCount 60` on the dump, then `grep -n "CREATE TABLE\|INSERT INTO"` and `sed -n` to read the schema: projects, authors, author_project, tags, project_tag, project_types, graduation_years, streams, colleges.
4. Read `docs/AI Agent for Contextual Discovery of Prior Academic Work.pdf` (Read tool). Extracted the text of `docs/AI_Agent_Tools_and_Methodology_Report.docx` using Python `zipfile`. Decision: use its "AI-Generated Analysis Format" as the report structure (related projects, evidence, similarity, differences, time gap, gaps, directions, sources, no invented claims), and avoid percentage "similarity" scores as it advises.
5. `which python` and a sqlite3 version check: Python 3.10 with sqlite3 is available; there is no MySQL client.
6. Wrote `outputs/query_projecthub.py`, which parses the dump into in-memory SQLite and runs one SQL query. Validated it: 620 project rows, matching an `awk` count of raw tuples in the dump.
7. SQL queries on project types and semesters, `content_path` formats, and authors' graduation years. Decision: year = the archive folder year in `content_path`, cross-checked against the authors' graduation year.
8. Keyword searches (SQL `LIKE`/`GLOB` over title + abstract + tags):
   - fake news, misinformation and credibility terms, which found #169, #195 and #505
   - Nepali and Devanagari
   - news, article, portal and outlet names
   - BERT, transformer, multilingual, embeddings and LSTM
   - browser extension, Chrome, browser, phishing, URL and scraping
   - sentiment, spam, hate speech, social media and summarisation
   - verification, trust, bias, politics and fraud
9. Pulled full records (abstract, tags, type, semester, path, authors' stream and graduation year) for about 30 candidates.
10. Edited the helper so values print with whitespace collapsed (multi-line abstracts were breaking the TSV output), then re-pulled the affected records.
11. Checked installed packages: sklearn yes; torch, transformers and sentence-transformers no. Decision: embedding search isn't possible, so as a cross-check I ran an sklearn TF-IDF ranking of all 620 projects against the verbatim and an expanded version of the proposal. The top hits matched the keyword results. #421 was a false positive, confirmed by reading its one-line abstract.
12. Measured abstract coverage: 106 of 620 records have no usable abstract, 101 of them from 2024 (out of 154 that year). Decision: manually scan every record without an abstract, and every 2025–2026 title. Nothing new turned up beyond #456 and #466, which have titles only.
13. Verification queries:
    - #108 is the only browser-extension project.
    - #641 and #643 are 2018 re-uploads.
    - None of #169, #195 or #505 mentions Nepal or the language of its data.
    - Archive year equals graduation year for all 21 cited projects.
14. Generated the sources-table rows from the database. Wrote `outputs/prior_work_report.md`.
15. Ran a quote check: all 29 `"..." [#id]` quotes matched the cited archived abstracts (0 mismatches). Every cited `#id` exists and is in the sources table. Reviewed the uncited quoted fragments: each is either archive text or clearly my own wording.
16. Wrote `chat_reply.md`, `transcript.md` and `user_notes.md`.

Key decisions:
- Treated the one-line description as the whole proposal.
- Used qualitative overlap levels (High / Medium / Low).
- Kept suggestions separate and labelled them as mine, not archive facts. External names are hedged with "verify".
- Saved the report as Markdown in `outputs/` only, not published as an artifact.
- Left author names out of the report for privacy, but kept archive file paths for traceability.
