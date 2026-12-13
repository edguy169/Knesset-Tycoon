# Bericht v36 (13. Dezember 2026, Folgeauftrag zu Bericht v35, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v392 mit 295, Stand 6ef0356, Messungen bis v399 in Bericht v35 |
| Jetzt | Standard v417 (v392 mit 295, 296, 297, 299, 301), feste Tests grün (12), 11 außerhalb des Bands (v417 und v418), Dauer 1333 und 1400 s |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 301, Fragen ab FAM, Problemliste ab 74 |
| Messkette | v402 alter Standard, v404 bis v406 und v412, v413 FAE, v407 und v408 FAG, v409 FAK, v410 FAD, v411 und v419 Schritt 7, v414 bis v416 und v421 Ra'am-Kette, v417 und v418 neuer Standard, v420 FAM 1 (Werkzeug kette97 bis kette108) |
| Hinter Schaltern | KT_AN=empoerung_richtung (300, FAM 4), reg_chance mit KT_REG_TAKT (FAM 5), kleine_ministerien, klein_relativ, klein_groll, klein_groll_roh (FAM 2), KT_AERGER_F, KT_AERGER_WIRK (FAM 1), KT_VERHASST_AB und _VOLL (FZ) |

## Schritt 1, Entscheidungen FAH, FAI, FAF, FAJ

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FAH | gemeinsamer Staat als Kerninteresse dagegen der rechten Milieus | Standard, KT_AUS=ki_einstaat, doc_aenderungen 296, feste Tests grün (12) |
| FAI | Chance unter der Bedingung, dass die Partei die Hürde schafft | bleibt wie gebaut (hinter KT_AN=chance_liste) |
| FAF | Levy aufgegeben | Problemliste 71 geschlossen, FJ bleibt |
| FAJ | R3 hinter Schalter bis nach FAK | unverändert aus |

## Schritt 2, FAE Ärger der Wähler über Partner (Messungen laufen, hier die Rekonstruktion)

Echte Zahlen. Blau-Weiß zerfiel am 29. März 2020, als Gantz in die Regierung Netanyahu ging (Yesh Atid und Telem in die Opposition). Gantz hatte danach 15 Sitze (Hosen) plus 2 von Derech Eretz, 2021 bekam Blau-Weiß 8 Sitze. Yamina bekam 2021 7 Sitze, lag Anfang 2022 an der Hürde, nach dem Rücktritt Bennetts unter Shaked bei 4 bis 5, die Nachfolgeliste kam 2022 nicht in die Knesset. Quellen, Wikipedia Blue and White, Times of Israel 29. März 2020, Jewish Virtual Library, Israel Hayom 15. Februar und 30. Juni 2022, Times of Israel 2022 (Shaked 1,1 %).

Lage im Spiel (uebergabe/diag/aerger_vorschau.py, aerger_wirkung.py, Lauf 2, Stand v402). Gantz als eigene Fraktion mit der Wählermischung der Partei selbst (Säkulares Zentrum 62 %, Traditionelle 17 %, Russischsprachige 13 %).

| Fall | Partner | Vorschau | Wirkung im Wählermodell | echt |
| --- | --- | --- | --- | --- |
| Gantz 2020, 15 Sitze | Likud, Shas, UTJ | 2,6 Sitze (17 %), Likud 0,5, Shas 0,9, UTJ 1,2 | Liste Gantz und Yesh Atid (28 Sitze) 1,9 Sitze, Vorschau dort 4,7, Verhältnis 0,41 | 15 auf 8 (47 %) |
| Bennett 2021, 7 Sitze | Gantz und Yesh Atid, Zionistische Union, Meretz, YB, Vereinte Liste | 4,7 Sitze (67 %), davon arabische Liste 1,5, Meretz 1,1 | Fraktion Bennett (12 Sitze) 5,9 Sitze (49 %), Vorschau dort 8,1, Verhältnis 0,73 | 7 auf etwa 4 in den Umfragen (43 %), 2022 nichts |

Befund. Ein Faktor auf den Ärger passt nicht zu beiden Fällen. Bennett liegt schon heute im Bereich der echten Verluste (Umfragen 43 %, Wahl 2022 fast alles, Vorschau 67 %, Wirkung 49 %). Gantz bekommt nur ein Drittel des echten Verlusts. Der Grund steht in den Milieus (uebergabe/diag/aerger_milieus.py, 2015). Für das Säkulare Zentrum ist der Likud nur wenig verhasst (Verhältnis −0,11) und liegt nur auf zwei Nebenachsen außerhalb der Spanne (Religion, Freiheit und Ordnung, je halbe Stufe), zusammen 1,1 Stufen, also 5,5 % des Milieus. Echt traf Gantz der Bruch seines Versprechens, nicht unter einem angeklagten Netanyahu zu dienen. Das Doc kennt dafür nichts (angekündigte Linien gibt es nicht, Anklage kostet nur den Beziehungswert der Partner). Das Doc nennt in Zeile 5021 Gantz 2020 trotzdem als Fall des Ärgers über Partner.

