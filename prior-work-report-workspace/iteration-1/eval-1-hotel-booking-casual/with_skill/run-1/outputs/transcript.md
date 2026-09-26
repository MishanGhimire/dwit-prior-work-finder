## Eval Prompt

hey, im in 6th sem bsc csit and thinking of doing a hotel booking system with room recommendations for my project. has something like this been done before at dwit? what could i do differently so its not just a copy

## Steps

1. Read `D:\RAG\.claude\skills\prior-work-report\SKILL.md` and globbed the skill folder, which contains `scripts/search_projects.py` and its test file. I did not open `evals/evals.json` or `eval_metadata.json`, since they aren't needed for the task.
2. `ls` on `D:\RAG\sql` found one dump, `projecthub26maydump.sql`, so I used it. I also listed the project root and the output folder (`outputs/` was empty) and ran `python --version` (3.10.11).
3. Read `search_projects.py` to understand the BM25 ranking, prefix matching, how years are taken from the upload path, and how title-only records are shown.
4. **Decision:** the idea is specific enough, so I didn't ask a question. I read "room recommendations" as suggestions shown to guests, left the method and platform open, and applied no `--type`/`--from`/`--to` filters because the user didn't ask for any.
5. **Search 1 (problem/domain):** `python ".claude/skills/prior-work-report/scripts/search_projects.py" sql/projecthub26maydump.sql "hotel booking reserv room accommodat hospitali lodge" --top 25` returned 40 matches. Key hits: #554, #622/#463, #493, #499, #374/#349, #525, #614, #636, #474.
6. Ran the same query with `--top 40 | grep -A1 "^#" | tail` to scan matches 26-40 (#318, #185, #167, #608, #611). None was closer than the earlier hits.
7. **Search 2 (method):** `... "recommend collaborative filtering content personali preference rating similarity" --top 30` returned 153 matches, with recommenders in many domains (#13, #56, #540, #614, #485, #486, #487, #279, ...).
8. **Search 3 (application/users):** `... "travel touris tourist guest trip destination homestay stay itinerar" --top 25` found no matches for "guest". Hits: #318, #185, #493, #620/#461, #167.
9. **Search 4 (combined):** `... "hotel room accommodat recommend suggest" --top 12`. Every top hit was either booking-only or recommendation-only.
10. **Co-occurrence check:** a one-off `python -B` snippet imported the script's own `load()` (no files written) and listed records whose title, tags or abstract contain both lodging terms and recommendation terms. The only hits were incidental: #167, #323, #493 and #618. **Decision:** room recommendation for hotels is "not covered" in this archive.
11. **Searches 5-7, to ground the suggestions:**
    - `"review sentiment aspect feedback opinion hotel"`: #636 is the only hotel sentiment project.
    - `"price pricing dynamic fare predict demand forecast cancel"`: #343, #608 and #362/#387. No hotel pricing project.
    - `"cold start hybrid context location aware implicit"`: no match for "implicit", and nothing specific.
12. **Full records:** ran `--ids 474,451,608,13,56,540,485,486,487,461,620,463,622,349,374` and `--ids 30,279,343,525,540,636,614,499,493,554` to confirm titles, years, types and authors, and to copy exact quotes.
13. **Counts** (`python -B`): 38 of 620 titles contain "recommend"; 105 records are title-only; all 71 sem-6 records are typed "Project II". I also listed every title containing a lodging word.
14. **Checks behind the gap claims** (`python -B`, read-only):
    - "cold start" / "new user": only #279 (movies), plus #58, which is incidental.
    - recommend + availab: all incidental.
    - recommend + slot/capacity/nights/check-in: none.
    - lodging + price: none.
    - Recommender abstracts that report metrics: only #30 (a tag recommender); #22 and #186 are incidental. I therefore worded the evaluation gap to cover only the closest recommenders (#614, #486, #540).
15. **Relevance decisions:**
    - High: hotel/room booking projects #554, #493, #499 and #374/#349 (rated on title only).
    - Medium: #622/#463 (hotel booking plus ML for cancellations), #614 and #474 (booking plus recommender; #474 on title only), #13 (travel collaborative filtering).
    - Low: #620/#461, #540, #525, #636.
    - Cited for one technique only: #485, #486, #487, #279, #608, #343.
    - Duplicates: #374/#349 (same title and year, different types), #620/#461 (same title), and #622/#463 (almost the same title, with the same author, year and type), which I describe as "very likely" a duplicate.
16. Wrote the report to `outputs/2026-09-26-hotel-booking-room-recommendations.md`, not `reports/`, as the task instructions require.
17. **Pre-save verification** (a `python -B` heredoc, read-only):
    - All 15 quotes are verbatim, with the correct IDs and years.
    - Every title, year and type in the table and in Sources matches the archive.
    - All 21 cited IDs appear in Sources and exist in the archive.
    - The check flagged the #374/#349 author field, but that was a parsing artifact: the line mentions #374 twice. A direct recheck confirmed the title, type and author are all correct.
18. Wrote `chat_reply.md`, `transcript.md` and `user_notes.md` in the same outputs folder.
