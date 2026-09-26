## Eval Prompt

Our supervisor wants an originality check before approving this: low-cost drones capture aerial images of paddy fields in the Terai, we compute NDVI to spot crop stress early, and farmers get an SMS alert. Has anything like this been done at DWIT? Please do the prior-work analysis.

## Steps

1. `ls -la /d/RAG/`: found `docs/`, `sql/`, `prior-work-report-workspace/`, `.git`, `.claude/`. `.claude/` was skipped as instructed.
2. `find . -path ./.claude -prune -o -path ./.git -prune -o -print`: full listing. The only archive data is `sql/projecthub26maydump.sql`, a 1.5 MB MariaDB dump of ProjectHub.
   - **Decision:** do not read the eval-harness files (`eval_metadata.json`) or other runs' folders. They are not the user's project data and could bias a baseline.
3. `git log` / `git status`: repo has no commits. `ls` / `wc` on `sql/` and `docs/`: 5,332-line dump. The outputs folder was empty.
4. `grep -n "CREATE TABLE"` and `sed -n` on table definitions and sample rows. Schema: `projects` (title, abstract, type, semester, content_path), `tags`, `project_tag`, `authors`, `author_project`, `graduation_years`, `project_types`, `streams`.
5. `which python mysql mariadb sqlite3`: Python 3.10 available, no MySQL or MariaDB.
   - **Decision:** parse the dump with Python stdlib rather than install a database server.
6. Read `docs/AI Agent for Contextual Discovery of Prior Academic Work.pdf` (Read tool): the RAG proposal. It stresses grounded claims traceable to real archived projects.
7. Extracted `docs/AI_Agent_Tools_and_Methodology_Report.docx` text with Python `zipfile`. It defines the expected report format (proposed topic, related projects, similarity, evidence, differences, time gap, gaps, directions, sources), a rule against inventing projects, and a privacy note.
   - **Decision:** follow that structure, label suggestions separately from facts, and leave author names and emails out of the report.
8. Wrote `outputs/search_archive.py`. It is stdlib-only: it parses the INSERTs, joins projects to tags, authors and years, runs concept keyword searches for each proposal component, and ranks projects by TF-IDF cosine similarity.
9. `python -B search_archive.py`: 620 projects, 2017–2026. Zero NDVI or remote-sensing hits. The single "drone" hit is [257]. Agriculture hits were [52], [206], [215], [284], [467], [624]. SMS/alert hits were [21], [120], [252] and others. The top TF-IDF score was 0.126 ([215]).
10. Inline Python blind-spot checks:
    - Abstract length stats: 127 abstracts are under 250 characters.
    - Duplicate titles.
    - Extra terms: Nepali krishi/kisan/dhan, stitching, GPS, weather, flight, field.
11. Inline Python: printed full records of the drone and agriculture candidates. The first try failed with a KeyError because the parser returns IDs as strings; I retried with string keys.
    - **Finding:** [257] "Gesture Based Drone Control" describes a webcam gesture demo moving a 3D object, not a drone.
12. Inline Python: printed full records of the SMS, alert, monitoring and imaging candidates ([21], [120], [216], [252], [618], [300], [237], [78], [589], [125], [213], [535], [569], [622], [463]). [618]'s "SMS" means School Management System, a false positive.
13. Inline Python: reran TF-IDF with a rephrased proposal and four per-component queries, and swept extra agriculture terms. The same candidate set came back, and the extra agriculture terms produced only false positives.
14. Raw `grep -i -c` on the dump, independent of the parser:
    - NDVI, UAV, unmanned, quadcopter, multispectral, remote sensing, vegetation, Terai, "crop stress", "near infrared": 0 each.
    - drone, paddy, satellite: 1 each.
    - A raw count of project rows gives 620, matching the parser.
15. Inline Python: 111 of 620 records have placeholder abstracts and there are 579 distinct titles. Among the placeholder records, the only unverifiable agriculture record is [467] Agrimarket Nepal. [465] duplicates [624], which does have an abstract.
16. **Decision:** split the proposal into five components (drone capture, NDVI, crop stress, Terai, SMS to farmers) and rate coverage for each. Use qualitative relevance ratings rather than percentages, following the docx's warning that similarity scores are not overlap percentages.
17. Wrote `outputs/prior_work_report.md`.
18. `sed -i` fixes to the report: the title column header, "[sic]" on [284]'s archived spelling, and the verdict wording ("substantively covers").
19. Inline Python quote check: 23 of 23 quotes in the report appear verbatim (whitespace-normalised) in archived abstracts.
20. Wrote `chat_reply.md`, `transcript.md` and `user_notes.md`.
    - **Decision:** do not publish a claude.ai Artifact. The run allows writes only in this outputs folder and forbids the Skill tool, so I offered a shareable page in one line instead.
