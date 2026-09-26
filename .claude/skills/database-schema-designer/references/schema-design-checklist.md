# Schema change checklist (RAG project)

## Traceability
- [ ] Every chunk/vector can be followed to `projects.project_id` (the ProjectHub id)
- [ ] Verbatim text used for quotes is stored in MySQL (`chunks.text` / `project_sections.text`)
- [ ] Pinecone vector IDs are deterministic (`p<project>-s<section>-c<chunk>`)
- [ ] Embedding model is recorded on the chunk row and in vector metadata

## Source-data quirks
- [ ] `year` comes from `content_path`, not graduation data
- [ ] Duplicate uploads kept and linked via `duplicate_of`, not deleted
- [ ] Title-only records flagged (`has_abstract = 0`) and not embedded as abstracts

## Privacy
- [ ] No emails or roll numbers copied into RAG tables
- [ ] No personal fields in Pinecone metadata, logs or LLM prompts
- [ ] Queries are parameterized

## Tables
- [ ] InnoDB, utf8mb4 / utf8mb4_unicode_ci, `BIGINT UNSIGNED` ids
- [ ] PK on every table; composite PK on junction tables
- [ ] FKs with an explicit ON DELETE; every FK indexed
- [ ] NOT NULL on required columns; CHECK on year and status values
- [ ] Indexes match real filters (`year`, `stream`, `project_type`) and nothing speculative
- [ ] Filter values identical in MySQL columns and Pinecone metadata

## Migration
- [ ] UP and DOWN written; DDL kept small (it auto-commits)
- [ ] Backfill separate from DDL
- [ ] Pinecone impact stated: none / metadata update / re-embed
- [ ] Orphan check run (LEFT JOIN to `projects` returns 0)
