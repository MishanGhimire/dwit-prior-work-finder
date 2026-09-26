# Prior-Work Report: Drone NDVI Crop-Stress Alerts for Terai Paddy Farmers

- **Prepared:** 2026-09-26
- **Archive searched:** DWIT ProjectHub database dump `sql/projecthub26maydump.sql`: 620 project records (579 distinct titles), 2017–2026
- **Scope:** DWIT archive only. This is not an external literature review.
- **Citation format:** `[ID]` is the ProjectHub record ID (`projects.id`). Quotes are verbatim from the archived abstracts.

---

## 1. Verdict for the supervisor

| Question | Answer |
|---|---|
| Has this been done at DWIT? | **No.** No archived project uses drones to capture images, computes NDVI (or any vegetation index), processes remote-sensing imagery, focuses on the Terai, or sends crop alerts to farmers. |
| Closest prior work | Fragments only: crop-disease detection from leaf photos **[206]** (2020); symptom-questionnaire diagnosis for paddy, wheat and maize **[52]** (2017); automated SOS or SMS alerts outside agriculture **[120]** (2019), **[21]** (2017). |
| Similarity | **Low.** No record substantively covers more than one of the five components defined in section 2. The best lexical match for the whole proposal scored 0.13 on a 0–1 scale ([215], a blockchain crop-insurance platform). |
| Originality within the archive | **High.** |
| How strong is the evidence? | **Thin.** Only titles, abstracts and tags could be searched, because the full reports are not in the dump. 111 of 620 records have placeholder abstracts ("-", "NULL", or the title repeated). One farmer-related record has no abstract at all: **[467] Agrimarket Nepal** (2024). |

**Recommendation:** approvable on originality grounds, with three conditions:
1. Open the full report of [467] before signing off.
2. The proposal cites [206], [52] and [120] as prior work and says what is new compared with each one.
3. The student confirms the drone camera captures near-infrared. True NDVI needs a NIR band, and an ordinary RGB drone camera can't produce one (see S5).

---

## 2. Proposed topic (restated)

Low-cost drones capture aerial images of paddy fields in the Terai. NDVI is computed from the imagery to detect crop stress early, and affected farmers receive an SMS alert.

For matching, the proposal was split into five components:

| Code | Component |
|---|---|
| C1 | Drone / UAV aerial image capture (low-cost) |
| C2 | NDVI / vegetation-index computation (spectral imaging, near-infrared) |
| C3 | Early detection of crop (paddy) stress |
| C4 | Terai geographic focus |
| C5 | SMS alerts to farmers |

---

## 3. Component coverage in the DWIT archive

| Component | Closest DWIT evidence | Coverage |
|---|---|---|
| C1 Drone aerial capture | [257] uses "drone" only in its title. Its abstract describes a web app where a 3D object is moved by webcam hand gestures, with no aerial imaging and no mention of drone hardware. [78] (image stitching) is a related technique. | **None** |
| C2 NDVI / vegetation index | No record mentions NDVI, vegetation index, multispectral, near-infrared or remote sensing. [237] displays satellite-derived disaster events from the NASA EONET API but does no image analysis. | **None** |
| C3 Crop stress detection | [206] detects disease from leaf photos with a CNN. [52] diagnoses paddy, wheat and maize diseases through a symptom questionnaire. Both cover disease at single-leaf or farmer-reported level, not stress across a whole field. | **Partial** |
| C4 Terai focus | No record mentions the Terai or a Terai district in an agricultural context. The only Terai-district hit is [575], a Unity game set in the Chitwan forest. | **None** |
| C5 SMS alerts to farmers | [120] sends an automatic SOS message with location. [21] has an emergency SMS feature. [252] sends SMS through a cloud platform. None is for farmers or triggered by crop data. | **Partial** (the alerting mechanism exists) |
| Context: farmer-facing software | [215] crop insurance (2021), [284] agri marketplace (2022), [624] horticulture supply hub (2024), [467] farmer portal (2024). None monitors crop health, although [467] could not be checked. | Context only |

