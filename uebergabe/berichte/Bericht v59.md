# Bericht v59 (19. Dezember 2026, Folgeauftrag zu Bericht v58 mit Nachtrag 2)

**Stand für den Großlauf.** Noch nicht. Der Gesamtlauf G7 (G6 mit 393) hält Likud und Blau-Weiß im Rahmen (Likud 36,5 / 33,5 / 33 / 34 / 34 und 35 / 33 / 33 / 33 / 33, Blau-Weiß 31), Absurdes ok / ok, feste Tests 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %). Der Blocker bleibt, die Haredim liegen an allen Wahlen 2019 bis 2022 bei 13 statt 16 bis 18. Yachad erklärt davon höchstens 1 bis 2 Sitze, der Hauptteil ist der Bonus für das Amt bei den Traditionellen. Zwei Vorschläge dazu gemessen. 395 bringt die Haredim ins Band, der Likud fällt auf 27,5 bis 30. 396 (genauer, je Wähler) hält Shas bei den Traditionellen wie 2015 und den Likud im Rahmen, die Haredim steigen aber nur auf 13 bis 14. Standard unverändert, Fragen FDM und FDL.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert (366, 367, 370, 371) |
| Entscheidungen eingetragen | FDH (391) ja, FDI (392) ja, FDG nein, FDJ Lücke mit Zählung, FDK Haredim jetzt. 393 nach Nachtrag 2 gebaut |
| Neu hinter Schaltern | 393 Liste klar unter der Hürde (KT_AN=liste_huerde, entschieden), 394 Verzicht als zweites Angebot (KT_AN=verzicht_angebot, FDL), 395 Partei mit Rat bekommt den Bonus des Stärksten (KT_AN=rat_bonus, FDM), 396 Wähler einer Partei mit Rat ohne Bonus (KT_AN=rat_treu, FDM) |
| Messungen | G6 mit 394 (s567, v778, 36). G7 = G6 mit 393 (s569, Eichung aus s563, 393 wirkt nicht auf die Startwahl, v781/v782, 72). G7 mit 395 (s568 eigene Eichung, v783, 36). G7 mit 394 (s569, v784, 36). G7 mit 396 (s570 eigene Eichung, v785, 36) |
| Feste Tests | G7 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %). test_richtung auf 395 und 396 grün |
| Proben | yachad_probe.py, nutzen_cf.py auf G6, abgang58.py, yo58.py, gantz_frist58.py, Spuren mit KT_DBG_LISTE=Yachad,Otzma |
| Nächste Nummer | Änderung 397, Frage FDN, Problemliste 187, Bericht v60 |

## Zieltabelle (Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022)

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl ab 2019 | Blau-Weiß | Traditionelle Likud / Blau-Weiß / Haredim | Säkulares Zentrum Likud | Haredim 2019a bis 2022 | Otzma ohne Sitz 2019a | rechter Block | Band | Absurdes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 47 bis 55 / 22 bis 39 / | Tel Aviv 19 | 16 / 16 / 16 / 16 / 18 | höchstens 9 | 56 / 55 / 58 / 52 / 64 | 12 / 12 | ok |
| G6 (v58) | 36,5 / 33 / 33,5 / 34 / 33 und 35 / 33 / 33 / 33 / 31,8 | 1 | 65,5 / 57 / 53 | 31 | 56,5 / 21,8 / 4,6 | 10,9 | 12 / 12 / 12 / 13 / 13,5 | 16 / 17 | | 12 / 11 | ok / ok |
| G6 mit 394 (36) | 37 / 34 / 34 / 34 / 34,5 | 0 | 65,5 / 59,5 / 56 | 28 | | | 13 / 12,5 / 13 / 13 / 13,5 | 11 | | 11 | ok |
| **G7 (G6 mit 393)** | **36,5 / 33,5 / 33 / 34 / 34 und 35 / 33 / 33 / 33 / 33** | 2 | 65 / 56 / 52,5 | **31** | 56,3 / 21,4 / 4,8 | 11,1 | 12 / 12 / 13 / 13 / 13 | 16 / 15 | 58 / 55,5 / 56 / 58 / 58 | 10 / 10 | **ok / ok** |
| G7 mit 395 (36, eigene Eichung) | 30,5 / 27,5 / 29 / 30 / 30 | 3 | 59 / 57 / 53 | 26 | 49 / 16,4 / 15,1 | 10,7 | **15,5 / 15 / 16 / 17 / 17** | 12 | 57,5 / 56 / 55,5 / 59 / 60 | 7 | ok |
| G7 mit 394 (36) | 37 / 34 / 34 / 33,5 / 34 | 1 | 65,5 / 59,5 / 54 | 29 | | | 13 / 12,5 / 13 / 13 / 13 | 12 | | 11 | ok |
| G7 mit 396 (36, eigene Eichung) | 34 / 31 / 32 / 31,5 / 31,8 | 1 | 64 / 60 / 54,5 | 29 | 54,2 / 19,1 / 8,2 | 12,4 | 13 / 13 / 13 / 13,5 / 14 (nach Reihenfolge 13,5 bis 15,5) | 21 | 57 / 55 / 56 / 57 / 58 | 10 | ok |

