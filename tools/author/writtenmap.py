"""Shared pieces of the written concept map builds.

A written concept map page (layout map-written, engine teaching/labs/engine/map/written.js)
is front matter, the map drawing as inline SVG, and the map's data as JSON. Each worksheet
has its own build, which reads the worksheet's LaTeX source and its PDF:

    tools/author/real_analysis_maps.py      Math 163 Practice Worksheet 3, in this repo
    Working/oral_exam/concept_maps/web/build_web.py
                                            MATH 21100, in that course folder, since its
                                            source holds the answer key

Both import this module for the TeX conversions, the PDF geometry and the page writer.
Needs pymupdf.
"""

import html
import json
import re

import pymupdf


# ------------------------------------------------------------------ TeX
def braces(s, i):
    """Return (content, index after) of the {..} group that opens at s[i]."""
    assert s[i] == "{", (s[i:i + 40])
    depth, j = 0, i
    while True:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1


def bracket(s, i):
    """Optional argument [..] that may contain braces and math."""
    assert s[i] == "["
    depth, j = 0, i + 1
    while True:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "]" and depth == 0:
            return s[i + 1:j], j + 1
        j += 1


# text commands with one argument: the HTML around it
TEXT_COMMANDS = (
    ("\\textbf", "<strong>", "</strong>"),
    ("\\texttt", "<code>", "</code>"),
    ("\\textit", "<em>", "</em>"),
    ("\\emph", "<em>", "</em>"),
    ("\\alert", '<strong class="m2-fail-text">', "</strong>"),
    ("\\mbox", "", ""),
    ("\\text", "", ""),
)


def text_to_html(t):
    t = re.sub(r"\s+", " ", t)
    out, i = [], 0
    while i < len(t):
        for cmd, before, after in TEXT_COMMANDS:
            if t.startswith(cmd + "{", i):
                inner, j = braces(t, i + len(cmd))
                out.append(before + tex_to_html(inner) + after)
                i = j
                break
        else:
            if t.startswith("\\textcolor{", i):
                colour, j = braces(t, i + len("\\textcolor"))
                inner, j = braces(t, j)
                cls = "m2-special-text" if colour.startswith("orange") else "m2-fail-text" if colour.startswith("red") else None
                body = tex_to_html(inner)
                out.append(f'<span class="{cls}">{body}</span>' if cls else body)
                i = j
                continue
            if t.startswith("\\enspace", i):
                out.append(" "); i += len("\\enspace"); continue
            if t.startswith("\\ ", i):
                out.append(" "); i += 2; continue
            if t.startswith("--", i):
                out.append("–"); i += 2; continue
            if t[i] == "~":
                out.append(" "); i += 1; continue
            if t[i] == "\\":
                raise ValueError("unhandled text command: " + t[i:i + 30])
            out.append(html.escape(t[i], quote=False)); i += 1
    return "".join(out)


def tex_to_html(s):
    """Text with $..$, \\[..\\] and gather* into HTML for KaTeX auto-render."""
    out, i = [], 0
    while i < len(s):
        if s.startswith("\\[", i):
            j = s.index("\\]", i)
            out.append(html.escape("$$" + s[i + 2:j].strip() + "$$", quote=False)); i = j + 2
        elif s.startswith("\\begin{gather*}", i):
            j = s.index("\\end{gather*}", i)
            body = s[i + len("\\begin{gather*}"):j].strip()
            # narrow screens: one formula per line, in place of the PDF's two rows
            body = re.sub(r",\s*\\qquad\s*", r", \\\\ ", body).replace("\\\\ \\\\", "\\\\")
            out.append(html.escape("$$\\begin{gathered}" + body + "\\end{gathered}$$", quote=False))
            i = j + len("\\end{gather*}")
        elif s[i] == "$":
            j = s.index("$", i + 1)
            out.append(html.escape("$" + s[i + 1:j] + "$", quote=False)); i = j + 1
        else:
            j = i
            while j < len(s) and s[j] != "$" and not s.startswith("\\[", j) and not s.startswith("\\begin{gather*}", j):
                # skip over braces of text commands so a $ inside them stays with them
                if s[j] == "{":
                    _, j = braces(s, j)
                    continue
                j += 1
            out.append(text_to_html(s[i:j])); i = j
    return "".join(out).strip()


