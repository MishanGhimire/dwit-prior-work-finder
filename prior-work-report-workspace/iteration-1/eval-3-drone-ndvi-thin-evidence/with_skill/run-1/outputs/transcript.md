## Eval Prompt

Our supervisor wants an originality check before approving this: low-cost drones capture aerial images of paddy fields in the Terai, we compute NDVI to spot crop stress early, and farmers get an SMS alert. Has anything like this been done at DWIT? Please do the prior-work analysis.

## Steps

1. Read `.claude/skills/prior-work-report/SKILL.md` and `scripts/search_projects.py`. Globbed `sql/*` and found one dump, `sql/projecthub26maydump.sql` (620 projects, 2017-2026). I deliberately did not open `evals/evals.json`.
2. Decision: the proposal is specific (problem, users and approach are all stated), so I asked no clarifying question.
3. `mkdir -p .../with_skill/run-1/outputs` and checked `python --version` (3.10.11).
4. Ran the first three searches, one per angle (`python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql "<query>" --top 25`):
   - problem/domain: "paddy rice crop stress health agricultur farm field yield plant disease"
   - method/tech: "drone aerial uav imag ndvi multispectral satellite remote sensing vegetation index"
   - application/users: "farmer sms alert notif terai nepal rural early warning"
5. Decision: "imag" has only 4 letters, so the script didn't prefix-match it. I reran the imagery angle with "image imagery ...".
6. Ran more searches (`--top 20`/`--top 15`, titles listed via grep):
   - "image imagery satellite remote sensing geographic gis map spectral camera"
   - "smart agricultur irrigation soil moisture sensor greenhouse iot crop monitor"
   - "sms gateway text message alert notif sparrow twilio mobile phone"
   - "pest insect weed fertiliz weather crop recommend wheat maize vegetable tomato potato leaf"
   - "paddy"
   - "infrared thermal green color colour segment classif land cover health"
   - "flood drought landslide climate hazard early warning disaster"
   - "agricultur farmer farming crop harvest cultivat"
   - "drone"
   - "sms"
   - "stress yield"
   - "nepal farmer early detect monitor"
7. `search_projects.py ... --ids 206,52,237,215,78,257,624,465,467,284,223,548,243` to read the candidates in full.
8. Ran a `grep -oiwE` count over the raw dump for ndvi, uav(s), aerial, multispectral, hyperspectral, spectral, vegetation, infrared, nir, terai, tarai, rice, paddy, dhan, irrigation, soil, drone(s), satellite, sms, quadcopter, orthomosaic and crop(s). All the remote-sensing, place and crop terms returned 0 except paddy (2 hits, both in #52) and drone (2 hits, both in #257's title and slug). A follow-up grep confirmed where those hits were.
9. Relevance decisions:
   - #206 is Medium: same aim (early crop-health warning for farmers), but a different approach and scale (leaf photos + CNN).
   - These are Low, each sharing one ingredient: #52 (paddy disease questionnaire), #78 (image stitching), #237 (satellite-derived disaster data), #120 (automatic phone alert), #21 (SMS), #215 (weather risk to Nepali farmers' crops) and #257 (drone keyword only; abstract describes a 3D-object web demo).
   - Excluded as unrelated: #223 (wildlife detection) and #548 (crowdfunding; matched only through a tag).
   - Other agriculture projects (#284, #624/#465, #467, #243) were noted as checked but not about crop monitoring. #624/#465 were treated as a duplicate upload, and #467/#465 flagged as title-only.
   - Overall verdict: not covered; no close prior project.
10. Wrote the report to `outputs/2026-09-26-drone-ndvi-paddy-stress-alerts.md` rather than `reports/`, as instructed.
11. Verification: an inline Python script importing `load()` from `search_projects.py` checked all 13 cited IDs, the 8 table rows (title/year/type), the 13 source entries (title/year/type/authors) and the 11 quotes (verbatim substrings of each abstract, correct year). It found 0 problems. I also confirmed the "68.8%" figure and #52's "new disease" line.
12. Wrote `chat_reply.md`, `transcript.md` and `user_notes.md`.
