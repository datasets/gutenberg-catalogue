Project Gutenberg, the oldest digital library, now offers about 78,500 free ebooks, most of them older books whose US copyright has expired. It began with the Declaration of Independence in 1971, released its 1,000th ebook in 1997 and 50,000 in 2016, and volunteers still add about 2,500 a year. This dataset lists every item in its catalogue, with release date, title, language, authors, subjects and bookshelves, plus the number of books released each year and by language, updated weekly from Project Gutenberg.

## What stands out

- **2004 was the biggest year**, with 7,000 books released; the 2020s have run at 2,400 to 3,100 a year.
- **Four in five books are in English** (62,000), followed by French (4,200), Finnish (3,700), German (2,400) and Dutch (1,100).
- **Most authors are from the 19th and early 20th centuries.** Of books whose author has a known death year, about 34,500 are by authors who died between 1900 and 1949.
- **Shakespeare has the most books** of any named author (about 320 as author), ahead of Edward Bulwer-Lytton (225), Mark Twain (197), Georg Ebers (177) and Alexandre Dumas père (167).

## Data

- `data/books-per-year.csv`: text ebooks released each year since 1971, and the running total.
- `data/languages.csv`: text ebooks by language code.
- `data/catalogue.csv`: one row per item (about 79,800): ebook number, type (text, audio and a few others), release date, title, language, authors with their dates, Library of Congress subjects and classification, and Project Gutenberg bookshelves. Multiple values are separated by "; ".

Release dates are when Project Gutenberg published the ebook, not when the book was written. Counts per year cover ebooks still in the catalogue. Line breaks inside titles are replaced by spaces; otherwise the catalogue is as published.

## Source and licence

[Project Gutenberg](https://www.gutenberg.org/), [offline catalogue (CSV)](https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv). Project Gutenberg states that "the catalog data are granted to the public domain" ([robot access page](https://www.gutenberg.org/policy/robot_access.html)) and asks people to use the offline catalogue files rather than crawl the site ([offline catalogs](https://www.gutenberg.org/ebooks/offline_catalogs.html)); we release this package under the Public Domain Dedication and License. The ebooks themselves are not included. Project Gutenberg is a registered trademark. Please credit Project Gutenberg.

## Upkeep

Updated weekly. A scheduled job (`scripts/build.py`) downloads the catalogue, rebuilds the files and commits them when the data has changed, after a data check.
