---
layout: default
title: Mastery Gradebook
parentnav: Pedagogy
subnav_weight: 33
blurb: My dashboard for standards-based grading with Gradescope and Canvas.
description: A dashboard for standards-based grading in one HTML file. It reads most of its setup from your Gradescope exports and turns them into one Canvas mark per standard.
---

{% comment %}
  mastery-gradebook.html is a copy of the gradebook.html that the app's build
  script writes. Replace it whenever the app changes, and update its size in
  the Try it section.

  The screenshots are of the sample course built into mastery-gradebook.html,
  cut to its first four standards and first two assessments so that they are
  short. They were taken on 2026-11-15 in Microsoft Edge with the app's
  dev/src/site_shots.js at twice the pixel density and reduced to 256
  colours. Every screenshot shows 880px wide, or the width of the column
  when that is narrower. Each comes in a light and a dark version, and
  css/stylesheet.scss (SCREENSHOTS) shows the one that matches the site's
  theme. Each image links to its own file, which opens at full size in a new
  tab.

  The Summary screenshot leads the page. The features follow in one reel:
  a slide per group with every item of the group on it, and a chip for each
  group. javascript/reel.js turns the reel on; without it every group shows
  in turn under its own heading. The headings keep the ids the sections had
  before the reel, so an old link to a group still lands on it.

  Everything below the title is HTML with markdown="0", so kramdown passes it
  through unchanged (_config.yml sets parse_block_html). kramdown adds no
  smart quotes there, so the quotation marks in it are typed curly.
{% endcomment %}

{% include page_title.html title=page.title %}

<div class="gb" markdown="0">

<p>I use mastery-based grading (also called standards-based grading) in my courses. Each standard gets its own question on my Gradescope assessments and its own assignment in my Canvas gradebook. But Gradescope passes only an assessment’s total score back to Canvas, and from the total I can’t tell which standards a student has mastered. In October 2026 I made this gradebook with Claude Code to fill in those Canvas assignments from the Gradescope exports, and in November I rebuilt it as a single web page.</p>

<figure class="shot shot--hero">
  <a class="shot__light" href="/pedagogy/gradebook/summary.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/summary.png" width="880" height="796" loading="lazy" alt="The Summary page, with counts, a bar for each standard showing how many students are at each mark, a chart of how many students have mastered each number of standards, the median after each assessment with the band between the quartiles, and a table of how many students reached mastery on each standard at each assessment."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/summary-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/summary-dark.png" width="880" height="796" loading="lazy" alt="The Summary page, with counts, a bar for each standard showing how many students are at each mark, a chart of how many students have mastered each number of standards, the median after each assessment with the band between the quartiles, and a table of how many students reached mastery on each standard at each assessment."></a>
  <figcaption><strong>Summary.</strong> Counts and charts for the whole class.</figcaption>
</figure>

<h2 id="try-it">Try it</h2>

<div class="gb__actions"><a class="btn btn--primary" href="/pedagogy/gradebook/mastery-gradebook.html" download>Download the gradebook</a><a class="btn" href="/pedagogy/gradebook/mastery-gradebook.html">Open it here</a></div>

<p>The gradebook is one HTML file (255 KB) under the MIT License, and nothing needs to be installed. A course of your own needs Microsoft Edge or Google Chrome on a computer. Safari and Firefox don’t let a web page read and write a folder, so in those two browsers the gradebook opens only the sample course.</p>

<p>Open it here to look around with the sample course, or download it to use with your own course. Make an empty folder, choose it in the gradebook, and drop at least one Gradescope export onto the page, with a Canvas gradebook export and a class list if you have them.</p>

<section class="reel" aria-label="Gradebook features">
<div class="reel__bar" hidden>
<div class="reel__chips" role="group" aria-label="Features">
<button type="button" class="reel__chip" data-slide="0" aria-pressed="true">Auto-detected</button>
<button type="button" class="reel__chip" data-slide="1" aria-pressed="false">Canvas and Gradescope</button>
<button type="button" class="reel__chip" data-slide="2" aria-pressed="false">The class</button>
<button type="button" class="reel__chip" data-slide="3" aria-pressed="false">Each student</button>
<button type="button" class="reel__chip" data-slide="4" aria-pressed="false">Reassessments</button>
<button type="button" class="reel__chip" data-slide="5" aria-pressed="false">Settings</button>
</div>
<div class="reel__nav">
<button type="button" class="reel__arrow" data-step="-1" aria-label="Previous">&#8249;</button>
<span class="reel__count" aria-live="polite">1 / 6</span>
<button type="button" class="reel__arrow" data-step="1" aria-label="Next">&#8250;</button>
</div>
</div>

