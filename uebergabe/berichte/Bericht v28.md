# Bericht v28 (10. Dezember 2026, Folgeauftrag zu Bericht v27, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v253 (Bericht v27), Stand 496eb31. 224, 225, 226, 229, 230, 231, 232 (EC), 233 (EB), 235, Eichung 214/215 |
| Entscheidung | EE nein, Problemliste 25 |
| Reihenfolge | 1 Partei Bennett, 2 Blau-Weiß (a je Milieu, b Herkunft und Mechanismen, c erst dann Kulanu), 3 227 ohne den Effekt bei Bennett, 4 Problemliste, 5 Dauer und alles zusammen |
| Arbeitsweise | Fragen kommen in den Bericht, gearbeitet wird ohne Halt weiter |
| Nächste Nummer | doc_aenderungen 236, Fragen ab EF |

## Schritt 1, Partei Bennett zerlegt

Werkzeug uebergabe/diag/partei_zerlegung.py (Wahlabsicht eine Woche vor der ersten Wahl ab 2019, je Milieu und Entwicklungsstädte, je Mechanismus einzeln zurückgesetzt). Standard v253. Läufe 3 und 5 (in 0 und 9 gibt es die Partei Bennett an dieser Wahl nicht).

| | Land | Nationalreligiöse | Russischsprachige | Entwicklungsstädte | Traditionelle |
| --- | --- | --- | --- | --- | --- |
| echt April 2019 (Neue Rechte, Orte dieser Art) | 3,22 | 14,6 (Union der Rechten 55,2, Likud 19,3) | 2,3 | 2,5 | |
| Spiel Lauf 3 | 9,44 | 73,6 | 10,1 | 8,0 | 1,0 |
| Spiel Lauf 5 | 5,79 | 42,7 | 7,6 | 5,1 | 0,8 |

| Mechanismus | Lauf 3 | Lauf 5 | Befund |
| --- | --- | --- | --- |
| Neuheitsbonus (Ausgangswert +0,64 und +0,56) | −3,56 | −3,04 | größter Teil. Ohne ihn Lauf 5 bei 2,74 %, Nationalreligiöse 18,7, Entwicklungsstädte 2,5, fast wie echt. Bennett geht nach 192 und 235 kurz vor dem Ereignis Listen, vom Bonus (183, Halbwertszeit sechs Monate) bleiben am Wahltag etwa 62 % |
| Beliebtheit von Bennett (65,6 und 58,6 statt 50) | −0,30 | −0,66 | klein |
| Sammlung hinter dem Likud (Amt) | 0,0 | −0,07 | wirkt kaum, weil das Rennen um das Amt nicht knapp ist (Knappheit nach Befund 112, Gantz schwach) |
| Zusatz (Laune, Themen) | +0,3 | +0,1 | klein |
| Lage | | | die neue Partei steht nach dem Doc im gewichteten Mittel ihrer Gruppen (Pragmatische der Nationalreligiösen, dazu Russischsprachige mit kaum Mitgliedern), also fast auf der Lage des Jüdischen Heims (Religion 57 gegen 55). Bennett selbst steht bei Religion +20. Sie ist ein Doppel des Jüdischen Heims |
| Bindung | | | nach dem Doc wandert in den Gruppen des Flügels die Hälfte, danach Jüdisches Heim und Partei Bennett je 0,42 bei den Nationalreligiösen |
| Chef des Jüdischen Heims danach | | | Lauf 3 Shaked (Bekanntheit 80), echt ging sie mit Bennett. Ihr Milieu ist in den Daten die Säkulare Peripherie, ihre Gruppe gehört nicht zum Flügel |

Ergebnis. Kein Widerspruch zwischen Doc und Code. Die Partei Bennett ist ein Doppel des Jüdischen Heims mit Neuheitsbonus und gewinnt den Wettlauf ähnlicher Parteien (der Schwächere wird nach dem Doc durch die Ähnlichkeit geteilt). Echt verlor die Neue Rechte in den Wochen vor der Wahl an den Likud, weil das Rennen zwischen Netanyahu und Gantz knapp war (Sammlung). Im Spiel ist Gantz zu schwach, das Rennen nicht knapp, die Sammlung bleibt aus. Der Hebel liegt also auch hier bei Blau-Weiß (Schritt 2).

## Schritt 2, Blau-Weiß zerlegt

### a, je Milieu (Lauf 3 Gantz allein, Lauf 5 Gantz mit Yesh Atid)

