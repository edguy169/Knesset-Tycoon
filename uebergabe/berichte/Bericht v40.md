# Bericht v40 (14. Dezember 2026, Folgeauftrag zu Bericht v38, nach Großlauf 1, wird nach jedem Schritt fortgeschrieben)

**Stand für den Großlauf.** folgt nach der Abschlussmessung.

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v38 (nur das Absurde, kein Band, keine neuen Mechanismen). Nachtrag 1 zu v37 ist in Bericht v39 erledigt |
| Werkzeuge | wie Bericht v38. Neu, lauf.py schreibt buendnis_log (je Anschluss und Fusion Lager und Abstand zum Zeitpunkt), kern/buendnis.py gibt mit KT_DBG_ANSCHL=1 je geprüftem Paar Summe, Lager, Gespräch und Abstand aus (nur Ausgabe) |
| Nächste Nummer | doc_aenderungen 309, Fragen ab FAR, Problemliste ab 89 |

## Schritt 1, FAO 1 im Standard

308, Schalter KT_AUS=aufgedeckt_ja. Feste Tests grün (12).

## Befund, Großlauf 1 lässt sich hier nicht genau nachrechnen

Derselbe Commit da57595 mit KT_AN=aufgedeckt_ja und PYTHONHASHSEED=0 gibt hier (Linux, Python 3.13.18 und 3.14.6, numpy 2.5) die Wahl 2015 gleich, die erste Wahl ab 2019 schon anders (Lauf 41 und 6 ab November 2019, Lauf 28 ab Juni 2020). Auch PYTHONUTF8=1 wie im Starter ändert nichts. Die Läufe sind auf demselben Rechner bitgleich, über Betriebssysteme hinweg nicht, vermutlich wegen kleiner Unterschiede in den mathematischen Funktionen, die der chaotische Verlauf vergrößert. Für die Zerlegung nehme ich deshalb gleichartige Fälle aus meinen eigenen Messungen (v439, v440), die hier genau nachrechenbar sind.

## Schritt 4 a, Prüfpunkte Absurdes (parallel)

Neue Fälle in tests/verlauf/auswertung.py, alle Fälle sind Prüfpunkte mit Grenze 0 (NEIN ab einem Lauf), dazu die Zeile „Prüfpunkte Absurdes ok oder NEIN“. Der Fall „arabische Liste als Partner von Likud, JH, Bennett oder YB“ prüft jede Regierung in regierung_bw, also auch Erweiterung und Minderheit, er zählt die 4 Läufe aus dem Befund schon (12, 166, 202, 211). Der Likud-Fall nimmt das politische Lager aus dem neuen Protokoll buendnis_log, in Läufen ohne Protokoll eine Liste der Parteien außerhalb des rechten Lagers.

| Prüfpunkt | Großlauf 1 (300) | v439 | v440 |
| --- | --- | --- | --- |
| arabische Liste als Partner von Likud, JH, Bennett oder YB | 4 NEIN | 0 | 0 |
| Tkuma, RZ oder Otzma als Tolerierer mit arabischer Liste | 0 | 1 NEIN | 0 |
| Partei Netanyahu mit Hadash oder Balad | 0 | 0 | 0 |
| keine Regierung aus der Wahl 2015 bei Block ab 61 | 0 (mit FAO 1) | 1 NEIN (ohne FAO 1) | 0 |
| Likud unter 10 Sitzen vor 2019 | 0 | 0 | 0 |
| Likud schließt sich einer Partei außerhalb des rechten Lagers an | 15 NEIN | 0 | 2 NEIN |
| YB geht in einer religiösen Partei auf | 30 NEIN | 2 NEIN | 1 NEIN |

Auskunft Großlauf 1. Der Likud schließt sich an Kulanu 17, Yesh Atid 8, Partei Netanyahu 4, Partei Gantz 4, Awoda 3 und weitere. Wahlen ohne Liste mit dem Likud 2021 5, 2022 8, 2023 19, 2024 18, 2025 23, 2026 26, ohne Likud bei der Wahl 2026 in 32 Läufen. YB geht in 161 von 300 Läufen in einer anderen Partei auf (Likud 69, Jüdisches Heim 19, Kulanu 12, Partei Bennett 12, Tkuma 11).
