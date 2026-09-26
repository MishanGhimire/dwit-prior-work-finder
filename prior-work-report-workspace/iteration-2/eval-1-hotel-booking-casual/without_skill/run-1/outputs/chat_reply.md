Short answer: **plain hotel booking systems have been done several times at DWIT, most recently in 2024–2025. I couldn't find any project that combines hotel booking with room recommendations.** The catch is that "booking app + recommender" is a very common DWIT pattern in other areas, so just applying it to hotels isn't enough. You need a twist that only makes sense for hotels.

I checked all 620 projects in the ProjectHub dump in this folder (`sql/projecthub26maydump.sql`, last upload May 2026), searching titles, abstracts and tags.

**Closest existing work**
- **Hotel/room booking:**
  - *Pahuna Inn – A Hotel Reservation System using date-overlap algorithm* (2025, 5th sem) offers "real-time room availability checks, booking confirmations".
  - *Hotel Booking Management System* (2024, 3rd sem). No abstract is archived.
  - *Room Booking System* (2025, BCA 4th sem).
  - *Travel and Stay Management Application* (2025, BCA 4th sem).
  - None of these mentions recommendations.
- **Machine learning on hotel data:**
  - Hotel booking cancellation prediction with Decision Tree/Random Forest (2024 final year).
  - Sentiment analysis of hotel tweets (2021): positive/negative only, 87% accuracy.
- **Booking + recommender in other areas:**
  - Bike rental with cosine similarity, 2024 final year.
  - Car rental and movie booking with content-based filtering, 2024 final year.
  - Home services with KNN + content-based filtering, 2024 final year.
  - Restaurant recommendation + ordering, 2025 5th sem.
- **Travel recommenders:**
  - Destinations via GraphRAG + LLMs (2024 final year).
  - Places via collaborative filtering (2017).

**What would make yours different**
A booking system with a TF-IDF/cosine recommender would basically be the bike or car rental project with hotels instead of vehicles. The new part should come from what makes recommending hotel rooms a different problem:

1. **Only recommend rooms that are actually free.** Check that a room is available for the whole stay (a date-overlap check), then rank the rooms that pass. When the best room is taken, suggest close alternatives: ±1 day, a similar room, or a nearby hotel. None of the archived booking/rental recommenders says it takes dates into account.
2. **Work for guests with no history (the "cold start" problem).** People book hotels a few times a year, so there isn't enough history to recommend from past behaviour. Rank from what the guest tells you in the search: dates, budget, number of guests, amenities, location. No abstract in the archive mentions cold start.
3. **Score reviews by aspect.** Rate hotels on cleanliness, location, value, noise etc. instead of only positive/negative, and weight those by what the guest cares about.
4. **Explain each suggestion**, e.g. "free for your dates · in budget · 4.6 cleanliness". Cheap to build and it demos well.
5. **Measure how good the recommendations are.** Compare your method against a "most popular" baseline and plain cosine similarity, using standard ranking metrics (precision@K, NDCG). Recent archive abstracts say "improved accuracy" but report no numbers, so this alone sets you apart.

For 6th sem, I'd make **1 + 2 the core, add 3 or 4, and do 5 properly**. A working title could be *"Availability-Aware Hotel Room Recommendation Using Constraint Filtering and Aspect-Based Review Scoring"*. In your proposal, cite Pahuna Inn and the cancellation-prediction project as related work.

**Caveats:**
- ProjectHub only has BSc CSIT 6th-sem projects from 2017 and 2019, so your recent seniors' 6th-sem projects aren't in it.
- About 16% of entries have no abstract, and I couldn't search the full reports.
- Run the idea past your supervisor or seniors before you lock it in.

I saved a full report with quotes, years, project IDs and a table of gaps: `prior-work-report-workspace\iteration-1\eval-1-hotel-booking-casual\without_skill\run-1\outputs\prior_work_report.md`
