# Bericht v55 (19. Dezember 2026, Folgeauftrag zu Bericht v54 mit Nachtrag 1)

**Stand für den Großlauf.** Nein. Der beste Stand (Gesamtlauf ohne 383) hat test_richtung grün, trifft die Anker der Partei Gantz und hält den Likud knapp unter dem Rahmen (26 bis 29), Blau-Weiß bleibt bei 21. Mit 383 liegt der Likud im Rahmen (33 bis 36), dafür fallen Blau-Weiß bei den Traditionellen, Abstürze, Absurdes, Otzma und test_richtung durch. Standard unverändert.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert (366, 367, 370, 371) |
| Neu hinter Schaltern | 380 (FCW nein, bleibt aus), 381 Altersregel nach Doc für Yachad und Hatnua (KT_AN=neu2015_doc, Otzma getrennt KT_AN=neu2015_otzma), 382 Gewicht der Positionen je Achse (KT_POS_ACHSEN), 383 rechte Flügel über der Mitte (KT_AN=fluegel_lage_s), 384 Mitte ohne Richtung (KT_AN=mitte_ohne_richtung), 385 Neuheitsbonus 2,3 (Wert) |
| Messungen (eigene Eichung, 72 Läufe) | H+353 v738/v739, A1 382 v750/v751, A2 382 mit 383 v752/v753, G1 Gesamtlauf ohne 383 v756/v760 (71 Läufe), G2 Gesamtlauf mit 383 v757/v758, Neuheitsbonus 1,6 / 2,0 / 2,3 v754 / v755 / v756 (je 36) |
| Proben | naehe_achsen55.py (Nutzen je Achse), fluegel_probe.py und punkte_probe.py (jetzt ohne Wirkung auf den Lauf), neu_start.py (Anker), absturz_spur.py, zusatz55.py |
| Feste Tests | ein Gesamtlauf auf G1, 11 von 12 grün, test_spiel_2015 rot (Abschluss) |
| Nächste Nummer | Änderung 386, Frage FDC, Problemliste 172, Bericht v56 |

Paket heißt 375 mit 364 und Neuheitsbonus. Gesamtlauf heißt 378, Paket, 353, 381 (ohne Otzma), 382 Sicherheit 2,67, 384, Neuheitsbonus 2,3.

## Zieltabelle (Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022, Startwert 0 und 100)

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl | Blau-Weiß | Traditionelle Likud / Blau-Weiß | Säkulares Zentrum Likud / Blau-Weiß / Arbeitspartei / Meretz | Band | Absurdes | test_richtung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 47 bis 55 / 22 bis 39 % | Tel Aviv 2019 Likud 19, Blau-Weiß 46, Meretz 9 % | wie Standard (12 / 12) | ok | grün |
| H (v54, alle Achsen 2,67) | 25 / 23,5 / 22 / 23 / 23 und 26 / 25 / 25 / 24 / 23 | 2 | 51 / 49 / 48 | 23 | 48 / 15 | 4,6 / 55 / 15 / 25 | 12 / 11 | ok / NEIN (1) | grün |
| H mit 353 | 25 / 23,5 / 22,4 / 23,9 / 22,5 und 28 / 25,1 / 25 / 24,9 / 24,5 | 2 | 52 / 50 / 46 | 25 | 48,6 / 15,4 | 6,5 / 54 / 14,4 / 24 | 13 / 11 | ok / NEIN (1) | grün |
| A1 382 Sicherheit 2,67 | 27 / 26 / 25,4 / 26,8 / 26,3 und 28,4 / 27 / 26 / 26,5 / 24 | 5 | 53 / 50 / 51 | 24 | 48,3 / 14,8 | 8,8 / 47 / 17 / 23 | 9 / 12 | ok / ok | rot (Mitte) |
| A2 382 mit 383 | 33,5 / 32,5 / 33 / 34 / 32 und 36 / 33,3 / 33 / 33 / 31,8 | 12 | 55 / 50 / 49 | 18 | 65,9 / 6,8 | 4,4 / 54 / 15 / 24 | 11 / 11 | NEIN (2) / NEIN (2) | rot (Kahanisten, Radikale Rechte) |
| **G1 Gesamtlauf ohne 383** | 29 / 28 / 27 / 28 / 26 und 29 / 29 / 28 / 27 / 27 | 3 | 52 / 48 / 47 | 21 | 49,2 / 16 | 9,1 / 46 / 15 / 22 | 9 / 9 | ok / NEIN (1) | **grün** |
| G2 Gesamtlauf mit 383 | 34 / 34 / 33,5 / 33,5 / 33 und 35 / 33 / 33 / 36 / 34 | 11 | 54 / 51,5 / 52 | 21 | 67,2 / 6,3 | 5,4 / 49,5 / 16 / 25 | 11 / 11 | NEIN (3) / NEIN (1) | rot (Radikale Rechte, Gleichstand) |

