---
layout: rail
title: Pedagogy
navigation_weight: 3
description: Writing on teaching, tools for instructors, collaborative learning materials, faculty development work, and pedagogy talks.
---

{% include section_open.html %}

## Writing

<div class="pub" markdown="0">
<p class="pub__title">Teaching Your AI How You Teach</p>
<p class="pub__venue">Teaching Matters, Chicago Center for Teaching and Learning, August 2026.</p>
<div class="research-link-row">
<button class="abstract-toggle" type="button" data-target="x-teaching-your-ai" aria-expanded="false">Abstract</button><a class="abstract-toggle" href="https://teaching.uchicago.edu/resources/subhadip-chowdhury-teaching-your-ai-how-you-teach" target="_blank" rel="noopener noreferrer">Column</a><a class="abstract-toggle" href="/pedagogy/specification/how-to-guide/">How-to guide</a>
</div>
<div class="abstract-panel" id="x-teaching-your-ai" hidden>
<p><strong>Abstract.</strong> In this essay, we discuss the benefits of leveraging an AI specifications document to build course material at scale to enable effortful, learning-focused student work in the classroom.</p>
</div>
</div>

{% include section_close.html %}

{% include section_open.html %}

## Tools

{% include page_cards.html parent=page.title %}

{% include section_close.html %}

{% include section_open.html %}

## Collaborative Learning Pedagogy and Content Analysis Training

Training sessions for undergraduate TAs.

<ul class="dated-rows" markdown="0">
<li><span class="dated-rows__date">2024-25</span><div class="dated-rows__body"><a href="/assets/syllabi/2024AU_CL1.pdf">Autumn 2024</a>, <a href="/assets/syllabi/2025WI_CL2.pdf">Winter 2025</a>, <a href="/assets/syllabi/2025SP_CL3.pdf">Spring 2025</a></div></li>
<li><span class="dated-rows__date">2025-26</span><div class="dated-rows__body"><a href="/assets/syllabi/2025AU_CL1.pdf">Autumn 2025</a>, <a href="/assets/syllabi/2026WI_CL2.pdf">Winter 2026</a>, <a href="/assets/syllabi/2026SP_CL3.pdf">Spring 2026</a></div></li>
</ul>

{% include section_close.html %}

{% include section_open.html %}

## Professional Development Training for Graduate Student Lecturers

These sessions were co-led with Prof. <a href="https://mathematics.uchicago.edu/people/profile/sarah-ziesler/">Sarah <span class="lastname">Ziesler</span></a> at the University of Chicago.

<ul class="dated-rows" markdown="0">
{%- for term in site.data.gsl_training %}
<li><span class="dated-rows__date">{{ term.Term }}</span><div class="dated-rows__body">{% for session in term.Sessions %}<p>{% if session.Link %}<a href="{{ session.Link }}">{{ session.Name }}</a>{% else %}{{ session.Name }}{% endif %}</p>{% endfor %}</div></li>
{%- endfor %}
</ul>

{% include section_close.html %}

{% include section_open.html %}

## Pedagogy Fellowships

Pedagogy Fellows form a year-long cohort of faculty and instructors at the [Chicago Center for Teaching and Learning](https://teaching.uchicago.edu/programs/pedagogy-fellows-program), and Associate Pedagogy Fellows provide collegial mentorship for them.

<ul class="dated-rows dated-rows--entries" markdown="0">
<li><span class="dated-rows__date">2026-27</span><div class="dated-rows__body">
<p class="dated-rows__title"><a href="https://teaching.uchicago.edu/programs/associate-pedagogy-fellows/">Associate Pedagogy Fellow</a></p>
<p>Organizing a pedagogy brown-bag series where instructional faculty in our department compare formats we’ve tried, such as oral exams, project-based finals and flipped classes.</p>
</div></li>
<li><span class="dated-rows__date">2025-26</span><div class="dated-rows__body">
<p class="dated-rows__title"><a href="https://teaching.uchicago.edu/programs/associate-pedagogy-fellows/">Associate Pedagogy Fellow</a></p>
<p>Wrote a <a href="#writing">Teaching Matters column</a> that grew out of discussions about generative AI with the other fellows.</p>
</div></li>
<li><span class="dated-rows__date">2024-25</span><div class="dated-rows__body">
<p class="dated-rows__title"><a href="https://teaching.uchicago.edu/programs/pedagogy-fellows-program">Pedagogy Fellow</a></p>
</div></li>
</ul>

{% include section_close.html %}

{% include section_open.html %}

## Exploratory Teaching Groups for Instructional Faculty

Exploratory Teaching Groups are year-long faculty learning communities supported by the [Chicago Center for Teaching and Learning](https://teaching.uchicago.edu/past-exploratory-teaching-groups).

<ul class="dated-rows dated-rows--entries" markdown="0">
<li><span class="dated-rows__date">2026-27 (scheduled)</span><div class="dated-rows__body">
<p class="dated-rows__title">The Scholarship of Teaching and Learning in the Collaborative Learning Program</p>
<p class="dated-rows__meta">co-chair with Prof. <a href="https://stat.uchicago.edu/people/profile/fei-liu/">Fei <span class="lastname">Liu</span></a></p>
<p>This continues the <a href="https://voices.uchicago.edu/collaborativelearning/">Collaborative Learning</a> ETGs I’ve been part of since 2023.</p>
</div></li>
<li><span class="dated-rows__date">2024-25</span><div class="dated-rows__body">
<p class="dated-rows__title">Discussion on Implementing Alternate Grading and Redesigning Assessment in Math</p>
<p class="dated-rows__meta">co-chaired with Prof. <a href="https://mathematics.uchicago.edu/people/profile/kale-davies/">Kale <span class="lastname">Davies</span></a></p>
<p>We read <em>Grading for Growth</em> together and planned how to use mastery-based grading in our own courses, and several members started using it in Autumn 2025.</p>
</div></li>
</ul>

{% include section_close.html %}

{% include section_open.html accent=true %}

## Conference and Seminar Talks

<ul class="dated-rows dated-rows--entries" markdown="0">
{%- for talk in site.data.talks_pedagogy %}
<li><span class="dated-rows__date">{{ talk.Duration }}</span><div class="dated-rows__body">
<p class="dated-rows__title">{{ talk.Title }}</p>
<p class="dated-rows__meta">{% if talk.Website %}<a href="{{ talk.Website }}">{{ talk.Location }}</a>{% else %}{{ talk.Location }}{% endif %}</p>
{%- if talk.AbstractId %}
<div class="research-link-row"><button class="abstract-toggle" type="button" data-target="{{ talk.AbstractId }}" aria-expanded="false">Abstract</button></div>
<div class="abstract-panel" id="{{ talk.AbstractId }}" hidden>
<p><strong>Abstract.</strong> {{ talk.Abstract }}</p>
</div>
{%- endif %}
</div></li>
{%- endfor %}
</ul>

{% include section_close.html %}
