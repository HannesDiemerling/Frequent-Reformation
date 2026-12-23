"""SVGs im gebauten Hub prüfen. Aufruf nach dem Build: python tools/icons_test.py [site_dir]"""
from collections import Counter
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


def pruefen(site):
    fehler = []
    motive = Counter()
    seiten = 0
    quelle = Path(__file__).resolve().parents[1] / "docs"
    for md in sorted(quelle.rglob("*.md")):
        rel = md.relative_to(quelle)
        if rel.parts[0] == "folien" or rel.parts[0].startswith("_"):
            continue
        ordner = rel.parent if md.stem == "index" else rel.with_suffix("")
        ziel = site / ordner / "index.html"
        if not ziel.is_file():
            fehler.append(f"{rel}: gebaute Seite fehlt")
            continue
        seite = ziel.read_text(encoding="utf-8")
        # Nur die eigenen Inline-SVGs, ohne die Steuerelemente von Material.
        icons = re.findall(r'<svg class="bp-icon [^>]*>.*?</svg>', seite, re.S)
        if not icons and 'from "icons.html" import icon' in md.read_text(encoding="utf-8"):
            fehler.append(f"{rel}: kein Icon gerendert")
        if icons:
            seiten += 1
        for svg in icons:
            try:
                bild = ET.fromstring(svg)
            except ET.ParseError as exc:
                fehler.append(f"{rel}: ungültiges SVG ({exc})")
                continue
            name = bild.get("class").split()[-1].removeprefix("bp-icon--")
            motive[name] += 1
            if not any(el.tag in {"path", "circle", "rect", "ellipse"} for el in bild.iter()):
                fehler.append(f"{rel}: leeres Icon {name}")
            if bild.get("aria-hidden") != "true" or bild.get("focusable") != "false":
                fehler.append(f"{rel}: dekoratives Icon {name} im Fokus oder Lesefluss")
            if any("id" in el.attrib or "href" in el.attrib for el in bild.iter()):
                fehler.append(f"{rel}: Icon {name} enthält eine ID oder einen Verweis")
        if rel.as_posix() == "fragen/index.md":
            fragen = re.findall(r'<details class="bp-question[ "].*?</details>', seite, re.S)
            if not fragen or any(karte.count("bp-icon--thema ") != 1 for karte in fragen):
                fehler.append(f"{rel}: pro Frage wird genau ein Themenmotiv erwartet")

    print(f"{sum(motive.values())} Icons mit {len(motive)} Motiven auf {seiten} Seiten")
    for meldung in fehler:
        print(meldung)
    return 1 if fehler or not motive else 0


if __name__ == "__main__":
    sys.exit(pruefen(Path(sys.argv[1] if len(sys.argv) > 1 else "site")))
