# Bericht v63 v2 (21. Dezember 2026, Folgeauftrag Opus zu Bericht v62 v2, Auswertung Großlauf 3, mit Nachlauf der 300 Startwerte hier)

**Kurz.** Großlauf 3 bestätigt G10 im Mittel (Likud ab 29, Blau-Weiß 30, Startwahl, Haredim an der 1. Wahl). Er zeigt aber, dass die Läufe auf Pascals Rechner nicht bitgleich mit den Läufen hier sind (3 von 72 gleich), der Stand selbst ist richtig. Den drei Ursachen U1 bis U3 lassen sich Gantz, Blau-Weiß bei den Traditionellen, das Duell, Likud in den Umfragen und der Absturz des Likud zuordnen. In der Eichung der Startbindung steckt ein Fehler (U3). Außerhalb der drei Ursachen fehlt noch Großes. Erstens werden gesperrte Politiker Chef (Fehler gegen das Doc, 11 Fälle, Absurdes Lauf 81). Zweitens tritt Gantz nach der ersten Wahl ab 2019 oft gleich in eine Regierung mit Netanyahu ein, daher meist nur eine Wahl 2019 bis 2022 statt fünf. Drittens bleiben die arabischen Listen vereint und ihre Wähler gehen zur Wahl wie 2015. Viertens nimmt die Knesset in wenigen Läufen den gemeinsamen Staat mit gleicher Staatsbürgerschaft an, eingebracht von rechten Parteien (Nachlauf hier, Lauf 271). Fragen FDV und FDW.

| | |
| --- | --- |
| Zweig | fable, Stand der Läufe 3ca92ba |
| Großlauf 3 | 300 Läufe, Startwerte 0 bis 299, Pascals Rechner, Ordner auf main, uebergabe/grosslauf |
| Neu | 405 Auswertung mit Zielrahmen je Wert und je Lauf (tests/verlauf/zielrahmen.py, in auswertung.py) |
| Proben | sperre_probe63.py (386 in der Regierungsbildung), yachad_probe63.py (Yachad allein an der Hürde), Werkzeuge in /home/claude/werkzeug/gl3 |
| Nachlauf hier | die 300 Startwerte auf 3ca92ba (Linux), fertig. Im Mittel gleich Großlauf 3 (Likud 32 / 30 / 30 / 31 / 31, unter 12 22, zwei größte 59 / 55 / 51, Blau-Weiß 30, Gantz 10 / 26, Otzma berichtigt 78, Absurdes 1 Lauf) |
| Nächste Nummer | Änderung 406, Frage FDX, Problemliste 217, Bericht v64 |

## Zieltabelle

Likud an den Tagen 2019a / 2019b / 2020 / 2021 / 2022 und nach Reihenfolge an der 1. / 2. / 3. Wahl ab 2019, Mitte. Haredim als Stimmen. Yesh Atid in Sitzen je Halbjahr 2016 H1 bis 2018 H2.

