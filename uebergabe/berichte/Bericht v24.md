# Bericht v24 (9. Dezember 2026, Übernahme von Fable, Auftrag vom 8. Dezember mit der Entscheidung DM, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger (Stand 9. Dezember, 4:25 Uhr)

| Was | Stand |
| --- | --- |
| Standard | v211 (211 bis 216 an, 214 und 215 an, Eichung des Wahltags für 214 und 215 in daten/eich_wahltag_gegen.json), 1079 s, 10 Werte außerhalb des Bands, feste Tests grün |
| Rot im Standard | frühe Wahlen bis Mitte 2018 (11 von 29), Mittepartei über 30 (0 von 36), Wahlen 2019 bis 2022 und 2015 bis 2026 nicht im Band, Likud 2020, 2022, 2026 unter dem Band, arabische Listen über dem Band |
| Schalter (aus) | KT_AN=rote_linie_anklage (DN), protest_deckel (DQ), liste_eigen (DO), ROB=FRAKTION=0.25 (Variante DO), KT_AMT_BETA, KT_AMT_PRINZ, KT_AMT_KOMPR (DD). Messschalter für Standardteile KT_AUS=russ_gewichte, trad_bindung, anklage_einmal, liste_modell, rat_liste, KT_AN=raam_rat |
| Verläufe | v204 bis v215 unter uebergabe/berichte/verlauf_v2xx_*.txt, Rohdaten uebergabe/daten/verlauf_v2xx (v207 ist bitgleich v206, nur Dauer) |
| Werkzeuge | uebergabe/diag/likud_listen.py, likud_liste_teile.py, dl_auswertung.py, gegenproben_214_215.py, kulanu_hebel.py, anreiz_likud.py. Einzelläufe neben einem Verlaufstest mit VERLAUF_ORDNER=..., VERLAUF_BIS=... |
| Nächste Nummer | doc_aenderungen 217, Fragen ab DR |

## Das Kritische zuerst

| Nr | Befund | Zahl |
| --- | --- | --- |
| 1 | Die Dauer ist auf dieser Maschine rot, schon beim alten Standard. Derselbe Code wie v200 (alle 36 Läufe gleich bis aufs Bit) braucht hier 1460 statt 1225 Sekunden. Die Maschine hat 2 Kerne wie vorher, ein Lauf ist etwa 20 % langsamer | 1460 s (Grenze 1200) |
| 2 | 213 kostet Rechenzeit. Die Parteien rechnen jede gemeinsame Liste im Wählermodell durch, auch bei jeder Prüfung von Anschluss und Fusion (alle 4 Wochen). Rechenzeit aller Läufe v205 3012 s statt 2843 s | plus 6 % |
| 3 | Umbau auf schnellere Rechnung mit gleichem Ergebnis begonnen. Lauf 9 bis aufs Bit gleich, Rechenzeit 82 auf 67 s. Ein ganzer Verlauf zur Prüfung folgt | minus 18 % in Lauf 9 |
| 4 | Die Abschlussbedingung ist nicht erreicht | Problemliste v24 |

Die Dauer ist eine feste Prüfung und wird nicht gelockert. Bis der Umbau reicht, gilt die Dauer der Zwischenläufe nicht, ihre Ergebnisse schon.

## Stand je Punkt des Auftrags

| Punkt | Stand |
| --- | --- |
| 1 Standard neu (v204) | erledigt. Ergebnis gleich v200, 1460 s. Rohdaten uebergabe/daten/verlauf_v204, Text uebergabe/berichte/verlauf_v204.txt, amtliche Wahldaten uebergabe/daten/wahl_echt |
| 2 211, 212, 213 im Standard | erledigt (v205), Gegenproben unten. Gemeinsame Listen des Likud gemessen, Frage DO |
| 3 DL (216) | erledigt, im Standard, frühe Wahlen bis Mitte 2018 jetzt 7 von 28 (grün) |
| 4 214, 215 | erledigt, beide im Standard (v211). Likud 2019 im Band, aber frühe Wahlen und Mittepartei rot |
| 5 Kulanu | gemessen, kein Hebel ohne neuen Mechanismus gefunden, Frage DP |
| 6 Patt | DN gebaut (aus) und gemessen (v210). Halbiert die Regierungen mit Mitte-links unter Anklage, bringt aber keine wiederholten Wahlen |
| 7 alles zusammen, Stärke 1,5 | Standard v211 gemessen. Stärke 1,5 mit Prinzipientreuen 0,25 bricht die feste Prüfung der Richtungen, 1,25 (v215) bringt keinen klaren Gewinn |

