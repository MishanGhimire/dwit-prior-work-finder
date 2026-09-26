# Prior-work report: Drone NDVI crop-stress alerts for Terai paddy

## 1. Proposed topic
Low-cost drones fly over paddy fields in Nepal's Terai and capture aerial images; the system computes NDVI (Normalized Difference Vegetation Index) from those images to spot crop stress early, and farmers whose fields show stress get an SMS alert. The intended users are paddy farmers, who need only a basic phone to receive the alerts; I have assumed the drone is flown by the project team or a local operator rather than by each farmer. The core pieces are aerial imaging, a vegetation index, per-field stress detection and SMS delivery.

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #206 Disease Detection in Plants Leaf Using Deep Learning | 2020 | Final Project | Medium | Same goal of catching crop health problems early for farmers (it calls itself an early warning tool), but a CNN on close-up leaf images, not aerial NDVI |
| #52 Disease Identification in Crops Using Rule Based System | 2017 | Project II | Medium | The only archived project that names paddy; diagnoses crop diseases, but from symptoms the user picks in a questionnaire, with no imaging |
| #237 Natural Disaster Tracker with NASA EONET and Google Map API using MERN | 2021 | Final Project | Low | Near-real-time alerts built on satellite-derived Earth observation data; about natural disasters, not crops |
| #215 Crowd Farming Platform with Weather Index Based Crop Insurance using Smart Contract | 2021 | Final Project | Low | Same users (Nepali farmers) and concern with weather risk to crops; a blockchain insurance and crowdfunding platform with no crop monitoring |
| #120 Smart Helmet for Real Time Detection and Reporting of Accident | 2019 | Final Project | Low | A sensor spike automatically sends an SOS message to a phone number: the same trigger-then-notify pattern, for road accidents |
| #21 First-Help: An Application that Promotes First-Aid Information, Emergency SMS and Fitness Calculation | 2017 | Final Project | Low | Has an emergency SMS feature; otherwise a first-aid app |
| #467 Agrimarket Nepal: A portal for farmers for agricultural assistance and exposure amongst the consumers | 2024 | Final Year Project | Low | Farmer-facing agriculture portal; title only, so what its "agricultural assistance" covers can't be judged |
| #624 / #465 A Centralized Hub for Holistic Monitoring and Optimized Transaction of Horticultural Resources | 2024 | Final Year Project | Low | Agriculture "monitoring", but of supply and demand for local governments, not of crop condition |
| #284 E-Commerece Web Application For Agricultural Products Using Mern Stack | 2022 | Project I | Low | Farmers as users; an online marketplace for produce, no crop monitoring |
| #257 Gesture Based Drone Control Using Tensorflow | 2022 | Project I | Low | The only archived record that mentions a drone; its abstract describes gesture control of a 3D object in a web app, with no flying or imaging |

No close prior project found in the archive: there is no High match, and the two Medium matches share the proposal's goal but not its method, data, setting or delivery. Everything rated Low is background.

## 3. Similarity analysis
**Overall verdict: not covered by past DWIT projects.** No archived project uses any of the proposal's core ingredients, let alone combines them: drone or aerial imaging of crops, NDVI or any vegetation index, a Terai paddy setting, or alerts sent to farmers.

**What is absent.** Searched on their own, the proposal's key terms never appear in any title, tag or abstract: NDVI, UAV, unmanned, quadcopter, aerial, multispectral, hyperspectral, infrared, spectral, vegetation, geospatial, Terai and rice all return no matches, and there are no soil, moisture, irrigation, greenhouse, precision-farming or crop-yield projects. The one record containing the word drone (#257) is about controlling a 3D object with hand gestures in a web app, not flying a drone or capturing images.

**What overlaps: the problem.** Two projects tackle the broader problem of identifying crop health problems for farmers. #206 (2020) detects leaf diseases from images with a CNN and presents itself as an early warning tool, which makes it the closest in spirit; #52 (2017) diagnoses diseases in paddy, wheat and maize, the only archived project naming paddy, but works from symptoms the user selects in a questionnaire. Both identify a named disease from what is visible on a leaf or reported by a person, whereas the proposal looks from the air for field-level stress of any cause. They are rated Medium (same goal, different approach, scale and data), not High: the proposal would not repeat either.

