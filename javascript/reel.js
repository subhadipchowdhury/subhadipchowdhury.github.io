/* A reel: one slide at a time, with a button for each slide (.reel__chip,
   a named chip on /pedagogy/gradebook/, a thumbnail on the Photos page),
   arrows to step through, and a count. Styled under REEL in
   css/stylesheet.scss.

   The controls (.reel__bar, and anything marked data-reel-controls) stay
   hidden without this file, and every slide shows in turn. With it, one
   slide shows at a time. On the gradebook the chips name the groups, so
   the slides' headings are hidden from sight but kept for screen readers
   and for links: a link to anything in a slide opens that slide. */

document.addEventListener("DOMContentLoaded", function () {
  Array.prototype.forEach.call(document.querySelectorAll(".reel"), function (reel) {
    var controls = reel.querySelectorAll(".reel__bar, [data-reel-controls]");
    var slides = reel.querySelectorAll(".reel__slide");
    var chips = reel.querySelectorAll(".reel__chip");
    var arrows = reel.querySelectorAll(".reel__arrow");
    var count = reel.querySelector(".reel__count");
    var current = 0;

    if (!controls.length || slides.length < 2) {
      return;
    }

    function show(index) {
      current = Math.max(0, Math.min(slides.length - 1, index));

      Array.prototype.forEach.call(slides, function (slide, k) {
        slide.hidden = k !== current;
      });

      Array.prototype.forEach.call(chips, function (chip) {
        chip.setAttribute("aria-pressed", String(Number(chip.getAttribute("data-slide")) === current));
      });

      Array.prototype.forEach.call(arrows, function (arrow) {
        var step = Number(arrow.getAttribute("data-step"));
        arrow.disabled = current + step < 0 || current + step > slides.length - 1;
      });

      if (count) {
        count.textContent = (current + 1) + " / " + slides.length;
      }
    }

    // Opens the slide holding the element the address points at, if any.
    function showTarget() {
      var id = decodeURIComponent(window.location.hash.slice(1));
      var target = id ? document.getElementById(id) : null;

      for (var k = 0; target && k < slides.length; k++) {
        if (slides[k].contains(target)) {
          show(k);
          target.scrollIntoView();
          return true;
        }
      }

      return false;
    }

    reel.classList.add("reel--on");

    Array.prototype.forEach.call(controls, function (control) {
      control.hidden = false;
    });

    if (!showTarget()) {
      show(0);
    }

    window.addEventListener("hashchange", showTarget);

    Array.prototype.forEach.call(chips, function (chip) {
      chip.addEventListener("click", function () {
        show(Number(chip.getAttribute("data-slide")));
      });
    });

    Array.prototype.forEach.call(arrows, function (arrow) {
      arrow.addEventListener("click", function () {
        show(current + Number(arrow.getAttribute("data-step")));
      });
    });
  });
});
