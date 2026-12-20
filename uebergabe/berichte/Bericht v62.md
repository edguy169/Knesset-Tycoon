# Bericht v62 (20. Dezember 2026, Folgeauftrag Opus zu Bericht v61 v2 mit Nachtrag 1)

**Stand für den Großlauf.** Ja, Commit 4585aa2 auf fable. G10 (G9 mit 401 zweite Fassung und 403) hält den Likud im Rahmen (an keiner Wahl unter 29), Blau-Weiß liegt bei 30, die Haredim treffen an der ersten Wahl ab 2019 die Stimmen (11,6 %, echt 11,8), Absurdes ist ok, und die festen Tests sind 12 von 12 grün, auch auf einer sauberen Kopie ohne Schalter. Offen bleiben Zehut (löst sich an der ersten Wahl ab 2019 meist auf), der Einbruch von Yesh Atid in der Woche der Gründung der Partei Gantz und die Haredim an der 2. und 3. Wahl. 404 (Größe des Flügels nach der Rechnung) ist gemessen und bleibt aus. Fragen FDT und FDU.

| | |
| --- | --- |
| Zweig | fable |
| Standard | G10, Commit 4585aa2 (kern/__init__.py, Eichung s582), Liste der Regeln in doc_aenderungen, Eintrag „Standard G10“ |
| Entscheidungen eingetragen | zu v61 (402 ja, 400 bleibt, 401 zweite Fassung ja, FDQ und FDR nein, FDS eine Runde), 403 ja (Nachtrag 1) |
| Neu | 403 Startbindung des Flügels Nationalliberale (entschieden, im Standard), 404 Größe des Flügels nach der Rechnung (hinter KT_ZEHUT_FL_GROESSE, aus) |
| Messungen | G10 (s582, v797/v800, 72). G10 mit Bonus für das Amt zwischen den Wahlen 0 (v798, 36). G10 mit Neuheitsbonus in allen Milieus (v799, 36). 404 Durchgang 1 (s583, v802, 36) und Durchgang 2 (s584, v801, 36). Proben ya_teile62, gruendung62, nl62, zehut_rate62 |
| Feste Tests | Standard 12 von 12 grün (test_spiel_2015 17 von 20, Meretz 3,56 %), Gesamtlauf auf sauberer Kopie nach dem Commit |
| Nächste Nummer | Änderung 405, Frage FDV, Problemliste 206, Bericht v63 |

## Zieltabelle

Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022, Haredim als Stimmen an der 1. / 2. / 3. Wahl ab 2019, Yesh Atid als Sitze in den Umfragen je Halbjahr 2016 bis 2018 (Mitte).

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl | Blau-Weiß | Haredim Stimmen | Traditionelle Likud / Blau-Weiß | Gantz erste Umfrage / Höchstwert allein | Yesh Atid 2016 bis 2018 | Zehut an der 1. Wahl ab 2019 | Otzma ohne Sitz | Absurdes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 11,8 / 13,5 / 13,7 | 47 bis 55 / 22 bis 39 | 12 bis 15 / 19 bis 24 | 16 bis 29 | tritt an, 2,73 %, scheitert | höchstens 9 | ok |
| G9 (v61) | 34 / 31 / 31 / 34 / 31,5 und 33 / 30 / 30 / 31 / 29,7 | 1 | 61 / 55 / 52 | 26 | 11,6 / 11,6 / 11,6 | 53,8 / 17,8 | 11 / 27 | 10 bis 11 | Auflösung 57 von 72 | 15 / 14 | 1 von 72 |
| **G10 = Standard (72)** | **33 / 31 / 29,5 / 31,5 / 31 und 31,5 / 31 / 30 / 31 / 31** | 4 | 56,5 / 55 / 51,5 | **30** | **11,6 / 11,7 / 11,6** | 53,7 / 16,9 | 11 / 24,5 | 15,4 bis 18,7 | Auflösung 54, Sitz 6, scheitert 10 | 11 / 16 | **ok / ok** |
| G10, Bonus für das Amt zwischen den Wahlen 0 (36) | 33,5 / 29 / 30,5 / 31 / 31 | 4 | 61,5 / 58,5 / 57 | 31 | 11,5 / 11,5 / 11,4 | 54,8 / 18,1 | 13 / 29 | 14,6 bis 15,8 | | 13 | ok |
| G10, Neuheitsbonus in allen Milieus (36) | 23,9 / 18,2 / 24,1 / 28 / 28,9 | 0 | 67 / 55 / 55 | 27 | 10,5 / 11,7 / 12,3 | 38,7 / 43,9 | 33 / 50 | 15 bis 18 | | 22 | ok |
| 404 Durchgang 1 (36) | 34 / 33 / 32 / 32 / 32 | 6 | 57,5 / 53 / 49,5 | 25 | 11,5 / 11,1 / 11,4 | 54,2 / 8,6 | 11 / 16 | | tritt an 20, Mitte 4,4 %, Sitz 9 | 17 | ok |
| 404 Durchgang 2 (36, test_richtung rot) | 33,5 / 32 / 28,5 / 30,5 / 29 | 4 | 56,5 / 53 / 52 | 29 | 11,2 / 10,9 / 11,5 | 53,1 / 15,9 | 11 / 26 | | tritt an 27, Mitte 3,9 %, Sitz 19 | 19 | ok |