## Punkt 2, 211 bis 213 (v205 gegen v204)

| Größe | v204 | v205 |
| --- | --- | --- |
| Werte außerhalb des Bands | 14 | 14 |
| UTJ oder Shas mit einer Partei ohne Rat | 7 Listen in 6 Läufen | 0 |
| Listen ab 4 Parteien | 89 | 70 |
| Likud auf einer gemeinsamen Liste (alle Wahlen ab 2016) | 61 | 54 |
| Regierung ohne Likud | 9 | 15 |
| frühe Wahl bis Mitte 2018 | 8 von 28 | 9 von 28 |
| Likud erste Wahl 2019, Mitte | 23 | 22,4 |
| Ra'am ohne Sitz 2026 | 26 | 12 |
| Rechtsblock erste Wahl 2019, Mitte | 53 | 55 |

Gegenproben DM. UTJ tritt nie mit einer Partei ohne Rat an (0). Ra'am und Balad stehen in allen 41 Wahlen bis 2019 auf einer gemeinsamen Liste, die Vereinte Liste bleibt möglich. Abbas wird bis 2018 Chef von Ra'am in 26 von 36 Läufen (davon 15 im Jahr 2018), in 10 Läufen nie. Ra'am 2021 und 2022 meist mit 6 bis 8 Sitzen auf einer Liste, ohne Sitz 2022 in 2 Läufen. Der Doc-Text zum Rat steht in doc_aenderungen 211 und 212.

### Warum der Likud auf gemeinsamen Listen landet

Gemessen mit uebergabe/diag/likud_listen.py (alle Wahlen) und uebergabe/diag/likud_liste_teile.py (Zerlegung der Summe des Likud Zeile für Zeile beim Ereignis Listen, Läufe 1, 2 und 3).

| Größe | Wert |
| --- | --- |
| Listen mit dem Likud (v205) | 54 in 157 Wahlen, davon 46 ab 2021 |
| Partner | Yisrael Beiteinu 20, neue Parteien 17 (oft Abspaltungen vom Likud), Jüdisches Heim 14, Yachad 11, Tkuma 11, Kulanu 8, Otzma 2 |
| Auslöser | beim Likud Nähe (30 von 54), bei den Partnern meist Hürde |
| Summe des Likud, Beispiele | Likud mit Jüdischem Heim und Bennett 2017 +76 (Wert der Fraktion +51, Chance auf das Amt +20, Groll −6). Likud mit Sa'ar und Regev 2019 +62 (Fraktion +56, Amt +16, Groll −21). Likud mit Tkuma, Otzma und Yachad 2021 +101 (Amt +58, Fraktion +42) |

Der Likud verliert nichts, wenn er Partner an der Hürde aufnimmt. Er gewinnt über den Wert der Fraktion (der Chef zählt die erwarteten Sitze der Partner halb, Doc Block 3, Wert S) und über die Chance auf das Amt (sonst verlorene Stimmen rechts zählen). Echt trat der Likud nach 2015 nur einmal gemeinsam an, mit Kulanu im September 2019 nach der Fusion vom Mai 2019 (Quelle unten). Netanyahu drängte stattdessen die kleinen rechten Parteien, sich untereinander zu verbinden (2019 Union der Rechten mit Otzma, Yamina).

### Likud auf gemeinsamen Listen im neuen Standard und mit halbem Wert der Fraktion (v212)

