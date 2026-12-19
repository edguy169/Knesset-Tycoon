# Bericht v58 (19. Dezember 2026, Folgeauftrag zu Bericht v57, letzte Problemliste)

**Stand für den Großlauf.** Mit dem Gesamtlauf G5 nein (Likud ab 2020 und Blau-Weiß unter dem Rahmen). Mit G6 (G5 plus 391 und 392) ja, sobald du FDH und FDI bestätigst. G6 hält beide Teile, Likud 36,5 / 33 / 33,5 / 34 / 33 und 35 / 33 / 33 / 33 / 31,8, Blau-Weiß 31, unter 12 nur 1 von 72, Absurdes ok / ok, feste Tests 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %). Standard unverändert, beide Regeln sind neu und brauchen deine Entscheidung.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert (366, 367, 370, 371) |
| Entscheidungen eingetragen | FDD nein, FDE (388) ja, FDF ja |
| Neu | 389 Neuheitsbonus 2,0 (FDF). Hinter Schaltern 390 Rettung (KT_AN=ausl_rettung, FDG), 391 Kerninteressen der Falken (KT_AN=fluegel_ki, FDH), 392 Bilanz der Bindung gegen die Startwahl (KT_AN=bindung_start_ziel, FDI) |
| Messungen | FDF 1,6 / 2,0 / 2,3 je 36 (v769, v770, v767). G5 Gesamtlauf (s561, v770/v771, 72). 390 (s562, v772, 36). 391 (s563 eigene Eichung, v773, 36). 392 (s564, v774/v775, 72). G6 (s565, Eichung aus s563, v776/v777, 72) |
| Feste Tests | G5 12 von 12 grün. G5 mit 392 12 von 12 grün. G6 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %). test_richtung auf 391 grün |
| Proben | otzma58.py, likud58.py, fluss58.py, fluegel_probe58.py, bindung58.py, nutzen_cf.py, Spuren mit KT_DBG_LISTE=Otzma |
| Nächste Nummer | Änderung 393, Frage FDL, Problemliste 183, Bericht v59 |

Gesamtlauf G5 heißt 378, Paket (375 mit 364 und 386), 353, 381, 382 Sicherheit 2,67, 384, 387, 388, Neuheitsbonus 2,0. G6 ist G5 mit 391 und 392.

## Zieltabelle (Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022, Startwert 0 und 100)

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl ab 2019 | Blau-Weiß | Traditionelle Likud / Blau-Weiß | Säkulares Zentrum Likud | Russischsprachige Likud / Blau-Weiß / YB (Mittel) | Haredim | Otzma ohne Sitz | frühe Wahl (Block ab 61) | Band | Absurdes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 47 bis 55 / 22 bis 39 | Tel Aviv 19 | 26,7 / 15,1 / 40,2 | 16 bis 18 | höchstens 9 | Ausnahme (Viertel) | 12 / 12 | ok |
| G4 (v57) | 30 / 28,5 / 25,4 / 25 / 26 und 30,5 / 28 / 26,8 / 27,1 / 27,6 | 3 | 64,5 / 57 / 55,5 | 30 | 53 / 22,5 | 3,6 | | 12 bis 15 | 20 / 16 | 7 von 66 | 13 / 10 | ok / ok |
| **G5 Gesamtlauf** | 29,4 / 27,1 / 25,9 / 25,6 / 26,3 und 30 / 28,4 / 26,8 / 27,5 / 27 | 1 | 60 / 53 / 51 | 29 | 50,9 / 21,1 | 4,9 | 24,7 / 26,1 / 33,6 | 13 bis 14 | 19 / 16 | 10 von 66 | 9 / 10 | ok / ok |
| G5 mit 390 (36) | 30,5 / 27,6 / 27,1 / 25,9 / 27 | 2 | 60 / 53 / 50,5 | 28 | 53,1 / 20,2 | 5,3 | 26 / 25,4 / 33,8 | 13 bis 14,5 | 17 | 3 von 33 | 10 | ok |
| G5 mit 391 (36) | 31 / 30 / 30 / 30,5 / 30 | 1 | 61 / 56,5 / 49 | 24 | 50,3 / 19,6 | 11,4 | 26,3 / 24 / 33,4 | 13 bis 15,5 | 19 | 6 von 33 | 8 | ok |
| G5 mit 392 | 35 / 32 / 32,5 / 33,5 / 32,2 und 33,5 / 32 / 31 / 32 / 30,5 | 3 | 66 / 61 / 55 | 28 | 56,3 / 19,9 | 4,4 | 32,1 / 27,1 / 27 | 12 bis 13 | 14 / 14 | 14 von 66 | 11 / 10 | ok / ok |
| **G6 (391 und 392)** | **36,5 / 33 / 33,5 / 34 / 33 und 35 / 33 / 33 / 33 / 31,8** | **1** | **65,5 / 57 / 53** | **31** | 56,5 / 21,8 | **10,9** | 28,3 / 28,7 / 30,5 | 12 bis 13,5 | 16 / 17 | 10 von 66 | 12 / 11 | **ok / ok** |

