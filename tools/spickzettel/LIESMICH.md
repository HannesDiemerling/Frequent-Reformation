# Spickzettel bauen

Vier druckbare Blätter (A4 quer) unter `docs/cheatsheets/`: je eines für die drei Workshops (zwei Seiten) und
„Ergebnisse berichten“ (eine Seite), jeweils als HTML und PDF.

| Datei | Zweck |
|---|---|
| `src/*.html` | Inhalt der Blätter. Spalten als `<div class="sp">`, Seitenwechsel mit `<!--SEITE-->`, Abbildungen als `{{fig:name}}`. **Hier wird korrigiert, nie im erzeugten HTML.** |
| `build.py` | Rechnet die Abbildungen (SVG, Funktionen `f_name`), setzt Kopf, Fuß und Leiste und schreibt `docs/cheatsheets/<Blatt>.html`. Titel, Seitentitel und Adressen stehen in `BLAETTER`. |
| `pdf.sh` | Druckt die HTML-Dateien mit Chrome headless als PDF in denselben Ordner. |
| `calc.py` | Rechnet die Zahlen der Blätter nach (nur Ausgabe auf der Konsole). |
| `verlinkung.md` | Wo die Blätter verlinkt werden sollen, mit Beschreibung je Blatt. |
| `docs/cheatsheets/spickzettel.css` | Gestaltung, von Hand gepflegt (liegt bei den Blättern, weil sie die Datei laden). |

## Bauaufruf

Aus dem Stamm des Repos, mit der Bau-Umgebung (`numpy`, `scipy`, optional `Pillow`):

```bash
PY=C:/Users/hanne/.cache/bp-build/venv/Scripts/python.exe
$PY tools/spickzettel/build.py          # alle vier Blätter, oder: build.py workshop-02
bash tools/spickzettel/pdf.sh           # PDF neu drucken
```

`pdf.sh` startet Chrome mit einem eigenen kurzen Profilordner (`~/.cache/chp-spick`) und löscht ihn danach.
Ein anderer Chrome-Pfad oder Profilordner: `CHROME=… SPICK_PROFIL=… bash tools/spickzettel/pdf.sh`.

## Prüfen nach jeder Änderung

Ein Blatt hat feste Maße, zu viel Text läuft unten aus der Spalte. Deshalb:

```bash
$PY tools/spickzettel/build.py --pruef <Ordner außerhalb von docs/>
bash tools/spickzettel/pdf.sh <Ordner für Aufnahmen>
```

- `--pruef` legt je Seite eine Datei mit Messskript ab. In Chrome geöffnet (oder mit `--dump-dom`) steht im
  Element `#chk`, wie viel Platz je Spalte frei ist. Unter etwa −1,7 mm ragt Text aus dem Block.
- `pdf.sh <Ordner>` legt Aufnahmen der Bildschirmansicht ab (1366 px und schmales Fenster).
- PDF ansehen: W01 bis W03 je zwei Seiten, „Ergebnisse berichten“ eine Seite, nichts abgeschnitten.

## Regeln

- Zahlen kommen aus den Workshop-Kapiteln (`Bayesian_Power`, `True_Reliability`, `Thinking_Bayesian`). Ändert
  sich dort eine Zahl, hier nachziehen. Die Abbildungen rechnen mit denselben Startwerten wie die Apps
  (`np.random.seed(42)`), `build.py` prüft einige davon mit `assert`.
- Sprach-Konventionen wie im Hub (`CLAUDE.md`): Du-Form, keine Gedankenstriche, Dezimalkomma, statistische
  Kennwerte mit Punkt (p = 0.041, d = 0.50). `build.py` bricht bei einem Gedankenstrich ab.
- Kleinste Schrift 7,5 pt. Beschriftungen in Abbildungen stehen in SVG-Einheiten (7,7 Einheiten, bei 180
  Einheiten Bildbreite auf einer Spalte sind das knapp 7,8 pt).
- Beschriftungen über Punkten oder Linien bekommen die Klasse `h` (weiße Unterlage). Kein weißer Textrand über
  `paint-order`: Chrome schreibt den im PDF als zweiten Textlauf.
- Kein fremder Server: Schrift, Logo und Favicon kommen aus `docs/assets/`.
