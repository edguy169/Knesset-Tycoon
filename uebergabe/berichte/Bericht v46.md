# Bericht v46 (16. Dezember 2026, Folgeauftrag zu Bericht v45)

**Stand für den Großlauf.** STAND

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v45 (16. Dezember 2026, 10:10) |
| Arbeitskopie | /home/claude/knesset-tycoon, Zweig fable |
| Messungen | MESSUNGEN |
| Werkzeuge | /home/claude/werkzeug und uebergabe/diag |
| Nächste Nummer | NUMMERN |

## Abschnitt 4, Entscheidungen aus v45

| Punkt | Umsetzung |
| --- | --- |
| a FBP | 347 im Standard. Wert der Eigenständigkeit plus 1 je Sitz bei der besten Knessetwahl der letzten 10 Jahre (S), mal Typ des Chefs. Messschalter KT_AUS=eigen_beste |
| b FBQ | später in eigener Runde |
| c FBR | 348 hinter Schalter KT_AN=verfahren_polar. Der Teil des Ansehens aus Verfahren (ruhe_recht und stoss_recht, 133 und 194) zählt in der Eignung nur halb |
| d FBS | 341 und 343 bleiben aus, Zeitpunkt und Abklingen der Partei Bennett in Abschnitt 3 |
| e FBT | 339 im Standard, Messschalter KT_AUS=treue_programm |
| f 346 | bleibt aus |

Betroffene feste Tests grün (test_listen_2015, test_richtung, test_abspaltung).

## Abschnitt 1, Absturz des Likud

### 1a, die fünf Fälle je Halbjahr

Werkzeug crash_spur.py (Umfrage, Chef, Bindung je Milieu, Anteil des Likud je Milieu in Punkten der Stimmen im Land, Gewinner je Milieu, Ereignisse), Ausgaben in /tmp/crash. Jeder Lauf auf seinem eigenen Stand (v498 auf s451, v530 und v531 auf s463, v550 und v551 auf s465).

| Lauf | Verlauf | Was den Likud kostet (Halbjahr, Punkte im Land) |
| --- | --- | --- |
| v498 Lauf 3 | Netanyahu im April 2020 verurteilt, Katz Chef (Ansehen 49, dann 38), Likud 26 Sitze (Wahl Juni 2020), 18, 13. Sa'ar stürzt Katz im August 2021, 31 Sitze, dann im Wahlkampf 2022 13. Shalom stürzt Sa'ar (Oktober 2022), 15 bis 21. Sa'ar tritt im Januar 2024 aus, danach geht der Likud auf | erstes Halbjahr 2022 Traditionelle −6,6 an die Liste YB mit einer Abspaltung (+3,9), Haredim (+1,5) und Kulanu (+1,4), Russischsprachige −1,7 an YB |
| v530 Lauf 13 | Netanyahu bleibt Chef. Im Juni 2023 spaltet sich eine Gruppe mit 4 Sitzen ab, dabei halbiert sich die Bindung aller Traditionellen an den Likud (0,74 auf 0,37). Juli 2025 26 Sitze, im August verlässt Bennett seine eigene Partei und gründet Partei Bennett 2 (Neuheitsbonus voll), Wahl November 2025 Likud 5, danach Anschluss an YB | zweites Halbjahr 2025 Traditionelle −4,1 (an Partei Bennett 2 +6,2), Russischsprachige −5,5 (Partei Bennett 2 +2,8, YB +2,5), säkulare Peripherie −4,0 (Kulanu +2,2, YB +1,5) |
| v531 Lauf 27 | Netanyahu bleibt Chef bis zur Verurteilung im Januar 2023, Regev gründet im Dezember 2021 eine eigene Partei (Likud im Halbjahr −4,4 bei den Traditionellen, an sie +6,8). Unter Katz Juli 2023 37 Sitze, Januar 2024 14, Juli 2024 8. Im Januar 2024 gründen Sa'ar, Ya'alon und ein Bedarfspolitiker aus Kulanu neue Parteien | erstes Halbjahr 2024 Traditionelle −6,6 an neue Parteien (+10,0) und Likud-Abspaltungen (+2,9). Zweites Halbjahr 2023 Russischsprachige −3,1 an die Mitte (+3,3) |
| v550 Lauf 35 | Netanyahu bleibt Chef, 31 Sitze im Januar 2024, Liste mit Tkuma und Otzma, im Juli 12. Netanyahu verlässt den Likud im November 2025 im Streit um die Richtung (Nationalreligiöse), Katz Chef, 5 Sitze | erstes Halbjahr 2024 Traditionelle −4,7 (Haredim +2,7, JH-Lager +2,2), Russischsprachige −3,9 (YB +3,3) |
| v551 Lauf 9 | Netanyahu im April 2022 verurteilt, Barkat Chef (Ansehen 69 bis 73), 32 Sitze im Juli 2023, 16, 12, 9. Barkat verlässt den Likud im August 2025 im Streit um die Richtung, Galant Chef, danach geht der Likud auf | erstes Halbjahr 2024 Traditionelle −5,1 an Likud-Abspaltungen (Liste mit Partei Regev +4,9), zweites Halbjahr 2025 an neue Parteien (+8,1 bei den Traditionellen, +7,4 bei den Russischsprachigen) |

