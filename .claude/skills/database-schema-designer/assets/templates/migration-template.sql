-- Migration: YYYYMMDDHHMMSS_descriptive_name.sql
-- Purpose:   [which query / pipeline step needs this]
-- Pinecone:  [none | metadata update | re-embed into new index/namespace]
-- Note: MySQL/MariaDB DDL auto-commits, so this is NOT atomic. Keep it small.

-- ============================================================================
-- UP
-- ============================================================================

CREATE TABLE IF NOT EXISTS table_name (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  project_id BIGINT UNSIGNED NOT NULL,          -- = ProjectHub projects.id, never renumbered
  created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  KEY idx_table_project (project_id),
  CONSTRAINT fk_table_project FOREIGN KEY (project_id)
    REFERENCES projects (project_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Data backfill (if needed), separate from DDL:
-- UPDATE table_name SET ... WHERE ...;

-- ============================================================================
-- DOWN
-- ============================================================================

-- DROP TABLE IF EXISTS table_name;

-- ============================================================================
-- VERIFY
-- ============================================================================

-- SHOW CREATE TABLE table_name;
-- SELECT COUNT(*) FROM table_name t LEFT JOIN projects p USING (project_id) WHERE p.project_id IS NULL;  -- expect 0