Mit 214 und 215 sinkt die Zahl schon von selbst, der Likud ist stärker und braucht die Kleinen seltener. Variante v212 mit dem Wert der Fraktion 0,25 statt 0,5 (ROB=FRAKTION=0.25, gilt für alle Listen).

| Größe | v206 | v211 (Standard) | v212 (Fraktion 0,25) |
| --- | --- | --- | --- |
| Likud auf einer gemeinsamen Liste (alle Wahlen ab 2016) | 73 in 161 | 32 in 132 | 23 in 133 |
| Liste Gantz mit Yesh Atid | 10 Läufe | 3 | 0 |
| Mittepartei über 30 | 5 | 0 | 2 |
| Werte außerhalb des Bands | 14 | 10 | 9 |
| Likud erste Wahl 2019, Mitte | 23,1 | 29,5 | 28,0 |

Der halbe Wert der Fraktion nimmt dem Likud ein Viertel seiner Listen, aber auch die Liste Gantz mit Yesh Atid ganz. Ich empfehle ihn deshalb nicht.

### Vorschlag DO gemessen (v214, KT_AN=liste_eigen)

| Größe | v211 | v214 (DO) |
| --- | --- | --- |
| Likud auf einer gemeinsamen Liste | 32 in 132 Wahlen | 40 in 138 |
| davon mit neuen Parteien (meist Abspaltungen vom Likud) | 9 | 22 |
| Listen ab 4 Parteien | 64 | 45 |
| Liste Gantz mit Yesh Atid | 3 | 6 |
| Werte außerhalb des Bands | 10 | 9 |
| Rechenzeit aller Läufe | 2134 s | 2416 s (1248 s auf der Uhr, rot) |

Der Vorschlag wirkt nicht wie gedacht. Die alten kleinen Partner des Likud gehen seltener mit ihm (Jüdisches Heim 7 auf 3, Otzma 4 auf 0, Kulanu 8 auf 4), dafür kehren Abspaltungen vom Likud öfter auf seine Liste zurück (9 auf 22), und die Rechnung des Werts der Eigenständigkeit bei jedem Einstellen kostet 13 % Rechenzeit. Ich empfehle DO in dieser Form nicht.

## Punkt 3, DL (216)

Gemessen mit uebergabe/diag/zufriedenheit_quellen.py über 36 Läufe bis Mitte 2018 oder bis zur ersten vorgezogenen Wahl, ausgewertet mit uebergabe/diag/dl_auswertung.py. Rohdaten uebergabe/daten/dl.

| Größe | ohne 216 | mit 216 |
| --- | --- | --- |
| Partner auf Stufe 3 oder schlechter | 32 (in 22 Läufen) | 25 (in 16 Läufen) |
| Austritte und Rauswürfe | 24 | 21 |
| Läufe mit Wahl vor Juli 2018 | 14 | 12 |
| Abzug aus Verfahren je Lauf | 110 Punkte (447 Fälle) | 17 Punkte (60 Fälle) |

Im Verlauf (v206 gegen v205, 36 Läufe). Frühe Wahl bis Mitte 2018 bei Block ab 61 von 9 auf 7 von 28 (grün), Likud an der ersten Wahl 2019 Mitte 21 auf 23,1, Mittepartei über 30 in 5 Läufen, Liste Gantz mit Yesh Atid in 10 Läufen, Regierung ohne Likud 14, Werte außerhalb des Bands 14 wie vorher. Text uebergabe/berichte/verlauf_v206_mit_216.txt, Rohdaten uebergabe/daten/verlauf_v206.

Gegenprobe. Mit 216 kostet eine Ermittlung die Partner nichts mehr, die Koalition 2015 hält bei den Ermittlungen gegen Deri, Bitan und Netanyahu. Echt kam die Anklage gegen Netanyahu erst im November 2019, da war die Regierung schon geschäftsführend. Der größte Abzug bis Mitte 2018 sind jetzt Proteste (89 Punkte je Lauf) und Abstimmungen in der Koalition.