def tex_to_runs(s, symbols, flag=""):
    """Runs of plain text for the Word export, which cannot use KaTeX: [text, flags] with flags
    "i" (italic), "s" (subscript) and "p" (superscript). symbols maps the TeX commands that occur
    in the worksheet's titles, hints and final questions to characters; any other command stops."""
    runs = []

    def add(t, f=""):
        f = "".join(sorted(set(flag + f)))
        if runs and runs[-1][1] == f:
            runs[-1][0] += t
        else:
            runs.append([t, f])

    def math(m, sub=""):
        i = 0
        while i < len(m):
            c = m[i]
            if c == "\\" and m[i + 1] in "{}":
                add(m[i + 1], sub); i += 2
                continue
            if c == "\\":
                cmd = re.match(r"\\[A-Za-z]+", m[i:]).group(0)
                if cmd not in symbols:
                    raise ValueError("no plain form for " + cmd)
                i += len(cmd)
                if cmd == "\\lvert":
                    while i < len(m) and m[i] == " ":
                        i += 1
                if cmd == "\\rvert" and runs and runs[-1][0].endswith(" "):
                    runs[-1][0] = runs[-1][0].rstrip(" ")
                add(symbols[cmd], sub)
                continue
            if c in "_^":
                if m[i + 1] == "{":
                    inner, j = braces(m, i + 1)
                else:
                    inner, j = m[i + 1], i + 2
                math(inner, "s" if c == "_" else "p")
                i = j
                continue
            if c in "{}":
                raise ValueError("no plain form for " + m)
            if c.isalpha():
                add(c, "i" + sub)
            else:
                add({"'": "′", "-": "−"}.get(c, c), sub)
                if c == "," and i + 1 < len(m) and m[i + 1] != " ":
                    add(" ", sub)
            i += 1

    i = 0
    while i < len(s):
        if s.startswith("\\mbox{", i):
            inner, j = braces(s, i + len("\\mbox"))
            for t, f in tex_to_runs(inner, symbols):
                add(t, f)
            i = j
        elif s.startswith("\\emph{", i) or s.startswith("\\textit{", i):
            inner, j = braces(s, s.index("{", i))
            for t, f in tex_to_runs(inner, symbols, "i"):
                add(t, f)
            i = j
        elif s.startswith("--", i):
            add("–"); i += 2
        elif s[i] == "~":
            add(" "); i += 1
        elif s[i] == "$":
            j = s.index("$", i + 1)
            math(s[i + 1:j]); i = j + 1
        elif s[i] == "\\":
            raise ValueError("no plain form for " + s[i:i + 30])
        else:
            add("’" if s[i] == "'" else s[i]); i += 1
    for t, _ in runs:
        assert not set(t) & set("\\$_^"), (s, runs)
    return runs


# ------------------------------------------------------------------ PDF geometry
def segs_to_d(items, M):
    d, last = [], None
    for it in items:
        if it[0] == "l":
            p, q = it[1] * M, it[2] * M
            if last is None or abs(p.x - last.x) > 0.01 or abs(p.y - last.y) > 0.01:
                d.append(f"M{p.x:.2f} {p.y:.2f}")
            d.append(f"L{q.x:.2f} {q.y:.2f}"); last = q
        elif it[0] == "c":
            p, c1, c2, q = (x * M for x in it[1:5])
            if last is None or abs(p.x - last.x) > 0.01 or abs(p.y - last.y) > 0.01:
                d.append(f"M{p.x:.2f} {p.y:.2f}")
            d.append(f"C{c1.x:.2f} {c1.y:.2f} {c2.x:.2f} {c2.y:.2f} {q.x:.2f} {q.y:.2f}"); last = q
        else:
            raise ValueError(it[0])
    return " ".join(d)


def seg_dist(c, p, q):
    dx, dy = q.x - p.x, q.y - p.y
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0, min(1, ((c.x - p.x) * dx + (c.y - p.y) * dy) / L2))
    return abs(c - pymupdf.Point(p.x + t * dx, p.y + t * dy))


