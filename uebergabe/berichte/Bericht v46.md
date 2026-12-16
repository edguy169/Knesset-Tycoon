# Bericht v46 (16. Dezember 2026, Folgeauftrag zu Bericht v45)

**Stand für den Großlauf.** Commit de979f0 auf fable (Code und Daten, Snapshot s475), ohne Schalter. Neu im Standard 339, 347, 349 und 351 (147 entfällt, mit 348, Wahltag neu geeicht). 36 Läufe etwa 24 Minuten bei 2 Prozessen, Rechenzeit je Lauf im Mittel 77 bis 81 s, längster 129 s. Feste Tests 11 grün, test_richtung rot (hängt an 147, nicht angepasst). Mit Freigabe von FBX (β 0,9, eine Zeile und die bereitliegende Datei) sind alle 12 grün, das empfehle ich vor dem Großlauf.

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v45 (16. Dezember 2026, 10:10) |
| Arbeitskopie | /home/claude/knesset-tycoon, Zweig fable |
| Messungen | v570, v571 Standard mit 147 (Zwischenstand), v572, v580 nur Auskunft (Fehler in 350), v582, v583 350, v574, v575 348, v586, v587 ohne 147 ungeeicht, v590, v591 neuer Standard, v588, v589 neuer Standard mit 350, v592, v593 β 0,9, v576, v577 β 2 (alter Standard), v594, v595 350 mit 0,25 |
| Werkzeuge | /home/claude/werkzeug und uebergabe/diag |
| Nächste Nummer | doc_aenderungen 352, Fragen FCA, Problemliste 130 |

## Abschnitt 4, Entscheidungen aus v45

| Punkt | Umsetzung |
| --- | --- |
| a FBP | 347 im Standard. Wert der Eigenständigkeit plus 1 je Sitz bei der besten Knessetwahl der letzten 10 Jahre (S), mal Typ des Chefs. Messschalter KT_AUS=eigen_beste |
| b FBQ | später in eigener Runde |
| c FBR | 348 gebaut und gemessen (v574, v575, hilft nicht, Absturz 49 von 72). Mit 351 (147 entfällt) wieder entfernt, weil es nur in der Eignung der Chance ansetzte |
| d FBS | 341 und 343 bleiben aus, Zeitpunkt und Abklingen der Partei Bennett in Abschnitt 3 |
| e FBT | 339 im Standard, Messschalter KT_AUS=treue_programm |
| f 346 | bleibt aus |

Betroffene feste Tests grün (test_listen_2015, test_richtung, test_abspaltung). Gesamtlauf auf dem Stand vor 351 (Code 6b83bc7) alle 12 grün, auf dem neuen Standard (de979f0) 11 grün und test_richtung rot (FBX).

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

## Abschnitt 2, Sammeln hinter den Kandidaten

### 2a, Summe der beiden größten Listen

Sitze am Stichtag, Mitte über 72 Läufe (zwei_groesste.py).

| Wahl | echt | v550 und v551 (10 % bis 90 %) | größte Liste |
| --- | --- | --- | --- |
| 2015 | 54 | 54 (53 bis 56) | 30 |
| 2019a | 70 | 47 (40 bis 54) | 27 |
| 2019b | 65 | 40 (36 bis 47) | 21 |
| 2020 | 69 | 42 (37 bis 50) | 24 |
| 2021 | 47 | 43 (35 bis 52) | 25 |
| 2022 | 56 | 42 (34 bis 53) | 24 |

Wie viel das Amt den beiden Größten bringt (amt_sammeln.py, Kanäle p0 und p100, ohne Ausgangswert mit gegen ohne Bonus fürs Amt, Punkte der Stimmen).

| Zeitraum | Größte | Zweite | übrige zusammen | Likud | Gantz-Liste oder Union | Kulanu | JH-Lager | Awoda | Meretz |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Startwahl 2015 | +6,4 | +3,9 | −10,3 | +6,4 | +3,9 (Union) | −2,4 | −1,2 | | −1,4 |
| 2019 bis 2020 | +3,3 | +1,0 | −4,3 | +2,8 | +2,0 | −1,8 | −0,3 | −0,2 | −0,5 |
| 2021 bis 2022 | +2,3 | +0,2 | −2,5 | +1,8 | +1,1 | −0,9 | 0,0 | −0,1 | −0,6 |

Im Spiel sammelt das Amt 2019 nur halb so viele Wähler wie an der Startwahl, echt war es umgekehrt. Im Lager Mitte-links bleiben Awoda (Mitte 8 bis 10 Sitze, echt 6) und Meretz (6 bis 7, echt 4 bis 5) zu stark. Die Partei Gantz gründet sich meist Ende Juli 2019 und tritt im November 2019 mit Yesh Atid an (Mitte 23 Sitze, echt Blau-Weiß 35 mit Yesh Atid und Telem).

### 2b, trägt die Rechnung ein Duell

Werkzeug duell_probe.py, 12 Läufe auf dem Stand s465. Am Tag jeder Wahl die Anteile wie gerechnet, ohne Amt, im reinen Duell (die stärkste Liste je Lager Chance 1, alle anderen 0, Knappheit 1) und im reinen Duell mit doppeltem Bonus. Prozent der Stimmen der beiden größten Listen.

| Zeitraum | ohne Amt | wie gerechnet | reines Duell | reines Duell, Bonus doppelt | echt |
| --- | --- | --- | --- | --- | --- |
| Startwahl 2015 | 31,5 | 42,7 | 48,6 | 62,2 | 42,1 |
| 2019 bis 2020 | 32,0 | 36,8 | 42,0 | 52,7 | 52,6 (April 2019) |
| 2021 bis 2022 | 33,2 | 36,6 | 43,0 | 53,3 | 38,1 (2021), 41,2 (2022) |

