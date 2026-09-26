## Eval Prompt

hey, im in 6th sem bsc csit and thinking of doing a hotel booking system with room recommendations for my project. has something like this been done before at dwit? what could i do differently so its not just a copy

## Steps

1. Read `.claude/skills/prior-work-report/SKILL.md`, the bundled `scripts/search_projects.py` and `scripts/check_report.py`, and `CLAUDE.md`.
2. Listed `sql/` (one dump, `projecthub26maydump.sql`, so that is the newest) and the eval folder. Decision: did not open `eval_metadata.json` or the `without_skill` outputs, so the run stays independent.
3. Decision: the idea is specific enough (hotel booking plus room recommendations), so no clarifying question. No `--stream`/`--type`/year filters, because the user did not ask for them; BCA projects stay in.
4. Searches, each `python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql "<query>" --top N` (620 projects, 2017-2026):
   - problem/domain: "hotel booking reserv room accommodat guest" (--top 25). Found #554, #499, #493, #622/#463, #349/#374, #525, #614.
   - method: "recommend collaborat filter content similar prefer personaliz" (--top 30). Many recommenders in other domains; relevant ones were #13, #540, #611.
   - tourism/stay: "homestay hostel lodge resort motel stay tourism tourist travel trek" (--top 25). Found #318, #185, #620/#461, #167, #330.
   - rentals: "rent rental property apartment flat house landlord tenant listing" (--top 20). Found #475, #255, #307, and #453 (duplicate of #614).
   - combined: "booking reserv recommend suggest" (--top 25). Confirmed no booking project describes room recommendations.
   - key terms alone, to confirm the "not found" part: "hotel hospitality" (--top 30). Only 9 matches, and I read all of them; none recommends rooms.
   - reviews: "review rating sentiment feedback opinion aspect" (--top 15). Only #636 is hotel-related.
   - pricing: "price pricing dynamic demand forecast predict occupancy season" (--top 15). "occupancy" is never used; dynamic pricing only in #608 (ride sharing).
   - location/amenities: "hotel room location nearby geolocat map distance budget amenit" (--top 15). "amenit" is never used; found #57.
   - duplicates check for title-only records: "wheels demand car rental movie ticket cinema seat" (--top 12). No abstract-bearing duplicates of #475/#474.
   - technique gaps: "cold start hybrid matrix factoriz knowledge constraint context aware" (--top 12). "factoriz" is never used.
   - hotel operations wording: "checkin checkout inn reception front desk housekeep vacancy availab" (--top 12). No new hotel projects.
   - single-term confirmations: "homestay" (only #185), "overbook" (only #480, flights), "cancel", "embedding semantic", "chatbot hotel" (--top 6 each).
5. Ran `search_projects.py ... --ids 57,608,475,474,453,461,451,457` and then `--ids` for all 22 IDs to be cited, to copy exact quotes, titles, years, types and authors.
6. Ran a one-off `python -c` that imports `load` from `search_projects.py` to count projects by stream/type/semester. Decision: semester labels are inconsistent ("Project II" appears at sem 3, 5 and 6), so I did not equate any prior project type with the student's 6th-semester project.
7. Decisions on quirks: treated #349/#374 (same title/author/year) and #620/#461 (same title/year) as duplicate uploads. Also treated #622/#463 and #614/#453 (near-identical titles, same author and year) as duplicates, with hedged wording. Made only title-level claims for title-only records (#349/#374, #463, #453, #475, #474, #461).
8. Relevance: High for #554, #493 and #349/#374 (these cover the booking half). Medium for #499, #622/#463, #614/#453, #475 and #474. Low for background items. Verdict: partly covered. Booking is covered, and booking plus a recommender is common in other domains, but hotel room recommendation was not found.
9. Wrote the report to `outputs/2026-09-26-hotel-booking-room-recommendation.md` (the eval's output folder instead of `reports/`, as instructed).
10. `python .claude/skills/prior-work-report/scripts/check_report.py sql/projecthub26maydump.sql <report>` printed `OK: no problems found`.
11. Self-review against the abstracts found three over-strong gap claims. Gap 5 missed that #493 mentions "fluctuating tourist demand". Gap 3 said reviews feed recommendations "only" for restaurants, which claims too much about the whole archive. Gap 7 said no project matches rooms on "room features", which the rental filtering projects contradict. Reworded these and the two suggestions that depended on them. Re-ran the checker and it printed `OK: no problems found`.
12. Wrote `chat_reply.md` (4 lines, about 108 words), this transcript, and `user_notes.md`.
