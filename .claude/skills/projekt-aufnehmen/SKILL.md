---
name: projekt-aufnehmen
description: Ein Projekt mit eigener GitHub-Pages-Seite auf die Übersicht https://tgd1975.github.io/ bringen – nachsehen, ob Pages läuft, das Kärtchen vom Agenten projekt-leser vorschlagen lassen, einsetzen, prüfen, ansehen, veröffentlichen und kontrollieren, dass es online ist. Auch – nachsehen, welche Projekte fehlen; ein Projekt herausnehmen; den Text eines Kärtchens ändern. Verwenden bei „nimm X auf“, „X hat jetzt eine Seite“, „neues Projekt auf die Übersicht“, „fehlt was?“, „ist die Übersicht aktuell?“, „nimm X raus“, „anderer Text für X“.
---

# Projekt aufnehmen

Der Besitzer hat entschieden (2026-12-22): **Alle** seine Repos mit GitHub Pages stehen auf der Übersicht. Ein
neues kommt also ohne Rückfrage dazu; herausgenommen wird nur auf sein Wort.

Alle Befehle an der Repo-Wurzel (`~/Projekte/tgd1975.github.io`). `uv` ist ein Snap: immer `2>&1 | cat`, den
Exit-Code liefert `${PIPESTATUS[0]}`.

## 0. Was fehlt?

```sh
uv run tools/pruefen.py 2>&1 | cat; echo "Exit ${PIPESTATUS[0]}"
```

Jede Zeile `FEHLT:` ist ein Repo mit Pages ohne Kärtchen. Nennt der Besitzer ein Repo selbst, gilt es auch dann,
wenn es (noch) nicht in der Liste steht – dann bei Schritt 1 nachsehen, warum.

## 1. Läuft die Seite?

```sh
gh api repos/tgd1975/<repo>/pages -q '.html_url'
curl -sL -o /dev/null -w '%{http_code} %{url_effective}\n' https://tgd1975.github.io/<repo>/
```

Kein Pages oder kein 200: Das Kärtchen wartet. Pages einzuschalten und die Seite zu bauen ist Sache des Projekts
selbst (sein Chat). Sag dem Besitzer das in einer Zeile und hör auf.

## 2. Kärtchen vorschlagen lassen

Agent `projekt-leser` mit dem Repo-Namen und, falls vorhanden, den Wünschen des Besitzers zum Text. Er liefert das
fertige HTML und die offenen Punkte. Was davon Technik ist (Adresse, Sprache), löst du selbst. Ob persönliche
Inhalte auf die Übersicht dürfen, entscheidet der Besitzer: Frag ihn dann, bevor du weitermachst.

## 3. Einsetzen

In `index.html` innerhalb von `<ul class="projekte">`: erst alle deutschen Kärtchen, dann die englischen. Ein
neues Kärtchen kommt **ans Ende seiner Sprachgruppe**. Sonst ändert sich nichts an der Seite.

## 4. Prüfen und ansehen

```sh
uv run tools/pruefen.py 2>&1 | cat; echo "Exit ${PIPESTATUS[0]}"     # muss „Alles in Ordnung“ und Exit 0 sein
tools/ansehen.sh <Scratchpad>/ansehen
```

Die Bilder ansehen (Read):

- `breit.png`: Kärtchen vollständig, Raster gleichmäßig, die Eule unten rechts.
- `breit-dunkel.png`: auch bei dunkel eingestelltem System weißer Grund.
- `breit-150.png`: das rote Band endet unten mit seiner schwarzen Linie, darunter ein kleiner weißer Balken bis
  zum Fensterrand, über die ganze Breite gleich.
- `handy.png`: Kärtchen untereinander, nichts abgeschnitten.

## 5. Veröffentlichen

Direkt auf `main` (kein Zweig zum Ausprobieren):

```sh
git add -A && git commit -m "Übersicht: <Name> aufgenommen" && git push
```

Der Commit endet mit der Co-Authored-By-Zeile. Dann warten, bis GitHub Pages die neue Fassung ausliefert (meist
30–60 s). `?t=` umgeht den Zwischenspeicher:

```sh
for i in $(seq 1 30); do curl -s "https://tgd1975.github.io/?t=$RANDOM$i" | grep -q 'tgd1975.github.io/<repo>/' \
  && { echo "online nach $((i*10)) s"; break; }; sleep 10; done
uv run tools/pruefen.py 2>&1 | cat
```

## 6. Melden

Eine Zeile: das Projekt steht auf https://tgd1975.github.io/, dazu der Satz des Kärtchens. Zeigt der Browser des
Besitzers noch die alte Fassung, hilft einmal neu laden.

## Herausnehmen

Nur auf Wunsch des Besitzers: das `<li class="projekt">` löschen und das Repo in `AUSGELASSEN` in
`tools/pruefen.py` eintragen, mit Grund und Datum („Besitzer 2026-…: …“). Sonst meldet die Prüfung es als fehlend.
Dann Schritte 4–6.

## Text ändern

Gibt der Besitzer den Wortlaut vor, setze ihn direkt ein. Sonst schreibt der Agent `projekt-leser` einen neuen
Vorschlag nach seinem Wunsch. Dann Schritte 4–6.

## Stolpersteine

- Leitet die Wurzel eines Projekts nur weiter, verlinkt das Kärtchen die eigentliche Startseite
  (vanillekipferl-combo → `/vanillekipferl-combo/docs/`).
- Privates Repo mit Pages: Kärtchen ohne Quelltext-Link, sonst meldet `pruefen.py` einen Fehler.
- Ein Repo hat kein Pages mehr: `pruefen.py` gibt einen Hinweis aus. Frag den Besitzer, ob das Kärtchen gehen soll.
