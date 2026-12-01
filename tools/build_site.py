"""Build the website pages for every course in this repo (GitHub Pages ready).

usage: python3 tools/build_site.py            # needs beautifulsoup4

A course is any folder with a course.json (see csda-iitp/sem1/fcs/course.json) and
chapter bodies in src/<id>_body.html. For each chapter this writes <id>.html, where
the workbook questions become radio buttons graded by assets/quiz.js. It also writes
each course's index.html and the repo's home page (index.html).
"""
import html, json, os, re, pathlib
from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def page(title, body, at, quiz_key=""):
    """at = folder the page lives in; asset links are made relative to it."""
    a = os.path.relpath(ASSETS, at)
    script = f'<script src="{a}/quiz.js"></script>' if quiz_key else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{a}/notes.css"><link rel="stylesheet" href="{a}/web.css">
</head><body data-quiz="{quiz_key}">{body}{script}</body></html>
"""


def read_key(soup):
    table = soup.select_one("table.key")
    key = {}
    for tr in table.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) >= 3:
            key[tds[0].get_text(strip=True)] = (tds[1].get_text(strip=True), tds[2].decode_contents())
    return table, key


def make_interactive(soup, key, where):
    for q in soup.select("div.q"):
        n = q.select_one(".num").get_text(strip=True).rstrip(".").lstrip("Q")
        assert n in key, f"{where} Q{n}: not in answer key"
        ans, why = key[n]
        opts, tf = q.select_one(".opts"), q.select_one(".tf")
        name = f"q{n}"
        if opts:
            letters = []
            for d in opts.find_all("div", recursive=False):
                m = re.match(r"\s*\(([a-z])\)", d.get_text())
                assert m, f"{where} Q{n}: option without (letter): {d}"
                letters.append(m.group(1))
                lab = soup.new_tag("label")
                lab.append(soup.new_tag("input", attrs={"type": "radio", "name": name, "value": m.group(1)}))
                span = soup.new_tag("span")
                for c in list(d.contents):
                    span.append(c.extract())
                lab.append(span)
                d.replace_with(lab)
            assert ans in letters, f"{where} Q{n}: key {ans!r} not in options {letters}"
            label = f"({ans})"
        else:
            assert tf and ans in ("T", "F"), f"{where} Q{n}: bad True/False key {ans!r}"
            box = soup.new_tag("div", attrs={"class": "tfopts"})
            for v, txt in (("T", "True"), ("F", "False")):
                lab = soup.new_tag("label")
                lab.append(soup.new_tag("input", attrs={"type": "radio", "name": name, "value": v}))
                s = soup.new_tag("span")
                s.string = txt
                lab.append(s)
                box.append(lab)
            tf.replace_with(box)
            label = "True" if ans == "T" else "False"
        q["data-n"], q["data-ans"], q["data-ans-label"] = n, ans, label
        q.append(BeautifulSoup(f'<div class="verdict"><b class="tag"></b> {why}</div>', "html.parser"))
    return len(soup.select("div.q"))


QUIZ_UI = (
    '<div class="quizbar"><span class="status" id="quiz-status"></span>'
    '<button id="quiz-reset" type="button">Reset</button>'
    '<button class="primary" id="quiz-submit" type="button">Submit and show answers</button></div>')
RESULT_UI = (
    '<div class="result" id="quiz-result"><h1>Your result</h1>'
    '<p>You scored <span class="scorebig" id="quiz-score"></span>. Each question above now shows '
    'the right answer and a short explanation. Press <b>Reset</b> to try again.</p></div>')


def build_chapter(course_dir, cfg, i, home):
    ch = cfg["chapters"][i]
    where = f"{course_dir.name}/{ch['id']}"
    soup = BeautifulSoup((course_dir / "src" / f"{ch['id']}_body.html").read_text(), "html.parser")
    key_table, key = read_key(soup)
    count = make_interactive(soup, key, where)
    assert count == len(key), f"{where}: {count} questions but {len(key)} key rows"

    wb = next(h for h in soup.find_all("h1") if h.get_text().startswith("Workbook"))
    wb["id"] = "workbook"
    # score bar at the end of the workbook section, so it stays pinned while answering
    wb.find_parent("section").append(BeautifulSoup(QUIZ_UI, "html.parser"))

    # answer-key section becomes: result panel (+ "How did you do?") and a collapsed key
    key_sec = key_table.find_parent("section")
    how = key_sec.select_one(".box.tip")
    key_sec.clear()
    key_sec["id"] = "results"
    key_sec.append(BeautifulSoup(RESULT_UI, "html.parser"))
    if how:
        key_sec.select_one("#quiz-result").append(how)
    det = soup.new_tag("details", attrs={"class": "keywrap"})
    summ = soup.new_tag("summary")
    summ.string = "Show the full answer key (spoiler)"
    det.append(summ)
    det.append(key_table)
    key_sec.append(det)

    chs = cfg["chapters"]
    prev = f'<a href="{chs[i-1]["id"]}.html">← Chapter {i}</a>' if i > 0 else ""
    nxt = f'<a href="{chs[i+1]["id"]}.html">Chapter {i+2} →</a>' if i + 1 < len(chs) else ""
    nav = (f'<nav class="topnav"><a href="{home}">Home</a><a href="index.html">{html.escape(cfg["short"])} chapters</a>'
           f'{prev}<a href="#workbook">Jump to workbook</a><span class="sp"></span>'
           f'{nxt}</nav>')
    body = nav + str(soup) + nav.replace('class="topnav"', 'class="topnav bottom"')
    quiz_key = str(course_dir.relative_to(ROOT) / ch["id"])
    title = f'{cfg["short"]} Ch{i+1} – {ch["title"]}'
    (course_dir / f"{ch['id']}.html").write_text(page(title, body, course_dir, quiz_key))


def build_course_index(course_dir, cfg, home):
    cards = "".join(
        f'<div class="card"><div class="n">Chapter {i}</div><h3>{html.escape(c["title"])}</h3>'
        f'<a href="{c["id"]}.html">Read and practise</a></div>'
        for i, c in enumerate(cfg["chapters"], 1))
    body = f"""<nav class="topnav"><a href="{home}">Home</a></nav>
