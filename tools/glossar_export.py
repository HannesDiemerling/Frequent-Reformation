"""Glossar: eine Quelle für den Hub und die drei Workshops.

Glossar geändert -> Skript ausführen -> in den drei Workshops committen.

    python tools/glossar_export.py           # schreibt die Kopien in die drei Workshops
    python tools/glossar_export.py --check   # meldet jede Kopie, die nicht zur Quelle passt (Exit 1)

(Python aus C:/Users/hanne/.cache/bp-build/venv, braucht nur pyyaml.)

Die Quelle ist mkdocs.yml -> extra.glossary. Daraus entstehen:
  - im Hub beim Bauen: die Daten in jeder Seite (overrides/main.html) und die
    Datei glossar/glossar.json (dieser Datei als MkDocs-Hook, siehe hooks: in mkdocs.yml)
  - in jedem Workshop-Repo (Nachbarordner dieses Repos), byte-gleich in allen drei:
      assets/glossar.json   die Begriffe (Anker-id, Hauptform, alle Schreibweisen, Kurztext)
      assets/glossar.js     Kopie von docs/javascripts/glossar.js (Markieren und Tooltip)
      assets/glossar.css    Kopie von docs/stylesheets/glossar.css (Aussehen)

Als Hook prüft die Datei beim Bauen außerdem die Quelle (doppelte ids, doppelte
Schreibweisen, fehlender Text) und legt die Reihenfolge der Glossar-Seite fest
(sortierung: deutsche Lexikon-Reihenfolge, ä wie a). Jede Unstimmigkeit ist eine
Warnung, mit `mkdocs build --strict` bricht der Build ab.
"""
import json
import logging
import pathlib
import sys
import unicodedata

HUB = pathlib.Path(__file__).resolve().parent.parent
GITHUB = HUB.parent
WORKSHOPS = ["Bayesian_Power", "True_Reliability", "Thinking_Bayesian"]
GLOSSAR_URL = "https://hannesdiemerling.github.io/Frequent-Reformation/glossar/"
KOPIEN = {
    "assets/glossar.js": HUB / "docs/javascripts/glossar.js",
    "assets/glossar.css": HUB / "docs/stylesheets/glossar.css",
}

log = logging.getLogger("mkdocs.hooks.glossar")


# ------------------------------------------------------------------ Daten
def daten(extra):
    """Die Glossar-Daten in der Form, die glossar.js liest."""
    begriffe = []
    for g in extra.get("glossary") or []:
        formen = []
        for f in [g.get("term")] + list(g.get("forms") or []) + list(g.get("auch") or []):
            if f and f not in formen:
                formen.append(f)
        begriffe.append({
            "id": g.get("id"),
            "term": g.get("term"),
            "formen": formen,
            "auch": list(g.get("auch") or []),
            "text": g.get("text"),
        })
    namen = [w.get("title") for w in (extra.get("workshops") or {}).values() if w.get("title")]
    return {
        "hinweis": "Erzeugt aus mkdocs.yml (extra.glossary) im Hub-Repo Frequent-Reformation "
                   "mit tools/glossar_export.py. Nicht von Hand ändern.",
        "glossar_url": GLOSSAR_URL,
        "namen": namen,
        "begriffe": begriffe,
    }


def als_text(d):
    return json.dumps(d, ensure_ascii=False, indent=1) + "\n"


def sortierschluessel(s):
    """Deutsche Lexikon-Reihenfolge: ä wie a, ß wie ss, Wort für Wort."""
    s = s.lower().replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return "".join(c if c.isalnum() else " " for c in s)


def anzeigeschluessel(g):
    t = g.get("term") or ""
    # Formelzeichen (η², ω², R̂) stehen unter ihrem ausgeschriebenen Namen
    if not ("a" <= sortierschluessel(t)[:1] <= "z") and g.get("auch"):
        t = g["auch"][0]
    return sortierschluessel(t)