Weitere Punkte G7. Startwahl ok (Block 60 bis 62, jede Liste auf einen Sitz in 71 von 72). Netanyahu gestürzt 0. Zwei größte an den Tagen 63 / 61 / 57 / 54,5 / 51,5. Gantz erste Umfrage allein 12, Höchstwert allein 31 (bekannte Lücke, FDJ). Liste Gantz mit Yesh Atid an der Wahl in 49 von 71 Läufen. Frühe Wahl bei Block ab 61 10 von 66. Regierung ohne Likud 3 und 1 von 36 (Grenze 10 %, Problemliste 183). Russischsprachige an der ersten Wahl ab 2019 Likud 28,7, Blau-Weiß 28,7, Yisrael Beiteinu 30 % (Mittel, FDK nach dem Großlauf).

## 1 Yachad

a) Warum Yachad seine Wähler hält (yachad_probe.py, 6 Läufe G6, Gegenprobe am Wahltag, je ein Teil weg).

| Teil weg | Yachad bei den Ultraorthodoxen 2015 | an der ersten Wahl ab 2019, wenn Yachad antritt |
| --- | --- | --- |
| gerechnet | 14,6 % | 15 bis 25 % |
| ohne Rabbiner (Mazuz) | 0 % | 3 % |
| ohne Bindung an Yachad | 11,6 % | 14,6 bis 21,8 % |
| ohne Bindung insgesamt | 32 % | 35 bis 51 % |
| ohne Ausgangswert von Yachad | 17 % | gleich |
| ohne Kandidat, ohne Kerninteressen | 14,6 % | gleich |

Die Hauptströmung der Ultraorthodoxen folgt dem Rat. Yachad zählt dafür als Partei mit geistiger Führung, weil Yishai einen eigenen Rabbiner hat (Doc Rabbiner, Startdaten Yachad „Yishai bringt Rabbi Meir Mazuz als eigenen Rabbiner mit“, Quelle Wikipedia Yachad). Ohne den Rabbiner wählt sie Yachad nicht. Die Bindung an Yachad ist klein (0,2 und 0,1), der Ausgangswert ist negativ (−3,1 im Jahr 2015, das Modell hält Yachad also eher für zu stark) und klingt nach 381 schnell ab. Yachad allein liegt an der ersten Wahl ab 2019 bei etwa 1,3 bis 2,6 %, die Liste mit Otzma bei 1,6 bis 2,5 % (Spur, Chance zu scheitern 70 bis 87 %).

b) Gegen Quellen. 2015 mit Otzma 2,97 %, keine Sitze. Eine Umfrage 2015 fand, dass nur 12 % der Wähler Yishais früher Shas gewählt hatten, 16 % das Jüdische Heim, 33 % sind Aschkenasen. nach 2015 in einer Umfrage für Kanal 2 1,9 %, im Januar 2019 bei Kanal 12 unter der Hürde. Im Februar 2019 drängte Netanyahu auf eine Liste mit Otzma, Jüdischem Heim und Tkuma, Rabbi Mazuz lehnte ab, Yachad wollte allein antreten. Am 27. März 2019 zog Yachad zurück und warb für UTJ gegen eine Zusage. Im September 2019 trat Yachad nicht an. Die Stärke von Yachad im Spiel passt also zu den Quellen, falsch ist der Ablauf, die alte Liste mit Otzma bleibt zusammen.

c) Ereignis Listen an der ersten Wahl ab 2019 (Spur Lauf 5 und 12, G6). Die alte Liste Yachad mit Otzma ist das erste Angebot (Chance zu scheitern 74 bzw. 87 %, Yachad allein 90 bzw. 100 %). Beide sagen ja, weil die Liste besser ist als allein (Yachad +16, Otzma +3 bis −8 vor dem verdeckten Wert). Danach stehen beide nicht mehr allein, ein Verzicht gegen Zusage wurde nur für Parteien geprüft, die nach den Runden allein dastehen. Shas und UTJ machen deshalb kein Angebot.

