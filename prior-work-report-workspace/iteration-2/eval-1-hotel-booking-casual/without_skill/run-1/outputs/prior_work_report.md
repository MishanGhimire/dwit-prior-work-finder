# Prior-work check: hotel booking system with room recommendations

- **Asked by:** a 6th-semester BSc CSIT student at DWIT who is picking a semester project
- **Checked against:** the ProjectHub archive dump `D:\RAG\sql\projecthub26maydump.sql`. It holds 620 DWIT projects from 2017 to 2026; the last upload was on 15 May 2026.
- **Date:** 26 Sep 2026
- **Method:** keyword/regex search, plus a TF-IDF similarity ranking over every project's title, abstract and tags. Full PDF reports are not in the dump (see section 9).

Facts below are quoted from archived projects or tied to them by ProjectHub ID. Everything in section 8 is my suggestion, not an archive finding.

---

## 1. The proposal

A hotel booking system (search rooms, check availability, reserve) that also recommends suitable rooms to each guest. The platform, algorithm and data source were not specified, so I compared both halves of the idea: the booking system and the recommender.

## 2. Verdict

| Part of the idea | Done before at DWIT? | Closest projects |
|---|---|---|
| Hotel / room booking system | **Yes, several times, and recently (2024–2025)** | 554, 349 (=374), 499, 493 |
| Machine learning on hotel data | Yes, but for other problems (cancellation prediction, review sentiment) | 622 (=463), 636 |
| Booking/rental app + recommender | **Yes, common** in other domains | 614 (=453), 475, 474, 611, 540 |
| Recommending **hotel rooms** inside a booking system | **Not found** in the archive | none |

The idea is not a copy of any single archived project. However, "hotel booking + a content-based/cosine-similarity recommender" would look like projects 614, 475 and 474 moved onto the booking systems of 554 and 499. What makes it original has to come from the parts of hotel-room recommendation that differ from those projects (section 8).

## 3. Related previous projects

"Overlap" is my judgement from reading the abstracts. It is not a similarity percentage.

**A. Hotel and room booking (overlaps with the booking half)**

| ID | Project | Year | Sem / type | Program | Overlap |
|---|---|---|---|---|---|
| 554 | Pahuna Inn – A Hotel Reservation System using date-overlap algorithm | 2025 | 5th, Project II | BSc CSIT | High (booking half) |
| 349 = 374 | Hotel Booking Management System | 2024 | 3rd, Project II / Minor Projects | BSc CSIT | High by title; no abstract archived |
| 499 | Room Booking System | 2025 | 4th, Project I | BCA | High (booking half) |
| 493 | Travel and Stay Management Application | 2025 | 4th, Project I | BCA | Medium–high |
| 525 | Room Renting Web Application | 2025 | 3rd, Project I | BSc CSIT | Medium (room rental, not hotels) |

**B. Machine learning on hotel data (same domain, different problem)**

| ID | Project | Year | Sem / type | Program | Overlap |
|---|---|---|---|---|---|
| 622 = 463 | Implementation of Decision Tree and Random Forest Algorithm to Forecast Hotel Booking (cancellations) | 2024 | 7th, Final Year Project | BSc CSIT | Medium |
| 636 | Sentiment Analysis of Tweets Related to Hotels (Using Machine Learning) | 2021 | 3rd, Minor Projects | BSc CSIT | Low–medium |

**C. Booking/rental + recommender in other domains (same pattern as the recommender half)**

| ID | Project | Year | Sem / type | Program | Overlap |
|---|---|---|---|---|---|
| 614 = 453 | Online Bike Rental Management System Implementing Cosine Similarity Algorithm | 2024 | 7th, Final Year Project | BSc CSIT | Medium–high (pattern) |
| 475 | Wheels On Demand: A Web Application For Car Rentals Using Content-Based Recommendation Algorithm | 2024 | 7th, Final Year Project | BSc CSIT | Medium–high (pattern; title only) |
| 474 | Movie Booking Application with Content Based Filtering | 2024 | 7th, Final Year Project | BSc CSIT | Medium (pattern; title only) |
| 611 | EasyHome: A Web Application for Home Services Using KNN and Content-Based Recommendation Algorithm | 2024 | 7th, Final Year Project | BSc CSIT | Medium (pattern) |
| 540 | Restaurant Recommendation and Food Ordering Web Application | 2025 | 5th, Project II | BSc CSIT | Medium (pattern; uses reviews) |

