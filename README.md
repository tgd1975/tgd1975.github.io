# tgd1975.github.io

Übersicht über meine Projektseiten auf GitHub Pages: https://tgd1975.github.io/

Eine einzige statische Seite (`index.html`), immer auf weißem Grund. Unten steht die Eule, ihr Band läuft über die
ganze Fensterbreite (als SVG direkt in `index.html`); `eule.svg` ist das Symbol im Browser-Tab.

Ein neues Projekt mit eigener Seite bekommt in `index.html` ein Kärtchen wie die anderen: Name, ein Satz, Sprache,
Link zum Quelltext.

## Unterseite `disney/`

Alle Langfilme der Walt Disney Animation Studios und von Pixar mit Kurzfassung, aufregendstem Moment,
Altersempfehlung (JMK, sonst FLIMMO) und Trailer: https://tgd1975.github.io/disney/. Eine einzelne Datei (`disney/index.html`); fällt ein Trailer auf YouTube weg, dort in `TRAILER` die Video-ID tauschen.
`https://tgd1975.github.io/disney/#pruefen` spielt alle Trailer an und nennt die, die nicht mehr gehen.

## Neues Projekt aufnehmen

Mit Claude Code in diesem Ordner: „nimm `<repo>` auf“ oder „fehlt was auf der Übersicht?“ – das übernimmt der Skill
`projekt-aufnehmen` (`.claude/skills/`), der Agent `projekt-leser` (`.claude/agents/`) schlägt das Kärtchen vor.
Die Regeln stehen in `CLAUDE.md`.

Werkzeuge, an der Repo-Wurzel:

- `uv run tools/pruefen.py` – Aufbau der Kärtchen, weißer Grund, die Eule unten; Abgleich mit allen Repos, die Pages
  haben (über `gh`), und alle Links (mit `--offline` nur die Seite selbst).
- `tools/ansehen.sh <Ordner>` – Bildschirmfotos breit, mit dunkel eingestelltem System, bei 150 % und am Handy.
