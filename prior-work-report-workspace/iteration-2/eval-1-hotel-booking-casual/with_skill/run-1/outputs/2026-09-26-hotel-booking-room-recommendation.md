# Prior-work report: Hotel booking system with room recommendations

## 1. Proposed topic
A hotel booking system that also recommends rooms, proposed by a 6th-semester BSc CSIT student as a semester project. The intended users are guests who search for and book rooms, with hotel staff managing rooms and bookings. The recommendation method, platform (web or mobile), data source, and whether it serves one hotel or many were not specified, so this report treats it as a guest-facing booking app with a room-recommendation feature.

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #554 Pahuna Inn – A Hotel Reservation System using date-overlap algorithm | 2025 | Project II, BSc.CSIT | High | Covers the booking half: hotel room reservations with real-time availability checks and booking confirmations. The abstract describes no recommendation feature. |
| #493 TRAVEL AND STAY MANAGEMENT APPLICATION | 2025 | Project I, BCA | High | Covers the booking half: hotel booking in Nepal combined with travel planning. Names "personalized services" as a focus, but gives no recommendation method. |
| #349 / #374 Hotel Booking Management System | 2024 | Project II / Minor Projects, BSc.CSIT | High | Covers the booking half by title. Title only (no abstract), so its features, including any recommendations, are unknown. Uploaded twice. |
| #499 Room Booking System | 2025 | Project I, BCA | Medium | Web room booking for specific dates with admin room management. The setting is not stated to be a hotel, and there are no recommendations. |
| #622 / #463 IMPLEMENTATION OF DECISION TREE AND RANDOM FOREST ALGORITHM TO FORECAST HOTEL BOOKING | 2024 | Final Year Project, BSc.CSIT | Medium | A hotel booking web app with machine learning added, but the ML forecasts cancellations for managers instead of recommending rooms to guests. Appears to be uploaded twice. |
| #614 / #453 ONLINE BIKE RENTAL MANAGEMENT SYSTEM IMPLEMENTING COSINE SIMILARITY ALGORITHM | 2024 | Final Year Project, BSc.CSIT | Medium | The same recipe in another domain: a booking platform plus recommendations from browsing behaviour. Appears to be uploaded twice. |
| #475 Wheels On Demand: A Web Application For Car Rentals Using Content-Based Recommendation Algorithm | 2024 | Final Year Project, BSc.CSIT | Medium | Rental booking plus content-based recommendation, by title. Title only. |
| #474 Movie Booking Application with Content Based Filtering | 2024 | Final Year Project, BSc.CSIT | Medium | Booking plus content-based filtering, by title. Title only. |
| #540 RESTAURANT RECOMMENDATION AND FOOD ORDERING WEB APPLICATION | 2025 | Project II, BSc.CSIT | Low | Recommendations joined with an ordering flow in hospitality; uses reviews as an input. |
| #611 EASYHOME: home services using KNN and content-based recommendation | 2024 | Final Year Project, BSc.CSIT | Low | Service booking with KNN and content-based matching. |
| #636 SENTIMENT ANALYSIS OF TWEETS RELATED TO HOTELS (USING MACHINE LEARNING) | 2021 | Minor Projects, BSc.CSIT | Low | Hotel reviews and sentiment; no booking or recommendation. |
| #620 / #461 Enhancing Travel Destination Recommendations (GraphRAG and LLMs) | 2024 | Final Year Project, BSc.CSIT | Low | Travel recommendations with LLMs and embeddings; recommends destinations, not rooms. Uploaded twice. |
| #13 PLACE RECOMMENDATION SYSTEM | 2017 | Final Project, BSc.CSIT | Low | Recommends travel places with user-based collaborative filtering. |
| #525 ROOM RENTING WEB APPLICATION | 2025 | Project I, BSc.CSIT | Low | Preference-based room search and filtering, for rentals rather than hotel stays. |
| #57 BABY FRIENDLY PLACES RECOMMENDATION | 2017 | Project II, BSc.CSIT | Low | Location-based recommendation (nearest neighbour with Haversine distance). |
| #608 MPLEMENTATION [sic] OF KNN AND DYNAMIC PRICING ALGORITHM IN RIDE SHARING APPLICATION | 2024 | Final Year Project, BSc.CSIT | Low | Dynamic pricing inside a booking platform, for rides. |
| #185 TRAVERSIFY WEB APPLICATION | 2019 | Project II, BSc.CSIT | Low | Tourist app that helps find the nearest hotels and homestays; the only archived project that mentions homestays. |

