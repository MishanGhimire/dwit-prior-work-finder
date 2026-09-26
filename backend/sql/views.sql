-- Runs after the ProjectHub dump at first db start (mounted as 99-views.sql).
-- year: the 4-digit year in content_path (author graduation years are placeholders).
-- canonical_id: the lowest id among uploads with the same title and year (duplicate uploads).
-- Deliberately exposes no author columns: emails and roll numbers stay private.
CREATE OR REPLACE VIEW project_meta AS
SELECT y.*, MIN(y.id) OVER (PARTITION BY LOWER(REGEXP_REPLACE(TRIM(y.title), '[[:space:]]+', ' ')), y.year) AS canonical_id
FROM (
  SELECT p.id, p.title, p.abstract, p.project_type_id, p.semester, p.content_path,
         CAST(NULLIF(REGEXP_SUBSTR(p.content_path, '(?<![0-9])20[0-3][0-9](?![0-9])'), '') AS UNSIGNED) AS year
  FROM projects p
) y;
