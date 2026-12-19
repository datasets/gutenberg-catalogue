"""Build the Project Gutenberg catalogue and yearly summaries from its offline CSV catalogue.

Source: https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv (refreshed weekly by Project Gutenberg).
Writes:
  data/catalogue.csv       one row per item (ebooks, audio books and other items)
  data/books-per-year.csv  text ebooks first released each year, and the running total
  data/languages.csv       text ebooks by language

Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import sys
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COLS = {"Text#": "id", "Type": "type", "Issued": "issued", "Title": "title", "Language": "language", "Authors": "authors",
        "Subjects": "subjects", "LoCC": "loc_class", "Bookshelves": "bookshelves"}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r:
        text = r.read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    if len(rows) < 75000 or set(rows[0]) != set(COLS):
        sys.exit(f"unexpected response: {len(rows)} rows, columns {list(rows[0]) if rows else None}")
    out = []
    for r in rows:
        rec = [r[k].replace("\r\n", " ").replace("\n", " ").strip() for k in COLS]
        rec[0] = int(rec[0])
        out.append(rec)
    out.sort(key=lambda x: x[0])
    ids = [x[0] for x in out]
    assert len(set(ids)) == len(ids), "duplicate ids"
    with open(ROOT / "data" / "catalogue.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(list(COLS.values()))
        w.writerows(out)
    texts = [x for x in out if x[1] == "Text"]
    years = Counter(int(x[2][:4]) for x in texts if x[2][:4].isdigit())
    with open(ROOT / "data" / "books-per-year.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "books_released", "total_books"])
        total = 0
        for y in range(min(years), max(years) + 1):
            total += years[y]
            w.writerow([y, years[y], total])
    langs = Counter(x[4] for x in texts)
    with open(ROOT / "data" / "languages.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["language", "books"])
        for code, n in langs.most_common():
            w.writerow([code, n])
    print(f"{len(out)} items, {len(texts)} text ebooks, {min(years)}-{max(years)}")


if __name__ == "__main__":
    main()
