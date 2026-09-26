# User notes

- **Report location:** as instructed, the report is saved in this outputs folder instead of `D:\RAG\reports\`. The checker was run on this copy.
- **Assumed operating model:** I assumed the project team or a local operator flies the drone, and farmers only receive SMS. The message didn't say. This is stated in section 1 of the report.
- **Camera not specified:** "low-cost drone" doesn't say which camera it carries. NDVI needs a near-infrared band that ordinary RGB drone cameras lack. I raised this as a feasibility suggestion (section 8) rather than assuming a camera.
- **Judgment call on #52:** I rated it Medium, not Low. It is the only paddy project and shares the goal of identifying crop health problems, but nothing technical: it is a symptom questionnaire. A stricter reader could call it Low. The "not covered" verdict holds either way.
- **Title-only record:** #467 (Agrimarket Nepal, "agricultural assistance" for farmers) has no abstract, so I can't rule out that it offers some crop advice. The report flags this rather than dismissing it.
- **Duplicate upload:** #624 and #465 are one project uploaded twice, with different author lists (#465 adds Saurav Dhakal). Both are listed as the script prints them.
- **Lexical search limits:** I ran ten keyword queries, including Nepali farming words. A project described in unexpected wording could still be missed.
- **General context:** some statements come from general knowledge, not the archive, and are labeled "general context" in the report. These are: Sentinel-2's free 10 m red and near-infrared bands, monsoon cloud limiting optical satellites, OpenDroneMap, cheaper NIR and multispectral cameras, Nepal's drone-permission rules, and drone NDVI being established in the wider literature. I did not check them against external sources in this run.
- **File outside the outputs folder (not written by me):** the first search printed a lot, so the tool harness saved its output to its own temporary tool-results file, and I read it from there. I created or changed no files outside the outputs folder; the skill's `__pycache__` timestamps predate this run.
