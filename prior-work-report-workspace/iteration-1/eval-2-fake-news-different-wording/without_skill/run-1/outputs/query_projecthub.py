"""Load the ProjectHub MariaDB dump into in-memory SQLite and run one SQL query.

Usage: python -B query_projecthub.py "SELECT id, title FROM projects LIMIT 5"
"""
import re
import sqlite3
import sys

DUMP = r"D:\RAG\sql\projecthub26maydump.sql"
ESC = {"0": "\0", "n": "\n", "r": "\r", "t": "\t", "b": "\b", "Z": "\x1a"}


def parse_values(s, i):
    """Parse mysqldump `(...),(...);` starting at s[i]; return list of row tuples."""
    rows, n = [], len(s)
    while i < n:
        c = s[i]
        if c == ";":
            return rows
        if c != "(":
            i += 1
            continue
        i += 1
        row = []
        while True:
            while s[i] in " \n\r\t":
                i += 1
            if s[i] == "'":
                i += 1
                buf = []
                while True:
                    c = s[i]
                    if c == "\\":
                        buf.append(ESC.get(s[i + 1], s[i + 1]))
                        i += 2
                    elif c == "'" and s[i + 1] == "'":
                        buf.append("'")
                        i += 2
                    elif c == "'":
                        i += 1
                        break
                    else:
                        buf.append(c)
                        i += 1
                row.append("".join(buf))
            else:
                j = i
                while s[j] not in ",)":
                    j += 1
                tok = s[i:j].strip()
                row.append(None if tok == "NULL" else (float(tok) if "." in tok else int(tok)))
                i = j
            if s[i] == ",":
                i += 1
            elif s[i] == ")":
                i += 1
                break
        rows.append(tuple(row))
    return rows


def load():
    s = open(DUMP, encoding="utf8").read()
    con = sqlite3.connect(":memory:")
    for m in re.finditer(r"CREATE TABLE `(\w+)` \((.*?)\n\)", s, re.S):
        cols = re.findall(r"^\s+`(\w+)`", m.group(2), re.M)
        con.execute(f"CREATE TABLE {m.group(1)} ({', '.join(cols)})")
    for m in re.finditer(r"INSERT INTO `(\w+)` VALUES\n", s):
        rows = parse_values(s, m.end())
        if rows:
            con.executemany(f"INSERT INTO {m.group(1)} VALUES ({','.join('?' * len(rows[0]))})", rows)
    return con


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cur = load().execute(sys.argv[1])
    print("\t".join(d[0] for d in cur.description))
    for r in cur:  # whitespace collapsed so each row stays on one line
        print("\t".join("" if v is None else " ".join(str(v).split()) for v in r))