---

## 4. Related previous projects

| ID | Title | Year | Type (semester) | Program | Overlap | Relevance |
|---|---|---|---|---|---|---|
| [206] | Disease Detection in Plants Leaf Using Deep Learning | 2020 | Final Project (7) | BSc.CSIT | C3 | Medium: closest in goal |
| [52] | Disease Identification in Crops Using Rule Based System | 2017 | Project II (6) | BSc.CSIT | C3 (paddy) | Medium-Low |
| [120] | Smart Helmet for Real Time Detection and Reporting of Accident | 2019 | Final Project (7) | BSc.CSIT | C5 | Low: alerting precedent |
| [21] | First-Help: An Application that Promotes First-Aid Information, Emergency SMS and Fitness Calculation | 2017 | Final Project (7) | BSc.CSIT | C5 | Low |
| [252] | Ethereum Based Assessment Application to Submit and Store Details of Answer Sheets Offline | 2021 | Final Project (7) | BSc.CSIT | C5 | Low |
| [257] | Gesture Based Drone Control Using Tensorflow | 2022 | Project I (5) | BSc.CSIT | C1 (title only) | Low |
| [78] | Image Assembly Using Image Stitching | 2018 | Final Project (7) | BSc.CSIT | C1-adjacent (mosaicking) | Low |
| [237] | Natural Disaster Tracker with NASA EONET and Google Map API using MERN | 2021 | Final Project (7) | BSc.CSIT | C2-adjacent, C5 | Low |
| [215] | Crowd Farming Platform with Weather Index Based Crop Insurance using Smart Contract | 2021 | Final Project (7) | BSc.CSIT | Farmer context | Low |
| [624] / [465] | A Centralized Hub for Holistic Monitoring and Optimized Transaction of Horticultural Resources (duplicate entries) | 2024 | Final Year Project (7) | BSc.CSIT | Farmer context | Low |
| [284] | E-Commerece [sic] Web Application for Agricultural Products Using MERN Stack | 2022 | Project I (5) | BSc.CSIT | Farmer context | Low |
| [589] | Water Level Tracking Dashboard | 2024 | Project I (4) | BCA | Low-cost IoT monitoring | Low |
| [467] | Agrimarket Nepal: A portal for farmers for agricultural assistance and exposure amongst the consumers | 2024 | Final Year Project (7) | BSc.CSIT | Farmer context (?) | **Unknown: no abstract** |

---

## 5. Similarity analysis and evidence

### [206] Disease Detection in Plants Leaf Using Deep Learning (2020): closest in goal
- **What overlaps:** it uses images to catch crop problems early and protect farmers' income.
  > "Faster and accurate prediction of leaf diseases in plants could help in early treatment and reduce economical loss to the farmers."
  > "The proposed product can effectively identify different plant leaf diseases and can be used as an advisory or early warning tool for better cultivation of the plants."
- **How it was done:**
  > "Convolutional Neural Network (CNN) models is used to perform plant disease detection and diagnosis using simple leaves of healthy and infected plants through deep learning."
  > "Training of the models was performed with the use of an open dataset of more than 54,000 images of the plants of 14 crop species. The trained model achieves an accuracy of 68.8% on a held-out test set."
- **Differences:**
  - It classifies close-up photos of single leaves; the proposal analyses aerial imagery of whole fields.
  - It uses a CNN on RGB images, not a spectral index.
  - It targets named diseases, not general stress.
  - It was trained on an open dataset, not Nepali fields, and paddy is not named in the abstract.
  - It sends no alerts; "early warning" is a suggested use, not a built feature.

### [52] Disease Identification in Crops Using Rule Based System (2017): the only archived project that names paddy
- **What overlaps:** crop health diagnosis for paddy.
  > "...the implementation of a rule based expert system for diagnosing diseases in paddy, wheat and maize."
- **Differences:** it uses no imaging and is reactive: the farmer must already see symptoms.
  > "...the user is presented with a list of questionnaires about the symptoms seen in the crops and system identifies which is the most likely disease."
  > "The system gave unable to identify for new disease that was not in the knowledge base."