d) Kein Fehler gegen das Doc, eine Regel. Nach deiner Entscheidung gebaut als 393 (Liste klar unter der Hürde, nach jeder Runde). Mein Vorschlag 394 (alte Liste ab 50 %) bleibt getrennt hinter seinem Schalter.

| G7 (72 Läufe), erste Wahl ab 2019 | Yachad | Otzma |
| --- | --- | --- |
| Sitz | 49 (mit Shas oder UTJ 15, mit Jüdischem Heim oder Tkuma 12, mit Kulanu 10) | 41 (fast immer mit Tkuma, davon mit Bennett 6) |
| tritt an und scheitert (meist die Liste Otzma mit Yachad) | 15 | 18 |
| Verzicht gegen Zusage | 0 | 10 (UTJ, Jüdisches Heim) |
| Auflösung | 7 | 3 |

393 löst die Liste Otzma mit Yachad an der ersten Wahl ab 2019 in 9 Läufen auf (danach meist Otzma mit Jüdischem Heim und Tkuma oder Verzicht, Yachad mit UTJ oder Auflösung). In 14 Läufen liegt sie mit 70 bis 79 % unter der Grenze und tritt an. Otzma ohne Sitz 2019a G7 16 und 15 (G6 16 und 17), mit 394 auf G6 11.

Haredim. In G6 und G7 13 Sitze, auch in den Läufen ohne Yachad (G6 Yachad aufgelöst 13, Yachad auf der Liste von Shas oder UTJ 13). Zerlegung (nutzen_cf.py auf G6, 6 Läufe, erste Wahl ab 2019).

| Traditionelle | gerechnet | ohne Bonus für das Amt | ohne Kandidat | ohne Bindung | 2015 |
| --- | --- | --- | --- | --- | --- |
| Haredim | 5,3 % | 13,0 % | 6,8 % | 11,0 % | 10,4 % |
| Likud | 59,0 % | 45,6 % | 54,4 % | 31,2 % | 36,9 % |

Der Bonus für das Amt ist seit 375 und 386 an der ersten Wahl ab 2019 etwa 2,4-mal so stark wie 2015 und zieht die Traditionellen von Shas zum Likud, das erklärt den Rückgang von 10 auf 5 % ganz. UTJ 6 statt 8, ihr fehlen die 15 % der Hauptströmung, die Yachad wählt, solange es antritt, und ihr Wachstum (Ultraorthodoxe an den Stimmen 9,7 % 2015, 10,5 % an der ersten Wahl ab 2019). Shas 6 statt 8. Vorschlag 395 (Frage FDM), Wähler einer Partei mit Rat folgen dem Rat und wählen nicht strategisch. Gemessen auf G7 mit eigener Eichung, Haredim 15,5 / 15 / 16 / 17 / 17, alle im Band, aber Likud 30,5 / 27,5 / 29 / 30 / 30, Blau-Weiß 26, und bei den Traditionellen überschießt Shas (Haredim 15,1 % gegen 10,4 % im Jahr 2015), weil die Partei mit Rat den Bonus auch für Wähler bekommt, die sie ohne Bonus nicht wählen würden. Deshalb 396, genauer je Wähler. Wer ohne den Bonus eine Partei mit Rat wählen würde, für den gilt der Bonus nicht, die Partei mit Rat bekommt keinen eigenen. Gemessen mit eigener Eichung, Traditionelle zu Haredim 2015 / 1. / 3. Wahl ab 2019 10,2 / 9,3 / 10,5 % (der Abfluss ist weg), Likud 34 / 31 / 32 / 31,5 / 31,8, Blau-Weiß 29, Haredim an den Tagen 13 bis 14, nach Reihenfolge der Wahlen 13,5 / 14 / 14,5 / 15 / 15,5. Bis zum Band fehlen dann noch 2 bis 3 Sitze bei den Ultraorthodoxen selbst (UTJ 6 statt 8, an der ersten Wahl ab 2019 wählen 17 % der Ultraorthodoxen Yachad oder rechte Listen).

## 2 Wann Parteien verschwinden

a) Echte Abgänge und Verzichte 2015 bis 2022 (Quellen am Ende)

