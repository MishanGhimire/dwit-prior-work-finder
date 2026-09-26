---
name: database-schema-designer
description: Designs and reviews the MySQL schema and Pinecone record/metadata layout for the DWIT prior-work RAG system - project metadata, extracted sections, chunks, ingestion jobs, analysis history - keeping every chunk traceable to an archived ProjectHub project. Use when creating or changing tables, writing migrations, designing Pinecone metadata or vector IDs, importing the ProjectHub dump, planning MySQL filters for hybrid search, or reviewing any schema in this repo. Triggers: "design schema", "create tables", "migration for", "review schema", "pinecone metadata", "add a column", "index for".
---

# Database schema designer (RAG project)

Two stores, one rule: **MySQL holds facts, Pinecone holds vectors, and every vector points back to a MySQL row.** A report is only trustworthy if each cited `#ID` and quote can be traced to a real project, so traceability beats cleverness in every design choice here.

| Store | Owns | Never |
|---|---|---|
| MySQL (MariaDB 10.11 in the dump) | Project metadata, authors, tags, extracted section text, chunk text, ingestion status, analysis history | Semantic search |
| Pinecone | Chunk embeddings + minimal filter/trace metadata | Being the only copy of any text or fact |

## 1. Start from the source archive

The corpus is `sql/projecthub26maydump.sql` (ProjectHub, a Laravel app; 620 projects, 2017-2026). Its tables: `projects`, `project_types`, `tags`/`project_tag`, `authors`/`author_project`, `colleges`, `streams`, `graduation_years`, plus Laravel housekeeping (`jobs`, `failed_jobs`, `migrations`, `password_resets`, `users`, `supports`) which the RAG system ignores.

Rules that follow from it:
- **Keep ProjectHub `projects.id` as `project_id`.** Reports cite `#<id>`, the eval grader checks them, and students look them up on ProjectHub. Never renumber.
- **Store `year` as a real column**, derived at import from the 4-digit year in `projects.content_path`. Do not use `authors.graduation_id` (placeholder data).
- **Duplicate uploads exist** (same title + year, different IDs). Keep both rows; add `duplicate_of BIGINT UNSIGNED NULL` pointing at the canonical ID rather than deleting, so old citations stay valid.
- **Some abstracts are title-only.** Flag them (`has_abstract TINYINT(1)`), don't embed them as if they were abstracts.
- **`authors.email` and `roll_number` are private.** Don't copy them into RAG tables, and never into Pinecone (a cloud service).
- Match the dump: `InnoDB`, `utf8mb4` / `utf8mb4_unicode_ci`, `BIGINT UNSIGNED` IDs.

## 2. Reference design (from the methodology report §7)

Extend this rather than inventing a parallel schema. Names follow the report.

| Table | Key columns | Notes |
|---|---|---|
| `projects` | `project_id` PK (= ProjectHub id), `title`, `abstract`, `year`, `project_type`, `stream`, `semester`, `supervisor_id` NULL, `source_url`, `has_abstract`, `duplicate_of` | Index `(year)`, `(stream, year)`, `(project_type)` for hybrid-search filters |
| `authors`, `project_authors` | name only | Junction PK `(project_id, author_id)` |
| `tags`, `project_tags` | | Tags feed search boosting (title x3, tags x2 today) |
| `supervisors` | `supervisor_id`, `name` | Not in the dump; nullable FK until data exists |
| `project_sections` | `section_id`, `project_id`, `section_type` ENUM('abstract','methodology','result','other'), `text`, `page_no` NULL | Only abstracts exist today; full reports come later |
| `chunks` | `chunk_id`, `section_id`, `chunk_index`, `text`, `token_count`, `embedding_model`, `vector_id` UNIQUE | The text a quote must match verbatim lives here, not in Pinecone |
| `ingestion_jobs` | `job_id`, `project_id`, `status` ENUM('pending','extracted','chunked','embedded','failed'), `embedding_model`, `processed_at`, `error` | One row per (project, run); lets re-indexing resume |
| `analysis_history` | `analysis_id`, `query`, `filters` JSON, `model`, `retrieved_ids` JSON, `report_path`, `created_at` | Needed for Claude vs local LLM comparison and eval |
| `eval_judgments` | `query_id`, `project_id`, `relevant` TINYINT(1), `judge` | Human labels for Precision@K / Recall@K |

FKs: `ON DELETE CASCADE` from sections → chunks and junction tables; `RESTRICT` on `projects` referenced by `analysis_history` data you want to keep.

## 3. Pinecone record layout

- **Vector ID:** `p<project_id>-s<section_id>-c<chunk_index>` - deterministic, so re-ingesting upserts instead of duplicating, and the ID alone traces back to MySQL.
- **Metadata (keep it small, filterable, non-personal):** `project_id` (int), `section_id` (int), `section_type`, `year` (int), `project_type`, `stream`, `embedding_model`. Optionally a short `text` preview for debugging; the canonical text stays in `chunks.text`.
- **Never in metadata:** author names, emails, roll numbers, full report text.
- **One index per embedding model/dimension.** Changing models means a new index (or namespace) plus re-embedding; record the model in both `chunks.embedding_model` and metadata so mixed vectors are detectable.
- Metric: cosine unless the chosen embedding model says otherwise; use the same one for index and queries.
- Filters that Pinecone applies (`year`, `stream`, `project_type`) must use the same values as MySQL columns - define them once (import script) and reuse.

## 4. Designing a change

1. **State the access pattern first**: which query (report retrieval, hybrid filter, admin listing, eval) needs this, and what it filters/sorts on.
2. **Check traceability**: can every retrieved chunk still be followed to `projects.project_id` and a verbatim text row?
3. **Check privacy**: does any personal field reach Pinecone, logs or LLM prompts?
4. **Write the DDL + migration** using `assets/templates/migration-template.sql`.
5. **Decide the Pinecone impact**: metadata change only (update in place), or re-embed (new index/namespace)?
6. Run `references/schema-design-checklist.md`.

## 5. MySQL/MariaDB specifics

- DDL auto-commits: `BEGIN ... COMMIT` does not make a migration atomic. Keep each migration small and write its DOWN.
- `CHECK` constraints are enforced on MariaDB 10.2+ and MySQL 8.0.16+; use them for `year BETWEEN 2000 AND 2100` and status values.
- `JSON` is an alias for `LONGTEXT` on MariaDB; validate with `CHECK (JSON_VALID(col))` if you rely on it.
- Index `TEXT` only via prefix or `FULLTEXT`; a `FULLTEXT(title, abstract)` index is a cheap keyword fallback beside Pinecone.
- Timestamps: `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP`, `updated_at ... ON UPDATE CURRENT_TIMESTAMP`, stored UTC.
- Use parameterized queries (`%s` placeholders in PyMySQL/SQLAlchemy); never format SQL strings with user topic text.

## Anti-patterns here

| Avoid | Why | Instead |
|---|---|---|
| New surrogate IDs for projects | Breaks `#ID` citations and the grader | Reuse ProjectHub `projects.id` |
| Text only in Pinecone metadata | Quotes can't be verified; 40KB metadata limit | `chunks.text` in MySQL |
| Random vector IDs | Re-ingest duplicates vectors; no trace back | Deterministic `p-s-c` IDs |
| Year from graduation data | Placeholder values | Year from `content_path` |
| Deleting duplicate uploads | Old reports cite both IDs | `duplicate_of` |
| Storing similarity as a "percent" column | Reads as plagiarism score | Store raw score + method name |
