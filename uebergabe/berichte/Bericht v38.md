# Bericht v38 (13. Dezember 2026, Folgeauftrag zu Bericht v37, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v422 (v417 mit 300, 302, 303), Stand a912ce9 |
| Jetzt | dazu 304 (FAN 1), 305 (Doc R3), 306 (Berichtigung Regierungsbildung), feste Tests grün (12), Messung läuft (v431 bis v434) |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 307, Fragen ab FAO, Problemliste ab 84 |

## Schritt 1, FAN 1 und FAN 2

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FAN 1 | Minderheit vergleicht in der Nachverhandlung mit dem Weiterregieren | Standard, KT_AUS=nv_vergleich, doc_aenderungen 304 mit Doc-Zusatz |
| FAN 2 | R3 bleibt hinter dem Schalter | doc_aenderungen 305, Zeile Pragmatisch und neuer Absatz mit Grund und Messungen v427 bis v430, Problemliste 83 geschlossen |

## Schritt 2, keine Regierung aus der Wahl 2015 (Punkt 3)

### a. Zerlegung (Läufe nachgespielt mit lauf.py, Ausgabe der Antworten je Versuch mit KT_DBG_FORM=1, uebergabe/diag/bildung_2015.py)

| Lauf | Sitze Likud, Kulanu, JH, Shas, UTJ, YB | Block | was die Bildung versucht | woran es scheitert |
| --- | --- | --- | --- | --- |
| v417/v422 Lauf 17 | 28, 10, 9, 7, 6, 7 | 60 | Mehrheit, drei Versuche des Likud. 1 Likud, Kulanu, JH, Shas, YB (Summe YB −5,3, verdeckt +2,2, gegen), 2 Likud, ZU, Kulanu (ZU −2,2, verdeckt −2,6, gegen), 3 kein frischer Versuch. Gantz und Yesh Atid gibt es noch nicht, die ZU hat keine Option, bei der alle ja sagen. Dann Minderheit, wieder Likud, Kulanu, JH, Shas, YB und tote Optionen, die Minderheiten kommen nie dazu | YB und ZU sagen gegen, ein Gegenangebot gibt es nicht, weil der Likud nicht unter seine beste andere Option fallen darf (224), und diese Option ist die jeweils andere schon gescheiterte. In der Bildung mit Tolerierern verbraucht jede tote Option einen Versuch, eine Minderheit wird nie geprüft. Die Minderheit mit YB als Tolerierer bekäme YB −5,1, damit nein, eine Enthaltung trägt seit Entscheidung V keine Minderheit |
| v417/v422 Lauf 26 | 30, 9, 10, 7, 6, 6 | 62 | drei Versuche, alle mit YB (Likud, Kulanu, JH, Shas, YB, dann Likud, ZU, Kulanu, YB, dann Likud, Kulanu, JH, YB, UTJ). Die Option Likud, Kulanu, JH, Shas, UTJ (62 Sitze, alle ja, Wert 113,5) wird nie versucht | YB sagt jedes Mal gegen (Strippenzieher, Ja ab 5, Summe 0,7, dann −14,6 und −10,4). Ein aufgedeckter Partner zählt in der Erfolgschance schon ab −15 als Erfolg, also bleiben alle Optionen mit YB vorn, obwohl er gegen sagt und kein Gegenangebot kommt |
| v423 Lauf 16 | 29, 10, 8, 7, 6, 6 | 60 | wie Lauf 17 | wie Lauf 17 |

Echt hätte Netanyahu bei 60 eine Minderheit mit Duldung gebildet oder Lieberman geholt. Gegenrede zum Absurden bei 60, im Mai 2019 lag der Block ohne Yisrael Beiteinu bei 60, Lieberman verweigerte sich, es kam zur Neuwahl, genau das ist das Vorbild von Entscheidung V. Bei 62 ist die Neuwahl dagegen klar ein Fehler.

### b. Warum test_regierung_2015 grün ist

Der Test ruft nur regierung.bilden mit 100 verdeckten Werten auf, mit den echten Sitzen 2015 aus dem Verhandlungstest (Likud 30, Block 61), ohne Spiel. Block 60 und die Sitze der Läufe kommen dort nie vor, Lauf 26 (Block 62) mit Kulanu 9 und JH 10 auch nicht.

### c. Behoben mit den vorhandenen Mechanismen (306, Standard) und Vorschläge (FAO 1, FAO 2)

| Nr | Was | Art |
| --- | --- | --- |
| 306 a | eine schon gescheiterte Option ist keine andere Option mehr für den Boden der Gegenangebote (224, Doc „übrige Optionen“) | Berichtigung, Standard, KT_AUS=alt_gescheitert |
| 306 b | in der Bildung mit Tolerierern verbraucht eine schon versuchte oder chancenlose Option keinen Versuch (Lücke 266 galt nur für die Bildung mit Mehrheit) | Berichtigung, Standard, KT_AUS=tol_frisch |
| FAO 1 | ein aufgedeckter Partner zählt in der Erfolgschance nur, wenn er ohne Gegenangebot ja sagt (Ja-Grenze 0, Strippenzieher 5, statt −15) | Vorschlag, KT_AN=aufgedeckt_ja |
| FAO 2 | eine Enthaltung des Tolerierers trägt die Minderheit wieder, wenn sie mehr Ja als Nein hat (Doc vor Entscheidung V), die Kosten der Minderheit bleiben | Vorschlag, KT_AN=enthaltung_traegt |

Proben (nachgespielt bis Juni 2015). 306 allein, Lauf 17 versucht jetzt im dritten Versuch die Minderheit Likud, Kulanu, JH, Shas, UTJ mit YB als Tolerierer, YB sagt nein, weiter Neuwahl. Mit FAO 1, Lauf 26 bildet im zweiten Versuch Likud, Kulanu, JH, Shas, UTJ. Mit FAO 1 und FAO 2, Lauf 17 bildet die Minderheit Likud, Kulanu, JH, Shas, UTJ mit YB als Tolerierer. v423 Lauf 16 (Block 60) mit FAO 1 allein weiter Neuwahl.
