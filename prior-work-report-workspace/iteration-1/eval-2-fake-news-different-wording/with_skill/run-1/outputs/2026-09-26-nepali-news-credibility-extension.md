# Prior-work report: Nepali news credibility browser extension

## 1. Proposed topic
A browser extension for people who read Nepali news online. While they browse, it flags articles that are likely to be misleading or unreliable, and it shows a credibility rating for the site that published each one. The planned approach is to fine-tune a multilingual transformer (mBERT or XLM-R) on Nepali news text. My reading of the proposal: "Nepali news" means Nepali-language (Devanagari) articles on Nepali news websites, the users are general readers, and the source rating is a score for each outlet (website), shown next to the flag on each article.

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #505 SMART NEWS PORTAL WITH PERSONALIZED CONTENT, ADVANCED SEARCH, AND FAKE NEWS DETECTION. | 2025 | Final Year Project | Medium | Same problem (real-time fake news detection, pitched as promoting credible information), but it uses classical ML inside its own news portal |
| #195 FAKE NEWS DETECTION USING SUPERVISED LEARNING | 2020 | Final Project | Medium | Same problem: a web app that labels news the user enters as true or false and gives a truth probability score |
| #169 FAKE NEWS DETECTION USING LOGISTIC REGRESSION | 2019 | Project II | Medium | Same problem, applied to news headlines shared on social media, with logistic regression and a linear SVM |
| #121 NEPALI NEWS CLASSIFICATION USING NAÏVE BAYES | 2019 | Final Project | Low | Same kind of data (Nepali-language news crawled from national portals), but it classifies topic, not credibility |
| #22 EMAIL SPAM DETECTION USING NAÏVE BAYES ALGORITHM | 2017 | Final Project | Low | A text classifier delivered as a web extension that returns a probability for incoming content; about spam, not news |
| #108 YOUTUBE MUSIC COMPANION:AN GOOGLE CHROME EXTENSION | 2018 | Project I | Low | A Chrome extension that shows extra information next to the page being viewed; no classifier described |
| #217 Implementing TAPAS Architecture to Query Structured Data using Plain Human Lanuage | 2021 | Final Project | Low | The only retrieved project that describes fine-tuning a pretrained model (TAPAS), but for answering questions about tables, in English |
| #339 IMPROVING TEXT RECOGNITION IN OCR USING BERT AND LEVENSTEIN DISTANCE | 2023 | Project III | Low | The only retrieved project that uses BERT, and it uses it to correct OCR errors, not to classify text |
| #114 LANGUAGE MODELING FOR NEPALI LANGUAGE USING CHARACTER-LEVEL CNN-LSTM | 2019 | Final Project | Low | Nepali language modeling; explains why word-vector models struggle with Nepali's word structure |
| #18 LEXICAL BASED MALICIOUS URL DETECTION USING NEURAL NETWORK | 2017 | Final Project | Low | Judges a website from its URL in real time, but as malicious or benign, not as a news source |

