# Bericht v37 (13. Dezember 2026, Folgeauftrag zu Bericht v36, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v417 (v392 mit 295, 296, 297, 299, 301), Stand c3d379a |
| Jetzt | Standard v422 (v417 mit 300, 302 im Doc, 303), feste Tests grün (12), 8 und 11 außerhalb des Bands, Dauer 1772 und 1750 s |
| Hinter Schaltern | KT_AN=nv_vergleich (FAN 1), reg_chance (R3, FAN 2), yaalon_chance (FAM 3, ohne Wirkung), kleine_ministerien, klein_relativ (B, aus) |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 304, Fragen ab FAO, Problemliste ab 84 |

## Schritt 1, FAM 4 und FAM 1

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FAM 4 | 300 in den Standard | KT_AUS=empoerung_richtung, doc_aenderungen 300 nachgetragen, feste Tests grün (12) |
| FAM 1 | Gantz nicht über den Ärger, Doc-Zeile nur Bennett 2021, Faktor 1 | doc_aenderungen 302, Problemliste 75 und 76 geschlossen |

## Schritt 4 vorgezogen (Diagnose ohne Rechenlauf), FAM 2 warum UTJ das Kulturbudget will (uebergabe/diag/utj_kultur.py, Stand 2015, mit kleinen Ministerien)

| Partei | Kultur und Sport | woher | Wissenschaft | Landwirtschaft | Tourismus | Aliyah |
| --- | --- | --- | --- | --- | --- | --- |
| UTJ | 0,60 | Kultur- und Sportbudget (Haltung mehr, Gewicht 0,6), Verteilung der Kulturförderung 0 | 0,60 | 0,60 | 0,60 | 0,60 |
| Likud | 1,08 | Verteilung der Kulturförderung | 0 | 0 | 0 | 0 |
| Jüdisches Heim | 0,88 | Verteilung der Kulturförderung | 0 | 0 | 0 | 0 |
| Kulanu | 1,98 | Verteilung 1,08, Budget 0,90 | 0,90 | 0,90 | 0,90 | 0,90 |
| Shas | 1,77 | Budget 0,90, Verteilung 0,88 | 0,90 | 0,90 | 0,90 | 0,90 |

Befund. Kein Fehler in Daten oder Code. Die Verteilung der Kulturförderung (B3 e) ist für UTJ wie im Entwurf 0. Der Wert kommt aus dem Kultur- und Sportbudget, einem der neuen Budgets mit Betrag auf der Achse Wirtschaft (B3, Start 35 wie die übrigen Budgets für Leistungen). Jede Partei links auf der Wirtschaft will mehr von jedem Budget, UTJ deshalb alle kleinen Budgets gleich stark (je 0,6), nicht Kultur im Besonderen. Probe, das Kulturbudget nur für Parteien mit Säkularem Zentrum, Säkularer Peripherie oder Traditionellen als Zielmilieu zählen lassen. Die Verteilung 2015 mit B und FX bleibt in Lauf 0 genau gleich (Kultur beim Jüdischen Heim, UTJ Landwirtschaft und Wissenschaft, Justiz beim Likud), die Probe ist deshalb wieder entfernt. Kultur bei UTJ gab es nur mit 298, das verworfen ist. B bleibt aus, Problemliste 78 bleibt als Befund. Eigentliche Ursache in B, UTJ nimmt nach Gesundheit zwei kleine Ressorts für seinen Anspruch, echt verzichtete UTJ auf Minister (Litzman als Vizeminister).

## Schritt 6 vorgezogen, UTJ, Größe des Milieus (uebergabe/diag/utj_wachstum.py, Lauf 0, gegen Quellen)

