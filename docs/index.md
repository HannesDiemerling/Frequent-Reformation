---
hide:
  - navigation
  - toc
title: Besser forschen
---

{% from "icons.html" import icon %}

<section class="bp-hero">
  <div class="bp-hero__inner">
    <div>
      <span class="bp-hero__eyebrow"><span class="dot"></span> Workshops · Methoden · Werkzeuge</span>
      <h1>Jenseits des <span class="grad">p&#8209;Werts</span>.<br>Besser forschen.</h1>
      <p class="bp-hero__lead">
        Bessere Antworten als „signifikant oder nicht“: Effektgrößen, repräsentative
        Stichproben und bayesianische Inferenz, verständlich erklärt und direkt im
        Browser zum Mitmachen.
      </p>
      <div class="bp-hero__ctas">
        <a class="bp-btn bp-btn--primary" href="workshops/">Workshops entdecken →</a>
        <a class="bp-btn bp-btn--ghost" href="fragen/">Mit deiner Frage starten</a>
      </div>
    </div>
    <div class="bp-hero__visual">
      <img src="assets/Logo2.png" alt="Beyond p-values Logo">
    </div>
  </div>
</section>

<div class="bp-stats">
  <div class="bp-stat">
    <span class="bp-stat__num">61&nbsp;%</span>
    <span class="bp-stat__label">Falsch-positiv-Rate, wenn fragwürdige Forschungspraktiken zusammenkommen <em>(Simmons et&nbsp;al., 2011)</em>.</span>
  </div>
  <div class="bp-stat">
    <span class="bp-stat__num">3</span>
    <span class="bp-stat__label">interaktive Workshops, vollständig im Browser, jederzeit im eigenen Tempo.</span>
  </div>
  <div class="bp-stat">
    <span class="bp-stat__num">{{ workshops.thinking.chapters_count + workshops.power.chapters_count + workshops.reliability.chapters_count }}</span>
    <span class="bp-stat__label">Kapitel mit Theorie und interaktiven Beispielen am SmartRail-Szenario.</span>
  </div>
  <div class="bp-stat">
    <span class="bp-stat__num">2015</span>
    <span class="bp-stat__label">verzichtet <em>Basic and Applied Social Psychology</em> vollständig auf p-Werte, auch auf Konfidenzintervalle.</span>
  </div>
</div>

<div class="bp-section-head">
  <div>
    <span class="bp-section-head__eyebrow">Überblick</span>
    <h2>Drei Wege ins Material</h2>
    <p class="bp-section-head__lead">
      Strukturiert über die Workshops, vertieft über die Methoden-Seiten oder direkt mit
      deiner Frage. Wähle den Einstieg, der zu dir passt.
    </p>
  </div>
  <a class="bp-section-head__link" href="ueber/">Mehr über das Projekt →</a>
</div>

<div class="bp-section-head bp-section-head--sub">
  <div>
    <span class="bp-section-head__eyebrow">Weg 1 · Workshops</span>
    <h3>Drei Lernpfade im eigenen Tempo</h3>
    <p class="bp-section-head__lead">
      Jeder Workshop läuft vollständig im Browser (Python via Shinylive, keine Installation).
      Für Gruppen führen wir die Workshops auf Anfrage auch gemeinsam durch.
    </p>
  </div>
  <a class="bp-section-head__link" href="workshops/">Alle Workshops →</a>
</div>

<div class="bp-carousel bp-carousel--fill">
  <div class="bp-carousel__track">

    {% for key in ["power", "reliability", "thinking"] %}
    {% set w = workshops[key] %}
    <a class="bp-card" href="workshops/{{ w.slug }}/" style="text-decoration:none;color:inherit;">
      <span class="bp-card__num">{{ w.number }}</span>
      <span class="bp-card__tag">{{ icon(w.icon) }} {{ w.eyebrow.split(" · ")[1] }}</span>
      <h4 class="bp-card__title">{{ w.title }}</h4>
      <p class="bp-card__desc">{{ w.tagline }}</p>
      <div class="bp-card__meta">
        <span>{{ icon("kapitel") }} {{ w.chapters_count }} Kapitel</span>
        <span>{{ icon("zeit") }} {{ w.duration_self }}</span>
      </div>
    </a>
    {% endfor %}

  </div>
</div>

