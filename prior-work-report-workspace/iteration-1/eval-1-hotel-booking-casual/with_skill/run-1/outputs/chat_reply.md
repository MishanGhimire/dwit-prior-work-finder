Short answer: the **booking** part has been done several times at DWIT, but **hotel room recommendations** haven't. At least, nothing in the ProjectHub archive does them.

**What's already there.** I searched all 620 archived projects and found 12 related ones: 4 closely related, 4 partly related and 4 only loosely related.
- **The closest** is #554, *Pahuna Inn – A Hotel Reservation System using date-overlap algorithm* (2025). It's a hotel booking system with real-time room availability, so it overlaps heavily with the booking half of your idea. Other close ones are #493 Travel and Stay Management Application (2025), #499 Room Booking System (2025) and #374/#349 Hotel Booking Management System (2024, title only). A plain booking system would mostly repeat these.
- **Nobody has done room recommendations for hotels**, but adding a recommender to a booking or shopping app is very common. Examples are bike rental with cosine similarity (#614), movie booking with content-based filtering (#474), and three sem-6 projects from 2025 (#485, #486, #487). So hotel booking plus basic content-based filtering would look like the same recipe moved to a new domain.

**How to make it your own:** treat booking as the easy part, and make the recommender your real contribution, designed around how hotels work:
1. Only recommend rooms that are actually free for the guest's dates, group size and budget, then rank them by how well they fit. None of the archived recommenders check availability.
2. Plan for first-time guests, since most people rarely book hotels. Start from their stated preferences plus room popularity, and switch to a hybrid method as booking data builds up.
3. Test it against a simple baseline such as "most popular rooms". The closest past recommenders give no results in their abstracts.

Extras if you have time: rank rooms using review sentiment (#636 analysed hotel review sentiment, but as a separate project), or let guests search in plain language, like "quiet room near Thamel under Rs 3000" (#620 used LLMs for travel destinations).

One caveat: I only had titles and abstracts to go on, and #374/#349 has no abstract, so it's worth asking your supervisor what it covered.

Full report with evidence and sources: `D:\RAG\prior-work-report-workspace\iteration-1\eval-1-hotel-booking-casual\with_skill\run-1\outputs\2026-09-26-hotel-booking-room-recommendations.md`
