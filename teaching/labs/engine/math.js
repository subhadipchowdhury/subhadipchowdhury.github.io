/*
 * Mathematics on the lab, applet and concept map pages: KaTeX with its auto-render extension.
 *
 * _includes/head.html loads KaTeX, auto-render and this file, deferred and in that order, on every
 * page whose layout includes it with math=true. Deferred scripts in the head run before any module
 * script in the body, so window.typesetMath exists by the time an engine starts. This file renders
 * the whole page once the document has been parsed, which covers mathematics written into the
 * markup; an engine calls window.typesetMath(el) for what it writes later, with its own macros if it
 * has any. If KaTeX never arrives (a CDN failure), typesetMath does nothing and the LaTeX source
 * stays visible.
 *
 * The delimiters are the ones MathJax was configured with until 2026-12-15, so no content changed.
 */
(function () {
  var OPTIONS = {
    delimiters: [
      { left: "$$", right: "$$", display: true },
      { left: "\\[", right: "\\]", display: true },
      { left: "$", right: "$", display: false },
      { left: "\\(", right: "\\)", display: false }
    ],
    ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "option"],
    throwOnError: false
  };

  window.typesetMath = function (el, macros) {
    if (!el || !window.renderMathInElement) return;
    window.renderMathInElement(el, macros ? Object.assign({}, OPTIONS, { macros: macros }) : OPTIONS);
  };

  document.addEventListener("DOMContentLoaded", function () {
    window.typesetMath(document.body);
  });
})();
