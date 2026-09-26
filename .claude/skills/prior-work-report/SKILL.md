---
name: prior-work-report
description: |
  Use this skill for anything about finding, choosing or checking a student project topic against DWIT's ProjectHub archive of past projects. It builds a grounded prior-work report: related past projects with quoted evidence, overlap and differences, time gap, open gaps and suggested directions, each one cited to a real archived project. Use it when someone:
  - describes a project idea or proposal and asks whether it has been done, how original it is, or how to make it different
  - compares candidate topics, or reviews a group's proposal as a supervisor
  - asks for new final-year or semester project ideas. Suggest ideas based on gaps in past DWIT work, not generic lists
  - builds the prior-work pipeline that feeds these reports, such as loading, chunking or embedding archived project abstracts for similarity search
  Don't use it for unrelated emails, counting or stats over the dump, or summarizing a single known project.
---

# Prior-work report

A student is about to commit months to a project. This report shows them, and their supervisor, what the DWIT archive already holds that's related, so they can avoid repeating it, build on it, or steer toward something new. It is only useful if it's traceable: people will act on it, and one invented project or made-up detail discredits the whole report. So gather the evidence first, then write only what it supports.

If the idea is too vague to search ("some AI project"), ask one short question for the problem, the users and the planned approach. Otherwise go ahead and state your reading of the proposal in section 1.

## 1. Search the archive

The archive is the ProjectHub MariaDB dump in the project's `sql/` folder (for example `sql/projecthub26maydump.sql`; if there are several, use the newest). The bundled script reads it directly, no database server needed:

```
python "<skill dir>/scripts/search_projects.py" sql/projecthub26maydump.sql "attendance student class record automat" --top 25
```

`<skill dir>` is this skill's base directory. If the user already gave you retrieved projects, such as output from the RAG pipeline, use those as the evidence and skip to step 2.

**Search wide.** Past students describe the same idea in different words, and the script only finds the words you give it. Think about how someone might have titled or described this project years ago, then search from several angles, usually 4-8 searches:
- the problem and domain: `attendance student class record automat`
- the method or technology: `face recogni detect opencv cnn`
- the application and users: `mobile app teacher college`

If you're heading for a "not covered" verdict, also search the proposal's key terms on their own, to confirm the archive really never uses them.

Words of 5+ letters also match longer words that start with them, so write stems: `detect` (detection, detector), `recogni` (recognition, recognizer), `classif` (classification, classifier). The script prints `no matches for:` with words the archive never uses; rephrase those. Filter with `--from 2020 --to 2024` (project year), `--type final` (project type) or `--stream bca` (BCA or BSc.CSIT) only when the user asks. `--ids 12,45` shows specific projects in full.

**Then judge relevance yourself.** The ranking is lexical: a top hit may share only a common word ("detection", "system"), and a real match can sit at #20. Read the candidates and keep the ones that genuinely relate through problem, method, data or application. Rate each one:
- **High**: same problem with a similar approach; the proposal would largely repeat it.
- **Medium**: same problem with a different approach or setting, or the same technique on a closely related problem.
- **Low**: shares one ingredient (technique, domain or users) but aims at something else; background only.

**Know the archive's quirks** so you don't misreport them:
- Records showing `abstract: (none, title only)` have no real abstract. You can say the project exists and what its title indicates, not what it did or found.
- Some projects were uploaded twice (same title and year, different IDs). Treat them as one project and list both IDs in Sources.
- Most records list one author even for group projects (usually the uploader), so don't infer team size from them.
- Only titles, tags and abstracts exist, not full reports. When a conclusion depends on details an abstract doesn't give (dataset, exact method, results), say so.

## 2. Write the report

Save it to `reports/<YYYY-MM-DD>-<topic-slug>.md` in the project root, creating the folder if needed. Then reply in 3-5 short lines, under about 120 words: the verdict, the closest project or two, the most useful suggestion, and the file path. The detail belongs in the report, so don't repeat it in chat.

Be thorough, because supervisors use the detail, but lead each section with the closest matches and keep background projects to a line each. Use this structure, the format the supervisor specified:

```markdown
# Prior-work report: <short topic name>

## 1. Proposed topic
<2-3 sentences: the problem, intended users and planned approach, as you understood them.>

## 2. Related previous projects
| Project | Year | Type | Relevance | Why it's related |
|---|---|---|---|---|
| #<id> <title> | <year> | <type> | High | <one line> |

<Order by relevance. If nothing is related, say so plainly: "No close prior project found in the archive.">

## 3. Similarity analysis
<Open with an overall verdict: largely covered / partly covered / not covered by past DWIT projects. Then explain which problems, methods, data or applications overlap, and how closely.>

## 4. Evidence
<Short verbatim quotes from abstracts that back the similarity claims.>
> "<quote>" (#<id>, <year>)

## 5. Differences
<How the proposal differs from each close match: domain, data, method, platform, users, scale.>

## 6. Time gap
<When the related work was done, and what has changed since that the student could use. Keep "what changed" to widely known shifts and mark it as general context, not archive evidence.>

## 7. Potential gaps
<What the related projects don't appear to cover. Say "in this archive" (it holds one institution's past projects, not the whole literature) and state your uncertainty.>

## 8. Improvement directions (suggestions)
<Ways to extend or differentiate the proposal, each tied to a specific prior project or gap.>

## 9. Possible new directions (suggestions)
<Other angles worth exploring.>

## 10. Sources
- #<id>: <title> (<year>, <type>), by <authors>
<Every cited project, with authors as the script lists them. Note duplicate uploads and title-only records.>

Searched <N> archived projects (<first year>-<last year>) with queries: "<query 1>"; "<query 2>"
```

## Other requests

- **Suggesting project ideas.** Search the area first (step 1), then propose ideas that fill gaps you found, each with the closest past projects by ID and how the idea differs. A short list is enough; write the full report only for the idea the student picks.
- **Building the prior-work pipeline** (loading, chunking or embedding archived abstracts): reuse `load()` from `scripts/search_projects.py` instead of writing a new dump parser. It already handles the dump's escaping, takes the year from the upload path, and adds stream, type, tags and de-duplicated authors. Keep the project ID, year, stream and type as metadata on every chunk, so retrieved passages stay traceable to a project.

The grounding rules below apply to these too.

## Grounding rules

These keep the report trustworthy, and they are what the system is judged on: groundedness and source traceability.

- **Cite only projects you retrieved, by ID.** Never add a project from memory or general knowledge: a student can't look it up, and it breaks the traceability the whole system exists to provide.
- **State facts about a project only if its title, tags, abstract, year or type support them.** If an abstract doesn't name the algorithm, don't name one.
- **Keep facts and suggestions apart.** Sections 2-7 are evidence; sections 8-9 are suggestions and are labeled that way.
- **Say when the evidence is thin.** "The archive doesn't show enough to judge X" beats a guess. "No close prior project found" is a valid, useful result; don't pad it with weak matches presented as strong ones.
- **No similarity percentages.** "91% similar" reads as a plagiarism score, and nothing here measures that. Use High/Medium/Low with a reason.
- **Author names go in Sources; nothing more personal.** Names help a student find who did the work, but emails and roll numbers are private, and the script doesn't expose them.

Before you reply, run the checker on the saved report and fix whatever it flags until it prints OK:

```
python "<skill dir>/scripts/check_report.py" sql/projecthub26maydump.sql reports/<file>.md
```

It checks cited IDs, years, verbatim quotes, authors in Sources, section headings, suggestion labels, similarity percentages and personal details, so you don't need to write your own checks. It can't judge relevance or whether a claim is fair; that part is yours.
