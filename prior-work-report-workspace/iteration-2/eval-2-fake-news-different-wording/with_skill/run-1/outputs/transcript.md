## Eval Prompt

My final year project proposal: a browser extension that flags misleading or unreliable Nepali online news articles and rates how credible the source is, using a fine-tuned multilingual transformer (mBERT or XLM-R). Before I send it to my supervisor, can you check it against past DWIT projects?

## Steps

1. Read `.claude/skills/prior-work-report/SKILL.md`, then the bundled `scripts/search_projects.py` and `scripts/check_report.py`.
2. Listed the skill folder, `sql/` (one dump, `projecthub26maydump.sql`, so that is the one to use) and the empty outputs folder; ran `python --version` (3.10.11).
3. Decision: the proposal names the problem, users and method, so no clarifying question was needed. My reading of it goes in section 1 of the report.
4. Searches, all run as `python .claude/skills/prior-work-report/scripts/search_projects.py sql/projecthub26maydump.sql "<query>" --top N`:
   - Problem: `"fake news misinform mislead rumor unreliable false credib" --top 25`. #169, #195 and #505 are the only fake-news projects; "mislead" and "rumor" never appear.
   - Method: `"transformer bert mbert xlm roberta multilingual fine tune pretrain language model" --top 25`. mbert, xlm, roberta, multilingual and pretrain never appear; BERT is used only in #339.
   - Delivery: `"browser extension chrome firefox plugin addon add-on web page overlay flag warn" --top 20`. Found #108 (Chrome extension) and #22 (spam filter built as a "Web extension").
   - Nepali NLP: `"nepali devanagari text language corpus natural processing nlp classif" --top 30`. The output was too large, so I filtered the headers with grep. Found #121, #134, #114 and the POS taggers.
   - Credibility: `"credib trust reliab source rating verif fact check authentic genuine" --top 25`. No project rates sources; #345 (deepfakes) surfaced.
   - Adjacent terms: `"hoax propaganda clickbait satire disinform bias polariz hate speech offensive toxic abusive spam" --top 20`. None of the misinformation terms is used; #18 (malicious URLs) surfaced.
   - News domain: `"news portal online article headline media journalism publish scrap crawl" --top 25`.
   - Deep-learning text: `"deep learning lstm neural text classif embedding word2vec attention" --top 25`.
   - Source level: `"url domain website reputation publisher phishing malicious suspicious" --top 15`.
   - Single-term confirmations (`--top 40` each): credib, extension, misinform, reliab, transformer, bert, fake.
   - `"claim stance truth statement evidence verif"` and `"politic election government bias social media facebook twitter post"` (`--top 12`). Nothing new; "stance" never appears.
   - `"nepali nepal news" --from 2020 --top 15`. Confirmed that no project after 2019 says it works with Nepali-language news text.
   - The credibility, adjacent-terms, news-domain, deep-learning and source-level searches wrote to temp files in %TEMP% for filtering; I deleted those files afterwards.
5. Read full records: `--ids 169,195,505,121,134,22,108,339,217,114,18,345,341`, then `--ids 80,639,232,456,198,29,133,201,513,238`, then `--ids 122,342`.
6. Ran a one-off `python -B -c` that uses the script's `load()` to regex-scan all records for fine-tune, pretrain, transformer, BERT, multilingual and extension terms. "finetuned" appears only in #217, but "transfer learning" appears in #122 and #342 (X-ray images), so I narrowed my fine-tuning claim to language tasks.
7. Relevance decisions:
   - Medium: #195, #505 and #169. Same problem, but different method and setting, and their data language is not stated.
   - High: none. No project uses Nepali data, transformers, a source rating or an extension.
   - Low: #22, #121, #134, #114, #18, #339, #217, #108, #345, #80/#639 and #232.
   - Treated #80 and #639 as one project uploaded twice.
   - Did not assume the fake-news projects used English, because their abstracts don't say.
   - Took #195's algorithms from its tags, because its abstract doesn't name them.
   - Left out #456 (title only), #198, #513, #341, #238, #29/#133 and #122/#342, since they add nothing to the comparison.
   - Verdict: partly covered.
8. Wrote the report to `outputs/2026-09-26-nepali-fake-news-credibility-extension.md` instead of `reports/`, as instructed.
9. Ran `python -B .claude/skills/prior-work-report/scripts/check_report.py sql/projecthub26maydump.sql <report>`, which printed OK. I used `-B` so no bytecode is written into the skill folder.
10. Checked the claims by hand and softened four wordings that went slightly beyond the abstracts: #169 "headlines only", #114 "only deep neural model", #22 as a "browser extension", and the claim about fine-tuning. Re-ran the checker (OK) and confirmed the report has no "%" signs.
11. Wrote `chat_reply.md`, `transcript.md` and `user_notes.md`.
