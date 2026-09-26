## Eval Prompt

Our supervisor wants an originality check before approving this: low-cost drones capture aerial images of paddy fields in the Terai, we compute NDVI to spot crop stress early, and farmers get an SMS alert. Has anything like this been done at DWIT? Please do the prior-work analysis.

## Steps

1. Read `.claude/skills/prior-work-report/SKILL.md`, the bundled `scripts/search_projects.py` and `scripts/check_report.py`, and the project `CLAUDE.md`. Listed `sql/` (a single dump: `projecthub26maydump.sql`) and the empty outputs folder. I did not open the eval metadata, judgments or `evals.json` files.
2. Decision: the message names the problem (early crop stress in Terai paddy), the users (farmers) and the approach (drone imagery, NDVI, SMS), so I asked no clarifying question and stated my reading in section 1.
3. Searches. Every command was `python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql "<query>" --top N`:
   - `"paddy rice crop field stress farm agricultur terai" --top 25`: #52 (paddy/wheat/maize disease expert system), #206 (leaf-disease CNN), #215 and agri-market projects. No matches for rice, farm or terai.
   - `"drone aerial satellite remote sensing ndvi vegetation multispectral imagery" --top 15`: only #257 (gesture "drone" control of a 3D object) and #237 (NASA EONET disaster tracker). No matches for aerial, ndvi, vegetation or multispectral.
   - `"farmer sms alert notif message early warning" --top 15`: SMS and alerts appear only in other domains (#21 first-aid, #120 accident helmet, exam systems); #206 again.
   - `"plant leaf crop disease pest detect image classif health" --top 15`: only #206 and #52 are about crops; the rest are medical or face imaging.
   - `"crop yield predict soil moisture irrigation weather sensor iot greenhouse" --top 15`: no soil, moisture, irrigation or greenhouse; the IoT hits are non-agricultural.
   - Key terms on their own, to confirm the "not covered" direction: `"ndvi uav unmanned quadcopter aerial multispectral hyperspectral infrared spectral vegetation geospatial gis terai paddy rice drone" --top 10`. Everything is absent except drone (#257), paddy (#52) and gis (#213, pet tracking, irrelevant).
   - `"krishi kisan khet dhan agro smart farming precision harvest cultivat livestock" --top 12`: Nepali farming words, precision and livestock are all absent.
   - `"forest land cover segment region change map green index pixel" --top 12`: nothing on land-cover or aerial mapping.
   - `"yield" --top 5`: one unrelated hit (#207, speech summarizer), so there are no crop-yield projects.
   - `"wheat maize potato vegetable fruit fertiliz pesticid seed harvest agricultur" --top 12`: no new agriculture projects (#98 matched "fruitful" and is irrelevant; checked with `--ids 98`).
4. Duplicate check: searched each candidate's title with `--top 4`. #624 and #465 are the same 2024 project uploaded twice (#465 is title only, and its author list adds Saurav Dhakal). #21 and #53 are different project types (Final Project vs Project II), so not a duplicate; #53 is not cited.
5. Full records: `search_projects.py sql/projecthub26maydump.sql --ids 206,52,215,237,120,21,257,467,624,465,284`.
6. Relevance decisions:
   - Medium: #206 (same goal, image-based, early-warning framing, but leaf close-ups and CNN) and #52 (the only paddy project, but a symptom questionnaire).
   - Low (one shared ingredient): #237 (satellite-derived alerts), #215 (farmers and crop risk), #120 (sensor-triggered alert), #21 (emergency SMS), #467 (title-only farmer portal), #624/#465 (agri supply monitoring), #284 (agri marketplace), #257 (the word "drone" only).
   - No High match.
   - Verdict: not covered, resting on the consistent absence of the key terms. Thin evidence and title-only records are stated as such.
7. Wrote the report to the outputs folder instead of `reports/`, as instructed: `2026-09-26-drone-ndvi-paddy-stress.md`.
8. `python .claude/skills/prior-work-report/scripts/check_report.py sql/projecthub26maydump.sql prior-work-report-workspace/iteration-2/eval-3-drone-ndvi-thin-evidence/with_skill/run-1/outputs/2026-09-26-drone-ndvi-paddy-stress.md` printed "OK: no problems found" on the first run.
9. Extra in-memory checks, with no files written:
   - Altered each evidence quote and confirmed the checker catches all 12.
   - Confirmed that the IDs cited in the body match the IDs in Sources exactly.
   - Confirmed that the inline #215 quote and the #467 title are verbatim.
   - Confirmed that the scripts' `__pycache__` was not rewritten.
10. Wrote `chat_reply.md`, `transcript.md` and `user_notes.md`.