Die Rechnung kann ein Duell wie 2019 nicht tragen. Selbst wenn jedes Lager genau einen Kandidaten hat und das Rennen völlig offen ist, kommen die beiden Größten auf 42 %, echt waren es 52,6 %. Erst mit doppeltem Bonus reicht es. Der Bonus ist nach dem Doc an den Nationalreligiösen 2015 geeicht, β = 1. Laut Code war die Eichung bei β = 2 am besten (Summe der Quadrate der Ausgangswerte 4,98), gewählt wurde 1, weil ab 1,1 Meretz ohne Ausgangswert unter die Hürde fällt (feste Prüfung).

Vorschlag (Frage FBW), β = 2 über die vorhandene Mechanik, gemessen mit eigens neu geeichtem Wahltag (8 Runden, Meretz schwankt an der Hürde, Likud an der Startwahl 22,9 gegen echt 23,8 %), Messung v576 und v577, Abschnitt 5. Keine Eichung auf den Likud allein, der Bonus gilt für alle Listen beider Lager.

## Abschnitt 3, Kulanu und Partei Bennett

### Kulanu

Umfrage je Halbjahr (v550 und v551, Mitte über 72 Läufe), 2019 H1 10,2 Sitze, 2019 H2 7,7, 2020 bis 2026 9 bis 11. Echt 10 Sitze 2015, 5 bis 7 in den Umfragen 2017 und 2018, 4 im April 2019, im Mai 2019 Anschluss an den Likud.

Kanäle von April 2015 bis Januar 2019 (crash_kanal.py mit Kulanu, 3 Läufe auf s465, Punkte der Stimmen).

| Lauf | Kulanu 2015 mit / ohne Ausgangswert | Januar 2019 mit / ohne | Koalitionsärger | Haftung fürs Ressort | erwartete Koalition | Positionen | Bindung |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 9,6 / 8,8 | 6,5 / 6,5 | 1,4 | 0,2 | 0,6 | 1,5 | −0,7 |
| 1 | 9,0 / 8,1 | 8,8 / 8,8 | 1,4 | 0,0 | 0,4 | 0,5 | −0,2 |
| 2 | 9,0 / 8,2 | 8,4 / 8,3 | 1,1 | −0,2 | 0,3 | −0,2 | −0,1 |

| Grund | Befund |
| --- | --- |
| Ausgangswert | Kulanu hat an der Startwahl einen negativen Ausgangswert (−0,28). Ohne ihn ist Kulanu stärker als echt, mit seinem Abklingen (Halbwertszeit ein Jahr) wird Kulanu über die Zeit nicht schwächer, sondern hält sich |
| Bindung | Kulanu hat keine Bindung (gegründet 2014, WAHLEN_VOR_2015 0), seine Wähler kommen über Positionen und Kandidat, die bleiben |
| Haftung für das Finanzministerium | Kahlon hält die Finanzen. Die Kennzahl Wohnen steigt seit Amtsantritt nur wenig (Druck 0,125 auf 0,21 im Säkularen Zentrum), Haftung 3,2 Punkte, im Anteil 0,0 bis 0,2 Punkte. Das Doc gewichtet so (Haftung 15 je Einheit, Entscheidung vom 6. Dezember). Die Versprechenshaftung (EE) hast du abgelehnt |
| Neuheit abgeklungen | Kulanu gilt als Partei zum Start, ohne Neuheitsbonus (183) |
| Anschluss | bleibt aus, weil Kulanu nicht an der Hürde steht (Not erst ab 20 % Chance zu scheitern). Kahlon ist Karrierist, sein Wert der Eigenständigkeit zählt halb, der Preis für den Vorsitz (FAS) gilt. Mit 347 kommt die beste Wahl dazu (10 Sitze, mal 0,5) |

Keine Abweichung vom Doc gefunden. Der Kern ist, dass die Wähler von Kulanu im Modell feste Positionswähler sind, echt waren sie zu einem guten Teil Hype-Wähler einer neuen Partei, die nicht lieferte. Genau das beschreibt dein Nachtrag. Nach Nachtrag 1 (d) bekommen Parteien zum Start nichts, Kulanu bleibt also auch mit 350 so. Frage FBV mit Vorschlag im Abschnitt Fragen.

### Partei Bennett (4 d)

| Wert | Spiel (v550, v551) | echt |
| --- | --- | --- |
| Gründung vor der ersten Wahl | Mitte 3,0 Monate (10 % 2,1, 90 % 3,0), meist 5. August 2019 für die Wahl am 4. November 2019 | Neue Rechte 29. Dezember 2018, Wahl 9. April 2019, 3,3 Monate |
| Rest des Neuheitsbonus am Wahltag | 0,71 (Halbwertszeit sechs Monate) | nach derselben Formel 0,68 |
| Anteil bei der ersten Wahl | mit Ausgangswert 6,8 % (5,2 bis 11,3), ohne Ausgangswert 4,5 % (2,5 bis 7,8) | 3,2 % |

Es liegt weder an der Abklingzeit noch am Zeitpunkt, beide entsprechen dem echten Fall. Ohne den Bonus läge die Partei Bennett bei etwa 3 % wie der Prüfpunkt im Doc. Zu hoch ist, dass der Bonus bei allen Wählern gleich wirkt, auch bei den mit dem Likud zufriedenen. Echt verflog der Hype der Neuen Rechten bis zur Wahl (Ende Dezember 2018 in Umfragen 6 bis 14 Sitze, Januar bis März meist 7 bis 8, April 3,2 %, Times of Israel 31. Dezember 2018, Israel Hayom 17. Januar und 1. März 2019), bei New Hope ebenso (Dezember 2020 15 bis 21 Sitze, März 2021 6). Vorschlag ist 350 aus Nachtrag 1 (Sog nur bei Unzufriedenen, Hype-Teil mit 6 Wochen Halbwertszeit), gemessen in Abschnitt 5.

### 1d, Gegenproben