<div class="bp-section-head bp-section-head--sub">
  <div>
    <span class="bp-section-head__eyebrow">Weg 2 · Methoden</span>
    <h3>Die drei methodischen Fragen</h3>
    <p class="bp-section-head__lead">
      Drei Fragen, die jede empirische Studie beantworten sollte, und die Werkzeuge,
      mit denen sie sich tatsächlich beantworten lassen.
    </p>
  </div>
  <a class="bp-section-head__link" href="methoden/">Alle Methoden →</a>
</div>

<div class="bp-pillars">

  <a class="bp-pillar" href="methoden/effektgroessen/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.power.icon) }} FRAGE 01</div>
    <h4 class="bp-pillar__title">Gibt es einen Effekt, und wie groß?</h4>
    <p>
      Antwort: <strong>Effekte &amp; Effektgrößen.</strong> Cohens d, Hedges' g oder schlicht
      Mittelwerts&shy;differenzen liefern die Größe direkt. Der <span class="bp-nobr">p-Wert</span> kann das prinzipbedingt nicht.
    </p>
  </a>

  <a class="bp-pillar" href="methoden/stichproben/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.reliability.icon) }} FRAGE 02</div>
    <h4 class="bp-pillar__title">Wie verlässlich ist die Schätzung?</h4>
    <p>
      Antwort: <strong>Stichproben &amp; Präzision.</strong> Repräsentativität,
      Dropouts und Präzisions-Simulationen sagen mehr aus als jede pauschale Power-Tabelle.
    </p>
  </a>

  <a class="bp-pillar" href="methoden/bayesian/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.thinking.icon) }} FRAGE 03</div>
    <h4 class="bp-pillar__title">Was sagen die Daten über die Hypothese?</h4>
    <p>
      Antwort: <strong>Bayesianische Datenanalyse.</strong> Wahrscheinlich&shy;keiten für Hypothesen,
      Bayes-Faktoren und schrittweises Lernen aus Daten, statt eines Urteils „signifikant oder nicht“.
    </p>
  </a>

</div>

<div class="bp-section-head bp-section-head--sub">
  <div>
    <span class="bp-section-head__eyebrow">Weg 3 · Fragen</span>
    <h3>Starte mit deiner Frage</h3>
    <p class="bp-section-head__lead">
      Statt Methoden-Kapitel zu durchsuchen, wähle eine konkrete Frage und springe direkt
      ins passende Workshop-Kapitel.
    </p>
  </div>
  <a class="bp-section-head__link" href="fragen/">Alle Fragen →</a>
</div>

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for q in questions[:6] %}
    <a class="bp-card" href="fragen/#{{ q.key }}">
      <span class="bp-card__tag">{{ icon(q.icon) }} Frage</span>
      <h4 class="bp-card__title">{{ q.title | replace("p-Wert", "p&#8209;Wert") | replace(" %", "&nbsp;%") }}</h4>
      <p class="bp-card__desc">{{ q.lead | replace(" %", "&nbsp;%") | replace("Glaubwürdigkeitsintervall", "Glaubwürdigkeits&shy;intervall") }}</p>
      <div class="bp-card__meta">
        <span>{{ icon("link") }} {{ q.links | length }} Verweise</span>
      </div>
    </a>
    {% endfor %}
  </div>
</div>

<div class="bp-section-head">
  <div>
    <span class="bp-section-head__eyebrow">Ressourcen</span>
    <h2>Software, Literatur und Talks</h2>
    <p class="bp-section-head__lead">
      Eine kuratierte Auswahl: Werkzeuge und Quellen, mit denen wir selbst arbeiten und
      die wir guten Gewissens weiterempfehlen.
    </p>
  </div>
  <a class="bp-section-head__link" href="ressourcen/">Alle Ressourcen →</a>
</div>