## Punkt 4, 214 einzeln (v208 gegen v206)

Eichung des Wahltags von Fable (mit 211 bis 213 gerechnet) geprüft, Startwahl je Liste auf höchstens 0,1 Punkte genau. Verlauf mit KT_AN=russ_gewichte, Text uebergabe/berichte/verlauf_v208_214.txt.

| Größe | v206 | v208 (214) |
| --- | --- | --- |
| Werte außerhalb des Bands | 14 | 12 |
| Likud erste Wahl 2019, Mitte | 23,1 | 24,0 (an der Wahl 25) |
| Mittepartei über 30 | 5 von 36 (ok) | 1 von 36 (NEIN) |
| Liste Gantz mit Yesh Atid | 10 Läufe | 5 Läufe |
| frühe Wahl bis Mitte 2018 | 7 von 28 (ok) | 9 von 29 (NEIN) |
| Regierung ohne Likud | 14 | 10 |

Gegenproben (uebergabe/diag/gegenproben_214_215.py, Anteile je Milieu an der Wahl, neu im Verlaufstest). Russischsprachige an der ersten Wahl 2019, Liste Gantz 15,4 % (echt 15,1, ok), Likud Mitte 14,3 %, im Mittel 18,9 % (echt 26,7, verfehlt). An der Startwahl 2015 stimmt es (Likud 28,5 %, Yisrael Beiteinu 31,5 %, echt 29 und 42). Bis 2019 holt Zehut 10,7 % der Russischsprachigen (in 26 Läufen auf dem Stimmzettel, echt im Land 2,7 %), das fehlt dem Likud. Yisrael Beiteinu an der zweiten Wahl 2019 Mitte 6 Sitze (echt 8). Bewertung: 214 hilft dem Likud und dem Band, nimmt aber der Mitte die Sitze für die Liste über 30. Die frühe Wahl (9 statt 7) liegt im Zufall zwischen zwei Ständen (2 Läufe). Gemeinsam mit 215 messe ich weiter, Zehut bei den Russischsprachigen steht als neuer Punkt in der Problemliste.

## Punkt 4, 215 einzeln (v209 gegen v206)

Verlauf mit KT_AN=trad_bindung und der Eichung von Fable für 215, Text uebergabe/berichte/verlauf_v209_215.txt.

| Größe | v206 | v209 (215) |
| --- | --- | --- |
| Werte außerhalb des Bands | 14 | 11 |
| Likud erste Wahl 2019, Mitte (Band) | 23,1 (NEIN) | 28,5 (ok, Band 17,8 bis 35) |
| Likud zweite Wahl 2019 | 21 (NEIN) | 26 (ok) |
| Mittepartei über 30 | 5 (ok) | 1 (NEIN) |
| Liste Gantz mit Yesh Atid | 10 Läufe | 17 Läufe |
| frühe Wahl bis Mitte 2018 | 7 von 28 | 6 von 30 (ok) |
| Regierung ohne Likud | 14 | 18 |

Gegenproben. Umfragen 2018 Mitte Likud 25,0, Shas 8,3, Kulanu 9,8 Sitze (v206 22,4, 10,2, 10,2, echt Likud 29 bis 31, Shas 4 bis 6, Kulanu 6). Traditionelle an der ersten Wahl 2019 Likud 49,6 %, Shas 9,3 % (Anker JPPI 47 bis 55 % Likud, IDI 2021 Shas 10 % bei den religiösen Traditionellen). Shas bleibt in den Umfragen 2018 etwa 2 bis 3 Sitze zu hoch. Die Altlast von Shas (−0,96, Halbwertszeit ein Jahr) wirkt ohnehin nur um die Startwahl, der Versatz der Eichung für Shas ist mit 215 nur +0,04. Ohne 214 wählen die Russischsprachigen 2019 zu 7,9 % Likud und zu 34,7 % die Liste Gantz.