Also related, as background only: four projects that analyse the sentiment of news (#80/#639 from 2018, #134 from 2019, #232 from 2021, and #456 from 2024, which has a title only). They label news as positive, negative or neutral rather than judging credibility.

## 3. Similarity analysis
**Verdict: partly covered.** DWIT students have built fake news detectors three times: #169 (2019), #195 (2020) and #505 (2025). So the basic idea, classifying a news item as fake or real and showing the reader a score, is not new here. What none of the retrieved projects describes is the combination that sets this proposal apart:
- Nepali-language news
- a fine-tuned multilingual transformer
- a credibility rating for each news source
- checking articles inside the news sites people already read

How the overlap breaks down:
- **Problem:** direct overlap with #169, #195 and #505, which all classify news as fake or real. #505 is the closest overall: it is recent, it is a final-year project, it aims at real-time detection, and it is pitched around credible information.
- **What the reader sees:** #195 gives a "truth probability score" (#195, 2020), and #169 gives a probability of true or false. That is close to the per-article flag you plan. None of the three abstracts mentions rating the source.
- **Method:** no overlap. All three fake news projects report classical classifiers: logistic regression, linear SVM, Naïve Bayes (from #195's tags), decision tree, random forest and gradient boosting. The only pretrained-transformer work found is on other problems: #217 fine-tuned TAPAS to answer questions about tables, and #339 used BERT to correct OCR output.
- **Data and language:** uncertain. None of the three fake news abstracts says what language its data was in or where it came from. They don't mention Nepali, but that doesn't prove they didn't use Nepali data. The one clearly Nepali-language news corpus is #121's, built for topic classification.
- **Platform:** little overlap. #505 is a self-contained news portal, and #195 is a web app where the user enters the news. Neither works on other sites. DWIT extension projects exist, but for other purposes: lyrics on YouTube (#108) and spam filtering (#22).

## 4. Evidence
**Fake news detection has been done before, with classical ML**

> "This project presents an intelligent news portal that combines fake news detection with personalized content delivery to improve reliability and user engagement." (#505, 2025)

> "It uses machine learning models such as Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting to analyze textual features and identify fake news in real time." (#505, 2025)

> "This web application gives the results as whether the news entered is true or false and also provides the truth probability score." (#195, 2020)

> "The purpose of this project is to detect fake news headlines that are circulated on social medias" (#169, 2019)

> "classifier (logistic regression and Linear SVM) from sklearn" (#169, 2019)

**Nepali-language news data has been collected before**

> "a self-created Nepali News Corpus with 16 different categories and total 16719 documents collected by crawling different online national news portal is used" (#121, 2019)

**A classifier delivered as an extension**

> "I have developed this filter as a Web extension, which would consume the emails user uploads or receives and give back the predicted probability that if the given mail is spam or ham and in what degree given email is spam." (#22, 2017)

**Pretrained models, used for other tasks**

> "Google’s Table Parsing (TAPAS) architecture is finetuned on WikiSQL dataset" (#217, 2021)

> "At the core of this system is the BERT (Bidirectional Encoder Representations from Transformers) model, which enables contextual word prediction to correct misrecognized text" (#339, 2023)

**Sources and credibility, touched only indirectly**

> "creating a more relevant and user-centric experience while promoting credible information" (#505, 2025)

> "An authentic site has been chosen in order to implement these classifications." (#80, 2018; #232, 2021)

> "This paper describes classification of URLs based on its lexical features." (#18, 2017)

## 5. Differences
- **#505 (closest):**
  - Platform: it is a MERN-stack news portal with its own admin panel; yours is an extension that runs on existing Nepali news sites.
  - Method: it reports logistic regression, decision tree, random forest and gradient boosting on text features; you plan to fine-tune mBERT or XLM-R.
  - Language: its abstract names no language; yours is specific to Nepali.
  - Scope: it adds personalised content, search and recommendations; you add a source credibility rating, which its abstract doesn't describe.
- **#195:** it checks news the user enters, while your extension flags articles automatically as the user reads. It used supervised learning (its tags list Naïve Bayes and logistic regression). Its dataset included "subject, body, writer and the context of the statement" (#195, 2020), so it had some information about the writer; you would rate the outlet instead.
- **#169:** it worked on headlines shared on social media, with logistic regression and a linear SVM, as a sixth-semester Project II. Yours works on full articles on news sites, uses a transformer, and is a final-year project.
- **#121:** it works with the same kind of data (Nepali-language news from national portals) and shows those portals can be crawled. But it predicts the topic with Naïve Bayes, not credibility.

## 6. Time gap
The related work runs from 2017 to 2025:
- fake news detection: 2019 (#169), 2020 (#195) and 2025 (#505)
- the Nepali news corpus: 2019 (#121)
- the extension projects: 2017-2018 (#22, #108)
- the pretrained-model projects: 2021 (#217) and 2023 (#339)

The closest match, #505, is only about a year old, so newer technology alone won't set your proposal apart. The differences in section 5 have to do that. Fake news detection came up three times between 2019 and 2025, so expect your supervisor to ask what's new.

What has changed since the older projects (general context, not archive evidence):
- **Multilingual transformers.** Pretrained models whose training languages include Nepali, such as mBERT (released 2018) and XLM-R (2019), are now a common starting point for classifying text in languages with little training data. Per their abstracts, all three DWIT fake news projects used classical classifiers, including the 2025 one.
- **AI-written text.** Since late 2022, AI chatbots (large language models) have made fluent machine-written text cheap to produce. That changes what misleading content can look like. It also gives you new baselines to compare against, such as asking a model to classify text it wasn't trained on (zero-shot classification).
- **Chrome's extension rules.** Chrome extensions are now built on Manifest V3, which runs background code in service workers and doesn't allow code loaded from a server. This came after the 2017-2018 extension projects. It affects whether your model ships inside the extension or runs behind a server API.

## 7. Potential gaps
These are gaps in this archive, which holds one institution's past projects, not the whole research literature. The archive also has only titles, tags and abstracts, so a full project report might cover something its abstract leaves out.

1. **Nepali-language misinformation:** no retrieved project describes detecting fake or misleading news in Nepali-language text. This is uncertain, because the three fake news abstracts don't say what language their data was in.
2. **Rating news sources:** no retrieved project rates news outlets. The nearest are:
   - #505's goal of promoting credible information, which works at the article level
   - #195's dataset, which included the writer
   - #18's URL classification, which is about security

   Two news sentiment projects sidestepped the question: they note that "An authentic site has been chosen" (#80, 2018; #232, 2021) as their data source.
3. **Graded labels:** the fake news abstracts describe a binary true/false output with a probability (#169, #195). None treats "misleading" or "unreliable" as different from "false".
4. **Fine-tuned or multilingual transformers for classification:** not found. The search words "multilingual", "xlm" and "roberta" match nothing in the archive. The nearest are #217 (fine-tuned TAPAS for answering questions about tables, in English) and #339 (BERT for OCR correction).
5. **Checking articles where people read them:** no retrieved project works inside other people's news sites. #505 is its own portal, and #195 needs the user to enter the news.
6. **Explaining flags and testing with readers:** the abstracts mention neither, so the archive doesn't show enough to judge.

## 8. Improvement directions (suggestions)
1. **Use the past DWIT projects as your baseline.** Train the classical models from #169, #195 and #505 (logistic regression, linear SVM, Naïve Bayes, random forest, gradient boosting) on your Nepali dataset, and report how much mBERT or XLM-R improves on them. That answers "what does this add over #505?" directly.
2. **Plan the labelled Nepali data first.** #121 crawled 16,719 documents from Nepali national news portals, so collecting large amounts of trustworthy news text has already been done here. Labelled misleading examples will be the hard part. Consider two sources:
   - articles that fact-checkers have already debunked
   - your own labels, applied using a short written guideline

   Have a second person label a sample too, so you can measure how often you agree. #121's authors may know whether their corpus is still available.
3. **Make the source rating its own component (gap 2).** For example, combine two things into an outlet score:
   - the share of an outlet's recent articles your model flags
   - signals anyone can check, such as named authors, a corrections or contact page, and how long the domain has existed

   Show users why a site got its score. #18 shows that fast checks based on a site's URL are workable, though it targeted malicious sites, not news credibility.
4. **Go beyond true/false and explain each flag (gaps 3 and 6).** Instead of the binary output in #169 and #195, consider labels such as reliable, needs verification, and misleading. Highlight the sentences that drove each prediction, and try the extension with a few real readers.
5. **Justify the model choice with how Nepali words are built.** #114 found that word-vector models "perform poorly in case of morphologically-rich languages such as Nepali" (#114, 2019). mBERT and XLM-R split words into smaller pieces (subwords), which helps with this. Compare the two, and check whether a Nepali-specific pretrained model is available to add to the comparison.
6. **Settle the extension design early.** #505 aimed at real-time detection, and #22 returned a probability from inside a "Web extension" (#22, 2017). A full-size transformer is heavy to ship inside an extension. Choose between a smaller model that runs in the browser (distilled or compressed) and a server API, and measure how long each article takes to check.

## 9. Possible new directions (suggestions)
- **Headlines that don't match the article (clickbait) in Nepali news:** "clickbait" matches nothing in the archive. Checking whether an article's body supports its headline is a narrower, well-defined version of the problem.
- **Nepali social media posts:** #169 looked at headlines circulated on social media. Extending to posts in Nepali and in Nepali written with English letters (romanized Nepali) would reach content that never appears on news sites. "romanized" also matches nothing in the archive.
- **Matching claims against published fact-checks:** find already-debunked claims that are similar to what an article says. #193 (2020) explored "determining semantic equivalence between pairs of questions" (#193, 2020), a related problem of telling whether two texts mean the same thing, and could be a starting point.
- **AI-written Nepali news:** flag text that was likely written by a language model. Nothing in the archive covers this; see the general context in section 6.

## 10. Sources
- #505: SMART NEWS PORTAL WITH PERSONALIZED CONTENT, ADVANCED SEARCH, AND FAKE NEWS DETECTION. (2025, Final Year Project), by Pratyusha Chapagain
- #195: FAKE NEWS DETECTION USING SUPERVISED LEARNING (2020, Final Project), by Bandana Aryal
- #169: FAKE NEWS DETECTION USING LOGISTIC REGRESSION (2019, Project II), by Prashant Satyal
- #121: NEPALI NEWS CLASSIFICATION USING NAÏVE BAYES (2019, Final Project), by Arika Joshi, Iris Pokhrel
- #22: EMAIL SPAM DETECTION USING NAÏVE BAYES ALGORITHM (2017, Final Project), by Ankit Pradhan
- #108: YOUTUBE MUSIC COMPANION:AN GOOGLE CHROME EXTENSION (2018, Project I), by Bishal Timalsina
- #217: Implementing TAPAS Architecture to Query Structured Data using Plain Human Lanuage (2021, Final Project), by Aakash Bhandari
- #339: IMPROVING TEXT RECOGNITION IN OCR USING BERT AND LEVENSTEIN DISTANCE (2023, Project III), by Sushant Timalsina (the record lists this name twice)
- #114: LANGUAGE MODELING FOR NEPALI LANGUAGE USING CHARACTER-LEVEL CNN-LSTM (2019, Final Project), by Sushil Awale
- #18: LEXICAL BASED MALICIOUS URL DETECTION USING NEURAL NETWORK (2017, Final Project), by Bipin Paudel
- #80: SENTIMENT ANALYSIS OF NEWS (2018, Final Project), by Prayush Shrestha, Akankshya Upadhyay
- #639: SENTIMENT ANALYSIS OF NEWS (2018, Major Projects), by Akankshya Upadhyay. This is a duplicate upload of #80 (same title, year and reported results, but filed under a different type and semester), so this report treats the two as one project.
- #134: SENTIMENT ANALYSIS OF NEPALI NEWS (2019, Final Project), by Giriraj Khatri, Rachana Banjade
- #232: Sentiment Analysis of News Portal using Machine Learning (2021, Final Project), by Jessica Shrestha
- #456: News Portal with Sentiment Analysis (2024, Final Year Project), by Prayusha Acharya. Title only, no abstract.
- #193: SEMANTIC QUESTION PAIR MATCHING WITH DEEP LEARNING (2020, Final Project), by anuska Shrestha

Searched 620 archived projects (2017-2026; the count includes some duplicate uploads) with queries: "fake news misinform mislead unreliab credib rumor hoax detect nepal article"; "transformer bert xlm roberta multilingual fine tune classif nlp natural language nepal text"; "browser extension chrome plugin addon website news portal source trust rating reliab"; "disinform propaganda clickbait satire bias polit verif fact check truth false authentic social media spam"; "lstm deep neural embedd word2vec glove attention transformer text classif sentiment devanagari nepal"; "phishing malicious url domain website reputation credib trustworth scam detect"; "hate speech offensive toxic abusive cyberbully comment moderat nepal romanized"; "news headline aggregat crawl scrap summariz recommend online portal nepal"; "covid corona pandemic infodemic tweet facebook post misinform rumour"; "extension browser chrome firefox"; "finetun pretrain tuned transfer bert tapas gpt llm large language model hugging"
