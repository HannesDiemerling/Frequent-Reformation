---
title: Workshops
hide:
  - toc
---

{% from "icons.html" import icon %}

{% from "anfrage.html" import anfrage_link with context %}
{% from "spickzettel.html" import spick_md, spick_html with context %}

<section class="bp-hero" style="padding: 3.5rem 2rem 4rem 2rem;">
  <div class="bp-hero__inner" style="grid-template-columns: 1fr;">
    <div>
      <span class="bp-hero__eyebrow"><span class="dot"></span> Im eigenen Tempo · kostenfrei</span>
      <h1>Drei Workshops, <span class="grad">im eigenen Tempo</span>.</h1>
      <p class="bp-hero__lead">
        Alle Inhalte laufen vollständig im Browser, kostenfrei, ohne Installation und ohne
        Anmeldung. Lerne <strong>im eigenen Tempo</strong> oder frag für deine Gruppe einen
        <strong>geführten Workshop</strong> an.
      </p>
    </div>
  </div>
</section>

<div class="bp-section-head">
  <div>
    <span class="bp-section-head__eyebrow">Inhalte</span>
    <h2 id="waehle-deinen-workshop">Wähle deinen Workshop</h2>
    <p class="bp-section-head__lead">
      Jeder Workshop steht für sich. Wenn du neu einsteigst, empfehlen wir die gezeigte
      Reihenfolge.
    </p>
  </div>
  <a class="bp-section-head__link" href="../fragen/">Hilfe bei der Auswahl → Fragen</a>
</div>

{% for key in ["power", "reliability", "thinking"] %}
{% set w = workshops[key] %}

<article class="bp-workshop">
  <header class="bp-workshop__head bp-tone-{{ w.tone }}">
    <div class="bp-workshop__motiv">{{ icon(w.icon) }}</div>
    <div>
      <span class="bp-workshop__eyebrow">{{ w.eyebrow.split(" · ")[0] }}<span class="bp-eyebrow-extra"> · {{ w.eyebrow.split(" · ")[1] }}</span></span>
      <h3 class="bp-workshop__title">{{ w.title }}</h3>
      <p class="bp-workshop__subtitle">{{ w.subtitle }}</p>
    </div>
  </header>

  <div class="bp-workshop__body">
    <p class="bp-workshop__tagline">{{ w.tagline }}</p>

    <div class="bp-workshop__meta">
      <span>{{ icon("kapitel") }} <strong>{{ w.chapters_count }}</strong> Kapitel</span>
      <span>{{ icon("zeit") }} Im eigenen Tempo: {{ w.duration_self }}</span>
      <span>{{ icon("gruppe") }} Geführt: auf Anfrage</span>
    </div>

    <div class="bp-workshop__modes">

      <div class="bp-mode bp-mode--self">
        <div class="bp-mode__head">
          <span class="bp-pill bp-pill--live">Im eigenen Tempo</span>
          <strong>jederzeit</strong>
        </div>
        <p>{{ w.goal_self }}</p>
        <a class="bp-btn bp-btn--primary" href="{{ w.base }}/" target="_blank" rel="noopener">
          {{ icon("start") }} Workshop starten
        </a>
      </div>

      <div class="bp-mode bp-mode--guided">
        <div class="bp-mode__head">
          <span class="bp-pill bp-pill--live">Geführt</span>
          <strong>auf Anfrage</strong>
        </div>
        <p>{{ w.goal_guided }}</p>
        <a class="bp-btn bp-btn--ghost" href="{{ anfrage_link(w.title) }}">
          {{ icon("post") }} Geführten Workshop anfragen
        </a>
      </div>

    </div>

    <div class="bp-workshop__footer">
      <a class="bp-section-head__link" href="{{ w.slug }}/">
        Mehr Details &amp; Kapitelübersicht →
      </a>
      <span class="bp-workshop__spick">{{ spick_html(spickzettel[key], "../") }}</span>
    </div>
  </div>
</article>

{% endfor %}

**Für alle drei Workshops:** Der Spickzettel „{{ spickzettel.berichten.title }}“ zeigt auf {{ spickzettel.berichten.pages }}, wie du ein Ergebnis mit Effekt, Unsicherheit und Bedeutung berichtest. {{ spick_md(spickzettel.berichten, "../") }}

## Empfohlener Lernpfad

<div class="bp-timeline">
  {% for key in ["power", "reliability", "thinking"] %}
  {% set w = workshops[key] %}
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt {{ w.number }}</div>
    <h3 class="bp-timeline__title">{{ w.title }}</h3>
    <p>{{ w.tagline }}</p>
  </div>
  {% endfor %}
</div>

## Häufige Fragen

<div class="bp-faq">
  <details>
    <summary>Muss ich etwas installieren oder ein Konto anlegen?</summary>
    <p>Nein. Alle Inhalte laufen direkt im Browser (Python via Shinylive). Keine Installation, kein Konto.</p>
  </details>
  <details>
    <summary>Gibt es geführte Workshops?</summary>
    <p>Ja. Wir führen jeden der drei Workshops auf Anfrage für eure Gruppe durch, online oder vor Ort. Der Knopf „Geführten Workshop anfragen“ beim jeweiligen Workshop öffnet eine vorbereitete E-Mail in deinem Mailprogramm.</p>
  </details>
  <details>
    <summary>Erhalte ich ein Zertifikat?</summary>
    <p>Für die Workshops im eigenen Tempo gibt es kein Zertifikat. Eine ECTS-Anrechnung klärst du mit deiner Hochschule.</p>
  </details>
  <details>
    <summary>In welcher Sprache sind die Workshops?</summary>
    <p>Auf Deutsch.</p>
  </details>
  <details>
    <summary>Kann ich die Inhalte wiederverwenden?</summary>
    <p>Ja. Texte und Abbildungen stehen unter CC BY 4.0, nutzbar für Lehre und Schulung mit Quellenangabe. Der Quellcode steht unter der MIT-Lizenz. Das Logo ist ausgenommen.</p>
  </details>
</div>