Eichung für 214 und 215 zusammen gerechnet und geprüft (eine Runde mit 36 Läufen, jede Liste höchstens 0,1 Punkte neben dem echten Ergebnis), Datei uebergabe/berichte/eich_wahltag_fuer_214_215_v1.json.

## Neuer Standard mit 214 und 215 (v211 gegen v206)

Feste Tests mit 214 und 215 alle grün. Eichung des Wahltags für beide zusammen in daten/eich_wahltag_gegen.json. Text uebergabe/berichte/verlauf_v211_standard_214_215.txt.

| Größe | v206 | v211 |
| --- | --- | --- |
| Werte außerhalb des Bands | 14 | 10 |
| Dauer | 1435 (unter Last) | 1079 s (grün) |
| Likud erste Wahl 2019, Mitte | 23,1 | 29,5 |
| Russischsprachige 2019, Likud und Liste Gantz | | 21,0 und 16,6 % (echt 26,7 und 15,1) |
| Traditionelle 2019, Likud und Shas | | 52,3 und 10,2 % |
| Umfragen 2018, Likud, Kulanu, Shas (Sitze) | 22,4, 10,2, 10,2 | 26,2, 10,0, 8,2 |
| Yisrael Beiteinu zweite Wahl 2019 | | 5,5 (echt 8) |
| frühe Wahl bis Mitte 2018 | 7 von 28 (ok) | 11 von 29 (NEIN) |
| Mittepartei über 30 | 5 (ok) | 0 (NEIN) |
| Regierung ohne Likud | 14 | 7 |
| Läufe mit 5 Wahlen 2019 bis 2022 | 1 | 0 |

Das Kritische dazu. Der Likud steht 2019 im Band, dafür sind zwei Prüfungen rot. (1) Frühe Wahlen. In 10 der 11 Läufe löst der Likud selbst auf (5 mal als Ministerpräsident, 3 mal mit dem Auflösungsgesetz, 2 mal lässt er die Regierung platzen), vorher in 5 von 7. Mit 215 steigen seine Umfragen nach 2015 statt zu fallen, sein Neuwahlanreiz (Sitze nach Umfrage gegen die ersten Umfragen nach der Wahl) wird größer. Echt lag der Likud 2016 bis 2018 bei etwa 25 bis 31 Sitzen in den Umfragen, Netanyahu löste erst im Dezember 2018 auf. Gemessen (uebergabe/diag/anreiz_likud.py, Läufe 13 und 18): Vor der Auflösung steht der Anreiz des Likud bei 151 und 155 (Schwelle 10). In beiden Fällen wackelt die Mehrheit (ohne Partner auf Stufe 3 nur 55 und 54 Sitze), dann zählt der Verlust für den Kopf nur halb und seine Chance nicht mehr halbiert, und der Likud steht in den Umfragen bei 35 und 31 Sitzen gegen 32 und 31 jetzt. Die Ursache sind also unzufriedene Partner zusammen mit besseren Umfragen des Likud. Das ist der Mechanismus wie im Doc, echt stand Netanyahu im März 2018 in derselben Lage (Streit um das Wehrdienstgesetz, gute Umfragen) und löste nicht auf, erst im Dezember 2018 nach dem Austritt Liebermans. Ein Vorschlag folgt, wenn ich die Abzüge der Partner nach 216 zerlegt habe. (2) Die Mitte kommt nie über 30, die Liste Gantz mit Yesh Atid entsteht nur noch in 3 Läufen. Ein Teil davon hängt an Kulanu (10 Sitze in den Umfragen 2018, echt 6).

### Frühe Wahlen, Abzüge der Partner und Vorschlag DQ (v213)

Zerlegung bis Mitte 2018 im Standard v211 (zufriedenheit_quellen.py, 36 Läufe, Rohdaten uebergabe/daten/dl/zufriedenheit_v211.txt). Partner auf Stufe 3 oder schlechter 30 (v206 25), Austritte und Rauswürfe 27 (21), Läufe mit Wahl vor Juli 2018 16 (12). Größte Abzüge je Lauf Proteste der Zielmilieus 86 Punkte (2 je Woche, solange ein Protest dauert), Proteste wegen Kennzahlen 53, Empörung 42, Abstimmungen 19. Verfahren nur noch 17.

