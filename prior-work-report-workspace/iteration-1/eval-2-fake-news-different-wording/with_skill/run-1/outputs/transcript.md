## Eval Prompt

My final year project proposal: a browser extension that flags misleading or unreliable Nepali online news articles and rates how credible the source is, using a fine-tuned multilingual transformer (mBERT or XLM-R). Before I send it to my supervisor, can you check it against past DWIT projects?

## Steps

1. Read `D:\RAG\.claude\skills\prior-work-report\SKILL.md` and listed the skill folder. Read `scripts/search_projects.py`, which does BM25 ranking over title, tags and abstract, and prefix-matches words of 5 or more letters.
2. Located the archive with a glob on `sql/*`. Only `sql/projecthub26maydump.sql` exists, so I used it. Listed the output folder to confirm it exists.
3. Decision: the proposal already names the problem, the approach and the platform, so I asked no clarifying question. I stated my reading in section 1 of the report and recorded the assumptions in user_notes.md.
4. Searches. Each one ran from `D:\RAG` as `python ".claude/skills/prior-work-report/scripts/search_projects.py" sql/projecthub26maydump.sql "<query>" --top N`:
   - Problem and domain: `"fake news misinform mislead unreliab credib rumor hoax detect nepal article" --top 25`. Found three fake news projects (#505, #169, #195), a Nepali news corpus (#121) and several news sentiment projects. No matches for mislead, rumor or hoax.
   - Method: `"transformer bert xlm roberta multilingual fine tune classif nlp natural language nepal text" --top 25`. Found #339 (BERT) and some Nepali language-processing projects. No matches for xlm, roberta or multilingual.
   - Application and platform: `"browser extension chrome plugin addon website news portal source trust rating reliab" --top 25`. Found #108 (a Chrome extension).
   - Other ways of describing misinformation: `"disinform propaganda clickbait satire bias polit verif fact check truth false authentic social media spam" --top 20`. No new news projects. Found #22, a spam filter built as a "Web extension". No matches for disinform, propaganda, clickbait or satire.
   - Deep learning on text: `"lstm deep neural embedd word2vec glove attention transformer text classif sentiment devanagari nepal" --top 20`. Found #114 (Nepali language modeling) and #193 (semantic similarity).
   - Source reputation: `"phishing malicious url domain website reputation credib trustworth scam detect" --top 15`. Found #18 (malicious URL detection).
   - Text moderation: `"hate speech offensive toxic abusive cyberbully comment moderat nepal romanized" --top 12`. Nothing relevant, and no matches for hate, toxic, romanized and similar words.
   - News pipelines: `"news headline aggregat crawl scrap summariz recommend online portal nepal" --top 15`. Confirmed the same set of news projects.
   - COVID and social media misinformation: `"covid corona pandemic infodemic tweet facebook post misinform rumour" --top 8`. Nothing relevant.
   - Extensions only: `"extension browser chrome firefox" --top 10`. Listed every extension project (#108, #22) and surfaced #217 (fine-tuned TAPAS).
   - Fine-tuning and pretrained models: `"finetun pretrain tuned transfer bert tapas gpt llm large language model hugging" --top 15`. Confirmed that #217 and #339 are the only pretrained-transformer projects. The LLM projects found were unrelated.
5. Relevance decisions:
   - Medium: #505, #195 and #169. They tackle the same problem with a different approach (classical ML), their abstracts state no language, and none has a source rating or extension.
   - High: none.
   - Low, each contributing one ingredient: #121 (Nepali news data), #22 and #108 (extensions), #217 and #339 (pretrained models), #114 (Nepali word structure) and #18 (judging a site by its URL).
   - Background only: the news sentiment projects #80/#639, #134, #232 and #456.
   - #193 is cited only as a starting point for one suggestion in section 9.
6. Archive quirks:
   - #80 and #639 have the same title, year and reported results, so I treated them as one project and listed both IDs.
   - #456 has a title only.
   - #339's record lists the same author name twice.
   - Years come from the script.
7. Wrote the report to `outputs/2026-09-26-nepali-news-credibility-extension.md`, following the skill's 10-section template.
8. Verified the report with an inline Python script piped in through a heredoc (`python -B -`, so no file or .pyc was written). It imports `load` from the skill script and checks that:
   - every #ID exists and has a line in Sources
   - every table row and Sources line matches the archive's title, year, type and authors
   - every quoted string cited as (#id, year) appears verbatim in that project's abstract, with the right year
   - the headings of sections 8 and 9 are labelled "(suggestions)"

   First result: 0 problems. I then trimmed some repeated text (one table cell, one Differences bullet, one quote, and condensed one suggestion) and re-ran the check: 16 IDs and 20 quotes checked, 0 problems.
9. Wrote chat_reply.md, transcript.md and user_notes.md in the same outputs folder.
