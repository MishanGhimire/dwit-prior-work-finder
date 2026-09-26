**Short answer: nothing like this has been done at DWIT, as far as the archive shows.** I searched all 620 ProjectHub projects (2017-2026) using 15 different queries. None of them uses drones or aerial/satellite images of crops, computes NDVI or any other vegetation index, or sends alerts to farmers. The words NDVI, aerial, multispectral, vegetation, Terai and rice don't appear anywhere in the archive.

- **8 related projects, none of them close.**
  - The closest is **#206 Disease Detection in Plants Leaf Using Deep Learning (2020), rated Medium.** It has the same goal (early warning about crop health for farmers), but it classifies diseases from close-up leaf photos with a CNN rather than using aerial NDVI of whole fields.
  - #52 (2017) is the only project that mentions paddy. It's a rule-based questionnaire where the user picks symptoms.
  - The other six each share just one piece of your idea: image stitching, satellite data, phone or SMS alerts, or weather risk to farmers' crops.
  - #257 "Gesture Based Drone Control" sounds relevant, but its abstract describes a web demo that controls a 3D object, not a real drone.
- **Most useful suggestion:** build it as a field-to-leaf pipeline. NDVI flags stressed patches, a #206-style leaf check runs only in those patches, and the SMS tells the farmer what to check. That builds on earlier DWIT work and clearly sets your project apart from it.
- **Two caveats for your supervisor:**
  - This shows the idea is original at DWIT, not worldwide. Drone NDVI crop monitoring is well established elsewhere, so a short literature review is still worth doing.
  - NDVI needs a camera that records near-infrared, and ordinary low-cost drone cameras don't. Settle the camera choice early.

Report: `D:\RAG\prior-work-report-workspace\iteration-1\eval-3-drone-ndvi-thin-evidence\with_skill\run-1\outputs\2026-09-26-drone-ndvi-paddy-stress-alerts.md`