| Probe | v550 und v551 |
| --- | --- |
| Likud unter einem anderen Chef (erster Chefwechsel, Wahl davor und danach) | 48 Fälle, 43 mit Wahl danach. Likud davor Mitte 28 Sitze, danach 26, unter 12 nur in 3 Fällen. Der Likud bleibt unter einem anderen Chef in aller Regel eine große Partei (echt Kadima 2006, Likud 12) |
| Partei Netanyahu | mit Sitzen in 1 Fall (v550 Lauf 35, 9 Sitze, Likud danach 20) |
| Netanyahu verlässt den Likud, Likud geht auf | je Grenze 0, Messung Abschnitt 5 |

## Abschnitt 5, Abschlussmessung

### Neuer Standard (339, 347, 349), v570 (Startwert 0) und v571 (100) neben v550 und v551

| Wert | v550 | v551 | v570 | v571 | echt |
| --- | --- | --- | --- | --- | --- |
| nicht im Band | 11 | 10 | 12 | 13 | |
| Prüfpunkte rot | Mittepartei über 30, Wahlen 2019 bis 2022, Netanyahu verlässt den Likud (Lauf 35) | Mittepartei über 30, Wahlen 2019 bis 2022, Startblock 63 in 4, Likud geht auf (Lauf 9) | Mittepartei über 30, Wahlen 2019 bis 2022 (90 % bei 4) | Mittepartei über 30, Startblock 63 in 4 | |
| Netanyahu verlässt den Likud, Likud geht auf (Grenze 0) | 1 und 0 | 0 und 1 | 0 und 0 | 0 und 0 | |
| Likud 10 % / Mitte 2019a | 17,0 / 21,4 | 16,9 / 22,4 | 17,9 / 22,0 | 16,0 / 21,0 | 35 |
| 2019b | 16,0 / 19,5 | 14,3 / 21,0 | 16,4 / 21,0 | 15,5 / 21,5 | 32 |
| 2020 | 14,7 / 19,2 | 14,3 / 19,6 | 13,5 / 19,5 | 13,0 / 19,8 | 36 |
| 2021 | 12,8 / 20,6 | 13,1 / 21,4 | 15,5 / 21,0 | 15,4 / 21,0 | 30 |
| 2022 | 11,0 / 21,0 | 11,4 / 18,5 | 11,0 / 19,3 | 9,5 / 19,3 | 32 |
| 2026 | 8,0 / 16,8 | 7,0 / 14,3 | 8,4 / 15,0 | 9,1 / 19,3 | 27 |
| Dauer je Lauf (Rechenzeit Mitte, längster) | 69 s, 103 s | 74 s, 103 s | 83 s, 120 s (Uhr belastet durch Zerlegungen) | 79 s, 124 s | |

| Über 72 Läufe | v550 und v551 | v570 und v571 | echt |
| --- | --- | --- | --- |
| Startwahl Block | 60 bis 63, 10 % 60, 90 % 62 | gleich (Startwahl unberührt) | 61 |
| jede Liste auf einen Sitz | 59 von 72 | 59 von 72 (Anspruch 60) | |
| Likud unter 12 Sitzen mindestens einmal | 43 Läufe | 43 Läufe, erstes Jahr meist 2020 bis 2026, Chef Netanyahu beim ersten Absturz in 28 | nie |
| Likud nach dem ersten Chefwechsel (Wahl davor / danach, Mitte) | 28 / 26 (48 Fälle, unter 12 danach 3) | 25,5 / 23,5 (41 Fälle, unter 12 danach 8) | Likud 2006 12 nach Kadima |
| Summe der zwei größten Listen 2019a / 2019b / 2020 / 2021 / 2022 | 47 / 40 / 42 / 43 / 42 | 47 / 40 / 41 / 42 / 41,5 | 70 / 65 / 69 / 47 / 56 |
| Kulanu 2019a / 2019b / 2020 / 2021 / 2022 (Mitte) | 7 / 7 / 8 / 10 / 10 | 7 / 6 / 9 / 10 / 9 | 4 / im Likud |
| Partei Gantz (Liste) 2019a / 2020 / 2022 | 22 / 18 / 14 | 24 / 19 / 14 | 35 / 33 / 12 |
| Partei Bennett (Liste) 2019a / 2022 | 8 / 11 | 6 / 10 | 0 (3,2 %) / 7 |

Wohin die Stimmen gehen (Änderung seit der Startwahl je Milieu, Punkte der Stimmen im Land, Mittel der Läufe, v570 und v571, nur die größten Posten)

| Zeit | Traditionelle | Russischsprachige | Säkulares Zentrum | Säkulare Peripherie |
| --- | --- | --- | --- | --- |
| 2019 | Links −1,8, Likud −1,1, Kulanu −0,8, Mitte +1,4 | Likud −1,6, YB −0,8, Lager JH +0,8 | Links −5,9, Likud −1,3, Mitte +8,2 | Links −1,0, YB −0,5, Likud +0,8 |
| 2020 bis 2021 | Likud −2,5, Links −1,6, Likud-Abspaltungen +1,1, Mitte +1,0 | YB −1,5, Likud −1,2, Lager JH +0,8 | Links −4,1, Mitte +4,3 | YB −1,0, Links −1,0, Likud +0,8 |
| 2022 | Likud −2,9, Links −1,6, Kulanu −1,2, Haredim +1,4 | YB −1,5, Likud −1,4, Abspaltungen +0,9 | Links −3,5, Mitte +3,0 | YB −0,8, Abspaltungen +0,6 |
| 2023 bis 2026 | Likud −3,7, Links −1,9, Lager JH +2,2 | YB −1,6, Likud −1,4 | Links −4,3, Mitte +3,0 | YB −0,8, Likud +0,8 |

Befund. Die Berichtigung 349 und der Standard 339/347 ändern Band und Likud kaum, der Absturz bleibt (43 von 72). 349 ist trotzdem richtig (nach dem Doc). Der Likud verliert seit der Startwahl vor allem bei den Traditionellen und Russischsprachigen, wachsend über die Zeit, dorthin gehen Abspaltungen, Lager JH und Haredim. Im Säkularen Zentrum wandert Links zur Mitte. Die Dauer je Lauf steigt um rund 5 s (v571 gegen v551), Ursache nicht zerlegt (349 zieht je Abspaltung mehr Zellen, lauf.py schreibt mehr).