Weitere Punkte (G1 / G2). Startwahl ok in beiden (Block 61 bis 62, jede Liste auf einen Sitz in 70 von 71 und 68 von 72). Netanyahu verliert oder geht in G1 nie, in G2 einmal. Kulanu allein an der ersten Wahl ab 2019 Mitte 7 und 6 (echt 4). Otzma ohne Sitz 2019a 16 / 10 und 30 / 27 von 36 (Grenze 9). Wahl vor Mitte 2018 bei Block ab 61 in 11 von 32 und 17 / 9 von 31 / 30 (v54 10 bis 14 von 33). Gantz erste Umfrage allein 14 und 15 (Anker 12 bis 15), Höchstwert allein 25 und 22 (Anker 19 bis 24).

## 1 Kulanu als neue Partei der Wahl 2015 (353, FBV neu)

a) 353 mit 378, Paket und Positionen 2,67, eigene Eichung (s548, v738/v739). Likud gleich bis +1, Kulanu allein an der ersten Wahl ab 2019 Mitte 6 wie ohne, Kulanu bei den Traditionellen 10,0 statt 10,6 %, in der Peripherie 14,2 statt 17,3 %, test_richtung grün. Ohne Paket und Positionen nicht mehr gemessen, der Nachtrag hat die Reihenfolge geändert. 353 kommt in den Gesamtlauf.

Weitere neue Parteien 2015 nach Doc. Nur Kulanu (November 2014) und Yachad (15. Dezember 2014), beide stehen in 353. Zionistische Union und Vereinte Liste waren neue Listen alter Parteien. Dabei gefunden, die Altersregel der Bindung im Doc galt im Code nur für Yesh Atid und Kulanu. 381 trägt nach Gründungsdatum Yachad 0 und Hatnua 1 nach. Otzma (Otzma LeYisrael November 2012) mit 1 kippt die Kahanisten in test_richtung (Otzma kompromisslos 2 %, Tkuma 57 %), deshalb getrennt, Frage FDA. Wörtlich träfe die Regel auch alte Parteien (Yisrael Beiteinu 0,76), Frage FCX.

b) Bindung der Mitte an Kulanu ist 0, es gibt keine Zelle (Kulanu 0 Wahlen vor 2015). Ausgangswert von Kulanu an der ersten Wahl ab 2019 −0,03 bis −0,1, ohne ihn wählt die Mitte gleich (Probe). Kulanu hält die Mitte allein über Position und Kahlon.

| Mitte, erste Wahl ab 2019 (Probe, 6 bis 12 Läufe) | Likud | Blau-Weiß | Kulanu | Shas |
| --- | --- | --- | --- | --- |
| Traditionelle, H | 18 bis 27 | 15 bis 23 | 36 bis 56 | 5 bis 7 |
| Traditionelle, H mit 353 | 26 | 22 | 40 | 9 |
| Traditionelle, G1 | 23 | 17 | 48 | 10 |
| Peripherie, H | 6 bis 8 | 39 bis 45 | 30 bis 43 | 0 |
| Peripherie, G1 | 12 | 52 | 29 | 0 |

## 2 Religion der Partei Gantz (FCV, 379)

Bleibt −40. Programm 2019 mit Verkehr am Schabbat nach Gemeinde, Lebenspartnerschaft statt Zivilehe, Wehrpflicht und Kernlehrplan für Ultraorthodoxe, also zwischen Kulanu (−10) und Yesh Atid (−65). Wähler von Blau-Weiß im Januar 2020 zu 69,5 % säkular und 23 % traditionell nicht religiös (IDI über Hiddush), im Modell kommen 19 % der Sitze von Blau-Weiß aus den Traditionellen. Zu klein ist Blau-Weiß insgesamt.

