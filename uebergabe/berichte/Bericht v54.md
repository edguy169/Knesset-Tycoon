# Bericht v54 (18. Dezember 2026, Folgeauftrag zu Bericht v53 mit Nachtrag 1 und 2)

**Stand für den Großlauf.** Nein. Keine Variante hält beide Teile des Zielrahmens. Wo die Traditionellen wie in den Quellen nach Lage wählen (Gewicht der Positionen mal 2,67), fällt der Likud unter 29. Wo der Likud im Rahmen bleibt (Paket mit 375), bleibt Blau-Weiß bei 27, die Traditionellen wählen weiter als Block, und der Likud fällt in 5 von 72 Läufen unter 12. Standard unverändert (366, 367, 370, 371), feste Tests 12 grün. 375 bis 378 sind gebaut und bleiben hinter Schaltern, Fragen FCU und FCV.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert, Code mit 375 bis 378 hinter Schaltern (Commit siehe Abschluss), feste Tests s547 12 von 12 grün |
| Messungen (je 72 Läufe, eigene Eichung) | A Standard v682/v683, B Paket 375 v722/v723, C Flügel Mitte v724/v725, D Flügel Mitte mit Paket v726/v727, E Positionen 2,67 mit D v728/v729, F Positionen 2,67 mit C v730/v731, G Positionen 1,6 mit D v732/v733, H Flügel nach Quellen (378) mit Paket und Positionen 2,67 v734/v735, I wie H mit Positionen 1,6 v736/v737 |
| Proben | punkte_probe.py (Wahl je Wählerpunkt nach Lage), fluegel_probe.py (Wahl je Flügel 2015 und erste Wahl ab 2019), sperren_wahl.py, richtung_scan.sh, amt_gewinn.py |
| Nächste Nummer | Änderung 379, Frage FCW, Problemliste 160, Bericht v55 |

Paket heißt 375 mit 364 und Neuheitsbonus 2,67. Positionen heißt Gewicht der Positionen im Nutzen (377).

## Zieltabelle (72 Läufe je Zeile, Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022, Startwert 0 und 100)

| Variante | Likud | Likud unter 12 | zwei größte 1. / 2. / 3. Wahl | Blau-Weiß | Traditionelle Likud / Blau-Weiß | Säkulares Zentrum Likud / Blau-Weiß / Arbeitspartei / Meretz | Band | Absurdes | test_richtung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 47 bis 55 / 22 bis 39 % | Tel Aviv 2019 Likud 19, Blau-Weiß 46, Meretz 9 % (Arbeitspartei nicht belegt) | wie Standard | ok | grün |
| A Standard (370) | 34 / 31 / 32 / 33 / 32 und 35 / 32 / 33 / 33,5 / 32,5 | 1 | 55 / 52 / 52 | 21 | 63 / 7,5 | 3 / 53 / 18 / 24 | 12 / 12 | ok | grün |
| B Paket 375 | 34 / 31 / 32 / 33 / 32 und 37 / 34,5 / 34,5 / 34,5 / 32 | 5 | 59,5 / 56 / 53 | 27 | 67 / 11 | 0 / 68 / 10 / 20 | 10 / 12 | ok | grün |
| C Flügel Mitte | 33 / 30 / 31 / 31 / 30,5 und 33 / 30 / 30 / 31 / 30,5 | 1 | 54 / 51 / 49 | 22 | 60 / 8 | 3 / 53 / 19 / 23 | 12 / 12 | ok | grün |
| D Flügel Mitte mit Paket | 35,5 / 31,5 / 33 / 33,5 / 33 und 34,5 / 33 / 33 / 33 / 31,5 | 5 | 59,5 / 55 / 52 | 27 | 64 / 11 | 0 / 68 / 13 / 19 | 11 / 11 | NEIN (1) / ok | grün |
| E Positionen 2,67 mit D | 27 / 26,5 / 24,5 / 26 / 25 und 28 / 27,5 / 26 / 27 / 25 | 4 | 56 / 52,5 / 50 | 27 | 50 / 14 | 1,5 / 62 / 14 / 22 | 8 / 9 | NEIN (1) / ok | grün |
| F Positionen 2,67 mit C | 28 / 26,5 / 25 / 26 / 25 und 28 / 26 / 26 / 25 / 24,5 | 1 | 48 / 47 / 45 | 23 | 48 / 12 | 6 / 50 / 16 / 25 | 13 / 12 | NEIN (1) / ok | grün |
| G Positionen 1,6 mit D | 32,5 / 30 / 29 / 30,5 / 30,5 und 33 / 31,5 / 31 / 30,5 / 29,5 | 3 | 59 / 54 / 53 | 28 | 61 / 12 | 0 / 66 / 11 / 21 | 10 / 11 | ok | rot |
| H Flügel nach Quellen, Paket, Positionen 2,67 | 25 / 23,5 / 22 / 23 / 23 und 26 / 25 / 25 / 24 / 23 | 2 | 51 / 49 / 48 | 23 | 48 / 15 | 4,6 / 55 / 15 / 25 | 12 / 11 | ok / NEIN (1) | grün |
| I Flügel nach Quellen, Paket, Positionen 1,6 | 30 / 29,5 / 28 / 28 / 26,5 und 30 / 29 / 28 / 28 / 28,5 | 3, Netanyahu geht zweimal | 55 / 50 / 47 | 24 | 56 / 11 | 2 / 60 / 13 / 23 | 9 / 9 | NEIN (1) / ok | rot |