Weitere Punkte G6. Startwahl ok (Block 60 bis 62, jede Liste auf einen Sitz in 71 von 72). Netanyahu gestürzt 0. Zwei größte an den Tagen 63 / 62 / 58 / 54,5 / 51,5 (echt 70 / 65 / 69 / 47 / 56). Gantz erste Umfrage allein 12 (Anker 12 bis 15), Höchstwert allein 32 (über 24 in 55 von 71). Regierung ohne Likud 3 und 4 von 36 (Grenze 10 %, erste Hälfte knapp darunter). Likud nach Reihenfolge der Wahlen ab 2019 36 / 35,5 / 33 / 30. Band verfehlt vor allem bei Haredim (alle Wahlen 2019 bis 2022) und arabischen Listen.

## Problemliste 1 bis 7

| Punkt | Ziel | G5 | Stand | Ursache | Weiter |
| --- | --- | --- | --- | --- | --- |
| 1 Neuheitsbonus neu eichen | Gantz erste Umfrage 12 bis 15, Höchstwert allein 19 bis 24 | erste Umfrage 13, Höchstwert 33 | Start erledigt (389), Höchstwert offen | Höchstwert kommt aus dem Bonus für das Amt, sobald Gantz allein das zweite Lager führt (386), kein Wert des Neuheitsbonus trifft ihn | Frage FDJ |
| 2 Likud von Wahl zu Wahl | ab 29, unter 12 0 | 29,4 / 27,1 / 25,9 / 25,6 / 26,3, unter 12 1 | zerlegt, mit 392 im Rahmen | Bindung sinkt nach der Startwahl von selbst (Startbindung über dem Ziel der Bilanz) | Frage FDI |
| 3 Likud im Säkularen Zentrum | Tel Aviv 19 % | 4,9 % | zerlegt, mit 391 11,4, G6 10,9 | Kerninteressen des Säkularen Zentrums bei den Falken (Likud −2, Gantz +3) | Frage FDH |
| 4 Russischsprachige | Likud 26,7, Blau-Weiß 15,1, YB 40,2 | 24,7 / 26,1 / 33,6 | zerlegt | YB liegt schon 2015 zu tief (34 statt 42), Blau-Weiß erbt die Wähler von Yesh Atid | Frage FDK |
| 5 Haredim | 16 bis 18 | 13 bis 14 | zerlegt | 15 % der Hauptströmung der Ultraorthodoxen wählen Yachad, solange Yachad antritt | Frage FDK |
| 6 Otzma | ohne Sitz höchstens 9 | 19 / 16 | zerlegt, 390 gemessen, wirkt wenig | alte Liste mit Yachad ist das erste Angebot und scheitert, das Jüdische Heim hat keinen eigenen Auslöser | Frage FDG |
| 7 Duell | 70 / 65 / 69 | 60 / 53 / 51 | mit 392 und G6 näher (65,5 / 57 / 53) | folgt aus 2 | |

## 1 Neuheitsbonus (FDF, 389)