## 3. Similarity analysis
**Verdict: partly covered by past DWIT projects.** The booking half of the idea has been done several times, recently. The recommendation half has been done often in other booking domains. But no archived project describes recommending hotel rooms.

- **Hotel booking: largely covered.** At least four distinct hotel or room booking projects were done in 2024-2025 across both streams (#554, #493, #499, #349/#374). #554 (BSc.CSIT, 2025) describes real-time availability checks and booking confirmations, and its title names a date-overlap algorithm; #499 lets users book rooms for specific dates while admins manage room details. A standard booking module (search, availability, reservation, admin room management) would repeat these.
- **Machine learning on hotel bookings: done, for a different task.** #622/#463 (2024) built a hotel booking web app with customer and admin interfaces and used Decision Tree and Random Forest to forecast cancellations for hotel managers. So "hotel booking plus ML" is not new either, though that ML serves managers, not guests choosing rooms.
- **Booking plus recommendation: a common recipe in other domains.** Among 2024 final-year projects alone, #614/#453 recommended rental bikes by cosine similarity on browsing behaviour, #475 (title only) paired car rentals with content-based recommendation, #474 (title only) paired movie booking with content-based filtering, and #611 matched users to home-service providers with KNN and content-based filtering. #540 (2025) joined restaurant recommendations with food ordering.
- **Recommending hotel rooms: not found.** Every archived project that mentions hotels was read (a search for "hotel hospitality" matches 9), and none describes a room-recommendation feature. The closest are #493, which names "personalized services" without saying how, and #185, a tourist app that helps find the nearest hotels and homestays by location. Two caveats: #349/#374 has no abstract, so the archive cannot show whether it recommended anything, and abstracts can leave features out.

Overall, a plain "hotel booking plus content-based room recommendations" would combine two things the archive already has separately (#554-style booking and #614-style recommendations). Moving the recommender to hotel rooms is new in this archive, but the recipe is not, so how original the project looks will depend on how the recommender is designed and evaluated.

## 4. Evidence
Hotel booking is already covered:

> "It provides features such as real-time room availability checks, booking confirmations, and secure customer data handling" (#554, 2025)

> "This project presents a Stay and Travel Management System designed to improve hotel booking and travel coordination in Nepal." (#493, 2025)

> "By focusing on reliability, affordability, and personalized services, it aims to improve customer satisfaction" (#493, 2025)

> "administrators can manage room details, and users can register, log in, and book rooms for specific dates" (#499, 2025)

> "Hotel Booking Management System" (#349, 2024; title only, also uploaded as #374)

Machine learning on hotel bookings, aimed at cancellations:

> "enabling users to make bookings while allowing hotel managers to monitor cancellation risks and optimize room allocation" (#622, 2024)

Booking or rental platforms with recommenders:

> "the system incorporates a cosine similarity algorithm that analyzes user browsing behavior and recommends bikes with similar features to previously viewed options" (#614, 2024)

> "Wheels On Demand: A Web Application For Car Rentals Using Content-Based Recommendation Algorithm" (#475, 2024, title only)

> "Movie Booking Application with Content Based Filtering" (#474, 2024, title only)

> "It uses recommendation techniques such as K-Nearest Neighbors (KNN) and content-based filtering to match users with the most suitable professionals" (#611, 2024)

> "providing personalized restaurant recommendations based on user preferences, dietary needs, and reviews" (#540, 2025)

Background (hotel reviews, travel recommendation, rooms, location, pricing):

> "analyze customer opinions and sentiments regarding hotel services using Twitter data and hotel reviews" (#636, 2021)

> "It uses semantic analysis, GraphRAG (Graph Reasoning with Augmented Graphs), and large language models (LLMs) to generate personalized and context-aware travel suggestions" (#620, 2024)

> "recommends traveling places to the users according to their past history and similarity mapping with other users" (#13, 2017)

> "Users can search for rooms based on their preferences, while only registered users can post room advertisements" (#525, 2025)

> "The System uses Nearest Neighbor Algorithm for classification based on similarity with the location of the place" (#57, 2017)

> "By utilizing the K-Nearest Neighbors (KNN) algorithm along with a dynamic pricing model" (#608, 2024)

> "find nearest hotels, homestays, restaurants and other such places" (#185, 2019)

## 5. Differences
- **vs #554 (closest):** the proposal adds room recommendations; the #554 abstract describes none. It is the same stream (BSc.CSIT) and recent (2025), so a supervisor may compare the two directly. Its title already names an algorithm (date-overlap) for the booking side, so double-booking prevention on its own will not count as a new contribution.
- **vs #493:** it couples hotel booking with travel plans and travel agencies; the proposal focuses on choosing and booking rooms. It claims "personalized services" without describing a method, so an explicit, evaluated recommender would be a real difference, but only if it is clearly defined. It is a BCA project.
- **vs #499:** generic room booking by date (BCA); the proposal is hotel-specific and adds recommendations.
- **vs #349/#374:** cannot be compared beyond the title, as there is no abstract.
- **vs #622/#463:** they predict cancellations for hotel managers (hotel side); the proposal recommends rooms to guests (guest side). Different ML task and different user.
- **vs #614/#453, #475, #474, #611:** same recipe, different item: hotel rooms instead of bikes, cars, movies or service providers. The archive shows the recipe but not how well it worked (see gap 4).
- **vs #620/#461 and #13:** they recommend destinations or places, not rooms, and their abstracts do not mention booking. #620/#461 used LLMs and GraphRAG; #13 used user-based collaborative filtering.
- **vs #636:** analysis of hotel reviews only; no booking or recommendation.
- **vs #525:** room rentals between renters and landlords, with filtering; not hotel stays with recommendations.

Further differences depend on choices the proposal has not made yet: platform, one hotel versus many, and where the room and review data come from.

## 6. Time gap
The closest work is recent. The hotel booking projects are from 2024 (#349/#374, #622/#463) and 2025 (#554, #493, #499), and the booking-plus-recommender projects are 2024 final-year projects (#614/#453, #475, #474, #611). So there is little time gap on the core idea: a plain version would sit next to projects from the last two years. Travel recommenders go back further (#13 and #57 in 2017), and #620/#461 (2024) brought LLMs and embeddings into travel recommendation.

What has changed (general context, not archive evidence): LLMs and text-embedding models have become easy to use from Python, through hosted APIs or run locally, which makes natural-language room search or review summarization realistic for a student project. The archive shows one DWIT project already running Llama-3.2 through Ollama with an embedding model (#620/#461). Public hotel-review and booking datasets are also widely available; in the archive, #636 trained on over 501,000 hotel reviews and #622 analysed historical booking data.

## 7. Potential gaps
These are gaps in this archive, which holds one institution's past projects, not the wider literature. They rest on titles and abstracts only, so a feature may exist in a full report without appearing here.

1. **Room recommendation inside a hotel booking system.** No archived title or abstract describes it. Least certain for #349/#374 (title only) and #493 ("personalized services", method not described).
2. **Recommendations that respect availability.** The booking projects check availability (#554) and the recommenders suggest similar items (#614), but no abstract describes recommending only rooms that are free on the guest's dates, or offering alternatives when the first choice is taken.
3. **Reviews feeding hotel recommendations.** Hotel review sentiment exists only as a standalone analysis (#636). Among the related projects, the only one that says it uses reviews in its recommendations is #540, for restaurants.
4. **How well the recommenders worked.** The booking-plus-recommender abstracts do not report how recommendation quality was measured: #614 says its approach "improves accuracy in suggestions" without figures, and #475 and #474 have no abstract. The full reports may cover this; the archive does not show it.
5. **Room pricing by demand or season.** The word "occupancy" never appears in the archive. #493 says it adapts "to fluctuating tourist demand in real time" but does not say how or mention pricing, and no hotel project describes demand- or season-based room pricing or demand forecasting. Dynamic pricing does appear outside hotels, for example in ride sharing (#608).
6. **Homestays.** Only #185 mentions homestays, as places a tourist app helps find; no homestay booking or recommendation project turned up.
7. **Amenities.** The word "amenities" never appears in the archive, so no project describes recommending rooms by their amenities. The closest is preference-based room search and filtering for rentals (#525).

## 8. Improvement directions (suggestions)
These are suggestions, not findings. For a semester project, pick one or two and do them well rather than all of them.

1. **Keep booking lean and make the recommender the contribution.** Search, availability, reservations and admin room management are already covered by #554, #499 and #493. Build them correctly (no double bookings), but do not present them as the novelty.
2. **Do not copy the "cosine similarity on browsing history" recipe.** That is what #614/#453 did for bikes (and, by title, #475 and #474 for cars and movies). Hotel guests book rarely, so there is little history per user. Ask for explicit preferences instead (budget, trip purpose, group size, must-have amenities), rank rooms by fit, and fall back to ratings or popularity for new users. State how a guest with no history is handled.
3. **Make recommendations availability-aware (gap 2).** Recommend only rooms that are free for the chosen dates, and when the preferred room is taken, suggest the closest alternatives (a similar room, or nearby dates). This is where booking and recommendation genuinely interact, which none of the archived abstracts describe; it builds on the availability checking in #554.
4. **Use reviews (gap 3).** Score rooms or hotels on aspects mentioned in reviews (cleanliness, location, staff, value), building on the hotel-review sentiment work in #636 and the review-based restaurant recommendations in #540. A simple classifier, or existing per-aspect star ratings, is enough at this level.
5. **Measure it (gap 4).** Hold out some bookings or ratings and report hit rate or precision at k against a popularity baseline, or run a small user study with classmates. None of the related abstracts show this, and it gives the report a result rather than just a feature list.
6. **If a manager-side ML feature is wanted, skip cancellation forecasting.** #622/#463 already did it for hotel bookings; no archived hotel project describes demand or occupancy forecasting (gap 5).

## 9. Possible new directions (suggestions)
Also suggestions. Each changes the project's framing, so check scope with the supervisor.

- **Homestay matching for Nepal (gap 6).** Match travellers to homestays by preferences and host availability. Homestays appear only in #185, and no booking or recommendation project covers them.
- **Natural-language room search.** Let a guest type "a quiet double room near Thamel under Rs 3000 for two nights" and turn it into filters plus a ranking. #620/#461 used LLMs and embeddings for travel destinations; applying the idea to room search with live availability has not been done in this archive. A keyword or TF-IDF version keeps it within a semester's scope.
- **Location-aware stays.** Recommend stays near a destination or event using distance, as #57 did with Haversine distance for baby-friendly places and as #185 did for finding the nearest hotels.
- **Pricing assistant for small hotels (gap 5).** Suggest room rates by season, weekday and expected occupancy. #608 shows dynamic pricing in ride sharing; no archived hotel project describes it. This would likely need a public dataset or simulated data.

## 10. Sources
- #554: Pahuna Inn – A Hotel Reservation System using date-overlap algorithm (2025, Project II, BSc.CSIT), by Tejesh Shrestha
- #493: TRAVEL AND STAY MANAGEMENT APPLICATION (2025, Project I, BCA), by Bibek Kumar Ray
- #349 and #374: Hotel Booking Management System (2024, Project II and Minor Projects, BSc.CSIT), by Amulya Kumar Dahal. Same title, author and year under two IDs, so treated as one project; title only, no abstract.
- #499: Room Booking System (2025, Project I, BCA), by Yujina Shrestha
- #622 and #463: IMPLEMENTATION OF DECISION TREE AND RANDOM FOREST ALGORITHM TO FORECAST HOTEL BOOKING (#622) and Implementation of Decision Tree on Random Forest Algorithm for forecasting Hotel Reservation Cancellation (#463) (2024, Final Year Project, BSc.CSIT), by Saugat Dahal. Near-identical titles, same author and year, so treated as one project uploaded twice; #463 is title only.
- #614 and #453: ONLINE BIKE RENTAL MANAGEMENT SYSTEM IMPLEMENTING COSINE SIMILARITY ALGORITHM (#614) and Online bike rental system using cosine similarity algorithm (#453) (2024, Final Year Project, BSc.CSIT), by Parikshit Gurung. Near-identical titles, same author and year, so treated as one project uploaded twice; #453 is title only.
- #475: Wheels On Demand: A Web Application For Car Rentals Using Content-Based Recommendation Algorithm (2024, Final Year Project, BSc.CSIT), by Swikriti Suwal. Title only.
- #474: Movie Booking Application with Content Based Filtering (2024, Final Year Project, BSc.CSIT), by Sumegha Shrestha. Title only.
- #540: RESTAURANT RECOMMENDATION AND FOOD ORDERING WEB APPLICATION (2025, Project II, BSc.CSIT), by Pratyusha Chapagain
- #611: EASYHOME: A WEB APPLICATION FOR HOME SERVICES USING KNN AND CONTENT-BASED RECOMMENDATION ALGORITHM (2024, Final Year Project, BSc.CSIT), by Namuna Sharma
- #636: SENTIMENT ANALYSIS OF TWEETS RELATED TO HOTELS (USING MACHINE LEARNING) (2021, Minor Projects, BSc.CSIT), by Saurav Adhikari
- #620 and #461: Enhancing Travel Destination Recommendations: A Novel Approach Using Semantic Analysis through GraphRAG and Large Language Models (2024, Final Year Project, BSc.CSIT), by Yokibha Chapagain (#620); Sarbagya Sapkota, Yokibha Chapagain (#461). Same title and year under two IDs, so treated as one project; #461 is title only.
- #13: PLACE RECOMMENDATION SYSTEM (2017, Final Project, BSc.CSIT), by Asmit Prasai
- #525: ROOM RENTING WEB APPLICATION (2025, Project I, BSc.CSIT), by Pratishma Acharya
- #57: BABY FRIENDLY PLACES RECOMMENDATION (2017, Project II, BSc.CSIT), by Shreha Regmi
- #608: MPLEMENTATION OF KNN AND DYNAMIC PRICING ALGORITHM IN RIDE SHARING APPLICATION (2024, Final Year Project, BSc.CSIT), by Dashain Bhandari. The title is spelled this way in the archive.
- #185: TRAVERSIFY WEB APPLICATION (2019, Project II, BSc.CSIT), by Nabina Khadka

Searched 620 archived projects (2017-2026), both streams and all project types, with queries: "hotel booking reserv room accommodat guest"; "recommend collaborat filter content similar prefer personaliz"; "homestay hostel lodge resort motel stay tourism tourist travel trek"; "rent rental property apartment flat house landlord tenant listing"; "booking reserv recommend suggest"; "hotel hospitality"; "review rating sentiment feedback opinion aspect"; "price pricing dynamic demand forecast predict occupancy season"; "hotel room location nearby geolocat map distance budget amenit"; "wheels demand car rental movie ticket cinema seat"; "cold start hybrid matrix factoriz knowledge constraint context aware"; "checkin checkout inn reception front desk housekeep vacancy availab"; "homestay"; "overbook"; "cancel"; "embedding semantic"; "chatbot hotel"