**D. Travel and place recommendation (adjacent domain)**

| ID | Project | Year | Sem / type | Program | Overlap |
|---|---|---|---|---|---|
| 620 = 461 | Enhancing Travel Destination Recommendations: A Novel Approach Using Semantic Analysis through GraphRAG and LLMs | 2024 | 7th, Final Year Project | BSc CSIT | Low–medium |
| 13 | Place Recommendation System | 2017 | 7th, Final Project | BSc CSIT | Low–medium |
| 57 | Baby Friendly Places Recommendation | 2017 | 6th, Project II | BSc CSIT | Low |
| 185 | Traversify Web Application | 2019 | 6th, Project II | BSc CSIT | Low |

## 4. Evidence (quoted from the archived abstracts)

- **554 Pahuna Inn.** "It provides features such as real-time room availability checks, booking confirmations, and secure customer data handling through an integrated platform." The title names a "date-overlap algorithm". The abstract mentions no recommendation feature.
- **349 / 374 Hotel Booking Management System.** The abstract field holds only "-", so only the title is known. Both entries point to the same report file.
- **499 Room Booking System.** "administrators can manage room details, and users can register, log in, and book rooms for specific dates."
- **493 Travel and Stay Management Application.** "customers can book accommodations and manage travel plans efficiently" … "By focusing on reliability, affordability, and personalized services". It does not say how the personalization works.
- **525 Room Renting Web Application.** "Users can search for rooms based on their preferences" … "Built using the MERN stack". This is preference filtering, not recommendation.
- **622 Hotel booking cancellation forecasting.** "forecast the likelihood of cancellations using machine learning techniques, specifically Decision Tree and Random Forest algorithms" … "allowing hotel managers to monitor cancellation risks and optimize room allocation."
- **636 Hotel tweet sentiment.** "classify customer sentiments as positive or negative" … "By training the model on over 501,000 hotel reviews, the system achieved an accuracy of 87%".
- **614 Bike rental.** "incorporates a cosine similarity algorithm that analyzes user browsing behavior and recommends bikes with similar features to previously viewed options."
- **611 EasyHome.** "It uses recommendation techniques such as K-Nearest Neighbors (KNN) and content-based filtering to match users with the most suitable professionals."
- **540 Restaurant recommendation.** "providing personalized restaurant recommendations based on user preferences, dietary needs, and reviews."
- **475, 474.** No abstract is archived. The titles name content-based recommendation and content-based filtering.
- **620 Travel destinations.** "It uses semantic analysis, GraphRAG (Graph Reasoning with Augmented Graphs), and large language models (LLMs) to generate personalized and context-aware travel suggestions." It "integrates the Llama-3.2-1b model via Ollama" and stores data "in a Neo4j graph database".
- **13 Place recommendation.** "a user-based recommendation system that recommends traveling places to the users according to their past history and similarity mapping with other users". It uses Pearson correlation.
- **57 Baby-friendly places.** It "uses Nearest Neighbor Algorithm for classification based on similarity with the location of the place" and measures distance with the Haversine formula.
- **185 Traversify.** It helps users "find nearest hotels, homestays, restaurants and other such places" and has a "review and rating system".

## 5. Similarities and differences

**Where the idea overlaps**
- Room search, availability checks and reservation: 554, 499, 493, and 349 going by its title.
- Adding a recommender to a booking or rental app: 614, 475, 474, 611, 540.
- Data science on hotel data: 622 (cancellations) and 636 (review sentiment).

**Where it differs**
- No hotel booking project (554, 349, 499, 493) mentions recommendations. 493 mentions "personalized services" but describes no method.
- No booking + recommender project is about hotels or stays. Their recommenders use item features and browsing history (614), KNN and content-based matching (611), or preferences and reviews (540).
- The travel recommenders (620, 13, 57) suggest destinations or places, not rooms, and none of them handles booking.

## 6. Time gap

- **Hotel booking systems are recent and keep recurring.** There is one from 2024 (349) and three from 2025 (554, 499, 493). All four were done in the 3rd to 5th semester, earlier than yours, so a plain booking system is a weak 6th-semester contribution.
- **The recommender approach has shifted over time.**
  - In 2017, projects used collaborative filtering with Pearson correlation (13, 16, 56).
  - From 2021 onward, content-based filtering with TF-IDF or cosine similarity is the most common approach, e.g. 233, 310, 486, 487, 488, 504, 563, 614, 621, 631.
  - There is one LLM/GraphRAG project, from 2024 (620).