<section class="reel__slide" aria-labelledby="auto-detected">
<h2 id="auto-detected">Auto-detected</h2>
<div class="reel__item">
<div class="reel__text"><strong>Auto-detected from your files.</strong>
<ul>
<li>Your standards, with their descriptions from the Gradescope question titles.</li>
<li>Which assessment covered which standards.</li>
<li>The marks and a first guess at which of them count as mastered, when the exports use two to four different scores.</li>
<li>The course’s title and term, which a Canvas gradebook export usually gives.</li>
</ul>
You check all of it on the Setup page, where you can change any of it.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/setup.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/setup.png" width="1000" height="1001" loading="lazy" alt="The Setup page after two Gradescope exports are dropped, with four standards and their descriptions, the standards found in each export, and four marks with their scores, the two that count as mastered ticked."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/setup-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/setup-dark.png" width="1000" height="1001" loading="lazy" alt="The Setup page after two Gradescope exports are dropped, with four standards and their descriptions, the standards found in each export, and four marks with their scores, the two that count as mastered ticked."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>Entered by you.</strong>
<ul>
<li>The course’s title and term, if the Canvas export doesn’t give them.</li>
<li>The marks, unless the exports use two to four different scores.</li>
<li>If you use base grades, how many standards the course will assess and the rules for each grade.</li>
<li>Which Canvas assignments are homework, if their names don’t start with “Homework”.</li>
<li>Optional settings, such as tokens, limits on reassessments, and columns you fill in by hand.</li>
</ul></div>
</div>
</section>

<section class="reel__slide" aria-labelledby="canvas-and-gradescope">
<h2 id="canvas-and-gradescope">Canvas and Gradescope</h2>
<div class="reel__item">
<div class="reel__text"><strong>Canvas upload.</strong> With a Canvas gradebook export added, a button writes the file to import into Canvas.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/canvas.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/canvas.png" width="880" height="106" loading="lazy" alt="A note saying the Canvas upload file was written with standards S01 to S04, and how to import it in Canvas."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/canvas-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/canvas-dark.png" width="880" height="106" loading="lazy" alt="A note saying the Canvas upload file was written with standards S01 to S04, and how to import it in Canvas."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>Changes.</strong> The marks that changed and who joined or left.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/changes.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/changes.png" width="880" height="152" loading="lazy" alt="Two notes, one naming the student who joined and the student who left the class list, and one giving a mark that changed from R to M."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/changes-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/changes-dark.png" width="880" height="152" loading="lazy" alt="Two notes, one naming the student who joined and the student who left the class list, and one giving a mark that changed from R to M."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>Without Gradescope.</strong> A grid to type the marks into, or a template to fill.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/no-gradescope.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/no-gradescope.png" width="880" height="446" loading="lazy" alt="A quiz on two standards, with a grid of marks typed in for each student."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/no-gradescope-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/no-gradescope-dark.png" width="880" height="446" loading="lazy" alt="A quiz on two standards, with a grid of marks typed in for each student."></a>
</figure>
</div>
</section>

<section class="reel__slide" aria-labelledby="the-class">
<h2 id="the-class">The class</h2>
<div class="reel__item">
<div class="reel__text"><strong>Sections.</strong> A comparison of the sections, and a menu to see every page for one section at a time.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/sections.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/sections.png" width="880" height="191" loading="lazy" alt="A table comparing two sections by the number of students, the median and mean number of standards mastered, and pending revisions."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/sections-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/sections-dark.png" width="880" height="191" loading="lazy" alt="A table comparing two sections by the number of students, the median and mean number of standards mastered, and pending revisions."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>Standards.</strong> Analysis of how each standard has gone so far.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/standards.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/standards.png" width="1030" height="446" loading="lazy" alt="A table and a chart of mastery of each standard at the first attempt and by now, and the download of the data with an option to replace names with codes."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/standards-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/standards-dark.png" width="1030" height="446" loading="lazy" alt="A table and a chart of mastery of each standard at the first attempt and by now, and the download of the data with an option to replace names with codes."></a>
</figure>
</div>
</section>

