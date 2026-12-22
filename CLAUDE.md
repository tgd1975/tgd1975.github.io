# tgd1975.github.io

Die Übersicht über alle Projektseiten von tgd1975 auf GitHub Pages: https://tgd1975.github.io/. Sie ist eine
einzige statische Seite (`index.html`) ohne Build-Schritt. Was auf `main` liegt, ist nach 30–60 s online.

## Vom Besitzer festgelegt (2026-12-22)

- **Alle** Repos mit GitHub Pages stehen drauf. Ausnahmen gibt es nur auf sein Wort; sie stehen in `AUSGELASSEN`
  in `tools/pruefen.py`.
- **Immer weißer Grund**, kein dunkles Schema – die weißen Augen der Eule sind der Grund. Statt hell und dunkel zu
  prüfen, wird hier geprüft, dass ein dunkel eingestelltes System trotzdem die weiße Seite zeigt.
- **Unten die Eule**, das Logo des Besitzers. Sie ist unverändert übernommen aus
  `~/Projekte/pytree/basis/gestaltung/logo/strix-leiste.svg` und steht rechts, bündig mit der Spalte. Ihr rotes Band
  läuft links und rechts über den Fensterrand und endet unten mit seiner schwarzen Linie. Darunter hat die Eule
  immer einen kleinen weißen Balken (ein Zwölftel der Leistenhöhe). Form, Augen und Farben
  (`#f00`, `#000`, `#fff`) bleiben, wie sie sind. `eule.svg` ist das Symbol im Browser-Tab.
- Jedes Projekt bekommt ein Kärtchen: Name, ein Satz, die Sprache der Seite, Link zum Quelltext.

## Kärtchen

- Ein Satz auf Deutsch, auch wenn die Seite englisch ist, mit 15–30 Wörtern. Er sagt, was das Projekt ist und tut,
  und endet mit einem Punkt.
- Die Sprache ist `Deutsch` oder `Englisch`. Erst stehen alle deutschen Kärtchen, dann die englischen, ein neues
  Kärtchen kommt ans Ende seiner Gruppe.
- Das Kärtchen verlinkt die eigentliche Startseite, nicht eine Weiterleitung. Den Quelltext-Link gibt es nur bei
  öffentlichen Repos.
- Die genaue HTML-Form steht im Agenten `projekt-leser`.

## Arbeiten

- Neues Projekt, fehlendes Projekt, Projekt herausnehmen, Text ändern: Skill `projekt-aufnehmen`. Er lässt den
  Agenten `projekt-leser` das Kärtchen vorschlagen.
- Vor jedem Commit: `uv run tools/pruefen.py 2>&1 | cat` (Exit 0) und `tools/ansehen.sh <Scratchpad>/ansehen`, dann
  die Bilder ansehen.
- Fertig heißt veröffentlicht: Commit direkt auf `main`, Push, warten, bis die neue Fassung ausgeliefert wird (Skill
  `projekt-aufnehmen`, Schritt 5).
- Alle Texte in österreichischem Standarddeutsch (Jänner, heuer, Hausübung).