Vorschlag DQ (hinter Schalter, aus, KT_AN=protest_deckel): Ein Protest kostet einen Partner höchstens 10 Punkte statt 2 je Woche ohne Ende, wie bei 216 einmal je Anlass. Gemessen v213 gegen v211.

| Größe | v211 | v213 (DQ) |
| --- | --- | --- |
| frühe Wahl bis Mitte 2018 | 11 von 29 | 9 von 29 (noch NEIN, Grenze 7) |
| Werte außerhalb des Bands | 10 | 8 |
| Likud erste Wahl 2019, Mitte | 29,5 | 30,25 |
| Regierung ohne Likud | 7 | 10 |
| Mittepartei über 30 | 0 | 0 |

## Punkt 5, Kulanu (nur gemessen, Hebel nicht gefunden)

Gemessen mit uebergabe/diag/kulanu_hebel.py (Grundwert am Starttag ohne Ausgangswert und ohne Bonus für das Amt, im Land, je Milieu und im Sektor Entwicklungsstädte gegen die amtlichen Ergebnisse je Ort).

| Variante | Kulanu im Land | Peripherie | Traditionelle | Entwicklungsstädte (echt 2015 7,6, 2019 4,2) | Likud im Land |
| --- | --- | --- | --- | --- | --- |
| Standard | 10,5 | 23,1 | 13,8 | 13,9 | 18,9 |
| Kulanu Sicherheit 45 statt 30 | 10,0 | 22,7 | 11,6 | | 18,8 |
| Kulanu Sicherheit 50, Nation 65 (Kulanu stimmte 2018 für das Nationalstaatsgesetz, Galant und Oren auf der Liste, aus dem Gedächtnis) | 9,7 | 22,6 | 10,7 | 12,5 | 18,8 |
| dazu Peripherie Sicherheit 20 bis 100 und Traditionelle 0 bis 100 (Wähler härter) | 9,5 | 21,1 | 10,4 | 12,1 | 20,0 |
| Gewichte Peripherie Wirtschaft 20, Sicherheit 40 | 10,6 | 24,6 | 13,8 | 14,2 | 18,8 |
| Kulanu genau auf der Position des Likud | 3,9 | 8,0 | 3,6 | 4,6 | 19,8 |

Befund. Der Grundwert von Kulanu hängt kaum an Lage, Spannen oder Gewichten. Kulanu steht auf allen Achsen in der Mitte und ist für fast alle jüdischen Wähler in der Vorauswahl, die Nähe ist in den meisten Zellen die beste (Peripherie pragmatisch, Nähe Kulanu −0,16 gegen Likud −0,68). Erst auf der Position des Likud fällt Kulanu auf 3,9 %, die Stimmen gehen dann aber an Yesh Atid und die Union, nicht an den Likud. Echt lag Kulanu 2015 in fast allen jüdischen Orten gleichmäßig bei 5 bis 9 %, das Modell gibt ohne Ausgangswert in der Peripherie das Dreifache. Ich habe keinen Hebel gefunden, der ohne neuen Mechanismus von 10,5 auf 4 bis 5 % führt. Frage DP unten.

## Punkt 6, Patt (Ausgangsmessung an v204)

uebergabe/diag/bildung_2019.py, erste Regierung nach der ersten Wahl 2019 oder 2020, 30 Läufe mit Wahl.

| Regierung | ohne Anklage | Anklage angekündigt oder erhoben |
| --- | --- | --- |
| Likud mit Mitte-links | 5 | 6 |
| rechts mit Yisrael Beiteinu | 2 | 6 |
| rechts ohne Yisrael Beiteinu | 6 | 2 |
| Mitte-links ohne Likud | 0 | 1 |
| keine Regierung | 1 | 1 |

