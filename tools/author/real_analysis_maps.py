"""The two concept maps of Math 163 Practice Worksheet 3 (Spring 2026), as written concept map pages.

Reads Dip's worksheet source, tools/author/source/practice-worksheet-3.tex (the instructions, the
Concept Inventory, the arrows with their styles, the benchmarks and the reflection question), and
the worksheet as printed, teaching/labs/worksheets/real-analysis.pdf (a copy of
Spring2026_Math163_Worksheet3.pdf from the course folder, which is also the PDF the pages link to).
The boxes, their labels and letters come from each map's PDF page; the arrows (the same arrows,
failing ones and all) are redrawn in the MATH 21100 maps' style and routed to keep clear of the boxes
and of each other. The pages are written to teaching/labs/maps/series.html and func-sequences.html
(layout map-written).

    python3 tools/author/real_analysis_maps.py        (about three and a half minutes; the routing is the slow part)

Needs pymupdf (the system python3 has it; ~/.venvs/labs does not). The build stops if a drawn arrow
does not join the two boxes the tikz names, if its colour or dash pattern is not the style the tikz
gives it, or if the counts of boxes, arrows, number circles or arrowheads disagree. It also stops if a
redrawn arrow runs through a box or a number circle sits on anything, and it reports how many pairs of
arrows still cross.

These pages replaced the matching exercise (layout map, engine/map/map.js, data/maps/*.json, all
deleted since) on 2026-12-15, at Dip's request that every concept map page look and work like the
MATH 21100 ones.
There are no hints yet; he will add them later.
"""

import math
import re
import sys
from pathlib import Path

import numpy as np
import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))

from writtenmap import (bracket, braces, dist_to_path, dist_to_rect, ends, map_svg, page_art,  # noqa: E402
                        page_text, recolour, tex_to_html, tex_to_runs)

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
# Every colour of the page through CSS. All the glyphs kept (labels, letters, the arrows' digits) take the
# ink colour, as on the MATH 21100 maps; the rest of the page is not drawn.
COLOURS = {"#000000": "currentColor", "#737373": "currentColor", "#ffffff": "var(--m2-paper)",
           "#fcffff": "var(--m2-paper)", "#fdfffd": "var(--m2-paper)", "#800000": "var(--m2-title)",
           "#b30000": "currentColor", "#cc6600": "currentColor"}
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
    letter_of = {L: pymupdf.Rect(*b["letter"][:2], b["letter"][0] + b["letter"][2], b["letter"][1] + b["letter"][3])
                 for L, b in mp["boxes"].items()}
    return {"box": box_of, "letter": letter_of, "circle": circle_of}


# ------------------------------------------------------------------ the arrows, redrawn
# The boxes and their labels are the worksheet's; the arrows are drawn here in the MATH 21100 maps'
# style (his request, 2026-12-15: "style the arrows ... in the same way as the 211 maps", "try not to
# overlap too much"). Both worksheets set box labels at 9pt, so the 211 sizes carry over unchanged.
LINE, BOX_LINE, CIRCLE_LINE, R = 1.2, 1.0, 0.8, 6.225
DASH, DOTS = "4.98 2.99", "1.2 2.2"
HEAD_LEN = 5.59
# the 211 arrowhead, pointing along +x with its tip at the origin
HEAD = [("M", (0, 0)), ("C", (-0.69, -0.18), (-3.70, -1.21), (-HEAD_LEN, -2.33)), ("L", (-HEAD_LEN, 2.33)),
        ("C", (-3.70, 1.21), (-0.69, 0.18), (0, 0))]
TIP_GAP, TAIL_GAP = 0.8, 1.5                     # from the box edge to an arrow's tip, and to its tail
BEND_STEP, BEND_MAX = 6, 132                      # bends tried, in units of the page
SPOTS = [0.5, 0.42, 0.58, 0.34, 0.66, 0.27, 0.73]  # where along an arrow its number circle may sit
PORTS = (-1, 0, 1)        # where in a box an end is aimed: its centre, or off it across the arrow's way in
SAMPLES = 32


