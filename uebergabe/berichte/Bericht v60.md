# Bericht v60 (20. Dezember 2026, Folgeauftrag zu Bericht v59)

**Stand für den Großlauf.** Nein. Der Gesamtlauf G8 (G7 mit 396, 397 und Yesh Atid nach Shinui, 398) hält den Likud im Rahmen, 12 von 12 feste Tests sind grün, Absurdes ok. Blau-Weiß liegt bei 27 (Ziel ab 30), die Haredim an den Tagen bei 13, nach Reihenfolge der Wahlen bei 14. Mit dem Vorschlag 399 (Rabbiner bei Listen wie Rat) kommen die Haredim auf 14 bis 15 und ihr Stimmenanteil 2019a auf 11,7 %, die Sitze bleiben unter 16, Blau-Weiß fällt auf 26. Standard unverändert, Fragen FDN und FDO.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert (366, 367, 370, 371) |
| Entscheidungen eingetragen | 393 bleibt, FDM 396 ja (395 nein), FDL 394 nein, statt dessen 397 |
| Neu hinter Schaltern | 397 Verzicht als normales Angebot in jeder Runde (KT_AN=verzicht_runde, entschieden), 398 Yesh Atid nach Shinui (KT_AN=ya_shinui), 399 Rabbiner bei Listen wie Rat (KT_AN=rabbiner_liste, FDN) |
| Messungen | G7 mit 396 und 397 (s571, Eichung aus s570, v786/v787, 72). G8 = G7 mit 396, 397, 398 (s572 eigene Eichung, v788/v790, 72). G7 mit 396, 397, 399 (s573, v789, 36) |
| Feste Tests | G8 12 von 12 grün (test_spiel_2015 15 von 20, Meretz 3,6 %). test_richtung mit 398 grün |
| Proben | yachad_probe.py auf G7 mit 396 und 397 (6 Läufe), yo58.py, abgang58.py, gantz_frist58.py |
| Nächste Nummer | Änderung 400, Frage FDP, Problemliste 190, Bericht v61 |

Nachtrag 1 zu v58 v2 lag mir nicht vor. Punkt 3 ist nach der Beschreibung im Folgeauftrag zu v59 gebaut.

## Zieltabelle (Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022)

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl ab 2019 | Blau-Weiß | Haredim an den Tagen | Haredim nach Reihenfolge | Stimmen Haredim 2019a | Traditionelle Likud / Blau-Weiß | Otzma ohne Sitz | Band | Absurdes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 16 / 16 / 16 / 16 / 18 | | | 47 bis 55 / 22 bis 39 | höchstens 9 | 12 / 12 | ok |
| G7 (v59) | 36,5 / 33,5 / 33 / 34 / 34 und 35 / 33 / 33 / 33 / 33 | 2 | 65 / 56 / 52,5 | 31 | 12 / 12 / 12,5 / 13 / 13,5 (Hälfte) | 13 | 10,4 % | 56,3 / 21,4 | 16 / 15 | 10 / 10 | ok / ok |
| G7 mit 396 und 397 | 34 / 31,5 / 32 / 31,2 / 32 und 34 / 32 / 30,5 / 31 / 30 | 4 | 63 / 56,5 / 55 | 28 | 13 / 13 / 13 / 13 / 14 (Hälfte) | 14 | 10,8 % (Hälfte) | 53,9 / 18,5 | 21 / 15 | 10 / 11 | ok / ok |
| **G8 (mit 398)** | **34,5 / 32 / 32,5 / 32,5 / 33 und 33,5 / 31,8 / 31,5 / 33 / 31** | 3 | 61 / 55 / 53 | **27** | 13 / 12 / 13 / 13 / 13,5 | 14 | 10,8 bis 11,0 % | 54,5 / 18,4 | 17 / 18 | 9 / 10 | **ok / ok** |
| G7 mit 396, 397, 399 (36) | 35 / 31 / 31 / 31 / 31 | 1 | 63 / 60 / 57 | 26 | **14 / 14 / 15 / 14 / 15** | 14,5 / 14 / 15 | **11,7 %** | 55,2 / 20 | 16 | 10 | ok |