| Wert (je 36 Läufe, G4) | Gantz erste Umfrage allein | im Anker | Höchstwert allein | über 24 | Likud 2019a bis 2022 | unter 12 |
| --- | --- | --- | --- | --- | --- | --- |
| 1,6 | 10 | 10 von 35 | 30 | 25 von 35 | 31,8 / 28,5 / 28,5 / 30,5 / 28 | 2 |
| **2,0** | **13** | 13 von 33 | 34 | 28 von 33 | 29,4 / 27,1 / 25,9 / 25,6 / 26,3 | 1 |
| 2,3 | 16 | 15 von 36 | 36,5 | 30 von 36 | 30 / 28,5 / 25,4 / 25 / 26 | 3 |

Gewählt 2,0, nur dort liegt die erste Umfrage in der Mitte des Ankers. Den Höchstwert trifft kein Wert (Bericht v57, Abschnitt 3, Bonus für das Amt 2,4 bis 2,67 sobald Gantz allein führt).

## 2 Likud von Wahl zu Wahl (392)

Wohin (likud_verlauf.py, G5, Mittel der Anteile, 1. → 3. Wahl ab 2019). Traditionelle Likud 51,4 → 44,1, rechte Listen 5,6 → 10,1, Haredim 8,7 → 12,7. Peripherie Likud 37,9 → 34,1, Yisrael Beiteinu 10,5 → 16. Russischsprachige Likud 24,7 → 20,9, Yisrael Beiteinu 33,6 → 38,9. Säkulares Zentrum Likud 7,4 → 12,6.

Teile des Nutzens bei den Traditionellen (nutzen_cf.py auf G4, Gegenprobe je Teil).

| | 1. Wahl ab 2019 | 3. Wahl ab 2019 |
| --- | --- | --- |
| Likud | 52 % | 47 % |
| ohne Bonus für das Amt | 42 | 43 |
| ohne Kandidat | 48 | 46 |
| ohne Bindung | 26 | 32 |

Der Teil der Bindung fällt von 26 auf 15 Punkte, der des Bonus von 10 auf 4. Spur der Bindung (bindung58.py, 3 Läufe G5) Likud im Sozialen Flügel der Traditionellen 1,0 → 0,82 → 0,69, im Nationalen 1,0 → 0,89, Falken 1,0 → 0,78, Yisrael Beiteinu bei den Russischsprachigen 1,0 → 0,85. Die Startbindung kommt aus der Eichung, die Bilanz zieht sie nach jeder Wahl ein Viertel zum Ziel aus den Stimmen ohne Bonus für das Amt (175). Für den Likud liegt dieses Ziel fast überall unter dem Startwert. Kein Fehler gegen das Doc.

Chef, Verfahren, Treue, Abspaltungen (likud58.py, G5). Chef an der 3. Wahl Netanyahu 29 Sitze (49 Läufe), andere 26,5 (20). Anklage gegen Netanyahu an Wahlen 2019 bis 2020 ohne Unterschied (33 / 33), 2021 bis 2022 27 gegen 32 (Problemliste 180). Abspaltungen vom Likud vor der Wahl ohne klaren Unterschied. Treue zum Chef 89 / 87 / 81 / 75, sie wirkt nur in der Partei.

Läufe unter 12. G5 1 Lauf (v770 Lauf 6, 2025, Netanyahu 2019 verurteilt, Chef Katz, Kulanu führt das Lager, Likud 8). G5 mit 392 3 Läufe 2024 bis 2026 (Chefs Katz, Regev, Netanyahu, zwei mit Abspaltungen 2024 und Neuwahlen ohne Regierung). G6 1 Lauf (2025, Katz).

## 3 Likud im Säkularen Zentrum (391)

Falken (fluegel_probe58.py, 6 Läufe G5) 2015 72 bis 75 % Likud, an der ersten Wahl ab 2019 9 bis 53 %, der Rest Blau-Weiß. Kerninteressen des Säkularen Zentrums Likud −2, Partei Gantz und Yesh Atid +3, mal gamma 0,15 ergibt 0,75 Nutzen für Blau-Weiß, mehr als der Vorsprung des Likud bei den Positionen (−0,29 gegen −0,46). Dazu sinkt die Bindung der Falken (1,0 → 0,78). Die Falken haben seit 168 die Peripherie als verwandtes Milieu, Verhältnis und Gewichte der Achsen kommen von dort, die Kerninteressen nicht (Doc 168). Mit 391 Likud im Säkularen Zentrum 11,4 %, in G6 10,9 % (Tel Aviv 19 %).

