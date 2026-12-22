#!/usr/bin/env bash
# Bildschirmfotos der Übersicht mit Chrome ohne Fenster:
#   breit.png           1280 × 900
#   breit-dunkel.png    1280 × 900, System auf dunkel – muss trotzdem weiß sein
#   breit-150.png       1280 × 900 bei 150 % Skalierung – unter der schwarzen Linie des Bands ein kleiner weißer Balken
#   handy.png           390 × 1700 bei 3-facher Pixeldichte
#
# Aufruf:  tools/ansehen.sh <Ordner für die Bilder> [URL]
# Ohne URL wird die lokale index.html fotografiert, mit https://tgd1975.github.io/ die ausgelieferte Fassung.
set -euo pipefail

ziel=${1:?Ordner für die Bilder angeben, z. B. das Scratchpad}
url=${2:-"file://$(cd "$(dirname "$0")/.." && pwd)/index.html"}
chrome=$(command -v google-chrome || command -v chromium || command -v chromium-browser) || {
  echo "Kein Chrome oder Chromium gefunden." >&2
  exit 1
}
mkdir -p "$ziel"

foto() { # <datei> <breite,höhe> [weitere Schalter …]
  local datei=$1 groesse=$2
  shift 2
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size="$groesse" "$@" \
    --screenshot="$ziel/$datei" "$url" 2>/dev/null
  echo "$ziel/$datei"
}

foto breit.png 1280,900
foto breit-dunkel.png 1280,900 --force-dark-mode --blink-settings=preferredColorScheme=0
foto breit-150.png 1280,900 --force-device-scale-factor=1.5
foto handy.png 390,1700 --force-device-scale-factor=3