## 3 Likud zwischen D und H, Falken

a) Likud −7 Sitze an der ersten Wahl ab 2019. Traditionelle −5 (Sozialer Flügel 57 → 13 %, geht zu Shas; Nationaler Flügel 77 → 61 %, geht zu Blau-Weiß und Kulanu), Peripherie −1,8 (Mitte wählt 6 % Likud), Russischsprachige −1,2, Nationalreligiöse und übrige −1,7, Säkulares Zentrum +1,3.

b) Kein Rechenfehler im Modell, aber einer in der Probe. 4,6 % ist die Mitte über 72 Läufe, der Likud im Säkularen Zentrum streut je Lauf von 0 bis 17,5 %. Die Probe rief das Modell ein weiteres Mal auf und veränderte damit den Lauf (andere Wahltermine), die 43 % kamen aus 3 solchen Läufen. Behoben, die Probe setzt den Stand zurück. Sauber über 12 Läufe Falken Likud 2 bis 68 %, Mitte 24 %. Fast der ganze Likud im Milieu kommt aus den Falken.

## 4 Abstürze 2024 bis 2026 mit dem Paket

Alle 5 Läufe (v722/v723) nach Sperre oder Abgang von Netanyahu und Chefwechsel (Katz, Regev, Barkat). In 4 wächst eine erfundene neue Partei mit vollem Neuheitsbonus von 17 % auf 22 bis 28 Sitze und nimmt 55 bis 66 % der Traditionellen (Lauf 20, Partei 109, Ausgangswert 2,6, Umfragen bis 47). Einmal wählen die Traditionellen nach Chef Katz die Liste Shas mit UTJ (64 %). Treue zum Likud fällt nach Netanyahu von etwa 87 auf 16 bis 27 (354, Treue gehört der Person). FCW (Schwelle 20 %) nein, stattdessen Punkt 2 des Nachtrags.

Mit Neuheitsbonus 2,3 im Gesamtlauf G1 3 Abstürze von 71. Lauf 19 (2025) eine gemeinsame Liste Likud mit Jüdischem Heim, Tkuma und Bennett zerfällt (33 → 11 und 13), Chef seit 2022 ein Bedarfspolitiker. Läufe 30 und 20 (v760) Netanyahu Chef, Regev und Sa'ar spalten sich ab und holen zusammen 21 bis 22 Sitze, bei den Traditionellen 47 bis 56 %. Erfundene Listen ab 15 Sitzen nur noch an 2 von 390 Wahlen. Die Abstürze kommen jetzt aus dem Zerfall des Likud selbst, nicht aus dem Bonus.

## Nachtrag 1, Punkt 1 Gewicht der Positionen je Achse

a) Zerlegung je Achse (Positionen 2,67 auf allen Achsen, Woche vor der ersten Wahl ab 2019, Nutzen aus Positionen, negativ heißt fern).

| Flügel | Likud gesamt | davon Sicherheit / Wirtschaft / Religion | Shas | Kulanu | Gantz |
| --- | --- | --- | --- | --- | --- |
| Traditionelle Sozialer | −2,2 bis −2,5 | −1,2 bis −1,6 / −0,8 bis −0,9 / −0,05 | −1,0 bis −1,1 | −1,1 bis −1,2 | −1,6 |
| Traditionelle Nationaler | −1,1 bis −1,3 | −0,8 bis −1,0 / −0,3 / −0,03 | −1,4 bis −1,5 | −0,9 | −1,4 bis −1,5 |
| Traditionelle Mitte | −1,4 bis −1,7 | −1,0 bis −1,4 / −0,3 / −0,03 | −1,3 bis −1,4 | −0,6 bis −0,8 | −0,9 |
| Peripherie Mitte | −1,4 bis −1,8 | −0,8 bis −1,2 / −0,3 / −0,3 | −2,4 bis −2,5 | −0,5 bis −0,7 | −0,5 |

Nation trägt −0,03 bis −0,04, Faktor dort 1. Den größten Teil trägt die Sicherheit, nicht die Wirtschaft. Ursache in den Daten aus 378, die rechten Flügel lagen bei Sicherheit über die ganze Spanne, ihre Pragmatischen links der eigenen Mitte (Nationaler Flügel +7,5, Sozialer −1, Mitte +2 bis +35, Likud +65).

