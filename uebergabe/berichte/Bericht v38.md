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
| 307 | bis zur sechsten Umfrage seit der Wahl gibt es keinen positiven Neuwahlanreiz (Doc Wissen „wartet so von selbst“). Vorher trat die Union aus der Regierung Likud, ZU, Kulanu am Tag des Amtsantritts aus und erzwang die zweite Wahl 2015 | Berichtigung, Standard, KT_AUS=anreiz_warten |
| FAP | der andere Kandidat geht ohne Rotation nur mit −20 als Juniorpartner (alte Regel --kandidat des Verhandlungstests, nie im Doc) | Vorschlag, KT_AN=kandidat_junior |

Proben (nachgespielt bis Juni 2015). 306 allein, Lauf 17 versucht jetzt im dritten Versuch die Minderheit Likud, Kulanu, JH, Shas, UTJ mit YB als Tolerierer, YB sagt nein, weiter Neuwahl. Mit FAO 1, Lauf 26 bildet im zweiten Versuch Likud, Kulanu, JH, Shas, UTJ. Mit FAO 1 und FAO 2, Lauf 17 bildet die Minderheit Likud, Kulanu, JH, Shas, UTJ mit YB als Tolerierer. v423 Lauf 16 (Block 60) mit FAO 1 allein weiter Neuwahl.

Proben zu 307 und FAP. 307, 7 Läufe mit Likud, ZU, Kulanu nachgespielt bis Juni 2016, keine zweite Wahl, die Union bleibt. FAP (mit FAO 1, FAO 2, 307), nachgespielt bis Juli 2015, v433 Läufe 14 und 15 (Block 62 und 63) bilden Likud, Kulanu, JH, Shas, UTJ, Läufe 21 und 31 (62 und 61) und alle 5 Läufe mit Block 60 weiter mit der Union. In Lauf 31 bewertet der Likud die Union mit 118,5 vor Likud, Kulanu, JH, Shas, UTJ mit 116,8 (weniger Partner, mehr Ressorts), die Union kommt mit dem Abzug noch auf 8,4 und sagt ja.

### d. Gegenproben (Prüfung auf Absurdes und uebergabe/diag, Werkzeug gegenprobe.py, erste Regierung aus der Wahl 2015)

| Messung | Stand | ohne Regierung 2015 | zweite Wahl 2015 | ab 61 Sitzen | bei 60 Sitzen |
| --- | --- | --- | --- | --- | --- |
| v431 | Standard mit 306, Startwerte 0 | 2 (17, 26) | 3 (12 Austritt der Union, 17, 26) | LKJSU 25, Likud ZU Kulanu 4, LKJS mit YB 2, keine 1 | Likud ZU Kulanu 2, LKJS mit YB 1, keine 1 |
| v432 | dasselbe, Startwerte 100 | 1 (16) | 4 (1, 17, 34 Austritt der Union, 16) | LKJSU 29, LKJS mit YB 1, Likud ZU Kulanu 1 | Likud ZU Kulanu 4, keine 1 |
| v433 | mit FAO 1 und FAO 2, Startwerte 0 | 0 | 1 (12 Austritt der Union) | LKJSU 26, Likud ZU Kulanu 4, LKJS mit YB 2 | Likud ZU Kulanu 2, LKJSU toleriert von YB 1, LKJS mit YB 1 |
| v434 | dasselbe, Startwerte 100 | 0 | 3 (1, 17, 34 Austritt der Union) | LKJSU 29, LKJS mit YB 1, Likud ZU Kulanu 1 | Likud ZU Kulanu 4, LKJSU toleriert von YB 1 |
| v435 | Standard mit 306 und 307, Startwerte 0 | 2 (17, 26) | 2 (17, 26) | wie v431 | wie v431 |

LKJSU heißt Likud, Kulanu, JH, Shas, UTJ, LKJS mit YB heißt Likud, Kulanu, JH, Shas, Yisrael Beiteinu. Startwahl in allen Messungen im Band (Block 60 bis 62 in 31 bis 34 von 36 Läufen, Anspruch erfüllt). Feste Tests mit 306 und 307 grün (12).

Ergebnis. Erfüllt mit FAO 1, FAO 2 und 307, eine Regierung aus der Wahl 2015 in allen Läufen, keine zweite Wahl 2015 durch den Austritt der Union. Nicht erfüllt, bei 61 und mehr Sitzen bildet der Likud in 1 bis 4 Läufen mit der Union und Kulanu und in 1 bis 2 Läufen mit Yisrael Beiteinu statt UTJ, bei 60 in 2 bis 4 Läufen mit der Union. Beides ist nach dem Doc gerechnet, der Likud bewertet die Option höher und der Partner sagt ja. Gegen die Union der Vorschlag FAP, gegen Yisrael Beiteinu statt UTJ kein Vorschlag (echt galten die sechs Sitze von Yisrael Beiteinu als fest eingeplant, Lieberman sagte am 4. Mai 2015 ab, zwei Tage vor der Frist, Times of Israel und AFP bei Ahram). Zur Union, nach Liebermans Absage spielten Likud und Union eine Einheitsregierung herunter (Al Jazeera, 4. Mai 2015).