Messung des Vorschlags DN (v210 mit KT_AN=rote_linie_anklage gegen v206, Text uebergabe/berichte/verlauf_v210_DN.txt).

| Größe | v206 | v210 (DN) |
| --- | --- | --- |
| Likud mit Mitte-links unter Anklage (erste Regierung nach der ersten Wahl 2019) | 8 | 4 |
| rechts unter Anklage (mit oder ohne Yisrael Beiteinu) | 5 | 8 |
| keine Regierung | 1 | 2 |
| Läufe mit 5 Wahlen 2019 bis 2022 | 1 | 0 |
| Läufe mit 4 Wahlen | 1 | 1 |
| Mittepartei über 30 | 5 | 3 |
| Werte außerhalb des Bands | 14 | 14 |

Die rote Linie halbiert die Regierungen des Likud mit Mitte-links unter Anklage, ein Patt mit wiederholten Wahlen entsteht trotzdem nicht. Statt Mitte-links regiert dann meist rechts (8 statt 5), oft mit Yisrael Beiteinu. Die übrigen 4 Fälle sind Parteien, die schon mit dem Likud regieren und deshalb nach 203 in seinem Lager stehen (dort greift die rote Linie nicht), oder Eintritte in einer Notlage. Echt fehlte 2019 die Mehrheit rechts ohne Yisrael Beiteinu, und Lieberman verweigerte sich wegen des Gesetzes zum Wehrdienst der Ultraorthodoxen, nicht wegen der Anklage. Das Patt hängt also eher daran, dass rechts ohne Yisrael Beiteinu unter 61 bleibt (v206 in 5 von 31 Läufen, echt 2019 zweimal) und Yisrael Beiteinu dann nicht eintritt.

Im Doc gibt es keinen Zustand Notlage. Es gibt die Einheitsregierung im Krieg (ab Anlass 50 treten Oppositionsparteien ohne Forderungen ein) und Corona als festes Ereignis ab Februar 2020, das nur die Weltwirtschaft trifft (Wert welt minus 4, halbiert sich in einem Jahr).

## Punkt 7, Stärke der Sammlung 1,5 mit Prinzipientreuen zu einem Viertel

Feste Prüfung der Richtungen mit KT_AMT_BETA=1,5 und KT_AMT_PRINZ=0,25 rot (Umkehrung bei den Kahanisten, Tkuma als gemäßigte Partei, und bei den kompromisslosen Nationalreligiösen), mit Kompromisslosen zu 0,1 ebenso. Meretz ohne Ausgangswert bleibt mit 3,62 % über der Hürde. Die Variante ist damit nicht baubar, ohne eine feste Prüfung zu lockern. Grün ist 1,25 mit 0,25 und 0,1 (wie in DD gemessen). Gemessen als v215 mit eigener Eichung (uebergabe/berichte/eich_wahltag_fuer_DD_125_v1.json, eine Runde), Werte außerhalb des Bands 10 auf 9, Likud an der ersten Wahl 2019 29,5 auf 27, Mittepartei über 30 0 auf 1, Liste Gantz mit Yesh Atid 3 auf 6, frühe Wahlen 11 von 32. Kein klarer Gewinn, ich empfehle, bei Stärke 1,0 zu bleiben.

## Fragen an dich (ich arbeite weiter)

**DN, rote Linie im Patt (kritisch, gebaut hinter Schalter, aus).** Worum es geht: Parteien außerhalb des Lagers des Ministerpräsidenten treten heute unter einer Anklage in seine Regierung ein, wenn Ressorts und Zugeständnisse den Abzug von 60 überwiegen. Vorschlag: Unter einem Verhandler mit angekündigter oder erhobener Anklage regieren sie gar nicht (wie eine fehlende Bedingung). Nur in einer Notlage gilt wieder der Abzug von 60. Notlage ist neu im Doc und soll aus zwei vorhandenen Dingen bestehen, dem Anlass für die Einheitsregierung im Krieg (Anlass ab 50 in den letzten 4 Wochen oder eine Einheitsregierung im Amt) und einer Krise der Weltwirtschaft (Wert welt höchstens minus 2, also etwa ein Jahr nach dem Ereignis Weltwirtschaft Krise, Corona eingeschlossen). Die öffentliche Schätzung, ob eine Partei unter ihm regiert, ist dann 0. Text in doc_aenderungen unter Vorschlag DN. Messung folgt.