- **"App + recommender" is a common semester-project pattern.** In 2025, 6 of the 9 archived 6th-semester projects (all BCA) mention a recommender or similarity algorithm. Examples: 485 (collaborative filtering), 486 (content-based filtering), 487 (cosine similarity), and 488 and 504 (TF-IDF).
- **Note on years:** "Year" is the label stored in ProjectHub. It comes from the authors' graduation-year field and matches the year folder in each report's path. It may be the batch year rather than the submission year.

## 7. Potential gaps (uncertain: based on abstracts and tags only)

| Idea | What the archive shows | Status |
|---|---|---|
| Recommendations that respect date availability | Only 311 (car sharing, KNN) uses availability, and only for matching drivers: "based on the user's location, destination, and other factors such as availability". None of the booking/rental recommender abstracts (614, 611; 475 and 474 have none) says it accounts for dates. | Open for rooms and stays |
| Cold start (users with no history) | No abstract mentions it. The collaborative-filtering projects (13, 56, 485) rely on other users' ratings or activity. | Open |
| Aspect-level review scoring (cleanliness, location, value…) | 636 only labels reviews positive or negative. 540 uses "reviews" but does not say how. No abstract mentions aspect-based or multi-criteria ratings. | Open |
| Ranking metrics reported against a baseline | 486, 563, 582, 614 and 620 claim improved "accuracy" but report no metric in the abstract. Only 30 (2017) gives a number: "recall scores of 0.805 for 5 fold cross validation". No abstract mentions precision@K, NDCG or MAP. | Mostly open |
| Explaining why something was recommended | No abstract describes explanations. The "transparency" in 611, 616 and 621 refers to the platform in general. | Open |
| Recommendations for groups or families | No abstract mentions them. | Open |
| Dynamic pricing | Done for ride sharing (608, "a dynamic pricing model") and flight fares (550, "dynamic fare calculation"). Not done for hotel rooms. | Open for hotels |
| Matrix factorization | Used once: ALS on Spark in 292 (2017). | Done once, long ago |
| Homestays | Only 185 mentions them, and only as a nearby-places lookup. | Open niche |

## 8. Suggestions: making it different (my recommendations, not archive facts)

Pick one core idea and one differentiator, and evaluate them properly. Trying to do everything will not fit a semester.

1. **Availability-aware recommendation (core).** Unlike movies or books, a hotel room exists only for particular dates and is gone once those dates pass. Recommend only rooms that are free for the whole stay, using the date-overlap check from 554 as a hard filter, and rank what is left. If the best match is taken, suggest the nearest alternatives: dates shifted by ±1 day, a similar room type, or a nearby hotel. This is the clearest "not done before" angle.
2. **Ranking that works without history (core).** Guests book hotels rarely, so collaborative filtering has little data to learn from. Rank from what the guest enters in the search: dates, budget, number of guests, must-have amenities and location (for example, Haversine distance to a landmark, as in 57). Combine these into a weighted score, add content similarity over room attributes, and bring in behaviour signals later.
3. **Aspect-based review scores (differentiator).** 636 stopped at positive/negative sentiment. Go further by scoring each hotel on aspects such as cleanliness, location, value, staff and noise, then weight those scores by what the guest says they care about.
4. **Explanations (differentiator, cheap).** Show why each room was suggested, e.g. "free for your dates · within budget · 4.6 for cleanliness · 600 m from Lakeside". This is easy to build and demos well.
5. **Evaluation (do this whatever else you pick).** Compare your ranking with two baselines: most-popular, and plain cosine similarity (the 614-style approach). Use precision@K and NDCG@K on held-out bookings, and run a small user study in which classmates rate relevance. This is what makes the project a study rather than a CRUD app with an extra feature, and the archive abstracts show it is rarely done.

**Bigger ideas, probably final-year sized:**
- availability that accounts for likely cancellations, or overbooking, building on 622
- dynamic room pricing (so far done only for rides and flights: 608, 550)
- allocating rooms to groups or families
- a homestay-focused platform for tourism in Nepal

**A scoped 6th-semester version.** Build a hotel booking web app whose recommender:
- filters rooms by date availability and capacity
- ranks them with a weighted score combining budget fit, amenity match (cosine similarity), distance and aspect-level review scores
- explains each suggestion
- is evaluated against the popularity and plain-cosine baselines

