"""Generate chapter body HTML for TWSS in the same markup as the FCS template.

Each chapter module defines: N, TITLE, SUB, SYL, ABLE (list), SECTIONS (list of (title, html)),
REMEMBER (list), FORMULAS (str), SYMPTOMS (list of pairs), QA (10 concept), QB (9 scenario),
QC (8 TF), QD (9 number), HOW (str).
MCQ item: (stem, correct, [w1, w2, w3], why). TF item: (stem, 'T'/'F', why).
"""
import html, importlib, random, sys, pathlib

CHAPTERS = [
    ("ch01", "Communication Basics", "Communication"),
    ("ch02", "Technical Writing Style", "Writing style"),
    ("ch03", "Reports and Proposals", "Reports"),
    ("ch04", "Research Writing and Integrity", "Research"),
    ("ch05", "Emails, Letters and Memos", "Business mail"),
    ("ch06", "Presentations, GD and Interviews", "Speaking"),
    ("ch07", "Soft Skills at Work", "Soft skills"),
]
TAG = "IIT Patna · M.S. Computer Science &amp; Data Analytics · Semester 1 · EHS 5104"
COURSE = "Technical Writing and Soft Skill"

E = html.escape
ARROW = ('<defs><marker id="m{id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
         'markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5b6575"/></marker></defs>')
_fig = [0, 0]  # chapter, figure counter
_mk = [0]

PAL = [("#e8f0fc", "#1f5fbf"), ("#fff3dc", "#a05e00"), ("#e6f5ec", "#1b7f4b"),
       ("#fbe9ec", "#b3261e"), ("#f1ecfb", "#5b3ea8"), ("#eef7f8", "#11707a")]


def _marker():
    _mk[0] += 1
    return f"a{_fig[0]}_{_mk[0]}", ARROW.format(id=f"a{_fig[0]}_{_mk[0]}")


def wrap(text, width):
    """split text into lines of about width chars"""
    out, line = [], ""
    for w in text.split():
        if line and len(line) + 1 + len(w) > width:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    if line:
        out.append(line)
    return out


def tlines(x, y, text, width, size=11, weight="normal", fill="#1d2433", anchor="middle", lh=None):
    lh = lh or size + 3
    ls = wrap(text, width)
    s = ""
    for i, l in enumerate(ls):
        s += (f'<text x="{x}" y="{y + i*lh}" text-anchor="{anchor}" font-size="{size}" '
              f'font-weight="{weight}" fill="{fill}">{E(l)}</text>')
    return s, len(ls)


def figure(svg, caption):
    _fig[1] += 1
    return (f'<figure>\n{svg}\n<figcaption>Figure {_fig[0]}.{_fig[1]} – {caption}</figcaption>\n'
            f'</figure>\n')