| Partei | Wahl | Was | Umfragen davor, Grund |
| --- | --- | --- | --- |
| Hatnua | April 2019 | Auflösung, Livni zieht am 18. Februar 2019 zurück, drei Tage vor der Frist | Arbeitspartei kündigt die Liste im Januar 2019, Umfragen danach durchweg unter der Hürde, kein Partner |
| Yachad | April 2019 | Verzicht am 27. März 2019, Empfehlung für UTJ gegen eine Zusage | 2015 2,97 % mit Otzma, danach in einer Umfrage 1,9 %, Anfang 2019 unter der Hürde, Liste mit Jüdischem Heim scheiterte an Rabbi Mazuz |
| Otzma | April 2019 | Liste mit Jüdischem Heim und Tkuma (Union der rechten Parteien), Netanyahu drängte, damit keine Stimmen verfallen | Gespräche Tkuma und Otzma im Februar 2019 zunächst gescheitert |
| Kulanu | September 2019 | Anschluss an den Likud (Plätze 5, 15, 29, 30), beschlossen am 28. Mai 2019 | April 2019 4 Sitze (2015 10) |
| Zehut | September 2019 | Verzicht gegen Zusage eines Ministeramts (Absprache mit Netanyahu am 29. August 2019) | April 2019 2,7 % gescheitert |
| Otzma | September 2019 | tritt allein an und scheitert, 1,88 % | Yamina lehnte die Liste ab, Umfragen 2,7 % kurz vor der Wahl |
| Otzma | 2020 | tritt allein an und scheitert, unter 0,5 % | |
| Telem | 2021 | Auflösung, Ya'alon zieht am 1. Februar 2021 zurück | nach der Trennung von Yesh Atid allein ohne Aussicht |
| Jüdisches Heim | 2022 | tritt an und scheitert (Shaked) | Umfragen 1,9 bis 2 % |

b) G7, 72 Läufe (abgang58.py). Listen je Wahl.

| Wahl | echt in der Knesset | Spiel in der Knesset | Spiel antretend ab 0,3 % | Spiel ab 1 % | Spiel ab 1 % gescheitert |
| --- | --- | --- | --- | --- | --- |
| 2015 | 10 | 10 | 11 | 11 | 1 (echt Yachad 2,97 %) |
| 1. ab 2019 | 11 | 9 | 10 | 10 | 1 (echt Neue Rechte 3,22 %, Zehut 2,7 %) |
| 2. | 9 | 9 | 11 | 10 | 1 (echt Otzma 1,88 %) |
| 3. | 8 | 10 | 11,5 | 10 | 0 (echt Otzma unter 0,5 %) |
| 4. | 13 | 9,5 | 11 | 10 | 0,5 |
| 5. | 10 | 10 | 12 | 10 | 1 (echt Meretz, Balad, Jüdisches Heim) |

Abgänge an der ersten Wahl ab 2019 (Zahl der Läufe von 72).

| Partei | echt | Spiel G7 |
| --- | --- | --- |
| Hatnua | Auflösung Februar 2019 | Sitz auf einer Liste 18, Verzicht 2, sonst vorher aufgegangen |
| Yachad | Verzicht für UTJ März 2019 | Sitz 49, scheitert 15, Auflösung 7 |
| Kulanu | April 2019 4 Sitze, dann Anschluss an den Likud | Sitz 62, scheitert 6, Auflösung 3, Anschluss an der 2. Wahl 3 |
| Zehut | April 2019 2,7 %, dann Verzicht September 2019 | Auflösung 51, Verzicht 11, tritt an 3 |
| Otzma | April 2019 Liste mit Jüdischem Heim und Tkuma, September 2019 allein 1,88 % | Sitz 41, Verzicht 10, Auflösung 3, scheitert 4 (dazu 14 auf der Liste mit Yachad) |
| Partei Bennett | April 2019 allein 3,22 % gescheitert | Sitz 28, scheitert 22, Auflösung 11 |

c) Zu zäh sind die Parteien im Spiel insgesamt nicht. Die Zahl der Listen in der Knesset liegt nahe an echt, nur 2021 fehlen die vielen kleinen Listen (9,5 statt 13). Aufgelöst und verzichtet wird oft (G6 67 Auflösungen und 48 Verzichte über alle Wahlen). Zäh waren gezielt schwache Listen, die als alte Liste zusammenbleiben (Otzma mit Yachad), das regelt jetzt 393. Kulanu schließt sich an der zweiten Wahl nur in 3 Läufen an den Likud an (echt ja), Zehut ist im Spiel zu schwach (Problemliste 5) und löst sich deshalb meist schon vor der ersten Wahl auf. Kein weiterer Fehler gegen das Doc gefunden.

