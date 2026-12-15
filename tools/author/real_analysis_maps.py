"""The two concept maps of Math 163 Practice Worksheet 3 (Spring 2026), as written concept map pages.

Reads Dip's worksheet source, tools/author/source/practice-worksheet-3.tex (the instructions, the
Concept Inventory, the arrows with their styles, the benchmarks and the reflection question), and
the worksheet as printed, teaching/labs/worksheets/real-analysis.pdf (a copy of
Spring2026_Math163_Worksheet3.pdf from the course folder, which is also the PDF the pages link to).
Each map is drawn from its PDF page exactly as printed, failing arrows and all, and the pages are
written to teaching/labs/maps/series.html and func-sequences.html (layout map-written).

    python3 tools/author/real_analysis_maps.py

Needs pymupdf (the system python3 has it; ~/.venvs/labs does not). The build stops if a drawn arrow
does not join the two boxes the tikz names, if its colour or dash pattern is not the style the tikz
gives it, or if the counts of boxes, arrows, number circles or arrowheads disagree.

These pages replaced the matching exercise (layout map, engine/map/map.js, data/maps/*.json, all
deleted since) on 2026-12-15, at Dip's request that every concept map page look and work like the
MATH 21100 ones.
There are no hints yet; he will add them later.
"""

import re
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))

from writtenmap import (bracket, braces, dist_to_path, dist_to_rect, ends, map_svg, page_art,  # noqa: E402
                        page_text, recolour, segs_to_d, tex_to_html, tex_to_runs)

REPO = Path(__file__).resolve().parents[2]
TEX = REPO / "tools/author/source/practice-worksheet-3.tex"
PDF = REPO / "teaching/labs/worksheets/real-analysis.pdf"
MAPS_DIR = REPO / "teaching/labs/maps"

# Slug (also the prefix of the answer keys), title, the map as a sentence names it, and the PDF page it is drawn on.
PAGES = [
    ("series", "Infinite series", "the infinite series map", 1),
    ("func-sequences", "Sequences and series of functions", "the map of sequences and series of functions", 3),
]
STYLES = {"arr": "holds", "darr": "both", "fail": "fail", "caution": "special"}
# what each style looks like in the PDF: stroke colour, and whether it is dashed or dotted
LOOKS = {"holds": ((0.45, 0.45, 0.45), False), "both": ((0.45, 0.45, 0.45), False),
         "fail": ((0.7, 0.0, 0.0), True), "special": ((0.8, 0.4, 0.0), True)}
COLOURS = {"#000000": "currentColor", "#737373": "currentColor", "#ffffff": "var(--m2-paper)",
           "#fcffff": "var(--m2-paper)", "#fdfffd": "var(--m2-paper)", "#800000": "var(--m2-title)",
           "#b30000": "var(--m2-fail)", "#cc6600": "var(--m2-special)"}
SYMBOLS = {"\\sum": "\u2211"}          # the only command in a box title; the reflection question has none
NUMBERS = {"fourteen": 14, "fifteen": 15, "sixteen": 16}

AI_USE = ("I strongly recommend doing the maps without AI. You could ask a chatbot what any one of these arrows "
          "means. On an exam, though, you need the whole diagram in your own head, and you get it there by writing "
          "each sentence yourself.")
CONFIG = {
    "store": "math16300-concept-maps-spring2026",
    "progressKind": "math16300-concept-maps-progress",
    "course": "MATH 16300 \u00b7 Spring 2026",
    "practicePrompt": "Explain this arrow aloud before the timer runs out.",
    "macros": {"\\unifto": "\\rightrightarrows", "\\ddx": "\\frac{\\mathrm{d}}{\\mathrm{d}x}", "\\epsilon": "\\varepsilon"},
}


# ------------------------------------------------------------------ the worksheet source
def paragraph(sec, start):
    """The paragraph of sec that begins with start, up to the next blank line."""
    i = sec.index(start)
    m = re.search(r"\n\s*\n", sec[i:])
    return sec[i:i + m.start()].strip()


