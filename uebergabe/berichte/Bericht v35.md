# Bericht v35 (12. Dezember 2026, Folgeauftrag zu Bericht v34, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v374, Stand 78a790c, Messungen bis v388 in Bericht v34 |
| Jetzt | Standard v392 (dazu 285 bis 289 und R1 291) plus Berichtigung 295 (nur feste Tests und Lauf 13 geprüft), feste Tests grün, 11 außerhalb des Bands, Dauer 1390 s (75,2 s je Lauf, 8,25 Wahlen). B mit erstem Wunsch (290), R3 (293), R5 (294), R4 a (fluegel_gewicht), FAH (ki_einstaat) hinter Schaltern |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 296, Fragen ab FAM, Problemliste ab 74 |
| Messschalter für den alten Stand | KT_AUS=kopf_fordert (FAA), anliegen_beitritt (FJ), tribun_kand (FV), krieg_kommunal (FY), KT_AN=bw_linie (R1), dazu aus v34 KT_SITZ_AUFGABE=0.2 und KT_AUS=sitz_austritt |
| Vorschläge hinter Schaltern | KT_AN=kleine_ministerien,klein_relativ (B mit FX, erster Wunsch gilt dann von selbst), reg_chance (R3, Stärke KT_REG_BETA, Standard 0,2), chance_liste (R5, braucht reg_chance), anliegen_schwach und anliegen_chef (FJ) |

## Schritt 1, Entscheidungen 1 bis 4 und 8

| Nr | Entscheidung | Umsetzung | doc_aenderungen |
| --- | --- | --- | --- |
| FAA | Kopf verlangt Plätze | Standard, KT_AUS=kopf_fordert | 285 |
| FJ | Beitritt ohne Anliegen mit vollem Wert (Levy 22,5) | Standard, KT_AUS=anliegen_beitritt, schwache Fassung KT_AN=anliegen_schwach | 286 |
| FV | Volkstribun als Kandidat anderthalbfach | Standard, KT_AUS=tribun_kand | 287 |
| FY | Krieg verschiebt die Kommunalwahl in den nächsten 6 Monaten um 4 Monate | Standard, KT_AUS=krieg_kommunal. Für die Knessetwahl gibt es keinen Auslöser (geprüft) | 288 |
| FF | Levin und Hotovely prinzipientreu | Startdaten | 289 |

Feste Tests auf s389 grün (12). v389 brach in 7 von 36 Läufen ab, ein durch den Krieg verschobener Kommunaltermin auf den 29. Februar 2024 ergab fünf Jahre später kein gültiges Datum. Berichtigt (Folgetermin dann am 28.), Messung neu als v389b, danach v390 (Startwerte 100 bis 135). In den 29 vollständigen Läufen von v389 trat Levy nie aus, FY verschob die Kommunalwahl in den abgebrochenen Läufen.

### Messung v389b (Standard mit 285 bis 289, Startwerte 0 bis 35) gegen v374

| Wert | v374 | v389b |
| --- | --- | --- |
| nicht im Band | 10 | 11 |
| Likud 10 % 2019a / 2020 / 2022 / 2026 | 12,5 / 9,0 / 7,2 / 3,8 | 13,5 / 10,8 / 11,5 / 2,1 |
| Likud Mitte 2019a / 2022 / 2026 | 26 / 21 / 19 | 25,5 / 23 / 17,5 |
| Wahlen je Lauf (echt 7) | 7,1 | 8,3 |
| Rotation | 7 | 9 |
| Startleute des Likud weg je Lauf, vor 2019 | 5,0, 29 | 5,6, 24 |
| Kommunalwahl im Krieg verschoben (FY) | | 7 Läufe, Krieg Mai bis Oktober 2023, Wahl vom 30. Oktober 2023 auf den 29. Februar 2024 |
| Traditionelle für die Liste mit Otzma 2021 / 2022 | 3,0 / 3,5 % | 3,6 / 3,3 % |
| Vereinte Liste bricht | 2 Läufe | 4 Läufe |
| Dauer, je Lauf, je Wahl | 1387 s, 74,2 s, 10,5 s | 1682 s, 82,4 s, 9,9 s |

Gegenprobe v390 (Startwerte 100 bis 135) gegen v380 (Stand v374). 12 außerhalb des Bands wie v380, Wahlen je Lauf 7,72 wie v380 (7,72), Regierungsbildung ohne Ergebnis 3,8 je Lauf (v380 4,0). Die zusätzlichen Wahlen in v389b sind also Streuung der Startwerte. Levy tritt in 72 Läufen nie vor einer Wahl aus. FF wirkt, Hotovely geht in 10 Läufen (v374 22, v380 25), Levin in 5 bis 7 (vorher 9). Kommunalwahl im Krieg verschoben in 8 Läufen. Dauer 1434 s, 78,1 s je Lauf, 10,1 s je Wahl.

