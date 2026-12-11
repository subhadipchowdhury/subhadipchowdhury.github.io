---
layout: rail
title: Mentoring
navigation_weight: 5
description: Independent studies, REU mentoring, applied research advising, and expository talks.
---

{% include section_open.html accent=true %}

## Independent Study Advising

This is a list of senior IS (bachelor's thesis) by students I have advised.

{% for group in site.data.mentoring.independent_study %}
### {{ group.Institution }}

<div class="pub-list" markdown="0">
{%- for project in group.Projects %}
<div class="pub">
<p class="pub__title">{{ project.Title }}</p>
<p class="pub__meta">{% include lastname.html name=project.Student %}{% if project.Class %} {{ project.Class }}{% endif %}{% if project.Major %} ({{ project.Major }}){% endif %}{% if project.Term %}, {{ project.Term }}{% endif %}</p>
{%- if project.Abstract %}
<div class="research-link-row"><button class="abstract-toggle" type="button" data-target="{{ project.AbstractId }}" aria-expanded="false">Abstract</button></div>
<div class="abstract-panel" id="{{ project.AbstractId }}" hidden>
<p><strong>Abstract.</strong> {{ project.Abstract }}</p>
</div>
{%- endif %}
</div>
{%- endfor %}
</div>

{% endfor %}

{% include section_close.html %}


{% include section_open.html %}

## Applied Methods and Research Experience Advising

{% for group in site.data.mentoring.applied %}
### {{ group.Institution }}

<ul class="dated-rows dated-rows--entries" markdown="0">
{%- for project in group.Projects %}
<li><span class="dated-rows__date">{{ project.Term }}</span><div class="dated-rows__body">
<p>{% for student in project.Students %}{% include lastname.html name=student.Name %} {{ student.Class }} ({{ student.Major }}), {% endfor %}supervised jointly with {% include lastname.html name=project.Cosupervisor %}</p>
<p class="dated-rows__meta">Client - {{ project.Client }}</p>
<div class="research-link-row"><button class="abstract-toggle" type="button" data-target="{{ project.DescriptionId }}" aria-expanded="false">Project description</button></div>
<div class="abstract-panel" id="{{ project.DescriptionId }}" hidden>
<p><strong>Abstract.</strong> {{ project.Description }}</p>
</div>
</div></li>
{%- endfor %}
</ul>

{% endfor %}

{% include section_close.html %}



{% include section_open.html %}

## Summer Research Experiences for Undergraduates

This is a list of student projects I have (sometimes jointly) supervised.

{% for group in site.data.mentoring.reu %}
### {{ group.Institution }}

<ul class="dated-rows dated-rows--entries" markdown="0">
{%- for project in group.Projects %}
<li><span class="dated-rows__date">{{ project.Term }}</span><div class="dated-rows__body">
<p class="dated-rows__title"><a href="{{ project.Link }}">{{ project.Title }}</a></p>
<p class="dated-rows__meta">{% include lastname.html name=project.Student %}</p>
</div></li>
{%- endfor %}
</ul>

{% endfor %}

{% include section_close.html %}


{% include section_open.html %}

## Directed Reading Courses

This is a list of quarter-long directed independent reading courses I have supervised.

{% for group in site.data.mentoring.directed_reading %}
### {{ group.Institution }}

<ul class="dated-rows dated-rows--entries" markdown="0">
{%- for project in group.Projects %}
<li><span class="dated-rows__date">{{ project.Term }}</span><div class="dated-rows__body">
<p class="dated-rows__title">{{ project.Title }}</p>
<p class="dated-rows__meta">{% include lastname.html name=project.Student %}</p>
</div></li>
{%- endfor %}
</ul>

{% endfor %}

{% include section_close.html %}



{% include section_open.html %}

## Expository Talks in Student Seminars

Note that some of the talks are very much of an outline in nature.

<ul class="dated-rows dated-rows--entries" markdown="0">
{%- for talk in site.data.talks_expository %}
<li><span class="dated-rows__date">{{ talk.Duration }}</span><div class="dated-rows__body">
<p class="dated-rows__title">{{ talk.Title }}</p>
<p class="dated-rows__meta">{{ talk.Location }}</p>
</div></li>
{%- endfor %}
</ul>

{% include section_close.html %}