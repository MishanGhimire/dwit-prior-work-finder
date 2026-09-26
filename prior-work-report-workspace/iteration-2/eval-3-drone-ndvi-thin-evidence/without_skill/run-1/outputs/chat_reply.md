**Short answer: no.** Nothing like this is in DWIT's ProjectHub archive. I searched all 620 records (2017–2026). No project uses drones for imaging, computes NDVI or any vegetation index, processes remote-sensing imagery, targets the Terai, or sends crop alerts to farmers. The words NDVI, UAV, multispectral, remote sensing, vegetation and Terai don't appear anywhere in the dump.

**Closest prior work (each covers one piece only):**
- **[206] Disease Detection in Plants Leaf Using Deep Learning (2020):** a CNN on close-up leaf photos, 68.8% test accuracy, pitched as an "early warning tool". It is the closest in goal, but it works on single leaves rather than aerial field imagery and sends no alerts.
- **[52] Disease Identification in Crops Using Rule Based System (2017):** diagnoses paddy, wheat and maize diseases from a symptom questionnaire. It is the only project that mentions paddy, and it uses no imaging.
- **[120] Smart Helmet (2019) and [21] First-Help (2017):** a sensor or user event triggers an automatic SOS/SMS. These show the alerting part has been done, but never for farmers.
- **[257] "Gesture Based Drone Control" (2022):** the only record with "drone" in it, but its abstract describes moving a 3D object in a web app with webcam gestures, with no aerial imaging.

**Verdict:** similarity is low and originality within the archive is high. I'd call it approvable, with three conditions:
1. **Check [467] Agrimarket Nepal (2024).** It is a farmer "agricultural assistance" portal whose abstract in the archive is just "-", so I couldn't see what it does. Someone should open the full report.
2. **Cite [206], [52] and [120] in the proposal** and state what's new: aerial capture, spectral index, field-scale maps, proactive detection, and alerts to farmers.
3. **Confirm the camera captures near-infrared.** True NDVI needs a NIR band, and a standard RGB drone camera can't produce it.

**How much to trust this:** the evidence is thin. The dump only has titles, abstracts and tags, not the full reports, and 111 of the 620 records have placeholder abstracts. This checks DWIT's archive only; it isn't a literature review. Drone-NDVI crop monitoring is well studied elsewhere, so the originality here is local, not global.

Files are in `prior-work-report-workspace\iteration-1\eval-3-drone-ndvi-thin-evidence\without_skill\run-1\outputs\`:
- `prior_work_report.md`: the full report for your supervisor, with quoted evidence, differences, time gaps, research gaps and suggested directions. All 23 quotes were checked word for word against the archive.
- `search_archive.py`: re-runs the search.

Want it as a shareable page for your supervisor? Say so.