| Jahr | Spiel, Ultraorthodoxe wahlberechtigt | Spiel, Anteil (Basis 5,88 Mio. 2015, Register mit Ausland) | Quelle |
| --- | --- | --- | --- |
| 2015 | 514.070 | 8,74 % | IDI Statistical Report 2016, Ende 2015 etwa 950.000 Ultraorthodoxe (11 % der Bevölkerung). Mit dem Erwachsenenanteil des Docs (45 %) etwa 428.000, bei 5,3 Mio. Wahlberechtigten im Land (Zentralbüro für Statistik) etwa 8,1 % |
| 2019 | 585.816 | 9,21 % | keine direkte Zahl gefunden |
| 2022 | 639.898 | 9,53 % | Zentralbüro für Statistik zur Wahl 2022, 11 % der Wahlberechtigten im Land (6,2 Mio., also etwa 680.000) |
| 2026 | etwa 710.000 (Fortschreibung) | | Zentralbüro für Statistik zur Wahl 2026, 10,5 % der 6,5 Mio. Wahlberechtigten im Land, etwa 684.000 |

Befund. Die Daten sind nicht falsch. In absoluten Zahlen liegt das Spiel 2015 etwas über der Schätzung aus Bevölkerung und Erwachsenenanteil, 2022 etwas unter der gerundeten Zahl des Zentralbüros, 2026 etwas darüber. Die Anteile im Spiel sind kleiner als die des Zentralbüros, weil das Spiel auf das Register mit den im Ausland Lebenden hochrechnet (etwa 10 % mehr), nicht weil Ultraorthodoxe fehlen. Keine Berichtigung. UTJ bleibt bei 6 Sitzen, weil es im Milieu nur etwa die Hälfte holt und Shas den Rest (2021 kippt es im Lauf 0 auf 40 zu 38 %), Problemliste 70 bleibt als Befund.

## Schritt 7 vorgezogen, Punkte 7 und 8 (tests/verlauf/auswertung.py)

Punkt 7. Die Auswertung liest den Ordner aus VERLAUF_ORDNER (Standard /tmp/verlauf), auch dauer.txt, wie lauf.py. Dateien mit utf-8 geöffnet (Windows), sonst unverändert. Aufruf für einen fremden Ordner `VERLAUF_ORDNER=Ordner python3 tests/verlauf/auswertung.py`.

Punkt 8. Am Ende der Auswertung zählt eine Prüfung je Fall die Läufe und gibt Lauf und Datum aus. Kein fester Test.