<section class="reel__slide" aria-labelledby="each-student">
<h2 id="each-student">Each student</h2>
<div class="reel__item">
<div class="reel__text"><strong>Students.</strong> One row per student with sort and search.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/students.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/students.png" width="753" height="278" loading="lazy" alt="The Students page, with a search box and a row for each student giving the section, base grade, standards mastered, homework and the mark on each standard."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/students-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/students-dark.png" width="753" height="278" loading="lazy" alt="The Students page, with a search box and a row for each student giving the section, base grade, standards mastered, homework and the mark on each standard."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>Record.</strong> Keep track of each student’s improvement over the term, with a Print button for paper or PDF. You can also turn on a Progress page in Setup.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/record.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/record.png" width="760" height="343" loading="lazy" alt="One student's record, with the marks on each standard from assessment to reassessment and the notes entered by hand."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/record-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/record-dark.png" width="760" height="343" loading="lazy" alt="One student's record, with the marks on each standard from assessment to reassessment and the notes entered by hand."></a>
</figure>
</div>
</section>

<section class="reel__slide" aria-labelledby="reassessments">
<h2 id="reassessments">Reassessments</h2>
<div class="reel__item">
<div class="reel__text"><strong>Who still needs what.</strong> For each standard, the students who haven’t mastered it yet.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/reassessments.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/reassessments.png" width="1030" height="392" loading="lazy" alt="A table of how many students still need each standard, with the names under one standard shown and how many reassessments each has left."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/reassessments-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/reassessments-dark.png" width="1030" height="392" loading="lazy" alt="A table of how many students still need each standard, with the names under one standard shown and how many reassessments each has left."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>Tokens.</strong> A number of tokens each student can spend on reassessments and extensions. Off until you turn them on in Setup.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/tokens.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/tokens.png" width="880" height="430" loading="lazy" alt="The Tokens page, with a form to grant or spend tokens and two lines entered, one granted for leading a review session and one spent on an extension."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/tokens-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/tokens-dark.png" width="880" height="430" loading="lazy" alt="The Tokens page, with a form to grant or spend tokens and two lines entered, one granted for leading a review session and one spent on an extension."></a>
</figure>
</div>
</section>

<section class="reel__slide" aria-labelledby="settings">
<h2 id="settings">Settings</h2>
<div class="reel__item">
<div class="reel__text"><strong>Your own words.</strong> “Learning targets” instead of “standards”, or “essays” instead of “assessments”, on every page and chart.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/words.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/words.png" width="880" height="226" loading="lazy" alt="The setting for what the course calls standards and assessments, here “course standard” and “standards assessment”."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/words-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/words-dark.png" width="880" height="226" loading="lazy" alt="The setting for what the course calls standards and assessments, here “course standard” and “standards assessment”."></a>
</figure>
</div>
<div class="reel__item">
<div class="reel__text"><strong>When a standard is mastered.</strong> The first option is the default.</div>
<figure class="shot">
  <a class="shot__light" href="/pedagogy/gradebook/rule.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/rule.png" width="880" height="290" loading="lazy" alt="The three rules for when a standard is mastered, each with an example."></a>
  <a class="shot__dark" href="/pedagogy/gradebook/rule-dark.png" target="_blank" rel="noopener noreferrer"><img src="/pedagogy/gradebook/rule-dark.png" width="880" height="290" loading="lazy" alt="The three rules for when a standard is mastered, each with an example."></a>
</figure>
</div>
</section>
</section>

<h2 id="your-data">Your data</h2>

<p>The gradebook runs in your browser and keeps each course in a folder on your computer. It doesn’t send student data anywhere, and a security policy in the page blocks every connection to anything outside the file.</p>

</div>

<script defer src="{{ '/javascript/reel.js' | relative_url }}"></script>