Dazu die Wirkung. Das Doc sagt 5 % je Stufe, die Wirkung im Wählermodell bringt 41 bis 73 % der Vorschau. Erwartung und Wirkung sind also nicht gleich (Entscheidung J), und das Verhältnis hängt am Fall (bei Bennett gibt es nahe Ausweichparteien).

Gebaut und in der Messung. 297 (b) Mitglied mit dem meisten Ärger bei gemeinsamer Liste, Vorschau und Wirkung, KT_AN=liste_max, und KT_AERGER_F als Faktor auf beide zum Messen (1,5 und 2). Nachverhandlung geprüft, sie rechnet mit derselben summe und damit mit demselben Ärger (kern/koalition.py, nachverhandlung, V.summe).

Stufentabelle Lauf 2, Februar 2021, Sitze der letzten Umfrage (uebergabe/diag/sondierung_stufen2.py, nachher mit 297 am selben Stand).

| Fraktion | Beziehungswert zur Vereinten Liste | Ärger vorher | Ärger nachher | Stufe vorher | Stufe nachher | Beziehungswert zu Ra'am getrennt | Ärger Ra'am | Stufe zu Ra'am |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Likud | −100 | 3,19 | 3,30 | koalieren | koalieren | −67 | 3,15 | koalieren |
| Zionistische Union | 44 | 1,52 | 1,63 | koalieren | koalieren | −2 | 1,56 | koalieren |
| Shas | −28 | 1,09 | 1,09 | koalieren | koalieren | 25 | 0,97 | koalieren |
| YB | −100 | 1,09 | 1,12 | koalieren | koalieren | −100 | 1,04 | koalieren |
| UTJ | −37 | 0,44 | 0,44 | nichts | nichts | 25 | 0,35 | nichts |
| Meretz | 68 | 0,53 | 0,67 | koalieren | koalieren | 1 | 0,67 | koalieren |
| Bennett | −100 | 1,48 | 1,49 | koalieren | koalieren | −34 | 1,32 | koalieren |
| Gantz und Yesh Atid | 17 | 2,19 | 2,42 | koalieren | koalieren | 14 | 2,33 | koalieren |
| Kulanu und Yachad | −13 | 1,92 | 1,99 | koalieren | koalieren | 5 | 1,85 | koalieren |

Die Vereinte Liste sagt zu allen nichts, Ra'am getrennt sagt zu allen koalieren. 297 hebt den Ärger über die Vereinte Liste nur wenig (Likud +0,11 Sitze), weil die Wähler von Hadash und Balad fast dieselben sind und die Position von Hadash auf den Kernachsen der rechten Milieus ähnlich weit draußen liegt wie die von Balad.

## Schritt 6, FAL Knappheit 2019 und Bündnis Gantz (uebergabe/diag/fal_knapp.py, Läufe 0, 2, 5 bis zur ersten Wahl nach 2016)

| Lauf | Fassung | Knappheit am Wahltag (Spanne in den 16 Wochen davor) | Liste mit Gantz | zwei größte Listen |
| --- | --- | --- | --- | --- |
| 0 | Standard | 0,83 (0,26 bis 0,93) | Gantz, Yesh Atid | 30 und 25 (55) |
| 2 | Standard | 0,99 (0,91 bis 1,00) | Gantz allein | 32 und 22 (54) |
| 5 | Standard | 1,00 (0,81 bis 1,00) | Gantz, Yesh Atid | 28 und 21 (49) |
| 0 | B mit FX und 298 | 0,95 (0,64 bis 0,99) | Gantz allein | 25 und 24 (49) |
| 2 | B mit FX und 298 | 0,93 (0,84 bis 0,95) | Gantz, Yesh Atid | 35 und 24 (59) |
| 5 | B mit FX und 298 | 0,95 (0,69 bis 0,97) | Gantz, Yesh Atid | 30 und 24 (54) |