def parse_tex():
    s = TEX.read_text(encoding="utf-8")
    s = re.sub(r"(?m)(?<!\\)%.*$", "", s)                   # comments, which hold arrows like "E ⇸ C"
    body = s[s.index("\\begin{document}"):s.index("\\end{document}")]
    cut = body.index("{\\Large\\bfseries\\color{maroon} Sequences and Series of Functions}")
    maps = []
    for (slug, title, _, _), sec in zip(PAGES, [body[:cut], body[cut:]]):
        intro = paragraph(sec, "The next page displays")
        count = NUMBERS[re.match(r"The next page displays (\w+) major concepts", intro).group(1)]
        intro = intro.replace("The next page displays", "This map displays", 1)
        edge = paragraph(sec, "\\noindent{\\bfseries Edge Labels.}")[len("\\noindent{\\bfseries Edge Labels.}"):].strip()
        bench = re.search(r"\\noindent\\textbf\{((?:Other tools and benchmarks|Key counterexamples):)\}(.*?)\n\s*\n", sec, re.S)
        reflection = paragraph(sec, "\\noindent\\textbf{Reflection.}")[len("\\noindent\\textbf{Reflection.}"):].strip()
        # the Concept Inventory
        i = sec.index("\\begin{enumerate}[label=\\textbf{\\Alph*.}")
        _, i = bracket(sec, sec.index("[", i))
        inventory = sec[i:sec.index("\\end{enumerate}", i)]
        items = [it.strip() for it in re.split(r"\n\s*\\item ", "\n" + inventory) if it.strip()]
        assert len(items) == count, (slug, len(items), count)
        boxes = {}
        for n, it in enumerate(items):
            assert it.startswith("\\textbf{"), it[:40]
            t, j = braces(it, len("\\textbf"))
            t = t.strip()
            assert t.endswith("."), t
            boxes[chr(ord("A") + n)] = {"title": tex_to_html(t[:-1]), "titleRuns": tex_to_runs(t[:-1], SYMBOLS),
                                        "meaning": tex_to_html(it[j:].strip())}
        # the arrows: style, the first and last node named, and the number
        pic = sec[sec.index("\\begin{tikzpicture}"):sec.index("\\end{tikzpicture}")]
        arrows = []
        for style, rest in re.findall(r"\\draw\[(\w+)\](.*?);", pic, re.S):
            ends_ = re.findall(r"\(([A-Z])(?:\.[a-z ]+)?\)", rest)
            n = int(re.search(r"node\[edgenum[^\]]*\]\s*\{(\d+)\}", rest).group(1))
            kind = STYLES[style]
            arrows.append({"n": n, "from": ends_[0], "to": ends_[-1], "kind": kind,
                           "fail": kind == "fail", "both": kind == "both", "special": kind == "special",
                           "wsHint": None, "wsHintRuns": None, "hint": None})
        arrows.sort(key=lambda a: a["n"])
        assert [a["n"] for a in arrows] == list(range(1, len(arrows) + 1)), [a["n"] for a in arrows]
        for a in arrows:
            assert a["from"] in boxes and a["to"] in boxes and a["from"] != a["to"], a
        instructions = (f"<p>{tex_to_html(intro)}</p><p>{tex_to_html(edge)}</p>"
                        f"<p><strong>{bench.group(1)}</strong> {tex_to_html(bench.group(2).strip())}</p>")
        maps.append({"key": slug, "title": title, "instructions": instructions, "boxes": boxes, "arrows": arrows,
                     "finalQ": tex_to_html(reflection), "finalRuns": tex_to_runs(reflection, SYMBOLS)})
    return maps


# ------------------------------------------------------------------ the PDF
def close(c1, c2, tol=0.03):
    return c1 is not None and all(abs(x - y) < tol for x, y in zip(c1, c2))