| | Land | Zentrum | Peripherie | Traditionelle | Russischsprachige | Drusen | Entwicklungsstädte |
| --- | --- | --- | --- | --- | --- | --- | --- |
| echt April 2019, Blau-Weiß nach Art der Orte | 26,1 | 52,7 (wohlhabende Städte der Mitte), 45,7 Tel Aviv | | | 19,1 | 35,3 | 8,5 |
| Lauf 3, Partei Gantz | 8,6 | 30,7 | 4,9 | 3,0 | 8,7 | 3,2 | 4,6 |
| Lauf 5, Gantz mit Yesh Atid | 15,5 | 35,5 | 5,2 | 3,8 | 7,0 | 6,3 | 9,1 |

Gantz ist überall zu schwach, am meisten bei den Russischsprachigen, den Drusen und im Zentrum.

### b, warum

| Befund | Zahl |
| --- | --- |
| Gantz an der ersten Wahl ab 2019 vorhanden | v247 und v250 29 von 36, v253 (mit 235) 22 von 36 |
| Gantz mit Yesh Atid auf einer Liste | 8 von 22 (v253) |
| Liste Gantz, Mitte | 10,3 %, mit Yesh Atid zusammen gezählt 16,5 % (echt 26,1) |
| Arbeitspartei oder Union zur selben Wahl | 9,6 % (echt 4,4) |
| Neuheitsbonus (+0,51 und +0,47) | −2,6 und −2,0 Punkte ohne ihn, wirkt nach 127 nur im Zielmilieu |
| Zielmilieus der Partei Gantz | nur das Säkulare Zentrum. Nach Lücke 90 kommen weitere Milieus dazu, wenn seine Werte in deren Spannen liegen. Bei den Russischsprachigen liegt er bei Nation mit 40 genau auf dem Rand, die Spanne rückt bis 2019 mit der Stimmung leicht nach oben, er fällt heraus |
| Sammlung hinter dem Kandidaten (Amt) | −0,7 und −1,3 Punkte ohne sie. Klein, weil Gantz in den Umfragen zu klein ist und das Rennen nicht knapp |
| Beliebtheit von Gantz | −0,2 bis −0,4 Punkte bei neutralem Ansehen, klein |

Warum Gantz in 14 von 36 Läufen fehlt (v253). Lauf 14 nachgespielt. Barak gründet im November 2018 die Partei Barak, Gantz geht mit, tritt nach einer Woche wieder aus (Barak lehnt eine Wahl des Vorsitzes ab). Am 1. Juli 2019, 2 Wochen vor dem Ereignis Listen, geht Bennett (235), danach gibt es 20 Parteien. Am 8. Juli, als Gantz nach 192 gründen will (Wert 200, Chance auf die Hürde 100 %), ist die Grenze erreicht (Doc, Dynamisches Parteiensystem, „Höchstens 20 Parteien gleichzeitig“), Gantz gründet nicht. In anderen Läufen gründen Barak, Regev oder Danon und belegen Plätze. Die Reihenfolge Abspaltung vor Neugründung steht so im Doc. Mitgezählt werden dabei auch Splitterparteien ohne Sitz wie Zehut, Yachad und Otzma und die vier arabischen Parteien einzeln. Echt traten im April 2019 39 Listen an.

Das ist kein Widerspruch zwischen Doc und Code, aber eine harte Grenze mit großer Folge. Frage EF, gebaut als Messwert KT_PARTEIEN_MAX (Standard 20). Messung mit 24 läuft (v255).

## Schritt 3, 227 ohne den Effekt bei Bennett

Prüfung test_richtung, Zelle kompromisslose Nationalreligiöse, verlangt Tkuma und Jüdisches Heim höchstens 10 Punkte auseinander.

| Stand | Tkuma | Jüdisches Heim | Abstand | Prüfung |
| --- | --- | --- | --- | --- |
| ohne 227 | 35,2 | 43,3 | 8,1 | ok |
| mit 227 | 33,8 | 46,1 | 12,3 | rot |

Warum nur Bennett profitiert. Auch Uri Ariel, Chef von Tkuma, kommt aus den Nationalreligiösen und bekommt mit 227 dieselben +20 Ansehen im eigenen Milieu. Der Kandidat wirkt im Nutzen aber mit (Ansehen minus 50) mal Bekanntheit (Doc Kandidatenorientierung). +20 Ansehen bringen Bennett (Bekanntheit 90) 0,36 mal eta, Ariel (Bekanntheit 55) nur 0,22 mal eta. Der Unterschied kommt aus der Formel, nicht aus einem falschen Wert. Die Werte habe ich gegen Quellen geprüft, soweit es welche gibt. Ariel war 2016 einer der Minister mit den schlechtesten Noten (Jerusalem Post, Umfrage zum Jahrestag der Wahl 2015), bei der Frage, wer die religiösen Zionisten vertritt, lag er 2016 mit 29,5 % auf Platz sechs, Bennett vorn (Jerusalem Post, 12. April 2016). Bekanntheit 55 und Ansehen 40 passen dazu, Bennett mit 90 und 60 ebenso.