Weitere Punkte G8. Startwahl ok. Traditionelle Haredim 6,8 %. Zwei größte an den Tagen 55,5 / 56 / 53 / 52 / 51. Gantz erste Umfrage allein 11 (Anker 12 bis 15), Höchstwert allein 27,5 (G7 31, Anker 19 bis 24). Liste Gantz mit Yesh Atid 52 von 70 Läufen (FDJ). Frühe Wahl bei Block ab 61 14 von 64. Regierung ohne Likud 3 von 36 je Hälfte (Grenze 10 %). Säkulares Zentrum Likud 10,9 %. Stimmen unter der Hürde 2019a rechts 0,6, Mitte-links 0,9 % (Hälfte v788).

## 1 Verzicht gegen Zusage als normales Angebot (397)

Gebaut wie entschieden, 394 bleibt hinter seinem Schalter. In jeder Runde vergleicht eine Partei, die allein klar unter der Hürde liegt, den besten Verzicht (Wert mal Erfolgschance) mit dem Wert ihrer Liste (Summe, darin das Risiko an der Hürde). Eine Partei allein nimmt ein Listenangebot nur an, wenn es mehr wert ist als der Verzicht. Die Erfolgschance ist die Chance, dass der Partner mit dem verdeckten Wert zusagt, sein Zuwachs an Wählern kommt aus dem Wählermodell wie beim Verzicht bisher.

| G8 (72), erste Wahl ab 2019 | Yachad | Otzma |
| --- | --- | --- |
| Sitz | 52 (darunter mit Shas oder UTJ 20, mit Otzma und Tkuma, auch mit Jüdischem Heim, 16, mit Kulanu und Yisrael Beiteinu 7) | 37 (mit Jüdischem Heim und Tkuma, auch mit Yachad oder Bennett) |
| tritt an und scheitert | 12 | 5 |
| Verzicht gegen Zusage | 0 | 16 (darunter für Shas) |
| Auflösung | 7 | 5 |

| Partei, G8 (72), 1. / 2. / 3. Wahl ab 2019 | Sitz | scheitert | Verzicht | Auflösung | Anschluss |
| --- | --- | --- | --- | --- | --- |
| Hatnua | 5 / 27 / 27 | 12 / 12 / 7 | 10 / 8 / 13 | 1 / 2 / 2 | |
| Zehut | 2 / 3 / 4 | 7 / 50 / 46 | 5 / 4 / 2 | 49 / 8 / 5 | |
| Kulanu | 66 / 62 / 63 | 5 / 7 / 3 | 0 / 0 / 1 | 1 / 0 / 0 | 0 / 4 / 1 |
| Partei Bennett | 26 / 25 / 24 | 17 / 17 / 9 | 4 / 4 | 11 / 1 | 0 / 2 |

Echt (Bericht v59, Abschnitt 2). Hatnua löste sich im Februar 2019 auf, Yachad verzichtete im März 2019 für UTJ, Zehut im September 2019 gegen ein Ministeramt, Kulanu schloss sich vor September 2019 dem Likud an, Otzma trat im April 2019 mit Jüdischem Heim und Tkuma an und im September 2019 allein (1,88 %, gescheitert). Mit 397 verzichtet Hatnua an der ersten Wahl ab 2019 in 10 Läufen (G7 2), Otzma in 16 (G7 10). Otzma ohne Sitz 2019a G8 17 und 18 (G7 16 und 15), weil Auflösungen als ohne Sitz zählen.

## 2 Restliche Sitze der Haredim

a) Quellen. Ultraorthodoxe wählten 2019 bis 2022 sehr geschlossen Shas und UTJ.

| Wahl | Ort oder Gruppe | UTJ | Shas | andere |
| --- | --- | --- | --- | --- |
| April 2019 | alle Haredim (IDI, Malach) | zusammen etwa 90 % | | etwa 10 % (Likud, Union der rechten Parteien) |
| April 2019 | Bnei Brak | 61 % | 25 % | Likud 5 %, alle übrigen unter der Hürde |
| April 2019 | Modiin Illit | 80 % | 17 % | Blau-Weiß 0,1 % |
| April 2019 | Beitar Illit | 63 % | 26,5 % | |
| 2021 | alle Haredim (IDI) | 60 % | 29 % | Religiöser Zionismus 4 %, Likud 3 %, übrige 4 % |
| 2021 | Beitar Illit | 59,8 % | 27,6 % | Religiöser Zionismus 9,9 % |
| 2021 | Elad | 36 % | 47,4 % | Religiöser Zionismus 10,5 % |
| 2022 | alle Haredim (IDI) | 58 % | 28 % | Religiöser Zionismus mit Otzma 7 %, Likud 4 % |