| Fall | wie gezählt | Quelle |
| --- | --- | --- |
| arabische Liste als Partner von Likud, JH, Bennett oder YB | jede neue Regierung (regierung_bw), Partnerfraktion VL oder mit Hadash, Balad oder Ta'al, dazu eine Partnerfraktion mit Likud, JH, Jüdischem Heim, Bennett, YB oder Yisrael Beiteinu im Namen. Ra'am allein zählt nicht, mit Likud und Bennett ist es erlaubt | Problemliste 72 und 77, Folgeauftrag zu v35 Punkt 1 c, Bericht v36 Schritt 2 |
| Tkuma, Religiöser Zionismus oder Otzma als Tolerierer einer Regierung mit arabischer Liste | Tolerierer mit Tkuma, Otzma oder Religiösem Zionismus im Namen, Partner mit arabischer Liste (hier mit Ra'am) | Folgeauftrag zu v35 Punkt 1 c, Problemliste 80 (v421) |
| Partei Netanyahu mit Hadash oder Balad in einer Regierung | Partner oder Tolerierer mit Partei Netanyahu und mit Hadash, Balad oder VL | Bericht v36 Schritt 4 (v414) |
| keine Regierung aus der Wahl 2015 | erste Regierungsbildung 2015 endet mit „keine, Neuwahl“ | Bericht v34 (in 6 von 36 Läufen keine Regierung 2015, echt nie), Bericht v36 Schritt 3 (v407) |
| Likud unter 10 Sitzen bei einer Wahl vor 2019 | Sitze der Liste mit Likud bei jeder Knessetwahl vor 2019 | Folgeauftrag zu v36 Punkt 8, Likud-Einbruch Bericht v34 |

Probe an alten Messungen. v404 Lauf 21 (2024) im ersten Fall, v418 Lauf 1 (März 2020), v414 Lauf 3 im dritten (2025), v421 Lauf 15 im ersten und zweiten, Lauf 23 im ersten, v407 sechs Läufe ohne Regierung 2015 (6, 12, 26, 28, 29, 30), wie in den Berichten. Neu gefunden im Standard v417, Läufe 17 und 26 ohne Regierung aus der Wahl 2015. Likud unter 10 vor 2019 in keiner Messung (kleinster Wert v402 19, v417 23).

## Schritt 2, FAM 6 (303, Kosten der Minderheit halb für gedeckte Sitze)

Berichtigung meiner Zerlegung im Bericht v36. Im Fall Lauf 1 (v418) zählen die Kosten der Minderheit gar nicht. In der Nachverhandlung rechnet der Kopf seine Summe für die neue Mehrheit ohne Tolerierer (dort fehlt kein Sitz) und nimmt die Option, sobald sie über 0 liegt (kern/koalition.py, nachverhandlung, own >= 0). Mit dem Weiterregieren als Minderheit vergleicht er nicht. Die +21,1 sind seine ganze Summe als Regierungschef (Amt, Ressorts), nicht ein Gewinn gegenüber der Minderheit. 303 wirkt deshalb nur in der Sondierung (Optionen mit Tolerierern) und erreicht diesen Fall nicht direkt. Gebaut wie entschieden (KT_AUS=minderheit_halb, doc_aenderungen 303), dazu als Vorschlag FAN 1 hinter KT_AN=nv_vergleich, die Minderheit vergleicht in der Nachverhandlung die neue Mehrheit mit ihrer Summe als Minderheit mit Tolerierer (mit den Kosten nach 303).

| Messung | Fassung | außerhalb des Bands | arabische Liste mit Likud, JH, Bennett, YB | keine Regierung 2015 | Regierungen mit Tolerierer | Wochen in Minderheit (Summe) | Wahlen | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v417 | Standard (Startwerte 0 bis 35) | 11 | 0 | 2 (17, 26) | 62 | 1623 | 7,19 | 1333 s, 71,9 s |
| v422 | mit 303 | 8 | 1 (Lauf 16, April 2020, Sa'ar mit Kulanu und YB, Gantz, Yesh Atid, Vereinte Liste, Likud toleriert) | 2 (17, 26) | 55 | 1541 | 7,03 | 1772 s, 93,8 s |
| v418 | Standard (Startwerte 100 bis 135) | 11 | 1 (Lauf 1) | 0 | 43 | 1153 | 7,61 | 1400 s, 75,8 s |
| v423 | mit 303 | 11 | 0 (Lauf 1 nimmt die Vereinte Liste nicht mehr auf) | 1 (16) | 48 | 1331 | 7,50 | 1750 s, 93,9 s |

Gegenproben. Lauf 1 aus v418 erfüllt, keine Regierung mehr mit der Vereinten Liste. Dafür entsteht in Lauf 16 der ersten Reihe derselbe Fall über die Nachverhandlung (Minderheit mit Yisrael Beiteinu als Teil des Kopfs, vom Likud toleriert), weil 303 diesen Weg nicht erreicht. Minderheitsregierungen über 72 Läufe 103 gegen 105, Wochen in Minderheit 2872 gegen 2776 (+3 %), nicht länger. Startwahl im Band, Regierung 2015 wie vorher (in v423 Lauf 16 einmal keine, in v418 keiner, in v422 wie v417 Läufe 17 und 26), feste Tests grün (12). Die Dauer steigt um etwa 18 s je Lauf (v423 gegen v418 ohne fremde Last), mehr Optionen mit Tolerierern in der Sondierung. FAN 1 läuft (v424, v425).

### Vorschlag FAN 1 gemessen (KT_AN=nv_vergleich, mit 303)

| Messung | Startwerte | außerhalb des Bands | arabische Liste mit Likud, JH, Bennett, YB | keine Regierung 2015 | Regierungen mit Tolerierer | Wochen in Minderheit | Wahlen | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v424 | 0 bis 35 | 8 | 0 (Lauf 16 aus v422 nicht mehr) | 2 (17, 26) | 48 | 1383 | 6,92 | 1626 s, 88,8 s |
| v425 | 100 bis 135 | 11 | 0 | 1 (16) | 47 | 1368 | 7,64 | 1704 s, 91,0 s |

Zusammen 72 Läufe mit 303 und FAN 1. Keine arabische Liste mit Likud, JH, Bennett oder YB (Standard v417 und v418 zusammen 1, nur 303 zusammen 1), 19 außerhalb des Bands (Standard 22), Wochen in Minderheit 2751 gegen 2776 im Standard, Startwahl im Band. FAN 1 bleibt hinter dem Schalter, bis du entscheidest (Frage FAN 1).

## Schritt 5, FAM 3 Chance der Partei Ya'alon mit dem führenden Herausforderer (KT_AN=yaalon_chance, v426 gegen v422, beide mit 303)

v426 ist in allen 36 Läufen gleich wie v422 (8 außerhalb des Bands, gleiche Listen, gleiche Wahlen). Die Partei Ya'alon entsteht nur in 6 von 36 Läufen, meist erst nach 2019, und geht dort allein oder mit Yisrael Beiteinu, Kulanu oder der Partei Regev. Ein Bündnis Gantz, Yesh Atid und Ya'alon kommt nie zustande. Die zwei größten Listen haben 2019 weiter 49 bis 59 Sitze (echt 65 bis 70), die Liste mit Gantz 18,6 % der Stimmen. Dauer 1745 s, 95,7 s je Lauf (wie v422). Die Messung bringt nichts, Problemliste 79 bleibt als Befund, der Schalter bleibt aus.

## Schritt 3, FAM 5 R3 nach FAM 6 (Netz, nur im Wahlkampf, 0,2, mit 303, KT_AN=reg_chance)

| Messung | Startwerte | außerhalb des Bands | arabische Liste mit Likud, JH, Bennett, YB | Ra'am allein (Wahl 2 bis 5) | Ra'am in Regierung | Rotation | Dauer, je Lauf, längster |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v422 | 0 bis 35, ohne R3 | 8 | 1 Lauf | 3, 5, 6, 4 | 0 | 6 | 1772 s, 93,8 s, 149 s |
| v427 | 0 bis 35, mit R3 | 8 | 2 Läufe (15 Februar 2022, 26 März 2020 und November 2021, jeweils Likud mit Gantz und der Vereinten Liste) | 3, 3, 3, 3 | 1 (Dezember 2023, Gantz, Yesh Atid, Kulanu, Ra'am, Awoda, Meretz) | 9 | 2397 s, 127,9 s, 213 s |
| v423 | 100 bis 135, ohne R3 | 11 | 0 | | 0 | 7 | 1750 s, 93,9 s, 153 s |
| v428 | 100 bis 135, mit R3 | 8 | 1 Lauf (25, Dezember 2023 und Januar 2024) | 5, 6, 7, 4 | 0 | 3 (NEIN) | 2358 s, 125,9 s, 264 s |

Stufen je Paar mit R3 (Lauf 2, Februar 2021, anderer Verlauf als ohne R3). Die Vereinte Liste sagt zu allen nichts. Likud, Kulanu, JH, Shas, UTJ, Awoda, Gantz und Yesh Atid, Meretz sagen zu ihr koalieren, Bennett und Yisrael Beiteinu mit Ya'alon nichts. Ra'am getrennt sagt zu allen koalieren, Likud, Kulanu, JH, Shas, UTJ, Gantz und Yesh Atid, Meretz zu Ra'am koalieren, Bennett, Awoda und Yisrael Beiteinu mit Ya'alon nichts. Damit fallen in diesem Stand die Gegenproben Lieberman mit Ra'am und Bennett mit Ra'am.

Befund. R3 senkt außerhalb des Bands auf 8 und 8 (zusammen 16 gegen 19), bringt aber die Regierungen Likud mit der Vereinten Liste zurück (3 Läufe in 72), die Rotation fällt bei den zweiten Startwerten unter ihren Bereich, und die Dauer liegt mit etwa 2380 s über der Grenze von etwa 1900 s. R3 kommt nicht in den Standard, Frage FAN 2 mit den Zahlen. Weil die zurückkehrenden Fälle wieder über die Nachverhandlung kommen, läuft zusätzlich R3 mit FAN 1 (v429, v430).

### R3 mit FAN 1 (KT_AN=reg_chance,nv_vergleich, mit 303)

| Messung | Startwerte | außerhalb des Bands | arabische Liste mit Likud, JH, Bennett, YB | keine Regierung 2015 | Rotation | Dauer, je Lauf, längster |
| --- | --- | --- | --- | --- | --- | --- |
| v429 | 0 bis 35 | 8 | 1 Lauf (26, März 2020 und November 2021, Likud mit Gantz und Yesh Atid als Minderheit, Zionistische Union toleriert, dann die Vereinte Liste) | 1 (6) | 9 | 2345 s, 126,2 s, 219 s |
| v430 | 100 bis 135 | 8 | 0 | 0 | 3 (NEIN) | 2185 s, 118,1 s, 281 s |

Befund. FAN 1 nimmt R3 einen der drei Fälle, Lauf 26 bleibt, weil die Mehrheit mit der Vereinten Liste für den Kopf dort auch gegen die Minderheit mit Tolerierer besser ist. Die Dauer bleibt mit 2185 bis 2345 s über der Grenze. An FAN 2 ändert das nichts.

## Schritt 8, Abschlussmessung des Standards (v422 und v423)

Standard v422 ist v417 mit 300, 302 (nur Doc) und 303. Gemessen auf dem Stand s417, danach kam nur noch Code hinter ausgeschalteten Schaltern dazu (FAN 1 nv_vergleich, FAM 3 yaalon_chance) und die Auswertung, das Spiel ist gleich. Die Prüfung auf Absurdes lief über die fertigen Läufe (VERLAUF_ORDNER).

| Messung | Startwerte | außerhalb des Bands | Startwahl | Wahlen | Dauer, je Lauf, längster |
| --- | --- | --- | --- | --- | --- |
| v422 | 0 bis 35 | 8 | im Band | 7,03 | 1772 s, 93,8 s, 149 s (während der Messung liefen Diagnosen mit, Uhr zu hoch) |
| v423 | 100 bis 135 | 11 | im Band | 7,50 | 1750 s, 93,9 s, 153 s (ohne fremde Last) |

Prüfung auf Absurdes, 72 Läufe.

| Fall | v422 | v423 |
| --- | --- | --- |
| arabische Liste als Partner von Likud, JH, Bennett oder YB | Lauf 16 (April 2020, über die Nachverhandlung einer Minderheit, FAN 1 behebt es) | 0 |
| Tkuma, Religiöser Zionismus oder Otzma als Tolerierer einer Regierung mit arabischer Liste | 0 | 0 |
| Partei Netanyahu mit Hadash oder Balad | 0 | 0 |
| keine Regierung aus der Wahl 2015 | Läufe 17, 26 | Lauf 16 |
| Likud unter 10 Sitzen bei einer Wahl vor 2019 | 0 | 0 |

Werte außerhalb des Bands (echt, Mitte v422 und v423, Ursache in einem Satz).

| Wert | echt | Mitte v422, v423 | Ursache |
| --- | --- | --- | --- |
| arabisch 2019a | 10 | 14,0 und 14,0 | die arabische Beteiligung fällt im Spiel nicht wie echt auf 49 %, weil der Verdruss erst mit dem Ereignis Listen kommt und die Vereinte Liste meist zusammenbleibt (Bericht v36 Schritt 7) |
| arabisch 2019b | 13 | 16,0 und 15,0 | echt kehrte die wiedervereinte Liste nach dem Einbruch auf 13 zurück, im Spiel gibt es den Einbruch nicht, die Liste bleibt darüber |
| arabisch 2021 | 10 | 15,0 und 14,5 | Ra'am tritt nur in 3 bis 6 von 36 Läufen allein an, sonst bleibt die Vereinte Liste mit 14 bis 15 Sitzen zusammen (echt Ra'am 4, Gemeinsame Liste 6) |
| arabisch 2022 | 10 | 15,0 und 15,0 | wie 2021 |
| arabisch 2026 | 19 | 15,0 und 14,5 | in dieser Runde nicht zerlegt, im Spiel bleiben die arabischen Sitze ab 2019 fast gleich (Mitte 14 bis 16), der echte Anstieg 2026 fehlt |
| Likud 2019a, 2019b, 2020 | 35, 32, 36 | 25,0 bis 20,0 | die Bündelung auf zwei große Listen fehlt (Problemliste 79), der Likud verliert an Abspaltungen und neue Parteien |
| Likud 2021, 2022 (v423) | 30, 32 | 23,0 und 21,5 | wie 2019 bis 2020, dazu Läufe mit Abspaltungen vom Likud |
| rechts 2022 (v423) | 64 | 55,0 | in dieser Runde nicht zerlegt, nur bei den zweiten Startwerten außerhalb |
| Wahlen 2019 bis 2022 (v423) | 5 | 12 Läufe mit nur einer Wahl | in dieser Runde nicht zerlegt, bei den ersten Startwerten im Band |
| Block 60, zweite Wahl 2015 (beide) | keine | 2 von 4 und 3 von 5 Läufen | beobachtet in der Auswertung, liegt der Block bei 60, folgt öfter eine zweite Wahl 2015, darunter die Fälle ohne Regierung aus der Wahl 2015, Ursache in der Bildung nicht zerlegt |
| Mittepartei über 30 Sitze 2019 bis 2020 | Blau-Weiß 35 | 2 und 1 Läufe von 36 | die Liste mit Gantz kommt nur auf etwa 18,6 % der Stimmen, das Bündnis aus drei Listen entsteht nicht (FAL, Problemliste 79) |

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FAN 1 | Soll eine Minderheitsregierung in der Nachverhandlung die neue Mehrheit mit dem Weiterregieren als Minderheit vergleichen? | Heute nimmt der Regierungschef einer Minderheit jede Mehrheit, deren Summe über 0 liegt. So holt eine Regierung mit Yisrael Beiteinu, die der Likud toleriert, die Vereinte Liste herein (v418 Lauf 1, v422 Lauf 16). 303 erreicht diesen Weg nicht. Mit dem Vergleich (seine Summe als Minderheit mit Tolerierer, Kosten nach 303) nimmt er die Mehrheit nur, wenn er damit besser fährt | ja, in den Standard. v424 und v425, keine arabische Liste mit Likud, JH, Bennett oder YB in 72 Läufen, 19 außerhalb des Bands (Standard 22), Minderheiten nicht länger, Dauer wie mit 303. Das Doc (Computer sucht eine Mehrheit, sobald es eine gibt) bekäme den Zusatz „wenn sie für ihn besser ist als die Minderheit mit Tolerierer“ |
| FAN 2 | R3 kommt wegen Dauer und absurder Fälle nicht in den Standard. Soll es aus der Eichung heraus? | R3 lässt pragmatische Wähler die Chance zu regieren belohnen, die Sondierung dafür kostet etwa 32 s je Lauf (2380 s statt etwa 1760 s). Mit R3 kommen Regierungen Likud mit der Vereinten Liste über die Nachverhandlung zurück, die Rotation fällt bei den zweiten Startwerten | ja, R3 bleibt hinter dem Schalter und geht als Befund in den Großlauf nicht ein. Mit FAN 1 (v429, v430) bleibt ein Fall (Lauf 26) und die Dauer über 2185 s |

## Abschluss

| Punkt | Stand |
| --- | --- |
| 1 FAM 4, FAM 1 | 300 Standard, 302 Doc-Zeile, Problemliste 75 und 76 geschlossen |
| 2 FAM 6 | 303 Standard, Gegenprobe Lauf 1 erfüllt, Minderheiten nicht länger, gleicher Fall über die Nachverhandlung in einem anderen Lauf, FAN 1 behebt ihn (Frage) |
| 3 FAM 5 | R3 gemessen, absurde Fälle und Dauer über der Grenze, nicht im Standard (Frage FAN 2) |
| 4 FAM 2 | kein Fehler, B bleibt aus, Problemliste 78 Befund |
| 5 FAM 3 | ohne Wirkung, Problemliste 79 Befund |
| 6 UTJ | Größe des Milieus nicht falsch, keine Berichtigung |
| 7 Punkte 7 und 8 | Auswertung mit VERLAUF_ORDNER, Prüfung auf Absurdes mit 5 Fällen |
| 8 Abschluss | v422 und v423, Tabelle der Werte außerhalb des Bands oben |
