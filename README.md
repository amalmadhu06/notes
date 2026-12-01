# Study Notes

Plain-English study notes with diagrams and interactive practice workbooks, published with GitHub Pages.

## Layout

```
assets/                  shared by every course
  notes.css              base styles
  web.css                web styles: layout, quiz, navigation
  quiz.js                workbook grading: Submit, Reset, saved answers
tools/
  build_site.py          builds every course's web pages and the home page
csda-iitp/sem1/fcs/      one course
  course.json            title and chapter list
  src/chNN_body.html     chapter source (edit these)
  chNN.html, index.html  generated, do not edit
```

The site is HTML only; PDFs are not kept in this repo (`*.pdf` is git-ignored).

## Adding a course (for example `csda-iitp/sem1/daa`)

1. Create the folder with a `course.json` (copy the FCS one) and `src/chNN_body.html` files.
   A workbook question is `<div class="q">` with `<span class="num">Q1.</span>` and either
   `<div class="opts">` of `(a) …` options or `<div class="tf">`; the answer key is a `table.key`
   with rows of number, answer letter (or T/F) and explanation.
2. Build the site (below). The home page picks the new course up automatically.

## Build

```bash
python3 -m pip install --user beautifulsoup4
python3 tools/build_site.py
```

Preview locally with `python3 -m http.server` and open http://localhost:8000.