Weitere Punkte. Gantz allein in den ersten 5 Wochen mit Neuheitsbonus 2,67 19 bis 22 (echt 13, nach der Rede 19 bis 24), ohne 8 bis 9. Otzma ohne Sitz 2019a in 4 bis 19 von 36 Läufen (Grenze 9), in allen Varianten mit Paket darüber. Startwahl in allen Varianten ok (Block 60 bis 62, jede Liste auf einen Sitz 70 bis 72 von 72). Zweite Wahl 2015 bei Block 60 wie im Standard mit 370 (2 von 4 bis 5, Startwert 0). Mit Flügeln nach Quellen und Positionen öfter Wahlen vor Mitte 2018 (10 bis 14 von 33). Knappheit an den festen Tagen 0,8 bis 0,98, 2021 nicht schwächer.

## 0. Entscheidungen umgesetzt

| Punkt | Umsetzung |
| --- | --- |
| FCT (374) | nein, 374 bleibt nur als Messgröße im Code (KT_AMT_BETA_NACH), ohne Wirkung |
| FCS (373) | nein, bleibt ohne Wirkung hinter Schalter |
| Neuheitsbonus 2,67 | in jedem Paket gemessen |
| Nachtrag 1 | Reihenfolge 2a und b, dann Flügel Mitte (376), Punkt 3 entfällt, 2c danach |
| Nachtrag 2 | Flügel in beide Richtungen (378), ersetzt 376, gemessen mit Positionen 2,67 und 1,6 und Paket |

## 1. Bonus für das Amt nach der Abstimmung über den Amtsinhaber (375)

Regel. Maß ist der Anteil der Sitze (Wahlabsicht ohne Bonus) der übrigen jüdischen Listen, deren Spitze eine Koalitionssperre gegen den Ministerpräsidenten hat (Groll ab 60, mit 364 auch liberale Chefs gegen einen Angeklagten). Liste des Ministerpräsidenten und arabische Listen zählen nicht (sie regieren mit keinem jüdischen Ministerpräsidenten, ihre Haltung ist keine Abstimmung über ihn). Klientelparteien zählen und senken den Anteil, wie echt. Bis 20 % Bonus 1,0, ab 60 % 2,67, dazwischen gerade. Echt 2015 6 % (Meretz), April 2019 60 % (Blau-Weiß, Arbeitspartei, Meretz), September 2019 69 %, 2020 68 %.

| Wahl (Paket, 72 Läufe) | Anteil sperrend (Mitte) | Bonus Mitte (10 bis 90 %) | sperrende Listen (häufigste) |
| --- | --- | --- | --- |
| Startwahl 2015 | 0,16 | 1,0 (1,0 bis 1,0) | Yesh Atid in allen Läufen (Lapid Groll 67 aus den Startdaten) |
| Wahlen 2019 | 0,11 | 1,0 (1,0 bis 2,67) | Yisrael Beiteinu, Gantz mit Yesh Atid, Arbeitspartei-Liste, Meretz |
| Wahlen 2020 | 0,65 | 2,67 (1,0 bis 2,67) | Yisrael Beiteinu mit Kulanu, Gantz mit Yesh Atid, Arbeitspartei-Liste |
| Wahlen 2022 | 0,45 | 2,06 (1,0 bis 2,67) | Gantz mit Yesh Atid, Yisrael Beiteinu, Meretz |