Befund. Kein Absurdes durch die fünf Entscheidungen, sie bleiben im Standard. Die Dauer folgt der Zahl der Wahlen, je Wahl gleich. Der Likud-Einbruch durch die Partei Regev bleibt, solange B aus ist.

### FJ Spur Levy (Lauf 1, YB tritt am 25. April 2016 bei, Stand s389)

| Datum | Groll Levys gegen Yisrael Beiteinu |
| --- | --- |
| 2. Mai 2016 | 20,0 (Regel greift, Eintrag im anliegen_log) |
| danach je Woche | −2,5 |
| 27. Juni 2016 | 0 |

Befund. Die stärkere Fassung gibt Levy einmal 20 bis 22,5, der Groll gegen die eigene Partei baut sich in 8 Wochen ab. Austritt erst ab 60. Levy geht deshalb 2016 und 2017 in keinem Lauf (v389 29 vollständige Läufe, sie bleibt oder geht erst nach einer Wahl). Die Gegenprobe aus Entscheidung 2 ist nicht erfüllt. Ohne Absurdes bleibt die Regel im Standard. Geprüft auch der zweite Teil einer Entscheidung gegen die Kernachse, +15 gegen den eigenen Chef (KT_AN=anliegen_chef), bei Levy 15 mal 0,5 mal 0,5 = 3,75, baut sich langsam ab, reicht ebenso nicht. Frage FAF.

## Schritt 2, Reihenfolge der Verteilung (290), B mit FX

Gebaut (erster Wunsch, gilt nur mit den kleinen Ministerien, Schalter KT_AUS=erster_wunsch). test_regierung_2015 mit B und FX grün (100 von 100 Likud, Kulanu, JH, Shas, UTJ). Probe 2015 mit 6 Würfen ohne jeden Unterschied zur Verteilung ohne die Regel, die ersten Wünsche (Kulanu Finanzen, JH Bildung, Shas Wirtschaft, UTJ Gesundheit) bekamen die Partner schon vorher.

Messung v391 (B, FX, erster Wunsch, Startwerte 0 bis 35) gegen v389b (Standard)

| Wert | v389b | v391 |
| --- | --- | --- |
| nicht im Band | 11 | 9 |
| Likud 10 % 2019a / 2020 / 2022 / 2026 | 13,5 / 10,8 / 11,5 / 2,1 | 21,5 / 21,0 / 19,5 / 8,4 |
| Likud Mitte 2019a / 2022 / 2026 | 25,5 / 23 / 17,5 | 31 / 30 / 24 |
| Regev tritt vor 2019 aus | | 1 |
| Regierung 2015 gebildet | 36 | 34 (Lauf 28 und 30 Neuwahl im Oktober 2015) |
| Wahlen 2019 bis 2022 (echt 5) | im Band | nicht im Band, Median 3 |
| Wahlen je Lauf | 8,3 | 7,5 |
| Wachstum, Defizit, Schuld 2022 | | 1,90 / 2,52 / 66,9, AA |
| Dauer, je Lauf, je Wahl | 1682 s, 82,4 s, 9,9 s | 1437 s, 73,1 s, 9,7 s |

Verteilung 2015 in v391 (34 Regierungen) gegen echt

| Ressort | echt | v391 |
| --- | --- | --- |
| Verteidigung, Außen, Bau, Inneres | Likud | Likud 34, 34, 34, 32 |
| Justiz | Jüdisches Heim | Likud 32 |
| Kultur und Sport | Likud | JH 27, Likud 7 |
| Energie | Likud | JH 28 |
| Wissenschaft | Likud | UTJ 30 |
| Landwirtschaft | Jüdisches Heim | UTJ 27 |
| Tourismus | Likud | Kulanu 20 |
| Aliyah und Integration | Likud | Shas 16, Likud 12 |

Befund. Die Gegenproben sind zum Teil erfüllt (test_regierung_2015 grün, Regev bleibt, der Likud hält bis 2022 sein Band), zum Teil nicht (Regierung 2015 in 34 statt 36 Läufen, Verteilung je Partei weit weg von 2015). Die neue Regel ändert 2015 nichts, die Abweichung entsteht in der Runde nach Anspruch danach. Der Likud wählt mit dem größten offenen Anspruch zuerst und nimmt Justiz (Wert 5,1, beim Jüdischen Heim gleich 5,1, dort erst fünfter Wunsch). UTJ und das Jüdische Heim füllen ihren Anspruch mit kleinen Ressorts, deren Budget sie wollen. Nach Entscheidung 6 („stimmt das, kommt B in den Standard“) bleibt B deshalb aus. Frage FAG.

## Schritt 3, Block R

### R1, rote Linie ab Beziehungswert −60 gestrichen (291)

Gebaut, kern/vt/vtest.py rote_linie, alter Stand über KT_AN=bw_linie. Kosten bleiben. Messung v392 und v393 eingereiht, dazu je Lauf jede neue Regierung mit Tolerierern und allen Paaren unter −60 (Messgröße regierung_bw in tests/verlauf/lauf.py). Andere Stellen mit −60 gehören nicht zur Regierungsbildung und bleiben (Listen in block3.summe, Ratskoalitionen in kommunal.py), Frage FAD.