<div class="tag" style="color:var(--muted)">{html.escape(cfg["tag"])}</div>
<h1 style="font-size:28pt">{html.escape(cfg["title"])}</h1>
<p style="font-size:12.5pt;color:#13306b">{html.escape(cfg["blurb"])}</p>
<div class="box oneline"><b class="lbl">How to use</b>
Read a chapter, then answer its workbook at the end. Pick one option per question and press
<b>Submit and show answers</b> to see your score, the right answers and a short explanation for each.
Your answers are saved in this browser until you press <b>Reset</b>.</div>
<div class="cards">{cards}</div>"""
    (course_dir / "index.html").write_text(page(f'{cfg["title"]} – Study Notes', body, course_dir))


def build_home(courses):
    # group by the path above the course folder, e.g. "csda-iitp/sem1"
    groups = {}
    for d, cfg in courses:
        rel = d.relative_to(ROOT)
        groups.setdefault(str(rel.parent), []).append(
            f'<div class="card"><div class="n">{html.escape(rel.name.upper())}</div>'
            f'<h3>{html.escape(cfg["title"])}</h3><a href="{rel}/index.html">Open notes</a></div>')
    body = '<h1 style="font-size:28pt">Study Notes</h1>' + "".join(
        f'<h2>{html.escape(g)}</h2><div class="cards">{"".join(cards)}</div>' for g, cards in sorted(groups.items()))
    (ROOT / "index.html").write_text(page("Study Notes", body, ROOT))


def main():
    courses = []
    for cj in sorted(ROOT.glob("**/course.json")):
        d, cfg = cj.parent, json.loads(cj.read_text())
        home = os.path.relpath(ROOT / "index.html", d)
        for i in range(len(cfg["chapters"])):
            build_chapter(d, cfg, i, home)
        build_course_index(d, cfg, home)
        courses.append((d, cfg))
        print("built", d.relative_to(ROOT), f"({len(cfg['chapters'])} chapters)")
    build_home(courses)
    print("built index.html")


if __name__ == "__main__":
    main()