## 3 Zeitpunkt des Ereignis Listen

Das Ereignis Listen liegt seit 240 (deine Entscheidung im Folgeauftrag zu v29, im Standard) 7 Wochen vor der Wahl wie die echte Frist, die Gründung bis 15 Wochen vor der Wahl. Die 16 Wochen aus dem Auftrag gelten nur noch kommunal. Gemessen auf G7 (gantz_frist58.py).

| | Spiel G7 | echt |
| --- | --- | --- |
| Gründung vor dem Ereignis Listen | Mitte 7 Wochen (10 % 7, 90 % 8), nie danach | 27. Dezember 2018, 8 Wochen vor der Frist am 21. Februar 2019 |
| Höchstwert allein bis zum Ereignis Listen | Mitte 31 | 19 bis 24 |
| Liste mit Yesh Atid an der Wahl | 49 von 71, Sitze 29 | am Tag der Frist, 35 Sitze |
| ohne Yesh Atid | 22 von 71, Sitze 28 | |

Der Stichtag erklärt FDJ nicht. Gantz steht im Spiel so lange allein wie echt und steigt in diesen 7 Wochen auf 31, weil er im Wahlkampf allein das zweite Lager führt und den Bonus für das Amt bekommt (Bericht v57, Abschnitt 3). Keine Frage dazu.

## 4 Gesamtlauf, Standard, Großlauf

a) G7 siehe Zieltabelle. Haredim, Yachad und Otzma siehe 1, Abgänge siehe 2, Liste Gantz mit Yesh Atid 49 von 71.

b) Likud und Blau-Weiß im Rahmen, feste Tests 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %), Absurdes ok. Der Blocker Haredim (16 bis 18) ist nicht gelöst, deshalb nichts in den Standard und kein Stand für den Großlauf (Ziel im Auftrag, vor Standard und Großlauf).

c) Beste Fassung G7. Lücke Haredim 13. Mit 395 im Band, dafür Likud an der zweiten Wahl 27,5. Mit 396 Likud und Blau-Weiß im Rahmen, Haredim 13 bis 14. Fragen FDM und FDL.

d) Ein Gesamtlauf der festen Tests auf G7 (s569, alle Schalter von G7), 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %).

e) Für die Runde nach dem Großlauf in der Problemliste vorgemerkt. Zwei größte an der 2. und 3. Wahl ab 2019 (G7 56 / 52,5, Ziel ab 62, Problemliste 172), Likud unter 12 (G7 2 von 72, 2025 und 2026, Problemliste 182), Gantz allein über dem Anker (170, FDJ), Russischsprachige (176, FDK), Likud im Säkularen Zentrum (174, G7 11,1 %, Tel Aviv 19 %), dazu neu Regierung ohne Likud selten (183) und Zehut (186).

## Fragen