| Wert | Ziel und echt | Großlauf 3 (300) | G10 (72) | Großlauf 3, Startwerte von G10 (72) | Großlauf 1 (300) | Großlauf 2 (280) |
| --- | --- | --- | --- | --- | --- | --- |
| Likud an den Tagen | ab 29 (35 / 32 / 36 / 30 / 32) | 32 / 30 / 29 / 30,8 / 31 | 32,5 / 31 / 30 / 31 / 31 | 32 / 31 / 30 / 31 / 31 | 24 / 23 / 20 / 22 / 22 | 26 / 24 / 22 / 23 / 23 |
| Likud nach Reihenfolge | ab 29 | 33 / 33 / 32 | 32 / 33 / 33 | 32,5 / 32 / 33 | 25 / 23 / 23 | 27 / 24 / 23 |
| Likud unter 12 (Läufe) | 0 | 18 (6 %) | 4 | 4 | 140 | 117 |
| zwei größte | 70 / 65 / 69 | 60 / 55 / 53 | 56,5 / 55 / 51,5 | 58 / 54,5 / 50 | 49 / 44 / 45 | 52 / 46 / 46 |
| Blau-Weiß | ab 30 (35) | 30 | 30 | 30 | 25 | 26 |
| Haredim Stimmen | 11,8 / 13,5 / 13,7 | 11,58 / 11,66 / 11,68 | 11,64 / 11,72 / 11,61 | 11,67 / 11,89 / 11,69 | 11,50 / 12,47 / 12,55 | 11,39 / 12,35 / 12,44 |
| Traditionelle Likud / Blau-Weiß | 47 bis 55 / 22 bis 39 | 54,1 / 18,3 | 53,7 / 16,9 | 53,5 / 16,1 | 45,9 / 11,9 | 48,8 / 11,8 |
| Gantz erste Umfrage / Höchstwert allein | 12 bis 15 / 19 bis 24 | 10 / 28 | 11 / 24,5 | 11 / 25 | nicht erfasst | nicht erfasst |
| Yesh Atid 2016 bis 2018 | 16 bis 24 / 21 bis 27 / 22 bis 29 / 14 bis 27 / 16 bis 27 / 11 bis 20 | 15,5 / 17,7 / 18,8 / 19,1 / 18,8 / 18 | 15,4 / 17,4 / 18,3 / 18,6 / 18,7 / 17,7 | 15,4 / 17,4 / 18,3 / 18,9 / 18,8 / 17,7 | 18,2 / 17,1 / 17,5 / 18,1 / 18,2 / 18,2 | 17,8 / 17,3 / 17,2 / 18 / 18,2 / 18,4 |
| Zehut an der ersten Wahl nach 2015 | tritt an, 2,73 %, scheitert | Auflösung 251, scheitert 26, Sitz 13, Verzicht 10 | Auflösung 54, scheitert 10, Sitz 6, Verzicht 2 | Auflösung 57, scheitert 10, Sitz 3 | Auflösung 224, scheitert 28, Sitz 8 | Auflösung 211, scheitert 20, Sitz 5 |
| Otzma ohne Sitz 2019a | höchstens ein Viertel | 128, berichtigt 83 (28 %) | 27, berichtigt 18 (25 %) | 30 | 115 | 112 |
| Absurdes (Läufe) | 0 | 3 (Lauf 76, 81, 117) | 0 | 0 | 108 | 53 |
| Startwahl, Block / jede Liste auf einen Sitz | 60 bis 62 / 30 von 36 | ok / 295 von 300 | ok / 72 von 72 | ok / 72 von 72 | 17 außerhalb / 230 | 13 außerhalb / 211 |
| Regierung ohne Likud | ab ein Zehntel | 31 | 7 | 7 | 128 | 104 |
| Liste Gantz mit Yesh Atid | Auskunft | 176 von 286 | 42 von 68 | 37 von 68 | 179 von 288 | 185 von 277 |
| Wahlen 2019 bis 2022 | 5 | Mitte 2, eine in 131 von 300 | | | | |
| arabische Sitze 2019a | 10 | 14 (nicht im Band) | | | | |

Großlauf 1 lief auf da57595 (13. Dezember), Großlauf 2 auf d0e656e (14. Dezember). Gegen beide ist G10 in fast jedem Wert besser, am deutlichsten beim Likud (unter 12 in 6 % statt 42 bis 47 %) und bei Absurdes (3 statt 53 bis 108).

## 1 Auswertung erweitert

tests/verlauf/zielrahmen.py gibt den ganzen Zielrahmen wie die Zieltabelle aus, je Wert mit dem Anteil der Läufe außerhalb, und je Lauf eine Zeile (Likud 1. / 2. / 3. Wahl, zwei größte, Blau-Weiß, Haredim, Traditionelle, Gantz, Yesh Atid je Halbjahr, Zehut, Otzma, Absurdes, Block, Regierung ohne Likud, Liste Gantz mit Yesh Atid, Zahl der Werte außerhalb). auswertung.py ruft es am Ende auf. Probe auf den 72 Läufen von G10, alle Werte gleich v62 (Eintrag 405).

Dabei gefunden, ein Fehler der Messung. Otzma ohne Sitz am Stichtag 2019a zählte einen Verzicht gegen Zusage als ohne Sitz, weil das Feld verzicht am Stichtag nach der Wahl schon zurückgesetzt ist. Berichtigt in einer eigenen Zeile (Großlauf 3 83 statt 128 von 300, G10 18 statt 27 von 72). auswertung.py zeigt jetzt für 2019a, 2022 und 2026 je eine berichtigte Zeile neben der alten. 2022 und 2026 ändern sich nicht, dort liegt der Stichtag vor der Wahl oder es gibt keine Wahl.