## 4 Russischsprachige

Quelle Hanin nach Times of Israel (uebergabe/quellen_antworten_8_dezember.md), 2015 Yisrael Beiteinu 42, Likud 29. April 2019 40,2 / 26,7 / Blau-Weiß 15,1.

| fluss58.py, Mittel | 2015 | 1. Wahl ab 2019 | 3. Wahl ab 2019 |
| --- | --- | --- | --- |
| Yisrael Beiteinu | 33,9 | 33,6 | 38,9 |
| Likud | 36,2 | 24,7 | 20,9 |
| Yesh Atid | 15,0 | 5,0 | 5,0 |
| Blau-Weiß | | 26,1 | 23,8 |

Yisrael Beiteinu verliert nicht gegen 2015, es liegt schon in der Startwahl zu tief, der Likud zu hoch. Blau-Weiß bekommt die russischen Wähler von Yesh Atid (Flügel säkular-liberale Mitte, 20 %, 2015 50 % Yesh Atid, 2019 45 bis 69 % Blau-Weiß) und im Hauptflügel 6 bis 23 %, vor allem frühere Wähler des Likud. Kerninteressen der Russischsprachigen Yisrael Beiteinu +3, Partei Gantz +2, Likud etwa +1,3. Die Startwahl ist nur auf die Sitze im Land geeicht, nicht auf die Wahl je Milieu.

## 5 Haredim

Hauptströmung der Ultraorthodoxen (fluegel_probe58.py) 2015 85 % Haredim, 15 % Yachad, 2019 gleich, solange Yachad antritt, sonst 100 % Haredim. Der nationale Rand (5 %) wählt meist rechte Listen oder Yachad. Traditionelle zu Haredim G5 8 %, G6 4,6 % (mit 392 wächst die Bindung an Shas im Sozialen Flügel nicht mehr, 0,50 → 0,56 in G5). Die Liste Otzma mit Yachad scheitert an der ersten Wahl ab 2019 in 11 bis 12 von 36 Läufen, damit gehen auch die Stimmen der Ultraorthodoxen verloren. Echt trat Yachad im April 2019 nicht an und warb gegen eine Zusage für UTJ (Wikipedia, Yachad).

## 6 Otzma (390)

otzma58.py, G5 72 Läufe, erste Wahl ab 2019. Otzma auf einer Liste mit Sitz 37, Liste Otzma mit Yachad unter der Hürde 21, allein unter der Hürde 7, verzichtet 4, aufgelöst 3. Ablauf nach Doc (Spur Lauf 1). Die alte Liste mit Yachad ist das erste Angebot und besser als allein, beide sagen ja. In den Runden bietet die Liste Jüdisches Heim mit Tkuma Otzma nichts an, weil das Jüdische Heim selbst keinen Grund hat (sicher über der Hürde, mit Otzma kein Gespräch im einfachen Fenster), jede Partei braucht nach v337 einen eigenen Auslöser. Echt drängte Netanyahu das Jüdische Heim 2019, Otzma aufzunehmen, damit die Stimmen nicht verfallen.

Vorschlag 390 (Auslöser Rettung). Gemessen v772, Otzma ohne Sitz 17 statt 19. Spur Lauf 9, das Jüdische Heim bietet Otzma und Yachad an (alle Werte positiv), nimmt aber das bessere Angebot der Partei Bennett, danach hat Bennett mit Otzma keinen Grund. Wirkung klein.

## 7 Duell

| | 1. Wahl | 2. Wahl | 3. Wahl | an den Tagen 2019a bis 2022 |
| --- | --- | --- | --- | --- |
| echt | 70 | 65 | 69 | 70 / 65 / 69 / 47 / 56 |
| G5 | 60 | 53 | 51 | 59,5 / 55 / 51 / 49,5 / 49,5 |
| G5 mit 392 | 66 | 61 | 55 | 63 / 56,5 / 56 / 55 / 53 |
| G6 | 65,5 | 57 | 53 | 63 / 62 / 58 / 54,5 / 51,5 |