def qpoint(q, t):
    (x0, y0), (cx, cy), (x2, y2) = q
    u = 1 - t
    return (u * u * x0 + 2 * u * t * cx + t * t * x2, u * u * y0 + 2 * u * t * cy + t * t * y2)


def qderiv(q, t):
    (x0, y0), (cx, cy), (x2, y2) = q
    return (2 * (1 - t) * (cx - x0) + 2 * t * (x2 - cx), 2 * (1 - t) * (cy - y0) + 2 * t * (y2 - cy))


def qpiece(q, t0, t1):
    """The quadratic Bezier that is the piece of q between t0 and t1."""
    a, d, k = qpoint(q, t0), qderiv(q, t0), (t1 - t0) / 2
    return (a, (a[0] + k * d[0], a[1] + k * d[1]), qpoint(q, t1))


def inside(p, r, m=0.0):
    return r.x0 - m <= p[0] <= r.x1 + m and r.y0 - m <= p[1] <= r.y1 + m


def bisect(f, lo, hi):
    """The t between lo and hi where f changes, f(lo) and f(hi) differing."""
    flo = f(lo)
    for _ in range(40):
        mid = (lo + hi) / 2
        if f(mid) == flo:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def back_off(q, t, dist, step):
    """The t, moving from t by step's sign, at which the curve is dist away from q(t) in a straight line."""
    p = qpoint(q, t)
    far = lambda s: (qpoint(q, s)[0] - p[0]) ** 2 + (qpoint(q, s)[1] - p[1]) ** 2 >= dist * dist
    return bisect(far, t, t + step)


def aim(r, port, dx, dy):
    """The point of box r an end is aimed at: the centre, or for port -1 or 1 a point off it, sideways to the
    direction (dx, dy) the arrow travels, so that arrows reaching one box from one side spread along its edge."""
    cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
    if abs(dx) >= abs(dy):
        return cx, cy + port * 0.3 * r.height
    return cx + port * 0.3 * r.width, cy


def candidate(a, b, geo, pa=0, pb=0):
    """The arrow a drawn with bend b: a quadratic Bezier aimed from a point of one box (port pa) to a point of
    the other (port pb), its control point pushed sideways by b, then cut at both boxes. None if it does not
    leave a box."""
    A, B = geo["box"][a["from"]], geo["box"][a["to"]]
    ddx, ddy = (B.x0 + B.x1 - A.x0 - A.x1) / 2, (B.y0 + B.y1 - A.y0 - A.y1) / 2
    ca, cb = aim(A, pa, ddx, ddy), aim(B, pb, ddx, ddy)
    dx, dy = cb[0] - ca[0], cb[1] - ca[1]
    length = math.hypot(dx, dy)
    n = (-dy / length, dx / length)
    q = (ca, ((ca[0] + cb[0]) / 2 + b * n[0], (ca[1] + cb[1]) / 2 + b * n[1]), cb)
    tail_gap = TIP_GAP if a["both"] else TAIL_GAP
    if inside(qpoint(q, 0.5), A, tail_gap) or inside(qpoint(q, 0.5), B, TIP_GAP):
        return None
    t0 = bisect(lambda t: inside(qpoint(q, t), A, tail_gap), 0, 0.5)
    t1 = bisect(lambda t: inside(qpoint(q, t), B, TIP_GAP), 0.5, 1)
    ts = np.linspace(t0, t1, SAMPLES)
    pts = np.array([qpoint(q, t) for t in ts])
    near = {L: np.hypot(np.maximum.reduce([r.x0 - pts[:, 0], np.zeros(len(pts)), pts[:, 0] - r.x1]),
                        np.maximum.reduce([r.y0 - pts[:, 1], np.zeros(len(pts)), pts[:, 1] - r.y1])) < 14
            for L, r in geo["box"].items()}
    mark = np.array(qpoint(q, back_off(q, t1, HEAD_LEN + 5, -(t1 - t0)))) if a["fail"] else None
    return {"b": b, "ports": (pa, pb), "q": q, "t0": t0, "t1": t1, "pts": pts, "near": near, "mark": mark}