def map_geometry(page, mp):
    M = page.rotation_matrix
    dr = page.get_drawings()
    w = lambda x: x.get("width") or 0
    boxes = [x for x in dr if x["type"] == "fs" and abs(w(x) - 0.5) < 0.06 and len(x["items"]) == 8]
    circles = [x for x in dr if x["type"] == "fs" and abs(w(x) - 0.4) < 0.06 and len(x["items"]) == 4]
    paths = [x for x in dr if x["type"] == "s" and abs(w(x) - 0.8) < 0.06]
    heads = [x for x in dr if x["type"] == "fs" and abs(w(x) - 0.8) < 0.06 and len(x["items"]) == 3]
    arrows = mp["arrows"]
    want = (len(mp["boxes"]), len(arrows), len(arrows), len(arrows) + sum(a["both"] for a in arrows))
    got = (len(boxes), len(circles), len(paths), len(heads))
    assert got == want, (mp["key"], "boxes, circles, paths, heads", got, want)
    spans = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                spans.append((s["text"].strip(), pymupdf.Rect(s["bbox"]) * M, s["size"]))
    # boxes: the letter sits just above and to the left of the top-left corner, in a smaller font
    rects = [pymupdf.Rect(x["rect"]) * M for x in boxes]
    letters = [(t, r) for t, r, size in spans if len(t) == 1 and "A" <= t <= "X" and size < 7]
    box_of = {}
    for r in rects:
        t, lr = min(letters, key=lambda tr: abs(tr[1].x1 - r.x0) + abs(tr[1].y1 - r.y0))
        assert abs(lr.x1 - r.x0) < 3 and abs(lr.y1 - r.y0) < 3, (t, lr, r)
        box_of[t] = r
        mp["boxes"][t].update({"x": round(r.x0, 2), "y": round(r.y0, 2), "w": round(r.width, 2), "h": round(r.height, 2),
                               "letter": [round(lr.x0, 2), round(lr.y0, 2), round(lr.width, 2), round(lr.height, 2)]})
    assert sorted(box_of) == sorted(mp["boxes"]), sorted(box_of)
    # number circles, by the number written inside each
    circle_of = {}
    for c in circles:
        r = pymupdf.Rect(c["rect"]) * M
        inside = [t for t, tr, _ in spans if t.isdigit() and r.contains(pymupdf.Point((tr.x0 + tr.x1) / 2, (tr.y0 + tr.y1) / 2))]
        assert len(inside) == 1, (r, inside)
        circle_of[int(inside[0])] = r
    assert sorted(circle_of) == [a["n"] for a in arrows], sorted(circle_of)
    # each arrowhead belongs to the path end nearest its centre
    path_ends = [ends(P["items"], M) for P in paths]
    heads_at = {}                                        # (path index, 0 or 1) -> head
    for hd in heads:
        hr = pymupdf.Rect(hd["rect"]) * M
        hc = pymupdf.Point((hr.x0 + hr.x1) / 2, (hr.y0 + hr.y1) / 2)
        d, k, e = min((abs(hc - pe[e]), k, e) for k, pe in enumerate(path_ends) for e in (0, 1))
        assert d < 5 and (k, e) not in heads_at, (mp["key"], round(d, 2))
        heads_at[(k, e)] = hd
    # each arrow of the source is the one path that leaves its first box and reaches its second, in its style
    used = set()
    for a in arrows:
        colour, broken = LOOKS[a["kind"]]
        found = []
        for k, P in enumerate(paths):
            if k in used or not close(P.get("color"), colour) or bool(P.get("dashes") and P["dashes"] != "[] 0") != broken:
                continue
            with_head = [e for e in (0, 1) if (k, e) in heads_at]
            if len(with_head) != (2 if a["both"] else 1):
                continue
            # a path stops short of an arrowhead, so an end with a head is checked by the head's points
            head_pts = lambda e: [pt * M for it in heads_at[(k, e)]["items"] for pt in it[1:] if isinstance(pt, pymupdf.Point)]
            near = lambda L, pts: min(dist_to_rect(pt, box_of[L]) for pt in pts)
            if a["both"]:
                ok = any(near(a["from"], head_pts(e)) < 4 and near(a["to"], head_pts(1 - e)) < 4 for e in (0, 1))
            else:
                tip_end = with_head[0]
                ok = dist_to_rect(path_ends[k][1 - tip_end], box_of[a["from"]]) < 3 and near(a["to"], head_pts(tip_end)) < 4
            if ok:
                found.append(k)
        assert len(found) == 1, (mp["key"], a["n"], a["from"], a["to"], found)
        k = found[0]
        used.add(k)
        r = circle_of[a["n"]]
        c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        assert dist_to_path(c, paths[k]["items"], M) < 13, (mp["key"], a["n"], "number circle far from its arrow")
        head_d = " ".join(segs_to_d(heads_at[(k, e)]["items"], M) + " Z" for e in (0, 1) if (k, e) in heads_at)
        a.update({"d": segs_to_d(paths[k]["items"], M), "head": head_d,
                  "cx": round(c.x, 2), "cy": round(c.y, 2), "r": round(r.width / 2, 2)})
        del a["kind"]
    # crop to the map: boxes, letters, circles, arrows, heads and the marks on the special arrows
    allr = list(box_of.values()) + list(circle_of.values())
    allr += [pymupdf.Rect(x["rect"]) * M for x in paths + heads]
    allr += [r for t, r, size in spans if (len(t) == 1 and "A" <= t <= "X" and size < 7) or t in ("\u00d7", "!")]
    u = allr[0]
    for r in allr[1:]:
        u |= r
    pad = 8
    mp["viewBox"] = [round(u.x0 - pad, 1), round(u.y0 - pad, 1), round(u.width + 2 * pad, 1), round(u.height + 2 * pad, 1)]
    return recolour(page_art(page, "m0-"), COLOURS)


