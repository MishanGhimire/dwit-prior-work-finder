## Eval Prompt

hey, im in 6th sem bsc csit and thinking of doing a hotel booking system with room recommendations for my project. has something like this been done before at dwit? what could i do differently so its not just a copy

## Steps

1. **Decision:** used no skill and did not read anything under `D:\RAG\.claude\`, as instructed. I also skipped the `eval_metadata.json` files, since they belong to the test harness and reading them could bias a baseline run.
2. `Get-ChildItem D:\RAG`: found `docs\`, `sql\` and `prior-work-report-workspace\`.
3. Recursive listing of `docs\`, `sql\` and the workspace. Found `sql\projecthub26maydump.sql` (1.5 MB), a proposal PDF and a methodology docx.
4. `head` plus `grep "CREATE TABLE"` on the dump. It is a MariaDB dump of ProjectHub (`ormdb`) with tables for projects, authors, tags, project_tag, author_project, project_types, streams, graduation_years and colleges.
5. `sed` loop printing the schema of each main table.
6. Printed the lookup rows. The only college is Deerwalk Institute of Technology. The streams are BSc.CSIT and BCA. The project types are Project I/II/III, Minor/Major, Final Project and Final Year Project. Checked tools: Python 3.10 is available, but there is no mysql or sqlite3 CLI.
7. Looked at sample `projects` and `tags` rows to learn the INSERT format.
8. **Decision:** parse the dump with Python into in-memory SQLite rather than installing MySQL. Wrote `outputs/projecthub.py`, which parses INSERT tuples (backslash escapes) and adds a view `p` joining type, year, stream and tags. It ends with an assert-based self-check.
9. Read `docs\AI Agent for Contextual Discovery of Prior Academic Work.pdf`. The system's goal is a grounded prior-work analysis in which every claim traces back to real archived projects.
10. `python projecthub.py`: self-check passed, 620 projects. Summarized the archive by type/semester, year and stream (556 BSc CSIT, 64 BCA; years 2017–2026).
11. Extracted the docx text (zipfile + regex) and read all of it. It sets the expected answer structure: related projects with evidence, similarity, differences, time gap, gaps, directions and sources. Its rules: never invent projects, label suggestions as suggestions, avoid exposing personal information, and don't present similarity scores as percentages.
12. Substring keyword counts gave noisy results ("rent " matched "current"), so I switched to word-boundary regex over title, abstract and tags. That returned 52 hotel/room/booking/rental/tourism hits.
13. Printed the full abstracts of the 8 closest projects. The first query failed with an ambiguous column name; I fixed it with table aliases. Found two duplicate pairs: 349/374 (same PDF, no abstract) and 463/622.
14. Printed abstracts of the travel and booking+recommender projects: 185, 318, 330, 620, 167, 636, 474, 475, 614, 453, 611, 608.
15. Listed all 78 projects that mention recommendation, with the algorithm keywords each names. The first run crashed on the Windows cp1252 console encoding; I reran with `PYTHONIOENCODING=utf-8`.
16. Checked duplicates by title and counted missing abstracts: 101 of 620 have none. Two more duplicate pairs: 453/614 and 461/620.
17. Read abstracts for 104 (ROOMIE, unrelated), 13, 56, 57, 540, 616, 621, 279, 310, 457 and 485.
18. Checked each candidate gap across the whole corpus: matrix factorization, RL/bandits, context-aware, cold start, multi-criteria, aspect-based, dynamic pricing, overbooking, constraint-based, ranking metrics, group, explainable, session-based, chatbot, payment and geolocation. Also ranked all 620 projects against the proposal by TF-IDF cosine. Its top 7 matched the keyword findings (499, 349, 374, 525, 622, 554, 493).
19. Looked at the text around the matrix-factorization, RL and overbooking hits. ALS appears in substance only in 292; its tag string is copied onto 279 and 283. RL appears only in games. Overbooking appears only in flight booking (480). Read the 480 and 550 abstracts.
20. Counted recommenders among recent 6th-semester projects: 6 of 9 in 2025 (all BCA). I also tried counting titles that name an algorithm, but the regex was too loose, so I didn't use that number.
21. Coverage check: BSc CSIT 6th-semester projects exist only for 2017 and 2019. The last upload is 2026-05-15.
22. Checked the wording of each gap claim against the recommender abstracts:
    - 311 (car sharing) does use "availability" in KNN driver matching, so I narrowed the claim to rooms and stays.
    - Several abstracts claim improved "accuracy" without giving a metric; only 30 reports one (recall 0.805). I worded the claim to match.
    - The "aspect" and "transparency" hits were generic uses of those words.
23. Read the 311 and 630 abstracts and the context around each "accuracy" claim.
24. Pulled exact metadata (year, semester, type, program, whether an abstract exists) for every cited ID to build the sources table.
25. Final recall check for inn, motel, guest house, kotha, pahuna and atithi. Nothing new appeared, so the search was saturated.
26. **Decisions on output:**
    - Cite projects by ProjectHub ID, title, year and semester only; leave out author names, emails, roll numbers and file paths.
    - Treat duplicate entries as one project each.
    - Rate overlap qualitatively rather than as percentages.
    - Keep facts (quoted) separate from suggestions.
    - Don't publish an artifact, since files must stay in the outputs folder.
27. Wrote `prior_work_report.md`, `chat_reply.md`, `transcript.md` and `user_notes.md` in `outputs/`.
28. Grounding check: extracted every quoted string of 12 or more characters from the report and the chat reply and matched it against the archive text (whitespace-normalized). All archive quotes matched verbatim: 29/29 in the report, 3/3 in the chat reply. The strings that didn't match are my own phrases (a pattern name, an example UI explanation, a suggested title), and none is presented as an archive quote. The first version of this check paired quote marks incorrectly; I fixed it and reran it.
29. Removed the `__pycache__` folder that my imports had created in `outputs/`, and used `python -B` afterwards. Final folder contents: `projecthub.py`, `prior_work_report.md`, `chat_reply.md`, `transcript.md`, `user_notes.md`.
