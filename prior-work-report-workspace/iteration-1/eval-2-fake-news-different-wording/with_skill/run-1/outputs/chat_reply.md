I checked your proposal against the DWIT ProjectHub archive (620 projects, 2017–2026) and wrote a prior-work report.

**Verdict: partly covered.** Fake news detection has been done at DWIT before, but the parts that make your proposal distinct have not.

**Closest match: #505, "Smart News Portal with Personalized Content, Advanced Search, and Fake News Detection" (2025, Final Year Project). Relevance: Medium.**
- It tackles the same problem: detecting fake news in real time.
- It uses classical ML (logistic regression, decision tree, random forest, gradient boosting) inside its own news portal.
- Its abstract doesn't say what language its news was in, and it has no source rating or browser extension.

**Two more Medium matches:**
- #195 (2020): a web app that labels news you enter as true or false and gives a "truth probability score".
- #169 (2019): classified news headlines from social media with logistic regression and an SVM.

**11 lower-relevance projects are background. Some are useful to build on:**
- #121 (2019) built a Nepali news collection of 16,719 articles from Nepali news sites for topic classification.
- #22 and #108 are earlier browser or web extension projects.
- #217 and #339 used pretrained transformer models (TAPAS and BERT), but for other tasks.

**What I didn't find in the archive:**
- detecting misleading news in Nepali-language text
- rating how credible a news source is
- fine-tuned or multilingual transformers used to classify text
- checking articles inside the news sites people already read

One caveat: the three fake news abstracts don't say what language their data was in, so I can't completely rule out Nepali data.

**Most useful suggestion:** use those three projects as your baseline. Train their classical models (from #169, #195 and #505) on the same Nepali dataset and show how much mBERT or XLM-R improves on them. That answers "how is this different from #505?" before your supervisor asks.

Two more points from the report:
- Plan your labelled Nepali data early. #121 shows Nepali news sites can be crawled, but collecting articles labelled as misleading will be the hard part.
- Build the source rating as a separate part of the system, because nothing in the archive covers it.

Report: `D:\RAG\prior-work-report-workspace\iteration-1\eval-2-fake-news-different-wording\with_skill\run-1\outputs\2026-09-26-nepali-news-credibility-extension.md`

Every project ID and quote in the report was checked against the archive. The archive only holds titles and abstracts, so it's worth skimming the full reports of #505 and #195 before you meet your supervisor.
