# KaTeX migration: done 2026-12-15

Planned 2026-12-02, when the MATH 21100 concept map page was added with KaTeX; carried out
2026-12-15, after the real analysis concept maps had moved onto the same written-map engine and the
old matching engine (`map.js`, which re-measured its boxes after typesetting) had been deleted.
`tools/` is excluded from the site, so this file is not served.

## What changed

- `_includes/head.html` no longer loads MathJax on every page. It loads KaTeX 0.16.11 (CSS,
  `katex.min.js`, `contrib/auto-render.min.js`, from jsdelivr with SRI hashes) and
  `teaching/labs/engine/math.js` only when a layout includes it with `math=true`. The lab, applet
  and concept map layouts do; `default.html` does not, so the home, research, CV, pedagogy and
  mentoring pages load no mathematics at all. The `mathjax: false` front-matter switch is gone,
  and the map builds stopped writing it.
- `teaching/labs/engine/math.js` holds the one configuration: the delimiters MathJax had
  (`$$ $$`, `\[ \]`, `$ $`, `\( \)`), the ignored tags (`script`, `noscript`, `style`,
  `textarea`, `pre`, `code`, `option`) and `throwOnError: false`. It renders the whole page on
  `DOMContentLoaded` and defines `window.typesetMath(el, macros)` for what the engines write later.
  Deferred head scripts run before module scripts, so the function exists when an engine starts.
- The callers kept their shape: `lab.js`'s `typeset(node)`, the `typeset` hook `quiz.js` is handed,
  `applet.js`'s exported `typeset(el)` (still returns a promise) and `written.js`'s `typeset(el)`,
  which passes the map's macros. `_layouts/map-written.html` lost its own KaTeX tags and its
  `mathjax_ignore` classes.
- `engine/shell.css` lets a display formula scroll sideways inside its own box
  (`.shell-page .katex-display`), and lets it out again in print. `lab.css` gave `.lq-question` and
  `.lq-option` `min-width: 0`, so the quiz grid no longer stretches to the widest formula.
- `wave-fourier.html`: three `<option>` labels held LaTeX, which no typesetter can draw inside a
  native select; they are plain text now ("Fundamental, sin x", "Struck at x = π/4 (impulse)").
- `tools/test/dom-stub.mjs` stubs `window.typesetMath` instead of `window.MathJax`;
  `tools/build_labs.py`'s docstring, the comment in `_layouts/lab.html` and `tools/demo/lab-demo.html`
  were updated. `tools/demo/notation-mockup.html` still loads its own MathJax: it is a frozen record
  of a 2026-08 notation decision, not served, and its point is MathJax's behaviour.

## How it was checked

- Every math span in `teaching/labs/data/specs/*.json` (829) through `katex.renderToString` with
  `throwOnError: true`, in the macOS JavaScript shell: no failures. The commands are all standard
  (`\tfrac`, `\operatorname`, `\langle`, `\Bigl`, `\mathcal`, ...).
- All 13 pages (six labs with every gate solved through test mode, three applets, four maps)
  assembled from their layouts into a scratch site, served locally and loaded in headless Edge at
  1300px and 500px: no `.katex-error`, no LaTeX left unrendered outside code, no JavaScript errors,
  no MathJax. The map harness (`tools/test/written/`) passes, the engine suites pass (265 tests),
  and a lab and an applet were printed to PDF.
- At 500px no lab is wider than it was under MathJax, and two are narrower (newton 629 to 530px,
  runge 595 to 544px). What is still too wide is the pseudocode puzzle rows, which have nothing to do
  with the maths; see "Open and deferred" in `HANDOFF.md`.

## Not done

- KaTeX is fetched from jsdelivr, as MathJax was. Vendoring it under `teaching/labs/vendor/` would
  take the CSS, two scripts and the font files.
- `wave-fourier`'s governing equation is wider than a printed page, inside a box that scrolls
  (`.ap-eqn { overflow-x: auto }`), so print cuts it off. That was true under MathJax too.
