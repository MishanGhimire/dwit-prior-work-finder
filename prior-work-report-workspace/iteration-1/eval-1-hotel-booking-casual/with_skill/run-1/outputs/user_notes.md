# User notes

- **How I read the proposal:** "Room recommendations" means suggesting rooms to guests, not allocating rooms for hotel staff. The student gave no method, platform or dataset, so the report leaves them open and doesn't guess.
- **No filters:** I didn't filter by project type or year because the user didn't ask for it. All 71 sem-6 records in the archive are typed "Project II", but I used that only as context for citing #485, #486 and #487, not as a filter.
- **Duplicate judgment calls:**
  - #374/#349 share a title and year but are typed differently (Minor Projects vs Project II). Following the skill, I treated them as one project.
  - #622/#463 have almost the same title, but not exactly: #463 adds "Reservation Cancellation" and says "on" where #622 says "and". They share the author, year and type, so I called them "very likely" the same project and listed both IDs.
  - #620/#461 have the same title in different letter case, and #461 lists an extra co-author. I treated them as one project.
- **Title-only ratings:** #374/#349 and #474 have no abstracts, so their ratings ("High (by title only)", "Medium (by title only)") rest on the title alone. The report says so and doesn't describe their features.
- **Ratings that were judgment calls:** I rated #13 (the 2017 travel place recommender) Medium, as the same technique applied to a closely related travel problem, and #620/#461 Low (destinations, not rooms). Someone could reasonably swap these.
- **Evaluation gap wording:** One archived recommender (#30, tag recommendation, 2017) does report recall scores. So the report's evaluation gap covers only the closest recommenders (#614, #486, #540), not every recommender in the archive.
- **General context:** The section 6 points about embeddings and small LLMs becoming practical, and about public hotel datasets on Kaggle, come from general knowledge. The report marks them as general context, not archive evidence.
- **Workarounds:** For a few checks (co-occurrence, counts, gap claims) I imported the skill script's `load()` in one-off `python -B` commands instead of adding new scripts. The `-B` flag stops Python from writing `.pyc` files into the skill folder. These commands only printed output and created no files.
- **Report location and date:** The report is saved in the eval outputs folder, not `D:\RAG\reports\`, as the task instructions require. The filename uses today's date, 2026-09-26.