Bild (c), Lauf 2, Februar 2021, Sitze der letzten Umfrage, Sondierung mit Mehrheit und Minderheit (uebergabe/diag/sondierung_stufen.py). Kandidaten Gantz mit Yesh Atid 20, Likud 18, Vereinte Liste 13. Ra'am ist in diesem Lauf nicht getrennt, die Tabelle für Ra'am folgt aus einem Lauf mit Bruch (R5).

| Fraktion | Beziehungswert zur Vereinten Liste | Stufe aus Sicht der Fraktion | Stufe aus Sicht der Vereinten Liste |
| --- | --- | --- | --- |
| Likud | −100 | koalieren | nichts |
| Zionistische Union | 44 | koalieren | nichts |
| Shas | −28 | koalieren | nichts |
| Yisrael Beiteinu | −100 | koalieren | nichts |
| UTJ | −37 | nichts | nichts |
| Meretz | 68 | koalieren | nichts |
| Partei Bennett | −100 | koalieren | nichts |
| Gantz mit Yesh Atid | 17 | koalieren | nichts |
| Kulanu mit Yachad | −13 | koalieren | nichts |

Messung v392 (R1, Startwerte 0 bis 35, sonst Standard v389b). Feste Tests grün (12). 11 außerhalb des Bands wie v389b, Verlauf bis zu den ersten Abweichungen gleich. Wahlen je Lauf 8,25, Regierungsbildung ohne Ergebnis 4,2 je Lauf. Dauer 1390 s, 75,2 s je Lauf, 9,1 s je Wahl.

Regierungen mit einem Paar unter −60 (7 von 468 Regierungen, 3 Läufe)

| Lauf, Datum | Partner | Tolerierer | Paare unter −60 |
| --- | --- | --- | --- |
| 13, März 2021 | Gantz mit Yesh Atid, Likud, Vereinte Liste | Zionistische Union, YB | Likud und Vereinte Liste −100, YB und Vereinte Liste −100 |
| 13, Juli 2021 | Gantz mit Yesh Atid, Vereinte Liste | Zionistische Union, YB | YB und Vereinte Liste −100 |
| 7, Dezember 2023 | Sa'ar mit Kulanu und YB, Gantz mit Awoda und Yesh Atid, Vereinte Liste | Shas | Sa'ar-Liste und Vereinte Liste −100, Vereinte Liste und Shas −73 |
| 7, Dezember 2023 | Sa'ar mit Kulanu und YB, Vereinte Liste | Shas | wie oben |
| 27, November 2025 | Gantz, Yesh Atid mit Meretz, Kulanu mit Yachad, Vereinte Liste | Likud | Likud und Vereinte Liste −100 |
| 13, Juni und Juli 2026 | Likud (mit Awoda), Ra'am mit Ta'al | | Likud und Ra'am mit Ta'al −68 |

Gegenprobe v393 (Startwerte 100 bis 135). 12 außerhalb des Bands (v390 12), 2 von 433 Regierungen mit einem Paar unter −60, einmal Likud, Gantz mit Yesh Atid und die Vereinte Liste (Juni 2020, Tolerierer Zionistische Union und Kulanu), einmal Meretz mit der Partei Regev. Ra'am in keiner Regierung, kein Tolerieren durch Tkuma, Otzma oder Religiösen Zionismus. Dauer 1389 s, 71,5 s je Lauf, 7,7 Wahlen.

Gegenproben b. Die Vereinte Liste sitzt in 3 Läufen als Partner mit Likud oder Yisrael Beiteinu in einer Regierung (echt nie), einmal duldet der Likud eine Regierung mit ihr, einmal regiert der Likud mit Ra'am und Ta'al. Tkuma, Religiöser Zionismus und Otzma tolerieren Ra'am nie. Ra'am allein kommt in keinem Lauf in eine Regierung (es tritt nie allein an). Das Bild aus dem Auftrag stimmt damit für die Vereinte Liste nicht immer, sie sagt nicht in jedem Lauf zu allen nein, und dann sagen auch Likud und YB ja (warum sie dort ja sagt, ist nicht ganz zerlegt). Lauf 13 nachgestellt (uebergabe/diag/r1_lauf13.py): die Vereinte Liste kam am 15. März 2021 über eine Nachverhandlung dazu. Die einfache Summe der Sondierung mit dem Abkommen danach liegt für die Vereinte Liste bei −121,7 (Grenze −5), für den Likud bei −19,1 (Grenze −15), für YB als Tolerierer bei −11,6. Die Nachverhandlung rechnet anders (Koalitionsgesetz des Neuen, Inhalte gegen die Regierung ohne ihn, verdeckter Wert), dort kam sie durch. Zerlegt (uebergabe/diag/r1_lauf13_nv.py). In der Nachverhandlung bekommt die Vereinte Liste als Koalitionsgesetz ihre höchste Priorität „gemeinsamer Staat mit gleicher Staatsbürgerschaft“. Der Likud rechnet damit −13,2 und liegt über der Grenze −15 der Nachverhandlung, die Vereinte Liste mit Ressorts und Gesetz +4,4. Nach dem Doc (182) scheidet ein Gesetz aus, das ein Kerninteresse eines alten Partners trifft. Der gemeinsame Staat ist in den Daten aber für kein Milieu ein Kerninteresse (KI_MIL kennt ihn nicht), deshalb fällt es durch. Kein Fehler im Code, eine Lücke in den Daten. Frage FAH. Nach deiner Vorgabe als Befund mit Frage FAE, keine neue Schwelle.