Dabei ist ein zweiter Befund herausgekommen, der 227 selbst betrifft. Das Doc hat für das eigene Milieu eine eigene Regel, „Einer von uns“ gilt voll im Heimatmilieu des Kandidaten (Kandidatenorientierung). Das leere Feld in der Tabelle der Verhältnisse ist deshalb kein Versehen. Das eigene Milieu läuft über „Einer von uns“, die Verhältnisse gelten für die anderen Milieus. Mit deiner Entscheidung zu EA (234) steht „Einer von uns“ auf 0, weil die Eichung es so will. 227 würde denselben Aufschlag durch die Hintertür wieder einführen, und zwar mit 20 Punkten Ansehen statt 0.

Ergebnis. Eine Lösung ohne Sonderregel gibt es nicht, 227 bleibt aus. Meine Begründung von 227 als Versehen war falsch, das trage ich in doc_aenderungen nach. Problemliste 22 bekommt die Begründung.

### Messung Frage EF, Grenze 24 statt 20 Parteien (v255, gegen v253)

| Prüfung | v253 | v255 (24) |
| --- | --- | --- |
| Gantz an der ersten Wahl ab 2019 | 22 von 36 | 27 von 36 |
| Liste Gantz, Mitte | 10,3 % | 9,4 % |
| Partei Bennett, Mitte | 7,3 % | 8,1 % |
| Arbeitspartei oder Union | 9,0 % | 9,8 % |
| Likud 2019a, 2019b, 2020 | 29 NEIN, 26,5, 25,5 NEIN | 27 NEIN, 25 NEIN, 24,5 NEIN |
| Mittepartei über 30 | 3 | 1 |
| Regierung ohne Likud | 6 | 9 |
| Dauer | 886 s | 1205 s NEIN |

Mehr Läufe mit Gantz, aber Gantz bleibt klein, und mit mehr Parteien läuft der Test zu lange. Die Grenze ist nicht der Hebel. Vorschlag, die Grenze bleibt 20 wie im Doc, EF zurückgezogen. Messwert KT_PARTEIEN_MAX bleibt.

### b, woher die Stimmen von Gantz kommen (Lauf 3, Partei Gantz aus der Wahl genommen, Gewinn der anderen)

Yesh Atid +3,35, Union +1,29, Likud +1,07, Kulanu mit Yachad +0,39, Meretz +0,32 Punkte. Gantz zieht fast nur aus der eigenen Ecke im Säkularen Zentrum. Echt kam der größte Teil von Blau-Weiß aus dem Einbruch der Arbeitspartei (18,7 % mit der Union 2015, 4,4 % im April 2019), dazu Yesh Atid und Kulanu. Im Spiel hält die Arbeitspartei 9 bis 10 %.

Mechanismus dahinter, die Sammlung. Nach dem Doc (Wahl des Regierungschefs) bekommt jede Partei, die für eine Gruppe in Frage kommt, 1,18 mal ihre Chance (Sitze zum Quadrat durch die Summe der Quadrate) mal die Knappheit. Mit Likud 30 und Gantz 12 Sitzen in den Umfragen hat Gantz eine Chance um 0,12, die Arbeitspartei um 0,08. Für Wähler der Arbeitspartei lohnt der Wechsel dann kaum. Echt stand Blau-Weiß nach dem Zusammenschluss mit Yesh Atid in den Umfragen gleichauf mit dem Likud. Im Spiel entsteht diese Liste in 8 von 22 Läufen mit Gantz. Ohne sie kommt Gantz nicht in die Größe, ab der die Sammlung wirkt.

Zweiter Mechanismus, die Zielmilieus. Die Partei Gantz hat nur das Säkulare Zentrum, der Neuheitsbonus wirkt nach 127 nur dort. Bei den Russischsprachigen fällt Gantz um Bruchteile eines Punkts aus der Spanne (Nation 40, Spanne ab 40,3 nach der Stimmung). Echt holte Blau-Weiß in den Orten mit vielen Russischsprachigen 19,1 %. Frage EG, derselbe Spielraum von 10 Punkten an den Rändern wie bei der Bedingung der Gründung (SPANNE_TOL), gebaut hinter KT_AN=ziele_toleranz. Gantz bekommt damit Zentrum und Russischsprachige. Messung läuft (v256).