**DO, Likud auf gemeinsamen Listen.** Worum es geht: Der Likud trat im Spiel mit 211 bis 216 in 73 von 161 Wahlen gemeinsam mit anderen an, echt nach 2015 nur einmal mit Kulanu. Mit 214 und 215 sind es nur noch 32 in 132 Wahlen, weil der Likud stärker ist. Zwei Wege gemessen, beide nicht gut: der halbe Wert der Fraktion (v212) nimmt auch der Mitte ihre Liste Gantz mit Yesh Atid, die Eigenständigkeit der kleinen Partner auf einer Liste mit einem viel größeren (v214) lässt dafür Abspaltungen vom Likud öfter zurückkehren und kostet Rechenzeit. Vorschlag: so lassen, wie es im Standard v211 ist, und erst nach Kulanu (DP) neu zählen. Beide Varianten bleiben hinter Schaltern aus.

**DP, Kulanu.** Worum es geht: Kulanu landet ohne den Abzug zum Start bei 10,5 % statt bei 4 bis 5 %, weil eine Partei der Mitte im Modell für fast alle Wähler nah genug ist. Lage, Spannen und Gewichte bewegen das kaum (Tabelle oben). Vorschlag zum Messen, ohne ihn schon zu bauen: Eine Partei, die nur über die Nähe gewählt wird (keine Bindung, kein Kerninteresse, das nur sie vertritt), verliert diese Wähler an die Partei ihres Lagers, wenn die Wahl um das Amt geht. Das gibt es schon als Sammlung hinter den beiden Kandidaten (Bonus für das Amt). Ich würde zuerst messen, wie viel Kulanu dabei heute verliert (Zerlegung im Wahlkampf 2019), bevor ich etwas Neues vorschlage.

**DQ, Proteste kosten die Partner höchstens 10 Punkte.** Worum es geht: Ein Partner verliert heute während eines Protests seiner Wähler jede Woche 2 Punkte Zufriedenheit, solange der Protest dauert. Das ist bis Mitte 2018 die größte Quelle der Unzufriedenheit, mit 214 und 215 löst der Likud deshalb bei wackelnder Mehrheit und guten Umfragen öfter auf (11 von 29 Läufen, rot). Vorschlag wie bei 216, einmal je Anlass, höchstens 10 Punkte je Protest (S). Gemessen v213, frühe Wahlen 11 auf 9, Werte außerhalb des Bands 10 auf 8. Es reicht allein nicht ganz bis 7.

## Ablage

| Was | Wo |
| --- | --- |
| amtliche Ergebnisse je Ort 2015 und April 2019 | uebergabe/daten/wahl_echt (LIESMICH.md), gelesen mit uebergabe/diag/echt/wahl_echt_lesen.py (Pfade auf das Repo umgestellt, Landessummen geprüft) |
| Rohdaten der Läufe | uebergabe/daten/verlauf_vNNN (je Lauf eine JSON-Datei, dazu dauer.txt) |
| Zufriedenheit für DL | uebergabe/daten/dl |

## Quellen

- Likud und Kulanu, gemeinsame Liste beschlossen am 28. und 29. Mai 2019, Kulanu am 31. Juli 2019 im Likud aufgegangen (Wikipedia, September 2019 Israeli legislative election; Jerusalem Post, 28. Mai 2019). Im Februar 2019 hatte Kahlon eine gemeinsame Liste noch abgelehnt (Times of Israel, Liveblog 21. Februar 2019).