def seg_dists(p, s0, s1):
    """Distances from each point of p (n, 2) to each segment s0[j]-s1[j], as an (n, m) array."""
    d = s1 - s0
    L2 = np.maximum((d ** 2).sum(1), 1e-9)
    t = np.clip(((p[:, None, :] - s0[None]) * d[None]).sum(2) / L2[None], 0, 1)
    proj = s0[None] + t[..., None] * d[None]
    return np.sqrt(((p[:, None, :] - proj) ** 2).sum(2))


def crossings(p, q):
    """How many segments of polyline p properly cross segments of polyline q."""
    a0, a1, b0, b1 = p[:-1, None], p[1:, None], q[None, :-1], q[None, 1:]
    cross = lambda o, u, v: (u[..., 0] - o[..., 0]) * (v[..., 1] - o[..., 1]) - (u[..., 1] - o[..., 1]) * (v[..., 0] - o[..., 0])
    d1, d2 = cross(a0, a1, b0), cross(a0, a1, b1)
    d3, d4 = cross(b0, b1, a0), cross(b0, b1, a1)
    return int(((d1 * d2 < 0) & (d3 * d4 < 0)).sum())


def rect_dist(p, r):
    return math.hypot(max(r.x0 - p[0], 0, p[0] - r.x1), max(r.y0 - p[1], 0, p[1] - r.y1))


