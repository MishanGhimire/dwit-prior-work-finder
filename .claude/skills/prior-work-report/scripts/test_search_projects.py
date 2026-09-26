"""Run: python test_search_projects.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_projects import load, search

DUMP = r"""
CREATE TABLE `project_types` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(191) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `project_types` VALUES
(1,'Final Year Project');
CREATE TABLE `tags` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(191) NOT NULL,
  `about` text DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `tags` VALUES
(1,' Deep Learning, CNN',NULL);
CREATE TABLE `project_tag` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `tag_id` bigint(20) unsigned NOT NULL,
  `project_id` bigint(20) unsigned NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `project_tag` VALUES
(1,1,2);
CREATE TABLE `authors` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `roll_number` int(11) NOT NULL,
  `firstname` varchar(191) NOT NULL,
  `lastname` varchar(191) NOT NULL,
  `email` varchar(191) NOT NULL,
  `stream_id` bigint(20) unsigned NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `authors` VALUES
(1,101,'Sita ','Rai','sita@example.com',2);
CREATE TABLE `streams` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `stream` varchar(20) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `streams` VALUES
(1,'BSc.CSIT'),(2,'BCA');
CREATE TABLE `author_project` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `project_id` bigint(20) unsigned NOT NULL,
  `author_id` bigint(20) unsigned NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `author_project` VALUES
(1,2,1),(2,2,1);
CREATE TABLE `projects` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `title` text NOT NULL,
  `abstract` text NOT NULL,
  `project_type_id` bigint(20) unsigned NOT NULL,
  `semester` enum('7','8') NOT NULL,
  `content_path` text NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB;
INSERT INTO `projects` VALUES
(1,'Hotel Booking System','A web app for booking hotel rooms, it\'s built with PHP.\nNo ML.',1,'7','pdfs/X/2019/Final Project/a.pdf'),
(2,'Plant Leaf Disease Detection','Detects diseases in plant leaves (a \"deep\" CNN model).',1,'8','pdfs\\X\\2024\\Final Project\\b.pdf');
INSERT INTO `projects` VALUES
(3,'Testing','-',1,'7','2021/Final Project/c.shtml');
"""

path = os.path.join(tempfile.mkdtemp(), "dump.sql")
with open(path, "w", encoding="utf-8") as f:
    f.write(DUMP)
p = {x["id"]: x for x in load(path)}

assert p[1]["abstract"] == "A web app for booking hotel rooms, it's built with PHP. No ML.", p[1]["abstract"]
assert p[2]["abstract"] == 'Detects diseases in plant leaves (a "deep" CNN model).', p[2]["abstract"]
assert (p[1]["year"], p[2]["year"], p[3]["year"]) == (2019, 2024, 2021)
assert p[2]["tags"] == ["Deep Learning", "CNN"] and p[2]["type"] == "Final Year Project"
assert p[2]["authors"] == ["Sita Rai"] and p[1]["authors"] == []  # repeated author row collapses
assert p[2]["stream"] == "BCA" and p[1]["stream"] == "?"

projects = list(p.values())
ranked, missing = search(projects, "leaf diseas detect cnn blockchain")
assert projects[ranked[0][0]]["id"] == 2, ranked  # "diseas"/"detect" match by prefix
assert missing == ["blockchain"], missing

from check_report import check  # noqa: E402

GOOD = """# Prior-work report: Leaf disease app
## 1. Proposed topic
## 2. Related previous projects
| #2 Plant Leaf Disease Detection | 2024 | Final Year Project | High | Same task |
## 3. Similarity analysis
#2 is from 2024. Newer tools arrived in 2019 and later.
## 4. Evidence
> "Detects diseases in plant leaves" (#2, 2024)
## 5. Differences
## 6. Time gap
## 7. Potential gaps
## 8. Improvement directions (suggestions)
## 9. Possible new directions (suggestions)
## 10. Sources
- #2: Plant Leaf Disease Detection (2024, Final Year Project), by Sita Rai
Author names, emails and roll numbers are left out except names."""
assert check(p, GOOD) == [], check(p, GOOD)

bad = check(p, GOOD.replace("(#2, 2024)", "(#2, 2019)").replace("Detects diseases in plant leaves", "Uses satellite images of whole farms")
            .replace(", by Sita Rai", "").replace("## 6. Time gap", "#999 is about 91% similar"))
for expected in ["missing section: time gap", "#999 is not in the archive", "#2 is from 2024, not 2019",
                 "quote not verbatim in #2", "missing its authors", "similarity percentage"]:
    assert any(expected in b for b in bad), (expected, bad)
print("ok")