## Nachtrag 1, neue Parteien ziehen Enttäuschte (350)

### Bau

| Punkt | Umsetzung |
| --- | --- |
| Schalter | KT_AN=neuheit_unmut, Werte S, doc_aenderungen 350 |
| a Sog je Gruppe | Bonus wie bisher (Bekanntheit und Ansehen des Gründers), je Gruppe mal min(1, Unzufriedenheit / 0,5) mal (1 − Bindung). Unzufriedenheit ist der negative Teil der vorhandenen Laune (ZUSATZ) gegenüber den Parteien, die die Gruppe heute wählt, mit ihrem Anteil gewichtet. Keine neue Laune |
| b Bleiben | nur über Laune und Bindung, nichts Neues |
| c Abfall | die Hälfte ist früher Hype mit 6 Wochen Halbwertszeit (aus New Hope, 15 bis 21 auf 6 Sitze in 13 Wochen), die andere Hälfte klingt wie jeder Ausgangswert ab (ein Jahr). Heute klingt der ganze Bonus mit sechs Monaten ab (nicht drei) |
| d Geltung | jede neue Partei, auch Abspaltungen, Spieler und Proben, Parteien zum Start nichts |
| Fehler im Code | zwei, beide behoben (Faktor 1 nach Zehut, Faktor 0 bei zweiter Gründung in derselben Woche). v572 und v580 nur Auskunft, gültig v582 und v583 |

### Messung, v582 (Startwert 0) und v583 (100) gegen den neuen Standard v570 und v571

| Wert | Standard | 350 | echt |
| --- | --- | --- | --- |
| nicht im Band | 12 / 13 | 12 / 13 | |
| Prüfpunkte rot | Mittepartei über 30, Wahlen 2019 bis 2022 (v570), Startblock 63 (v571) | Mittepartei über 30 (1 von 36 in v583), Startblock 63 (v583), Likud geht auf (v583 Lauf 20, 10. November 2025) | |
| Likud unter 12 Sitzen mindestens einmal | 43 von 72 | 39 von 72 | nie |
| Likud 10 % / Mitte 2019a | 17,9 / 22,0 und 16,0 / 21,0 | 15,5 / 24,0 und 18,5 / 24,0 | 35 |
| 2020 | 13,5 / 19,5 und 13,0 / 19,8 | 13,5 / 19,5 und 14,5 / 20,0 | 36 |
| 2022 | 11,0 / 19,3 und 9,5 / 19,3 | 13,0 / 21,0 und 9,0 / 19,0 | 32 |
| Summe der zwei größten 2019a / 2019b / 2020 / 2021 / 2022 | 47 / 40 / 41 / 42 / 41,5 | 46 / 39 / 39 / 40 / 39 | 70 / 65 / 69 / 47 / 56 |
| Partei Gantz (Liste) 2019a / 2019b / 2020 | 24 / 18 / 19 | 21 / 10 / 18 | 35 / 33 / 33 |
| Partei Bennett (Liste) 2019a / 2022 | 6 / 10 | 8 / 10 | 0 / 7 |
| Kulanu 2019a / 2019b / 2020 / 2022 | 7 / 6 / 9 / 9 | 7 / 7 / 8 / 11 | 4 / im Likud |
| Startwahl | Block 60 bis 63, jede Liste 59 von 72 | gleich | |
| Likud nach dem ersten Chefwechsel (davor / danach) | 25,5 / 23,5 | 26 / 27,5 (44 Fälle, unter 12 danach 4) | |

Je neuer Partei, nur Fälle, in denen sie allein antritt (Spitze der Umfragen in den ersten 13 Wochen, Sitze an der ersten Wahl), Standard gegen 350, je 72 Läufe

| Partei | Standard Spitze / Wahl / bleibt | 350 Spitze / Wahl / bleibt | echt |
| --- | --- | --- | --- |
| Partei Bennett | 10,3 / 5,5 / 53 % (41 Fälle) | 4,8 / 2,0 / 41 % (30) | 6 bis 14 / 0 (3,2 %) |
| Partei Sa'ar | 10,6 / 1,3 / 13 % (9) | 7,4 / 1,3 / 18 % (10) | 15 bis 21 / 6 |
| Partei Gantz | 22,0 / 6,7 / 30 % (42) | 13,0 / 2,6 / 20 % (59) | allein 13 (Kan und Kanal 12, 17. Januar 2019), nach der ersten Rede 21 bis 24 (Ende Januar), dann Bündnis mit Yesh Atid (Israel Hayom, Times of Israel) |
| Partei Regev | 15,7 / 3,7 / 23 % (3) | 13,5 / 4,5 / 33 % (8) | |
| andere Gründungen | 4,4 / 1,4 / 32 % (104) | 2,8 / 0,7 / 26 % (162) | |

Woher der Sog kommt (Faktor je Milieu, Mitte über alle Gründungen, 1 hieße voller Bonus wie bisher)

| Partei | Säkulares Zentrum | Säkulare Peripherie | Traditionelle | Nationalreligiöse | Ultraorthodoxe | Russischsprachige | Arabische Bürger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Partei Gantz | 0,24 | 0,27 | 0,09 | 0,21 | 0,15 | 0,11 | 0,01 |
| Partei Bennett | 0,18 | 0,27 | 0,09 | 0,20 | 0,15 | 0,11 | 0,01 |
| Partei Sa'ar | 0,30 | 0,25 | 0,28 | 0,15 | 0,18 | 0,13 | 0,01 |
| Partei Regev | 0,32 | 0,22 | 0,28 | 0,24 | 0,23 | 0,12 | 0,01 |

### Gegenproben