### [120] Smart Helmet for Real Time Detection and Reporting of Accident (2019): closest precedent for an automatic sensor-to-alert pipeline
- **What overlaps:** a cheap sensor's reading triggers an automatic phone message, the same pattern as C5.
  > "The helmet has vibration sensors that are cheap yet effective and productive."
  > "...the spike in the sensor initiates the Bluetooth module, that triggers the application on a rider’s phone to send an alert to nearby hospitals or the selected SOS number."
  > "...the location with the SOS message is sent automatically to the SOS number when there is a spike in the sensor value."
- **Differences:** it is about road safety, triggers on a single vibration threshold rather than imagery, and alerts SOS contacts rather than farmers.

### [21] First-Help (2017) and [252] Ethereum Based Assessment Application (2021): SMS delivery exists at DWIT
- [21] > "First-Help also provides an Emergency SMS System in case of emergencies or critical injuries/cases when immediate help is needed to the user or around the user."
- [252] > "...the system will also ensure organizing the exams offline with the help of cloud service used as SMS." (Tags include "SMS" and "Platform as a service".)
- **Differences:** these are health and exam applications. Neither sends messages triggered by data to a group of recipients such as farmers.

### [257] Gesture Based Drone Control Using Tensorflow (2022): the only "drone" record, which matches on the title only
- **Evidence from the abstract:**
  > "The purpose of this project is to develop web-based demonstration to visualize intuitive and fluid control over 3D object using hand based gesture controls."
  > "End goal of project is to create a web app which can control a 3D object using hand gesture fed from webcam."
- **Differences:** it has no aerial imaging, no agriculture, and its abstract never mentions a physical drone. The title and abstract don't match, so the full report should be skimmed if the supervisor wants certainty.

### [78] Image Assembly Using Image Stitching (2018): related technique
  > "The purpose of this project is to stitch multiple images into a single image having similar corresponding features. For this process, SURF algorithm was implemented..."
  > "The project can be implemented to generate the maps, panoramic images which cannot be captures by the normal camera in one image."
- **Relevance:** this is the only archived work on stitching overlapping photos into one map, which a drone field survey would need. It never mentions drones or fields.

### [237] Natural Disaster Tracker with NASA EONET and Google Map API (2021): nearest to remote sensing
  > "Near Real Time information is provided in the application with the means of manmade satellites orbiting the earth."
  > "Therefore a real time disaster tracker seems to be necessary for the alert and information regarding these calamities."
- **Differences:** it displays ready-made disaster events from a satellite feed. It does no image processing, computes no index, and has nothing to do with crops.

### [215] Crowd Farming Platform with Weather Index Based Crop Insurance (2021): highest word overlap with the proposal, but a different problem
  > "Weather and volatile market demand for crops are the two biggest concerns for farmers in developing countries like Nepal."
  > "...smart contract maintains trust among two involved parties and triggers unbiased payouts based on certain parameters."
- **Differences:** it is a blockchain finance project. A "weather index" is not a vegetation index, and the project does no sensing or imaging.

### [624] / [465] Centralized Hub for Horticultural Resources (2024), [284] Agri E-Commerce (2022), [589] Water Level Dashboard (2024): context only
- [624] > "It employs Linear Regression for forecasting and K-Means clustering for resource categorization..." Here "monitoring" means tracking the supply and demand of horticultural produce, not crop health.
- [284] > "The motive of this project to connect the farmers and their potential costumers digitally." This is a marketplace.
- [589] > "After comparing different microcontrollers, the ESP32 was selected for its affordability and performance." It is a precedent at DWIT for justifying low-cost hardware, although its subject (water tanks) is unrelated.

### [467] Agrimarket Nepal (2024): cannot be assessed
- The abstract is stored as "-", and the only tag is "Agriculture and AgriTech". The phrase "agricultural assistance" in the title could cover an advisory feature. **Open the full report before sign-off.** ProjectHub stores it at `pdfs/Deerwalk Institute of Technology/2024/Final Year Project/` (record 467).