Befund. Ohne die Linie würden Likud, Yisrael Beiteinu und Bennett in ihrer eigenen Summe mit der Vereinten Liste als Partner ja sagen. Der Beziehungswert −100 kostet 20 (durch 5), dazu kommt der Ärger der Wähler, zusammen wiegt das die Ämter einer Regierung nicht auf (Zerlegung der Summe folgt mit Ra'am getrennt). Eine solche Regierung entsteht trotzdem nicht, weil die Vereinte Liste zu allen nein sagt. Das Bild aus dem Auftrag (mit der Vereinten Liste will außer der Linken niemand) stimmt damit im Ergebnis, aber nicht in den Summen der rechten Parteien. Kommt Ra'am getrennt und sagt selbst ja, würden auch Likud und Bennett mit Ra'am koalieren, nicht nur tolerieren. Keine neue Schwelle gebaut, Frage FAE.

### R2, Ra'am allein zu schwach, Diagnose (Lauf 0, Standard s389, uebergabe/diag/raam_r2.py)

| Stichtag | Chef Ra'am (Bekanntheit, Ansehen) | allein in % Hadash, Ta'al, Ra'am, Balad | Ra'am an den vier |
| --- | --- | --- | --- |
| Dezember 2015 | Ghnaim (39, 45), Abbas 26, 60 | 3,43, 2,35, 2,38, 2,76 | 22 % |
| Dezember 2017 | Ghnaim (40, 45) | 2,88, 3,22, 2,17, 2,43 | 20 % |
| Dezember 2019 | Abbas (41, 62), Chef seit 2019 | 2,56, 2,96, 2,00, 2,04 | 21 % |
| Januar 2021 | Abbas (50, 62) | 2,80, 3,07, 2,14, 2,10 | 21 % |

Echt Ra'am 2021 3,79 %, etwa 44 % der Stimmen arabischer Parteien.

Islamisch-Konservative bei getrennten Listen, Januar 2021 (Anteil, Nähe, Kandidat)

| Anteil | Hadash | Ta'al | Ra'am | Balad |
| --- | --- | --- | --- | --- |
| pragmatisch | 25,3 %, −0,30, +0,16 | 28,6 %, −0,18, +0,22 | 27,1 %, −0,20, +0,12 | 19,0 %, −0,28, −0,08 |
| prinzipientreu | 17,8 %, −0,38, +0,08 | 32,2 %, −0,24, +0,11 | 37,3 %, −0,16, +0,06 | 12,7 %, −0,36, −0,04 |
| kompromisslos | 0 | 0 | 83,3 %, −0,15, +0,03 | 0 |

Befund. Ra'am bleibt allein von 2015 bis 2021 bei 2,0 bis 2,4 %, unter der Hürde, auch mit Abbas als Chef. Die Bindung ist für alle vier gleich (0,41 bis 0,45 bei den Pragmatischen), sie kommt aus der Liste und wird beim Bruch gleich verteilt, Ra'am hat keinen eigenen Stamm. Die Wirksamkeit an der Hürde ist an diesen Stichtagen 0 (sie wirkt erst im Wahlkampf). Bei den pragmatischen Islamisch-Konservativen liegt Ta'al bei Nähe (−0,18 gegen −0,20) und Kandidat (Tibi +0,22 gegen Abbas +0,12) vorn, wie in deiner Messung. Abbas holt mit Bekanntheit 50 im Jahr 2021 nur die Hälfte von Tibi. Die Kompromisslosen wählen Ra'am geschlossen, sind aber wenige. Was Ra'am echt über die Hürde trug (die Beduinen im Negev, die Chance mitzuregieren), fehlt im Spiel. R3 setzt bei der Chance an, die Beduinen sind R4 b.

### R5 Vorbereitung (gebaut hinter KT_AN=chance_liste, 294)

Die Chance aus den Summen braucht für „allein“ eine Fraktion, die es vor dem Bruch nicht gibt. Gebaut als Probe (regierung.chance_probe). Die Partei bekommt für die Dauer der Rechnung eine eigene Fraktion mit ihren Daten, ihre Liste verliert sie als Mitglied, danach wird alles zurückgestellt (ein Zwischenspeicher im Verhandlungstest, _BWK, musste dafür geleert werden). Bei der alten Liste rechnet jede Partei außerhalb beider Lager die Chance auf der Liste gegen allein, mal ihren Sitzen durch 61 mal Gesamtgewicht mal 5 mal Ämtergewicht (wie die Partner im Kandidatenterm von block3).

Spur Lauf 2 (Sitze aus den Stärken beim Ereignis Listen)

| Ereignis Listen | Chance Vereinte Liste für Ra'am | Chance Ra'am allein | Wirkung auf den Wert der alten Liste |
| --- | --- | --- | --- |
| September 2019 | 0 | 0,21 | 0 |
| April 2020 | 0 | 0,19 | −0,2 |
| November 2020 | 0 | 0,18 | −0,2 |
| Juni 2021 | 0 | 0,17 | 0 |

Befund. Ohne die Linie bei −60 kommt Ra'am allein in der Sondierung in Optionen, in denen alle ja sagen (Lauf 2, Januar 2021, unter anderem Likud mit Shas, UTJ, Bennett und Ra'am). Die Vereinte Liste hat die Chance 0, weil Balad und Hadash nein sagen. Die Wirkung ist trotzdem fast 0, denn Ra'am allein liegt unter der Hürde und hat damit keine Sitze, die Chance zählt mit null Sitzen nichts. Die Kette braucht also zuerst die Wähler (R3). R3 rechnet die Chance für die bestehenden Listen. Für die Umfrage mit getrennten Listen beim Ereignis Listen (partei_anteile) bräuchte Ra'am dort seine Chance allein aus der Probe, das ist der nächste Schritt nach der Messung von R3.