| Probe | Ergebnis |
| --- | --- |
| Partei Bennett klein bei der ersten Wahl | ja. Allein Spitze 4,8, an der Wahl 2,0 Sitze, 2019b in 58 von 72 Läufen ohne Sitz (echt 3,2 %, kein Sitz). Der frühe Hype ist aber kleiner als echt (Spitze 5 statt 6 bis 14) |
| Blau-Weiß 2019 groß | nein. Partei Gantz als Liste 2019a 21, 2019b 10 (Standard 24 und 18, echt 35 und 33). Der Sog trifft die Wähler von Yesh Atid und Awoda kaum, weil sie mit ihren Parteien nicht unzufrieden sind (Faktor 0,24). Echt kam Gantz über den Kandidaten und das Sammeln gegen Netanyahu, nicht über Enttäuschung |
| Kulanu fällt bis 2019 | nein, unverändert (Kulanu ist Partei zum Start, 350 gilt nicht, Frage FBV) |
| Likud-Abspaltung startet hoch und verliert im Wahlkampf | Richtung ja (Partei Sa'ar 7,4 auf 1,3), Höhe zu niedrig (echt 15 bis 21 auf 6) |
| Startwahl über 72 | unverändert |

Befund. 350 macht den Verlauf neuer Parteien in der Richtung richtig (früher Hype, Abfall bis zur Wahl), senkt aber die Höhe überall, auch dort, wo echt Neue groß wurden (Blau-Weiß, New Hope). Den Absturz des Likud heilt es nicht (39 statt 43 von 72, innerhalb des Rauschens). Der Likud verliert bei den Traditionellen auch mit 350 an das Lager JH und an Likud-Abspaltungen (2023 bis 2026 −3,6 Punkte). Die Ursache des Absturzes liegt damit nicht im Neuheitsbonus allein, sondern in Laune und Amt (Abschnitt 1 b). Zusätzlich gemessen wird die Variante mit voller Wirkung schon ab Unzufriedenheit 0,25 (v594, v595, auf dem neuen Standard ohne 147), Ergebnis bei FBZ unten.

### Vorschlag 348, Verfahren polarisieren (v574 Startwert 0, v575 100)

| Wert | Standard v570 | 348 v574 | echt |
| --- | --- | --- | --- |
| nicht im Band | 12 | 14 | |
| Prüfpunkte rot | Mittepartei über 30, Wahlen 2019 bis 2022 | Mittepartei über 30 (1 von 36) | |
| Likud unter 12 Sitzen mindestens einmal | 22 von 36 | 26 von 36 | nie |
| Likud 10 % / Mitte 2019a / 2020 / 2022 | 17,9 / 22,0, 13,5 / 19,5, 11,0 / 19,3 | 15,0 / 21,7, 12,6 / 19,3, 12,0 / 18,4 | 35 / 36 / 32 |
| Summe der zwei größten 2019a / 2020 / 2022 | 47 / 41 / 41,5 | 45,5 / 39,5 / 40,5 | 70 / 69 / 56 |
| Netanyahu verlässt den Likud, gestürzt | 0, 0 | 0, 0 | |

v575 (Startwert 100). Band 14, Prüfpunkte rot Startblock 63, Mittepartei über 30 (1 von 36), Netanyahu verlässt den Likud (Lauf 5, 18. November 2024). Über 72 Läufe Likud unter 12 in 49 (Standard 43), Summe der zwei größten 47 / 40 / 41 / 43 / 41. Befund. Die halbe Wirkung der Verfahren in der Eignung hebt den Likud nicht, die Eignung ist im Absturz nicht der Treiber (Kanal Kandidat 0 bis 2,7 Punkte in 1 b).

## 147 entfällt (Nachtrag 2)

### Messung

a) KT_AUS=amt_ansehen,amt_partner, sonst Standard. Zuerst ohne neue Eichung (v586, v587). Der Versatz am Wahltag war mit 147 geeicht, die Startwahl verschob sich (Likud 22,4 %, Kulanu 8,3 %, jede Liste auf einen Sitz 20 von 72). Deshalb den Wahltag ohne 147 neu geeicht (nur Daten, 8 Runden, wie bei β = 2) und neu gemessen (v590, v591). Gewertet wird v590/v591.

| Punkt | Standard v570/v571 | ohne 147, ungeeicht v586/v587 | ohne 147, geeicht v590/v591 | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a (s0 / s100) | 22,0 / 21,0 | 24,0 / 23,5 | 24,5 / 26,5 | 35 |
| 2019b | 21,0 / 21,5 | 23,0 / 22,0 | 24,0 / 24,0 | 32 |
| 2020 | 19,5 / 19,8 | 21,0 / 21,0 | 20,0 / 21,5 | 36 |
| 2021 | 21,0 / 21,0 | 21,0 / 21,9 | 22,7 / 23,5 | 30 |
| 2022 | 19,3 / 19,3 | 20,6 / 20,6 | 21,1 / 22,0 | 32 |
| Likud 10 % 2022 | 11,0 / 9,5 | 12,5 / 12,6 | 7,5 / 16,0 | |
| Läufe mit Likud unter 12 (Chef Netanyahu beim ersten Absturz) | 43 von 72 (28) | 51 von 72 (36) | 42 von 72 (25) | keiner |
| zwei größte Listen 2019a / 2019b / 2020 / 2021 / 2022 | 47 / 40 / 41 / 42 / 41,5 | 47 / 42 / 43 / 41,5 / 42,5 | 49,5 / 43 / 42 / 43 / 42 | 70 / 65 / 69 / 47 / 56 |
| Partei Gantz (Liste) 2019a / 2019b / 2020 | 24 / 18 / 19 | 21 / 18 / 19 | 24 / 18 / 21 | 35 / 33 / 33 |
| Startwahl Likud / Kulanu in % | 23,83 / 7,61 | 22,38 / 8,32 | 23,79 / 7,58 | 23,76 / 7,61 |
| Startwahl Block | 60 bis 63 | 57 bis 63 | 59 bis 63 (59 einmal, 63 zweimal) | 60 bis 62 |
| jede Liste auf einen Sitz | 59 von 72 | 20 von 72 | 59 von 72 | 72 von 72 |
| nicht im Band | 12 / 13 | 13 / 15 | 8 / 11 | |
| Prüfpunkte rot | Mittepartei über 30, Wahlen 2019 bis 2022 (v570), Startblock (v571) | dazu Netanyahu verlässt den Likud (3 Läufe), Likud geht auf (1) | Netanyahu verlässt den Likud (v590 Lauf 5, v591 Lauf 12), Block 60 zweite Wahl 2015 (4 von 9, v590), Mittepartei über 30 (v591 2 von 36, Richtung echt) | |
| Herausforderungen im Likud (gewonnen) | 29 (10) / 44 (10) | | 40 (10) / 45 (17) | |
| Likud nach dem ersten Chefwechsel (davor / danach) | 25,5 / 23,5 | 26 / 24,5 | 28 / 27 | |