Befund. Die Knappheit erreicht am Wahltag fast ihren Höchstwert (0,83 bis 1,00), an ihr liegt die fehlende Bündelung nicht. Ein Bündnis aus drei Listen kommt in keinem der sechs Läufe zustande, die Partei Ya'alon geht im Spiel eher mit Kulanu (Lauf 2, Liste Kulanu und Partei Ya'alon). Die Lücke von 11 bis 20 Sitzen bleibt damit bei der Stärke des Bonus für die Wahl des Regierungschefs (AMT_BETA, durch die feste Prüfung mit Meretz auf 1,0 begrenzt) und bei der Zersplitterung (Bennett 10 bis 14 Sitze, Vereinte Liste 14). Vorschlag in Frage FAM 3.

## Schritt 7, UTJ, warum die Beteiligung nach 2015 steigt (uebergabe/diag/beteiligung_zerlegung.py, Lauf 0)

| Stichtag | Land | Änderung | davon Zusammensetzung | davon Verhalten | arabische Bürger | Russischsprachige | Ultraorthodoxe |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Januar 2015 | 67,7 | 0 | 0 | 0 | 60,7 | 58,8 | 80,8 |
| Januar 2016 | 71,2 | +3,5 | 0,0 | +3,9 | 73,8 | 64,0 | 81,8 |
| Januar 2018 | 71,4 | +3,8 | 0,0 | +4,4 | 68,7 | 67,7 | 82,0 |
| vor der Wahl 2019 | 69,3 | +1,7 | 0,0 | +2,2 | 60,5 | 66,0 | 83,5 |

Befund. Die Zusammensetzung ändert die Beteiligung nicht (das Wachstum der Ultraorthodoxen und der arabischen Bürger gleicht den Rückgang der Russischsprachigen aus). Der Anstieg kommt aus dem Grundwert der Beteiligung je Milieu (kern/themen.py, beteiligung), Grundwert minus Verdruss, dazu Empörung mal Abstand zur Obergrenze 95. Der Verdruss bleibt bis zum ersten Ereignis Listen bei 0 (Lauf 0 bis April 2019 alle Milieus 0), die Empörung steigt (Oktober 2015 jüdische Milieus 13, arabische Bürger 38). Weil die Empörung mit dem Abstand zu 95 wirkt, steigt die Beteiligung bei Milieus mit niedrigem Grundwert stark (arabische Bürger 60 auf 76 im Grundwert der Pragmatischen) und bei den Ultraorthodoxen kaum (78 auf 81). Deshalb wächst das Gewicht der Ultraorthodoxen im Land nicht, obwohl das Milieu wächst.

Woher die Empörung kommt (Lauf 0, 2015). Juli 2015 Gelder der Autonomiebehörde angenommen (101 dafür), +15 bei Säkularem Zentrum, Traditionellen, Nationalreligiösen und Russischsprachigen. August 2015 Zivildienst für arabische Bürger angenommen (96 dafür), +31 bei den arabischen Bürgern (Kerninteresse). Dezember 2015 Anschlagswelle, Drusen +15. Der erste Fall ist eine Abweichung vom Doc. Das Gesetz bewegte den Stand von überweisen (−60) auf Abzug der Zahlungen an Häftlinge (−10), also auf die Milieus zu, und empörte sie trotzdem, weil der Code nur prüft, ob der neue Stand jenseits der Schmerzgrenze liegt. Das Doc nennt „verhasstes Gesetz beschlossen“ mit dem Beispiel Öffnung der Abriegelung von Gaza für die rechten Milieus. Berichtigung 300 gebaut (KT_AN=empoerung_richtung). Probe Lauf 0, Januar 2016 69,1 statt 71,2, vor der Wahl 2019 weiter +2,7 (anderer Verlauf, Wahl schon im September). Messung v411 läuft.

Echt fiel die Beteiligung von 72,3 % (2015) auf 68,5 % (April 2019), in arabischen und drusischen Orten von 63,5 auf 49,2 % (IDI, Arab Politics in Israel, Where are they Headed, nach dem Zentralen Wahlausschuss), die jüdische damit grob um 2 Punkte (eigene Rechnung). Im Spiel fehlt bis zum ersten Ereignis Listen jeder Verdruss.

### Schritt 2, Messungen (Startwerte 0 bis 35, je gegen v402)

