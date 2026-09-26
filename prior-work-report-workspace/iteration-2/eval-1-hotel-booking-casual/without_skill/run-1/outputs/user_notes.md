# User notes: assumptions, uncertainties, workarounds

## Assumptions
- **Which archive.** "DWIT" means Deerwalk Institute of Technology. The archive to check is the ProjectHub dump at `D:\RAG\sql\projecthub26maydump.sql`, the only project data in the folder; its only college is DWIT. I did not look at the live ProjectHub site or anything online.
- **What the project is.** The student gave no platform, algorithm, team size or data source, so I assumed a web app for hotel booking with personalized room recommendations. I compared it against both halves: booking systems and recommenders.
- **Which semester project.** "6th sem project" is taken as the 6th-semester project (DWIT labels most archived 6th-semester projects "Project II"). I did not assume any particular rubric.

## Uncertainties
- **Year meaning.** ProjectHub stores the year through the authors' graduation-year field, and it matches the year folder in each report's path. It may be the batch year rather than the year the project was submitted, so time gaps could be off by a year or two.
- **Coverage.**
  - The archive has BSc CSIT 6th-semester projects only from 2017 and 2019, so recent 6th-semester work is missing.
  - 101 of the 620 entries (16%) have no abstract, including the 2024 Hotel Booking Management System (349/374) and two 2024 booking-recommender projects (474, 475).
  - The full PDF reports are not in the dump; only file paths are.
  - So every "gap" means "not found in titles, abstracts or tags", not "proven absent".
- **Duplicates.** Four projects appear twice (349/374, 463/622, 453/614, 461/620). I treated each pair as one project. 349/374 share the same PDF path; the other pairs share a file name or title.
- **Overlap ratings.** The overlap levels (High/Medium/Low) are my own judgement from the abstracts. The TF-IDF scores were used only to cross-check the ranking and are not presented as similarity percentages.
- **My suggestions.** The algorithm ideas, the title, the evaluation plan and the pointer to Kaggle hotel-review datasets are my own general-knowledge advice, not findings from the archive. The report labels them as suggestions.

## Workarounds
- There is no MySQL or sqlite3 CLI, so I wrote `projecthub.py` to parse the dump into in-memory SQLite with the Python standard library. Nothing was installed.
- The Windows console crashed on non-ASCII characters in some titles; I set `PYTHONIOENCODING=utf-8`.
- One SQL query failed with an ambiguous column name; I fixed it with table aliases.
- There is no vector database or embedding model offline, so semantic retrieval was approximated with regex plus TF-IDF cosine. An embedding-based search might surface a few more loosely related projects.

## Deliberate choices
- I did not read the `eval_metadata.json` files; they belong to the test harness and could bias a baseline run.
- Author names, emails, roll numbers and PDF paths (which contain student names) are left out of all outputs.
- I did not publish an Artifact or write anything outside the outputs folder.
