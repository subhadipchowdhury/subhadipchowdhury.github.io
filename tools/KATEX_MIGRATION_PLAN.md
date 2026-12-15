# Plan: replace MathJax with KaTeX across the site

Written 2026-12-02, when the MATH 21100 concept map page was added with KaTeX. Not started.
`tools/` is excluded from the site, so this file is not served.

## Where MathJax is used now

Loaded on every page of the site, though only the labs have any mathematics.

- `_includes/head.html`, lines 25 to 35: the `window.MathJax` configuration (delimiters `$ $`,
  `\( \)`, `$$ $$`, `\[ \]`; skips `script`, `noscript`, `style`, `textarea`, `pre`, `code`) and
  `mathjax@3/es5/tex-mml-chtml.js` from jsdelivr, unpinned (`@3`). Every layout includes this
  file, so the home page, research, CV, pedagogy and mentoring pages load MathJax with nothing
  to typeset.
- `teaching/labs/engine/lab/lab.js`, line 780: `MathJax.typesetPromise([node])` for the briefs
  and quiz text written after load.
- `teaching/labs/engine/lab/quiz.js`, line 24: the `typeset(node)` hook it is handed.
- `teaching/labs/engine/map/map.js`, lines 40, 223 and 401: `typeset(target)`, and node boxes are
  measured again after MathJax finishes, since typesetting changes their size. No page has used
  this engine since 2026-12-15; deleting it (with `_layouts/map.html` and `data/maps/`) takes it
  out of this plan.
- `teaching/labs/engine/applet/applet.js`, lines 96 to 110: `typeset(el)`, which waits for
  `MathJax.startup.promise` if MathJax has not arrived.
- `_layouts/lab.html`, line 13: a comment that names MathJax.
- `tools/build_labs.py`, line 90: `render_markdown` lifts every math span out before markdown
  and puts it back, so that MathJax sees it unchanged. The same is needed for KaTeX; only the
  docstring names MathJax.
- `tools/test/dom-stub.mjs`, lines 328 and 335: the test DOM stubs `window.MathJax` as null.
- `tools/demo/lab-demo.html`, `map-demo.html`, `notation-mockup.html`: design demos.

Content with mathematics (count of opening delimiters, from a grep):

| File | Delimiters |
|---|---|
| `teaching/labs/data/maps/series.json` (no page reads it) | 102 |
| `teaching/labs/data/maps/func-sequences.json` (no page reads it) | 101 |
| `teaching/labs/data/specs/newton.json` | 18 |
| `teaching/labs/data/specs/adaptive-quadrature.json` | 12 |
| `teaching/labs/data/specs/splines.json` | 10 |
| `teaching/labs/data/specs/step-size.json` | 10 |
| `teaching/labs/data/specs/least-squares.json` | 8 |
| `teaching/labs/data/specs/runge.json` | 6 |
| `teaching/labs/applets/de/wave-fourier.html` | 28 |
| `teaching/labs/applets/de/wave-forced.html` | 15 |
| `teaching/labs/applets/de/heat-forced-3d.html` | 9 |

`pedagogy/gradebook/mastery-gradebook.html` matches a dollar-sign grep only through regular
expressions in its script, not mathematics.

Every concept map page (layout `map-written`, engine `engine/map/written.js`) already uses KaTeX
0.16.11 with auto-render, sets `mathjax: false` so that `head.html` does not load MathJax for it,
and marks its root `mathjax_ignore`. That covers both MATH 21100 maps and, since 2026-12-15, both
real analysis maps.

## Steps

1. Check the content under KaTeX before changing any code. Collect every math span from the
   files in the table (and from `tools/author` sources, if the data is regenerated from them),
   render each with `katex.renderToString(..., {throwOnError: true})` in a scratch page opened in
   headless Edge (Node is not installed on the office Mac), and list the failures. Expect few:
   KaTeX lacks some MathJax extensions (`\require`, `\bbox`, some `\begin{...}` environments) and
   is stricter about `\text` with math inside. Fix the sources, or define macros.
2. `head.html`: replace the MathJax block with KaTeX's CSS, `katex.min.js` and
   `contrib/auto-render.min.js`, pinned to one version with integrity hashes, and the same four
   delimiters and ignored tags. Load it only where a page asks for it (front matter `math: true`,
   set by the lab, map and applet layouts), so that pages without mathematics load nothing.
   Remove the `mathjax: false` switch once nothing loads MathJax.
3. One shared `typeset(el)` in the engine (for example `engine/typeset.js`) that calls
   `renderMathInElement(el, options)` and returns a resolved promise, so the callers in `lab.js`,
   `quiz.js`, `map.js` and `applet.js` keep their shape. KaTeX renders synchronously, but its
   fonts arrive later: `map.js` should measure node boxes again after `document.fonts.ready`.
4. Update `tools/test/dom-stub.mjs` (stub `renderMathInElement`), the `build_labs.py` docstring,
   the comment in `_layouts/lab.html` and, if they are kept, the three demos.
5. Test: the suite in `tools/test/`, then every lab, map and applet page in light and dark mode,
   at desktop and phone widths, with particular attention to the map node sizes and to math
   inside buttons, chips and the reveal panels. Print one page of each kind.
6. Then `_layouts/map-written.html` can drop its own KaTeX tags and its `mathjax_ignore` class.
   Each map's macros (`\P`, `\dint`, `\unifto` and others) stay in its page data.