| Messung | Fassung | außerhalb des Bands | arabische Liste mit Likud, JH oder YB | arabische Liste als Partner | Regierungen mit Paar unter −60 | Wahlen | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v402 | Standard mit 296 | 11 | 3 (darunter Lauf 13, März 2021, Gantz, Likud, Vereinte Liste) | 4 | 5 | 8,22 | 1715 s, 81,2 s |
| v404 | 297 | 9 | 0 | 3 (Lauf 21, 2024 bis 2026, mit Bennett, über die Nachverhandlung) | 7 | 7,39 | 1379 s, 75,9 s |
| v405 | 297, Ärger mal 1,5 | 10 | 0 | 0 | 7 | 8,47 | 1497 s, 80,6 s |
| v406 | 297, Ärger mal 2 | 9 | 2 (2022, Likud mit der Vereinten Liste) | 2 | 7 | 8,75 | 1674 s, 83,3 s |

Likud je Wahl (echt, kleinster Wert, Mitte). v402 2021 30, 7,5, 22,0 und 2026 27, 0,0, 14,0. v404 2021 14,7, 23,0 und 2026 0,0, 19,0. v405 2021 10,5, 21,1 und 2026 4,6, 14,3. v406 2021 5,6, 21,0 und 2026 0,0, 12,0. Startwahl in allen vier im Band, Ra'am in keiner Regierung, Ra'am nie als Tolerierer unter Tkuma, Otzma oder Religiösem Zionismus.

Stufen mit Ärger mal 1,5 am selben Stand (Lauf 2, Februar 2021). Yisrael Beiteinu sagt zu Ra'am getrennt nichts (vorher koalieren), auch die Zionistische Union. Damit fällt die Gegenprobe Lieberman mit Ra'am. Bennett und Likud bleiben bei koalieren mit Ra'am.

Entscheidung im Rahmen von FAE. 297 kommt in den Standard (Abweichung vom Doc, von Pascal als Berichtigung verlangt), feste Tests laufen. Der Faktor bleibt 1. An der Quelle geeicht passt Bennett 2021 schon, mal 1,5 bricht die Gegenprobe Lieberman, mal 2 bringt den Likud mit der Vereinten Liste zurück und schwächt den Likud. Gantz 2020 bleibt offen (FAM 1). Der letzte Fall mit der Vereinten Liste (Lauf 21 in v404, Kulanu mit Yachad als Kopf, Bennett, dann über die Erweiterung 2024 die Vereinte Liste und Meretz) entsteht in der Nachverhandlung. Dort bekommt die Vereinte Liste ein Koalitionsgesetz, das ihre Summe hebt, und Bennett bleibt als alter Partner über −15. Gegenprobe mit Startwerten 100 bis 135 (v412 mit 297, v413 ohne) folgt.

## Schritt 3, FAG Wert kleiner Ressorts über das Personal (298, KT_AN=klein_groll, Startwerte 0 bis 35)

| Messung | Fassung | Regierung 2015 (Likud, Kulanu, JH, Shas, UTJ) | Ressorts Likud je Lauf | Kultur | Justiz | Landwirtschaft | außerhalb des Bands | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v408 | B mit FX und erstem Wunsch | 34 von 36 | 5,9 | JH 27, Likud 7 | Likud 32 | UTJ 27 | 9 | 1310 s, 69,9 s |
| v407 | dazu 298 | 30 von 36 | 7,0 | UTJ 27, Kulanu 3 | Likud 30 | Likud 17, Kulanu 11 | 9 | 2944 s, 151,9 s |

Echt 2015 Likud Kultur, Wissenschaft, Tourismus, Energie, Aliyah, JH Landwirtschaft und Justiz. test_regierung_2015 mit 298 grün (100 von 100), Regev bleibt (wie v391).

Befund. Die Gegenproben fallen. Der Likud bekommt mehr kleine Ressorts (Landwirtschaft, Tourismus, Aliyah), aber Kultur geht an UTJ, Justiz bleibt beim Likud, die Regierung 2015 kommt nur in 30 Läufen. Grund (Lauf 0, Mitschnitt der Rechnung). Die besten Kandidaten des Likud ohne Amt sind pragmatisch (Strippenzieher, pragmatisch, 30 mal 1 mal 0,5 durch 4 gleich 3,8), ihr Groll ist klein gegen den Wert, den UTJ dem Budget der Kultur gibt. Auch ohne das Viertel des Verhandlers (KT_AN=klein_groll_roh, Probe Lauf 0) bleibt die Verteilung 2015 gleich. Dazu verdoppelt 298 die Rechenzeit, weil die Verteilung in der Verhandlung tausendfach läuft (Zwischenspeicher für die Leute je Partei nachgerüstet, nicht nachgemessen). B mit FX, erstem Wunsch und 298 kommt nicht in den Standard. Frage FAM 2.