Ausreißer je Lauf. Zahl der Werte außerhalb des Rahmens (von 10 gezählten) in Großlauf 3, 1 bis 2 in 43 Läufen, 3 bis 5 in 228, 6 bis 8 in 29. Kein Lauf fällt überall heraus, die meisten liegen bei Duell, Traditionellen, Gantz und Zehut daneben, was alle Läufe betrifft.

## 2a Gleichheit mit G10

| Satz | gleich G10 (bis auf die Rechenzeit) |
| --- | --- |
| Läufe 0 bis 35 | 1 von 36 (Lauf 0) |
| Läufe 100 bis 135 | 2 von 36 |

Der Stand stimmt (stand.txt fable 3ca92ba). Lauf 1 hier auf 3ca92ba ist gleich G10, mit Python 3.13 und mit Python 3.14.6. Auch mit einem Rechenfaden wie in grosslauf.py wird er hier nicht gleich dem Großlauf. Auf Pascals Rechner weicht er ab. Der Unterschied liegt also an Rechner oder numpy (Windows), nicht am Stand und nicht an grosslauf.py. Die Läufe gehen an zufälligen Tagen auseinander, die Startwahl ist in allen 72 gleich, in 15 der 69 abweichenden Läufe weicht schon eine Umfrage vor 2019 ab, in den übrigen erst ab 2019. Wahrscheinlich kippt eine winzige Rundungsdifferenz irgendwann eine Entscheidung. Im Mittel ist Großlauf 3 gleich G10 (Spalte Startwerte von G10 in der Zieltabelle, Abweichungen in der Größe des Zufalls). Ich werte Großlauf 3 deshalb als gültige Messung von G10. Folge für die Spuren, einen Lauf aus dem Großlauf kann ich hier nicht nachrechnen. Für Proben nehme ich Läufe hier mit demselben Muster, und die 300 Startwerte laufen hier nach.

## 2b Zuordnung zu den drei Ursachen

| Ursache | was im Großlauf daneben liegt | Spur aus den Läufen |
| --- | --- | --- |
| U1 Neuheitsbonus von Gantz nur im Säkularen Zentrum | Gantz Höchstwert 28 (über 24 in 173 von 287), erste Umfrage 10. Blau-Weiß bei den Traditionellen 18,3 (in 71 % unter 22). Duell 60 / 55 / 53. Arbeitspartei an der 1. Wahl 9,5 Sitze (echt 6) | Yesh Atid fällt (Mitte der Läufe) von 18 Sitzen in der letzten Umfrage vor der Gründung auf 5,2 % beim ersten Ereignis Listen danach. Gantz zieht im Zentrum, die Arbeitspartei behält dort 17,7 %. In den 181 Läufen, in denen Yesh Atid nicht ganz einbricht, hat Blau-Weiß an der 1. Wahl im Zentrum 49 %, in der Peripherie 35 %, bei den Traditionellen 16,7 %. Wo Yesh Atid ganz einbricht (13 Läufe), ist die Liste Gantz größer (32 Sitze, Duell 64), es fehlen also die Wähler außerhalb des Zentrums, nicht die von Yesh Atid. Probe gruendung62 (v62), ohne Neuheitsbonus verliert Yesh Atid in der Woche nur ein Siebtel |
| U2 Bonus für das Amt zwischen den Wahlen 0,5 | Likud in den Umfragen 2016 bis 2018 Mitte je Lauf 29,2 Sitze (echt 25,7), über 27,7 in 228 von 300. Yesh Atid 2016 H2 und 2017 H1 unter dem Rahmen (91 und 90 % der Läufe). Teil des Duells | likud_umfrage_1618 je Lauf. Gegenprobe v798 (v62) mit 0, Likud 24,8 bis 26,7, zwei größte 61,5 / 58,5 / 57 statt 56,5 / 55 / 51,5. Yesh Atid steigt damit nicht (14,6 bis 15,8), U2 erklärt den Likud, nicht Yesh Atid |
| U3 Eichung der Startbindung | Likud unter 12 in 18 Läufen, Likud bei den Traditionellen 54,1 / 51,0 / 50,1 % an der 1. / 2. / 3. Wahl, Likud verliert von der 1. zur 3. Wahl mehr als 5 Sitze in 65 von 265 Läufen | Fehler in der Eichung gefunden (unten). Die Bindung selbst steht nicht in den Läufen, ihr Sinken (179) ist nur aus Proben belegt |

