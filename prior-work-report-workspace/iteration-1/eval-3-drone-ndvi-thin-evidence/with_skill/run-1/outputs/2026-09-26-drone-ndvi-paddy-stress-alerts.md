# Prior-work report: Drone NDVI crop-stress alerts for Terai paddy farmers

## 1. Proposed topic
Low-cost drones take aerial images of paddy fields in the Terai. NDVI, a vegetation index calculated from red and near-infrared light, is computed from those images to spot crop stress early, and farmers whose plots look stressed get an SMS alert. The intended users are paddy farmers. I read "compute NDVI" as meaning the drone camera must record near-infrared as well as red light. The proposal doesn't say which camera will be used or who will fly the drones.

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #206 DISEASE DETECTION IN PLANTS LEAF USING DEEP LEARNING | 2020 | Final Project | Medium | Same aim (early warning about crop health for farmers), but it classifies diseases from pictures of single leaves with a CNN, not aerial NDVI |
| #52 DISEASE IDENTIFICATION IN CROPS USING RULE BASED SYSTEM | 2017 | Project II | Low | The only archived project that mentions paddy. It diagnoses crop diseases from symptoms the user selects, with no imaging |
| #78 IMAGE ASSEMBLY USING IMAGE STITCHING | 2018 | Final Project | Low | Stitches overlapping photos into one image and mentions map-making, a step drone field surveys need. Not about agriculture |
| #237 Natural Disaster Tracker with NASA EONET and Google Map API using MERN | 2021 | Final Project | Low | The only project built on satellite-derived Earth-observation data, used for disaster alerts, not crops |
| #120 SMART HELMET FOR REAL TIME DETECTION AND REPORTING OF ACCIDENT | 2019 | Final Project | Low | Automatically sends an alert message to a phone number when a sensor reading spikes. Same alert pattern, used for road safety |
| #21 FIRST-HELP: AN APPLICATION THAT PROMOTES FIRST-AID INFORMATION, EMERGENCY SMS AND FITNESS CALCULATION. | 2017 | Final Project | Low | Sends SMS, but for first-aid emergencies |
| #215 Crowd Farming Platform with Weather Index Based Crop Insurance using Smart Contract | 2021 | Final Project | Low | Deals with weather risk to Nepali farmers' crops, through blockchain insurance rather than monitoring |
| #257 Gesture Based Drone Control Using Tensorflow | 2022 | Project I | Low | The only project with "drone" in its title. Its abstract describes gesture control of a 3D object in a web app, with no aerial imaging |

No close prior project found in the archive. Only #206 shares the proposal's aim, and each of the others shares just one ingredient.

## 3. Similarity analysis
**Verdict: not covered by past DWIT projects.** No archived project flies drones over crops, uses aerial or satellite images of fields, computes NDVI or any other vegetation index, or sends alerts to farmers by SMS or any other channel. The words NDVI, aerial, UAV, multispectral, spectral, vegetation, infrared, Terai (or Tarai), rice, irrigation and soil appear nowhere in the archive dump. "Paddy" appears only in #52.