## Schritt 4, FAK Netz im Negev (299, Startwerte 0 bis 35)

Eichung (uebergabe/diag/netz_eichung.py, Lauf 2, Februar 2021, am selben Stand, Anteile allein in Prozent).

| Anteil im Netz | Ra'am allein | Hadash | Ta'al | Balad | Ra'am mit Balad (April 2019) | Hadash mit Ta'al |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2,23 | 2,59 | 3,21 | 2,50 | 5,86 | 6,16 |
| 0,5 | 2,85 | 2,41 | 2,98 | 2,33 | 6,33 | 5,72 |
| 0,7 | 3,10 | 2,34 | 2,89 | 2,26 | 6,52 | 5,55 |
| 0,9 | 3,34 | 2,27 | 2,80 | 2,18 | 6,71 | 5,37 |

Echt 2021 Ra'am 3,79 %, davon etwa anderthalb Sitze aus dem Negev (IDI, Dayan Center), 82,1 % in der beduinischen Peripherie im Süden (Dayan Center 2021). Die Stimmen der arabischen Bürger der Restregion Süd sind im Spiel etwa 1,6 % aller Stimmen, mit 0,7 kommt Ra'am dort auf etwa 1,25 % aller Stimmen (anderthalb Sitze). Gewählt 0,7. Der Rest bis 3,79 % (etwa 0,7 Punkte) fehlt außerhalb des Negev.

Gegenprobe April 2019. Echt Ra'am mit Balad 3,33 %, Hadash mit Ta'al 4,49 % (Verhältnis 0,74). Im Spiel liegen beide Listen am Stand Februar 2021 weit höher, weil die arabische Beteiligung im Spiel nicht wie echt auf 49 % fiel (Schritt 7). Das Verhältnis steigt mit dem Netz von 0,95 auf 1,17, Ra'am mit Balad ist damit im Verhältnis zu stark.

