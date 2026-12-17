"""Validate tools/content.py, write reads.json, and refresh the built-in reads in index.html.
Run from anywhere: python3 tools/build.py"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from content import BUILTIN, WEEKLY  # noqa: E402
from content2 import BATCH2  # noqa: E402
from content3 import BATCH3A  # noqa: E402
from content4 import BATCH3B  # noqa: E402
from content5 import BATCH3C  # noqa: E402
from content_daily import DAILY  # noqa: E402
import datetime as _dt
# Book reads have no fixed date: mix them across topics, then date them one a day back from 2026-05-31.
_books, _by = [], {}
# Management was split out of Leadership later; group it as Leadership here so read dates (and ids) stay the same.
for r in BATCH3A + BATCH3B + BATCH3C: _by.setdefault("Leadership" if r[0] == "Management" else r[0], []).append(r)
while any(_by.values()):
    for t in list(_by):
        if _by[t]: _books.append(_by[t].pop(0))
_d0 = _dt.date(2026, 5, 31)
BATCH3 = [((_d0 - _dt.timedelta(days=k)).isoformat(), slug, topic, title, author, ideas)
          for k, (topic, slug, title, author, ideas) in enumerate(_books)]
WEEKLY = WEEKLY + BATCH2 + BATCH3 + DAILY

html = (ROOT / "index.html").read_text()
TOPICS = json.loads(re.search(r"const TOPICS = (\[.*?\]);", html).group(1))
errors, ids = [], set()

def check(read_id, topic, ideas):
    if topic not in TOPICS: errors.append(f"{read_id}: unknown topic {topic}")
    for iid, (title, body, key, source) in ideas:
        if iid in ids: errors.append(f"duplicate id {iid}")
        ids.add(iid)
        if key and key not in body: errors.append(f"{iid}: key not in body: {key!r}")
        if not (1 <= len(re.findall(r"[.!?](\s|$)", body)) <= 4): errors.append(f"{iid}: body should be 1-4 sentences")
        if len(body) > 400: errors.append(f"{iid}: body over 400 chars")

builtin = []
for k, (topic, title, author, ideas) in BUILTIN.items():
    items = [(f"{k}{n}", i) for n, i in enumerate(ideas, 1)]
    check(k, topic, items)
    builtin.append({"id": k, "topic": topic, "title": title, "author": author,
                    "ideas": [{"id": iid, "title": t, "body": b, "key": key, "source": s} for iid, (t, b, key, s) in items]})

reads, seen_books = [], {}
for added, slug, topic, title, author, ideas in WEEKLY:
    rid = f"{added}-{slug}"
    book = (title.lower(), author.lower())
    if book in seen_books: errors.append(f"{rid}: same title and author as {seen_books[book]}")
    seen_books[book] = rid
    if added > _dt.date.today().isoformat(): errors.append(f"{rid}: dated in the future")
    if rid in ids: errors.append(f"duplicate read id {rid}")
    ids.add(rid)
    items = [(f"{rid}-{n}", i) for n, i in enumerate(ideas, 1)]
    check(rid, topic, items)
    reads.append({"id": rid, "topic": topic, "title": title, "author": author, "added": added,
                  "ideas": [{"id": iid, "title": t, "body": b, "key": key, "source": s} for iid, (t, b, key, s) in items]})

if errors:
    print("\n".join(errors)); sys.exit(1)

reads.sort(key=lambda r: r["added"], reverse=True)
(ROOT / "reads.json").write_text(json.dumps({"reads": reads}, ensure_ascii=False, indent=1) + "\n")

js = "const READS = [\n" + ",\n".join(" " + json.dumps(r, ensure_ascii=False) for r in builtin) + "\n];"
html, n = re.subn(r"const READS = \[\n.*?\n\];", lambda m: js, html, count=1, flags=re.S)
assert n == 1, "READS block not found"
(ROOT / "index.html").write_text(html)

n_ideas = sum(len(r["ideas"]) for r in builtin + reads)
print(f"OK: {len(builtin)} built-in + {len(reads)} weekly reads, {n_ideas} ideas")
for t in TOPICS:
    print(f"  {t}: {sum(r['topic'] == t for r in builtin + reads)} reads")
