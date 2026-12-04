#!/bin/bash
# Druckt die Spickzettel aus docs/cheatsheets/*.html als PDF (A4 quer) in denselben Ordner.
# Aufruf:  bash tools/spickzettel/pdf.sh [Ordner für Bildschirmaufnahmen]
# Mit Ordner entstehen zusätzlich Aufnahmen bei 1366 px und bei schmalem Fenster (Sichtprüfung).
# Chrome-Pfad und Profilordner lassen sich über CHROME und SPICK_PROFIL überschreiben.
HIER="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HIER/../.." && pwd)"
win() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else echo "$1"; fi; }
D="$(win "$REPO/docs/cheatsheets")"
CH="${CHROME:-C:/Program Files/Google/Chrome/Application/chrome.exe}"
PROF="$(win "${SPICK_PROFIL:-$HOME/.cache/chp-spick}")"   # kurzer fester Ordner, wird am Ende gelöscht
SHOTS=""; [ -n "$1" ] && mkdir -p "$1" && SHOTS="$(win "$(cd "$1" && pwd)")"
kopflos() { "$CH" --headless=new --disable-gpu --no-first-run --user-data-dir="$PROF" --virtual-time-budget=5000 "$@" >/dev/null 2>&1; }
for f in "$D"/*.html; do
  b=$(basename "$f" .html)
  kopflos --no-pdf-header-footer --print-to-pdf="$D/$b.pdf" "file:///$f"
  echo "PDF: $b.pdf"
  if [ -n "$SHOTS" ]; then
    kopflos --hide-scrollbars --window-size=1366,2000 --screenshot="$SHOTS/$b-1366.png" "file:///$f"
    kopflos --hide-scrollbars --window-size=500,6000 --screenshot="$SHOTS/$b-schmal.png" "file:///$f"
  fi
done
rm -rf "$PROF"
