# Prior-work report: Hotel booking system with room recommendations

## 1. Proposed topic
A hotel booking system where guests search for rooms and book them for specific dates, and the system recommends rooms that suit each guest. Hotel staff manage rooms and bookings. It is planned as a 6th-semester BSc CSIT project at DWIT. The student didn't say which recommendation method, platform (web or mobile) or data source they would use, so this report leaves those open. It reads "room recommendations" as suggestions shown to guests, not as room allocation for hotel staff.

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #554 Pahuna Inn – A Hotel Reservation System using date-overlap algorithm | 2025 | Project II | High | Hotel reservation system with real-time room availability checks and booking confirmation. Its abstract mentions no recommendations |
| #493 TRAVEL AND STAY MANAGEMENT APPLICATION | 2025 | Project I | High | Accommodation booking platform for Nepal, plus travel planning. It claims "personalized services" but describes no recommender |
| #499 Room Booking System | 2025 | Project I | High | Web room booking: admins manage rooms and users book them for specific dates. It doesn't say the rooms are hotel rooms |
| #374 / #349 Hotel Booking Management System | 2024 | Minor Projects / Project II | High (by title only) | Same topic by title. With no abstract, its features are unknown |
| #622 / #463 IMPLEMENTATION OF DECISION TREE AND RANDOM FOREST ALGORITHM TO FORECAST HOTEL BOOKING | 2024 | Final Year Project | Medium | Hotel booking web app for customers and admins with machine learning on top. The ML predicts cancellations, not recommendations |
| #614 ONLINE BIKE RENTAL MANAGEMENT SYSTEM IMPLEMENTING COSINE SIMILARITY ALGORITHM | 2024 | Final Year Project | Medium | The same recipe in another rental domain: a booking system plus cosine-similarity recommendations |
| #474 Movie Booking Application with Content Based Filtering | 2024 | Final Year Project | Medium (by title only) | Its title points to a booking app with a content-based recommender. No abstract |
| #13 PLACE RECOMMENDATION SYSTEM | 2017 | Final Project | Medium | Travel recommender that uses user-based collaborative filtering to suggest places to visit. No booking |
| #620 / #461 ENHANCING TRAVEL DESTINATION RECOMMENDATIONS: A NOVEL APPROACH USING SEMANTIC ANALYSIS THROUGH GRAPHRAG AND LARGE LANGUAGE MODELS | 2024 | Final Year Project | Low | Travel recommendations using LLMs. It suggests destinations, not rooms, and has no booking |
| #540 RESTAURANT RECOMMENDATION AND FOOD ORDERING WEB APPLICATION | 2025 | Project II | Low | Personalised recommendations and ordering in one app, including review-based recommendations, but for restaurants |
| #525 ROOM RENTING WEB APPLICATION | 2025 | Project I | Low | Room search by preferences with filters, but for long-term rentals between renters and landlords |
| #636 SENTIMENT ANALYSIS OF TWEETS RELATED TO HOTELS (USING MACHINE LEARNING) | 2021 | Minor Projects | Low | Classifies the sentiment of hotel reviews and tweets. Analysis only, with no booking or recommendation |

Some projects are cited below only for a single technique and are not close matches: #485, #486 and #487 (recommenders in 2025 sem-6 projects), #279 (recommending to new users), and #608 and #343 (pricing).

## 3. Similarity analysis
**Verdict: partly covered.** DWIT students have built the booking half of this idea several times, most recently in 2024-2025. No project in this archive has built the room-recommendation half for hotels. Adding a recommender to a booking or shopping app is very common in other domains, though.