Weitere Punkte G10. Startwahl ok. Regierung ohne Likud 7 von 72. Liste Gantz mit Yesh Atid 42 von 68, Yesh Atid beim Ereignis Listen 5,1 % mit Liste und 3,2 % ohne. Gantz allein im ersten halben Jahr über 24 in 34 von 68 Läufen. Säkulares Zentrum Likud 13,0 %. Zionistische Union in den Umfragen 14,1 Sitze (2016) bis 10,6 (Ende 2018). Likud in den Umfragen 2016 bis 2018 28,2 bis 30,6 Sitze.

## 1 Yesh Atid

a) 2015 bis 2018 gegen die Umfragen (Sitze, Mitte je Halbjahr, echt Spanne der Umfragen auf Wikipedia).

| Halbjahr | G9 | G10 | echt |
| --- | --- | --- | --- |
| 2016 H1 | 10 bis 11 | 15,4 | 16 bis 24 |
| 2016 H2 | | 17,4 | 21 bis 27 |
| 2017 H1 | | 18,3 | 22 bis 29 |
| 2017 H2 | | 18,6 | 14 bis 27 |
| 2018 H1 | | 18,7 | 16 bis 27 |
| 2018 H2 | | 17,7 | 11 bis 20 |

G10 liegt am unteren Rand, 2016 H2 und 2017 H1 darunter. Zerlegung des Nutzens (ya_teile62.py, Läufe 0 und 3, Stimmen im Land und im Säkularen Zentrum, Yesh Atid und Zionistische Union, jeweils ein Teil abgeschaltet).

| Probe (Lauf 0, Juni 2017) | Yesh Atid Land / Zentrum | Zionistische Union Land / Zentrum |
| --- | --- | --- |
| mit allem | 9,9 / 27,4 | 12,0 / 22,5 |
| ohne Kandidat (Lapid) | 9,7 / 26,7 | 12,4 / 22,5 |
| ohne Bindung (398) | 12,2 / 28,2 | 10,6 / 25,1 |
| ohne Laune und Themen | 9,9 / 26,8 | 12,1 / 24,0 |
| ohne Ausgangswert | 9,5 / 27,0 | 11,5 / 22,2 |
| ohne Bonus für das Amt zwischen den Wahlen | 10,3 / 28,1 | 11,5 / 21,0 |
| ohne Kerninteressen | 10,1 / 26,9 | 11,8 / 22,4 |

Kein Teil hebt Yesh Atid um mehr als 2,5 Punkte. Am meisten kostet die Bindung, sie hält Wähler bei der Zionistischen Union und anderen Parteien von 2015. Der Bonus für das Amt zwischen den Wahlen (0,5) geht an die Zionistische Union als Führende des Lagers. In Lauf 3 bringt er ihr 2018 3,4 Punkte (14,9 gegen 11,5), Yesh Atid verliert 1,4. Lapid selbst trägt kaum. Die Zionistische Union unter Herzog und Gabbay hält das Zentrum mit 21 bis 34 %, zusammen mit Meretz (21 bis 25 %) bleibt Yesh Atid dort bei 23 bis 28 %. Echt lag Yesh Atid 2017 vor der Zionistischen Union (Beispiel Teleseker 5. Januar 2017 Likud 22, Yesh Atid 26). Der Bonus für das Amt zwischen den Wahlen steht als Frage FDT.

b) Woche der Gründung der Partei Gantz (gruendung62.py, Läufe 12 und 0, G10 ohne 403, Stimmen in %).