---

## 6. What is new compared with the whole archive

Each item below is absent from every archived abstract:
1. **An aerial platform**: drone-captured imagery of fields (C1).
2. **Spectral analysis**: near-infrared bands and NDVI or any other vegetation index (C2).
3. **Spatial output**: maps of plots or fields, instead of classifying one leaf ([206]) or answering a questionnaire ([52]).
4. **Proactive detection**: flagging stress before symptoms are visible. [52] is reactive by design, and [206] offers early warning only as an idea.
5. **Alerts to farmers driven by crop data** (C5). The existing alert projects cover accidents, emergencies and exams.
6. **A Terai paddy focus** using local field data (C4).

---

## 7. Time gap

| Year | Related archived work |
|---|---|
| 2017 | [52] rule-based crop disease diagnosis (paddy); [21] emergency SMS |
| 2018 | [78] image stitching |
| 2019 | [120] automatic SOS alert from a sensor |
| 2020 | [206] leaf-disease CNN (68.8% test accuracy) |
| 2021 | [215] weather-index crop insurance; [237] satellite disaster feed; [252] SMS through a cloud platform |
| 2022 | [257] "drone" (3D gesture demo); [284] agri marketplace |
| 2024 | [624]/[465] horticulture supply hub; [467] farmer portal; [589] ESP32 monitoring |
| 2025–2026 | Nothing relevant among 99 records (70 in 2025, 29 in 2026) |

- The last crop-health project was in **2020** ([206]), about 6 years ago. The last mention of paddy was in **2017** ([52]), about 9 years ago.
- Since 2021, DWIT agriculture projects have been platforms (insurance, marketplace, portal, supply hub) rather than sensing or imaging. No later project revisited image-based crop monitoring after [206]'s leaf-level result.

---

## 8. Potential gaps

Each gap below is stated with how certain it is:
1. **Crop monitoring across whole fields from aerial imagery:** absent. *High confidence:* no drone, aerial, UAV, NDVI or remote-sensing hits anywhere in the dump.
2. **Spectral or vegetation-index analysis of any kind:** absent. *High confidence*, same reason.
3. **A working early-warning loop from detection to farmer:** absent. [206] names the idea but builds no delivery, and the alerting projects are outside agriculture. *Medium confidence*, because full reports were not read.
4. **Agriculture specific to paddy or the Terai:** only [52] names paddy, and nothing names the Terai. *Medium confidence*, because 111 records have no usable abstract.
5. **Validation in real Nepali fields:** from their abstracts, [206] used an open dataset and [52] used known symptom rules. Neither reports testing on local fields. *Low–medium confidence*, because this comes from abstracts only.

---

## 9. Suggested ways to strengthen and differentiate the project

These are suggestions, not findings from the archive.
- **S1 Make "early" measurable.** Fly the same plots repeatedly and flag drops in NDVI between flights. Report how far ahead of visible symptoms the flags appear.
- **S2 Validate against real fields.** Check flagged zones with field visits by farmers or agronomists, and report how many alerts were correct and how many were false alarms. This goes beyond [206], which reported only accuracy on an open dataset.
- **S3 Build on [52].** After NDVI flags a zone, send the farmer a follow-up SMS with symptom questions and reuse a rule-based diagnosis to suggest a likely cause. This joins the stress detection (C3) to the alerts (C5).
- **S4 Reuse or benchmark [78].** Try its SURF keypoint stitching as a baseline for building a single mosaic of the field.
- **S5 Settle the sensor early.** True NDVI needs a near-infrared band, and most low-cost drones carry RGB-only cameras. State whether the project will use an NIR-capable or NIR-converted camera, or fall back to RGB-based indices (a different, weaker measure). Justify the cost choice the way [589] justified its microcontroller.
- **S6 Localise the alerts.** Send SMS in Nepali, refer to plots the farmer recognises, and handle farmer registration and consent. Follow [120]'s fully automatic trigger design.

## 10. Possible new directions

