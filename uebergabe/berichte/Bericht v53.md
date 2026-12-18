# Bericht v53 (18. Dezember 2026, Folgeauftrag zu Bericht v52)

**Stand für den Großlauf.** Nein. Mit 374 (Bonus für das Amt ab der Startwahl 2,67) und Neuheitsbonus 2,67 entsteht das Duell (zwei größte an der 1. und 2. Wahl 69 und 65, echt 70 und 65), Blau-Weiß kommt auf 30, alle 12 festen Tests grün. Es bleibt eine Lücke beim Likud. Er wird zu groß (38 bis 40 statt 32 bis 36), fällt in 2 von 72 Läufen spät unter 12, und das Band wird schlechter. 374 ist eine neue Regel, deshalb Frage FCT. Neuer Standard ist 370 (FCQ), feste Tests 12 grün.

| | |
| --- | --- |
| Zweig | fable |
| Standard | 366, 367, 370, 371 (Commit 4f3d111 für 370), 373 und 374 nur hinter Schaltern (Commit a9111e6) |
| Messungen | P1 v712/v713, P2 v714/v715, P3 v716/v717 (je mit 373 und eigener Eichung s534 bis s536), Q3 v718/v719, Q2 v720/v721 (374, Eichung des Standards, s538), Vergleich Standard mit 370 v682/v683, Eichungen ohne 373 mit Bonus 2,67 (s527), 2,0 (s530), 1,6 (s531), Abtastung test_richtung (richtung_scan.sh) |
| Werkzeuge | duell.py (zwei größte und Knappheit an festen Tagen und Wahlen), amt_gewinn.py (Gewinn aus dem Bonus je Likud und Herausforderer), eich_plus.sh, richtung_scan.sh, amt2015b.py (Führende im Wahlkampf 2015) |
| Nächste Nummer | Änderung 375, Frage FCU, Problemliste 155, Bericht v54 |

## Zieltabelle (72 Läufe je Spalte, Startwert 0 und 100)

| Punkt | Ziel | Standard 370 | P2 (2,67 / 1,6, 373) | P3 (2,67 / 2,67, 373) | Q2 (374, Neuheit 1,6) | Q3 (374, Neuheit 2,67) |
| --- | --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | ab 29 (echt 35 / 32 / 36 / 30 / 32) | 34 / 31 / 32 / 33 / 32 | 38 bis 40 / 37 / 36 bis 37 / 37 / 36 bis 38 | 38 bis 39 / 36,5 bis 37 / 36 / 36 bis 37 / 36 bis 37 | 41,5 bis 42 / 39 / 38 bis 39 / 38 bis 40 / 38 | 40 bis 41 / 38 bis 39 / 36,5 bis 39 / 39 / 38 |
| Likud unter 12 | 0 | 1 | 1 | 4 | 0 | 2 (2025, 2026) |
| Netanyahu verliert oder geht | nie | nie | nie | nie | nie | nie |
| zwei größte an den Wahlen 1. bis 5. ab 2019 | 70 / 65 / 69 / 47 / 56 | 55 / 52 / 52 / 49 / 49 | 65 / 61 / 58 / 58 / 55,5 | 67 / 63 / 61 / 60,5 / 57,5 | 68 / 64 / 61 / 59,5 / 58 | 69 / 65 / 62 / 61,5 / 58 |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 / 2021 / 2022 | ab 62 (2019a bis 2020) | 55 / 47,5 / 51 / 50 / 49 | 64 / 64 / 56 / 54 / 54 | 65,5 / 65 / 56 / 57 / 54 | 66 / 65 / 59 / 57 / 56 | 68,5 / 65,5 / 59 / 57 / 55 |
| Knappheit an den festen Tagen | 2021 schwächer | 0,62 bis 0,85 | 0,85 bis 0,92 | 0,91 bis 0,98 | 0,76 bis 0,88 | 0,84 bis 0,98 |
| Blau-Weiß (Gantz mit Yesh Atid) an den Wahlen | ab 30 | 21 | 29 | 30 | 28 | 30 |
| Gantz allein, erste 5 Wochen | 12 bis 15, später 19 bis 24 | 9,6 | 13,4 | 23,2 | 13,7 | 24 |
| Liste mit Yesh Atid, erste 5 Wochen | 35 bis 36 | 18 | 26,8 | 29,5 | 26,3 | 29,8 |
| Traditionelle Blau-Weiß / Likud | 22 bis 39 / 47 bis 55 % | 6 / 62 % | 12 / 70 % | 13 / 69 % | 12 / 72 % | 13 / 73 % |
| Startwahl Block, jede Liste auf einen Sitz | wie Standard | 71 von 72, 70 von 72 | ok, 68 von 72 | ok, 68 von 72 | ok, 70 von 72 | ok, 70 von 72 |
| nicht im Band | wie Standard | 12 / 12 | 17 / 16 | 13 / 16 | 18 / 18 | 15 / 17 |
| Absurdes | ok | zweite Wahl 2015 NEIN | ok | ok | ok | ok |
| Otzma ohne Sitz 2019a (Grenze 9) | | 9 | 15 | 16 bis 17 | 10 bis 13 | 14 bis 17 |
| feste Tests | 12 grün | 12 grün (s537) | test_richtung rot | test_richtung rot | 12 grün | 12 grün |

