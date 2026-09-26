# Prior-work report: Nepali misleading-news and source-credibility browser extension

## 1. Proposed topic
A browser extension for people reading Nepali online news. It flags articles that are likely misleading or unreliable and shows a credibility rating for the website or outlet that published them. The planned approach is to fine-tune a multilingual transformer (mBERT or XLM-R) on Nepali news text. I read "misleading or unreliable" as covering fake or false news and similar low-credibility content. I read "rates how credible the source is" as a score per outlet, separate from the flag on each article.

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #195 FAKE NEWS DETECTION USING SUPERVISED LEARNING | 2020 | Final Project | Medium | Same problem: a web app that labels entered news true or false and gives a truth probability score; tags list Naive Bayes and logistic regression; language of its data not stated. |
| #505 SMART NEWS PORTAL WITH PERSONALIZED CONTENT, ADVANCED SEARCH, AND FAKE NEWS DETECTION. | 2025 | Final Year Project | Medium | Same problem inside a MERN news portal: classical ML models flag fake news in real time; aims to promote credible information but describes no source rating. |
| #169 FAKE NEWS DETECTION USING LOGISTIC REGRESSION | 2019 | Project II | Medium | Same problem, aimed at fake news headlines circulated on social media; logistic regression and linear SVM give a true/false probability. |
| #22 EMAIL SPAM DETECTION USING NAÏVE BAYES ALGORITHM | 2017 | Final Project | Low | Different problem (spam), but the closest delivery precedent: a text classifier built as a "Web extension" that returns a probability. |
| #121 NEPALI NEWS CLASSIFICATION USING NAÏVE BAYES | 2019 | Final Project | Low | Same data domain: built a Nepali news corpus by crawling online national news portals, but labeled it by topic, not credibility. |
| #134 SENTIMENT ANALYSIS OF NEPALI NEWS | 2019 | Final Project | Low | Classifies Nepali news headlines by sentiment; motivated by unchecked online publishing, not by credibility. |
| #114 LANGUAGE MODELING FOR NEPALI LANGUAGE USING CHARACTER-LEVEL CNN-LSTM | 2019 | Final Project | Low | The only abstract describing a neural model of Nepali language text; argues word-vector models do poorly on morphologically rich Nepali. |
| #18 LEXICAL BASED MALICIOUS URL DETECTION USING NEURAL NETWORK | 2017 | Final Project | Low | A classifier at the source (URL) level, benign vs malicious, designed for real-time use; a security task, not news credibility. |
| #339 IMPROVING TEXT RECOGNITION IN OCR USING BERT AND LEVENSTEIN DISTANCE | 2023 | Project III | Low | The only project that uses BERT, for correcting OCR output rather than classifying text. |
| #217 Implementing TAPAS Architecture to Query Structured Data using Plain Human Lanuage | 2021 | Final Project | Low | The only abstract that describes fine-tuning a pretrained model for a language task (TAPAS on WikiSQL, English queries); different task. |
| #108 YOUTUBE MUSIC COMPANION:AN GOOGLE CHROME EXTENSION | 2018 | Project I | Low | A Chrome extension that works alongside the page being viewed (lyrics for YouTube songs); precedent for the platform only. |
| #345 Deepfake detection using deeplearning | 2023 | Project III | Low | Shares the goal of media authenticity and digital trust, but detects deepfakes (ResNext50 and LSTM), not news text. |
| #80 / #639 SENTIMENT ANALYSIS OF NEWS | 2018 | Final Project / Major Projects | Low | Classifies headlines of articles from an English-language newspaper in Nepal by sentiment; appears to be one project uploaded twice. |
| #232 Sentiment Analysis of News Portal using Machine Learning | 2021 | Final Project | Low | Classifies news-portal headlines as positive, negative or neutral; same pipeline shape, different goal. |

