---
layout: rail
title: Teaching
navigation_weight: 2
rail_depth: 3
cards:
  - title: Course Material
    url: "https://uchicagoedu-my.sharepoint.com/:f:/r/personal/subhadip_uchicago_edu/Documents/Courses/Shared%20Content?d=w9dc0a7358dcd472ab568571bf1fb721f&csf=1&web=1&e=0Xlm2A"
    blurb: My course material is in a shared folder. You’ll need to request access to open it.
description: Courses taught, syllabi, evaluations, and selected teaching resources.
---

{% include section_open.html %}

{% include page_cards.html parent=page.title %}

{% include section_close.html %}

{% include section_open.html accent=true %}

## University of Chicago <span class="heading-aside">2023–Present</span>
{: #university-of-chicago}

{% include course_table.html courses=site.data.courses_uchicago %}

## The College of Wooster <span class="heading-aside">2020–2023</span>
{: #the-college-of-wooster}

{% include course_table.html courses=site.data.courses_wooster %}

## Bowdoin College <span class="heading-aside">2018–2020</span>
{: #bowdoin-college}

{% include course_table.html courses=site.data.courses_bowdoin %}

## University of Chicago (Graduate Student Lecturer) <span class="heading-aside">2014–2018</span>
{: #university-of-chicago-gsl}

{% include course_table.html courses=site.data.courses_uchicago_gsl %}

{% include section_close.html %}

{% include section_open.html %}

## Other teaching


<div class="split" markdown="1">

### Pre-Orientation Programs

<ul class="entry-rows split__body" markdown="0">
{%- for program in site.data.programs_preorientation %}
<li><span>{{ program.Name }}</span><span>{{ program.Terms }}</span></li>
{%- endfor %}
</ul>

</div>

<div class="split" markdown="1">

### Teaching Assistant

<ul class="entry-rows split__body" markdown="0">
{%- for course in site.data.nonteaching_courses_uchicago %}
<li><span>{{ course.Role }} for {{ course.Name }} (Math {{ course.Code }}), taught by Professor {% if course.Homepage %}<a href="{{ course.Homepage }}">{% endif %}{% include lastname.html name=course.Instructor %}{% if course.Homepage %}</a>{% endif %}</span><span>{% if course.Link %}<a href="{{ course.Link }}">{{ course.Duration }}</a>{% else %}{{ course.Duration }}{% endif %}</span></li>
{%- endfor %}
</ul>

</div>

<div class="split" markdown="1">

### UChicago Warmup Program

<div class="split__body" markdown="1">

These are notes from [Math review sessions](https://math.uchicago.edu/womp/) for incoming grad students at UChicago.

<ul class="entry-rows" markdown="0">
{%- for note in site.data.teaching_other.womp %}
<li><span>{{ note.Title }}</span><span><a href="{{ note.Link }}">{{ note.Event }}</a>{% if note.With %}, with {% include lastname.html name=note.With %}{% endif %}</span></li>
{%- endfor %}
</ul>

</div>

</div>

<div class="split" markdown="1">

### Math Olympiad Training

<div class="split__body" markdown="1">

These are old problem sets from Math Olympiad training camps for high school students in Karnataka, India.

<ul class="entry-rows" markdown="0">
{%- for camp in site.data.teaching_other.olympiad %}
<li><span>{{ camp.Name }}</span><span>{% for set in camp.Sets %}<a href="{{ set.Link }}">{{ set.Year }}</a>{% unless forloop.last %}, {% endunless %}{% endfor %}</span></li>
{%- endfor %}
</ul>

</div>

</div>

{% include section_close.html %}


