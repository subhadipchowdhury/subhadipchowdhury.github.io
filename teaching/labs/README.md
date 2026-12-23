# teaching/labs

Two kinds of page live here, all reached from the catalogue at
`/teaching/labs/`. No front matter on this file, so Jekyll copies it verbatim
rather than rendering it as a page.

| Kind | What it is | Where |
|---|---|---|
| Applet | One page to play with. Nothing to hand in, nothing gated. | `applets/<course>/<name>.html` |
| Concept map | A worksheet's map with its arrows drawn and numbered, as printed; write what each arrow means. Every map page uses the layout `map-written` and the engine `engine/map/written.js`. The pages are generated from their worksheets: `series` and `func-sequences` by `tools/author/real_analysis_maps.py`, `interpolation-quadrature` and `nonlinear-ivp` by a build in the MATH 21100 course folder (see `HANDOFF.md`). | `maps/<name>.html` |

A page file is front matter only, or front matter plus its own markup for an
applet, or, for a concept map, front matter plus the map drawing and its data.
Everything else is either engine code or generated data.

## Layout

    index.html            the catalogue; one self-contained file, `cat-` prefix
    applets/<course>/     applet pages, one directory per course
    maps/                 concept map pages

    engine/
      shell.css           the standalone page shell both kinds load first
      math.js             KaTeX's configuration and window.typesetMath, loaded by
                          _includes/head.html on every applet and map page
      map/                written.js, written.css, and map.css for the shared .cm- classes
      applet/             applet.js, applet.css

    notebooks/            the numerical analysis, DE and intro notebooks
    worksheets/           the concept map worksheets as PDFs, linked from the map pages
    vendor/               pinned third-party code; see vendor/README.md

`notebooks/` is in `_config.yml`'s exclude list. Colab opens a notebook from its
GitHub blob URL, not from this site, and no page links one.

## Building and checking

The build for the real analysis maps lives in `tools/`, which is also excluded
from the site. See `HANDOFF.md` at the repo root for the pipeline and the
editorial rules.