def dist_to_path(c, items, M):
    """Distance from c to the path (lines exactly, curves as 200-piece polylines)."""
    best = float("inf")
    for it in items:
        if it[0] == "l":
            best = min(best, seg_dist(c, it[1] * M, it[2] * M))
        else:
            p0, p1, p2, p3 = (x * M for x in it[1:5])
            prev = p0
            for i in range(1, 201):
                t = i / 200; u = 1 - t
                q = pymupdf.Point(u**3 * p0.x + 3 * u * u * t * p1.x + 3 * u * t * t * p2.x + t**3 * p3.x,
                                  u**3 * p0.y + 3 * u * u * t * p1.y + 3 * u * t * t * p2.y + t**3 * p3.y)
                best = min(best, seg_dist(c, prev, q)); prev = q
    return best


def ends(items, M):
    first, last = items[0], items[-1]
    return first[1] * M, (last[2] if last[0] == "l" else last[4]) * M


def dist_to_rect(p, r):
    dx = max(r.x0 - p.x, 0, p.x - r.x1)
    dy = max(r.y0 - p.y, 0, p.y - r.y1)
    return (dx * dx + dy * dy) ** 0.5


def page_art(page, prefix):
    """The whole PDF page as SVG markup, without the outer <svg>, with its ids made unique by prefix."""
    svg = page.get_svg_image()
    inner = svg[svg.index(">", svg.index("<svg")) + 1:svg.rindex("</svg>")]
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}{m.group(1)}"', inner)
    inner = re.sub(r'(xlink:href|href)="#([^"]+)"', lambda m: f'{m.group(1)}="#{prefix}{m.group(2)}"', inner)
    return re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{prefix}{m.group(1)})", inner)


def recolour(inner, colours):
    """Every fill and stroke colour of the drawing through CSS, so it follows the site's light and dark
    themes. colours maps a lowercase hex colour to "currentColor" (written as the attribute) or to a
    var(...) (written as a style, since a presentation attribute cannot take one). Stops on a colour
    that has no entry."""
    assert ' style="' not in inner

    def tag(m):
        t, styles = m.group(0), []

        def attr(a):
            prop, hexv = a.group(1), a.group(2).lower()
            assert hexv in colours, f"the drawing uses {hexv}, which has no CSS colour"
            if colours[hexv] == "currentColor":
                return f' {prop}="currentColor"'
            styles.append(f"{prop}:{colours[hexv]}")
            return "\x00" if len(styles) == 1 else ""

        t = re.sub(r' (fill|stroke)="(#[0-9a-fA-F]{6})"', attr, t)
        return t.replace("\x00", ' style="' + ";".join(styles) + '"')

    return re.sub(r"<[a-zA-Z][^>]*>", tag, inner)


def map_svg(mp, art):
    """The map drawing of one page. Its ids end in 0, since a page's data holds its one map at index 0."""
    x, y, w, h = mp["viewBox"]
    return (f'<svg class="map" id="map-0" viewBox="{x} {y} {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-label="{html.escape(mp["title"])}">\n'
            f'<defs><mask id="mask-0" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}"></mask></defs>\n'
            f'<g class="artwrap"><g id="art-0">{art}</g></g>\n'
            f'<g class="focus" style="display:none"><use href="#art-0" xlink:href="#art-0" mask="url(#mask-0)"/></g>\n'
            f'<g class="marks"></g><g class="hl"></g><g class="hit"></g>\n</svg>')


# ------------------------------------------------------------------ the page
def page_text(front, svg, data, generator):
    """The page file: front matter (strings JSON-quoted, which YAML reads as double-quoted scalars;
    None leaves the key out), then the drawing and the data in one raw block so Liquid leaves them alone."""
    lines = ["---"]
    for k, v in front.items():
        if v is None:
            continue
        lines.append(f"{k}: " + (str(v).lower() if isinstance(v, bool) else json.dumps(v, ensure_ascii=False)))
    lines.append("---")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    for chunk in (svg, payload):
        assert "{%" not in chunk and "%}" not in chunk and "<!--" not in chunk
    return ("\n".join(lines) + "\n{% raw %}\n"
            f"<!-- Generated by {generator}. Do not edit by hand. -->\n"
            f"{svg}\n"
            f'<script type="application/json" id="cm-data">{payload}</script>\n'
            "{% endraw %}\n")