def route(mp, geo):
    """Choose a bend for every arrow and a place on it for its number circle, so that no arrow runs through a
    box or a box's letter, no circle sits on a box, a letter, another circle or another arrow, and arrows cross
    and crowd each other as little as possible. Greedy passes over the arrows until nothing changes."""
    arrows, boxes, letters = mp["arrows"], geo["box"], geo["letter"]
    cands = {}
    for a in arrows:
        A, B = boxes[a["from"]], boxes[a["to"]]
        length = math.hypot((A.x0 + A.x1 - B.x0 - B.x1) / 2, (A.y0 + A.y1 - B.y0 - B.y1) / 2)
        bends = [b for b in range(-BEND_MAX, BEND_MAX + 1, BEND_STEP) if abs(b) <= 0.75 * length]
        cands[a["n"]] = [c for c in (candidate(a, b, geo, pa, pb) for b in bends for pa in PORTS for pb in PORTS) if c]
        for c in cands[a["n"]]:            # what a curve costs on its own, whatever the other arrows do
            inner = c["pts"][2:-2]
            hits = sum(inside(p, r, 3) for p in inner for L, r in boxes.items() if L not in (a["from"], a["to"]))
            hits += sum(inside(p, boxes[L]) for p in inner for L in (a["from"], a["to"]))
            marks = sum(inside(p, r, 2) for p in c["pts"] for r in letters.values())
            if c["mark"] is not None:      # the cross on a failing arrow, clear of every box and letter
                marks += sum(rect_dist(c["mark"], r) < 4 for r in letters.values())
                hits += sum(rect_dist(c["mark"], r) < 2 for r in boxes.values())
            c.update(box_hits=hits, letter_hits=marks,
                     alone=80 * hits + 40 * marks + 0.1 * abs(c["b"]) + 3 * (abs(c["ports"][0]) + abs(c["ports"][1])))
        # nothing that runs through a box is worth trying
        floor = min(c["alone"] for c in cands[a["n"]])
        cands[a["n"]] = [c for c in cands[a["n"]] if c["alone"] < floor + 60]
    pick = {a["n"]: (min(cands[a["n"]], key=lambda c: (c["alone"], abs(c["b"]))), 0.5) for a in arrows}

    def circle_at(c, s):
        return np.array(qpoint(c["q"], c["t0"] + s * (c["t1"] - c["t0"])))

    def costs(a, c, s, detail=False):
        """The cost of drawing a with curve c and its circle at s, given every other arrow's current pick."""
        me, pts, centre = a["n"], c["pts"], circle_at(c, s)
        total, crosses, crowd, circle_clash = c["alone"], 0, 0, 0
        for o in arrows:
            if o["n"] == me:
                continue
            oc, os_ = pick[o["n"]]
            shared = {a["from"], a["to"]} & {o["from"], o["to"]}
            near_shared = lambda cc: np.logical_or.reduce([cc["near"][L] for L in shared]) if shared else np.zeros(SAMPLES, bool)
            crosses += crossings(pts, oc["pts"])
            # running alongside each other, except where both close in on a box they share
            mine, theirs = pts[~near_shared(c)], oc["pts"][~near_shared(oc)]
            if len(mine) > 1 and len(theirs) > 1:
                crowd += int((seg_dists(mine, theirs[:-1], theirs[1:]).min(1) < 4).sum())
            other_centre = circle_at(oc, os_)
            # my circle against their arrow and their circle; my arrow against their circle
            if seg_dists(centre[None], oc["pts"][:-1], oc["pts"][1:]).min() < R + 3:
                circle_clash += 1
            if np.hypot(*(centre - other_centre)) < 2 * R + 3:
                circle_clash += 2
            if seg_dists(other_centre[None], pts[:-1], pts[1:]).min() < R + 3:
                circle_clash += 1
            for end, tip in ((a["to"], pts[-1]), (a["from"], pts[0])):
                for oend, otip in ((o["to"], oc["pts"][-1]), (o["from"], oc["pts"][0])):
                    if end == oend:          # two arrows meeting one box: their ends well apart
                        gap = np.hypot(*(tip - otip))
                        crowd += 80 if gap < 6 else 25 if gap < 10 else 8 if gap < 16 else 0
            for m, other in ((c["mark"], oc["pts"]), (oc["mark"], pts)):
                if m is not None and seg_dists(m[None], other[:-1], other[1:]).min() < 4:
                    circle_clash += 1
        on_box = sum(rect_dist(centre, r) < R + 2 for r in boxes.values())
        on_letter = sum(rect_dist(centre, r) < R + 1.5 for r in letters.values())
        total += 30 * crosses + 4 * crowd + 50 * circle_clash + 100 * on_box + 60 * on_letter + 3 * abs(s - 0.5)
        if detail:
            return {"crossings": crosses, "circle_clash": circle_clash + on_box + on_letter, "box_hits": c["box_hits"],
                    "letter_hits": c["letter_hits"]}
        return total

    def settle(order):
        for _ in range(8):
            changed = False
            for a in order:
                shortlist = sorted(cands[a["n"]], key=lambda c: costs(a, c, pick[a["n"]][1]))[:8]
                best = min(((c, s) for c in shortlist for s in SPOTS),
                           key=lambda cs: (round(costs(a, *cs), 6), abs(cs[0]["b"]), abs(cs[0]["ports"][0]) + abs(cs[0]["ports"][1]), abs(cs[1] - 0.5)))
                if best[0] is not pick[a["n"]][0] or best[1] != pick[a["n"]][1]:
                    pick[a["n"]], changed = best, True
            if not changed:
                break
        return sum(costs(a, *pick[a["n"]]) for a in arrows)

    # Greedy passes settle on a different layout depending on which arrow moves first, so try a few
    # orders from the same straight start and keep the cheapest layout.
    start, best_total, best_pick = dict(pick), None, None
    length = lambda a: -np.hypot(*(cands[a["n"]][0]["pts"][-1] - cands[a["n"]][0]["pts"][0]))
    for order in (arrows, arrows[::-1], sorted(arrows, key=length)):
        pick.clear(); pick.update(start)
        total = settle(order)
        if best_total is None or total < best_total - 1e-6:
            best_total, best_pick = total, dict(pick)
    pick.clear(); pick.update(best_pick)
    report = {a["n"]: costs(a, *pick[a["n"]], detail=True) for a in arrows}
    return pick, report


