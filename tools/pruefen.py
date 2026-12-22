#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Prüft die Übersicht index.html.

Ohne Netz (--offline): Aufbau jedes Kärtchens, Reihenfolge, weißer Grund, die Eule unten.
Mit Netz (Standard): dazu der Abgleich mit allen Repos von tgd1975, die GitHub Pages haben (über `gh`),
und dass jede verlinkte Seite und jeder Quelltext-Link mit HTTP 200 antwortet.

Aufruf an der Repo-Wurzel:  uv run tools/pruefen.py 2>&1 | cat     (Exit-Code: ${PIPESTATUS[0]})
Endet mit Exit 1, wenn etwas nicht passt.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

BENUTZER = "tgd1975"
SEITEN = f"https://{BENUTZER}.github.io/"
QUELLE = f"https://github.com/{BENUTZER}/"
WURZEL = Path(__file__).resolve().parent.parent

# Repos mit Pages, die bewusst NICHT auf der Übersicht stehen – nur auf Wunsch des Besitzers, mit Grund.
AUSGELASSEN: dict[str, str] = {
    f"{BENUTZER}.github.io": "die Übersicht selbst",
}

SPRACHEN = ("Deutsch", "Englisch")  # in dieser Reihenfolge stehen die Kärtchen

# Was an Aussehen feststeht (Besitzer 2026-12-22) – Bruchstücke, die in index.html vorkommen müssen …
PFLICHT = {
    '<meta name="color-scheme" content="light">': "immer weißer Grund (kein dunkles Schema)",
    '<footer class="unten">': "die Eule steht unten",
    'preserveAspectRatio="xMaxYMax meet"': "die Eule sitzt rechts und unten bündig",
    'd="M-5000,143.50L-5000,77.50L': "das Band läuft links über den Fensterrand und endet unten mit seiner Linie",
    'L5000,77.50L5000,143.50Z"': "das Band läuft rechts über den Fensterrand und endet unten mit seiner Linie",
    "padding-bottom: calc(var(--leiste) / 12); /* weißer Balken unter der Eule */":
        "unter dem Band hat die Eule immer einen kleinen weißen Balken",
    '<circle cx="103.5" cy="77.38" r="48.65"/>': "die Augen der Eule sind unverändert",
    '<circle cx="213.5" cy="77.38" r="48.65"/>': "die Augen der Eule sind unverändert",
}
# … und die nicht vorkommen dürfen.
VERBOTEN = {
    "prefers-color-scheme": "kein dunkles Schema – die weißen Augen der Eule sind der Grund",
}


class Kaertchen:
    def __init__(self) -> None:
        self.titel = ""
        self.seite = ""
        self.satz = ""
        self.sprache = ""
        self.quelle = ""

    @property
    def repo(self) -> str:
        rest = self.seite.removeprefix(SEITEN)
        return rest.split("/", 1)[0]


class Leser(HTMLParser):
    """Sammelt die <li class="projekt">-Kärtchen aus index.html."""

    def __init__(self) -> None:
        super().__init__()
        self.kaertchen: list[Kaertchen] = []
        self.k: Kaertchen | None = None
        self.feld: str | None = None
        self.in_h2 = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        klassen = (a.get("class") or "").split()
        if tag == "li" and "projekt" in klassen:
            self.k = Kaertchen()
            self.kaertchen.append(self.k)
            return
        if self.k is None:
            return
        if tag == "h2":
            self.in_h2 = True
        elif tag == "a" and self.in_h2:
            self.k.seite = a.get("href", "")
            self.feld = "titel"
        elif tag == "p":
            self.feld = "satz"
        elif tag == "span" and "sprache" in klassen:
            self.feld = "sprache"
        elif tag == "a" and "quelle" in klassen:
            self.k.quelle = a.get("href", "")

    def handle_endtag(self, tag):
        if tag == "li":
            self.k = None
        elif tag == "h2":
            self.in_h2 = False
        if tag in ("a", "p", "span"):
            self.feld = None

    def handle_data(self, data):
        if self.k is not None and self.feld:
            alt = getattr(self.k, self.feld)
            setattr(self.k, self.feld, " ".join((alt + " " + data).split()))