### Messung Frage EG, Zielmilieus mit Spielraum (v256, gegen v253)

| Prüfung | v253 | v256 (EG) |
| --- | --- | --- |
| Gantz an der ersten Wahl ab 2019 | 22 | 23 |
| Gantz mit Yesh Atid auf einer Liste | 8 | 0 |
| Liste Gantz, Mitte | 10,3 % | 11,4 % |
| Yesh Atid, Mitte | 15,1 % (mit Gantz) | 6,9 % |
| Mittepartei über 30 | 3 | 3 |
| Likud 2019a, 2020 | 29 NEIN, 25,5 NEIN | 29 NEIN, 24,2 NEIN |
| Dauer | 886 s | 886 s |

Mit EG wird Gantz stärker als Yesh Atid und würde die Liste führen (Lauf 3, Gantz 12,0 gegen Yesh Atid 9,8 beim Ereignis Listen, Summe Gantz +37, Yesh Atid −2). Die Liste kommt aber nie mehr zustande, die beiden reden nicht mehr miteinander (Doc, Gespräch nur, wenn auf jeder Kernachse der Abstand höchstens 25 ist, Gantz Sicherheit 30, Lapid 5, genau auf der Grenze, mit dem neuen Zielmilieu zählt eine Achse mehr). Vorschlag, EG nicht übernehmen, Schalter bleibt aus.

### Warum die Liste Gantz mit Yesh Atid so selten entsteht (Lauf 3, Standard, uebergabe/diag/gantz_yesh_atid_liste.py)

Beim Ereignis Listen im Juli 2019 hat Yesh Atid die Stärke 10,5, Gantz 10,0. Die Spitze bekommt der Stärkere, also Lapid. Gantz verliert als Egoist für das Abgeben der Spitze dreifach (Doc Summe eines Bündnisses, Zeile Spitze), seine Summe ist −72,6 (Yesh Atid +24,6). Unter −15 gibt es nach dem Doc auch kein Gegenangebot, er kann die Spitze also nicht verlangen. Ob die Liste entsteht, hängt damit fast nur daran, wer beim Ereignis Listen knapp vorn liegt. Echt lag Gantz nach seiner ersten Rede im Januar 2019 bei 19 bis 24 Sitzen, Lapid bei etwa 10, und Lapid gab die Spitze mit Rotation ab. Im Spiel kommt Gantz nicht über die Stärke vor der Rede hinaus (Doc 183, Gegenprobe Gantz 12 bis 15 Sitze vor, 19 bis 24 nach der Rede).

### Ergebnis Schritt 2

Kein Widerspruch zwischen Doc und Code gefunden. Blau-Weiß bleibt klein, weil (1) Gantz in 14 von 36 Läufen nicht gründen kann (Grenze 20 Parteien, v255 ohne Gewinn), (2) die Liste mit Yesh Atid am knappen Vorsprung von Yesh Atid beim Ereignis Listen scheitert, (3) die Sammlung hinter Gantz erst ab einer Größe wirkt, die er ohne die Liste nicht erreicht, und (4) der Neuheitsbonus nur im Zentrum wirkt. EF und EG gemessen, beide ohne Gewinn, beide aus. Kulanu bleibt nach deinem Auftrag unangetastet (c).

### Nachtrag, warum auch ein Gegenangebot um die Spitze nicht hilft (Lauf 3, kern/vt/block3.py)

Das Gegenangebot darf die Spitze verlangen (Lücke 270). Gantz gewinnt damit 60, Lapid verliert 10 (Überzeugter), Gantz bleibt aber bei etwa −13 und der Versuch endet. Der Rest steckt in zwei Teilen. Erstens die Sitze, allein 18, mit Yesh Atid zusammen 33 bei einem Anteil von 0,49, also 16,2, ein Verlust von 1,8 Sitzen, mal 5 mal 1,5. Zweitens die Chance zu regieren, für die Liste 0,00, weil Mitte-links ohne die arabischen Parteien nie auf 61 kommt. Der Wert, Platz 1 zu werden (Auslöser Platz 1 mit Blau-Weiß 2019 als Vorbild), zählt im Doc nur über die Chance zu regieren und bringt deshalb nichts. Echt war Platz 1 das Ziel des Zusammenschlusses, mit dem Auftrag zur Regierungsbildung als erstem Zug. Das ist der nächste Ansatzpunkt für Blau-Weiß (Problemliste 27).

## Schritt 4, Problemliste