Fehler in der Eichung der Startbindung (eich_bindung.py, Lauf für den Standard s582). Drei Startwerte liegen außerhalb ihrer Grenzen, Yesh Atid im Zentrum 0,25 bei Grenzen 0,35 bis 0,68 (Wahlgeschichte nach 398 jetzt 0,6), Meretz im Zentrum 0,73 bei 0,90 bis 0,95 (feste Untergrenze Wahlgeschichte plus 0,2), Yachad bei den Traditionellen 0,13 bei 0 bis 0. Die Rechnung setzt diese Werte auf die Grenze, bevor sie anfängt, gibt als Startfehler aber den Fehler vor dem Setzen aus. Danach hört sie nach 6 Schritten auf (2 Sekunden). Das Ergebnis ist schlechter als der Start (0,30 auf 0,72), ohne Ausgangswert Shas 13,4 statt 5,8 %, Zionistische Union 10,9 statt 16,8. Die Eichung am Wahltag gleicht das 2015 über den Ausgangswert aus, der Ausgangswert halbiert sich aber mit jeder Wahl. Damit trägt ab 2019 eine Bindung, die nicht auf 2015 geeicht ist. Wie stark das den Likud und die Haredim ab 2019 verschiebt, ist nicht gemessen.

Likud unter 12, zwei Muster (17 Läufe mit Absturz an einer Wahl). 3 Läufe 2020 mit Gantz über 24 (Lauf 141, 169, 228, U1). 14 Läufe 2022 bis 2026 mit Austritten aus dem Likud zu neuen Parteien (Regev, Galant, Danon, Sa'ar, Barkat, je 2 bis 12 Austritte in den zwei Jahren davor) und meist nach einer Verurteilung von Netanyahu. Ob die Austritte aus der sinkenden Bindung kommen (U3), zeigen die Läufe nicht, ich führe sie deshalb auch in 2c.

## 2c Was keiner der drei Ursachen zuzuordnen ist

| Nr | Befund | Häufigkeit | Spur | Fehler gegen das Doc |
| --- | --- | --- | --- | --- |
| a | Gesperrte Politiker werden Chef einer Partei | 11 Fälle in 9 Läufen von Großlauf 3 (6 weitere waren vorher begnadigt und zählen nicht), darunter Absurdes Lauf 81 | Lauf 81, Netanyahu 27.12.2021 verurteilt (7 Jahre), führt 2026 einen Flügel im Likud an, spaltet sich ab und wird am 17.08.2026 Chef der Partei Netanyahu. Wege, Herausforderung (Ben-Gvir stürzt 2024 Gopstein trotz Sperre, Lauf 170), Gründung (Bennett 2020, 2022 bis 2025 in Lauf 189 und 249, Barkat 2026, Yishai 2023), Shas (Deri eine Woche nach dem Urteil, Lauf 22). fluegel_anfuehrer (kern/politiker.py) prüft die Sperre nicht. Gegenprobe Lauf 106 hier, Katz wird 2022 Chef des Likud, war aber am Tag des Urteils begnadigt worden | ja, Doc Skandale, Sperre, darf nicht Chef der Partei |
| b | Arabische Liste mit Hadash als Partner des Likud | 2 Läufe (76, 117) | Lauf 76, Wahl 12.12.2022, Regierung Likud, Kulanu, Shas, UTJ mit der Liste Ra'am+Hadash bis 2025. Kein Unmut über die alte Regierung (der Likud regierte schon). Die Mitglieder einer Fraktion prüfen je für sich (312, Grenze −15). Lauf 117 ebenso 2026 in einer Nachverhandlung. Hier nicht nachrechenbar (2a), Nachlauf läuft | offen, ob Hadash nach dem Doc so weit gehen kann |
| c | Gantz regiert nach der ersten Wahl ab 2019 mit Netanyahu, deshalb meist nur eine Wahl 2019 bis 2022 | Regierung nach der ersten Wahl in 206 von 300, davon 79 mit Gantz oder Yesh Atid bei rechtem Block unter 61. Eine Wahl 2019 bis 2022 in 131 Läufen, Mitte 2 (echt 5) | Stand der Verfahren gegen Netanyahu an der ersten Wahl ab 2019. Ermittlung läuft 65 Läufe, davon Gantz in der Regierung 48, im Mittel 1,97 Wahlen. Anklage 114 Läufe, keine Regierung 64, im Mittel 2,49. Probe Lauf 27 hier, die Sperre aus 386 greift (liberal_gegen wahr für Gantz), wirkt aber nur im Bonus für das Amt. In der Regierungsbildung zählt nach 178 und 386 erst die Ankündigung, das Lager über die Sperre (362) bleibt nach der Entscheidung zu v51 hinter dem Schalter lager_sperre | nein, der Code folgt dem Doc. Echt schlossen Gantz und Lapid Netanyahu schon im Januar 2019 aus, die Ankündigung kam am 28. Februar 2019 |
| d | Yachad tritt allein an und scheitert | 229 mal 2016 bis 2026, an der ersten Wahl ab 2019 in 48 Läufen | Probe Lauf 1 hier, 16.09.2019, Wert der Eigenständigkeit 23 (10 plus 40 mal Bindung 0,134, mal 1,5 für den Egoisten Yishai) gegen Kosten 15, Kasse im Plus, also tritt Yachad klar unter der Hürde an. Mit einem Chef vom Typ Egoist, Volkstribun oder Überzeugter ist der Wert nie unter 15, eine solche Partei löst sich nur auf, wenn die Kasse im Minus ist (Kosten 30) | nein, Regel von Pascal (5. Dezember), 393 greift nur bei Listen |
| e | Otzma ohne Sitz 2019a, 2022 und 2026 | 2019a 83 von 300 berichtigt (28 %, Grenze 25 %), 2022 147, 2026 155 | 2019a an der ersten Wahl ab 2019 Verzicht 47 (für UTJ 14, Shas 14, Jüdisches Heim 11, als ohne Sitz gezählt, Fehler der Messung), Auflösung 44, keine Wahl 2019 18. 2022 und 2026 gibt es in 97 und 100 dieser Läufe im Jahr keine Wahl, gemessen wird dann die Wahlabsicht ohne gemeinsame Listen, in der Otzma allein unter der Hürde liegt, in 50 und 55 Läufen hat sich Otzma vorher aufgelöst | nein. 2022 und 2026 zu zwei Dritteln eine Folge der Messung ohne Wahl |
| f | Arabische Listen über dem Band | 2019a 14 (echt 10), 2019b 15, 2021 14, 2022 14 | Arabische Stimmen an der ersten Wahl ab 2019 im Spiel 7,5 % mehr als 2015 (alle Stimmen 9,4 % mehr), nur eine arabische Liste in 270 von 300 Läufen. Echt fiel die Beteiligung im April 2019 auf 49 % nach 63 % 2015, die Liste war in Hadash-Ta'al (6) und Ra'am-Balad (4) zerfallen | offen, ob das Doc die Beteiligung an den Streit der Listen bindet |
| g | Likud tritt an einer Wahl nicht an | 1 Lauf (220, Wahl 22.05.2023) | kein Eintrag in schicksal, Netanyahu Chef, nicht gesperrt. Grund nicht im Lauf vermerkt, hier nicht nachrechenbar | ja, wenn der Likud ohne Grund fehlt |
| h | Russischsprachige, Blau-Weiß zu stark | Yisrael Beiteinu 32,2, Likud 22,6, Blau-Weiß 33,6 % (echt 40,2 / 26,7 / 15,1) | wie 176 | nein |
| j | Die Knesset nimmt den gemeinsamen Staat mit gleicher Staatsbürgerschaft an | Großlauf 3 1 Lauf (67, November 2026, ohne Wahl danach). Nachlauf hier 4 Beschlüsse in 3 Läufen, in 265 und 271 mit Folgen | Lauf 271 hier mit Chronik. Mai und Oktober 2023 aktuelles Thema (PR), 29.01.2024 bringt die Liste Sa'ar, Jüdisches Heim, Yisrael Beiteinu das Gesetz ein, 26.02.2024 angenommen mit 74 zu 0, Likud, Shas und Otzma+Tkuma brechen dabei ihr Kerninteresse. Ende 2024 werden 2,7 Mio. Palästinenser Bürger, arabische Stimmen 30 % statt 10 %, die Liste Ra'am+Hadash 33 Sitze, danach Absurdes (Ra'am+Hadash mit Yisrael Beiteinu in der Regierung 2025). Lauf 265 ebenso, arabische Listen 27 bis 29 Sitze. Im Gesetz ist ja −100 auf Nation, rechte Parteien müssten es ablehnen. Wo im Einbringen oder in der Abstimmung die Richtung kippt, ist noch nicht gefunden | wahrscheinlich ja, Doc Kerninteressen (ja −100, nein +20) |
| i | Haredim an der 2. und 3. Wahl | 11,66 / 11,68 (echt 13,5 / 13,7) | die Traditionellen wählen an der 1. / 2. / 3. Wahl zu 7,5 / 7,6 / 7,2 % Shas oder UTJ, der Zuwachs fehlt (177) | nein |

Die Zahl der Wahlen ist der größte Punkt außerhalb von U1 bis U3. Sie hängt an Gantz in der Regierung (c) und am Block (rechter Block ohne Yisrael Beiteinu an der ersten Wahl Mitte 60, ab 61 in 132 von 300, echt 60).

## 2d Wege für die Runde nach dem Großlauf (noch nichts gebaut)

| Ursache oder Punkt | Weg |
| --- | --- |
| U1 | Lücke im Doc, wie sich der Neuheitsbonus einer Partei mit nur einem Zielmilieu verteilt. Frage FDV |
| U2 | nach FDT, Bonus zwischen den Wahlen 0, zusammen mit U1 messen (170, 196). Erwartet nach v798 Likud in den Umfragen im Rahmen, Duell plus 3 bis 5 |
| U3 | zuerst den Fehler in eich_bindung.py beheben (Startwerte vor der Rechnung in die Grenzen und den Startfehler danach ausgeben, so lange rechnen, bis der Fehler wirklich fällt, sonst den Start behalten, Grenzen von YA, Meretz und Yachad gegen 398 und das Doc prüfen). Dann neu eichen und die Bindung je Halbjahr in einer Probe ansehen (179). Erst wenn sie dann noch von selbst sinkt, ist es eine Regel |
| 2c a gesperrte Chefs | Fehler gegen das Doc. Sperre prüfen bei Flügelanführer, Gründung, Herausforderung und Nachfolge. Neuer Prüfpunkt Absurdes, gesperrter Politiker als Chef |
| 2c c Gantz unter Netanyahu | Frage FDW |
| 2c b Hadash mit dem Likud | im Nachlauf hier nicht in dieser Form aufgetreten (nur Lauf 271 als Folge von j). In der Runde mit einer Probe auf die Summen der Mitglieder einer Fraktion (312) suchen |
| 2c g Likud tritt nicht an | im Nachlauf hier nicht aufgetreten, Prüfpunkt Absurdes, Wahl ohne Liste mit dem Likud |
| 2c j gemeinsamer Staat | Lauf 271 hier mit einer Probe auf Einbringen (Wert, Druck, Richtung) und Abstimmung nachrechnen, dann berichtigen. Prüfpunkt Absurdes, gemeinsamer Staat angenommen, und arabische Listen über 20 Sitze |
| Messung | ohne Sitz an Stichtagen ohne Wahl misst die Wahlabsicht ohne gemeinsame Listen. Vorschlag, dort die Listen der letzten Wahl als Annahme nehmen oder den Wert nur an Jahren mit Wahl zählen |

## 2e Vorschlag für die Liste nach dem Strich

| Gruppe | Punkt | Begründung |
| --- | --- | --- |
| voraussichtlich im Rahmen | Likud an den Tagen und nach Reihenfolge, Blau-Weiß, Startwahl, Haredim an der 1. Wahl, Likud in den Umfragen (nach U2) | schon heute im Rahmen oder nach v798 gemessen |
| voraussichtlich im Rahmen nach U1 und U2 | Gantz Höchstwert, Blau-Weiß bei den Traditionellen | hängt an FDV, noch nicht gemessen |
| Blocker | Absurdes (gesperrte Chefs, Hadash mit Likud, Likud ohne Liste, gemeinsamer Staat) | Grenze 0, a, g und j sind Fehler gegen das Doc |
| Blocker oder bekannte Abweichung, Entscheidung Pascal | Zahl der Wahlen 2019 bis 2022 (Mitte 2, echt 5) | hängt an FDW. Ohne Regel bleibt sie weit weg, das ist die prägende Zeit der Epoche |
| bekannte Abweichung | Duell (nach v798 etwa 61 / 58 / 57 statt 70 / 65 / 69) | auch mit U2 noch 9 bis 12 Sitze unter echt, der Rest hängt an U1 |
| bekannte Abweichung | Haredim an der 2. und 3. Wahl (177), 11,7 statt 13,5 % | 2 Punkte, Zuwachs von Shas 2019 echt aus einer Kampagne bei den Traditionellen, kein Mechanismus im Spiel |
| bekannte Abweichung | Otzma ohne Sitz 2019a (178), berichtigt 28 % | knapp über der Grenze von 25 % |
| bekannte Abweichung | Zehut (199), löst sich meist auf | nach FDU nur noch über das Thema bis zum Ereignis Listen, Wirkung klein |
| bekannte Abweichung | Russischsprachige (176) | liegt schon 2015 zu tief bei Yisrael Beiteinu, Startdaten |
| bekannte Abweichung | Yesh Atid 2016 H2 und 2017 H1 unter der Spanne | U2 hebt Yesh Atid nicht (v798) |
| bekannte Abweichung oder Frage | arabische Listen über dem Band (2c f) | vier Wahlen über dem Band, echt durch Spaltung und Boykott, kein Mechanismus im Spiel |
| bekannte Abweichung | Yachad allein gescheitert (2c d) | Folge der entschiedenen Regel zur Eigenständigkeit, wo es antritt, verfallen rechts etwa 1,8 % der Stimmen |

## Fragen

FDV. Eine neue Partei bekommt in den ersten Monaten einen Neuheitsbonus, aber nur in ihren Zielmilieus. Die Partei Gantz hat nach dem Doc nur ein Zielmilieu, das Säkulare Zentrum, weil ihr Chef dort herkommt. Dort sitzen die Wähler von Yesh Atid. Gantz nimmt deshalb Yesh Atid in einer Woche zwei Drittel ab, erreicht die Traditionellen aber kaum (Blau-Weiß dort 18 statt 22 bis 39 %) und die Arbeitspartei behält ihre Wähler. Echt nahm Gantz der Arbeitspartei mehr ab als Yesh Atid und war bei den Traditionellen stark. Der Bonus in allen Milieus schießt weit über (v799, Gantz erste Umfrage 33). Lösungsvorschlag, eine Partei mit nur einem Zielmilieu bekommt für den Neuheitsbonus ein zweites, das Milieu mit dem kleinsten Abstand zu ihren Positionen nach dem ersten. Der Bonus bleibt 2,0, er verteilt sich nur auf zwei Milieus wie bei den meisten Startparteien. Erst messen, dann in den Standard.

FDW. Nach der ersten Wahl ab 2019 geht Gantz in 79 von 300 Läufen gleich in eine Regierung mit Netanyahu, obwohl der rechte Block keine Mehrheit hat. Von allen 116 Regierungen nach dieser Wahl mit Gantz oder Yesh Atid entstehen 90, während gegen Netanyahu nur ermittelt wird (48) oder die Ermittlung eingestellt ist oder fehlt (42), nur 13 unter Anklage. Nach 386 sperrt ein liberaler Chef den Ministerpräsidenten schon ab der Ermittlung, das wirkt aber nur auf die Wähler (Bonus für das Amt), in der Regierungsbildung erst ab der Ankündigung (178), und das Lager über die Sperre (362) bleibt nach der Entscheidung zu v51 hinter einem Schalter. Deshalb gibt es meist nur eine Wahl 2019 bis 2022 statt fünf. Lösungsvorschlag, die Sperre aus 386 gilt auch in der Regierungsbildung (liberale Chefs gehen nicht unter einen Ministerpräsidenten, gegen den ermittelt wird, Vorbild Gantz und Lapid Januar 2019). Die 42 Läufe ohne laufende Ermittlung bleiben davon unberührt, dort hängt es an der Altlast (196). Erst messen, mit der Zahl der Wahlen, dem Likud und Regierung ohne Likud.

## Quellen

- IDI, Beteiligung in arabischen und drusischen Orten April 2019 49,2 %, Hadash-Ta'al 6 und Ra'am-Balad 4 Sitze, https://en.idi.org.il/articles/26602 und https://www.idi.org.il/en.idi.org.il/articles/28260
- Al-Monitor, Beteiligung 49 % im April 2019 nach 63 % 2015, https://www.al-monitor.com/pulse/originals/2019/06/israel-elections-united-arab-list-knesset-seats.html
- Konzept v338, Abschnitt Skandale, Sperre (darf nicht Chef der Partei), Verhandlungen zwischen Parteien (gemeinsame Liste mit Fraktion)
- doc_aenderungen 178, 312, 362, 364, 386, 393, 398, 405
