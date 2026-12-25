# The Lyceum website

The website of The Lyceum, a student-led forum of public inquiry at the University of Victoria, served at lyceumforum.org.

- `site/` is what GitHub Pages publishes (see `.github/workflows/pages.yml`), at lyceumforum.org: one page (`index.html`) with every section reached by its `#` address, plus the crest as SVG.
- `source/` builds the site in two steps: `python3 source/build_site.py live site/index.html olive`, then `python3 source/split_pages.py site`, which gives every page its own address (`/fridays/`, `/summit/` and so on), moves the fonts into `site/assets/`, and writes `sitemap.xml` and `robots.txt`. Upcoming events for search engines are in `source/events.json`. The page text lives in `source/template.html` and the record entries in `source/build_site.py`. Colours are in `source/palettes.json`. `python3 source/make_images.py` makes the link preview (`og.png`) and the phone icon.
- Fonts (Instrument Serif and Inter, both under the SIL Open Font License, see `source/fonts/OFL-*.txt`) are embedded, so the site loads nothing from other companies.