def pruefen(extra):
    """Liste von Befunden (leer = in Ordnung)."""
    befunde = []
    liste = extra.get("glossary") or []
    ids, formen = {}, {}
    for g in liste:
        gid = g.get("id")
        if not gid or not g.get("term") or not g.get("text"):
            befunde.append(f"Eintrag ohne id, term oder text: {g!r}")
            continue
        if gid in ids:
            befunde.append(f"id doppelt: {gid}")
        ids[gid] = g
        for f in [g["term"]] + list(g.get("forms") or []) + list(g.get("auch") or []):
            k = f.replace("\u2019", "'")
            if k in formen and formen[k] != gid:
                befunde.append(f"Schreibweise „{f}“ steht bei {formen[k]} und bei {gid}")
            formen[k] = gid
        if not ("a" <= anzeigeschluessel(g)[:1] <= "z"):
            befunde.append(f"{gid}: Begriff beginnt nicht mit einem Buchstaben von A bis Z. "
                           "Ausgeschriebenen Namen als ersten Eintrag unter auch angeben (η² -> Eta-Quadrat).")
    return befunde


# ------------------------------------------------------------------ MkDocs-Hook
def _vor_macros(f):
    # on_config muss vor dem macros-Plugin laufen: Es kopiert extra beim eigenen
    # on_config, später ergänzte Schlüssel (sortierung) sähe glossar.md sonst nicht.
    try:
        from mkdocs.plugins import event_priority
        return event_priority(100)(f)
    except ImportError:
        return f


@_vor_macros
def on_config(config):
    extra = config["extra"]
    for b in pruefen(extra):
        log.warning("Glossar: %s", b)
    # Reihenfolge der Seite /glossar/: deutsche Lexikon-Reihenfolge (ä wie a),
    # Formelzeichen unter ihrem ausgeschriebenen Namen (η² unter E)
    for g in extra.get("glossary") or []:
        g["sortierung"] = anzeigeschluessel(g)
    d = daten(extra)
    d["glossar_url"] = None   # im Hub rechnet glossar.js die Adresse selbst aus
    extra["glossar_daten"] = d
    return config


def on_post_build(config):
    ziel = pathlib.Path(config["site_dir"]) / "glossar" / "glossar.json"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(als_text(daten(config["extra"])), encoding="utf-8", newline="\n")


# ------------------------------------------------------------------ Kommandozeile
def mkdocs_extra():
    import yaml

    class Lader(yaml.SafeLoader):
        pass

    # mkdocs.yml enthält !!python/name:-Angaben (Emoji); für das Glossar egal
    Lader.add_multi_constructor("tag:yaml.org,2002:python/", lambda l, s, n: None)
    with open(HUB / "mkdocs.yml", encoding="utf-8") as f:
        return yaml.load(f, Lader)["extra"]


def soll():
    """{relativer Pfad: Bytes} wie sie in jedem Workshop liegen sollen."""
    out = {"assets/glossar.json": als_text(daten(mkdocs_extra())).encode("utf-8")}
    for rel, quelle in KOPIEN.items():
        out[rel] = quelle.read_bytes().replace(b"\r\n", b"\n")
    return out


def main(argv):
    pruefe = "--check" in argv
    extra = mkdocs_extra()
    befunde = pruefen(extra)
    for b in befunde:
        print("Quelle:", b)
    dateien = soll()
    abweichend = 0
    for ws in WORKSHOPS:
        for rel, inhalt in dateien.items():
            p = GITHUB / ws / rel
            ist = p.read_bytes() if p.exists() else None
            if pruefe:
                if ist is None or ist.replace(b"\r\n", b"\n") != inhalt:
                    abweichend += 1
                    print(f"WEICHT AB: {ws}/{rel}" + (" (fehlt)" if ist is None else ""))
            elif ist != inhalt:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(inhalt)
                print(f"geschrieben: {ws}/{rel}")
    n = len(extra.get("glossary") or [])
    if pruefe:
        if abweichend or befunde:
            print(f"{abweichend} Kopie(n) passen nicht zur Quelle. Abhilfe: python tools/glossar_export.py, "
                  "dann in den Workshops committen.")
            return 1
        print(f"Alle Kopien in {len(WORKSHOPS)} Workshops passen zur Quelle ({n} Begriffe).")
        return 0
    print(f"Fertig: {n} Begriffe. Jetzt in den drei Workshops committen.")
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