def flow(items, caption, sub=None, h=None):
    """left-to-right chain of boxes. items: list of (title, note)."""
    n = len(items)
    gap = 18
    bw = (680 - 10 - gap * (n - 1)) // n
    nl = max(len(wrap(nt, max(8, bw // 6.3))) for _, nt in items)
    tl = max(len(wrap(t, max(8, bw // 7.2))) for t, _ in items)
    bh = 38 + nl * 13 + (tl - 1) * 14
    H = h or bh + 30 + (18 if sub else 0)
    mid, mk = _marker()
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">{mk}'
    for i, (t, nt) in enumerate(items):
        x = 5 + i * (bw + gap)
        f, st = PAL[i % len(PAL)]
        s += f'<rect x="{x}" y="10" width="{bw}" height="{bh}" rx="8" fill="{f}" stroke="{st}"/>'
        a, k = tlines(x + bw / 2, 30, t, max(8, bw // 7.2), 11.5, "bold", st)
        b, _ = tlines(x + bw / 2, 48 + (k - 1) * 14, nt, max(8, bw // 6.3), 10.5)
        s += a + b
        if i < n - 1:
            s += (f'<line x1="{x+bw+1}" y1="{10+bh/2}" x2="{x+bw+gap-1}" y2="{10+bh/2}" '
                  f'stroke="#5b6575" stroke-width="2" marker-end="url(#{mid})"/>')
    if sub:
        s += f'<text x="340" y="{bh+34}" text-anchor="middle" font-size="10.5" fill="#5b6575">{E(sub)}</text>'
    return figure(s + "</svg>", caption)


def cards(items, caption, cols=None):
    """grid of cards: (title, body)."""
    n = len(items)
    cols = cols or min(n, 3)
    rows = (n + cols - 1) // cols
    gap = 12
    cw = (680 - 10 - gap * (cols - 1)) // cols
    nl = max(len(wrap(b, cw // 6.2)) for _, b in items)
    tl = max(len(wrap(t, cw // 7.4)) for t, _ in items)
    ch = 34 + nl * 14 + (tl - 1) * 15
    H = rows * (ch + gap) + 4
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">'
    for i, (t, b) in enumerate(items):
        r, c = divmod(i, cols)
        x, y = 5 + c * (cw + gap), 4 + r * (ch + gap)
        f, st = PAL[i % len(PAL)]
        s += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{f}" stroke="{st}"/>'
        tt, k = tlines(x + 10, y + 19, t, cw // 7.4, 12, "bold", st, anchor="start", lh=15)
        bb, _ = tlines(x + 10, y + 36 + (k - 1) * 15, b, cw // 6.2, 10.5, anchor="start", lh=14)
        s += tt
        s += bb
    return figure(s + "</svg>", caption)


def vs(left, right, caption, lt="✗ Weak", rt="✓ Strong"):
    """two columns: left list (bad) vs right list (good)."""
    rows = max(len(left), len(right))
    lines = [max(len(wrap(left[i] if i < len(left) else "", 50)),
                 len(wrap(right[i] if i < len(right) else "", 50))) for i in range(rows)]
    H = 40 + sum(l * 14 + 10 for l in lines) + 6
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">'
    s += '<rect x="5" y="4" width="330" height="{0}" rx="8" fill="#fbe9ec" stroke="#b3261e"/>'.format(H - 8)
    s += '<rect x="345" y="4" width="330" height="{0}" rx="8" fill="#e6f5ec" stroke="#1b7f4b"/>'.format(H - 8)
    s += f'<text x="170" y="24" text-anchor="middle" font-size="12.5" font-weight="bold" fill="#b3261e">{E(lt)}</text>'
    s += f'<text x="510" y="24" text-anchor="middle" font-size="12.5" font-weight="bold" fill="#1b7f4b">{E(rt)}</text>'
    y = 46
    for i in range(rows):
        if i < len(left):
            a, _ = tlines(16, y, left[i], 50, 10.5, anchor="start", lh=14)
            s += a
        if i < len(right):
            a, _ = tlines(356, y, right[i], 50, 10.5, anchor="start", lh=14)
            s += a
        y += lines[i] * 14 + 10
    return figure(s + "</svg>", caption)


def matrix(xlab, ylab, quads, caption):
    """2x2 grid. quads in order TL, TR, BL, BR as (title, body)."""
    s = '<svg width="680" height="290" viewBox="0 0 680 290">'
    s += f'<text x="20" y="145" font-size="11" fill="#5b6575" transform="rotate(-90 20 145)" text-anchor="middle">{E(ylab)}</text>'
    s += f'<text x="365" y="284" font-size="11" fill="#5b6575" text-anchor="middle">{E(xlab)}</text>'
    pos = [(40, 6), (365, 6), (40, 140), (365, 140)]
    cols = [PAL[2], PAL[0], PAL[1], PAL[3]]
    for (x, y), (t, b), (f, st) in zip(pos, quads, cols):
        s += f'<rect x="{x}" y="{y}" width="315" height="126" rx="8" fill="{f}" stroke="{st}"/>'
        s += f'<text x="{x+157}" y="{y+26}" text-anchor="middle" font-size="12.5" font-weight="bold" fill="{st}">{E(t)}</text>'
        a, _ = tlines(x + 157, y + 48, b, 46, 10.5, lh=14)
        s += a
    return figure(s + "</svg>", caption)


def pyramid(levels, caption, note=None):
    """levels top->bottom (title, note)."""
    n = len(levels)
    H = n * 40 + 14
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">'
    for i, (t, nt) in enumerate(levels):
        y = 6 + i * 40
        top = 60 + i * 60
        bot = 60 + (i + 1) * 60
        cx = 230
        f, st = PAL[i % len(PAL)]
        s += (f'<polygon points="{cx-top},{y+36} {cx+top},{y+36} {cx+bot-60},{y} {cx-bot+60},{y}" '
              f'fill="{f}" stroke="{st}"/>' if False else
              f'<polygon points="{cx-top/2-20},{y} {cx+top/2+20},{y} {cx+bot/2+20},{y+36} {cx-bot/2-20},{y+36}" fill="{f}" stroke="{st}"/>')
        s += f'<text x="{cx}" y="{y+23}" text-anchor="middle" font-size="11.5" font-weight="bold" fill="{st}">{E(t)}</text>'
        s += f'<text x="420" y="{y+23}" font-size="10.5" fill="#1d2433">← {E(nt)}</text>'
    return figure(s + "</svg>", caption)


def cycle(items, caption, center=""):
    """items around a circle."""
    import math
    n = len(items)
    H = 300
    cx, cy, R, RX = 340, 150, 112, 250
    mid, mk = _marker()
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">{mk}'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{R}" fill="none" stroke="#c9d2df" stroke-dasharray="4 4"/>'
    if center:
        a, _ = tlines(cx, cy - 4, center, 18, 12, "bold", "#13306b")
        s += a
    for i, (t, nt) in enumerate(items):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + RX * math.cos(ang), cy + R * math.sin(ang)
        f, st = PAL[i % len(PAL)]
        s += f'<rect x="{x-80:.0f}" y="{y-24:.0f}" width="160" height="48" rx="8" fill="{f}" stroke="{st}"/>'
        s += f'<text x="{x:.0f}" y="{y-6:.0f}" text-anchor="middle" font-size="11.5" font-weight="bold" fill="{st}">{E(t)}</text>'
        a, _ = tlines(round(x), round(y + 10), nt, 32, 10)
        s += a
    return figure(s + "</svg>", caption)


def stack(rows, caption, title=None):
    """vertical document skeleton: rows of (label, note)."""
    n = len(rows)
    H = n * 30 + (28 if title else 8)
    y0 = 24 if title else 4
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">'
    if title:
        s += f'<text x="140" y="16" text-anchor="middle" font-size="12" font-weight="bold" fill="#13306b">{E(title)}</text>'
    for i, (l, nt) in enumerate(rows):
        y = y0 + i * 30
        f, st = PAL[i % len(PAL)]
        s += f'<rect x="20" y="{y}" width="240" height="26" rx="4" fill="{f}" stroke="{st}"/>'
        s += f'<text x="140" y="{y+17}" text-anchor="middle" font-size="11" font-weight="bold" fill="{st}">{E(l)}</text>'
        s += f'<line x1="262" y1="{y+13}" x2="290" y2="{y+13}" stroke="#c9d2df"/>'
        s += f'<text x="296" y="{y+17}" font-size="10.5" fill="#1d2433">{E(nt)}</text>'
    return figure(s + "</svg>", caption)


def scale(points, caption, left="", right=""):
    """horizontal spectrum with labelled points (pos 0-1, title, note)."""
    H = 120
    s = f'<svg width="680" height="{H}" viewBox="0 0 680 {H}">'
    s += '<defs><linearGradient id="g{0}" x1="0" x2="1"><stop offset="0" stop-color="#fbe9ec"/><stop offset="1" stop-color="#e6f5ec"/></linearGradient></defs>'.format(_fig[1])
    s += f'<rect x="20" y="40" width="640" height="16" rx="8" fill="url(#g{_fig[1]})" stroke="#c9d2df"/>'
    s += f'<text x="20" y="30" font-size="10.5" fill="#b3261e">{E(left)}</text>'
    s += f'<text x="660" y="30" text-anchor="end" font-size="10.5" fill="#1b7f4b">{E(right)}</text>'
    for p, t, nt in points:
        x = 20 + p * 640
        s += f'<circle cx="{x:.0f}" cy="48" r="6" fill="#1f5fbf"/>'
        s += f'<text x="{x:.0f}" y="76" text-anchor="middle" font-size="11" font-weight="bold" fill="#13306b">{E(t)}</text>'
        a, _ = tlines(round(x), 91, nt, 22, 10, lh=13)
        s += a
    return figure(s + "</svg>", caption)


def box(kind, text, label=None):
    lab = label or {"oneline": "In one line", "analogy": "Think of it like", "tip": "Exam tip",
                    "trap": "Common trap"}[kind]
    return f'<div class="box {kind}"><b class="lbl">{lab}</b>\n{text}</div>\n'


def table(head, rows, widths=None):
    h = "".join(f'<th{f" style=\"width:{w}\"" if widths and w else ""}>{c}</th>'
                for c, w in zip(head, widths or [None] * len(head)))
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>\n" for r in rows)
    return f"<table>\n<tr>{h}</tr>\n{body}</table>\n"


def fml(text):
    for l in text.split("\n"):
        assert len(l) <= 85, f"formula line too long: {l}"
    return f'<div class="formula">{text}</div>\n'


def course_map(n):
    s = '<svg width="680" height="104" viewBox="0 0 680 104"><g font-size="10.5" text-anchor="middle">'
    s += '<text x="196" y="14" font-size="11" font-weight="bold" fill="#a05e00">TECHNICAL WRITING</text>'
    s += '<text x="582" y="14" font-size="11" font-weight="bold" fill="#1b7f4b">SOFT SKILLS</text>'
    w = 88
    for i, (_, _, short) in enumerate(CHAPTERS):
        x = 5 + i * (w + 8) + (10 if i >= 5 else 0)
        k = i + 1
        if k == n:
            s += (f'<rect x="{x}" y="24" width="{w}" height="48" rx="6" fill="#1f5fbf"/>'
                  f'<text x="{x+w/2}" y="44" fill="#fff" font-weight="bold">Ch {k}</text>'
                  f'<text x="{x+w/2}" y="60" fill="#fff" font-weight="bold">{short}</text>')
        else:
            done = " ✓" if k < n else ""
            fill, st = ("#e8f0fc", "#1f5fbf") if k < n else ("#f1f3f7", "#c9d2df")
            s += (f'<rect x="{x}" y="24" width="{w}" height="48" rx="6" fill="{fill}" stroke="{st}"/>'
                  f'<text x="{x+w/2}" y="44">Ch {k}</text><text x="{x+w/2}" y="60">{short}{done}</text>')
    s += '<line x1="482" y1="22" x2="482" y2="76" stroke="#c9d2df" stroke-dasharray="3 3"/>'
    s += '</g></svg>'
    return s


def render(mod, seed):
    _fig[0], _fig[1], _mk[0] = mod.N, 0, 0
    rnd = random.Random(seed)
    n = mod.N
    title = CHAPTERS[n - 1][1]
    secs = mod.SECTIONS()  # function so figure numbering happens here
    out = []
    toc = "".join(f"<li>{E(t)}</li>" for t, _ in secs) + "<li>Revision sheet</li><li>Workbook and answer key</li>"
    able = "".join(f"<li>{a}</li>" for a in mod.ABLE)
    out.append(f"""<!-- ============================ COVER ============================ -->
<section class="cover" style="height:245mm;">
  <div class="tag">{TAG}</div>
  <h1>{COURSE}</h1>
  <div style="font-size:20pt;color:#13306b;margin:6px 0 4px;"><b>Chapter {n}: {E(mod.TITLE)}</b></div>
  <div style="font-size:12pt;color:#5b6575;margin-bottom:16px;">{mod.SUB}</div>
  <div>
    <span class="pill">Plain-English explanations</span><span class="pill">Diagrams</span>
    <span class="pill">Exam traps</span><span class="pill">36-question workbook</span><span class="pill">Answer key</span>
  </div>

  <h3 style="margin-top:22px;">Where this chapter sits in the course</h3>
  {course_map(n)}
  <p class="small" style="color:#5b6575">Syllabus: {mod.SYL}</p>

  <div class="box oneline" style="margin-top:14px;">
    <b class="lbl">What you will be able to answer after this chapter</b>
    <ul>{able}</ul>
  </div>
  <h3>What is inside</h3>
  <ol class="toc" style="columns:2;">{toc}</ol>
</section>
""")
    for i, (t, body) in enumerate(secs, 1):
        cls = ' class="page-break"' if i == 1 else ""
        out.append(f'<!-- ============================ {i} ============================ -->\n'
                   f'<section{cls}>\n<h2>{i}. {E(t)}</h2>\n{body}</section>\n')
    k = len(secs) + 1
    rem = "".join(f"<li>{r}</li>" for r in mod.REMEMBER)
    sym = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in mod.SYMPTOMS)
    out.append(f"""<section class="page-break">
<h2>{k}. One-page revision sheet</h2>
<div class="two">
<div>
<h3>Remember</h3>
<ul>{rem}</ul>
</div>
<div>
<h3>Formulas and checklists</h3>
{fml(mod.FORMULAS)}</div>
</div>
<h3>Symptom → answer map</h3>
<table>
  <tr><th>If the question says …</th><th>The answer is about …</th></tr>
  {sym}
</table>
</section>
""")
    # ---- workbook
    assert len(mod.QA) == 10 and len(mod.QB) == 9 and len(mod.QC) == 8 and len(mod.QD) == 9, \
        (n, len(mod.QA), len(mod.QB), len(mod.QC), len(mod.QD))
    letters = list("abcd" * 7)
    while True:
        rnd.shuffle(letters)
        if all(not (letters[i] == letters[i + 1] == letters[i + 2]) for i in range(26)):
            break
    li = iter(letters)
    key = []
    qn = [0]

    def mcq(item):
        stem, right, wrong, why = item
        assert len(wrong) == 3
        L = next(li)
        pos = "abcd".index(L)
        opts = wrong[:]
        rnd.shuffle(opts)
        opts.insert(pos, right)
        qn[0] += 1
        long = max(len(o) for o in opts) > 38
        od = "".join(f"<div>({c}) {o}</div>" for c, o in zip("abcd", opts))
        key.append((qn[0], L, why))
        return (f'<div class="q"><div class="stem"><span class="num">Q{qn[0]}.</span>{stem}</div>\n'
                f'<div class="opts{" one" if long else ""}">{od}</div></div>\n')

    def tf(item):
        stem, a, why = item
        qn[0] += 1
        key.append((qn[0], a, why))
        return (f'<div class="q"><div class="stem"><span class="num">Q{qn[0]}.</span>{stem}</div>'
                f'<div class="tf">True / False</div></div>\n')

    wb = [f"""<!-- ============================ WORKBOOK ============================ -->
<section class="page-break">
<h1>Workbook – Chapter {n}: {E(title)}</h1>
<p class="small">36 questions · Single correct answer · Try to finish in 40 minutes · Don’t look back at the notes.</p>
<div class="sec-head">Section A – Concept check (Q1–Q10)</div>
"""]
    wb += [mcq(q) for q in mod.QA]
    wb.append('<div class="sec-head">Section B – Scenario questions (Q11–Q19)</div>\n')
    wb += [mcq(q) for q in mod.QB]
    wb.append('<div class="sec-head">Section C – True or False (Q20–Q27)</div>\n')
    wb += [tf(q) for q in mod.QC]
    wb.append('<div class="sec-head">Section D – Number-based MCQs (Q28–Q36)</div>\n')
    wb += [mcq(q) for q in mod.QD]
    wb.append("</section>\n")
    out += wb
    rows = "".join(f"  <tr><td>{q}</td><td>{a}</td><td>{w}</td></tr>\n" for q, a, w in key)
    out.append(f"""<!-- ============================ ANSWER KEY ============================ -->
<section class="page-break">
<h1>Answer key with short explanations</h1>
<table class="key" style="break-inside:auto;">
  <tr><th>Q</th><th>Ans</th><th>Why</th></tr>
{rows}</table>

<div class="box tip"><b class="lbl">How did you do?</b>
{mod.HOW}</div>
</section>
""")
    tfs = [a for _, a, _ in key if a in "TF"]
    counts = {c: letters.count(c) for c in "abcd"}
    return "".join(out), counts, tfs.count("T"), _fig[1]


def main():
    dest = pathlib.Path(sys.argv[1])
    (dest / "src").mkdir(parents=True, exist_ok=True)
    only = sys.argv[2:] or [c[0] for c in CHAPTERS]
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    for i, (cid, _, _) in enumerate(CHAPTERS):
        if cid not in only:
            continue
        mod = importlib.import_module(cid)
        body, counts, tcount, figs = render(mod, 5104 + i)
        (dest / "src" / f"{cid}_body.html").write_text(body)
        print(cid, "figs", figs, "letters", counts, "T", tcount, "bytes", len(body))


if __name__ == "__main__":
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    import gen
    gen.main()
