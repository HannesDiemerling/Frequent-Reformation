# Spickzettel: Verlinkung

Arbeitsnotiz für die Steuerung, kein Seiteninhalt (liegt deshalb unter `tools/`, nicht unter `docs/`).
Stand 2026-12-04: Die Blätter sind fachlich gegengelesen und aus `tools/spickzettel/` neu erzeugt.
**Im Hub verlinkt** (Stand 2026-12-04): `workshops/index.md`, die drei Workshop-Detailseiten, `methoden/index.md`,
die drei Methoden-Seiten und `ressourcen/index.md`. Daten in `mkdocs.yml` → `extra.spickzettel`, absolute
Adressen in `extra.links.spick_*` und `spick_*_pdf`. In den Workshops ist noch nichts verlinkt.

Alle Blätter liegen in `docs/cheatsheets/`, im Hub also unter `/cheatsheets/<Datei>`. Die HTML-Datei ist die
Bildschirmansicht mit den Knöpfen „PDF herunterladen“ und „Zurück zum Workshop“, die PDF-Datei gleichen Namens
ist die Druckfassung (A4 quer). Empfehlung: Adressen als Einträge in `extra.links` anlegen (z. B.
`spick_power`, `spick_reliability`, `spick_thinking`, `spick_berichten`), dann ziehen Hub, Folien und QR-Codes nach.

| Blatt | Beschreibung in einem Satz | Dateien | Wo verlinken |
|---|---|---|---|
| Spickzettel Workshop 01 · Beyond Significance | p-Wert, Stichprobengröße, Konfidenzintervall, Effekt in echten Einheiten, Cohens d, praktische Bedeutsamkeit und Publikationsbias auf zwei Seiten, mit Rechenweg und Berichtssatz. | `workshop-01-beyond-significance.html`, `workshop-01-beyond-significance.pdf` | Workshop 01: Startseite und Abschlussseite, dazu die Begriffe-Seite. Hub: `docs/workshops/` Detailseite Workshop 01 und die Karte in `docs/workshops/index.md`. Methoden-Seite „Effekte & Effektgrößen“. |
| Spickzettel Workshop 02 · Repräsentativität & Stichprobengröße | Stichprobe und Population, Zufallsfehler gegen Verzerrung, Dropouts, p-Hacking, Stichprobenplanung und Konfidenzintervall auf zwei Seiten, mit Planungsliste in sieben Schritten. | `workshop-02-repraesentativitaet-stichprobengroesse.html`, `workshop-02-repraesentativitaet-stichprobengroesse.pdf` | Workshop 02: Startseite, Abschlussseite, Begriffe-Seite. Hub: Detailseite Workshop 02 und Karte in `docs/workshops/index.md`. Methoden-Seite „Stichproben & Präzision“. |
| Spickzettel Workshop 03 · Denke Bayesianisch | Zwei Lesarten von Wahrscheinlichkeit, Bayes-Theorem, Prior, Likelihood, Posterior, Vorhersage und MCMC auf zwei Seiten, mit Formeln, Zahlenbeispiel und Berichtssatz. | `workshop-03-denke-bayesianisch.html`, `workshop-03-denke-bayesianisch.pdf` | Workshop 03: Startseite, Abschlussseite, Begriffe-Seite. Hub: Detailseite Workshop 03 und Karte in `docs/workshops/index.md`. Methoden-Seite „Bayesianische Datenanalyse“. |
| Spickzettel Ergebnisse berichten · Effekt, Unsicherheit, Bedeutung | Eine Seite für alle drei Workshops: die drei methodischen Fragen als Wegweiser, vier Angaben je Ergebnissatz, Satzbausteine, Intervall gegen Relevanzschwelle, Ersatz für „signifikant“ und eine Prüfliste. | `ergebnisse-berichten.html`, `ergebnisse-berichten.pdf` | Hub: `docs/workshops/index.md` (unter den drei Workshops), Methoden-Übersicht bei den drei methodischen Fragen, Ressourcen-Seite, passende Antworten auf der Fragen-Seite. Workshops: jeweils auf der Abschlussseite neben dem eigenen Spickzettel. |

Gemeinsame Datei: `spickzettel.css`. Die Blätter laden Schrift, Logo und Favicon aus `docs/assets/`
(`../assets/fonts/`, `../assets/apple-touch-icon.png`, `../assets/favicon-32.png`), es wird kein fremder Server
kontaktiert. Wer die Blätter an einen anderen Ort legt, nimmt diese Dateien mit oder passt die Pfade an
(`LOGO`, `ICON` in `build.py`, `@font-face` in `spickzettel.css`).

Der Knopf „Zurück zum Workshop“ zeigt auf die Startseite des jeweiligen Workshops, beim vierten Blatt auf die
Workshops-Seite des Hubs. Diese vier Adressen stehen in `build.py` (`BLAETTER`, Feld `adr`), nicht in `mkdocs.yml`: Die Blätter sind
eigenständige HTML-Dateien und laufen nicht durch die Makros. Ändert sich eine Adresse in `extra.links`, hier
nachziehen und neu bauen. Dieselbe Adresse steht ausgeschrieben in der Fußzeile jedes Blatts.