b) 382 gebaut, Faktor je Achse wirkt auf das Gewicht der Achse im Nutzen wie die Wichtigkeit, nicht auf die Vorauswahl. Sicherheit 2,67, sonst 1.

c) Messung A1 (Zieltabelle). Der Likud gewinnt außerhalb der Traditionellen (Peripherie 33, Russischsprachige 23, Säkulares Zentrum 9 %), bei den Traditionellen nicht (48,3 %). Sozialer Flügel Likud 29, Shas 35, Union 16 % (H 21 / 50 / 6), Nationaler Flügel Likud 66 %, Mitte der Peripherie Likud 11, Blau-Weiß 52, Kulanu 30 %. test_richtung rot, Mitte der Traditionellen (Kulanu 12 / 57 / 68 %), die geerbte Richtung bei Religion und Nation passt nicht mehr zur Achse, die die Mitte trennt. 384 (Mitte ohne Richtung, Frage FCZ) macht den Test grün.

Traditionelle je Lage (punkte_probe.py, Schnitte wie IDI 1/2019, 8 Läufe, Likud / Blau-Weiß / Arbeitspartei).

| Lage | A1 | A2 (mit 383) | G1 |
| --- | --- | --- | --- |
| rechts | 72 / 4 / 0 | 69 / 0 / 0 | 74 / 3 / 0 |
| Mitte-rechts | 33 / 25 / 2 | 57 / 6 / 0 | 32 / 16 / 1 |
| Mitte | 23 / 47 / 11 | 38 / 9 / 0 | 24 / 43 / 9 |
| Mitte-links | 11 / 44 / 33 | 18 / 22 / 2 | 12 / 41 / 29 |
| links | 3 / 30 / 63 | 6 / 16 / 65 | 4 / 28 / 62 |

383 als Vorschlag (Frage FCY) gemessen. Die rechten Flügel über der Mitte bringen den Likud in den Rahmen, mit Sicherheit 2,67 schießt der rechte Block aber über (61 statt 56), Blau-Weiß verliert die Traditionellen fast ganz (6 bis 7 %), Haredim fallen auf 12, die Eichung braucht Ausgangswerte bis −14 (Yachad, Otzma −11).

## Nachtrag 1, Punkt 2 Neuheitsbonus an den Ankern (385)

| Wert | Gantz erste Umfrage (12 bis 15) | Gantz Höchstwert allein (19 bis 24) | erfundene erste Umfrage 90 % | Likud 2019a bis 2022 | unter 12 |
| --- | --- | --- | --- | --- | --- |
| 1,0 Standard | 7 | 11 | 5 | 34 / 31 / 32 / 33 / 32 | 1 von 72 |
| 1,6 | 10 | 13 | 5 | 32 / 29,5 / 28,5 / 30 / 30 | 1 von 36 |
| 2,0 | 11,5 | 27 | 8 | 32 / 29 / 27 / 27 / 27 | 0 von 36 |
| **2,3** | **13** | **24** | 10 | 29 / 28 / 27 / 28 / 26 | 2 von 36 |
| 2,67 | 15,5 | 25 | 11 | 27 / 26 / 25,4 / 26,8 / 26,3 | 3 von 36 |

2,3 trifft beide Anker der Partei Gantz in der Mitte. Erfundene Parteien starten bei jedem Wert im Anker, gefährlich war ihr Wachsen danach. Kritik dazu. Der Bonus und der Likud ziehen gegeneinander, mit 1,6 läge der Likud fast im Rahmen, Gantz aber deutlich unter dem Anker. Der Höchstwert der Partei Gantz streut stark (90 % bei 38 bis 40), über 24 in gut der Hälfte der Läufe.

b) Abstürze mit 2,3 siehe Abschnitt 4.

## 5 Gesamtlauf

Zwei Fassungen, je eigene Eichung, 72 Läufe (Zieltabelle G1, G2). Bausteine 375 mit 364, Neuheitsbonus 2,3, 378, 382 Sicherheit 2,67, 353, 381 ohne Otzma, 384, Religion Gantz unverändert, in G2 dazu 383.

Likud je Wahl G1 29 / 28 / 27 / 28 / 26 (Startwert 100 29 / 29 / 28 / 27 / 27), Band Likud 2020 verfehlt (27 gegen 36). G2 34 / 34 / 33,5 / 33,5 / 33. Zwei größte G1 52 / 48 / 47 gegen echt 70 / 65 / 69, G2 54 / 51,5 / 52. Blau-Weiß in beiden 21.