## 3. Similarity analysis
**Verdict: partly covered by past DWIT projects.** The core function, automatically classifying news as fake or real, has been built three times (#169, #195, #505). What the archive does not show is the proposal's specific combination: Nepali-language articles, a fine-tuned multilingual transformer, a rating for the source itself, and delivery as a browser extension.

- **Problem (Medium overlap).** #169, #195 and #505 all detect fake news with supervised classifiers. Two of them already output a score rather than just a label: #169 gives a probability of being true or false, and #195 a truth probability score. So a tool that flags a news item and attaches a confidence is not new at DWIT.
- **Setting and delivery (low overlap).** The fake-news projects ran as a web application where news is entered (#195) and as a self-contained news portal (#505); the abstract of #169 names no delivery platform. Extensions appear in the archive only for song lyrics (#108, a Chrome extension) and spam email (#22, a "Web extension"); none works on news pages.
- **Language and data (not covered).** None of the three fake-news abstracts mentions Nepali-language news or a Nepali dataset; they do not state the language of their data at all. Nepali news text has been handled only for topic categorization (#121, mainly Naive Bayes) and headline sentiment (#134, unspecified machine learning).
- **Method (not covered).** The archive never uses the words mBERT, XLM, RoBERTa or multilingual. BERT appears once, in #339 (OCR correction), and the only abstract that describes fine-tuning a pretrained model for a language task is #217 (TAPAS on English table queries). The fake-news projects used logistic regression and linear SVM (#169), Naive Bayes and logistic regression according to its tags (#195), and logistic regression, decision tree, random forest and gradient boosting (#505).
- **Source credibility (not covered).** No project rates a news outlet or website. #505 speaks of promoting credible information, but its abstract describes detection at the article level plus recommendation, not a score for sources. The nearest classifier at the source level is #18, which labels URLs benign or malicious from lexical features, a security task.

Overall, the proposal's article-flagging step would repeat an idea the archive already holds three times. Its Nepali focus, transformer method, source rating and extension delivery are new relative to this archive.

## 4. Evidence
> "The purpose of this project is to detect fake news headlines that are circulated on social medias" (#169, 2019)

> "detect fake news with its probability of being true or false based on classifier (logistic regression and Linear SVM) from sklearn" (#169, 2019)

> "This web application detects the fake news present on an online medium using Supervised Learning Algorithms." (#195, 2020)

> "a dataset was used with various information such as subject, body, writer and the context of the statement" (#195, 2020)

> "This web application gives the results as whether the news entered is true or false and also provides the truth probability score." (#195, 2020)

> "This project presents an intelligent news portal that combines fake news detection with personalized content delivery to improve reliability and user engagement." (#505, 2025)

> "It uses machine learning models such as Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting to analyze textual features and identify fake news in real time." (#505, 2025)

> "creating a more relevant and user-centric experience while promoting credible information" (#505, 2025)

> "I have developed this filter as a Web extension, which would consume the emails user uploads or receives and give back the predicted probability" (#22, 2017)

> "a self-created Nepali News Corpus with 16 different categories and total 16719 documents collected by crawling different online national news portal is used" (#121, 2019)

> "With the evolution of online news publication, anyone can publish anything without caring about the impact that it could make it to the society." (#134, 2019)

> "Language model architectures that use word vectors to represent the vocabulary do not capture the sub-word information (i.e. morphemes) and perform poorly in case of morphologically-rich languages such as Nepali." (#114, 2019)

> "URL being the entry point of all the type of activities, it can be analyzed to detect and categorize URLs into benign or malicious." (#18, 2017)

> "At the core of this system is the BERT (Bidirectional Encoder Representations from Transformers) model, which enables contextual word prediction to correct misrecognized text" (#339, 2023)

> "Google’s Table Parsing (TAPAS) architecture is finetuned on WikiSQL dataset" (#217, 2021)

> "After the user has installed the extension, he/she will be able to view the lyrics or tab for any song on Youtube" (#108, 2018)

## 5. Differences
- **#195 (closest in function).** It is a web application where a user enters a news item and gets true/false plus a truth probability; the proposal runs inside the browser on the article being read. The abstract lists the dataset's fields (subject, body, writer, context of the statement) but not its language; the proposal targets Nepali. Its tags list Naive Bayes and logistic regression; the proposal fine-tunes a multilingual transformer. It has no source rating.
- **#505 (most recent).** It detects fake news inside its own MERN news portal, alongside personalized recommendation and an admin panel; the proposal works across existing Nepali news sites and adds a credibility rating per source. It uses classical models on textual features; the proposal uses a transformer. Its abstract does not state the language of its news.
- **#169.** It targets fake news headlines circulated on social media, with logistic regression and linear SVM, and it is a Project II (semester 6) rather than a final project. The proposal classifies full Nepali articles and rates sources.
- **#22 and #108 (extension precedents).** #22 classified spam emails with Naive Bayes on the Enron dataset, and #108 fetched lyrics for YouTube songs. Neither handles news, Nepali text or credibility; they show only that extension delivery has been done at DWIT.
- **#121 and #134 (Nepali news).** Same data domain, but they assign topic categories or sentiment, not credibility, using Naive Bayes (#121) or unspecified machine learning (#134).
- **#114, #339 and #217 (methods).** Nepali language modeling with a character-level CNN-LSTM, BERT for OCR correction, and TAPAS fine-tuned for table questions. None classifies news or uses a multilingual model.
- **#18.** It classifies URLs as benign or malicious for security; the proposal's source rating is about journalistic credibility, though URL or domain features could be one input.
- **#345, #80 / #639 and #232.** Deepfake detection and news sentiment; they share only the media or news domain.

## 6. Time gap
From the archive:
- Fake-news detection: #169 (2019) and #195 (2020), then #505 (2025), the most recent, one year before this proposal. Across those years the abstracts show the same family of classical classifiers; none moved to transformers.
- Nepali news text: #121 and #134 (both 2019), plus the Nepali neural language model #114 (2019). No later project in this archive says it works with Nepali-language news text.
- Methods from the transformer era appear outside news only: #217 fine-tuned TAPAS (2021) and #339 used BERT (2023).
- Browser extensions: #22 (2017) and #108 (2018).

What has changed since (general context from widely known shifts, not archive evidence):
- Pretrained multilingual transformers such as mBERT and XLM-R appeared in 2018-2019. Libraries such as Hugging Face Transformers now make fine-tuning them on a few thousand labeled examples routine, including for lower-resource languages like Nepali. This is the main change the DWIT fake-news projects did not use.
- Nepali-specific pretrained models and public Nepali text datasets have also been released; check what is currently available before choosing between mBERT and XLM-R.
- Large language models have made fluent misleading text cheaper to produce, and they also offer zero-shot or few-shot baselines to compare against a fine-tuned classifier.
- Chrome extensions now use Manifest V3, which runs background code in service workers, so the 2017-2018 extension projects are precedents for the concept rather than technical templates.

## 7. Potential gaps
In this archive (one institution's past projects, not the wider literature), the related projects do not appear to cover:
- **Fake or misleading news in Nepali.** No fake-news abstract mentions Nepali-language news, and the Nepali news projects (#121, #134) stop at topic and sentiment.
- **A labeled Nepali credibility dataset.** #121 built a large Nepali news corpus with topic labels; no abstract describes Nepali articles labeled as reliable or misleading.
- **Credibility ratings for sources.** No project scores news outlets; #505 mentions credible information only as an aim, and #18 classifies URLs for security, not credibility.
- **Multilingual or Nepali transformer models for classification.** The archive never mentions mBERT, XLM-R, RoBERTa or multilingual models; BERT appears only in #339, for OCR correction.
- **Checking news where it is read.** The fake-news projects run in their own web app or portal (#195, #505); no extension works on third-party news pages.
- **Graded labels and explanations.** #169 and #195 describe fake/real or true/false outputs with a probability. None of the three fake-news abstracts mentions finer categories (such as misleading versus false) or explaining why an item was flagged.
- **Misinformation as a topic beyond these three.** The word "misinformation" appears only once in the archive, in passing, in a Twitter-bot project (#201). The terms clickbait, hoax, propaganda, disinformation and stance never appear.

Uncertainty: the archive holds only titles, tags and abstracts. Datasets, languages, features or explanations that an abstract leaves out cannot be ruled out; the full reports of #169, #195 and #505 may say more.

## 8. Improvement directions (suggestions)
- **Beat the archive's methods on Nepali data.** Train the classical classifiers used before as baselines on your Nepali dataset: logistic regression and linear SVM (#169), Naive Bayes (#195) and tree ensembles (#505). Then show what the fine-tuned transformer adds. This makes your contribution over DWIT's prior work measurable.
- **Build the dataset on the approach of #121.** It crawled online national news portals to build a 16719-document Nepali corpus. Reuse that crawling idea, and ask your supervisor whether the corpus is still available. Then add credibility labels, for example from articles that Nepali fact-checkers have already rated, with written labeling guidelines and a second annotator on a sample.
- **Use graded labels instead of fake/real.** #169 and #195 output fake/real or true/false with a probability. Labels such as reliable, misleading, false and opinion/satire fit your "misleading or unreliable" wording better. A calibrated score would make the extension's warnings more honest.
- **Define the source rating explicitly.** Nothing in the archive rates sources, so this is your clearest new component. Make it transparent: aggregate the article-level predictions for each outlet and combine them with checkable signals such as registration status, published corrections and fact-check history. #18 suggests lexical URL features as a fast input, since it notes that other lookups add delay in real-time systems.
- **Justify the multilingual model with #114.** It argues that word-vector models perform poorly on morphologically rich Nepali. Subword transformers address this, so compare mBERT, XLM-R and a Nepali-specific model if one is available, and report how each tokenizer handles Nepali text.
- **Plan where the model runs.** #22 delivered a Naive Bayes model as a web extension; a transformer is much heavier. Decide between a server API and a smaller model that runs in the browser, and measure the delay per article.
- **Show why an article was flagged.** None of the fake-news abstracts mentions explanations. Highlighting the sentences that drove the score would help readers trust or dispute the flag.

## 9. Possible new directions (suggestions)
- **Headline-body mismatch (clickbait) in Nepali news.** The archive never uses the word clickbait. Checking whether a headline is supported by its article is a narrower, well-defined task.
- **Claim checking by comparing coverage.** Retrieve related reports from other Nepali outlets and check whether they agree; stance detection does not appear in the archive.
- **Romanized and code-mixed Nepali posts.** #169 targeted headlines circulating on social media. Covering Roman-script or mixed Nepali-English posts would take the tool beyond formal news sites.
- **Crowd feedback.** Let extension users confirm or dispute flags, building a labeled Nepali dataset over time.
- **Images later.** #345 worked on deepfake detection for media authenticity. Checking reused or manipulated images in Nepali news could be a later extension.
- **AI-generated Nepali text.** Detecting machine-written Nepali news is another angle as generative models improve.

## 10. Sources
- #195: FAKE NEWS DETECTION USING SUPERVISED LEARNING (2020, Final Project, BSc.CSIT), by Bandana Aryal
- #505: SMART NEWS PORTAL WITH PERSONALIZED CONTENT, ADVANCED SEARCH, AND FAKE NEWS DETECTION. (2025, Final Year Project, BSc.CSIT), by Pratyusha Chapagain
- #169: FAKE NEWS DETECTION USING LOGISTIC REGRESSION (2019, Project II, BSc.CSIT), by Prashant Satyal
- #22: EMAIL SPAM DETECTION USING NAÏVE BAYES ALGORITHM (2017, Final Project, BSc.CSIT), by Ankit Pradhan
- #121: NEPALI NEWS CLASSIFICATION USING NAÏVE BAYES (2019, Final Project, BSc.CSIT), by Arika Joshi, Iris Pokhrel
- #134: SENTIMENT ANALYSIS OF NEPALI NEWS (2019, Final Project, BSc.CSIT), by Giriraj Khatri, Rachana Banjade
- #114: LANGUAGE MODELING FOR NEPALI LANGUAGE USING CHARACTER-LEVEL CNN-LSTM (2019, Final Project, BSc.CSIT), by Sushil Awale
- #18: LEXICAL BASED MALICIOUS URL DETECTION USING NEURAL NETWORK (2017, Final Project, BSc.CSIT), by Bipin Paudel
- #339: IMPROVING TEXT RECOGNITION IN OCR USING BERT AND LEVENSTEIN DISTANCE (2023, Project III, BCA), by Sushant Timalsina
- #217: Implementing TAPAS Architecture to Query Structured Data using Plain Human Lanuage (2021, Final Project, BSc.CSIT), by Aakash Bhandari
- #108: YOUTUBE MUSIC COMPANION:AN GOOGLE CHROME EXTENSION (2018, Project I, BSc.CSIT), by Bishal Timalsina
- #345: Deepfake detection using deeplearning (2023, Project III, BCA), by Ashim Mainali
- #80 and #639: SENTIMENT ANALYSIS OF NEWS (2018, BSc.CSIT; #80 listed as Final Project, by Prayush Shrestha, Akankshya Upadhyay; #639 listed as Major Projects, by Akankshya Upadhyay). Same title, year, methods and reported results, so probably one project uploaded twice.
- #232: Sentiment Analysis of News Portal using Machine Learning (2021, Final Project, BSc.CSIT), by Jessica Shrestha
- #201: AUTO GENERATE NEW TWEETS USING MARKOV CHAIN AND AUTOMATE INTERACTION WITH TWITTER BOT (2020, Final Project, BSc.CSIT), by jubindra kc (cited only for its passing mention of misinformation)

None of the cited records is title-only. Authors are as the archive lists them; it usually records one uploader even for group projects.

Searched 620 archived projects (2017-2026) with queries: "fake news misinform mislead rumor unreliable false credib"; "transformer bert mbert xlm roberta multilingual fine tune pretrain language model"; "browser extension chrome firefox plugin addon add-on web page overlay flag warn"; "nepali devanagari text language corpus natural processing nlp classif"; "credib trust reliab source rating verif fact check authentic genuine"; "hoax propaganda clickbait satire disinform bias polariz hate speech offensive toxic abusive spam"; "news portal online article headline media journalism publish scrap crawl"; "deep learning lstm neural text classif embedding word2vec attention"; "url domain website reputation publisher phishing malicious suspicious"; "claim stance truth statement evidence verif"; "politic election government bias social media facebook twitter post"; "nepali nepal news" (projects from 2020 on); single-term checks "credib", "extension", "misinform", "reliab", "transformer", "bert", "fake".