Wohin die Stimmen gehen (Änderung seit der Startwahl, Punkte der Stimmen im Land, Mittel), Traditionelle und Russischsprachige

| Zeit | Standard Traditionelle | ohne 147 Traditionelle | Standard Russischsprachige | ohne 147 Russischsprachige |
| --- | --- | --- | --- | --- |
| 2019 | Links −1,8, Likud −1,1, Kulanu −0,8, Mitte +1,4 | Links −1,9, Kulanu −1,0, Likud 0, Mitte +1,1 | Likud −1,6, YB −0,8, Lager JH +0,8 | Likud −1,6, YB −0,6, Mitte +0,8, Abspaltungen +0,8 |
| 2020 bis 2021 | Likud −2,5, Links −1,6, Abspaltungen +1,1, Mitte +1,0 | Links −1,7, Likud −1,2, Mitte +1,1, Haredim +0,8 | YB −1,5, Likud −1,2, Lager JH +0,8 | YB −1,3, Likud −1,1, Mitte +0,8 |
| 2022 | Likud −2,9, Links −1,6, Kulanu −1,2, Haredim +1,4 | Likud −2,2, Links −1,7, Kulanu −1,3, Abspaltungen +1,9 | YB −1,5, Likud −1,4, Abspaltungen +0,9 | Likud −1,3, YB −1,3, Abspaltungen +0,8 |
| 2023 bis 2026 | Likud −3,7, Links −1,9, Lager JH +2,2 | Likud −3,9, Links −2,3, Abspaltungen +2,7, Lager JH +2,0 | YB −1,6, Likud −1,4 | YB −1,6, Likud −1,3, Abspaltungen +0,9 |

Ohne 147 hält der Likud die Traditionellen bis 2021 deutlich besser (2020 bis 2021 −1,2 statt −2,5 Punkte), ab 2022 gehen sie wie im Standard, vor allem an Likud-Abspaltungen und das Lager JH.

### Befund und Umbau

Die Erwartung (Chance des Likud im Lager über 0,9) trifft zu, und sie hebt den Likud an den Wahlen 2019 bis 2022 um 2 bis 3 Sitze, das Band wird besser (8 und 11). Den Absturz löst sie nicht (42 statt 43 von 72), die Flachheit des Sogs ist also nicht seine Ursache, er kommt später (ab 2022) über Abspaltungen und das Lager JH. Startwahl, Partei Gantz 2019 und Kulanu 2015 werden nicht schlechter. Damit ist die Bedingung aus Punkt 2 erfüllt, 147 ist aus dem Code genommen (351, Commit de979f0).

| Umbau | |
| --- | --- |
| entfernt | kern/waehler.py _eignung, _eign_ansehen (Rampe 174), AMT_ANSEHEN, AMT_KEINER, AMT_PARTNER, AMT_EIGNUNG, Eignungsanteil in amt_setzen (beide Zweige), dazu EIGN_RECHT und VERFAHREN_POLAR (348 setzte nur dort an). kern/koalition.py amt_partner. Aufrufe in kern/spiel.py und kern/wahlkampf.py |
| bleibt | rotation_chance (dient der Sondierung, kern/vt/vtest.py). Die Formel der Eignung nur als Herleitung der Startwerte 344 im Kommentar in kern/modell.py, sie rechnet nirgends mehr |
| Daten | daten/eich_wahltag_gegen.json neu geeicht ohne 147 |
| Gleichheit | Lauf 0 des neuen Standards gleicht v590 Lauf 0 genau |
| Tests | Gesamtlauf auf dem neuen Standard, 11 grün, test_richtung ROT. Meretz ohne Ausgangswert 3,15 % (Grenze 3,25, mit 147 3,31). Mit 147 bekam Meretz über die Eignung von Gal-On einen Teil des Bonus für das Amt im linken Lager, nach Sitzen hoch 3 fast nichts mehr. Der Test hängt damit an 147, er ist nicht angepasst (Frage FBX) |

Kritisch. Neu sind zwei Läufe, in denen Netanyahu den Likud verlässt, beide nach einer verlorenen Herausforderung gegen Miri Regev (v590 Lauf 5, Regev Chef September 2020, Austritt Februar 2021, v591 Lauf 12, Regev Mai 2021, Austritt November 2021 mit eigener Partei). Herausforderungen gewinnen in v591 17 statt 10. Prüfpunkt mit Grenze 0, deshalb Frage FBU.

### b) ohne 147 zusammen mit 350 (v588, v589, mit der neuen Eichung)