## 0. Entscheidungen umgesetzt

| Punkt | Umsetzung |
| --- | --- |
| FCQ (370) | Standard (Commit 4f3d111), kern/waehler.py AMT_NUR_FUEHR an, Messschalter KT_AUS=amt_fuehrende, Versatz am Wahltag aus der Eichung für 370 (s522). Feste Tests auf dem Standard 12 von 12 grün (s537) |
| FCR (372) | im Paket gemessen, Neuheitsbonus 1,6 und 2,67 |
| Bonus für das Amt 2,67 | im Paket gemessen, siehe 1 |
| Knappheit (342) | bleibt |

## 1. Paket messen

### 1a Bonus 2,67 zum Start kippt die Startwahl

Ohne Zusatz findet die Eichung mit Bonus 2,67 und 2,0 keinen festen Punkt. Von Runde zu Runde springt die Startwahl in allen 36 Läufen gleich zwischen zwei Bildern.

| Bonus | Bild 1 | Bild 2 | Eichung |
| --- | --- | --- | --- |
| 2,67 (s527) | Likud 28 bis 31, ZU 25 bis 26, Kulanu 1 bis 3, Meretz 0,5 bis 1,2 % | Kulanu 23 bis 26, ZU 5 bis 8, Likud 10 bis 22 % | kein fester Punkt |
| 2,0 (s530) | Likud 25 bis 28, ZU 22 bis 26, Kulanu 4 bis 6 % | Kulanu 20 bis 22, ZU 9 % | kein fester Punkt |
| 1,6 (s531) | Likud 23,9, ZU 19,8, Kulanu 6,8 bis 7,7, Meretz 4,1 % | Kulanu über 15 % in 11 bis 18 von 36 Läufen | nahe 2015, kippt aber |

Ursache (Spur amt2015b.py, Lauf 0). Die Führenden der Lager kommen aus der Wahlabsicht ohne den Bonus (170), das zweite Lager führt die stärkste Liste außerhalb der Koalition (206). Ohne Bonus liegen ZU und Kulanu im Spiel fast gleich (Standard ohne 370 20 zu 12 Sitze, mit 370 17 zu 13, Bonus 1,6 15 zu 15), echt standen sie Anfang 2015 bei 22 bis 24 und 8 bis 10. Mit großem Bonus braucht Kulanu viel Ausgangswert für seine 7,6 %, überholt die ZU ohne Bonus, führt das zweite Lager und zieht den Bonus an sich.

Zwei Wege dagegen, beide gebaut. 373 (Frage FCS) hält die Führenden zum Start bis zur Startwahl fest, dann geht die Eichung bei 2,67 glatt durch (Kulanu über 15 % in 0 von 36). 374 (Frage FCT) lässt den Bonus bis zur Startwahl bei 1,0 und hebt ihn danach auf 2,67, dann bleiben Eichung, Startwahl und feste Tests wie im Standard.

### 1b P1 bis P3 (mit 373, Bonus 2,67 schon zum Start)

Werte in der Zieltabelle (P1 Neuheit 1,0, Likud 39,5 bis 41 an 2019a, Blau-Weiß 27, Partei Gantz nur in 23 von 36 Läufen, Absurdes NEIN mit Likud unter 10 im Jahr 2016). In allen drei wird test_richtung rot, siehe 3.

### 1c Q2 und Q3 (374, Bonus 1,0 bis zur Startwahl, danach 2,67)

Werte in der Zieltabelle. Q3 bringt das Duell an der 1. und 2. Wahl auf echt (69 und 65), Blau-Weiß 30 und Gantz allein 24 (echt 19 bis 24 nach der ersten Rede). Q2 trifft den Start von Gantz (13,7, echt 12 bis 15), Blau-Weiß bleibt bei 28, dafür kein Absturz des Likud. In beiden zieht der Likud zu viel.

## 2. Was jede Variante zeigt