These are also suggestions.
- **N1 Drone NDVI vs free satellite NDVI** for small Terai plots: when does the drone's higher resolution and flexible timing justify its cost?
- **N2 Vegetation index as evidence for crop insurance:** extend [215]'s weather-index trigger with NDVI evidence.
- **N3 Deliver alerts through a farmer portal** of the kind in [467] and [284]. First confirm what [467] actually built.

---

## 11. Method and coverage

- **Source:** `D:\RAG\sql\projecthub26maydump.sql` (MariaDB dump; tables `projects`, `tags`, `project_tag`, `authors`, `author_project`, `graduation_years`, `project_types`, `streams`).
- **Corpus:** 620 records (579 distinct titles; includes duplicate uploads and 2 test entries).
  - Records per year: 2017: 67, 2018: 52, 2019: 74, 2020: 29, 2021: 53, 2022: 39, 2023: 53, 2024: 154, 2025: 70, 2026: 29.
  - By program: BSc.CSIT 556, BCA 64.
- **Fields searched:** title, abstract and tags. The full reports referenced by `content_path` are not in the dump and were not searched.
- **Methods:**
  1. Keyword search for each component using synonym lists, e.g. drone/UAV/quadcopter/aerial; NDVI/vegetation index/multispectral/infrared/remote sensing/satellite; crop/paddy/rice/farm/leaf/soil/irrigation; Terai and 20 Terai districts; SMS/GSM/alert/notification/early warning; plus IoT/camera and stress/disease terms.
  2. TF-IDF cosine ranking of the full proposal and five alternative phrasings.
  3. An independent `grep` of the raw dump. NDVI, UAV, unmanned, quadcopter, multispectral, remote sensing, vegetation, Terai, "crop stress" and "near infrared" all return **0** lines. "drone", "paddy" and "satellite" return 1 line each.
  4. Manual reading of every candidate abstract.
- **Year:** the year ProjectHub files the project under (from the authors' graduation-year field). It matches the year folder of the stored report for every record cited here.
- **Similarity scores:** these measure word overlap. They are not a percentage of copied content.
- **Not covered:** external or global literature, DWIT projects never uploaded to ProjectHub, and anything added after the dump was taken (May 2026).
- **Reproduce:** `python search_archive.py D:\RAG\sql\projecthub26maydump.sql` (in the same folder as this report).

## 12. Sources (ProjectHub records cited)

| ID | Title | Year | Type |
|---|---|---|---|
| 21 | First-Help: An Application that Promotes First-Aid Information, Emergency SMS and Fitness Calculation | 2017 | Final Project |
| 52 | Disease Identification in Crops Using Rule Based System | 2017 | Project II |
| 78 | Image Assembly Using Image Stitching | 2018 | Final Project |
| 120 | Smart Helmet for Real Time Detection and Reporting of Accident | 2019 | Final Project |
| 206 | Disease Detection in Plants Leaf Using Deep Learning | 2020 | Final Project |
| 215 | Crowd Farming Platform with Weather Index Based Crop Insurance using Smart Contract | 2021 | Final Project |
| 237 | Natural Disaster Tracker with NASA EONET and Google Map API using MERN | 2021 | Final Project |
| 252 | Ethereum Based Assessment Application to Submit and Store Details of Answer Sheets Offline | 2021 | Final Project |
| 257 | Gesture Based Drone Control Using Tensorflow | 2022 | Project I |
| 284 | E-Commerece [sic] Web Application For Agricultural Products Using Mern Stack | 2022 | Project I |
| 465, 624 | A Centralized Hub for Holistic Monitoring and Optimized Transaction of Horticultural Resources | 2024 | Final Year Project |
| 467 | Agrimarket Nepal: A portal for farmers for agricultural assistance and exposure amongst the consumers | 2024 | Final Year Project |
| 575 | Single Player Survival 3D Game (the only Terai-district hit, Chitwan; not related) | 2026 | Project I |
| 589 | Water Level Tracking Dashboard | 2024 | Project I (BCA) |