| Punkt | ohne 147 v590/v591 | ohne 147 mit 350 v588/v589 | echt |
| --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (s0) | 24,5 / 24 / 20 / 22,7 / 21,1 | 26 / 24,5 / 21,5 / 25 / 25,6 | 35 / 32 / 36 / 30 / 32 |
| (s100) | 26,5 / 24 / 21,5 / 23,5 / 22 | 27 / 25 / 24 / 23,5 / 24 | |
| Läufe mit Likud unter 12 (Chef Netanyahu beim ersten Absturz) | 42 von 72 (25) | 32 von 72 (19) | keiner |
| zwei größte Listen 2019a / 2019b / 2020 / 2021 / 2022 | 49,5 / 43 / 42 / 43 / 42 | 48 / 42 / 43 / 43 / 40,5 | 70 / 65 / 69 / 47 / 56 |
| Partei Gantz (Liste) 2019a / 2019b / 2020 | 24 / 18 / 21 | 21 / 8 / 19 | 35 / 33 / 33 |
| Kulanu 2019a / 2019b | 6 / 6 | 7 / 7 | 4 / im Likud |
| Startwahl | gleich | gleich (Likud 23,79 %, Kulanu 7,58 %) | |
| nicht im Band | 8 / 11 | 8 / 14 | |
| Prüfpunkte rot | Netanyahu verlässt den Likud (2), Block 60 zweite Wahl 2015, Mittepartei über 30 | Netanyahu verlässt den Likud (2), Likud geht auf (v589 Lauf 14), Rotation 3 von 36 (v588), Block 60 zweite Wahl 2015, Mittepartei über 30 | |
| neue Parteien allein, Spitze / erste Wahl | | Partei Bennett 4,5 / 1,6, Partei Sa'ar 5,8 / 2,8, Partei Gantz 11,0 / 1,2 | Neue Rechte 6 bis 14 / 0, New Hope 15 bis 21 / 6 |

Befund. Erst zusammen wirken beide. Der Absturz geht von 42 auf 32 von 72 zurück, der Likud liegt 2019 bis 2022 2 bis 4 Sitze höher. Der Preis ist Blau-Weiß 2019b (8 statt 18, echt 33), weil der Sog die Wähler von Yesh Atid und Awoda kaum trifft. 350 bleibt Vorschlag (Frage FBZ).


### FBX, Gewicht des Bonus für das Amt 0,9 auf dem neuen Standard (v592, v593, Wahltag neu geeicht)

| Punkt | ohne 147, β 1,0 (Standard) v590/v591 | ohne 147, β 0,9 v592/v593 | echt |
| --- | --- | --- | --- |
| feste Tests | 11 grün, test_richtung rot (Meretz 3,15 %) | alle 12 grün (Meretz 3,30 %) | |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (s0) | 24,5 / 24 / 20 / 22,7 / 21,1 | 26,5 / 25 / 22,5 / 22,8 / 21 | 35 / 32 / 36 / 30 / 32 |
| Läufe mit Likud unter 12 | 42 von 72 | 41 von 72 | keiner |
| zwei größte Listen 2019a / 2019b / 2020 / 2021 / 2022 | 49,5 / 43 / 42 / 43 / 42 | 50 / 42 / 42 / 42 / 42,5 | 70 / 65 / 69 / 47 / 56 |
| Partei Gantz 2019a / 2019b / 2020 | 24 / 18 / 21 | 24 / 17 / 20 | 35 / 33 / 33 |
| Startwahl Likud / Kulanu in % | 23,79 / 7,58 | 23,77 / 7,61 | 23,76 / 7,61 |
| jede Liste auf einen Sitz | 59 von 72 | 64 von 72 | |
| nicht im Band | 8 / 11 | 15 / 15 (Haredim 1 bis 2 Sitze, Arabische 1 Sitz an der Grenze) | |
| Prüfpunkte Absurdes | je 1 rot (Netanyahu verlässt den Likud) | beide ok | |

Empfehlung. β 0,9 in den Standard (eine Zeile, AMT_BETA in kern/waehler.py, dazu der geeichte Versatz am Wahltag, liegt als uebergabe/diag/eich_wahltag_gegen_b09.json bereit und gehört nach daten/eich_wahltag_gegen.json). Der feste Test wird damit grün, ohne ihn zu lockern, Startwahl und Prüfpunkte werden besser, das Band an den Rändern etwas schlechter. Nicht eingebaut, weil es ein Wert ist, den du freigibst.

### FBW, β = 2 (v576, v577, alter Standard mit 147, Wahltag eigens geeicht), neben a)

| Punkt | Standard alt v570/v571 | β 2 v576/v577 | ohne 147 v590/v591 | echt |
| --- | --- | --- | --- | --- |
| zwei größte Listen 2019a / 2019b / 2020 / 2021 / 2022 | 47 / 40 / 41 / 42 / 41,5 | 56 / 47 / 46,5 / 45,5 / 43 | 49,5 / 43 / 42 / 43 / 42 | 70 / 65 / 69 / 47 / 56 |
| Partei Gantz 2019a / 2019b / 2020 | 24 / 18 / 19 | 30 / 21 / 19 | 24 / 18 / 21 | 35 / 33 / 33 |
| Likud (Liste) Mitte 2019a / 2020 / 2022 | 24 / 20 / 20 | 27 / 24 / 20 | 26 / 20 / 22 | 35 / 36 / 32 |
| Likud 10 % 2020 / 2022 (s0) | 13,5 / 11,0 | 10,5 / 7,5 | 14,5 / 7,5 | |
| Läufe mit Likud unter 12 | 43 von 72 | 53 von 72 | 42 von 72 | keiner |
| Startwahl Likud / Kulanu in % | 23,83 / 7,61 | 23,06 / 7,30 | 23,79 / 7,58 | 23,76 / 7,61 |
| Startwahl Block, jede Liste auf einen Sitz | 60 bis 63, 59 von 72 | 57 bis 62 (Prüfpunkt rot), 32 von 72 | 59 bis 63, 59 von 72 | |
| nicht im Band | 12 / 13 | 10 / 9 | 8 / 11 | |
| Prüfpunkte Absurdes | ok | v576 3 rot (Likud unter 10 vor 2019 in 2 Läufen, Netanyahu verlässt den Likud 2, Likud geht auf 1), v577 1 rot (arabische Liste Partner von Likud, JH, Bennett oder YB) | je 1 rot | |
| feste Tests | | test_richtung rot (Meretz ohne Ausgangswert 2,0 %) | test_richtung rot | |