| Punkt | Stand nach Schritt 1 bis 3 |
| --- | --- |
| Rotation, Wahlen 2019 bis 2022 | hängen an Blau-Weiß, solange Gantz klein bleibt, gibt es fast immer eine rechte Mehrheit (Standard v253, Rotation 3, Läufe mit 2 und mehr Wahlen 7) |
| Otzma 2026 | in 9 von 14 Fällen am Stichtag ohne gemeinsame Liste unter der Hürde, der Aufstieg Ben Gvirs ab 2021 fehlt (Problemliste 17) |
| Partei Bennett | zu stark durch den Neuheitsbonus (Problemliste 24), die Sammlung beim Likud, die sie echt drückte, fehlt, weil das Rennen nicht knapp ist |

## Schritt 5, Stand

Der Standard bleibt v253 (keine Änderung in dieser Runde übernommen), Dauer 886 s, feste Tests 12 von 12 grün (uebergabe/daten/feste_v253). Gemessen und nicht übernommen, EF (Grenze 24 Parteien, v255) und EG (Zielmilieus mit Spielraum, v256).

## Fragen an dich

| Nr | Worum es geht | Mein Vorschlag |
| --- | --- | --- |
| EF | Grenze von 20 Parteien. Mit 24 gründet Gantz öfter, wird aber nicht größer, der Test braucht 1205 s | Grenze bleibt 20, kein Doc-Text |
| EG | Zielmilieus neuer Parteien mit 10 Punkten Spielraum wie bei der Bedingung der Gründung | nicht übernehmen, die Liste mit Yesh Atid entsteht dann nie |

Nächster Ansatz ohne deine Entscheidung ist der Wert von Platz 1 bei einer gemeinsamen Liste, wenn die Chance zu regieren 0 ist. Ich prüfe zuerst im Doc, ob Platz 1 (Auftrag zur Regierungsbildung) dort einen eigenen Wert hat.

### Messung Frage EH, Wert von Platz 1 (v257, gegen v253)

| Prüfung | v253 | v257 (EH) |
| --- | --- | --- |
| Gantz an der ersten Wahl ab 2019, davon mit Yesh Atid | 22, 8 | 21, 8 |
| Liste Gantz, Mitte | 10,3 % | 10,7 % |
| Arbeitspartei oder Union | 9,0 % | 8,7 % |
| Mittepartei über 30 | 3 | 3 |
| Rotation | 3 NEIN | 4 ok |
| Regierung ohne Likud | 6 | 4 |
| Likud 2019a, 2020 | 29 NEIN, 25,5 NEIN | 28,5 NEIN, 25 NEIN |
| Startwahl | ok | ok |
| nicht im Band | 10 | 9 |
| Dauer | 886 s | 977 s |

In Lauf 3 entsteht die Liste jetzt, über alle Läufe nicht öfter. Wo Yesh Atid beim Ereignis Listen weit vor Gantz liegt, reicht auch die Spitze mit dem Wert von Platz 1 nicht. Vorschlag, EH nicht übernehmen, die Wirkung ist zu klein für eine neue Regel. Schalter bleibt aus.

### Stand Schritt 2 und Übergabe

Blau-Weiß bleibt der Hebel für Patt, Rotation, Wahlen 2019 bis 2022 und die Partei Bennett (über die Sammlung). Gemessen ohne Gewinn sind die Grenze der Parteien (EF), die Zielmilieus mit Spielraum (EG) und der Wert von Platz 1 (EH). Was bleibt, ist die Stärke von Gantz beim Ereignis Listen. Er gründet nach 192 zwei Wochen vorher und steht dann bei etwa 10 %, gleichauf mit Yesh Atid. Echt lag er nach seiner ersten Rede bei 19 bis 24 Sitzen und weit vor Lapid. Der nächste Schritt ist zu prüfen, warum die Umfragen von Gantz zwischen Gründung und Ereignis Listen im Spiel nicht steigen (Neuheitsbonus mit voller Höhe ab der Gründung, Bekanntheit 70 bis 80, Wahlkampf erst danach) und ob das Doc dazu etwas sagt (183, Gegenprobe Gantz vor und nach der Rede).

Erster Befund dazu. Gantz verliert bis 2019 Bekanntheit, von 80 auf 70 bis 72. Das steht so im Doc (Bekanntheit, über der Grenze des Postens 2 Punkte im Jahr weniger, nie unter 80 % des Höchstwerts, ohne Partei liegt die Grenze bei 20). Der Neuheitsbonus rechnet mit (Bekanntheit minus 40) durch 40 (183), Gantz bekommt so nur 0,75 statt 1,0, also ein Viertel weniger. Kein Widerspruch zum Doc. Ob die Regel für frühere Generalstabschefs passt (Doc Quereinsteiger, Bekanntheit 70 bis 80), ist eine Frage für die nächste Runde.