Nächster Schritt gebaut (ebenfalls hinter KT_AN=chance_liste). Für die Umfrage mit getrennten Listen beim Ereignis Listen bekommt jede Partei außerhalb beider Lager, die mit anderen in einer Fraktion sitzt, ihre Chance allein aus der Probe, die pragmatischen Wähler rechnen damit wie in 293, dann wird die Umfrage einmal neu gerechnet. Annahme von mir, zur Prüfung: die Chance zählt unter der Bedingung, dass die Partei die Hürde schafft (mindestens 4 Sitze in der Probe), die Hürde selbst wirkt schon über die Wirksamkeit. Ohne diese Annahme ist die Chance unter der Hürde immer 0. Spur Lauf 2, Ra'am allein 0,19 (September 2019), Awoda allein 0,65 und Hatnua 0,24 (April 2020). Mit REG_BETA 0,5 und dem Faktor zwischen den Wahlen bringt das den pragmatischen Islamisch-Konservativen etwa 0,05 bis 0,1 im Nutzen, zu wenig für die Hürde. Messung nach R3.

Messung v396 (R1, R3 0,2, R5, Startwerte 0 bis 35). 10 außerhalb des Bands, die Vereinte Liste bricht in keinem Lauf, Ra'am tritt nie allein an und kommt in keine Regierung, arabische Sitze unverändert (Mitte 14 bis 15). Dauer 3023 s, 164 s je Lauf (v397 99,5 s), 7,2 Wahlen. Befund, die Kette über die Chance trägt nicht, weil Ra'am allein unter der Hürde bleibt und der Bonus der pragmatischen Wähler mit 0,2 zu klein ist, um das zu ändern. Dazu kostet sie das Dreifache an Rechenzeit. Nicht in den Standard. Damit fehlt nach R1 und R3 noch etwas, R4 folgt.

Rechenzeit, eine Probe 0,5 bis 0,7 s (Lauf 0, process_time), beim Ereignis Listen höchstens 5 Proben je alter Liste mit Parteien außerhalb der Lager.

### R3, Messung (293)

Feste Tests auf s394 (R1 und R3 mit Stärke 0,5) 11 grün, test_richtung rot. Bei den Kahanisten der Nationalreligiösen fällt Tkuma bei den Pragmatischen unter die Kompromisslosen (18,0 gegen 19,6, ohne R3 21,2), die Pragmatischen gehen zum Likud (Chance 1,0) und zum Jüdischen Heim. Abgetastet, 0,35 rot (19,0), 0,25 rot (19,6 gleich 19,6), 0,2 grün (19,9). Feste Prüfungen werden nicht gelockert, deshalb Stärke 0,2.

Chance zum Start (aus dem Ziel 2015, Sondierung) Likud 1,0, Awoda und Hatnua 0,85, Kulanu 0,8, YB 0,7, UTJ 0,3, Yesh Atid 0,2, Jüdisches Heim, Tkuma und Shas je 0,15, Meretz und die Vereinte Liste 0.

Messung v394 (Stärke 0,5, Startwerte 0 bis 35, zum Vergleich trotz roter Prüfung)