- **Booking: largely covered.** There are four distinct hotel or room booking projects from 2024-2025: #554, #493, #499 and #374/#349. #622's cancellation-forecasting system also includes a booking web app. Between them, their abstracts cover room availability checks, booking for specific dates, admin room management, and separate customer and admin interfaces. A booking system on its own would largely repeat these.
- **Room recommendations for hotels: not covered.** No title, tag or abstract in the archive combines hotel or room booking with recommending rooms to guests. The closest are #493 and #622. #493 mentions "personalized services" but doesn't say how they work. #622 applies machine learning to hotel bookings, but it predicts cancellations for managers.
- **Booking app plus recommender: common elsewhere.** Several projects add a recommender to an app where users book, order or buy:
  - #614: bike rental with cosine similarity
  - #474: movie booking with content-based filtering (title only)
  - #540: restaurant ordering with recommendations
  - three 2025 projects from the 6th semester, the semester you're in: #485 (collaborative filtering), #486 (content-based filtering) and #487 (TF-IDF with cosine similarity)

  In all, 38 of the 620 archived records have "recommend" in their title (some of these are duplicate uploads). Hotel booking plus a standard content-based recommender would therefore look like a known recipe moved to a new domain, not a new idea.
- **Travel recommendation: partly related.** #13 (2017) recommended travel places using user-based collaborative filtering. #620/#461 (2024) recommended travel destinations using semantic analysis and LLMs. Neither recommends rooms or handles booking.