Nationaler Rand (Hardal). In Kfar Chabad wählten im April 2019 56 % die Union der rechten Parteien und 19 % UTJ. Wachstum. Die Wähler von UTJ stiegen von 3,3 % der Bevölkerung 1992 auf 5,9 % (INSS 2022). Im Spiel steigt der Anteil der Ultraorthodoxen an den Stimmen von 9,7 % (2015) auf 10,4 % (2019) und 11,1 % (2022), Beteiligung 80 %.

b) Im Spiel (yachad_probe.py auf G7 mit 396 und 397, 6 Läufe, erste Wahl ab 2019). Die Hauptströmung der Ultraorthodoxen wählt zu 94 bis 96 % Shas und UTJ, außer wenn Yachad auf einer Liste ohne Rat steht (Jüdisches Heim, Kulanu, Otzma). Dann nimmt Yachad 15 % der Ultraorthodoxen über seinen Rabbiner auf diese Liste mit (ohne Rabbiner 3,8 %, ohne Bindung an Yachad 15,8 %, Kandidat und Kerninteressen ohne Wirkung). Der nationale Rand (6 %) wählt zu 50 bis 60 % rechte Listen, wie Kfar Chabad. In G8 sitzt Yachad an der ersten Wahl ab 2019 in 23 von 72 Läufen auf einer Liste ohne Rat in der Knesset, in 6 weiteren scheitert die Liste Otzma mit Yachad. Mit 396, 397 und 398 verschwindet Yachad öfter oder geht zu Shas und UTJ (Sitz mit Shas oder UTJ 20), aber nicht immer.

c) Kein Fehler gegen das Doc. Daten passen zu den Quellen (Geschlossenheit, Beteiligung, Wachstum). Eine Regel, Vorschlag 399 (Frage FDN). Mit 399 steht Yachad nie mehr auf einer Liste ohne Rat, die Stimmen der Haredim liegen 2019a bei 11,7 % (G8 10,8 bis 11,0 %), die Sitze an den Tagen bei 14 / 14 / 15 / 14 / 15. Dass die Sitze trotzdem unter 16 bleiben, liegt an den verfallenen Stimmen. Echt verfielen im April 2019 mindestens 5,9 % (Neue Rechte 3,22, Zehut 2,7), im Spiel 2019a nur etwa 1,5 bis 2,6 % (rechts 0,6 bis 1,7, Mitte-links 0,9). Mit mehr verfallenen Stimmen ist jeder Prozentpunkt mehr Sitze wert (Problemliste 188).

## 3 Yesh Atid als Fortsetzung von Shinui (398)

Shinui trat 1999 (6 Sitze), 2003 (15) und 2006 (0,1 %, gescheitert) an, danach nicht mehr. Nach FDA zählt diese Wahlgeschichte für Yesh Atid mit, mit Yesh Atid 2013 vier Wahlen, Deckel der Bindung 0,68 statt 0,25, Startbindung an 2015 geeicht (s572). Gemessen auf G7 mit 396 und 397 (36 Läufe, v788) gegen ohne (v786).

| | ohne 398 | mit 398 | Anker |
| --- | --- | --- | --- |
| Yesh Atid vor der Gründung der Partei Gantz | nicht ausgewertet | 10 | |
| Yesh Atid kurz vor dem Ereignis Listen | nicht ausgewertet | 9 | |
| Partei Gantz gegründet | 34 von 36 | 36 von 36 | |
| Gantz erste Umfrage allein | 14 | 11 | 12 bis 15 |
| Gantz Höchstwert allein im ersten halben Jahr | 33,5 | 26 | 19 bis 24 |
| Liste Gantz mit Yesh Atid an der Wahl | 26 von 34 | 26 von 36 | |
| Blau-Weiß | 28 | 30 (72 Läufe G8 27) | ab 30 |
| Startwahl, test_richtung | ok, grün | ok, grün | |

Die Wähler von Yesh Atid bleiben bis zur gemeinsamen Liste weitgehend bei Lapid (9 bis 10 Sitze). Gantz steigt allein weniger hoch (über 24 in 19 statt 25 Läufen), der Höchstwert kommt näher an den Anker. Ohne gemeinsame Liste bleibt die Partei Gantz kleiner (23 statt 28 Sitze). Zielrahmen gehalten, deshalb in G8.

