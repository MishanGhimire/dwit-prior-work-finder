# User notes

- **Save location:** the report is in the eval `outputs/` folder rather than `D:\RAG\reports\`, as the run instructions asked. The filename uses today's date (2026-09-26).
- **No clarifying question asked.** I assumed the target is a DWIT student project, the users are Terai paddy farmers, and "compute NDVI" implies a camera that records near-infrared. The proposal doesn't name a camera, so the report flags this as a feasibility point rather than assuming one.
- **#206 rated Medium, a judgment call.** It shares the aim (early crop-health warning for farmers) but not the method (leaf photos + CNN vs aerial NDVI). It could arguably be Low. The "not covered" verdict holds either way.
- **#624 / #465 treated as one project uploaded twice.** Their titles differ slightly ("HOLOSTIC ... RESOURCES" vs "Holistic ... Resource") and so do their author lists (#465 adds Saurav Dhakal). Both are from 2024, both are Final Year Projects, and they share an author, so I listed both IDs. Neither is central to this report.
- **Title-only records** (#467 "agricultural assistance" portal, #465) can't be judged. The report says so rather than guessing.
- **#257 "Gesture Based Drone Control":** the abstract describes only a web demo that controls a 3D object and never mentions a physical drone. I reported what the abstract says and didn't infer more.
- **#237:** the abstract says its data comes from satellite imagery, but not whether the project processed any imagery itself. The report states that uncertainty.
- **General-context statements** are from general knowledge, not the archive, and are marked "general context" in the report:
  - drones and multispectral cameras have become cheaper;
  - Sentinel-2 offers about 10 m red/NIR imagery;
  - NDVI needs a near-infrared band;
  - paddy season coincides with monsoon cloud cover;
  - drone NDVI monitoring is well established outside DWIT.

  No external project or paper is cited.
- **Search quirk:** the script reported `no matches for: farm` only because 4-letter words match exactly, and "farmer" and "farming" do appear. So I didn't list "farm" as absent. The absent terms quoted in the report were double-checked with a word-boundary grep of the raw dump.
- **I didn't open `evals/evals.json`** in the skill folder, to avoid seeing expected answers.