def pruefe_seite(html: str, fehler: list[str]) -> list[Kaertchen]:
    for stueck, grund in PFLICHT.items():
        if stueck not in html:
            fehler.append(f"index.html: fehlt `{stueck}` – {grund}")
    for stueck, grund in VERBOTEN.items():
        if stueck in html:
            fehler.append(f"index.html: enthält `{stueck}` – {grund}")

    leser = Leser()
    leser.feed(html)
    liste = leser.kaertchen
    if not liste:
        fehler.append("index.html: kein einziges Kärtchen (<li class=\"projekt\">) gefunden")

    gesehen: dict[str, str] = {}
    for k in liste:
        name = k.titel or k.seite or "?"
        if not k.titel:
            fehler.append(f"Kärtchen {name}: kein Name im <h2><a>")
        if not k.seite.startswith(SEITEN) or not k.repo:
            fehler.append(f"Kärtchen {name}: die Seite `{k.seite}` liegt nicht unter {SEITEN}<repo>/")
        elif not k.seite.endswith("/") and not k.seite.endswith(".html"):
            fehler.append(f"Kärtchen {name}: die Adresse `{k.seite}` endet weder auf / noch auf .html")
        if not k.satz:
            fehler.append(f"Kärtchen {name}: kein Satz im <p>")
        elif not k.satz.endswith("."):
            fehler.append(f"Kärtchen {name}: der Satz endet nicht mit einem Punkt")
        if k.sprache not in SPRACHEN:
            fehler.append(f"Kärtchen {name}: Sprache „{k.sprache}“ – erlaubt sind {', '.join(SPRACHEN)}")
        if k.quelle and k.quelle.rstrip("/").lower() != (QUELLE + k.repo).lower():
            fehler.append(f"Kärtchen {name}: Quelltext-Link `{k.quelle}` passt nicht zu {QUELLE}{k.repo}")
        schluessel = k.repo.lower()
        if schluessel in gesehen:
            fehler.append(f"Kärtchen {name}: das Repo {k.repo} steht schon bei {gesehen[schluessel]}")
        gesehen[schluessel] = name

    reihe = [SPRACHEN.index(k.sprache) for k in liste if k.sprache in SPRACHEN]
    if reihe != sorted(reihe):
        fehler.append("Reihenfolge: erst alle deutschen Kärtchen, dann die englischen")
    return liste


def pages_repos() -> dict[str, bool]:
    """Alle eigenen Repos mit GitHub Pages: Name -> öffentlich?"""
    erg = subprocess.run(
        ["gh", "api", "--paginate", "user/repos?affiliation=owner&per_page=100",
         "-q", ".[] | select(.has_pages) | [.name, .private] | @json"],
        capture_output=True, text=True,
    )
    if erg.returncode != 0:
        raise RuntimeError(f"gh api user/repos schlug fehl: {erg.stderr.strip()}")
    repos = {}
    for zeile in erg.stdout.splitlines():
        name, privat = json.loads(zeile)
        repos[name] = not privat
    return repos


def http_status(url: str) -> int | str:
    anfrage = urllib.request.Request(url, headers={"User-Agent": "pruefen.py"})
    try:
        with urllib.request.urlopen(anfrage, timeout=20) as antwort:
            return antwort.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # Netz weg, Zeitüberschreitung …
        return f"{type(e).__name__}: {e}"


def pruefe_netz(liste: list[Kaertchen], fehler: list[str], hinweise: list[str]) -> None:
    repos = pages_repos()
    gelistet = {k.repo.lower(): k for k in liste}
    for name, oeffentlich in sorted(repos.items(), key=lambda x: x[0].lower()):
        if name in AUSGELASSEN:
            continue
        k = gelistet.get(name.lower())
        if k is None:
            fehler.append(f"FEHLT: {name} hat GitHub Pages ({SEITEN}{name}/), aber kein Kärtchen "
                          f"– Skill projekt-aufnehmen, oder auf Wunsch des Besitzers in AUSGELASSEN eintragen")
        elif not oeffentlich and k.quelle:
            fehler.append(f"Kärtchen {k.titel}: {name} ist privat – den Quelltext-Link weglassen")
    namen = {n.lower() for n in repos}
    for k in liste:
        if k.repo and k.repo.lower() not in namen:
            hinweise.append(f"Kärtchen {k.titel}: {k.repo} hat laut GitHub kein Pages (mehr) – prüfen, ob das Kärtchen bleibt")
    for k in liste:
        for url in filter(None, (k.seite, k.quelle)):
            status = http_status(url)
            if status != 200:
                fehler.append(f"Kärtchen {k.titel}: {url} antwortet mit {status}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--offline", action="store_true", help="ohne Abgleich mit GitHub und ohne Link-Prüfung")
    args = ap.parse_args()

    fehler: list[str] = []
    hinweise: list[str] = []
    html = (WURZEL / "index.html").read_text(encoding="utf-8")
    liste = pruefe_seite(html, fehler)
    if not args.offline:
        try:
            pruefe_netz(liste, fehler, hinweise)
        except RuntimeError as e:
            fehler.append(str(e))

    print(f"{len(liste)} Kärtchen: " + ", ".join(f"{k.titel} ({k.sprache})" for k in liste))
    for h in hinweise:
        print("Hinweis:", h)
    for f in fehler:
        print("Fehler:", f)
    if fehler:
        print(f"{len(fehler)} Fehler.")
        return 1
    print("Alles in Ordnung" + (" (ohne Netz geprüft)." if args.offline else " – Abgleich mit GitHub und alle Links geprüft."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