Where there is overlap, it's in the aim, not the method:
- **#206 (Medium)** is the closest match. It also aims to catch crop health problems early and reduce farmers' losses, and describes itself as an early warning tool. But it identifies diseases from pictures of individual leaves, using a CNN trained on an open dataset covering 14 crop species. The proposal would instead survey whole paddy fields from the air and use NDVI to flag stress from any cause. The abstract doesn't say whether paddy is among the 14 species or how results reach farmers.
- **#52 (Low)** covers paddy diseases, but through a browser questionnaire where the user picks symptoms they have already seen. There is no imaging and no monitoring.
- The other projects each overlap on one ingredient: image stitching (#78), satellite-derived data (#237), automatic phone alerts (#120), SMS (#21) and weather risk to Nepali farmers' crops (#215). #257 matches only on a keyword: despite its title, its abstract describes a 3D object in a web app controlled by webcam gestures, with no physical drone or imaging.

The archive's other agriculture-themed projects deal with selling or managing produce (#284, #624/#465) or are a game (#243). #467, a portal for farmers offering "agricultural assistance", has no abstract, so its features can't be judged.

## 4. Evidence
> "Faster and accurate prediction of leaf diseases in plants could help in early treatment and reduce economical loss to the farmers." (#206, 2020)

> "Training of the models was performed with the use of an open dataset of more than 54,000 images of the plants of 14 crop species." (#206, 2020)

> "The proposed product can effectively identify different plant leaf diseases and can be used as an advisory or early warning tool for better cultivation of the plants." (#206, 2020)

> "In this paper, we discuss the implementation of a rule based expert system for diagnosing diseases in paddy, wheat and maize." (#52, 2017)

> "the user is presented with a list of questionnaires about the symptoms seen in the crops and system identifies which is the most likely disease" (#52, 2017)

> "The project can be implemented to generate the maps, panoramic images which cannot be captures by the normal camera in one image." (#78, 2018)

> "The information is extracted through satellite imagery which takes place in outer space." (#237, 2021)

> "the location with the SOS message is sent automatically to the SOS number when there is a spike in the sensor value" (#120, 2019)

> "First-Help also provides an Emergency SMS System in case of emergencies or critical injuries/cases when immediate help is needed to the user or around the user." (#21, 2017)

> "End goal of project is to create a web app which can control a 3D object using hand gesture fed from webcam." (#257, 2022)

> "Weather and volatile market demand for crops are the two biggest concerns for farmers in developing countries like Nepal." (#215, 2021)

## 5. Differences
- **vs #206:**
  - Input: aerial images of whole fields vs close-up pictures of single leaves.
  - Method: NDVI from red and near-infrared bands vs CNN classification of leaf images.
  - Output: a map of stressed patches and an early alert vs a disease name and remedy.
  - Crop and place: paddy in the Terai vs 14 unnamed crop species from an open dataset.
  - Delivery: SMS to farmers vs no delivery channel described in the abstract.

  #206 starts from a leaf that someone chose to photograph. The proposal would scan every plot on each flight.
- **vs #52:**
  - Input: automatic imaging vs symptoms the user enters in a browser.
  - Scope: flags stress from any cause, without waiting for a farmer to notice symptoms, vs only diseases already in its knowledge base (the abstract says it couldn't identify new ones).
  - Delivery: SMS pushed to farmers vs a web page the user visits.
- **vs the single-ingredient projects:**
  - #78 stitches ordinary photos and says nothing about aerial or multi-band images.
  - #237's abstract describes showing NASA EONET disaster data derived from satellite imagery, but doesn't say the project analysed imagery itself.
  - #120 and #21 send alerts about accidents and emergencies, not crops.
  - #215 insures crops against weather rather than monitoring them.
  - #257's abstract doesn't mention a physical drone.

## 6. Time gap
The archive runs from 2017 to 2026, but its only crop-health projects are from 2017 (#52) and 2020 (#206). Nothing on crop health has been archived in the six years since. The single-ingredient projects date from 2017 to 2022.

General context, not archive evidence: since 2020, drones and small multispectral cameras have become cheaper and more common. Free satellite imagery with red and near-infrared bands, such as Sentinel-2 at about 10 m resolution, is now widely used for NDVI. Open-source tools can also stitch overlapping drone photos into field maps automatically.

## 7. Potential gaps
In this archive, as far as its titles, tags and abstracts show:
- No project analyses crops from the air (by drone or satellite) or works at the scale of whole fields.
- No project computes NDVI or any other vegetation index, or handles near-infrared or multispectral data.
- Paddy appears only in #52's symptom questionnaire, and no project mentions the Terai or rice.
- No project sends alerts to farmers. SMS appears only outside agriculture, for example in #21.
- No crop-health project has been archived since 2020.

Uncertainty: abstracts are short, and records with no abstract, such as #467 ("agricultural assistance"), could include related features the archive doesn't show. The archive holds only DWIT's own past projects. NDVI-based crop monitoring is well established elsewhere (general context), so this report supports originality at DWIT, not worldwide. A short literature review would cover the wider question.

## 8. Improvement directions (suggestions)
- **Field-to-leaf pipeline (builds on #206):** use NDVI to flag stressed patches, then have the farmer photograph leaves only in those patches for a #206-style disease check. This clearly separates the project from #206 and gives the SMS something specific to say.
- **Actionable messages (builds on #52):** attach a small paddy rule base like #52's, so that an alert suggests what to check (water, nutrients, signs of disease) rather than only saying "stress detected".
- **Field maps (builds on #78):** #78's stitching, which matches keypoints with SURF, is a starting point for merging overlapping drone photos into one map of each field before computing NDVI.
- **Alert trigger (builds on #120 and #21):** #120 sends an alert automatically when a sensor value spikes. Do the same when a plot's NDVI drops below its own earlier readings or below its neighbours', and send short Nepali SMS that works on basic phones. SMS has been built at DWIT before (#21).
- **Validation (gap):** check alerts against field visits and report how many were correct and how early they came, just as #206 reported accuracy on a held-out test set (68.8%).
- **Camera choice (gap):** NDVI needs a near-infrared band, which ordinary drone cameras don't record (general technical context). Decide early between a near-infrared-capable camera and an RGB-only index as a fallback. No DWIT project covers this part, so there is nothing to reuse.

## 9. Possible new directions (suggestions)
- **Index-based crop insurance (extends #215):** use a plot's NDVI history as evidence for crop-loss claims, alongside #215's weather index.
- **Satellite plus drone (extends #237):** screen whole districts with free satellite NDVI, and fly drones only where it flags problems or when clouds block the satellite. Paddy grows during the monsoon, when cloud cover is heavy (general context).
- **Local-government view (extends #624):** #624 helps local governments track and forecast horticultural resources. Combining NDVI across many farms could give them early warning of poor paddy harvests.

## 10. Sources
- #206: DISEASE DETECTION IN PLANTS LEAF USING DEEP LEARNING (2020, Final Project), by Nischal Rimal
- #52: DISEASE IDENTIFICATION IN CROPS USING RULE BASED SYSTEM (2017, Project II), by Dipesh Poudel
- #78: IMAGE ASSEMBLY USING IMAGE STITCHING (2018, Final Project), by Yunish Shakya
- #237: Natural Disaster Tracker with NASA EONET and Google Map API using MERN (2021, Final Project), by Nishad Bijukchhe
- #120: SMART HELMET FOR REAL TIME DETECTION AND REPORTING OF ACCIDENT (2019, Final Project), by Anmol Thapa
- #21: FIRST-HELP: AN APPLICATION THAT PROMOTES FIRST-AID INFORMATION, EMERGENCY SMS AND FITNESS CALCULATION. (2017, Final Project), by Ronit Pradhan
- #215: Crowd Farming Platform with Weather Index Based Crop Insurance using Smart Contract (2021, Final Project), by Aabiskar Pandey
- #257: Gesture Based Drone Control Using Tensorflow (2022, Project I), by Aayam Ojha

Other agriculture-themed projects checked (not about crop monitoring):
- #284: E-Commerece Web Application For Agricultural Products Using Mern Stack (2022, Project I), by Sairose Shrestha
- #624: A CENTRALIZED HUB FOR HOLOSTIC MONITORING AND OPTIMIZED TRANSACTION OF HORTICULTURAL RESOURCES (2024, Final Year Project), by Shabda Shrestha. Probably uploaded twice: #465, A Centralized Hub for Holistic Monitoring and Optimized Transaction of Horticultural Resource (2024, Final Year Project), by Saurav Dhakal, Shabda Shrestha, has a near-identical title, the same year and a shared author. #465 has no abstract (title only).
- #467: Agrimarket Nepal: A portal for farmers for agricultural assistance and exposure amongst the consumers (2024, Final Year Project), by Sharad Sharma. Title only, no abstract.
- #243: 2D Farming Role Playing Game In Unity (2021, Final Project), by Sanjil Shrestha

Searched 620 archived projects (2017-2026) with queries: "paddy rice crop stress health agricultur farm field yield plant disease"; "drone aerial uav imag ndvi multispectral satellite remote sensing vegetation index"; "farmer sms alert notif terai nepal rural early warning"; "image imagery satellite remote sensing geographic gis map spectral camera"; "smart agricultur irrigation soil moisture sensor greenhouse iot crop monitor"; "sms gateway text message alert notif sparrow twilio mobile phone"; "pest insect weed fertiliz weather crop recommend wheat maize vegetable tomato potato leaf"; "paddy"; "infrared thermal green color colour segment classif land cover health"; "flood drought landslide climate hazard early warning disaster"; "agricultur farmer farming crop harvest cultivat"; "drone"; "sms"; "stress yield"; "nepal farmer early detect monitor". Absent terms were also checked with a direct word search of the dump.