Befund. Ohne 364 sperren an der ersten Wahl ab 2019 nur Yisrael Beiteinu (76 von 144 Wahlen) und einzelne kleine Listen. Gantz, Lapid, Arbeitspartei und Meretz haben nie Groll ab 60 gegen Netanyahu (sperren_wahl.py, v682, v683, v690, v691). Mit 364 sperren sie, sobald Netanyahu angeklagt ist, das ist an der ersten Wahl ab 2019 in 72 von 144 Wahlen so (echt seit Februar 2019). test_richtung grün ohne Ausnahme, die Regel gibt an der Startwahl selbst 1,0. Startwahl ohne 373 geeicht.

## 2. Warum die Traditionellen als Block wählen

### 2a Wahl je Wählerpunkt nach Lage (Sicherheit und Nation nach den Achsgewichten, geschnitten wie die Selbsteinstufung, je 4 bis 6 Läufe, Woche vor der ersten Wahl ab 2019)

| Traditionelle, Lage | Standard Likud / Blau-Weiß | Q3 (v53) Likud / Blau-Weiß | E Positionen 2,67 Likud / Blau-Weiß |
| --- | --- | --- | --- |
| rechts (46 %) | 84 / 2 | 90 / 1 | 75 / 3 |
| Mitte-rechts (23 %) | 61 / 12 | 78 / 10 | 42 / 21 |
| Mitte (17 %) | 44 / 20 | 66 / 18 | 39 / 43 |
| Mitte-links (7 %) | 30 / 21 | 54 / 19 | 24 / 47 |
| links (7 %) | 6 / 9 | 11 / 5 | 10 / 30 |

Säkulare Peripherie und Russischsprachige zeigen dasselbe Muster, schwächer. Befund. Im Standard wählt die Mitte zum Teil nach Lage, mit dem starken Bonus (Q3) fast als Block. Erst mit dem Gewicht der Positionen mal 2,67 wählt die Mitte überwiegend Blau-Weiß.

### 2b Gegen die Quellen

IDI 1/2019, nicht religiöse Traditionelle rechts 46, Mitte-rechts 23, Mitte 17, Mitte-links 7, links 3 %, Wahl 2020 Likud 47, Blau-Weiß 39 % (INES nach JPPI). Für 39 % Blau-Weiß müsste die Mitte etwa zu zwei Dritteln und Mitte-rechts zu gut der Hälfte Blau-Weiß wählen. Das schafft nur das Gewicht der Positionen (E), dort liegt der Likud bei den Traditionellen mit 50 % im Bereich der Quellen, Blau-Weiß mit 14 % aber noch darunter.

### 2c Gewicht der Positionen (377)

Siehe Zieltabelle E bis I. Mit 2,67 wählen die Gruppen nach Lage (Traditionelle Likud 48 bis 50 %), der Likud fällt an den Wahlen 2019 bis 2022 auf 22 bis 28 Sitze. Mit 1,6 bleibt der Likud knapp im Rahmen (G), die Traditionellen wählen aber wieder fast als Block (61 %), und test_richtung wird rot (Nationalreligiöse kompromisslos, Jüdisches Heim 41,3 vor Tkuma 35,8).

## 3. Flügel (Nachtrag 1 und 2)

### 3a Flügel je Milieu (378, Tabelle mit Quelle im Änderungsprotokoll 378)