def head_d(tip, direction):
    ang = math.atan2(direction[1], direction[0])
    cs, sn = math.cos(ang), math.sin(ang)
    pt = lambda p: f"{tip[0] + p[0] * cs - p[1] * sn:.2f} {tip[1] + p[0] * sn + p[1] * cs:.2f}"
    return " ".join(cmd + " " + " ".join(pt(p) for p in ps) for cmd, *ps in HEAD) + " Z"


def draw_arrow(a, c, s):
    """The SVG of one arrow and the data the engine needs for it: the line (stopping inside the heads), the
    heads, the mark on a failing arrow, and the number circle."""
    q, t0, t1 = c["q"], c["t0"], c["t1"]
    tip, tail = qpoint(q, t1), qpoint(q, t0)
    e1 = back_off(q, t1, 0.7 * HEAD_LEN, -(t1 - t0))
    e0 = back_off(q, t0, 0.7 * HEAD_LEN, t1 - t0) if a["both"] else t0
    p0, pc, p2 = qpiece(q, e0, e1)
    d = f"M{p0[0]:.2f} {p0[1]:.2f} Q{pc[0]:.2f} {pc[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}"
    heads = [head_d(tip, qderiv(q, t1))]
    if a["both"]:
        dv = qderiv(q, t0)
        heads.append(head_d(tail, (-dv[0], -dv[1])))
    dash = f' stroke-dasharray="{DASH}"' if a["fail"] else f' stroke-dasharray="{DOTS}"' if a["special"] else ""
    svg = (f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{LINE}"{dash}/>'
           + "".join(f'<path d="{h}" fill="currentColor" stroke="none"/>' for h in heads))
    if a["fail"]:                        # the cross the worksheet puts on a relationship that fails
        m = qpoint(q, back_off(q, t1, HEAD_LEN + 5, -(t1 - t0)))
        k = 2.4
        svg += (f'<path d="M{m[0] - k:.2f} {m[1] - k:.2f} L{m[0] + k:.2f} {m[1] + k:.2f} M{m[0] - k:.2f} {m[1] + k:.2f} '
                f'L{m[0] + k:.2f} {m[1] - k:.2f}" fill="none" stroke="currentColor" stroke-width="{LINE}"/>')
    centre = qpoint(q, t0 + s * (t1 - t0))
    a.update({"d": d, "head": " ".join(heads), "cx": round(centre[0], 2), "cy": round(centre[1], 2), "r": R})
    a.pop("kind", None)
    return svg, centre