| Wert | v392 (R1) | v394 (R1, R3 0,5) |
| --- | --- | --- |
| nicht im Band | 11 | 9 |
| Block der Startwahl (60 bis 62) | 60 5, 61 15, 62 15, 63 1 | 60 1, 61 14, 62 14, 63 7, nicht im Band |
| Likud 2015 10 % / Mitte | 29 / 30 | 27 / 29 |
| Likud 10 % 2019a / 2022 / 2026 | 13,5 / 11,5 / 2,1 | 17,0 / 6,8 / 0,0 |
| Vereinte Liste bricht | 3 Läufe | 2 Läufe, Ra'am nie allein |
| arabische Sitze Mitte 2019a bis 2022 | 14 bis 15 | 14 bis 15 |
| zwei größte Listen zweite Wahl (Problem 69) | | 50,5 (echt 65 bis 70) |
| Wahlen je Lauf | 8,25 | 7,08 |
| Dauer, je Lauf, je Wahl | 1390 s, 75,2 s, 9,1 s | 1760 s, 93,7 s, 13,2 s |

Feste Tests mit Stärke 0,2 und der Chance zum Start bis zur Startwahl alle grün (12, s394).

Messung v397 (R1, R3 mit 0,2, Startwerte 0 bis 35)

| Wert | v392 (R1) | v397 (R1, R3 0,2) |
| --- | --- | --- |
| nicht im Band | 11 | 10 |
| Block der Startwahl | im Band | im Band (60 5, 61 10, 62 20, 63 1) |
| Likud 10 % 2019a / 2022 / 2026 | 13,5 / 11,5 / 2,1 | 13,3 / 5,9 / 0,0 |
| Vereinte Liste bricht | 3 Läufe | 1 Lauf, Ra'am nie allein |
| zwei größte Listen zweite Wahl | | 49,0 |
| Regierungen mit Paar unter −60 | 7 | 2 (Likud, Vereinte Liste und Meretz, Dezember 2020, toleriert von Tkuma mit Jüdischem Heim und Otzma sowie Shas) |
| Wahlen je Lauf | 8,25 | 7,14 |
| Dauer, je Lauf, je Wahl | 1390 s, 75,2 s, 9,1 s | 1840 s, 99,5 s, 13,9 s |

Gegenprobe v398 (R1, R3 0,2, Startwerte 100 bis 135). 11 außerhalb des Bands (v393 12), Startwahl im Band, keine arabische Liste mit Likud, JH oder YB, Ra'am in keiner Regierung, 4 von 463 Regierungen mit einem Paar unter −60 (meist Meretz mit UTJ). Dauer 2128 s, 114,4 s je Lauf (v393 71,5 s), 7,6 Wahlen.

Befund. R3 mit 0,2 hält die Startwahl und die festen Tests, wirkt aber nicht auf Ra'am (es steht nie allein, die Chance der Vereinten Liste ist 0) und nicht auf Problem 69. Die Sondierung je Umfrage kostet rund 24 s je Lauf, die Dauer liegt bei 1840 s und damit klar über den 1200 s. Ohne Wirkung und mit dieser Dauer nicht in den Standard, Schalter KT_AUS=reg_chance bleibt, Frage FAJ. Die Regierung von Likud und Vereinter Liste unter Duldung von Otzma ist ein weiterer Fall zu FAE.

Befund. Mit 0,5 verliert die Startwahl ihre Genauigkeit (Block 63 in 7 Läufen), obwohl mit der Chance zum Start geeicht wird. Die Chance wird im Wahlkampf 2015 alle 4 Wochen neu gerechnet und weicht vom Start ab. Für Ra'am ändert R3 nichts, solange es auf der Vereinten Liste steht (Chance der Liste 0). Die Sondierung je Umfrage kostet etwa 19 s je Lauf (rund 4 s je Wahl). Messung mit 0,2 (v397, v398) läuft.

### R4, nach R1 und R3 fehlt noch etwas

a. Religion als Kernachse der Islamisch-Konservativen. Ein Flügel konnte bisher nur über ein verwandtes Milieu andere Gewichte bekommen (168), dann aber auch dessen Verhältnis zu den Parteien, das passt hier nicht. Gebaut hinter KT_AN=fluegel_gewicht, eigene Achsgewichte eines Flügels (nur das Gewicht, nicht die Stufe für die Schmerzgrenze), für die Islamisch-Konservativen Religion 30, Nation 25, Wirtschaft 20, Sicherheit 20, Freiheit 5 (S, Summe 100 wie das Milieu). Spur Lauf 0 (raam_r2.py), Ra'am allein Januar 2021 2,26 % statt 2,14 %, bei den pragmatischen Islamisch-Konservativen 27,6 % statt 27,1 %. Fast ohne Wirkung, keine volle Messung.