## 4 Gesamtlauf, Standard, Großlauf

a) G8 siehe Zieltabelle. b) Nicht erfüllt, Blau-Weiß 27 und Haredim 13 bis 14. Nichts in den Standard. c) Beste Fassung G8, mit 399 die Haredim näher am Band. Lücken siehe Fragen. d) Ein Gesamtlauf der festen Tests auf G8, 12 von 12 grün. e) Für die Runde nach dem Großlauf vorgemerkt. Zwei größte an der 2. und 3. Wahl ab 2019 (G8 55 / 53, Ziel ab 62), Likud unter 12 (G8 3 von 72), Gantz allein über dem Anker (G8 27,5, FDJ), Russischsprachige (FDK), Likud im Säkularen Zentrum (10,9 %), dazu Otzma ohne Sitz (17 und 18), verfallene Stimmen (188), Zehut (186).

## Fragen

```
FDN Rabbiner bei Listen (399). Yachad nimmt über seinen Rabbiner 15 % der Ultraorthodoxen auf jede Liste mit, auf der es steht. In G8 steht Yachad an der ersten Wahl ab 2019 in 23 von 72 Läufen auf einer Liste mit Kulanu, dem Jüdischen Heim oder Otzma, diese Stimmen fehlen Shas und UTJ. Vorschlag, eine Partei mit eigenem Rabbiner bindet sich bei Listen wie eine Partei mit Rat (nur mit Rat oder Rabbiner, Ergänzung zu 212). Vorbild Rabbi Mazuz, der 2019 die Liste mit dem Jüdischen Heim ablehnte. Gemessen (36 Läufe): Haredim 14 / 14 / 15 / 14 / 15, Stimmen der Haredim 2019a 11,7 %, Likud im Rahmen, Absurdes ok, Blau-Weiß 26. Vorschlag ja, in G9.

FDO Blau-Weiß unter dem Rahmen. G7 31, mit 396 und 397 28, G8 27, mit 399 26. 396 hält Traditionelle bei Shas, von denen ein Teil vorher über den Bonus für das Amt zu Blau-Weiß ging (Traditionelle Blau-Weiß 18 statt 21 %, Ziel 22 bis 39). Vorschlag, G9 (G8 mit 399) rechnen und Blau-Weiß dort zerlegen (Traditionelle, Peripherie, Russischsprachige, Teil des Nutzens), bevor eine Regel geändert wird. Den Haredim fehlen dann noch 1 bis 2 Sitze, die an den verfallenen Stimmen hängen (Problemliste 188).
```

## Quellen

- Jerusalem Post, April 2019, Bnei Brak, Modiin Illit, Beitar Illit, Kfar Chabad, https://jpost.com/israel-elections/which-israeli-cities-voted-for-netanyahu-which-for-gantz-586390
- Jerusalem Post, April 2019, etwa 90 % der Haredim für Shas und UTJ (IDI, Malach), https://m.jpost.com/israel-elections/election-results-show-haredi-public-voted-overwhelmingly-for-their-parties-586919
- IDI, Wahl 2021 nach religiöser Selbstzuordnung, https://en.idi.org.il/articles/39417
- IDI, Wahl 2022 nach religiöser Selbstzuordnung, https://en.idi.org.il/articles/64807
- Israel National News, 2021 Bnei Brak, Beitar Illit, Elad, https://www.israelnationalnews.com/news/299119
- INSS, Wählerschaft 2022, https://www.inss.org.il/wp-content/uploads/2022/12/No.-1664.pdf
- IDI, Shinui, https://en.idi.org.il/israeli-elections-and-parties/parties/shinui
- Wikipedia, Shinui, https://en.wikipedia.org/wiki/Shinui
- Wikipedia, Yachad, https://en.wikipedia.org/wiki/Yachad_(political_party)
- Jewish News (Times of Israel), Neue Rechte April 2019, https://jewishnews.timesofisrael.com/right-wing-politicians-naftali-bennett-and-ayelet-shaked-fail-to-get-elected/
- Wikipedia, Zehut, https://en.wikipedia.org/wiki/Zehut

## Abschluss

Commits auf fable bis zum Commit dieses Berichts. Bericht und Problemliste in Drive.