| Milieu | Flügel und Anteil | Gruppe der Quelle |
| --- | --- | --- |
| Säkulares Zentrum | Friedenslager 0,45, Liberale Mitte 0,30, Falken 0,25 (vorher 0,40, 0,38, 0,22) | Säkulare links und Mitte-links, Mitte, Mitte-rechts und rechts |
| Säkulare Peripherie | Hauptflügel 0,455, Radikale Rechte 0,015, Antiklerikale Rechte 0,04, Tauben 0,15, Mitte 0,34 (neu) | rechts 0,51, links 0,15, Mitte 0,34 |
| Russischsprachige | Hauptflügel 0,80, Säkular-liberale Mitte 0,20 (unverändert) | rechts und Mitte-rechts, Mitte und links |
| Traditionelle | Nationaler 0,52, Sozialer 0,22, Radikale Rechte 0,04, Tauben 0,08, Mitte 0,14 (neu) | rechts und Mitte-rechts 0,78, links 0,08, Mitte 0,14 |
| Nationalreligiöse | Hauptströmung 0,77, Kahanisten 0,12, Moderate 0,11 (vorher 0,81, 0,12, 0,07) | Religiöse rechts, rechts radikal, Mitte |
| Ultraorthodoxe | Hauptströmung 0,95 (folgt dem Rat), Nationaler Rand 0,05 (unverändert) | alle Stufen, Mitte und links zusammen 8 % ohne eigenen Flügel |
| Arabische Bürger, Drusen | unverändert | keine Quelle auf derselben Skala |

Verteilung der Säkularen (b). Säkulare zusammen links 24, Mitte 28, rechts 48 %. Russischsprachige rechts 80 % (Khanin, Times of Israel), rechte Seite im Säkularen Zentrum ein Viertel (Tel Aviv 2015 Likud 18 %, 2019 19 %, rechte Listen zusammen etwa ein Viertel), der Rest der rechten Seite in der Peripherie. Die Falken gab es schon (Gegenflügel 173 ohne Hauptpartei, Likud dort 3 %), sie werden ein eigener Flügel mit Hauptpartei aus der Eichung (Likud, in allen drei Zellen 1,0).

### 3b Wie die Flügel wählen (fluegel_probe.py, 3 bis 4 Läufe)

| Flügel | 2015 (D, H) | erste Wahl ab 2019 (C, D, E, H) | Erwartung |
| --- | --- | --- | --- |
| Traditionelle Mitte | Kulanu 57 bis 58, Likud 16 bis 17, Union 6 bis 9 % | Kulanu 38 bis 66, Likud 15 bis 31, Blau-Weiß 9 bis 20 % | 2015 Kulanu, Union, Yesh Atid vor Likud (trifft), 2019 eher Blau-Weiß (trifft nicht) |
| Säkulare Peripherie Mitte | Kulanu 26 bis 35, Union 31 bis 53, Likud 1 bis 22 % | Kulanu 20 bis 58, Blau-Weiß 11 bis 43, Likud 6 bis 57 % | |
| Säkulares Zentrum Falken (H) | Likud 65, Yesh Atid 21 % | Blau-Weiß 50, Likud 43 % | Tel Aviv 2015 Likud 18, 2019 19 % (trifft 2015) |

Befund. Die Mitte wählt 2015 wie erwartet, hängt danach an Kulanu und geht 2019 kaum zu Blau-Weiß. Die Partei Gantz steht bei Religion auf −40 (Gantz), Kulanu auf −10, die Mitte der Traditionellen auf +2 bis +27, bei Kompromisslosen fällt Gantz aus der Vorauswahl (Problemliste 156). Im Säkularen Zentrum wählen die Falken 2019 zur Hälfte Blau-Weiß, der Likud kommt dort im ganzen Milieu nur auf 2 bis 6 % (Tel Aviv 19 %).

### 3c Andere Teile des Modells (d)

Die Flügel der Wähler wirken im Wählermodell (Stützstellen, Bindung je Zelle, Teilung), beim Verschieben der Flügel mit den Stimmungen und in test_richtung. Gruppen der Mitglieder, Flügel in Parteien (Abspaltung, Anführer) und Lebenslagen laufen über Milieu und Anteil, sie bleiben unberührt. UI, der Milieubildschirm zeigt die neuen Flügel als weitere Zeilen (Eintrag im Änderungsprotokoll 376 und 378).

## 4. Standard und Abschluss