# ------------------------------------------------------------------ the pages
def main():
    maps = parse_tex()
    doc = pymupdf.open(PDF)
    keys = [f"{m['key']}:{a['from']}>{a['to']}" for m in maps for a in m["arrows"]] + [f"{m['key']}:final" for m in maps]
    assert len(set(keys)) == len(keys)
    for i, (mp, (slug, title, name, pno)) in enumerate(zip(maps, PAGES)):
        page = doc[pno]
        assert "Concept Map" in page.get_text(), pno
        svg = map_svg(mp, map_geometry(page, mp))
        other_slug, _, other_name, _ = PAGES[1 - i]
        other_href = f"/teaching/labs/maps/{other_slug}/"
        front = {
            "layout": "map-written", "title": title,
            "description": f"{name[0].upper() + name[1:]} from Math 163 Practice Worksheet 3, with room to write what each arrow means.",
            "robots": False, "mathjax": False, "compress_html": False, "ai_use": AI_USE, "hands_in": False, "hints": False,
            "lead": f'Here\'s {name} from Practice Worksheet 3, and {other_name} is on <a href="{other_href}">its own page</a>.',
            "worksheet": "/teaching/labs/worksheets/real-analysis.pdf", "practice_label": "Practice explaining",
            "other_name": other_name, "other_href": other_href,
        }
        config = dict(CONFIG, fileTitle=f"{title} concept map answers")
        out = MAPS_DIR / f"{slug}.html"
        out.write_text(page_text(front, svg, {"maps": [mp], "keys": keys, "config": config}, "tools/author/real_analysis_maps.py"),
                       encoding="utf-8")
        kinds = {k: sum(a[k] for a in mp["arrows"]) for k in ("fail", "both", "special")}
        print(f"wrote {out.relative_to(REPO)}: {len(mp['boxes'])} boxes, {len(mp['arrows'])} arrows "
              f"({kinds['fail']} failing, {kinds['both']} double-headed, {kinds['special']} dotted), "
              "every arrow joins the boxes the tikz names, in its style")


if __name__ == "__main__":
    main()