b. Beduinen im Negev. Geprüft, das Wählermodell rechnet Anteile je Milieu und Anteil für das ganze Land, die Regionen gewichten nur Zusammensetzung und Beteiligung (Restregion Süd 25 % arabische Bürger, dort Beteiligung mal 0,8 für die Beduinen), eine Region Negev gibt es nicht (Restregion Süd und Be'er Scheva). Regionales Personal wirkt nur bei Kommunalwahlen, im Wählermodell gibt es keinen Kandidaten je Region. Region und Regionales Personal tragen den Negev also nicht. Frage FAK.

Befund R4. Was Ra'am 2021 über die Hürde trug, steckt im Spiel in keiner vorhandenen Regel. Die Lage (a) und die Chance (R3, R5) bewegen Ra'am allein nur um Zehntelpunkte, es fehlen etwa 1,5 Punkte (2,2 statt 3,8 %), ungefähr das, was echt aus dem Negev kam.

## Schritt 4, Likud 2019 (Problemliste 69)

Zwei größte Listen bei den Wahlen 2019 bis 2020 (Median über alle Wahlen dieser Jahre)

| Messung | zwei größte Listen | echt |
| --- | --- | --- |
| v389b, v392 (Standard, R1) | 47 | 70, 65, 69 |
| v397 (R3 0,2) | 50 | |
| v391 (B mit FX) | 54 | |

Befund. R3 bringt 3 Sitze, B 7 (der Likud bricht nicht mehr ein). Es fehlen weiter 11 bis 20 Sitze, vor allem bei der zweiten großen Liste (Liste mit Gantz im Spiel 18,4 % der Stimmen bei der ersten Wahl 2019, mitte_2019.py auf v389b, echt Blau-Weiß 26,1 % im April 2019). Der Bonus für die Wahl des Regierungschefs (AMT_BETA 1,0) ist durch die feste Prüfung begrenzt, ab 1,1 fällt Meretz ohne Ausgangswert unter die Hürde (Kommentar im Code, Abtastung aus Folgeauftrag zu v9). Stärker bündeln lässt sich über diesen Wert also nicht. Was 2019 echt bündelte (Wahl für oder gegen Netanyahu, Blau-Weiß als Bündnis von drei Listen), ist eine eigene Frage, nicht gebaut. Frage FAL.

## Schritt 5, UTJ zu schwach (Diagnose, Lauf 0, Stand v389b, uebergabe/diag/utj_wachstum.py)

| Januar | Wahlberechtigte Ultraorthodoxe | Anteil an allen | Beteiligung Ultraorthodoxe | Beteiligung Land | UTJ im Milieu | UTJ im Land |
| --- | --- | --- | --- | --- | --- | --- |
| 2015 | 514.070 | 8,74 % | 74,6 % | 67,7 % | 50,9 % | 5,07 % |
| 2016 | 532.453 | 8,87 % | 75,4 % | 71,2 % | 51,7 % | 5,01 % |
| 2017 | 550.503 | 9,00 % | 75,9 % | 70,2 % | 51,0 % | 5,12 % |
| 2018 | 568.147 | 9,11 % | 75,4 % | 71,4 % | 50,4 % | 5,00 % |
| 2019 | 585.864 | 9,22 % | 76,2 % | 70,4 % | 49,7 % | 5,11 % |

Echt UTJ 5,03 % (2015), 5,78 % (April 2019), Beteiligung im Land 72,3 % (2015) und 68,5 % (April 2019).

Befund. Das Milieu wächst wie erwartet (+14 % Wahlberechtigte in vier Jahren), UTJ hält seinen Anteil im Milieu fast (51 auf 50 %). Der Anteil im Land bleibt trotzdem flach, weil im Spiel die Beteiligung im Land nach 2015 steigt (67,7 auf rund 70 %, Werte zwischen den Wahlen), echt fiel sie 2019. Die Ultraorthodoxen wählen im Spiel nur wenig häufiger als der Rest (76 gegen 70 %). Erst klären, warum die Beteiligung im Land steigt, bevor an UTJ etwas geändert wird. Problemliste 70 ergänzt.

## Fragen an Pascal

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FAD | Gilt die gestrichene Linie ab Beziehungswert −60 auch für gemeinsame Listen und Ratskoalitionen? | Block 3 (gemeinsame Listen, block3.summe) und die Räte der Städte (kommunal.py) haben dieselbe Linie, das Doc nennt dort keine | dort lassen, eine gemeinsame Liste ist enger als eine Koalition, die Räte sind nicht Teil der Regierungsbildung |
| FAE | Soll es nach R1 etwas geben, das Likud, YB und Bennett von einer Regierung mit der Vereinten Liste abhält, ohne neue Schwelle? | ohne die Linie sagen sie in ihrer Summe ja zur Vereinten Liste, in 3 von 36 Läufen sitzt sie mit Likud oder YB in einer Regierung (v392). Echt wollte niemand außer der Linken mit ihr. Ein Teil davon ist FAH | zuerst FAH, dann neu messen |
| FAF | Wie soll Levy 2016 gehen? | der Beitritt ohne Anliegen gibt ihr 20 bis 22,5 Groll gegen die Partei, der baut sich in 8 Wochen ab, Austritt erst ab 60 (Spur Lauf 1). Auch mit dem Teil gegen den Chef (3,75) geht sie nicht | der Groll aus einem unerfüllten Anliegen baut sich nicht ab, solange die Partei ohne ein Ergebnis auf seiner Kernachse regiert (wie die Empörung, die bei einer verhassten Partei in der Regierung nicht unter 20 fällt) |
| FAG | B kommt nicht in den Standard, weil die Verteilung weit weg von 2015 ist. Wie weiter? | die Regel erster Wunsch ändert 2015 nichts. Der Likud nimmt danach mit dem größten Anspruch Justiz, UTJ und das Jüdische Heim füllen ihren Anspruch mit kleinen Ressorts, deren Budget sie wollen (Wissenschaft, Landwirtschaft, Energie, Kultur). Echt hielt der Likud die kleinen für sein Personal. Mit B hält der Likud sein Band bis 2022 und Regev bleibt (v391, 9 außerhalb) | die kleinen Ressorts bekommen für jede Partei einen Grundwert für ihr Personal, nach der Zahl ihrer Bewerber ohne Amt (Ü). Dann wählt der Likud sie, bevor UTJ und das Jüdische Heim sie nach dem Budget nehmen. Alternativ B trotzdem in den Standard und die Verteilung als Problem 62 weiterführen |
| FAH | Soll der gemeinsame Staat mit gleicher Staatsbürgerschaft für die rechten Milieus ein Kerninteresse sein? | in Lauf 13 bekam die Vereinte Liste dieses Gesetz als Koalitionsgesetz und der Likud nahm es mit −13,2 hin, weil es für kein Milieu ein Kerninteresse ist. Nach dem Doc scheidet ein Gesetz aus, das ein Kerninteresse eines alten Partners trifft | ja, Kerninteresse (dagegen) für Nationalreligiöse, Traditionelle, Säkulare Peripherie und Russischsprachige. Quelle IDI-Umfrage 2021 (Jerusalem Post, „With only 40 percent support, Israelis still think 2 states best option“), 71,1 % der jüdischen Israelis halten einen Staat mit gleichen Bürgern für unannehmbar, 14,1 % für annehmbar. Welche Milieus genau, muss aus den Daten je Milieu kommen, die Umfrage teilt nicht nach Milieus. Gebaut hinter KT_AN=ki_einstaat. Messung v399, ohne Wirkung (dieselben Regierungen mit der Vereinten Liste), denn der Code prüfte das Kerninteresse alter Partner beim Gesetz des Neuen gar nicht (nur über die Summe der Klientelparteien). Berichtigt nach dem Doc als 295 (Standard, feste Tests grün). Lauf 13 danach, die Vereinte Liste bekommt das Mietrecht statt des gemeinsamen Staats und kommt trotzdem in die Regierung (Summe +4,4, Likud −13,2 über −15). FAH allein löst FAE also nicht, der Rest liegt an den Summen (Beziehungswert −100 kostet den Likud nur 20) |
| FAJ | Soll R3 trotzdem in den Standard, mit seltenerer Rechnung? | mit 0,2 hält R3 die Startwahl und die festen Tests, wirkt aber erst, wenn Ra'am allein antritt (R5). Die Sondierung kostet rund 24 s je Lauf (Dauer 1840 s) | erst nach R5 entscheiden. Wird R3 gebraucht, nur noch im Wahlkampf rechnen (zwischen den Wahlen die letzte Chance), das halbiert etwa die Kosten |
| FAK | Soll Ra'am eine Hochburg im Negev bekommen, ohne neues Milieu? | echt kam etwa ein Drittel bis die Hälfte der Ra'am-Stimmen 2021 von den Beduinen im Negev (Patronage über Familien, um drei Viertel der Stimmen dort). Im Spiel gibt es keine regionalen Kandidaten, Ra'am fehlen dadurch etwa 1,5 Punkte | ein Anteil Klientel je Region, in der Restregion Süd ein Teil der arabischen Bürger (Beduinen, S), der wie Klientel einer Partei folgt (Ra'am), unabhängig von der Liste, auf der sie steht. Neu, deshalb deine Entscheidung |
| FAL | Woher soll 2019 die Bündelung auf zwei Listen kommen? | die zwei größten Listen haben 47 bis 54 statt 65 bis 70 Sitze, der Bonus für die Wahl des Regierungschefs darf wegen einer festen Prüfung (Meretz ohne Ausgangswert) nicht über 1,0 | zuerst B in den Standard (bringt 7), dann prüfen, ob die Knappheit des Rennens (4a(1 − a)) 2019 ihren Höchstwert erreicht und ob Gantz als Bündnis von drei Listen (Hosen, Yesh Atid, Telem) im Spiel zustande kommt (im Spiel meist nur Gantz mit Yesh Atid) |
| FAI | Zählt die Chance zu regieren für eine Partei unter der Hürde so, als schaffe sie die Hürde? | ohne diese Annahme ist die Chance von Ra'am allein immer 0, weil es in der Probe keine Sitze hat. Die Hürde selbst wirkt schon über die Wirksamkeit | ja, wie gebaut (hinter KT_AN=chance_liste) |