Über alle Läufe (absturz.py, an jeder Wahl ab 2016 und an den Stichtagen) fällt der Likud in 40 bis 45 von 72 Läufen mindestens einmal unter 12 Sitze (v515 und v516 45, v530 und v531 40, v550 und v551 43). Beim ersten Absturz ist in 32 bis 34 Fällen Netanyahu der Chef. Der Absturz hängt also nicht am Weggang Netanyahus.

### 1b, Kanäle

Werkzeug crash_kanal.py. Im Halbjahr vor dem Absturz (T1) wird der Zustand des Wählermodells festgehalten, am Tief (T2) je Kanal auf den Stand von T1 zurückgesetzt, alles ohne Ausgangswert. Positiv heißt, der Kanal kostet den Likud so viele Punkte.

| Lauf (T1 bis T2) | Likud T1 / T2 | Laune | Amt | Kandidat | Bindung | Kerninteressen | Neue Parteien | alle zusammen und Amt | nicht zugeordnet |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v498 3 (Jan bis Jul 2022) | 28,7 / 12,0 | 1,2 | 7,5 | 2,7 | 0,5 | 0,1 | 0,8 | 12,6 | 4,1 |
| v530 13 (Jul bis Nov 2025) | 19,5 / 4,7 | 6,2 (Themen 5,0) | 2,9 | 1,5 | 0,2 | 0,6 | 0,5 | 10,4 | 4,4 |
| v531 27 (Jul 2023 bis Jul 2024) | 28,1 / 10,9 | 1,5 | 2,4 | 0,9 | 1,2 | 0,5 | 1,8 | 8,3 | 8,9 |
| v550 35 (Jan bis Jul 2024) | 22,0 / 10,4 | 3,2 | 1,7 | 0,2 | 0,4 | 0,6 | 0,1 | 10,5 | 1,1 |
| v551 9 (Jul 2023 bis Jul 2024) | 22,8 / 5,9 | 11,6 (Themen 4,9, Freude und Ärger 4,7) | 3,2 | −0,2 | 1,5 | 0,5 | 0,0 | 15,8 | 1,1 |

Der Kreis der Wähler, für die der Likud in Frage kommt (Vorauswahl und Verhältnis), bleibt bei T2 fast überall gleich (Traditionelle in v531 85 %, sonst 100 %). Die Wähler gehen also nicht, weil der Likud unter Stufen, Schwellen oder eine Not fällt, sondern weil etwas anderes für sie besser wird. Die Bindung bremst kaum (0,2 bis 1,5 Punkte), denn im Nutzen ist die volle Bindung eines Pragmatischen höchstens 0,75 wert (1,5 mal Obergrenze 50), der Neuheitsbonus einer neuen Partei mit bekanntem Chef bis 1,0. „Neue Parteien“ misst nur den Ausgangswert der neuen Parteien (−50), die Teilung ähnlicher Parteien bleibt dabei, daher bleibt ein Teil der Verluste an neue Parteien unter „nicht zugeordnet“ (v531 mit 8,9 Punkten, dort gründeten im Januar 2024 drei Parteien auf einmal).

### 1c, Prüfung gegen das Doc

| Posten | Befund | Folge |
| --- | --- | --- |
| Bindung bei einer Abspaltung | Abweichung. Doc „in den Gruppen des Flügels wandert sofort die Hälfte der Bindung“, Gruppen sind Milieu und Anteil. Der Code nahm die Hälfte im ganzen Milieu (v530 Lauf 13, 4 Sitze, Bindung aller Traditionellen 0,74 auf 0,37) | berichtigt, 349 (Standard, Schalter KT_AUS=bindung_gruppen) |
| Bindung bremst kaum | nach dem Doc (Bindung als laufende Bilanz, Werte S, Gewicht 1,5) | über 350 (Nachtrag), dort zählt die Bindung beim Sog neuer Parteien |
| Neuheitsbonus für jede neue Partei eines bekannten Politikers, auch zum zweiten Mal (Partei Bennett 2) | nach dem Doc (183) | 350 (Nachtrag), der Sog wirkt nur bei Unzufriedenen |
| Laune, Themen und Reize | nach dem Doc | Befund |
| Amt | nach dem Doc, Folge der anderen Verluste (Bericht v45) | Befund |
| Eigenständigkeit (347) | gebaut als Absicherung | gemessen im Standard |

Keine Sperre und kein Mindestwert für den Likud.
