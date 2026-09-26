I checked your proposal against all 620 projects in the ProjectHub archive dump (`sql/projecthub26maydump.sql`, 2017–2026). **It isn't a duplicate, but the core task has been done three times at DWIT, so your proposal needs to say how yours is different.**

**Fake-news detection has been done three times:**
- #169 *Fake News Detection using Logistic Regression* (2019, Project II): classifies headlines with Logistic Regression and Linear SVM.
- #195 *Fake News Detection using Supervised Learning* (2020, Final Project): a web app that returns true/false with a "truth probability score".
- #505 *Smart News Portal ... and Fake News Detection* (2025, Final Year Project): a MERN portal using Logistic Regression, Decision Tree, Random Forest and Gradient Boosting. This one is from last year's batch, so your supervisor may know it.

**What's new in yours:** going by the abstracts, none of the three:
- handles Nepali text
- uses a transformer
- rates source credibility
- runs as a browser extension

No project combines those features. Each one has separate DWIT precedent you can cite for feasibility:
- Nepali news corpora: #121 (16,719 crawled Nepali news documents) and #134
- a Chrome extension: #108
- URL-level classification: #18
- BERT and transformer fine-tuning: #339 and #217

**Before you send it, I'd:**
1. Put the new parts in the title (Nepali, transformer, source credibility, extension). Don't open with "Fake News Detection".
2. Add a short DWIT related-work paragraph citing #169, #195 and #505.
3. Use their classical models as your baselines against mBERT and XLM-R. That directly answers "what does the transformer add?"
4. Add a dataset plan. The archive has no labelled Nepali credibility data (#121 is labelled by topic), so this is your biggest risk.
5. Keep article flags and source scores separate. Otherwise the model just learns which outlet an article came from.

**Limits of this check:**
- The archive only has titles, abstracts and tags, not full reports.
- 101 of the 154 projects from 2024 have no abstract, so #456 *News Portal with Sentiment Analysis* (2024) couldn't be assessed.
- There was no embedding model here, so the search was by keywords plus TF-IDF, not by meaning.

Skim the full PDFs of #505, #195 and #169 before you finalise.

The full report has the quoted evidence, a comparison table, the timeline, gaps, more suggestions and the archive file paths:
`D:\RAG\prior-work-report-workspace\iteration-1\eval-2-fake-news-different-wording\without_skill\run-1\outputs\prior_work_report.md`