## 4. Evidence
> "It provides features such as real-time room availability checks, booking confirmations, and secure customer data handling through an integrated platform." (#554, 2025)

> "It provides a web-based platform where administrators can manage room details, and users can register, log in, and book rooms for specific dates." (#499, 2025)

> "It provides a centralized, user-friendly platform where customers can book accommodations and manage travel plans efficiently." (#493, 2025)

> "By focusing on reliability, affordability, and personalized services" (#493, 2025)

> "It proposes a predictive system that analyzes historical booking data to forecast the likelihood of cancellations using machine learning techniques, specifically Decision Tree and Random Forest algorithms." (#622, 2024)

> "the system incorporates a cosine similarity algorithm that analyzes user browsing behavior and recommends bikes with similar features to previously viewed options." (#614, 2024)

> "It uses a content-based filtering algorithm to suggest products based on user preferences and product features" (#486, 2025)

> "It also incorporates recommendation systems using collaborative filtering and popularity-based ranking to enhance personalized content discovery and user engagement." (#485, 2025)

> "the system incorporates a recommendation engine using TF-IDF and cosine similarity to suggest relevant gigs based on user interests." (#487, 2025)

> "Place Recommendation System is a user-based recommendation system that recommends traveling places to the users according to their past history and similarity mapping with other users." (#13, 2017)

> "It uses semantic analysis, GraphRAG (Graph Reasoning with Augmented Graphs), and large language models (LLMs) to generate personalized and context-aware travel suggestions." (#620, 2024)

> "providing personalized restaurant recommendations based on user preferences, dietary needs, and reviews." (#540, 2025)

> "Users can search for rooms based on their preferences, while only registered users can post room advertisements." (#525, 2025)

> "The project utilizes Natural Language Processing (NLP) techniques to process and classify customer sentiments as positive or negative based on tweets and review data." (#636, 2021)

> "we propose a movie recommendation system that has the ability to recommend movies to a new user as well as others." (#279, 2022)

## 5. Differences
- **vs #554, #499 and #374/#349 (hotel and room booking):** Where they have an abstract, it describes booking and availability only, so recommendations would be your addition. The booking features themselves wouldn't be new. #374/#349 has no abstract, so it may have had extra features that the archive doesn't show.
- **vs #493:** It adds travel planning and communication between hotels and travel agencies. It mentions personalised services, but its abstract doesn't say whether it recommends anything, so the archive can't show how close it is on that point.
- **vs #622/#463:** Same domain, and it also uses machine learning, but its ML serves hotel managers (cancellation risk). Yours would serve guests (which room to book).
- **vs #614 and #474:** Same recipe, different domain. Hotel rooms bring their own constraints: stays run over several nights, and rooms have a capacity, a nightly price and a location. #614's abstract says its recommendations come from browsing similarity and doesn't mention availability. #474 has no abstract to compare against.
- **vs #13 and #620/#461:** They recommend places or destinations to visit, not rooms that can be booked, and neither handles booking. #13 builds its recommendations from users' rating histories.
- **vs #525:** It filters rental listings by what the user asks for. That is search by preference, not recommendation, and it's for long-term rentals, not hotel stays.

## 6. Time gap
- All the hotel and room booking projects date from 2024-2025: #374/#349 and #622/#463 from 2024, and #554, #493, #499 and #525 from 2025. On the booking side there is almost no time gap. It's a current, popular topic, so a plain booking system will look familiar.
- The closest travel recommender, #13, is from 2017, about nine years ago, and used classic user-based collaborative filtering. The 2024 travel project #620/#461 used semantic analysis and LLMs, including a Llama-3.2-1b model run through Ollama.
- *General context, not archive evidence:* Since 2017, pretrained text embeddings and small open-source language models that run on an ordinary laptop have made semantic search over room descriptions and guest reviews realistic for a student project. Public hotel booking and review datasets are also available online (for example on Kaggle), which you could use to test a recommender offline.

## 7. Potential gaps
The points below are based only on the titles, tags and abstracts in this archive, which holds one institution's past projects, not the wider literature.
- **No hotel room recommender.** No project in the archive recommends hotels or rooms to guests. However, 105 of the 620 records have a title but no abstract, including #374/#349 "Hotel Booking Management System". An unmentioned recommender feature can't be ruled out.
- **No recommendations that check availability.** No recommender abstract in the archive links its recommendations to dates, slots, capacity or availability. #614, for example, recommends based on browsing similarity.
- **Guests with no history.** The travel recommender here depended on users' rating history (#13). Recommending to new users is mentioned only for movies (#279), and no lodging project deals with it.
- **Reviews not used in lodging recommendations.** Hotel review sentiment has been analysed only as a separate task (#636, 2021). #540 used reviews to make recommendations, but for restaurants.
- **Little evaluation evidence.** The recommenders closest to your plan claim improvements without giving any figures in their abstracts. For example, #614 says only that it "improves accuracy in suggestions", and #486 claims "improving recommendation accuracy compared to generic systems". The archive can't show how well they worked, though their full reports may contain more.
- **No room pricing work.** Price prediction and dynamic pricing appear for flights (for example #343) and ride-sharing (#608), but not for hotel rooms.

## 8. Improvement directions (suggestions)
*These are suggestions, not findings from the archive.*
1. **Make the recommender your main contribution and keep booking simple.** #554, #499 and #493 already cover availability, booking and admin features, so those won't count as new. Put your effort into the recommendation logic and into testing how well it works.
2. **Only recommend rooms that can actually be booked.** First filter by the guest's dates (like the date-overlap check in #554's title), group size and budget. Then rank the remaining rooms by how well they match the guest, for example with content-based similarity over room type, amenities, price and location. This fills the availability gap left by browsing-similarity recommenders like #614.
3. **Plan for guests with no history.** Most people stay in hotels only occasionally, so user-based collaborative filtering like #13's would have little data to work with. Start from what the guest tells you (budget, reason for the trip, must-have amenities) plus how popular each room is. Mix in collaborative signals as bookings and ratings build up. #279 used hybrid filtering to recommend movies to new users.
4. **Use review text, not just star ratings.** Score rooms or hotels on the sentiment of their reviews, or on specific aspects such as cleanliness, location and staff, and include that score in the ranking. #636 classified hotel review sentiment as a stand-alone task, and #540 used reviews in restaurant recommendations. No lodging project in the archive combines the two.
5. **Test your recommender against a simple baseline.** For example, hide each test user's most recent booking and check whether your top five recommendations include it. Compare that against showing the most popular or cheapest available rooms. The closest archived recommenders (#614, #486, #540) report no figures in their abstracts, so results like this would make your project stand out.

## 9. Possible new directions (suggestions)
*These are suggestions, not findings from the archive.*
1. **Room search in plain language.** A guest could type something like "quiet double room near Thamel under Rs 3,000 with breakfast", and the system would rank rooms by what the request means instead of by fixed filters, using text embeddings or a small LLM. #620/#461 used semantic analysis and LLMs for travel destinations, but not for rooms that can be booked.
2. **Price-aware recommendations.** Predict room price trends, or point guests to the best-value dates and rooms, drawing on flight fare prediction (#343) or dynamic pricing in ride-sharing (#608). No project in this archive looks at hotel room pricing.
3. **Link the guest side and the hotel side.** Combine guest recommendations with hotel-side cancellation prediction like #622's, for example by offering rooms likely to be freed by cancellations to guests who match them. This is a bigger job and probably better suited to a final-year project than a 6th-semester one.

For a 6th-semester project, directions 2, 3 and 5 from section 8 would probably be enough on their own. Add 4 if you have time.

## 10. Sources
- #554: Pahuna Inn – A Hotel Reservation System using date-overlap algorithm (2025, Project II), by Tejesh Shrestha
- #493: TRAVEL AND STAY MANAGEMENT APPLICATION (2025, Project I), by Bibek Kumar Ray
- #499: Room Booking System (2025, Project I), by Yujina Shrestha
- #374 / #349: Hotel Booking Management System (2024, Minor Projects for #374 and Project II for #349), by Amulya Kumar Dahal. The same title, year and author were uploaded twice. Title only, with no abstract.
- #622: IMPLEMENTATION OF DECISION TREE AND RANDOM FOREST ALGORITHM TO FORECAST HOTEL BOOKING (2024, Final Year Project), by Saugat Dahal
- #463: Implementation of Decision Tree on Random Forest Algorithm for forecasting Hotel Reservation Cancellation (2024, Final Year Project), by Saugat Dahal. Very likely the same project as #622 uploaded twice: the title is almost the same, and the author, year and type match. Title only.
- #614: ONLINE BIKE RENTAL MANAGEMENT SYSTEM IMPLEMENTING COSINE SIMILARITY ALGORITHM (2024, Final Year Project), by Parikshit Gurung
- #474: Movie Booking Application with Content Based Filtering (2024, Final Year Project), by Sumegha Shrestha. Title only.
- #13: PLACE RECOMMENDATION SYSTEM (2017, Final Project), by Asmit Prasai
- #620 / #461: ENHANCING TRAVEL DESTINATION RECOMMENDATIONS: A NOVEL APPROACH USING SEMANTIC ANALYSIS THROUGH GRAPHRAG AND LARGE LANGUAGE MODELS (2024, Final Year Project), by Yokibha Chapagain (#620) and by Sarbagya Sapkota and Yokibha Chapagain (#461). Duplicate upload; #461 is title only.
- #540: RESTAURANT RECOMMENDATION AND FOOD ORDERING WEB APPLICATION (2025, Project II), by Pratyusha Chapagain
- #525: ROOM RENTING WEB APPLICATION (2025, Project I), by Pratishma Acharya
- #636: SENTIMENT ANALYSIS OF TWEETS RELATED TO HOTELS (USING MACHINE LEARNING) (2021, Minor Projects), by Saurav Adhikari
- #485: SMART VIDEOPLAYER- A VIDEO SHARING PLATFORM USING USER-BASED COLLABORATIVE FILTERING (2025, Project II), by Pariskrit Bhagat
- #486: CLICK CART: AN E-COMMERCE WEBSITE USING CONTENT-BASED FILTERING (2025, Project II), by Abhigya Karmacharya
- #487: COSINE ALGORITHM FOR SKILL BASED JOB RECOMMENDATION* (2025, Project II), by Safal Baniya
- #279: Web App For Movie Recommendation System Using Hbrid Filtration (2022, Project I), by Prashant Neupane
- #608: MPLEMENTATION OF KNN AND DYNAMIC PRICING ALGORITHM IN RIDE SHARING APPLICATION (2024, Final Year Project), by Dashain Bhandari
- #343: Flight Fare Prediction (2023, Project III), by Kshitiz Shrestha

Searched 620 archived projects (2017-2026) with queries: "hotel booking reserv room accommodat hospitali lodge"; "recommend collaborative filtering content personali preference rating similarity"; "travel touris tourist guest trip destination homestay stay itinerar"; "hotel room accommodat recommend suggest"; "review sentiment aspect feedback opinion hotel"; "price pricing dynamic fare predict demand forecast cancel"; "cold start hybrid context location aware implicit". Every record's title, tags and abstract were also checked for lodging words (hotel, room, accommodation, lodge, homestay, hostel, resort, hospitality) appearing alongside recommendation words. None of them described a hotel or room recommender.