| Punkt | Stand |
| --- | --- |
| in den Standard | nichts. Flügel nach Quellen (378) sind Datenkorrektur mit Quelle, halten aber den Likud-Rahmen nicht (allein mit Positionen 2,67 22 bis 26, mit 1,6 26,5 bis 30). Flügel Mitte allein (C) ist neutral (Likud 30 bis 33, Blau-Weiß 22), hält den Blau-Weiß-Teil nicht |
| feste Tests | Gesamtlauf auf dem Standard mit allen neuen Schaltern aus (s547) 12 von 12 grün. test_richtung in jeder Variante gemessen, rot nur mit Positionen 1,6 (G, I) |
| Großlauf | nein |
| neue Punkte Problemliste | 155 bis 159 |

### Fragen

```
Frage FCU (375, Bonus nach der Abstimmung über den Amtsinhaber, braucht 364)

Worum es geht: Der Bonus steigt nur, wenn viele Parteien eine Koalitionssperre gegen den Ministerpräsidenten haben. Im Spiel entsteht diese Sperre bei Gantz, Lapid, Arbeitspartei und Meretz nie über Groll, nur über 364 (liberale Chefs zählen gegen einen Angeklagten, bisher Frage FCH, hinter Schalter). Mit 364 sperren sie, sobald Netanyahu angeklagt ist, im Spiel an der ersten Wahl ab 2019 in der Hälfte der Läufe (echt seit Februar 2019 angekündigt).

Was es bringt (mit Neuheitsbonus 2,67): Startwahl und test_richtung ohne Ausnahme wie heute (Bonus an der Startwahl aus der Regel 1,0), zwei größte an der 1. Wahl 59,5 statt 55, Blau-Weiß 27 statt 21, Gantz nach der Gründung 22, Likud im Rahmen (34 bis 37 an 2019a).
Was schlechter wird: Likud fällt in 5 von 72 Läufen unter 12 (Standard 1), Otzma 2019a öfter ohne Sitz, das Duell bleibt unter echt, weil der Bonus nur dort steigt, wo Netanyahu angeklagt ist.

Vorschlag: 364 als Baustein von 375 annehmen, beides aber erst in den Standard, wenn die Abstürze behoben sind. Als nächsten Schritt die Abstürze 2024 bis 2026 zerlegen.
Ja / Nein?
```

```
Frage FCV (Flügel nach Quellen und Gewicht der Positionen)

Worum es geht: Mit den Flügeln nach Quellen und dem Gewicht der Positionen mal 2,67 wählen die Traditionellen nach Lage, beim Likud genau im Bereich der Quellen (48 bis 50 %). Der Likud verliert aber insgesamt zu viel (22 bis 26 Sitze). Zwei Gründe aus den Proben. Erstens geht die Mitte der Traditionellen und der Peripherie zu Kulanu statt zu Blau-Weiß, weil die Partei Gantz bei Religion weit säkular steht (−40, Kulanu −10, Mitte der Traditionellen +2 bis +27), und Kulanu behält 2019 die Wähler, die echt zu Blau-Weiß gingen. Zweitens holen die Falken im Säkularen Zentrum 2019 nur 43 % für den Likud.

Vorschlag: Die Flügel nach Quellen (378) und das Gewicht der Positionen bleiben hinter Schaltern. Als nächster Schritt die Lage der Partei Gantz bei Religion gegen die Quellen prüfen (Programm und Wähler von Blau-Weiß 2019), weil sie entscheidet, ob die Mitte zu Blau-Weiß oder zu Kulanu geht. Danach mit Flügeln nach Quellen und Positionen neu messen.
Ja / Nein?
```

## Quellen

| Quelle | Inhalt |
| --- | --- |
| IDI, Wahlumfrage 1/2019 (Hermann, Anabi), Tabelle 2 | Selbsteinstufung nach Religiosität |
| Times of Israel, 12. Februar 2015 | Russischsprachige seit 1989 rechts 31, Mitte-rechts 31 % |
| Israel Hayom, 8. März 2019 (Khanin) | Russischsprachige über 60 % gemäßigt rechts, 15 bis 20 % weiter rechts |
| Times of Israel, April 2019 | Tel Aviv Blau-Weiß 45,8, Likud 19,2, Meretz 9,0, Zehut 2,0 % |
| Ynet, März 2015 | Tel Aviv Union 34,3, Likud 18,3, Meretz 13,0 % |
| JPPI nach INES März 2021 | Traditionelle 2020 Likud 47 und 55, Blau-Weiß 39 und 22 % |