| Probe (Lauf 12) | Yesh Atid Land / Zentrum | Gantz Land / Zentrum |
| --- | --- | --- |
| Woche vor der Gründung | 8,4 / 26,7 | |
| Woche der Gründung, mit allem | 3,6 / 7,8 | 10,8 / 37,0 |
| ohne Neuheitsbonus | 6,9 / 22,9 | 4,0 / 6,0 |
| ohne Bonus für das Amt | 3,8 / 8,1 | 11,4 / 38,9 |
| ohne Bindung | 3,8 / 5,3 | 20,1 / 66,3 |
| ohne Kandidat | 3,3 / 7,0 | 11,3 / 37,5 |
| ohne Neuheitsbonus und Bonus für das Amt | 7,3 / 23,7 | 4,3 / 6,6 |
| 4 Wochen danach, mit allem | 2,9 / 6,8 | 18,4 / 52,0 |

Lauf 0 gleich (Yesh Atid 9,6 auf 4,7, ohne Neuheitsbonus 7,8). Den Einbruch macht der Neuheitsbonus (2,0). Er wirkt nur im Zielmilieu der Partei Gantz, und das ist allein das Säkulare Zentrum, also genau das Milieu von Yesh Atid. Dort nimmt Gantz in einer Woche zwei Drittel der Wähler von Yesh Atid. Ohne Neuheitsbonus verliert Yesh Atid nur ein Siebtel (26,7 auf 22,9). Der Satz aus v61, Yesh Atid verliere auch ohne Bonus die Hälfte, galt für den Bonus für das Amt (G8), nicht für den Neuheitsbonus. Echt im Januar 2019 Gantz 12 bis 15, Yesh Atid 9 bis 14, die Arbeitspartei verlor mehr. Im Spiel verliert die Zionistische Union in der Woche nur 0,7 Punkte.

Der Neuheitsbonus in allen Milieus (EI, früher aus) ist noch einmal auf G10 gemessen. Er überschießt weit (Gantz erste Umfrage 33, Höchstwert 50, Likud 2019b 18,2). EI bleibt aus.

c) Doc und Code. Keinen Widerspruch gefunden. Die Zielmilieus der Partei Gantz kommen nach dem Doc aus dem Chef (ziele_aus_chef), Gantz als Säkularer hat nur das Zentrum (Problemliste 90). Die Daten von Yesh Atid (398, Fortsetzung von Shinui) tragen ihre Quelle. Der Einbruch ist eine Lücke im Doc (wie verteilt sich der Neuheitsbonus einer Partei mit nur einem Zielmilieu), nicht ein Fehler. Problemliste 196, nach dem Großlauf.

## 2 Flügel Nationalliberale und Zehut

a) Vormessung (nl62.py, Lauf 0 nach der Startwahl, Anteil des Flügels je Partei in %, pragmatisch).

| Milieu | G9 vor 403, Zehut / Yisrael Beiteinu / Likud | G10 mit 403 | Bindung Yisrael Beiteinu vor / nach 403 |
| --- | --- | --- | --- |
| Säkulares Zentrum | 14 / 0 / 33 (Yesh Atid 33) | 18 / 0 / 43 | 0 / 0 |
| Säkulare Peripherie | 13 / 59 / 10 | 22 / 26 / 19 | 100 / 0 |
| Traditionelle | 22 / 25 / 26 | 22 / 24 / 32 | 18 / 15 |
| Russischsprachige | 11 / 37 / 40 | 15 / 14 / 56 | 100 / 1 |
| Nationalreligiöse | 20 / 11 / 46 | 21 / 12 / 48 | 5 / 5 |

Prinzipientreue und Kompromisslose des Flügels wählen nach 403 in Peripherie und bei den Nationalreligiösen zu 64 bis 88 % Zehut, bei den Russischsprachigen kompromisslos 94 %. Bei den Traditionellen bleiben Prinzipientreue und Kompromisslose bei Yisrael Beiteinu (86 und 90 %), ihre Bindung an Likud und Zehut steht dort auch nach 403 auf 0 (Problemliste 200).

b) Wie die Eichung der Startbindung die Zellen des Flügels setzte. Die Bindung wurde nach der Nähe auf die Parteien von 2015 verteilt, die nächste Partei jeder Zelle bekam 1,0. In Peripherie und bei den Russischsprachigen war das Yisrael Beiteinu. 400 gab Zehut die Hälfte der Bindung an den Likud, die aber fast 0 war. 403 setzt den Likud im Flügel auf die Obergrenze und jede andere Partei auf den kleinsten Wert der übrigen Flügel (Eintrag 403).