## Gesamtlauf und Standard

a) G5 siehe Zieltabelle. b) Nicht erfüllt, Likud ab 2020 (25,6 bis 27,5) und Blau-Weiß (29) unter dem Rahmen, deshalb nichts in den Standard. c) Beste Fassung ist G6. Sie braucht zwei neue Regeln (FDH, FDI). Lücken in G6 Haredim (12 bis 13,5), Otzma (16 / 17), Gantz Höchstwert allein (32), Traditionelle Likud 56,5 knapp über und Blau-Weiß 21,8 knapp unter dem Rahmen. d) Feste Tests G5 12 von 12 grün (test_spiel_2015 18 von 20, Meretz 3,56 %), G5 mit 392 12 von 12 grün (18 von 20, 3,56 %), G6 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %). e) Stand für den Großlauf siehe oben.

## Fragen

```
FDG Rettung (390). Eine Partei bekommt einen eigenen Grund für eine Liste mit einer Liste ihres Lagers, die sonst an der Hürde scheitert. Otzma ohne Sitz nur 19 → 17 von 36, weil das Jüdische Heim lieber Bennett nimmt. Vorschlag nein, Otzma bleibt als Lücke in der Problemliste (178). Echt hat Netanyahu vermittelt, das kennt das Spiel nicht.

FDH Kerninteressen der Falken (391). Ein Flügel mit verwandtem Milieu nimmt auch dessen Kerninteressen (Änderung an 168). Die Falken im Säkularen Zentrum denken in der Sache wie die Peripherie und haben schon deren Verhältnis und Gewichte, nur bei den Kerninteressen zählt noch Tel Aviv (Likud −2, Gantz +3). Likud im Säkularen Zentrum 4,9 → 11,4 % (Tel Aviv 19), test_richtung grün. Vorschlag ja, zusammen mit FDI (G6).

FDI Bilanz der Bindung gegen die Startwahl (392). Die Startbindung kommt aus der Eichung, die Bilanz zieht sie nach jeder Wahl auf ein Ziel, das beim Likud fast überall darunter liegt. Deshalb verliert der Likud von Wahl zu Wahl Bindung, auch wenn alle wie 2015 wählen. Vorschlag, die Bilanz misst die Wahl gegen die Startwahl, wer wie 2015 wählt, behält seine Bindung. Likud mit 392 35 / 32 / 32,5 / 33,5 / 32,2, feste Tests 12 von 12 grün. Vorschlag ja. Mit FDH und FDI zusammen (G6) Likud und Blau-Weiß im Rahmen, dann Standard und Großlauf mit G6.

FDJ Gantz allein über dem Anker. Der Höchstwert (32 statt 19 bis 24) kommt aus dem Bonus für das Amt, sobald Gantz allein das zweite Lager führt (386), nicht aus dem Neuheitsbonus. Echt führte Gantz erst mit der gemeinsamen Liste. Vorschlag, den Anker Höchstwert für den Großlauf als bekannte Lücke stehen lassen und erst danach prüfen, die Wahlergebnisse von Blau-Weiß liegen im Rahmen.

FDK Russischsprachige und Haredim. Beides kommt aus der Startwahl je Milieu. Yisrael Beiteinu hat bei den Russischsprachigen 2015 im Spiel 34 statt 42 %, Yesh Atid 15 %, und die Hauptströmung der Ultraorthodoxen wählt zu 15 % Yachad. Die Startwahl ist auf die Sitze im Land geeicht, nicht je Milieu. Vorschlag, nach dem Großlauf die Eichung der Startbindung um die Wahl der Russischsprachigen 2015 nach Hanin (Yisrael Beiteinu 42, Likud 29) ergänzen. Für die Haredim keine neue Regel, Lücke bleibt in der Problemliste (177).
```

## Abschluss

Commits auf fable bis zum Commit dieses Berichts. Bericht und Problemliste in Drive.
