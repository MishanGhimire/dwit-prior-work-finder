# Prior-work check: Nepali news credibility browser extension

**Proposal checked (as you described it):** a browser extension that flags misleading or unreliable Nepali online news articles and rates how credible the source is, using a fine-tuned multilingual transformer (mBERT or XLM-R).

**Checked against:** the ProjectHub archive dump in this workspace (`D:\RAG\sql\projecthub26maydump.sql`): 620 Deerwalk Institute of Technology (DWIT) project records, BSc.CSIT and BCA, archive years 2017 to 2026. Checked on 2026-09-26.

**How to read this:** every claim about a past project cites its ProjectHub record number (`#id`). Quoted text is copied from the archived abstracts (whitespace tidied; `...` marks a cut). Anything under "Suggestions" is my recommendation, not a fact from the archive.

---

## Bottom line

- **The core task has been done at DWIT before.** Three archived projects are about fake-news detection: #169 (2019), #195 (2020) and #505 (2025, a Final Year Project from last year's batch). If your title leads with "fake news detection", your supervisor will probably think of these, especially #505.
- **None of those three has your four distinguishing features.** Going by their abstracts:
  - none works on Nepali-language text (none mentions Nepal, Nepali, or the language of its data)
  - none uses a transformer (they name Logistic Regression, Linear SVM, Naïve Bayes, Decision Tree, Random Forest and Gradient Boosting)
  - none rates how credible a source is (all three judge individual news items)
  - none is a browser extension (#195 is a web app, #505 is a MERN news portal, #169 does not say)
- **No archived project combines those features.** Each one does have separate DWIT precedent you can cite to show it is feasible: Nepali news corpora (#121, #134), news crawling (#80, #232), a Chrome extension (#108), URL-level classification (#18), and BERT or transformer fine-tuning (#339, #217).
- **Verdict: not a duplicate, but you need to position it explicitly.** Name #169, #195 and #505 in the proposal and say how yours differs. The combination of Nepali text, a transformer model, and source-credibility rating is the original part, so put it in the title and objectives.

---

## 1. Related DWIT projects

The overlap levels are my judgement, not a computed score:

- **High:** same core task.
- **Medium:** same kind of data (news text from Nepal), different task.
- **Low:** shares one building block.

Titles below have tidied capitalisation. Exact archived titles are in section 9.

| # | Project | Year | Type | Overlap | Why it is related |
|---|---|---|---|---|---|
| 505 | Smart News Portal with Personalized Content, Advanced Search, and Fake News Detection | 2025 | Final Year Project | High | Real-time fake-news detection with a stated reliability goal. The most recent match. |
| 195 | Fake News Detection using Supervised Learning | 2020 | Final Project | High | Fake-news web app that outputs a truth probability score |
| 169 | Fake News Detection using Logistic Regression | 2019 | Project II | High | Detects fake news headlines |
| 121 | Nepali News Classification using Naïve Bayes | 2019 | Final Project | Medium | Built a Nepali news corpus by crawling national news portals |
| 134 | Sentiment Analysis of Nepali News | 2019 | Final Project | Medium | Classifies Nepali news headlines. Its motivation is unchecked online publishing. |
| 80 (re-uploaded as #639) | Sentiment Analysis of News | 2018 | Final Project | Medium | Crawls a Nepali English-language newspaper and classifies headlines |
| 232 | Sentiment Analysis of News Portal using Machine Learning | 2021 | Final Project | Medium | Scrapes a news portal and classifies headlines |
| 456 | News Portal with Sentiment Analysis | 2024 | Final Year Project | Unknown | Title only. The archive has no abstract for it. |
| 198 | News Classification using Naïve Bayes | 2020 | Final Project | Low | Topic classification of English news |
| 108 | YouTube Music Companion: A Google Chrome Extension | 2018 | Project I | Low | The only browser extension in the archive |
| 18 | Lexical Based Malicious URL Detection using Neural Network | 2017 | Final Project | Low | Classifies sources (URLs) fast enough for real-time use |
| 339 | Improving Text Recognition in OCR using BERT and Levenshtein Distance | 2023 | Project III (BCA) | Low | The only project that uses BERT |
| 217 | Implementing TAPAS Architecture to Query Structured Data using Plain Human Language | 2021 | Final Project | Low | Fine-tuned a transformer model (TAPAS) |
| 114 | Language Modeling for Nepali Language using Character-Level CNN-LSTM | 2019 | Final Project | Low | Nepali NLP: the morphology problem |
| 29 / 133 | Parts-of-Speech Tagger for Nepali Text using SVM | 2017 / 2019 | Final Project | Low | Nepali text resources (Nepali National Monolingual Written Corpus) |
| 345 | Deepfake Detection using Deep Learning | 2023 | Project III (BCA) | Low | Media authenticity and trust, but for video |

---

## 2. Evidence from the archive

### Same task: fake-news detection

**#169: Fake News Detection using Logistic Regression** (2019, Project II, semester 6)
- "The purpose of this project is to detect fake news headlines that are circulated on social medias and have created a bias amongst people for a specific group usually political" [#169]
- "based on classifier (logistic regression and Linear SVM) from sklearn" [#169]

**#195: Fake News Detection using Supervised Learning** (2020, Final Project, semester 7)
- "This web application detects the fake news present on an online medium using Supervised Learning Algorithms." [#195]
- "a dataset was used with various information such as subject, body, writer and the context of the statement" [#195]
- "This web application gives the results as whether the news entered is true or false and also provides the truth probability score." [#195]
- Its tags list Naïve Bayes and Logistic Regression.

**#505: Smart News Portal ... and Fake News Detection** (2025, Final Year Project, semester 7)
- "This project presents an intelligent news portal that combines fake news detection with personalized content delivery to improve reliability and user engagement." [#505]
- "It uses machine learning models such as Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting to analyze textual features and identify fake news in real time." [#505]
- "Built using the MERN stack, the system also includes an admin panel for content management and analytics." [#505]

### Same data: news text from Nepal

**#121: Nepali News Classification using Naïve Bayes** (2019)
- "a self-created Nepali News Corpus with 16 different categories and total 16719 documents collected by crawling different online national news portal is used" [#121]
- "The test showed the accuracy of 83.94% in the news classification using Naïve Bayes." [#121]

**#134: Sentiment Analysis of Nepali News** (2019)
- "With the evolution of online news publication, anyone can publish anything without caring about the impact that it could make it to the society." [#134]
- "The system automatically analyses the sentiment of the news using machine learning and places them in one of the three categories." [#134]

**#80: Sentiment Analysis of News** (2018; the same project was uploaded again as #639)
- "This project presents and evaluates a classification approach using news articles from a major English-language newspaper published in Nepal." [#80]
- "In order to extract news articles, web crawler, porter’s algorithm, logistic regression have been used." [#80]
- "An authentic site has been chosen in order to implement these classifications." [#80]

**#232: Sentiment Analysis of News Portal using Machine Learning** (2021)
- "This machine learning approach classifies a news in to three different categories i.e., positive, negative and neutral by analyzing its headline." [#232]
- "An authentic site has been chosen in order to implement these classifications." [#232]
- Its tags include Web Scraping, Naïve Bayes Classifier, Support Vector Machine and McNemar Test.

**#456: News Portal with Sentiment Analysis** (2024). The archived abstract is just "-", so I can't say anything beyond the title.

### Building blocks

**#108: Chrome extension** (2018, Project I, semester 5)
- "It is an extension for Google Chrome" [#108]
- "After the user has installed the extension, he/she will be able to view the lyrics or tab for any song on Youtube(If it is available in the source site)." [#108]

**#18: Classifying sources by URL** (2017)
- "This paper describes classification of URLs based on its lexical features." [#18]
- "Except lexical features, other techniques require time intensive lookups, which introduces delay in the classification process and thus cannot be used in real time system." [#18]
- "Process of URL classification was carried out using Neural Network where 57570 URLs were used." [#18]

**#339: BERT** (2023, BCA)
- "At the core of this system is the BERT (Bidirectional Encoder Representations from Transformers) model, which enables contextual word prediction to correct misrecognized text" [#339]

**#217: Fine-tuning a transformer** (2021)
- "For the application, Google’s Table Parsing (TAPAS) architecture is finetuned on WikiSQL dataset." [#217]

**#114: Nepali morphology** (2019)
- "Language model architectures that use word vectors to represent the vocabulary do not capture the sub-word information (i.e. morphemes) and perform poorly in case of morphologically-rich languages such as Nepali." [#114]

**#29: Nepali text resources** (2017; #133 in 2019 reports the same corpus and accuracy figures)
- "trained with 80,000 lemmatized words from the Nepali National Monolingual Written Corpus" [#29]

**#345: Media authenticity** (2023, BCA)
- "Deepfakes threaten digital trust and security." [#345]

**Recent transformer tools at DWIT**, used for text generation rather than classification:
- "User queries are handled using a sentence transformer model, and relevant context is passed to the Llama-3.2 language model to generate accurate responses." [#513]
- "integrates the Llama-3.2-1b model via Ollama for entity extraction and query processing" [#620]

---

## 3. Similarities

- **Same problem framing as #169, #195 and #505.** All three sort news into fake/unreliable or real from its text. #169 and #195 also output a probability, which is close to your idea of a credibility score.
- **Same motivation as #134.** It also starts from the point that online, anyone can publish anything (quoted above).
- **Same data-collection approach as #121, #134, #80 and #232.** All four crawl or scrape Nepali online news portals.
- **Same user-facing idea as #505.** It shows its verdict next to the news, as your extension would, but only inside its own portal.

---

## 4. Differences

| Dimension | #169 (2019) | #195 (2020) | #505 (2025) | Your proposal |
|---|---|---|---|---|
| Language of text | Not stated | Not stated | Not stated | Nepali |
| Model | Logistic Regression, Linear SVM (sklearn) | "Supervised learning"; tags name Naïve Bayes and Logistic Regression | Logistic Regression, Decision Tree, Random Forest, Gradient Boosting | Fine-tuned mBERT / XLM-R |
| What is judged | Headlines | News text entered by the user (training fields: subject, body, writer, context) | News text ("textual features") | Articles and the outlet that published them |
| Output | Fake or real, with probability | True or false, plus a truth probability score | Fake-news detection, plus personalised recommendations | Article flag plus source credibility rating |
| Where it runs | Not stated | Web application | Its own MERN news portal with admin panel | Browser extension on other people's news sites |

Other differences:

- **Versus the Nepali news projects (#121, #134, #80, #232):**
  - They classify topic or sentiment, not credibility.
  - All of them use classical machine learning (Naïve Bayes, Logistic Regression, SVM).
  - #80 and #232 simply chose "an authentic site" to work with. They assume the source is reliable, whereas your project would score sources.
- **Versus #18:** it sorts URLs into benign or malicious for security (phishing, malware). It does not judge the editorial credibility of news outlets.
- **Versus #108:** it is a browser extension, but it uses no machine learning and has nothing to do with news.

---

## 5. Time gap

| Year | Related archive projects |
|---|---|
| 2017 | #18 URL classification; #29 Nepali POS tagger |
| 2018 | #80 (#639) news sentiment with crawling; #108 Chrome extension |
| 2019 | #169 fake news (Project II); #121 Nepali news classification; #134 Nepali news sentiment; #114 Nepali language model; #133 Nepali POS tagger |
| 2020 | #195 fake news (Final Project); #198 English news classification |
| 2021 | #232 news portal sentiment; #217 TAPAS transformer fine-tuning |
| 2023 | #339 BERT for OCR correction; #345 deepfake detection |
| 2024 | #456 news portal with sentiment (title only); #620 LLM via Ollama |
| 2025 | #505 fake-news portal (Final Year Project); #513 RAG chatbot with sentence transformer |
| 2026 | Your proposal |

What the timeline shows:

- **Fake news keeps coming back:** 2019, 2020, and 2025. #505 is only one batch before yours, so your supervisor may know it well.
- **The Nepali news NLP work falls between 2018 and 2021**, and all of it uses classical machine learning. No abstract after 2021 describes classifying Nepali text. The 2024 batch is mostly unknown; see section 8.
- **Transformers appear later.** The first mention in the archive is #217 (2021), followed by #339, #620 and #513 in 2023–2025. None of them works on Nepali text or on credibility, going by the abstracts. Your project would be the first in the archive to apply the newer transformer models to the older line of Nepali news work.

---

## 6. Gaps the archive does not cover

These are based on titles, abstracts and tags only, so each one means "not found", not "proven absent".

1. **Detecting misinformation in Nepali-language text.** No project found.
2. **Rating the credibility of a source or outlet.** No project found. Earlier work either judges single news items (#169, #195, #505) or assumes the chosen source is trustworthy (#80, #232).
3. **Transformer-based classification of Nepali text.** No project found. BERT appears only for OCR correction (#339).
4. **Labelled Nepali data for credibility.** The only Nepali news corpus described in the archive (#121) is labelled by topic (16 categories), and #134's data is labelled by sentiment. You will probably have to build and label your own dataset. That is the biggest effort risk in the proposal.
5. **Credibility checks inside the page people are reading.** No project found. #108 is the only browser extension, and it is unrelated.

---

## 7. Suggestions

These are my recommendations, not facts from the archive.

### Before you send the proposal

1. **Lead with what is new.** For example: *"Credibility Flagging for Nepali Online News: A Browser Extension Using Fine-Tuned Multilingual Transformers (mBERT/XLM-R)"*. Don't open with "Fake News Detection", which is the start of both #169's and #195's titles.

2. **Add a short "Related work at DWIT" paragraph.**
   - Cite #169, #195 and #505: same task, but classical ML, no stated Nepali data, no source rating, and no extension.
   - Cite #121 and #134: Nepali news corpora, but labelled for topic and sentiment, not credibility.

3. **Use the earlier DWIT models as your baselines.** Train Logistic Regression, Linear SVM, Naïve Bayes and Random Forest (the models used in #169, #195 and #505) on your Nepali data, and compare them with mBERT and XLM-R. This shows exactly what the transformer adds over previous DWIT work, which is the obvious question your supervisor will ask.

4. **Put the dataset plan in the proposal.**
   - Say where the labels come from. One option is published verdicts from Nepali fact-checking sites such as Nepal Fact Check or South Asia Check. These are outside the archive, so check that they are still active and what their reuse terms allow.
   - Say roughly how many articles you will label.
   - Define what "misleading" and "unreliable" mean for labelling.
   - Say how you will check that annotators agree.
   - #121 shows that crawling Nepali national portals at scale is feasible (16,719 documents).
   - #198 reports the same 16,719-document count, but for an English Kaggle corpus with 6 categories. Confirm which dataset is which before reusing either one.

5. **Keep article flags and source scores separate, and avoid circular labels.** If you label articles as unreliable because of the site they came from, the model learns to recognise outlets rather than misleading content, and the source rating ends up confirming itself. Test on outlets the model never saw during training.

6. **Define the source credibility score concretely.** It could combine:
   - the share of an outlet's recent articles that your model flags
   - visible signals about the outlet: bylines, an About or Contact page, and whether it appears in Nepal's official register of online media
   - cheap URL features in the style of #18, which argued that lexical features avoid the lookup delay that rules other methods out for real-time use

   Show this breakdown in the extension, not just a single number.

7. **Explain how the model will actually run.**
   - mBERT and XLM-R are large to run inside a browser. Plan either a small backend API that the extension calls, or a distilled or quantised model.
   - Plan how you will extract the article text on each major Nepali news site.
   - #108 shows DWIT has accepted a browser extension as a deliverable, although that was a semester-5 project with no machine learning.

8. **Plan for wrong flags.**
   - Use careful wording such as "low-credibility signals" or "check before sharing" rather than "fake".
   - Show which sentences led to the flag.
   - Let users report a flag they think is wrong.

   Wrongly labelling a genuine Nepali outlet as unreliable carries real reputational risk.

### Optional, for more originality

- **Make cross-lingual transfer the research question.** Fine-tune XLM-R on existing English fake-news data, then measure how well it works on a small labelled Nepali set, both zero-shot and with a few examples. This makes "multilingual" central to the project instead of incidental, and it reduces how much you need to label.
- **Add a Nepali-specific model** (for example NepBERTa, if available) alongside mBERT and XLM-R. Nepali is a small part of what both multilingual models were trained on.
- **Detect headlines that don't match the article body (clickbait).** I found no archive project on this for Nepali news. It needs less labelling and fits naturally into an extension that works on the page.

---

## 8. How this check was done, and its limits

- **Method.**
  - I loaded every table of the dump into SQLite (the script is `query_projecthub.py` in this folder).
  - I searched titles, abstracts and tags for about 60 terms across these groups:
    - fake news, misinformation and credibility
    - Nepali and Devanagari
    - news and news portals
    - transformers, BERT and embeddings
    - browser extensions, URLs and scraping
    - related text-classification tasks
  - As a cross-check, I ranked all 620 records against the proposal using TF-IDF similarity. The top results were the same projects the keyword search found.
- **Abstracts only.** The archive holds titles, abstracts and tags, not full reports. So "not Nepali" or "no transformer" means "not stated in the abstract or tags". Read the full reports of #505, #195 and #169 before you finalise your related-work section.
- **Missing abstracts.** 106 of the 620 records have no usable abstract, and 101 of those are from 2024 (101 of the 154 projects that year). For 2024 I could only check titles. #456 ("News Portal with Sentiment Analysis") and #466 ("Stock Price Prediction and News Sentiment Analysis Using LSTM and Random Forest") may be related, but I couldn't assess them.
- **Word matching, not meaning.** Keyword and TF-IDF search match words, not ideas. A project describing the same idea in completely different words could be missed. To reduce that risk, I also used synonyms and manually scanned every record without an abstract and every 2025–2026 title.
- **Archive quality.**
  - Some projects were uploaded twice; #80 and #639 are the same 2018 project.
  - The archive only covers what was uploaded to ProjectHub, and it does not record supervisors.
- **Years.** The year shown is the archive folder year. It matched the authors' graduation year for every project cited here.

---

## 9. Sources

Exact archived titles and file locations. "Type (semester)" is as recorded in the archive. #198's title is stored with a character-encoding error in the archive; it is shown corrected here.

| # | Archived title | Year | Type (semester) | Stream | Archive file |
|---|---|---|---|---|---|
| 505 | SMART NEWS PORTAL WITH PERSONALIZED CONTENT, ADVANCED SEARCH, AND FAKE NEWS DETECTION. | 2025 | Final Year Project (7) | BSc.CSIT | `pdfs\Deerwalk Institute of Technology\2025\Final Year Project\FinalReport_Pratyusha_1777869377.pdf` |
| 195 | FAKE NEWS DETECTION USING SUPERVISED LEARNING | 2020 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2020/Major Projects/616_Bandana_Aryal_FINAL_REPORT.pdf` |
| 169 | FAKE NEWS DETECTION USING LOGISTIC REGRESSION | 2019 | Project II (6) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2019/Mini Project/517_prasahant_fakenewsmini.pdf` |
| 121 | NEPALI NEWS CLASSIFICATION USING NAÏVE BAYES | 2019 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2019/Major Projects/ArikaIris_FYP.pdf` |
| 134 | SENTIMENT ANALYSIS OF NEPALI NEWS | 2019 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2019/Major Projects/` (no file name recorded) |
| 80 | SENTIMENT ANALYSIS OF NEWS | 2018 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2018/Major Projects/Prayush_Akankshya_Sentiment Analysis Of News.pdf` |
| 639 | SENTIMENT ANALYSIS OF NEWS (re-upload of #80) | 2018 | Major Projects (5) | BSc.CSIT | `pdfs\Deerwalk Institute of Technology\2018\Major Projects\Prayush_Akankshya_Sentiment Analysis Of News_1778842918.pdf` |
| 232 | Sentiment Analysis of News Portal using Machine Learning | 2021 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2021/Final Project/719_Jessica_Shrestha_Final_Year_Report.pdf` |
| 456 | News Portal with Sentiment Analysis | 2024 | Final Year Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2024/Final Year Project/1023_Prayusha_Acharya.pdf` |
| 466 | Stock Price Prediction and News Sentiment Analysis Using LSTM and Random Forest | 2024 | Final Year Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2024/Final Year Project/1035_Serena_Dangi.pdf` |
| 198 | NEWS CLASSIFICATION USING NAÏVE BAYES | 2020 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2020/Major Projects/620_Bishesh_Amatya_FINAL_REPORT.pdf` |
| 108 | YOUTUBE MUSIC COMPANION:AN GOOGLE CHROME EXTENSION | 2018 | Project I (5) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2018/Micro Project/0445_Bishal_micro_project_report.docx.pdf` |
| 18 | LEXICAL BASED MALICIOUS URL DETECTION USING NEURAL NETWORK | 2017 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2017/Major Projects/0327_Bipin.pdf` |
| 339 | IMPROVING TEXT RECOGNITION IN OCR USING BERT AND LEVENSTEIN DISTANCE | 2023 | Project III (7) | BCA | `pdfs/Deerwalk Institute of Technology/2023/Project III/SUSHANT_205.pdf` |
| 217 | Implementing TAPAS Architecture to Query Structured Data using Plain Human Lanuage | 2021 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2021/Final Project/703_Aakash_Bhandari_Final_Year_Report.pdf` |
| 114 | LANGUAGE MODELING FOR NEPALI LANGUAGE USING CHARACTER-LEVEL CNN-LSTM | 2019 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2019/Major Projects/0540_Sushil_Awale_FYP_Report_Draft_V3.1.pdf` |
| 29 | PARTS-OF-SPEECH TAGGER FOR NEPALI TEXT USING SVM | 2017 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2017/Major Projects/0346_Asmita.pdf` |
| 133 | PARTS OF SPEECH TAGGER FOR NEPALI TEXT USING SUPPORT VECTOR MACHINE | 2019 | Final Project (7) | BSc.CSIT | `pdfs/Deerwalk Institute of Technology/2019/Major Projects/Raju_0522_FYP_POS_Tagger_Nepali-Version-4.pdf` |
| 345 | Deepfake detection using deeplearning | 2023 | Project III (7) | BCA | `pdfs/Deerwalk Institute of Technology/2023/Project III/Ashim_projectreport_212.pdf` |
| 513 | IMPLEMENTATION OF A RETRIEVAL AUGMENTED GENERATION PIPELINE FOR A MULTI-SOURCE EDUCATIONAL CHATBOT | 2025 | Final Year Project (7) | BSc.CSIT | `pdfs\Deerwalk Institute of Technology\2025\Final Year Project\Tej_Agrawal_FYP_Final_Report_1777872701.pdf` |
| 620 | ENHANCING TRAVEL DESTINATION RECOMMENDATIONS: A NOVEL APPROACH USING SEMANTIC ANALYSIS THROUGH GRAPHRAG AND LARGE LANGUAGE MODELS | 2024 | Final Year Project (7) | BSc.CSIT | `pdfs\Deerwalk Institute of Technology\2024\Final Year Project\1030_1048_Sarbagya_Yokibha_1778833108.pdf` |
