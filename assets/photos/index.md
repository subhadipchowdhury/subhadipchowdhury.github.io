---
layout: default
title: Photos
category: coursepage
---

{% comment %}
  A reel of photos, newest first, with a thumbnail for each. Each slide shows
  a copy at most 1120px tall from reel/, and its thumbnail button a copy 144px
  tall from thumbs/; both link the full-size original beside this file. The
  copies were made from the originals on 2026-12-10, with their metadata
  stripped. javascript/reel.js turns the reel on; without it every photo
  shows in turn with its caption. Styled under REEL in css/stylesheet.scss.
{% endcomment %}

{% include page_title.html title=page.title %}

<section class="reel reel--photos" aria-label="Photos" markdown="0">
<div class="reel__stage">
<button type="button" class="reel__arrow" data-step="-1" aria-label="Previous" data-reel-controls hidden>&#8249;</button>
<div class="reel__slides">
<figure class="reel__slide reel__photo">
<a class="reel__photo-link" href="{{ '/assets/photos/me_2023.jpg' | relative_url }}"><img src="{{ '/assets/photos/reel/me_2023.jpg' | relative_url }}" width="800" height="1120" loading="lazy" alt="Subhadip Chowdhury, 2023"></a>
<figcaption><a href="{{ '/assets/photos/me_2023.jpg' | relative_url }}">2023</a></figcaption>
</figure>
<figure class="reel__slide reel__photo">
<a class="reel__photo-link" href="{{ '/assets/photos/me_2020.jpg' | relative_url }}"><img src="{{ '/assets/photos/reel/me_2020.jpg' | relative_url }}" width="747" height="1120" loading="lazy" alt="Subhadip Chowdhury, 2020"></a>
<figcaption><a href="{{ '/assets/photos/me_2020.jpg' | relative_url }}">2020</a></figcaption>
</figure>
<figure class="reel__slide reel__photo">
<a class="reel__photo-link" href="{{ '/assets/photos/me_2018_Aug.jpg' | relative_url }}"><img src="{{ '/assets/photos/reel/me_2018_Aug.jpg' | relative_url }}" width="747" height="1120" loading="lazy" alt="Subhadip Chowdhury, Aug 2018"></a>
<figcaption><a href="{{ '/assets/photos/me_2018_Aug.jpg' | relative_url }}">Aug 2018</a></figcaption>
</figure>
<figure class="reel__slide reel__photo">
<a class="reel__photo-link" href="{{ '/assets/photos/me_2018_Jun.jpg' | relative_url }}"><img src="{{ '/assets/photos/reel/me_2018_Jun.jpg' | relative_url }}" width="1493" height="1120" loading="lazy" alt="Subhadip Chowdhury, Jun 2018"></a>
<figcaption><a href="{{ '/assets/photos/me_2018_Jun.jpg' | relative_url }}">Jun 2018</a></figcaption>
</figure>
<figure class="reel__slide reel__photo">
<a class="reel__photo-link" href="{{ '/assets/photos/me_2018_Jan.jpg' | relative_url }}"><img src="{{ '/assets/photos/reel/me_2018_Jan.jpg' | relative_url }}" width="800" height="1120" loading="lazy" alt="Subhadip Chowdhury, Jan 2018"></a>
<figcaption><a href="{{ '/assets/photos/me_2018_Jan.jpg' | relative_url }}">Jan 2018</a></figcaption>
</figure>
<figure class="reel__slide reel__photo">
<a class="reel__photo-link" href="{{ '/assets/photos/me_2012.png' | relative_url }}"><img src="{{ '/assets/photos/reel/me_2012.jpg' | relative_url }}" width="291" height="301" loading="lazy" alt="Subhadip Chowdhury, 2012"></a>
<figcaption><a href="{{ '/assets/photos/me_2012.png' | relative_url }}">2012</a></figcaption>
</figure>
</div>
<button type="button" class="reel__arrow" data-step="1" aria-label="Next" data-reel-controls hidden>&#8250;</button>
</div>
<p class="reel__count" aria-live="polite" data-reel-controls hidden>1 / 6</p>
<ul class="reel__thumbs" data-reel-controls hidden>
<li><button type="button" class="reel__chip reel__thumb" data-slide="0" aria-label="2023" aria-pressed="true"><img src="{{ '/assets/photos/thumbs/me_2023.jpg' | relative_url }}" width="103" height="144" alt=""></button></li>
<li><button type="button" class="reel__chip reel__thumb" data-slide="1" aria-label="2020" aria-pressed="false"><img src="{{ '/assets/photos/thumbs/me_2020.jpg' | relative_url }}" width="96" height="144" alt=""></button></li>
<li><button type="button" class="reel__chip reel__thumb" data-slide="2" aria-label="Aug 2018" aria-pressed="false"><img src="{{ '/assets/photos/thumbs/me_2018_Aug.jpg' | relative_url }}" width="96" height="144" alt=""></button></li>
<li><button type="button" class="reel__chip reel__thumb" data-slide="3" aria-label="Jun 2018" aria-pressed="false"><img src="{{ '/assets/photos/thumbs/me_2018_Jun.jpg' | relative_url }}" width="192" height="144" alt=""></button></li>
<li><button type="button" class="reel__chip reel__thumb" data-slide="4" aria-label="Jan 2018" aria-pressed="false"><img src="{{ '/assets/photos/thumbs/me_2018_Jan.jpg' | relative_url }}" width="103" height="144" alt=""></button></li>
<li><button type="button" class="reel__chip reel__thumb" data-slide="5" aria-label="2012" aria-pressed="false"><img src="{{ '/assets/photos/thumbs/me_2012.jpg' | relative_url }}" width="139" height="144" alt=""></button></li>
</ul>
</section>

<script defer src="{{ '/javascript/reel.js' | relative_url }}"></script>
