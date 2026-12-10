---
layout: rail
title: Research
navigation_weight: 4
description: Publications, preprints, expository writing, and research talks.
---

{% include section_open.html %}

Link to my Research Statement (Winter 2024) <a class="abstract-toggle" href="/research/Research_Statement.pdf" target="_blank" rel="noopener noreferrer">PDF</a>

{% include section_close.html %}

{% include section_open.html %}


## Publications, Preprints, and Expository Notes

<div class="pub-list" markdown="0">
{%- for paper in site.data.papers %}
{%- if paper.type != "expository" %}
<div class="pub" markdown="0">
<p class="pub__title">{{ paper.title }}{% if paper.with %} (with {% assign collaborators = paper.with | split: ', ' %}{% for collaborator in collaborators %}{% include lastname.html name=collaborator %}{% unless forloop.last %}, {% endunless %}{% endfor %}){% endif %}</p>
{%- if paper.comment %}
<p class="pub__venue">{{ paper.comment }}.</p>
{%- endif %}
<div class="research-link-row">
{% if paper.abstract %}<button class="abstract-toggle" type="button" data-target="abstract-{{ paper.title | strip_html | slugify }}" aria-expanded="false">Abstract</button>{% endif %}{% for link in paper.links %}<a class="abstract-toggle" href="{{ link[1] }}" target="_blank" rel="noopener noreferrer">{{ link[0] }}</a>{% endfor %}
</div>
{%- if paper.abstract %}
<div class="abstract-panel" id="abstract-{{ paper.title | strip_html | slugify }}" hidden>
<p><strong>Abstract.</strong> {{ paper.abstract }}</p>
</div>
{%- endif %}
</div>
{%- endif %}
{%- endfor %}
{%- for paper in site.data.papers %}
{%- if paper.type == "expository" %}
<div class="pub" markdown="0">
<p class="pub__title">{{ paper.title }}{% if paper.with %} (with {% assign collaborators = paper.with | split: ', ' %}{% for collaborator in collaborators %}{% include lastname.html name=collaborator %}{% unless forloop.last %}, {% endunless %}{% endfor %}){% endif %}</p>
{%- if paper.comment %}
<p class="pub__venue">{{ paper.comment }}.</p>
{%- endif %}
<div class="research-link-row">
{% if paper.abstract %}<button class="abstract-toggle" type="button" data-target="abstract-{{ paper.title | strip_html | slugify }}" aria-expanded="false">Abstract</button>{% endif %}{% for link in paper.links %}<a class="abstract-toggle" href="{{ link[1] }}" target="_blank" rel="noopener noreferrer">{{ link[0] }}</a>{% endfor %}
</div>
{%- if paper.abstract %}
<div class="abstract-panel" id="abstract-{{ paper.title | strip_html | slugify }}" hidden>
<p><strong>Abstract.</strong> {{ paper.abstract }}</p>
</div>
{%- endif %}
</div>
{%- endif %}
{%- endfor %}
</div>

{% include section_close.html %}

{% include section_open.html %}

## Conference and Workshop Talks

<ul class="dated-rows" markdown="0">
{%- for talk in site.data.talks_math %}
<li><span class="dated-rows__date">{{ talk.Duration }}</span><div class="dated-rows__body">{{ talk.Location }}</div></li>
{%- endfor %}
</ul>

{% include section_close.html %}
