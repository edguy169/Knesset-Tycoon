# Bau, Schnittstelle v1 (24. Dezember 2026)

Drei Teile werden gleichzeitig gebaut. Diese Datei ist die feste Grenze zwischen ihnen. Wer sie ändern muss, trägt es im eigenen Zwischenbericht unter „Schnittstelle“ ein und baut so, dass die alte Form weiter geht.

## Wem was gehört

| Teil | Branch | Dateien |
| --- | --- | --- |
| 1 Spieler | bau-spieler | kern/api.py, kern/spieler.py, kern/aktionen/, Eingriffe in die Entscheidungsstellen von kern, tests/test_spieler_*.py |
| 2 Spielstand und Daten | bau-speichern | kern/speichern.py, kern/anzeige.py, kern/statistik.py, kern/editor.py, koalition.misstrauen, daten/namen.json, tests/test_speichern_*.py, tests/test_anzeige_*.py |
| 3 Oberfläche | bau-oberflaeche | oberflaeche/ (alles), start.py, tests/test_oberflaeche_*.py |

Teil 1 fasst koalition.misstrauen nicht an, Teil 2 fasst sonst keine Entscheidungsstelle an, Teil 3 ändert nichts in kern.

## kern/api.py (Teil 1), einziger Zugang der Oberfläche zum Schreiben

```python
class Partie:
    s                      # Spielstand aus kern/zustand.py
    spieler                # Liste [{"nr": 0, "partei": "Yesh Atid", "name": "Spieler 1"}], 1 bis 4, bei Zuschauer leer
    am_zug                 # Nummer des Spielers am Zug, None beim Zuschauer
    optionen               # {"ereignisse": "historisch|locker|aus", "kommunal": "bezirk|ein_tag", "sprache": "de|en", ...}

    @classmethod
    def neu(cls, startwert, spieler, optionen=None) -> "Partie"
        # spieler = [{"partei": "Likud"}] oder [{"gruendung": {...Felder des Gründungsfensters...}}]
    def aktionen(self, bereich=None) -> list      # [{"name", "bereich", "parameter": {name: {"art","werte","min","max"}}, "erlaubt", "grund"}]
    def pruefen(self, name, **parameter) -> dict  # {"ok", "grund", "preis", "farbe", "folgen"}, ändert nichts, zieht keinen Zufall aus s.zufall
    def ausfuehren(self, name, **parameter) -> dict   # {"ok", "grund", "ergebnis"}
    def fragen(self) -> list        # offene Fragen an den Spieler am Zug [{"id","art","bildschirm","daten","antworten":[...],"pflicht":bool}]
    def antworten(self, frage_id, antwort, **parameter) -> dict
    def zug_beenden(self) -> dict   # {"woche_gerechnet": bool, "am_zug": nr, "meldungen": [...], "fragen": anzahl, "ende": None}
```

- Parteien, Gesetze, Regionen, Milieus und Politiker gehen immer mit dem internen Namen aus dem Code über die Grenze. Übersetzt wird erst in der Anzeige.
- „grund“ ist ein Kürzel wie "kein_geld" oder "sperre_ein_jahr", nie ein fertiger Satz. „farbe“ ist gruen, gelb, orange, rot oder schwarz. Erfolgschancen gehen nie als Zahl hinaus.
- „bildschirm“ in Fragen ist der Dateiname des Entwurfs ohne Endung, etwa "Koalition", "Listen", "Zustimmung", "Veto", "Verhandlung".
- Jede Aktion des Spielers läuft durch dieselbe Funktion, die der Computer benutzt. Wo der Computer Entscheidung und Ausführung in einer Funktion hat, wird sie in zwei geteilt.

## kern/speichern.py (Teil 2)

```python
def sichern(partie, pfad, titel="") -> None     # ganzer Zustand, auch die Modulvariablen, atomar geschrieben
def laden(pfad) -> Partie                       # danach rechnet woche() Zahl für Zahl gleich weiter
def liste(ordner) -> list                       # [{"pfad","titel","datum","partei","gespeichert_am","version"}], ohne ganz zu laden
```

Partie wird über __dict__ gesichert und ohne __init__ wieder aufgebaut, dadurch muss Teil 2 nichts vom Inneren wissen. Spielstände dürfen beim Laden keinen fremden Code ausführen können (kein nacktes pickle.load).

## kern/anzeige.py (Teil 2)

```python
def partei(name) -> str; def politiker(name) -> str; def gesetz(name, sprache="de") -> str; def option(gesetz, stufe, sprache="de") -> str
def region(name, sprache="de") -> str; def ressort(name, sprache="de") -> str; def liste(name) -> str
def meldung(eintrag, sprache="de") -> str       # Eintrag aus s.chronik, echte Namen ersetzt, verständlicher Text
```

## kern/statistik.py (Teil 2), nur lesend

```python
def chronik_regierungen(s), chronik_wahlen(s), chronik_aemter(s), verlauf(s, was)   # ab 1948 mit daten/chronik_vor_2015.json, danach das laufende Spiel
```

## oberflaeche/ (Teil 3)

- oberflaeche/ansichten.py liest den Spielstand und gibt je Bildschirm ein Dict für die Seite zurück, `ansicht(partie, bildschirm, **parameter)`. Schreibt nie in s und zieht keinen Zufall aus s.zufall.
- oberflaeche/fenster.py öffnet pywebview, die Seiten rufen Python über eine js_api mit `ansicht`, `pruefen`, `ausfuehren`, `fragen`, `antworten`, `zug_beenden`, `sichern`, `laden`, `liste`.
- oberflaeche/sprache/de.json und en.json, jeder Text der Oberfläche über einen Schlüssel.
- Solange Teil 1 und 2 nicht da sind, arbeitet Teil 3 mit oberflaeche/attrappe.py, die dieselben Klassen und Funktionen hat und einen echten Spielstand aus kern.spiel benutzt.

## Gemeinsame Regeln

| Regel | Genau |
| --- | --- |
| Rechnung ohne Spieler | bleibt Zahl für Zahl gleich. Prüfen mit `python3 tests/abdruck.py 60` (15 Sekunden) und vor jeder Abgabe `python3 tests/abdruck.py 260` (gut 1 Minute). tests/abdruck.json wird nicht neu geschrieben |
| feste Tests | tests/test_*.py bleiben grün und werden nicht gelockert |
| lange Läufe | keine über 72 Läufe, keine GitHub Actions. Größere Läufe als Bitte in den Bericht |
| Regeln des Spiels | kommen aus dem Konzept (/home/claude/bau/konzept.md) und uebergabe/doc_aenderungen.md, die neuere Doc-Änderung gilt. Nichts erfinden. Fehlt eine Regel, Vorschlag bauen, im Code und im Bericht markieren, weiterarbeiten |
| fremder Code | in /home/claude/decomp*, /home/claude/ma und /home/claude/statesman höchstens lesen, nie ausführen |
| Halbfertiges | jede Aktion ist ganz da oder als erlaubt=False mit grund "noch_nicht_gebaut" gemeldet, nichts tut nur so |
