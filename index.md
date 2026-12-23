---
layout: default
title: Home
description: Assistant Instructional Professor at the University of Chicago. Teaching, pedagogy, research, and mentoring resources.
---

{% comment %}
  The home page. Styled under HOME in css/stylesheet.scss. The portrait is
  me_368.jpg, a 368px copy of me_small.jpg for its 184px circle; link
  previews (og:image in _includes/head.html) use me_1200.jpg. The biography
  sits under the name, so it keeps the id of the Biography heading it
  replaced; each section keeps the id kramdown gave its heading.
{% endcomment %}

<section class="home-hero" id="biography">
<a class="home-hero__portrait" href="{{ '/assets/photos/' | relative_url }}"><img src="{{ '/assets/photos/me_368.jpg' | relative_url }}" width="368" height="368" alt="Subhadip Chowdhury"></a>
<div class="home-hero__text">
<h1>Subhadip Chowdhury</h1>
<p class="home-hero__bio">I am an <a href="https://mathematics.uchicago.edu/people/profile/subhadip-chowdhury/">Assistant Instructional Professor</a> in the <a href="https://mathematics.uchicago.edu/">Department of Mathematics</a> at <a href="https://www.uchicago.edu/">The University of Chicago</a> and in the <a href="https://college.uchicago.edu/phoenix-stem">Phoenix STEM Program</a> in the <a href="https://college.uchicago.edu/student-services/college-dean-students">Academic Resource Center</a>.</p>
<ul class="home-contact">
<li><i class="fa-solid fa-envelope" aria-hidden="true"></i><span>subhadip at uchicago dot edu</span></li>
<li><i class="fa-solid fa-location-dot" aria-hidden="true"></i><span>Eckhart 120B, 5734 S. University Ave, Chicago, IL 60637</span></li>
<li><i class="fa-solid fa-file-lines" aria-hidden="true"></i><a href="{{ '/assets/CV/' | relative_url }}">Curriculum Vitae</a></li>
</ul>
</div>
</section>

<section class="home-sec" aria-labelledby="teaching-and-pedagogy">
<h2 id="teaching-and-pedagogy">Teaching and Pedagogy</h2>
<div class="home-sec__body" markdown="1">

My pedagogical interests center on designing active, discovery-based, and inclusive learning environments that engage a diverse student body. My courses emphasize constructivist, inquiry-based learning and collaborative problem solving. My goal is to keep the discovery and the productive struggle in the classroom, where students work through them together, with me there to guide them.

A central focus of my recent work has been revising courses so that curriculum and assessment align with mastery-based and other alternative grading approaches, built around clear learning targets, structured feedback loops, and opportunities for students to revise and improve their work. I also emphasize mathematical communication, so students show what they understand by explaining it to another person, in presentations and, wherever possible, in oral exams instead of written finals.

Some ongoing teaching-related work includes:

- Coordinating our department’s Collaborative Learning tutorial program. This includes training and mentoring graduate TAs and undergraduate Lead Junior Tutors.
- Designing and facilitating professional development workshops for first-time Graduate Student Lecturers in mathematics.
- Using backward design to revise curricula in calculus and proof-based courses to align with alternative grading schemes.
- Designing materials and establishing norms for the responsible and transparent use of generative AI in mathematics courses.

I am an [Associate Pedagogy Fellow](https://teaching.uchicago.edu/programs/associate-pedagogy-fellows/) at the Chicago Center for Teaching and Learning for 2025–2027. I previously served as a [Pedagogy Fellow](https://teaching.uchicago.edu/programs/pedagogy-fellows-program) there and co-chaired an [Exploratory Teaching Group](https://teaching.uchicago.edu/programs/exploratory-teaching-groups/). Details are on the [pedagogy page]({{ '/pedagogy/' | relative_url }}#pedagogy-fellowships).

Materials from my current and past courses are accessible through the [teaching page]({{ '/teaching/' | relative_url }}). Write-ups and resources related to collaborative learning, mastery-based grading, and AI-aware pedagogy are on the [pedagogy page]({{ '/pedagogy/' | relative_url }}).

</div>
</section>

<section class="home-sec" aria-labelledby="research-interests">
<h2 id="research-interests">Research Interests</h2>
<div class="home-sec__body" markdown="1">

My research background is in low-dimensional topological dynamics. I am especially interested in rigidity phenomena and self-similar structures that arise from nonabelian group actions on the circle. I have also contributed to the theory of formal languages, aiming to solve combinatorial group theory problems using topological methods.

More broadly, I am interested in topics related to geometric group theory, complex dynamics, and big mapping class groups. 

I received my Ph.D. from the University of Chicago under the direction of Prof. <a href="https://math.uchicago.edu/~dannyc/">Danny <span class="lastname">Calegari</span></a>. My papers and preprints are linked on my [research page]({{ '/research/' | relative_url }}).

</div>
</section>

<section class="home-sec" aria-labelledby="appointments">
<h2 id="appointments">Appointments</h2>
<div class="home-sec__body home-entries" markdown="0">
<div class="home-entry"><span class="home-entry__date">2023–Present</span><img class="home-entry__seal" src="{{ '/assets/logos/UChicago_seal.svg' | relative_url }}" alt="" title="Crescat scientia; vita excolatur"><span class="home-entry__text">Assistant Instructional Professor<br>The University of Chicago</span></div>
<div class="home-entry"><span class="home-entry__date">2020–2023</span><img class="home-entry__seal" src="{{ '/assets/logos/Wooster_seal.png' | relative_url }}" alt="" title="Ex Uno Fonte"><span class="home-entry__text">Visiting Assistant Professor<br><a href="https://wooster.edu/">The College of Wooster</a></span></div>
<div class="home-entry"><span class="home-entry__date">2018–2020</span><img class="home-entry__seal" src="{{ '/assets/logos/bowdoin_seal.png' | relative_url }}" alt="" title="Ut Aquila Versus Coelum"><span class="home-entry__text">Visiting Assistant Professor<br><a href="https://www.bowdoin.edu/">Bowdoin College</a></span></div>
</div>
</section>

<section class="home-sec" aria-labelledby="education">
<h2 id="education">Education</h2>
<div class="home-sec__body home-entries" markdown="0">
<div class="home-entry"><span class="home-entry__date">2018</span><img class="home-entry__seal" src="{{ '/assets/logos/UChicago_seal.svg' | relative_url }}" alt="" title="Crescat scientia; vita excolatur"><span class="home-entry__text">Ph.D. in Mathematics<br>University of Chicago</span></div>
<div class="home-entry"><span class="home-entry__date">2014</span><img class="home-entry__seal" src="{{ '/assets/logos/UChicago_seal.svg' | relative_url }}" alt="" title="Crescat scientia; vita excolatur"><span class="home-entry__text">M.S. in Mathematics<br>University of Chicago</span></div>
<div class="home-entry"><span class="home-entry__date">2012</span><img class="home-entry__seal" src="{{ '/assets/logos/isi_logo.png' | relative_url }}" alt="" title="भिन्नेष्वैक्यस्य दर्शनम्"><span class="home-entry__text">B.Math.(Hons.)<br><a href="https://www.isibang.ac.in/">Indian Statistical Institute</a></span></div>
</div>
</section>