**What overlaps: single ingredients.** Satellite-derived Earth observation data feeding alerts appears once, for natural disasters (#237). Automatic alerts from a sensor reading appear in an accident-reporting helmet (#120), and an emergency SMS feature in a first-aid app (#21). Farmers are the users of several agriculture platforms, but these handle insurance (#215), marketplaces (#284, #467) and supply-and-demand monitoring for local governments (#624/#465), not crop condition.

**How firm this is.** The archive holds only titles, tags and abstracts, #467 has no abstract, and neither #52 nor #206 describes testing in farmers' fields. The verdict therefore rests on the consistent absence of the proposal's key terms across ten keyword searches from different angles, not on any single record. A project described in words I did not try could still be missing.

## 4. Evidence
> "can be used as an advisory or early warning tool for better cultivation of the plants" (#206, 2020)

> "Faster and accurate prediction of leaf diseases in plants could help in early treatment and reduce economical loss to the farmers" (#206, 2020)

> "using simple leaves of healthy and infected plants through deep learning" (#206, 2020)

> "a rule based expert system for diagnosing diseases in paddy, wheat and maize" (#52, 2017)

> "the user is presented with a list of questionnaires about the symptoms seen in the crops" (#52, 2017)

> "The information is extracted through satellite imagery which takes place in outer space" (#237, 2021)

> "Weather and volatile market demand for crops are the two biggest concerns for farmers in developing countries like Nepal" (#215, 2021)

> "the location with the SOS message is sent automatically to the SOS number when there is a spike in the sensor value" (#120, 2019)

> "First-Help also provides an Emergency SMS System in case of emergencies" (#21, 2017)

> "The system supports local governments in tracking resources through real-time data visualization and predictive analytics" (#624, 2024)

> "The motive of this project to connect the farmers and their potential costumers digitally" (#284, 2022)

> "End goal of project is to create a web app which can control a 3D object using hand gesture fed from webcam" (#257, 2022)

Absence evidence: the search script lists query words that match no title, tag or abstract. Across the queries listed under Sources it reported no matches for ndvi, uav, unmanned, quadcopter, aerial, multispectral, hyperspectral, infrared, spectral, vegetation, geospatial, terai, rice, soil, moisture, irrigation, greenhouse, precision, pest, pesticid, fertiliz, krishi and kisan, and a search for yield returned no agriculture project.

## 5. Differences
- **#206 (Medium).** Scale: close-up photos of single leaves versus whole fields seen from the air. Data: an open dataset of more than 54,000 images of 14 crop species (the abstract doesn't name the species, so it is unknown whether paddy is among them) versus the student's own drone images of Terai paddy. Method: a CNN that classifies named leaf diseases versus a spectral index that flags stress of any cause. Output: the detected disease and a remedy versus an SMS to the farmer; the abstract doesn't say what platform #206 runs on.
- **#52 (Medium).** Input: symptoms the user selects from a questionnaire versus imagery, so nobody has to notice symptoms first. Method: a rule-based expert system versus NDVI thresholds. Platform: a browser application built with PHP Laravel versus a drone, an image-processing pipeline and SMS. Crops: paddy, wheat and maize versus paddy only. #52 also reports it could not identify diseases missing from its knowledge base; an NDVI approach needs no disease list, but it cannot name the cause on its own either.
- **#237 (Low).** Shows satellite-derived disaster information from NASA EONET to government bodies and the public; the proposal collects its own field-scale images with drones, for farmers. The abstract doesn't say #237 processed imagery itself.
- **#120 and #21 (Low).** Their alerts concern accidents and first aid. The automatic sensor-triggered message in #120 is the same trigger-then-notify flow the proposal needs, applied to a very different signal.
- **#215, #467, #624/#465 and #284 (Low).** Same sector and users (agriculture, farmers), but aimed at insurance, market access and supply planning; none senses crop condition, as far as their abstracts show (#467 has none).
- **#257 (Low).** Shares only the word drone in its title; it controls an on-screen 3D object with hand gestures.

## 6. Time gap
- The closest work is also the oldest: #52 dates from 2017 and #206 from 2020, nine and six years before this 2026 proposal.
- Since 2020 the archive's agriculture projects have been about insurance (#215, 2021), marketplaces (#284, 2022; #467, 2024) and supply planning (#624/#465, 2024). In these searches, no crop-health or crop-monitoring project appears after 2020.
- What has changed since then (general context, not archive evidence):
  - Small drones, and cameras that record near-infrared (multispectral units or modified consumer cameras), have become cheaper and more common, which is what makes a low-cost NDVI drone realistic for a student project.
  - Free satellite imagery with red and near-infrared bands, such as the EU's Sentinel-2 at 10 m resolution, is now routinely used to compute NDVI. It offers a free baseline for comparison, though 10 m pixels are coarse for small plots and monsoon cloud often blocks optical satellites during the paddy season, which is a practical argument for drones.
  - Open-source photogrammetry tools, for example OpenDroneMap, can stitch drone photos into georeferenced field maps.
  - Image deep learning has moved on since the CNN in #206 (68.8% accuracy on a held-out test set, 2020); pretrained and lightweight models are now standard.

## 7. Potential gaps
All of these are gaps in this archive, which holds one institution's past projects, not the wider literature.
- **Field-scale crop monitoring:** no project images crops from the air or from satellites, or computes NDVI or another vegetation index.
- **Paddy in the Terai:** #52 is the only project that names paddy, and none mentions the Terai or region-specific growing conditions.
- **Early warnings that reach farmers:** #206 calls itself an early warning tool, but no crop-health project describes sending alerts to farmers; the archive's SMS and alert features sit in first-aid and accident systems (#21, #120).
- **Where and when, not only what:** neither #52 nor #206 describes locating problems within a field or tracking crop condition through a season.
- **Farm sensing in general:** there are no soil-moisture, irrigation, greenhouse or crop-yield projects.
- **Uncertainty:** the search is keyword-based; I tried ten angles, including Nepali farming words, but a project described in unexpected terms could be missed. #467 is title only, and full reports may contain details the abstracts don't. Outside DWIT, drone-based NDVI crop monitoring is an established technique (general context), so the originality here lies in applying it to Terai paddy at low cost with SMS alerts, not in the method itself.

## 8. Improvement directions (suggestions)
1. **Find where, then check why (builds on #206 and #52).** Use NDVI maps to locate stressed patches, then confirm the cause on the ground with close-up leaf photos classified by a model like #206's, or a short symptom checklist like #52's. This covers NDVI's inability to name a cause and #52's trouble with diseases outside its knowledge base.
2. **Build a ground-truthed Terai paddy dataset (local-data gap).** #206 trained on an open dataset, and nothing in the archive covers Terai paddy. Pair geotagged drone images with field observations (healthy or stressed, and the cause when known) across growth stages; the dataset would be a reusable contribution in itself.
3. **Test the early-detection claim (validation gap in #52 and #206).** Compare when NDVI flags a plot with when farmers or an agronomist first notice a problem, and report false alarms and misses, not accuracy alone.
4. **Make the SMS actionable (no farmer alerts in the archive).** Send short Nepali-language messages that name the plot and what to check, and tune the threshold so farmers aren't flooded with false alarms; the sensor-triggered alert in #120 is a working trigger-then-notify pattern to borrow.
5. **Settle the camera early (general context).** NDVI needs a near-infrared band that ordinary RGB drone cameras don't record, so budget for a multispectral or NIR-modified camera, or scope the project around RGB-only indices and say plainly that they are not NDVI. Also check Nepal's current drone-flight permission rules before planning fieldwork.

## 9. Possible new directions (suggestions)
1. **Satellite first, drone second.** Screen a whole area with free satellite NDVI and fly the drone only over flagged or cloud-covered fields, cutting flight time and cost; #237 shows satellite-derived data driving an alert app, though for disasters.
2. **Evidence for crop insurance.** #215 built weather-index insurance whose smart contract "triggers unbiased payouts based on certain parameters"; plot-level NDVI records could act as an objective trigger or claim check.
3. **A dashboard for agriculture offices or cooperatives.** Aggregate stress maps by ward so extension workers can prioritise field visits, similar in spirit to the real-time visualization #624/#465 built for local governments.
4. **Seasonal NDVI curves for yield estimates.** No project in this archive estimates crop yield; NDVI tracked through the paddy season could support early yield estimates for farmers and planners.
5. **Water-stress alerts.** The archive has no irrigation or soil-moisture work; combining NDVI with rainfall data could flag plots likely short of water, so the SMS can suggest a specific action.

## 10. Sources
- #206: Disease Detection in Plants Leaf Using Deep Learning (2020, Final Project), by Nischal Rimal
- #52: Disease Identification in Crops Using Rule Based System (2017, Project II), by Dipesh Poudel
- #237: Natural Disaster Tracker with NASA EONET and Google Map API using MERN (2021, Final Project), by Nishad Bijukchhe
- #215: Crowd Farming Platform with Weather Index Based Crop Insurance using Smart Contract (2021, Final Project), by Aabiskar Pandey
- #120: Smart Helmet for Real Time Detection and Reporting of Accident (2019, Final Project), by Anmol Thapa
- #21: First-Help: An Application that Promotes First-Aid Information, Emergency SMS and Fitness Calculation (2017, Final Project), by Ronit Pradhan
- #467: Agrimarket Nepal: A portal for farmers for agricultural assistance and exposure amongst the consumers (2024, Final Year Project), by Sharad Sharma. Title only, no abstract.
- #624 and #465: A Centralized Hub for Holistic Monitoring and Optimized Transaction of Horticultural Resources (2024, Final Year Project), by Shabda Shrestha (#624); Saurav Dhakal, Shabda Shrestha (#465). The same project uploaded twice; #465 is title only.
- #284: E-Commerece Web Application For Agricultural Products Using Mern Stack (2022, Project I), by Sairose Shrestha
- #257: Gesture Based Drone Control Using Tensorflow (2022, Project I), by Aayam Ojha

Searched 620 archived projects (2017-2026) with queries: "paddy rice crop field stress farm agricultur terai"; "drone aerial satellite remote sensing ndvi vegetation multispectral imagery"; "farmer sms alert notif message early warning"; "plant leaf crop disease pest detect image classif health"; "crop yield predict soil moisture irrigation weather sensor iot greenhouse"; "ndvi uav unmanned quadcopter aerial multispectral hyperspectral infrared spectral vegetation geospatial gis terai paddy rice drone"; "krishi kisan khet dhan agro smart farming precision harvest cultivat livestock"; "forest land cover segment region change map green index pixel"; "yield"; "wheat maize potato vegetable fruit fertiliz pesticid seed harvest agricultur". Candidate titles were also searched individually to find duplicate uploads.