c) Quellen zu den Wählern von Feiglin und Zehut.

| Quelle | Befund |
| --- | --- |
| Wikipedia, Manhigut Yehudit und Likud-Vorwahl 2012 | Fraktion im Likud, Feiglin 2012 23 % der Stimmen |
| Jerusalem Post, September 2016 (Umfrage der Partei) | mögliche Wähler zu 45 % traditionell, 26 % säkular, nur 18 % religiös-zionistisch, 2015 zu 37 % Likud, 26 % Jüdisches Heim |
| Israel Hayom, März 2019 | Anhänger von Feiglin 2015 zu 15 % Yisrael Beiteinu, 14 % Shas, je 5 % Likud, Kulanu, Meretz |
| Al-Monitor, April 2019 | Kern rechts und religiös, nach Schätzung etwa eineinhalb Sitze aus der Mitte und von links |
| Amtliches Ergebnis April 2019 (zehut_orte.py, 744 Orte) | übrige Juden 2,42 %, Wähler nationalreligiöser Listen 9,98 %, Haredim 0,69 % |

Die Quellen stützen 403 (der Flügel kommt vor allem aus dem Likud, nicht aus Yisrael Beiteinu), zeigen aber auch Wähler von Yisrael Beiteinu und Shas bei Zehut.

d) Zehut nach 403 (G10). Nach der Startwahl 0,90 % (vorher 0,77). In den Umfragen 2016 bis 2018 fast nie über der Hürde (Mitte 0 Sitze, echt in den Umfragen der Medien erst im Februar 2019 zum ersten Mal über der Hürde, Jerusalem Post). An der ersten Wahl ab 2019 Auflösung in 54 von 72 Läufen, Sitz 6, scheitert 10. test_richtung grün. Likud nie unter 29 (Mitte), unter 12 in 4 Läufen. Ziel 2,7 % und antreten ist nicht erreicht.

Nachtrag 1, Größe des Flügels nach der Rechnung (404, Rechnung in doc_aenderungen).

| Milieu | Größe 223 | Durchgang 1 | Durchgang 2 |
| --- | --- | --- | --- |
| Säkulare Peripherie | 2 % | 2,3 % | 2,0 % |
| Traditionelle | 2 % | 10,2 % | 12,0 % |
| Russischsprachige | 2 % | 3,3 % | 3,9 % |
| Nationalreligiöse | 6 % | 17,8 % | 21,0 % |
| Säkulares Zentrum | 2 % | 2 % (keine Lösung, Teil für Zehut 0,2 bis 2 %) | 2 % |
| test_richtung | grün | grün | rot (prinzipientreue Nationalreligiöse Likud 32,9 vor Tkuma 28,0) |

Die übrigen Flügel geben anteilig ab wie in 223. Mit Durchgang 1 fallen drei unter die Quelle, Traditionelle Tauben 0,065 (Quelle 0,08), Kahanisten 0,085 (Startwert 0,12, an Otzma geeicht), Russischsprachige säkular-liberale Mitte 0,193 (Quelle 0,20). Mitte und Falken bleiben gleich.

Zehut mit 404 (Zieltabelle). Durchgang 1 tritt in 20 von 36 Läufen an, wo es antritt mit Mitte 4,4 % und Sitz in 9, Umfragen 2016 bis 2018 im Mittel 1,0 bis 1,5 Sitze. Durchgang 2 tritt in 27 an, Mitte 3,9 %, Sitz in 19. Beide machen Zehut stärker als echt (2,73 %, gescheitert) und kosten Blau-Weiß (25 und 29 statt 30), Durchgang 1 vor allem bei den Traditionellen (Blau-Weiß 8,6 statt 16,9 %). Der Rechenweg trifft also die Rate beim Ereignis Listen, aber nicht das Ergebnis an der Wahl, weil der größere Flügel auch Likud-nahe Wähler über das ganze Spiel hält. 404 bleibt aus, Frage FDU mit dem Flügel 223 und 400 zur Entscheidung.

## 3 G10 und Standard

a) G10 = G9 mit 401 zweite Fassung, 402 und 403, eigene Eichung (s582), 72 Läufe. Werte in der Zieltabelle. Liste Gantz mit Yesh Atid 42 von 68 (Yesh Atid beim Ereignis 5,1 % mit Liste, 3,2 % ohne). Zehut und der Flügel je Partei in Abschnitt 2.

