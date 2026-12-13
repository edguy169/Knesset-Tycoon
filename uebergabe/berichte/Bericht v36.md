# Bericht v36 (13. Dezember 2026, Folgeauftrag zu Bericht v35, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v392 mit 295, Stand 6ef0356, Messungen bis v399 in Bericht v35 |
| Jetzt | Standard v392 mit 295 und 296 (FAH), feste Tests grün |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 301, Fragen ab FAM, Problemliste ab 74 |
| Messkette | v402 Standard, v404 bis v406 FAE, v407 und v408 FAG, v409 FAK, feste Tests FAK, v410 FAD, v411 Schritt 7 (Werkzeug kette97 bis kette102) |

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
