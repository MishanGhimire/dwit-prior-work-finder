# User notes

- **The proposal is one sentence.** No proposal document exists in `D:\RAG`, so I treated the description in the message as the whole proposal. If the real proposal names datasets, scope or target sites, re-check the Differences section against it.
- **"Past DWIT projects" means the ProjectHub dump** at `D:\RAG\sql\projecthub26maydump.sql`: 620 records, archive years 2017–2026.
  - The full-report PDFs referenced in `content_path` are not available locally, so every comparison is based on the abstract and tags.
  - "Not Nepali" or "no transformer" means "not stated in the abstract or tags", not "confirmed from the full report".
- **No MySQL/MariaDB server was available.** I wrote a small parser that loads the dump into in-memory SQLite (`query_projecthub.py`, saved in this folder). Its row count (620 projects) matches the raw dump.
- **No embedding model was installed** (no torch, transformers or sentence-transformers). So the search was keyword plus TF-IDF, not the semantic vector search the project brief describes. To make up for this I used broad synonym lists and manual title scans.
- **The 2024 batch is mostly title-only.** 101 of its 154 records have no abstract. #456 ("News Portal with Sentiment Analysis") and #466 (stock prediction plus news sentiment) might be related, but I couldn't assess them.
- **How years were assigned.** Year = the archive folder year in `content_path`. It matched the authors' graduation year for every cited project. Upload timestamps (`created_at`) were not used.
- **Data-quality problems I worked around:**
  - duplicate uploads (#80 and #639 are the same project; #29 and #133 have near-identical abstracts but different authors)
  - encoding errors in some titles and tags (#198 "NAÃVE" is shown corrected as "NAÏVE")
  - #134 has no file name in its path
  - noisy tags (for example "E-mail Classification" on news projects), which I ignored
- **Overlap levels (High / Medium / Low) are my judgement**, not computed percentages.
- **Some suggestions name things from outside the archive:** Nepal Fact Check, South Asia Check, NepBERTa, and Nepal's official register of online media. These come from general knowledge and were not checked online, so the report marks them "verify".
- **The report was not published as a claude.ai artifact**, because the task limited outputs to this folder.
- **Privacy.** I left author names and emails out of the report. I kept the archive file paths, which include some students' first names, because they let a reader trace each claim back to its record.