A possible title is *"Availability-Aware Hotel Room Recommendation Using Constraint Filtering and Aspect-Based Review Scoring"*. DWIT titles often name the algorithm, e.g. 554 ("…using date-overlap algorithm") and 614 ("…implementing cosine similarity algorithm").

**Data.** You can create the room inventory yourself (a few hotels with 50–100 rooms). Review aspects and evaluation need real review and interaction data; public hotel-review datasets are available on Kaggle, but check their licences. Agree the data plan with your supervisor early.

**In the proposal.** Cite 554 and 622 as related work, and 614 for the recommender pattern. Add one paragraph on what is new compared with them.

## 9. Method and limitations

- **Data.** `D:\RAG\sql\projecthub26maydump.sql` is a MariaDB dump of ProjectHub. `projecthub.py` in this folder parses it into an in-memory SQLite database. It contains 620 projects, all from Deerwalk Institute of Technology: 556 BSc CSIT and 64 BCA.
- **Search.**
  - Word-boundary regex over titles, abstracts and tags for hotel, room, reservation, accommodation, hostel, homestay, inn, guest house, hospitality, tourism, booking and rental terms. This found 52 projects.
  - A review of all 78 projects that mention recommendation, noting the algorithms each names.
  - A cross-check: a TF-IDF cosine ranking of the proposal against every project placed the same seven hotel/room booking entries at the top (499, 349, 374, 525, 622, 554, 493).
- **Checked and ruled out.** 104 ROOMIE (2018) is a roommate expense-splitting app, not a room booking system.
- **Coverage gaps.**
  - The archive has BSc CSIT 6th-semester projects only from 2017 and 2019. Recent 6th-semester batches may have done similar work that is not in ProjectHub.
  - 101 of the 620 entries (16%) have no abstract. These include the 2024 Hotel Booking Management System (349/374) and the movie-booking and car-rental recommenders (474, 475).
  - Full reports were not available, so a feature described only in a report's body would be missed.
- **Duplicates.** Four projects appear twice in ProjectHub and were counted once each: 349/374, 463/622, 453/614 and 461/620.
- **Privacy.** Projects are cited by ID, title, year and semester. Author names, emails, roll numbers and file paths are deliberately left out.
- **Meaning of "gap".** A gap means the idea was not found in abstracts or tags. It does not prove nobody has done it. Confirm with your supervisor or seniors before locking in the topic.

## 10. Sources (all from the ProjectHub dump)