Messung v409 gegen v402. Startwahl im Band (Block 60 bis 63 wie v402), feste Tests grün (12), 11 außerhalb des Bands wie v402. Ra'am tritt in 2 von 36 Läufen (0 und 8) ab der zweiten Wahl allein an, 4 bis 6 Sitze, Ta'al, Hadash und Balad 7 bis 10 (echt 2021 Ra'am 4, Gemeinsame Liste 6). Ra'am kommt in keine Regierung. Dauer 1339 s, 72,8 s je Lauf, 6,89 Wahlen. Nichts Absurdes gefunden, 299 kommt in den Standard (KT_AUS=netz_negev).

## Schritt 5, FAD Linie −60 bei gemeinsamen Listen und in Räten (v410 gegen v402)

| Messung | gemeinsame Listen (296 Ereignisse Listen) | Unterschiede | Ratskoalitionen mit Paar unter −60 | außerhalb des Bands | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- |
| v402 mit Linie | 936 | | 0 (wegen der Linie) | 11 | 1715 s, 81,2 s |
| v410 ohne Linie | 936 | keine Liste anders, alle Wahlen gleich | 0 | 11 | 1386 s, 75,5 s |

Befund. Die Linie greift in 36 Läufen nie. Sie kommt weg (301, KT_AN=bw60_alt stellt sie her), wie im Doc.

### Schritt 7, Messung 300 (v411 gegen v402, Startwerte 0 bis 35)

| Messung | Beteiligung am Wahltag, jüdisch und arabisch (Mitte), Wahlen 2 bis 5 | UTJ Sitze (Mitte), Wahlen 1 bis 5 | außerhalb des Bands | Rotation | Wahlen 2019 bis 2022 | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- |
| v402 | 66,8 und 53,4, 66,7 und 53,0, 66,3 und 51,5, 65,2 und 52,2 | 6, 6, 6, 6, 6 | 11 | 9 von 36 | im Band | 1715 s, 81,2 s |
| v411 | 66,1 und 53,2, 66,0 und 52,4, 65,7 und 50,7, 66,2 und 51,6 | 6, 6, 6, 6, 6 | 9 | 2 von 36 (NEIN) | NEIN (10 Läufe nur eine Wahl) | 1423 s, 70,7 s |

Befund. Am Wahltag ist der Anstieg viel kleiner als zwischen den Wahlen, 300 senkt die jüdische Beteiligung am Wahltag nur um etwa 0,6 Punkte. UTJ bleibt bei 6 Sitzen. Die Beteiligung ist also nicht der Hauptgrund, warum UTJ nicht wächst. 300 bleibt hinter dem Schalter, weil die Rotation unter ihren Bereich fällt und 10 Läufe 2019 bis 2022 nur eine Wahl haben. Frage FAM 4.

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FAM 1 | Wie soll Gantz 2020 entstehen, und soll die Wirkung des Ärgers gleich der Vorschau werden? | Parteien rechnen den Ärger ihrer Wähler über Partner ein (Vorschau), die Wähler strafen dann im Wählermodell (Wirkung). Bennett 2021 passt, Gantz verlor echt die Hälfte seiner Sitze, im Spiel ein Sechstel, weil die Wähler der Mitte den Likud als Partner kaum hassen. Echt war es der Bruch des Versprechens, nicht unter einem angeklagten Netanyahu zu dienen. Die Wirkung erreicht nur 41 bis 73 % der Vorschau | Gantz nicht über den Ärger erzwingen (ein Faktor würde Bennett und Lieberman mit Ra'am zerstören), die Zeile 5021 im Doc auf Bennett 2021 beschränken. Die Wirkung im Wählermodell (AERGER_STUFE) so eichen, dass sie im Mittel der Vorschau gleich ist (etwa mal 1,7), mit Gegenproben. Die Vereinte Liste über die Erweiterung (Lauf 21) als eigener Punkt (FAM 6). Gemessen v420 (Wirkung mal 1,7, Startwerte 0 bis 35) gegen v417, 11 außerhalb des Bands wie v417, Mittepartei über 30 Sitze 2019 bis 2020 in 6 statt 1 Läufen (jetzt im Bereich), Likud schwächer (2020 kleinster Wert 7,0 statt 10,8, Mitte 19,0 statt 18,0), Paare unter −60 in 11 statt 4 Regierungen (meist mit UTJ oder Meretz), 1483 s, 81,3 s je Lauf. Wegen der Paare nicht ohne Entscheidung in den Standard |
| FAM 2 | Wie sollen die kleinen Ressorts an den Likud kommen? | Echt 2015 hielt der Likud Kultur, Wissenschaft, Tourismus, Energie und Aliyah für sein Personal. Mit B wählt jede Partei nach Anspruch, UTJ nimmt Kultur, weil es das Budget will, der vermiedene Groll des Likud ist klein, weil seine Leute ohne Amt pragmatisch sind | B mit FX bleibt aus. Statt Groll den Rang zählen, ein Ressort ist dem Regierungsbildner so viel wert wie sein Wert in der Summe für den nächsten Kandidaten ohne Amt mal Bekanntheit, oder B ganz zurückstellen, weil der Standard ohne B die Regierung 2015 hält |
| FAM 3 | Woher soll 2019 die Bündelung auf zwei Listen kommen? | Die Knappheit des Rennens steht am Wahltag schon fast auf dem Höchstwert, ein Bündnis aus drei Listen (Hosen, Yesh Atid, Telem) kommt nie zustande, die Partei Ya'alon geht eher zu Kulanu | beim Ereignis Listen für die Partei Ya'alon die Chance zu regieren (294) mit dem führenden Herausforderer messen, sonst AMT_BETA über 1,0 erst nach einer Änderung der festen Prüfung mit Meretz |
| FAM 5 | Soll R3 (pragmatische Wähler belohnen die Chance zu regieren, nur im Wahlkampf gerechnet) in den Standard? | Mit dem Netz tritt Ra'am öfter allein an. v415 (alter Stand mit Netz, alle 4 Wochen) 8 statt 11 außerhalb des Bands, keine absurde Regierung, 1917 s. v421 (neuer Standard, alle 8 Wochen) 7 außerhalb des Bands, aber 3 Regierungen Likud mit der Vereinten Liste, toleriert von einer Liste mit Otzma, und 2127 s (113 s je Lauf), der seltenere Takt spart nichts | nein. R3 bleibt hinter dem Schalter. Die Rechenzeit sitzt in der Sondierung selbst, nicht im Takt, und die absurden Regierungen kommen zurück. Erst FAM 6 lösen, dann R3 nachmessen |
| FAM 6 | Soll eine Minderheitsregierung die Vereinte Liste aufnehmen, nur um eine Mehrheit zu haben? | Lauf 1 (v418). Yisrael Beiteinu mit Kulanu und Bennett regiert als Minderheit, der Likud toleriert. In der Nachverhandlung sagt die Vereinte Liste ja (+3,9), weil dort der Inhalt als Unterschied zählt (Regierung mit ihr gegen ohne sie, Entscheidung I zu v11) und sie ihr Koalitionsgesetz bekommt, beides gewollt. Der Kopf sagt +21,1, weil die Kosten der Minderheit (5 je fehlendem Sitz, Entscheidung V) Ärger der Wähler und Beziehungswert −100 überwiegen. Das Doc lässt den Computer eine Mehrheit suchen, sobald es eine gibt | nach dem Doc ist der Fall regelgerecht (Mehrheit vor Minderheit). Mein Vorschlag als Änderung am Doc, die Kosten der Minderheit nur für die Sitze zählen, die kein Tolerierer stellt, der schon mit Ja stimmt (hier deckte der Likud die Lücke). Dann sucht der Kopf in der Nachverhandlung eine Mehrheit nur, wenn seine Stütze fehlt. Gegenrede, ohne die Kosten bleiben Minderheiten länger stehen als echt (Bennett 2022 fiel nach dem Verlust der Mehrheit) |
| FAM 4 | Soll 300 (Empörung nur, wenn ein Gesetz den Stand vom Milieu weg bewegt) in den Standard? | Das Doc meint mit verhasstem Gesetz eines, das gegen das Milieu geht. Der Code empörte auch bei Gesetzen auf das Milieu zu. Gemessen wenig Wirkung am Wahltag, aber Rotation 2 statt 9 und 10 Läufe mit nur einer Wahl 2019 bis 2022 | ja als Berichtigung. Zweite Messung v419 (Startwerte 100 bis 135, neuer Standard plus 300) gegen v418, 10 statt 11 außerhalb des Bands, Rotation 8 von 36 im Bereich, Wahlen 2019 bis 2022 im Band, UTJ gleich, 1501 s, 80,2 s je Lauf. Die Ausreißer in v411 waren also Zufall. UTJ danach über die Größe des Milieus prüfen (Anteil an den Wahlberechtigten 2019 gegen Quelle) |

### Schritt 2, Gegenprobe mit Startwerten 100 bis 135 (Stand 297 gegen ohne)

| Messung | Fassung | außerhalb des Bands | arabische Liste mit Likud, JH oder YB | arabische Liste als Partner | Paare unter −60 | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- |
| v413 | ohne 297 (KT_AUS=liste_max) | 12 | 1 (Juni 2020, Likud, Gantz und Yesh Atid, Vereinte Liste) | 1 | 2 | 1318 s, 71,9 s |
| v412 | mit 297 | 13 | 0 | 0 | 1 | 1359 s, 73,4 s |

Zusammen 72 Läufe. Mit 297 keine arabische Liste mit Likud, JH oder YB (ohne 4), arabische Liste als Partner 3 (alle Lauf 21 der ersten Reihe) gegen 5, außerhalb des Bands 22 gegen 23, Startwahl im Band, Likud ohne Einbruch (Mitte 2019a 22,5 gegen 24,5, kleinster Wert 15,0 gegen 13,5). Otzma und Tkuma tolerieren nie eine Regierung mit arabischer Liste. 297 bleibt im Standard.

## Schritt 4, Ra'am-Kette mit Netz (Startwerte 0 bis 35)

| Messung | Fassung | außerhalb des Bands | Läufe mit Ra'am allein (Wahl 2 bis 5) | Ra'am in Regierung | Paare unter −60 | Dauer, je Lauf, längster |
| --- | --- | --- | --- | --- | --- | --- |
| v409 | Netz | 11 | 2, 2, 2, 2 | 0 | (wie v402) | 1339 s, 72,8 s, 107 s |
| v415 | Netz, R3 0,2 nur im Wahlkampf | 8 | 2, 3, 5, 4 | 0 | 0 | 1917 s, 103,1 s, 173 s |
| v414 | Netz, R3, R5 | 8 | 2, 3, 5, 3 | 3 Regierungen 2025 (Ra'am toleriert Partei Netanyahu mit Ta'al, Hadash und Balad) | 2 (Partei Netanyahu mit Ta'al, Hadash und Balad, −100) | 3225 s, 175,5 s, 504 s |

Befund. R5 bringt gegen R3 allein keine weitere Spaltung, dafür eine absurde Regierung (Partei Netanyahu mit Hadash und Balad) und die doppelte Rechenzeit, verworfen. R3 nur im Wahlkampf (FAJ) senkt die Zahl außerhalb des Bands von 11 auf 8, Ra'am tritt öfter allein an, keine Regierung mit einem Paar unter −60. Kosten etwa 30 s je Lauf (Dauer 1917 s, 12 Minuten über 1200 s). Ra'am kommt weiter in keine Regierung, deshalb laufen FZ (verhasste Partei 60 bis 150, v416), Otzma über den Widerstand gegen Ra'am und die Strafe für Yamina 2022 ins Leere, solange Ra'am nie regiert. Frage FAM 5.

### FZ nachgemessen (verhasste Partei 60 bis 150, v416 gegen den neuen Standard v417, beide mit 297, 299, 301)

| Messung | außerhalb des Bands | Ra'am in Regierung | Otzma Sitze Mitte, Wahl 3 bis 6 (Läufe ohne) | Bennett Sitze Mitte, Wahl 2 bis 5 | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- |
| v417 Standard | 11 | 0 | 6,5 (11), 6 (11), 6 (13), 9 (10) | 10, 12, 11, 13 | 1333 s, 71,9 s |
| v416 FZ | 8 | 1 (2025, Gantz und Yesh Atid, Ra'am, Likud) | 6 (9), 6 (14), 11 (9), 7 (9) | 10, 14, 13,5, 14 | 1297 s, 71,1 s |

Befund. Ra'am regiert auch mit FZ nur einmal in 36 Läufen, die Wirkung auf Otzma bleibt im Rauschen, Bennett wird nicht schwächer (die Strafe für Yamina 2022 entsteht nicht). FZ bleibt zurückgestellt, Otzma über den Widerstand gegen Ra'am und Yamina 2022 hängen daran, dass Ra'am regiert.

## Neuer Standard (297, 299, 301), v417 Startwerte 0 bis 35

11 außerhalb des Bands (v402 11), Startwahl im Band, keine arabische Liste mit Likud, JH oder YB, Ra'am in 3 bis 6 Läufen ab der zweiten Wahl allein, 4 Regierungen mit einem Paar unter −60 (Meretz mit UTJ, Meretz mit Bennett und Regev, Zehut mit UTJ). Dauer 1333 s, 71,9 s je Lauf, längster 117 s, 7,19 Wahlen. Feste Tests grün (12). Startwerte 100 bis 135 (v418) folgen.

### Neuer Standard, Startwerte 100 bis 135 (v418)

11 außerhalb des Bands, Startwahl im Band, Dauer 1400 s, 75,8 s je Lauf, längster 120 s, 7,61 Wahlen. Eine Regierung mit arabischer Liste (Lauf 1, März 2020, Yisrael Beiteinu mit Kulanu und Bennett als Kopf, Gantz und Yesh Atid, Vereinte Liste, Likud toleriert).

Zerlegung (uebergabe/diag/nv_vl_lauf.py, Lauf 1 nachgespielt). Die Vereinte Liste kommt über die Nachverhandlung. Ihre Summe mit ihrem Koalitionsgesetz Mietrecht ist +3,9, die des Kopfs +21,1, die von Gantz und Yesh Atid +18,2. Der Kopf führte eine Minderheitsregierung, die Kosten der Minderheit (5 je fehlendem Sitz, Entscheidung V) wiegen mehr als Ärger der Wähler und Beziehungswert −100 zusammen. Frage FAM 6.

## Abschluss

| Punkt aus dem Folgeauftrag | Stand |
| --- | --- |
| 1 FAH, FAI | FAH Standard (296), FAI wie gebaut |
| 2 FAE | an der Quelle geeicht, Faktor bleibt 1, 297 Standard (gemeinsame Liste, Mitglied mit dem meisten Ärger), Nachverhandlung rechnet denselben Ärger. Gantz 2020 offen (FAM 1), Rest über die Erweiterung (FAM 6) |
| 3 FAG und B | gemessen, Gegenproben fallen, B bleibt aus (FAM 2) |
| 4 FAK und Ra'am-Kette | 299 Standard. R5 verworfen (absurd, doppelte Rechenzeit), R3 bleibt aus (FAM 5), FZ zurückgestellt, Otzma und Yamina 2022 hängen daran, dass Ra'am regiert |
| 5 FAD | 301, Linie −60 bei Listen und Räten gestrichen (griff nie) |
| 6 FAL | Knappheit nahe Höchstwert, kein Bündnis aus drei Listen (FAM 3) |
| 7 UTJ | Ursache der steigenden Beteiligung geklärt (Empörung ohne Verdruss, Abweichung bei Gesetzen auf das Milieu zu), 300 hinter Schalter (FAM 4), UTJ bleibt bei 6 Sitzen |

Dauer des neuen Standards 1333 s (Startwerte 0 bis 35, 71,9 s je Lauf) und 1400 s (100 bis 135, 75,8 s je Lauf).