Befund. β 2 sammelt mehr hinter den Kandidaten (Blau-Weiß 2019a 30, zwei größte 56), aber der Likud schwankt stärker, stürzt öfter ab (53 von 72), die Startwahl wird trotz Eichung schlechter und ein fester Test bricht. Nicht empfohlen. Das Sammeln bleibt offen (Problemliste 124).

### FBZ, Variante 350 mit vollem Sog ab Unzufriedenheit 0,25 (v594, v595, neuer Standard)

| Punkt | 350 mit 0,5 v588/v589 | 350 mit 0,25 v594/v595 | echt |
| --- | --- | --- | --- |
| Läufe mit Likud unter 12 | 32 von 72 | 34 von 72 | keiner |
| Likud Mitte 2019a / 2020 / 2022 (s0) | 26 / 21,5 / 25,6 | 25,5 / 22 / 21,1 | 35 / 36 / 32 |
| Partei Gantz 2019a / 2019b / 2020 | 21 / 8 / 19 | 20 / 9 / 17 | 35 / 33 / 33 |
| neue Parteien allein, Spitze / erste Wahl | Bennett 4,5 / 1,6, Sa'ar 5,8 / 2,8, Gantz 11,0 / 1,2 | Bennett 5,7 / 1,8, Sa'ar 12,3 / 4,8, Gantz 12,4 / 2,6 | Neue Rechte 6 bis 14 / 0, New Hope 15 bis 21 / 6 |
| nicht im Band | 8 / 14 | 11 / 12 | |
| Prüfpunkte Absurdes | 1 / 2 rot | 1 rot (Netanyahu verlässt den Likud, v594 Lauf 23) / ok | |
| Startwahl | unverändert | unverändert | |

Befund. Mit 0,25 kommt der Verlauf der Abspaltungen näher an New Hope (Spitze 12, an der Wahl 5), Bennett bleibt klein. Blau-Weiß 2019b bleibt zu klein (9). Wenn 350 kommt, dann mit 0,25.

## Fragen

| Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- |
| FBU | Ohne 147 verliert Netanyahu in zwei von 72 Läufen eine Herausforderung gegen Miri Regev und verlässt danach den Likud (2021). Das folgt dem Doc (ein abgesetzter Egoist mit Groll +30 aus der Herausforderung geht wie Sa'ar 2020), verletzt aber den Prüfpunkt „Netanyahu verlässt den Likud“ (Grenze 0). Echt gewann Netanyahu jede Vorwahl (2019 gegen Sa'ar mit 72 %) | Prüfpunkt bleibt. In der nächsten Runde die Zustimmung bei der Herausforderung (Doc, Ausgang einer Herausforderung) in diesen Läufen zerlegen. Herausforderungen gewinnen ohne 147 öfter (v591 17 statt 10), die Ursache dafür liegt in der Zustimmung der Gruppen, nicht im Austritt |
| FBV | Kulanu fällt bis 2019 nicht (Mitte 6 bis 7 Sitze, echt 4, danach im Likud). Nach dem Doc sind die Wähler von Kulanu feste Positionswähler, keine Hype-Wähler, und als Partei zum Start bekommt Kulanu mit 350 nichts | Kulanu als neue Partei der Wahl 2015 behandeln (gegründet Ende 2014, WAHLEN_VOR_2015 0). Ein Teil des Ausgangswerts 2015 würde dann wie bei einer neuen Partei abklingen statt mit der Halbwertszeit eines Ausgangswerts. Nur mit deiner Freigabe, weil es die Ausnahme „Parteien zum Start nichts“ (Nachtrag 1 d) berührt |
| FBW | Das Sammeln hinter den Kandidaten ist zu schwach (zwei größte Listen 40 bis 47 statt 65 bis 70). Doppeltes Gewicht des Bonus für das Amt (β = 2) trägt ein Duell wie 2019 (Rechnung Abschnitt 2 b) | Nach der Messung (v576/v577) nicht empfohlen. Blau-Weiß 2019a 30 und zwei größte 56, aber Absturz 53 von 72, Startwahl schlechter, drei Prüfpunkte rot, test_richtung rot. Das Sammeln in einer eigenen Runde neu ansetzen |
| FBX | Seit 351 (147 entfällt) ist test_richtung rot. Meretz ohne Ausgangswert 3,15 % statt mindestens 3,25 % | Gewicht des Bonus für das Amt 0,9 statt 1,0 (Meretz 3,30 %), Wahltag neu geeicht, gemessen v592/v593. Steht gegen FBW, beides zugleich geht nicht ohne Änderung des Tests |
| FBY | Der Absturz des Likud bleibt in allen Varianten (Standard 43, 350 39, 348 49, ohne 147 42, ohne 147 mit 350 32 von 72). Die Bindung bremst im Nutzen höchstens 0,75 (1,5 mal Obergrenze 50 bei Pragmatischen), während Laune und Amt 3 bis 11 Punkte bewegen. Das Gewicht der Bindung steht im Doc ohne Zahl, im Code 1,5 | Gewicht der Bindung verdoppeln (S) hinter Schalter, in eigener Runde, weil Startbindung (Rechentest) und Wahltag dafür neu geeicht werden müssen. Gilt für alle Parteien, keine Regel nur für den Likud |
| FBZ | 350 (neue Parteien ziehen Enttäuschte) in den Standard? Ohne 147 senkt 350 den Absturz von 42 auf 32 von 72 und macht den Verlauf der Partei Bennett richtig (klein an der Wahl), drückt aber Blau-Weiß 2019b auf 8 Sitze (echt 33), weil Wähler von Yesh Atid und Awoda mit ihren Parteien nicht unzufrieden sind. Echt kam Gantz über den Kandidaten und das Sammeln gegen Netanyahu | 350 in den Standard, zusammen mit einer Lösung für das Sammeln (FBW oder eine eigene Runde dazu). Allein nicht, solange Blau-Weiß 2019 so klein bleibt. Variante mit vollem Sog ab 0,25 gemessen (v594/v595), besser für New Hope, nicht für Blau-Weiß. Wenn 350 kommt, dann mit 0,25 |