| ID | Title (as archived) | Year | Semester / type | Program | Abstract archived |
|---|---|---|---|---|---|
| 554 | Pahuna Inn – A Hotel Reservation System using date-overlap algorithm | 2025 | 5th sem, Project II | BSc.CSIT | yes |
| 349 | Hotel Booking Management System | 2024 | 3rd sem, Project II | BSc.CSIT | no |
| 374 | Hotel Booking Management System (duplicate of 349) | 2024 | 3rd sem, Minor Projects | BSc.CSIT | no |
| 499 | Room Booking System | 2025 | 4th sem, Project I | BCA | yes |
| 493 | TRAVEL AND STAY MANAGEMENT APPLICATION | 2025 | 4th sem, Project I | BCA | yes |
| 525 | ROOM RENTING WEB APPLICATION | 2025 | 3rd sem, Project I | BSc.CSIT | yes |
| 622 | IMPLEMENTATION OF DECISION TREE AND RANDOM FOREST ALGORITHM TO FORECAST HOTEL BOOKING | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 463 | Implementation of Decision Tree on Random Forest Algorithm for forecasting Hotel Reservation Cancellation (duplicate of 622) | 2024 | 7th sem, Final Year Project | BSc.CSIT | no |
| 636 | SENTIMENT ANALYSIS OF TWEETS RELATED TO HOTELS (USING MACHINE LEARNING) | 2021 | 3rd sem, Minor Projects | BSc.CSIT | yes |
| 614 | ONLINE BIKE RENTAL MANAGEMENT SYSTEM IMPLEMENTING COSINE SIMILARITY ALGORITHM | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 453 | Online bike rental system using cosine similarity algorithm (duplicate of 614) | 2024 | 7th sem, Final Year Project | BSc.CSIT | no |
| 475 | Wheels On Demand: A Web Application For Car Rentals Using Content-Based Recommendation Algorithm | 2024 | 7th sem, Final Year Project | BSc.CSIT | no |
| 474 | Movie Booking Application with Content Based Filtering | 2024 | 7th sem, Final Year Project | BSc.CSIT | no |
| 611 | EASYHOME: A WEB APPLICATION FOR HOME SERVICES USING KNN AND CONTENT-BASED RECOMMENDATION ALGORITHM | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 540 | RESTAURANT RECOMMENDATION AND FOOD ORDERING WEB APPLICATION | 2025 | 5th sem, Project II | BSc.CSIT | yes |
| 620 | ENHANCING TRAVEL DESTINATION RECOMMENDATIONS: A NOVEL APPROACH USING SEMANTIC ANALYSIS THROUGH GRAPHRAG AND LARGE LANGUAGE MODELS | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 461 | Enhancing Travel Destination Recommendations … (duplicate of 620) | 2024 | 7th sem, Final Year Project | BSc.CSIT | no |
| 13 | PLACE RECOMMENDATION SYSTEM | 2017 | 7th sem, Final Project | BSc.CSIT | yes |
| 57 | BABY FRIENDLY PLACES RECOMMENDATION | 2017 | 6th sem, Project II | BSc.CSIT | yes |
| 185 | TRAVERSIFY WEB APPLICATION | 2019 | 6th sem, Project II | BSc.CSIT | yes |
| 311 | CAR SHARING APPLICATION USING KNN ALGORITHM | 2023 | 5th sem, Project I | BSc.CSIT | yes |
| 30 | RECOMMENDING TAGS ON SOFTWARE INFORMATION SITE | 2017 | 7th sem, Final Project | BSc.CSIT | yes |
| 292 | BIG DATA RECOMMENDATION ENGINE | 2017 | 6th sem, Project II | BSc.CSIT | yes |
| 608 | MPLEMENTATION OF KNN AND DYNAMIC PRICING ALGORITHM IN RIDE SHARING APPLICATION | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 550 | FlyEasy: A Flutter Application | 2025 | 5th sem, Project II | BSc.CSIT | yes |
| 485 | SMART VIDEOPLAYER- A VIDEO SHARING PLATFORM USING USER-BASED COLLABORATIVE FILTERING | 2025 | 6th sem, Project II | BCA | yes |
| 486 | CLICK CART: AN E-COMMERCE WEBSITE USING CONTENT-BASED FILTERING | 2025 | 6th sem, Project II | BCA | yes |
| 487 | COSINE ALGORITHM FOR SKILL BASED JOB RECOMMENDATION* | 2025 | 6th sem, Project II | BCA | yes |
| 488 | JOB RECOMMENDATION SYSTEM USING TERM FREQUENCY - INVERSE DOCUMENT FREQUENCY ALGORITHM | 2025 | 6th sem, Project II | BCA | yes |
| 504 | MUSIC STREAMING WEB APPLICATION USING TF-IDF ALGORITHM | 2025 | 6th sem, Project II | BCA | yes |
| 56 | Restaurant Recommendation using Collaborative Filtering | 2017 | 6th sem, Project II | BSc.CSIT | yes |
| 16 | VEHICLE RECOMMENDATION SYSTEM USING COLLABORATIVE FILTERING | 2017 | 7th sem, Final Project | BSc.CSIT | yes |
| 233 | Project Documentation Recommendation System using Content Based Filtering | 2021 | 7th sem, Final Project | BSc.CSIT | yes |
| 310 | CONTENT BASED BOOK RECOMMENDATION SYSTEM USING RATINGS | 2023 | 5th sem, Project I | BSc.CSIT | yes |
| 563 | BOOK RECOMMENDATION SYSTEM USING CONTENT BASED FILTERING | 2026 | 5th sem, Project II | BSc.CSIT | yes |
| 582 | E- Commerce Website Using Collaborative Filtering and K- Means Clustering | 2024 | 8th sem, Project III | BCA | yes |
| 616 | A WEB APPLICATION FOR COLLEGE RECOMMENDATION USING HYBRID FILTERING | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 621 | Freelance Service Platform using Content Based Filtering Algorithm | 2024 | 7th sem, Final Year Project | BSc.CSIT | yes |
| 631 | MOVIE RECOMMENDATION SYSTEM USING MACHINE LEARNINGS | 2021 | 3rd sem, Minor Projects | BSc.CSIT | yes |
| 104 | ROOMIE :AN ANDROID APPLICATION (checked, not related) | 2018 | 5th sem, Project I | BSc.CSIT | yes |