```
FDM Haredim (Blocker). Die Haredim fehlen nicht wegen Yachad, sondern weil der Bonus für das Amt (seit 375 und 386 etwa 2,4-mal so stark wie 2015) die Traditionellen von Shas zum Likud zieht (Haredim bei den Traditionellen 5 statt 10 %, ohne Bonus 13 %). Echt wuchsen Shas und UTJ 2019. Zwei Fassungen gemessen, beide mit eigener Eichung, test_richtung grün.
395, die Partei mit Rat bekommt den Bonus des stärksten Bewerbers. Haredim 15,5 bis 17 (im Band), aber Likud 30,5 / 27,5 / 29 / 30 / 30, Blau-Weiß 26, Shas zieht fremde Wähler an (Traditionelle 15 statt 10 %).
396, wer ohne den Bonus eine Partei mit Rat wählen würde, folgt dem Rat, für ihn gilt der Bonus nicht. Traditionelle bleiben wie 2015 bei Shas (10 %), Likud 34 / 31 / 32 / 31,5 / 31,8, Blau-Weiß 29, Haredim aber nur 13 bis 14 (nach Reihenfolge der Wahlen 13,5 bis 15,5).
Vorschlag 396, er beseitigt die Ursache ohne Überschuss und hält Likud und Blau-Weiß. Die restlichen 2 bis 3 Sitze liegen bei den Ultraorthodoxen selbst (UTJ 6 statt 8, 17 % von ihnen wählen Yachad oder rechte Listen). Das zerlege ich als Nächstes, wenn du 396 bestätigst. Willst du die Haredim schon vor dem Großlauf ganz im Band, ist 395 die einzige gemessene Fassung, die das schafft, mit dem Likud an der zweiten Wahl bei 27,5.

FDL Verzicht als zweites Angebot (394). Mit 393 lösen sich Listen ab 80 % auf. Otzma mit Yachad liegt an der ersten Wahl ab 2019 aber oft bei 70 bis 79 % und tritt dann an und scheitert (14 von 72). 394 lässt bei einer alten Liste ab 50 % das Mitglied, das allein klar unter der Hürde liegt, den Verzicht wie ein zweites Angebot abwägen. Auf G6 Otzma ohne Sitz 16 → 11, Likud und Absurdes unverändert. Mit 393 zusammen (G7 mit 394, 36 Läufe) Otzma ohne Sitz 12 statt 16, die Liste Otzma mit Yachad scheitert an der ersten Wahl ab 2019 nicht mehr (G7 14 von 72), Likud 37 / 34 / 34 / 33,5 / 34, Blau-Weiß 29, Absurdes ok. Vorschlag ja, zusätzlich zu 393. Die Grenze 50 % gilt nur für alte Listen und nur für Mitglieder, die allein klar unter der Hürde liegen.
```

## Quellen

- Wikipedia, Yachad (political party), https://en.wikipedia.org/wiki/Yachad_(political_party)
- Wikipedia, Union of Right-Wing Parties, https://en.wikipedia.org/wiki/Union_of_Right-Wing_Parties
- Israel National News, Yachad 1,9 % in einer Umfrage für Kanal 2 (nach 2015), https://www.israelnationalnews.com/news/243102
- Israel Hayom, 17. Januar 2019, Yachad, Hatnua und Telem unter der Hürde (Kanal 12), https://www.israelhayom.com/2019/01/17/polls-show-likud-in-lead-gantz-and-yesh-atid-far-behind/
- Israel National News, Umfrage 2015 zur Herkunft der Wähler Yishais, https://www.israelnationalnews.com/news/190956
- Times of Israel, Rückzug Yachad April 2019, https://www.timesofisrael.com/eli-yishais-yachad-party-drops-out-of-election-race-boosting-right/
- Times of Israel, Livni zieht zurück, Februar 2019, https://www.timesofisrael.com/amid-dismal-poll-predictions-livni-said-ready-to-quit-politics/
- Israel Hayom, Telem zieht zurück, 1. Februar 2021, https://www.israelhayom.com/2021/02/01/telem-chief-moshe-yaalon-drops-out-of-knesset-race/
- Jerusalem Post, Zehut verzichtet gegen Ministeramt, https://jpost.com/Breaking-News/Netanyahu-promises-Zehuts-Feiglin-ministerial-position-in-government-600099
- Times of Israel, Likud und Kulanu, Mai 2019, https://www.timesofisrael.com/likud-okays-merger-with-kulanu-confirms-netanyahu-as-pm-candidate/
- Algemeiner, Plätze für Kulanu auf der Likudliste, https://www.algemeiner.com/2019/05/28/as-potential-repeat-elections-loom-likud-merges-with-centrist-kulanu-party/
- Times of Israel, amtliches Ergebnis September 2019 (Otzma 1,88 %), https://www.timesofisrael.com/checked-and-double-checked-elections-committee-publishes-final-results/amp/
- Al-Monitor, Otzma 2020 unter 0,5 %, https://www.al-monitor.com/originals/2020/03/isael-benjamin-netanyahu-otzma-yehudit-settlers-elections.html
- Jewish News (Times of Israel), Neue Rechte April 2019 knapp gescheitert, https://jewishnews.timesofisrael.com/right-wing-politicians-naftali-bennett-and-ayelet-shaked-fail-to-get-elected/
- Wikipedia, Zehut (April 2019 2,7 %), https://en.wikipedia.org/wiki/Zehut
- IDI, Wahl 2022, Meretz, Balad und Jüdisches Heim gescheitert, https://en.idi.org.il/articles/64807
- Israel National News, Jüdisches Heim 2022 1,9 % (Kanal 13), https://www.israelnationalnews.com/news/360282

## Abschluss

Commits auf fable bis zum Commit dieses Berichts. Bericht und Problemliste in Drive.