| Milieu, erste Wahl ab 2019 | G1 Likud / Blau-Weiß | G2 Likud / Blau-Weiß | Quelle |
| --- | --- | --- | --- |
| Traditionelle | 49,2 / 16 | 67,2 / 6,3 | 47 bis 55 / 22 bis 39 % |
| Säkulares Zentrum | 9,1 / 45,9 | 5,4 / 49,5 | Tel Aviv Likud 19, Blau-Weiß 46 % |
| Säkulare Peripherie | 39,6 / 28,6 | 26,3 / 19,5 | |
| Russischsprachige | 26,1 / 25,7 | 30,4 / 18,3 | April 2019 Likud 26,7, Blau-Weiß 15,1 % |

Kulanu an der ersten Wahl ab 2019 allein Mitte 7 / 6 (echt 4). Otzma ohne Sitz 2019a in G1 16 und 10 von 36, G2 30 und 27 (Grenze 9). Wahlen vor Mitte 2018 bei Block ab 61 G1 11 von 32, G2 17 und 9 von 31 und 30.

## 6 Standard

Nichts in den Standard. Keine Fassung hält beide Teile des Zielrahmens. G1 ist der beste Stand mit grünem test_richtung, dort fehlen dem Likud 1 bis 3 Sitze und Blau-Weiß 9. G2 hält den Likud, verliert aber Blau-Weiß bei den Traditionellen, hat 11 Abstürze, Absurdes und Otzma verfehlt, test_richtung rot (Gleichstand, Frage FDB). Lücke Blau-Weiß (Problemliste 169) bleibt in beiden.

## Fragen

```
FCX Altersregel der Bindung für alte Parteien. Vorschlag, Doc-Text ergänzen „gilt für Parteien mit höchstens zwei Knessetwahlen vor 2015, ältere starten voll“, Code bleibt.
FCY 383 rechte Flügel bei Sicherheit über der Mitte. Messung G2, Likud im Rahmen, rechter Block und Blau-Weiß bei den Traditionellen verfehlt. Vorschlag, 383 als Datenkorrektur nach deiner Regel annehmen und den Faktor bei Sicherheit dazu neu prüfen (mit 383 zieht 2,67 die rechten Flügel zu stark zum Likud), Messreihe Sicherheit 1,0 / 1,6 / 2,0 mit 383.
FCZ 384 Mitte ohne Richtung. Macht test_richtung mit 382 grün, ändert aber, welche Zelle geprüft wird. Vorschlag ja.
FDA Otzma bei der Altersregel. Vorschlag, die Wahlgeschichte der Strömung zählt nur bei Fortsetzung unter neuem Namen ohne die alte Partei daneben (Otzma voll), Abspaltungen einer Person zählen neu (Yachad 0, Hatnua 1).
FDB test_richtung bei Gleichstand. Stehen zwei Parteien in der Richtung genau gleich (mit 383 Traditionelle Radikale Rechte, Jüdisches Heim und Yachad je +50), wählt der Test dieselbe Partei als äußerste und gemäßigtste, die Prüfung kann nie grün werden. Vorschlag, bei Gleichstand wird die gemäßigtste unter den übrigen Parteien gesucht. Ohne dein Ja bleibt der Test unverändert.
```

## Abschluss

Commits auf fable 1d004b2 (380), 381, 382 und 383, 384, 385 mit Problemliste v55 und diesem Bericht (letzter Commit siehe Git). Feste Tests einmal am Ende auf G1 (s556, alle Schalter des Gesamtlaufs, Neuheitsbonus 2,3). 11 von 12 grün, test_richtung grün. Rot test_spiel_2015, die häufigste erste Regierung 2015 ist eine Einheitsregierung Likud mit Zionistischer Union und Kulanu (8 von 20), die echte Koalition Likud, Kulanu, Jüdisches Heim, Shas, UTJ kommt 7 mal, Likud mit ZU und Yisrael Beiteinu 4 mal. Die Startwahl selbst trifft (Likud 30 bis 31, ZU 23 bis 25). Ursache noch nicht zerlegt, Problemliste 171. Der Standard ist davon nicht berührt, er ist unverändert und war zuletzt 12 von 12 grün (s547).