| Punkt | Befund |
| --- | --- |
| a Zielrahmen | Zieltabelle |
| b zwei größte und Knappheit | Duell an der 1. und 2. Wahl in Q3 wie echt. Die 3. Wahl bleibt mit 61 bis 62 unter echt 69, die 4. Wahl liegt mit 59,5 bis 61,5 über echt 47. Die Knappheit bleibt an allen Tagen hoch (0,84 bis 0,98), 2021 wird nicht schwächer, weil im Spiel der Herausforderer an jeder Wahl nahe am Likud liegt |
| c Start der Partei Gantz | Neuheit 1,6 trifft den Start (13 bis 14), Neuheit 2,67 den Stand nach der Rede (23 bis 24). Liste mit Yesh Atid gegen beide getrennt (gantz_probe, je 3 bis 4 Läufe), Standard −1,6, Neuheit 1,6 −0,4, Neuheit 2,67 +1,5 (echt +2 bis 3) |
| d Traditionelle | Blau-Weiß 12 bis 13 % (echt 22 bis 39), Likud 69 bis 73 % (echt 47 bis 55). Schlechter als im Standard beim Likud |
| e Meretz, Startwahl, Haredim, Hürde | test_richtung mit 374 grün (Start wie Standard), mit 373 rot. Jede Liste auf einen Sitz 68 bis 70 von 72. Haredim unter dem Band wie im Standard. Neu öfter ohne Sitz Otzma (10 bis 17 von 36, Grenze 9), allein unter der Hürde vor allem Meretz (bis 15 Fälle), Partei Bennett, Yachad, Yisrael Beiteinu |
| f zweite Wahl 2015, Regierung ohne Likud | zweite Wahl 2015 bei Block 60 2 von 4 bis 5 (Startwert 0, wie Standard mit 370), Regierung ohne Likud 0 bis 2 von 36 |

## 3. Standard

Keine Variante hält beide Teile des Zielrahmens ohne Verschlechterung. Die beste ist Q3 (374, Neuheitsbonus 2,67). Sie ist eine neue Regel (Bonus erst ab der Startwahl), deshalb nicht im Standard, Frage FCT.

### 3a test_richtung mit Bonus 2,67 zum Start (Ursache)

| Bonus | Meretz ohne Ausgangswert | Umkehrungen |
| --- | --- | --- |
| 1,0 | 3,46 % | keine, grün |
| 1,2 | 3,18 % | 1 |
| 1,4 | 2,91 % | 1 |
| 1,6 | 2,66 % | 2 |
| 2,0 | 2,19 % | 2 |
| 2,67 | 1,55 % | Liberale Mitte Arbeitspartei vor Yesh Atid |

In der Prüfung tritt 2015 jede Partei allein an, ohne Ausgangswert. Die Arbeitspartei führt das zweite Lager und zieht mit dem großen Bonus Meretz-Wähler und die pragmatische liberale Mitte an sich. Die Startbindung kann das nicht ausgleichen, Meretz steht im Säkularen Zentrum schon an der Obergrenze (Probe mit Strafterm Meretz mit Bonus 4,5 %, Meretz mit Bonus bleibt bei 2,6 %). Prüft man ohne den Bonus, kippen zwei Zellen der Nationalreligiösen. Der Test bleibt, wie er ist.

### 3b Lücke Likud zerlegt (amt_gewinn.py, Wahlabsicht mit minus ohne Bonus)

| Variante | Likud ohne Bonus | Gewinn Likud | Herausforderer ohne Bonus | Gewinn Herausforderer |
| --- | --- | --- | --- | --- |
| Standard ohne 370 | 26 bis 28 | +4 | 15 bis 17 | 0 bis +1 |
| Standard 370 | 27 bis 28 | +5 | 16 bis 18 | +1,5 bis +3 |
| P2 | 25 bis 26 | +11 bis +12 | 17 bis 19 | +6 bis +8 |
| Q2 | 27 | +12 | 18 bis 18,5 | +7 |
| Q3 | 25 bis 27 | +12 bis +13 | 17 bis 21,5 | +5 bis +8 |

Der Bonus ist ein Zuschlag im Nutzen bei jedem Wähler, für den die Partei in Frage kommt (Vorauswahl, Verhältnis zum Milieu ab 0). Der Likud kommt in viel mehr Gruppen in Frage (Traditionelle, Peripherie, Russischsprachige, Nationalreligiöse) als Gantz (Säkulares Zentrum, Russischsprachige). Mit 2,67 holt er so 12 Sitze, der Herausforderer 7. Echt lagen 2019 beide bei 35, bei den Traditionellen hatte der Likud 47 bis 55 % (Problemliste 151).

### Fragen

| Frage | Worum es geht | Vorschlag |
| --- | --- | --- |
| FCT (374) | Bonus für das Amt erst ab der Startwahl auf 2,67, bis dahin 1,0 wie geeicht. So bleiben Startwahl und feste Tests wie heute, und danach wirkt der Bonus im alten Verhältnis zur Bindung. Mit Neuheitsbonus 2,67 (Q3) Duell an der 1. und 2. Wahl wie echt, Blau-Weiß 30, alle festen Tests grün. Der Likud wird aber zu groß (38 bis 40) und fällt in 2 von 72 Läufen spät unter 12 | ja, Q3 in den Standard, die Lücke beim Likud als nächster Auftrag (Problemliste 151) |
| FCS (373) | Führende zum Start bis zur Startwahl | erledigt sich mit 374, nein |

## 4. Abschluss

| Punkt | Stand |
| --- | --- |
| feste Tests | voller Lauf auf dem Standard mit 370 (s537) 12 von 12 grün. Mit 374 Q3 und Q2 (s538) je 12 von 12 grün |
| Großlauf | nein |
| neue Punkte Problemliste | 150 bis 154 |