b) G10 hält Likud und Blau-Weiß, die Haredim an der ersten Wahl nach Stimmen, 12 von 12 feste Tests, Absurdes ok. Deshalb alles in den Standard (Commit 4585aa2, „Stand für den Großlauf“). Im Standard 375 mit 364 und 386, 353, 378, 381, 382, 384, 385 mit Neuheitsbonus 2,0, 387, 388, 391, 392, 393, 396, 397, 398, 399, 400 mit 223 und der Berichtigung der Eichung, 401 zweite Fassung, 402, 403, Maßstab der Achse Sicherheit 2,67. Einzeln abschaltbar mit KT_OHNE, ganz mit KT_STANDARD=alt. 404 und der Bonus für das Amt zwischen den Wahlen 0 sind nicht drin.

c) Lücken im Standard, alle in der Problemliste. Zehut löst sich meist auf (199), Einbruch von Yesh Atid in der Woche der Gründung (196), Gantz allein über 24 in der Hälfte der Läufe (170), Haredim an der 2. und 3. Wahl (177), Duell 56,5 / 55 / 51,5 statt 70 / 65 / 69 (172), Eichung der Startbindung endet schlechter als sie anfängt (201, Fehler der Eichung s582 0,30 am Anfang, 0,72 am Ende, die Eichung am Wahltag trifft 2015 trotzdem).

d) Gesamtlauf der festen Tests auf einer sauberen Kopie des Commits ohne Schalter, 12 von 12 grün (test_spiel_2015 17 von 20, Meretz 3,56 %). Lauf 0 gleich dem Lauf 0 aus G10. Danach nur Doc und Auswertung geändert.

e) Problemliste v62 mit der Liste für die Runde nach dem Großlauf, darin die Haredim an der 2. und 3. Wahl.

## Fragen

FDT. Zwischen den Wahlen bekommt der Führende jedes Lagers in den Umfragen den halben Bonus für das Amt (Code 0,5). Das Doc sagt 0, Eintrag 33 ist seit langem offen. Gemessen mit 0 auf G10 liegt der Likud 2016 bis 2018 bei 24,8 bis 26,7 Sitzen (echt im Mittel 25,7, mit 0,5 sind es 28,2 bis 30,6), die zwei größten Listen kommen näher an echt (61,5 / 58,5 / 57), Blau-Weiß 31. Dafür steigt Gantz allein auf 29 (Anker 19 bis 24), Yesh Atid fällt auf 14,6 bis 15,8. Vorschlag, 0 nach dem Doc, aber erst nach dem Großlauf zusammen mit dem Höchstwert von Gantz (170).

FDU. Der Flügel Nationalliberale (223 mit 400 und 403) bringt Zehut nicht ans echte Ergebnis. Mit den Größen aus 223 löst sich Zehut an der ersten Wahl ab 2019 in 54 von 72 Läufen auf. Mit den Größen nach der Rechnung (404) tritt Zehut an, ist aber zu stark (4,4 % statt 2,7, Sitz in 9 von 36) und Blau-Weiß fällt auf 25. Der zweite Durchgang bricht test_richtung. Vorschlag, den Flügel wie im Standard zu lassen (223 Größen, 400, 403) und Zehut nach dem Großlauf über das Antreten statt über die Größe anzugehen (Zehut lag echt bis Februar 2019 in den Umfragen unter der Hürde und trat trotzdem an).

## Quellen

- Umfragen zur Wahl April 2019, https://en.wikipedia.org/wiki/Opinion_polling_for_the_April_2019_Israeli_legislative_election
- Manhigut Yehudit, https://en.wikipedia.org/wiki/Manhigut_Yehudit
- Zehut, https://en.wikipedia.org/wiki/Zehut
- Jerusalem Post, September 2016, https://jpost.com/Israel-News/Feiglin-to-take-advantage-of-Likuds-weakness-to-promote-his-new-party-467671
- Israel Hayom, März 2019, https://israelhayom.com/2019/03/24/today-on-the-israelections-program-moshe-feiglin
- Al-Monitor, April 2019, https://www.al-monitor.com/originals/2019/04/israel-benjamin-netanyahu-moshe-feiglin-cannabis-elections.html
- Jerusalem Post, Zehut erstmals über der Hürde, https://www.jpost.com/breaking-news/latest-poll-shows-likud-winning-election-feiglin-breaking-threshold-579373
- IDI, Zehut 2019 118.031 Stimmen, 2,7 %, https://en.idi.org.il/israeli-elections-and-parties/parties/zehut/
- Amtliches Ergebnis April 2019 je Ort, uebergabe/diag/echt/zehut_orte.py