<div class="bp-carousel">
  <div class="bp-carousel__track">

    <a class="bp-card" href="{{ links.jasp }}" target="_blank" rel="noopener">
      <span class="bp-card__tag">Software · Open Source</span>
      <h3 class="bp-card__title">JASP</h3>
      <p class="bp-card__desc">
        Statistiksoftware mit grafischer Oberfläche und erstklassiger Bayes-Implementierung,
        niederschwellig für Lehre und eigene Analysen.
      </p>
      <div class="bp-card__meta"><span>{{ icon("software") }} Windows · macOS · Linux</span></div>
    </a>

    <a class="bp-card" href="{{ links.jamovi }}" target="_blank" rel="noopener">
      <span class="bp-card__tag">Software · Open Source</span>
      <h3 class="bp-card__title">jamovi</h3>
      <p class="bp-card__desc">
        Modulare Plattform auf <span class="bp-nobr">R-Basis</span>. Klassische und bayesianische Tests stehen
        nebeneinander, erweiterbar mit zahlreichen Modulen.
      </p>
      <div class="bp-card__meta"><span>{{ icon("software") }} Windows · macOS · Linux</span></div>
    </a>

    <a class="bp-card" href="ressourcen/literatur/">
      <span class="bp-card__tag">Buch</span>
      <h3 class="bp-card__title">Statistical Rethinking</h3>
      <p class="bp-card__desc">
        Richard McElreaths Klassiker, wahrscheinlich der beste Einstieg in bayesianisches
        Denken überhaupt. Inklusive frei verfügbarer Vorlesungsreihe.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>{{ icon("video") }} Vorlesungsreihe</span></div>
    </a>

    <a class="bp-card" href="ressourcen/literatur/">
      <span class="bp-card__tag">Paper</span>
      <h3 class="bp-card__title">ASA Statement on <span class="bp-nobr">p-Values</span></h3>
      <p class="bp-card__desc">
        Wasserstein und Lazar (2016): der offizielle Konsens der American Statistical
        Association zur Auslegung des p-Werts.
      </p>
      <div class="bp-card__meta"><span>{{ icon("dokument") }} Paper</span><span>2016</span></div>
    </a>

    <a class="bp-card" href="ressourcen/videos/">
      <span class="bp-card__tag">Video</span>
      <h3 class="bp-card__title">Vorlesungsreihe McElreath</h3>
      <p class="bp-card__desc">
        Komplette „Statistical Rethinking“-Vorlesung, frei auf YouTube. Ideal als
        Begleitung zum Buch oder als eigenständiger Lernpfad.
      </p>
      <div class="bp-card__meta"><span>{{ icon("video") }} Playlist</span><span>EN</span></div>
    </a>

    <a class="bp-card" href="ressourcen/journals/">
      <span class="bp-card__tag">Journal</span>
      <h3 class="bp-card__title">BASP: Publizieren ohne <span class="bp-nobr">p-Werte</span></h3>
      <p class="bp-card__desc">
        <em>Basic and Applied Social Psychology</em> verzichtet seit 2015 vollständig auf
        <span class="bp-nobr">p-Werte</span> und auch auf Konfidenzintervalle. Wir empfehlen Intervalle ausdrücklich.
      </p>
      <div class="bp-card__meta"><span>{{ icon("journal") }} Journal</span><span>seit 2015</span></div>
    </a>

  </div>
</div>

<div class="bp-callout">
  <div style="grid-column: 1 / -1; text-align: center;">
    <h2>Fragen, Anfragen oder Kooperation?</h2>
    <p>
      Schreib uns direkt. Wir freuen uns über Nachrichten von Forschenden, Lehrenden und
      Institutionen, die die Methodenwende mittragen wollen.
    </p>
    <a class="bp-btn bp-btn--primary" href="mailto:{{ contact.email }}">{{ icon("post") }} E-Mail schreiben</a>
  </div>
</div>

<div class="bp-fundstrip">
  <span class="bp-fundstrip__intro">In Trägerschaft der HMU Erfurt, gefördert durch die VolkswagenStiftung.</span>
  <div class="bp-logobar">
    <div class="bp-logobar__item">
      <span class="bp-logobar__label">In Trägerschaft</span>
      <a class="bp-logobar__card" href="{{ links.hmu }}" target="_blank" rel="noopener">
        <img src="assets/HMU_Logo_Erfurt_transparent.png" alt="HMU Health and Medical University Erfurt">
      </a>
    </div>
    <div class="bp-logobar__item">
      <span class="bp-logobar__label">Gefördert durch</span>
      <a class="bp-logobar__card" href="{{ links.volkswagenstiftung }}" target="_blank" rel="noopener">
        <img src="assets/volkswagenstiftung.png" alt="VolkswagenStiftung">
      </a>
    </div>
  </div>
</div>
