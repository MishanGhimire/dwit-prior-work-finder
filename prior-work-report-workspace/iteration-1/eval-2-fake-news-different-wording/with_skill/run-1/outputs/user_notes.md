# User notes

**Assumptions (made without asking the user):**
- **What "Nepali online news" means.** I took it to mean Nepali-language (Devanagari) articles on Nepali news websites. If the student also means English-language outlets in Nepal, #80/#639 (sentiment analysis of an English-language newspaper in Nepal) becomes a little more relevant. The verdict doesn't change.
- **What "rates how credible the source is" means.** I took it to mean a score for each outlet or website, separate from the flag on each article.
- **Who the users are.** The proposal doesn't say, so I assumed general news readers.

**Uncertainties in the evidence:**
- **Data language of the fake news projects.** The abstracts of #169, #195 and #505 don't say what language their data was in. The report says so and doesn't assume English, so the "no Nepali-language misinformation work" gap is marked as uncertain.
- **#80 and #639.** I treated them as one duplicate upload, even though they are filed under different types and semesters: Final Project, semester 7, and Major Projects, semester 5. They share the title, the year and the reported accuracies (73% and 80%).
- **#339's author.** The record lists "Sushant Timalsina" twice. The report shows the name once, with a note.
- **#195's tags.** They look unreliable: they include "E-commerce" and "Recommendation" for a fake news project. So where a method comes only from its tags (Naïve Bayes, logistic regression), the report says it comes from the tags.
- **General context in section 6.** The points about mBERT (2018), XLM-R (2019), AI chatbots since late 2022 and Chrome's Manifest V3 come from general knowledge, not the archive. The report labels them that way.

**Where I departed from the skill's defaults:**
- **Number of searches.** The skill suggests 2–4 searches; I ran 11 to cover different ways past students might have described the idea. All 11 queries are listed in the report footer.
- **Report length.** The body runs somewhat past the skill's five-minute reading target: about 2,400 words including the table and quotes. That comes from the 10-section template, 14 related projects and the evidence quotes. I cut repeated text once.
- **Report location.** As instructed, the report is in the eval outputs folder, not in `D:\RAG\reports\`. The file name follows the skill's `<date>-<topic-slug>.md` pattern, using today's date (2026-09-26).
- **How I verified the report.** I used an inline Python script piped in through a heredoc (`python -B -`), so no helper file or .pyc cache was written outside the outputs folder.