def map_art(page, mp, geo, pick):
    """The map as SVG: the arrows, then the boxes over their ends, the labels and letters (the worksheet's own
    glyphs), and the number circles on top with the worksheet's digits moved onto them."""
    art = recolour(page_art(page, "m0-"), COLOURS)
    defs = re.search(r"<defs>.*?</defs>", art, re.S).group(0)
    glyphs = re.findall(r"<use [^>]*/>", art)
    # the worksheet's crosses and exclamation mark belonged to its arrows, which are not drawn
    glyphs = [u for u in glyphs if "matrix(" in u and not re.search(r'data-text="(&#x00d7;|\u00d7|!)"', u)]
    at = lambda u: tuple(float(v) for v in re.search(r'matrix\(([^)]*)\)', u).group(1).split(",")[4:6])
    keep = [u for u in glyphs if any(inside(at(u), r, 1) for r in list(geo["box"].values()) + list(geo["letter"].values()))]
    lines, circles = [], []
    for a in mp["arrows"]:
        c, s = pick[a["n"]]
        svg, centre = draw_arrow(a, c, s)
        lines.append(svg)
        old = geo["circle"][a["n"]]
        dx, dy = centre[0] - (old.x0 + old.x1) / 2, centre[1] - (old.y0 + old.y1) / 2
        digits = [u for u in glyphs if re.search(r'data-text="\d"', u) and inside(at(u), old, 1)]
        moved = [re.sub(r"matrix\(([^)]*)\)", lambda m: "matrix(" + ",".join(m.group(1).split(",")[:4] + [
            f"{at(u)[0] + dx:.3f}", f"{at(u)[1] + dy:.3f}"]) + ")", u) for u in digits]
        circles.append(f'<circle cx="{centre[0]:.2f}" cy="{centre[1]:.2f}" r="{R}" stroke="currentColor" '
                       f'stroke-width="{CIRCLE_LINE}" style="fill:var(--m2-paper)"/>' + "".join(moved))
    used = set(re.findall(r'href="#([^"]+)"', "".join(keep + circles)))
    defs = "<defs>" + "".join(p for p in re.findall(r"<path [^>]*/>", defs) if re.search(r'id="([^"]+)"', p).group(1) in used) + "</defs>"
    boxes = "".join(f'<rect x="{r.x0:.2f}" y="{r.y0:.2f}" width="{r.width:.2f}" height="{r.height:.2f}" rx="2" '
                    f'stroke="currentColor" stroke-width="{BOX_LINE}" style="fill:var(--m2-paper)"/>' for r in geo["box"].values())
    # crop to everything drawn
    xs, ys = [], []
    for r in list(geo["box"].values()) + list(geo["letter"].values()):
        xs += [r.x0, r.x1]; ys += [r.y0, r.y1]
    for a in mp["arrows"]:
        c, _ = pick[a["n"]]
        xs += list(c["pts"][:, 0]); ys += list(c["pts"][:, 1])
        xs += [a["cx"] - R, a["cx"] + R]; ys += [a["cy"] - R, a["cy"] + R]
    pad = 8
    mp["viewBox"] = [round(min(xs) - pad, 1), round(min(ys) - pad, 1), round(max(xs) - min(xs) + 2 * pad, 1), round(max(ys) - min(ys) + 2 * pad, 1)]
    return defs + "".join(lines) + boxes + "".join(keep) + "".join(circles)


# ------------------------------------------------------------------ the pages
def main():
    maps = parse_tex()
    doc = pymupdf.open(PDF)
    keys = [f"{m['key']}:{a['from']}>{a['to']}" for m in maps for a in m["arrows"]] + [f"{m['key']}:final" for m in maps]
    assert len(set(keys)) == len(keys)
    for i, (mp, (slug, title, name, pno)) in enumerate(zip(maps, PAGES)):
        page = doc[pno]
        assert "Concept Map" in page.get_text(), pno
        geo = map_geometry(page, mp)
        pick, report = route(mp, geo)
        bad = {n: r for n, r in report.items() if r["box_hits"] or r["circle_clash"]}
        assert not bad, (slug, "arrows through a box or circles on something", bad)
        svg = map_svg(mp, map_art(page, mp, geo, pick))
        other_slug, _, other_name, _ = PAGES[1 - i]
        other_href = f"/teaching/labs/maps/{other_slug}/"
        front = {
            "layout": "map-written", "title": title,
            "description": f"{name[0].upper() + name[1:]} from Math 163 Practice Worksheet 3, with room to write what each arrow means.",
            "robots": False, "compress_html": False, "ai_use": AI_USE, "hands_in": False, "hints": False,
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
        crossing = sum(r["crossings"] for r in report.values()) // 2
        grazing = sorted(n for n, r in report.items() if r["letter_hits"])
        print(f"  redrawn: no arrow through a box, no circle on anything, {crossing} pair(s) of arrows crossing"
              + (f", arrows {grazing} pass a box's letter" if grazing else ""))
        print("  bends: " + ", ".join(f"{a['n']}:{pick[a['n']][0]['b']}" for a in mp["arrows"] if pick[a["n"]][0]["b"]))


if __name__ == "__main__":
    main()
