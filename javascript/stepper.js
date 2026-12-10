/* One step at a time on /pedagogy/specification/how-to-guide/. Styled under
   SPECIFICATION GUIDE in css/stylesheet.scss.

   Adds a row of numbered buttons above the steps (.stepper__dots) and a
   link to the previous and next step under each one (.stepper__nav), both
   built from the steps' own headings, and shows the current step alone.
   Without this file every step shows in turn, as before.

   The address follows the step, so a step can be linked to: #s3 opens Step
   3, and so does a link to anything inside it. Links to what sits outside
   the steps (#changes, #help) leave the current step as it is. The side
   rail's entry for the current step is marked here rather than by
   javascript/rail.js, which leaves a page with .stepper--on alone.

   Printing shows every step (@media print in the stylesheet). */

document.addEventListener("DOMContentLoaded", function () {
  var root = document.querySelector(".stepper");

  if (!root) {
    return;
  }

  var steps = root.querySelectorAll(".spec-step");

  if (steps.length < 2) {
    return;
  }

  var current = -1;
  var dots = [];

  function title(step) {
    var heading = step.querySelector("h2");
    return heading ? heading.textContent.trim() : "";
  }

  function railLinks(step) {
    return document.querySelectorAll('.rail a[href="#' + step.id + '"]');
  }

  function show(index, scroll) {
    index = Math.max(0, Math.min(steps.length - 1, index));

    if (index !== current) {
      // Clears whatever javascript/rail.js marked before this file ran.
      Array.prototype.forEach.call(document.querySelectorAll(".rail a.is-current"), function (link) {
        link.classList.remove("is-current");
      });

      Array.prototype.forEach.call(steps, function (step, k) {
        step.hidden = k !== index;
      });

      Array.prototype.forEach.call(railLinks(steps[index]), function (link) {
        link.classList.add("is-current");
      });

      dots.forEach(function (dot, k) {
        if (k === index) {
          dot.setAttribute("aria-current", "step");
        } else {
          dot.removeAttribute("aria-current");
        }
      });

      current = index;
    }

    if (scroll) {
      dotsNav.scrollIntoView();
    }
  }

  // A button that goes to step k.
  function goTo(k) {
    return function () {
      show(k, true);
      history.replaceState(null, "", "#" + steps[k].id);
    };
  }

  // The numbered buttons, above the first step.
  var dotsNav = document.createElement("nav");
  dotsNav.className = "stepper__dots";
  dotsNav.setAttribute("aria-label", "Steps");
  var list = document.createElement("ol");

  Array.prototype.forEach.call(steps, function (step, k) {
    var item = document.createElement("li");
    var button = document.createElement("button");

    button.type = "button";
    button.textContent = String(k + 1);
    button.setAttribute("aria-label", "Step " + (k + 1) + ": " + title(step));
    button.addEventListener("click", goTo(k));
    item.appendChild(button);
    list.appendChild(item);
    dots.push(button);
  });

  dotsNav.appendChild(list);
  steps[0].parentNode.insertBefore(dotsNav, steps[0]);

  // The previous and next links, under each step.
  Array.prototype.forEach.call(steps, function (step, k) {
    var nav = document.createElement("div");
    nav.className = "stepper__nav";

    [k - 1, k + 1].forEach(function (j, side) {
      if (j < 0 || j >= steps.length) {
        nav.appendChild(document.createElement("span"));
        return;
      }

      var button = document.createElement("button");
      button.type = "button";
      button.className = side ? "stepper__next" : "stepper__prev";
      button.textContent = side
        ? (j + 1) + ". " + title(steps[j]) + " ›"
        : "‹ " + (j + 1) + ". " + title(steps[j]);
      button.addEventListener("click", goTo(j));
      nav.appendChild(button);
    });

    step.appendChild(nav);
  });

  // The step the address points at, or the one holding what it points at.
  function stepOfTarget() {
    var id = decodeURIComponent(window.location.hash.slice(1));
    var target = id ? document.getElementById(id) : null;

    for (var k = 0; target && k < steps.length; k++) {
      if (steps[k].contains(target)) {
        return { index: k, target: target };
      }
    }

    return null;
  }

  function followAddress() {
    var found = stepOfTarget();

    if (found) {
      show(found.index, false);
      found.target.scrollIntoView();
    }
  }

  root.classList.add("stepper--on");

  var start = stepOfTarget();
  show(start ? start.index : 0, false);

  if (start) {
    start.target.scrollIntoView();
  }

  window.addEventListener("hashchange", followAddress);
});
