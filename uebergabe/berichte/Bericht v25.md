# Bericht v25 (9. Dezember 2026, Folgeauftrag zu Bericht v24, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Standard | v211 plus 217 (Punkt A), 218 (DN), 220 (DQ), 219 (Flügel Sicherheit, unkritischer Vorschlag) im Code an, Messung läuft schrittweise |
| Schalter (Standard an, Messschalter zum Ausschalten) | KT_AUS=aufloesung_a (217), rote_linie_anklage (218), fluegel_s (219), protest_deckel (220), dazu wie bisher russ_gewichte, trad_bindung, anklage_einmal, liste_modell, rat_liste, KT_AN=raam_rat |
| Schalter (aus) | KT_AN=liste_eigen (DO, abgelehnt), ROB=FRAKTION=0.25, KT_AMT_BETA, KT_AMT_PRINZ, KT_AMT_KOMPR |
| Nächste Nummer | doc_aenderungen 221, Fragen ab DS |

## Berichtigungen zu v24

| Nr | Berichtigung |
| --- | --- |
| 1 | In v24 habe ich die frühen Wahlen als Mechanismus wie im Doc beschrieben. Das war falsch. Nach der Entscheidung vom 4. Dezember will der Ministerpräsident Neuwahlen nur ohne Mehrheit, gute Umfragen und unzufriedene Partner ändern daran nichts. Der Code widersprach dem an drei Stellen (Bericht unten, Punkt A, 217) |
| 2 | Der Likud trat nach 2015 nicht einmal, sondern zweimal gemeinsam an, im September 2019 mit Kulanu und 2021 mit Gesher (Orly Levy auf Platz 26 der Liste des Likud), also in 2 von 5 Wahlen. Die Häufigkeit im Standard ist kein Problem, falsch sind die Partner (Problemliste) |
| 3 | Ich hatte den Zug wegen offener Fragen beendet. Fragen stehen jetzt im Bericht, die Arbeit läuft weiter |

## Punkt 0, neue Kennzahlen im Verlaufstest (nur Kennzahl, keine feste Prüfung)

Gemessen auf v216 (Standard v211 plus Punkt A), Skripte uebergabe/diag/kennzahlen_spiel.py (Spiel) und uebergabe/diag/echt/kennzahlen_echt.py (echt, amtliche Ergebnisse in uebergabe/daten/wahl_echt). Der Verlaufstest schreibt dafür je Wahl kennzahlen_wahl, anteile_wahl und milieu_wahl in die Rohdaten.

Regel für den Pedersen-Index, im Spiel und echt gleich. Listen zweier aufeinanderfolgender Wahlen, die eine Partei gemeinsam haben, bilden eine Einheit. Eine Abspaltung zählt zur Mutterpartei, ein Aufgehen zur aufnehmenden Partei. Gründungen durch Einzelne zählen als neu. Listen unter 1 % zählen als Andere. Echt verbindet Gesher 2021 (nur Orly Levy, auf der Liste des Likud aufgegangen) nicht, sonst fielen Likud, Awoda und Meretz in eine Einheit.

| Kennzahl | Spiel (Mitte der Läufe) | echt | Abweichung |
| --- | --- | --- | --- |
| Pedersen erste Wahl nach 2015 | 25,7 | 25,9 (2015 auf April 2019) | gering |
| Pedersen zweite Wahl | 13,2 | 9,2 (April auf September 2019) | +43 %, Problemliste |
| Pedersen dritte Wahl | 13,8 | 7,3 (2019 auf 2020) | +89 %, Problemliste |
| Pedersen vierte Wahl | 13,1 | 16,3 (2020 auf 2021) | −20 % |
| Pedersen fünfte Wahl | 11,0 | 13,1 (2021 auf 2022) | −16 % |
| Pedersen über alle Wahlen | 17,6 | 14,4 | +22 % |
| Untergrenze Wechsel einzelner Wähler je Stützstelle | 19,8, danach 12 bis 13 | echt nicht messbar, Bezug etwa ein Viertel wechselt je Wahl (LSE Blog 2013, Umfragen) | Kennzahl |
| neue Parteien weg nach zwei Wahlen, alle Gründungen | 27 % (29 von 109) | 50 % (IDI, 6 von 12 seit 1996) | −46 %, Problemliste |
| dasselbe, nur mit Sitzen an der ersten Wahl | 19 % (18 von 97) | 50 % | −62 %, Problemliste |
| Wahlbeteiligung jüdisch und gemischt | 64,5 bis 66,3, flach | 70,6 bis 73,3 | −10 % |
| Wahlbeteiligung arabisch | 57,2 (Start), dann 46,7 bis 51,0 | 64,5, 48,5, 59,9, 66,0, 44,5, 53,8 | 2020 −25 %, Verlauf fehlt |
| Likud-Hochburgen 2020 auf 2021 | nicht getrennt gemessen | 63,4 auf 58,5 (−4,9), arabisch 66,0 auf 44,5 | |

Ursachen der Abweichungen über einem Drittel.
1. Pedersen der zweiten und dritten Wahl. Echt folgten September 2019 und März 2020 nach fünf und sechs Monaten mit fast denselben Listen. Im Spiel liegen zwischen zwei Wahlen meist Jahre, Gründungen, Abspaltungen und Ereignisse verschieben mehr. Die Zahl hängt also an der Folge der Wahlen und weniger am Wählermodell. Problemliste, Prüfung mit gleichem Abstand.
2. Lebensdauer neuer Parteien. Zerlegt mit uebergabe/diag/lebensdauer_neue.py. Von 109 Gründungen bleiben 80, davon 62 mit 6 bis 14 Sitzen an der zweiten Wahl danach. Am häufigsten überleben Partei Gantz (22 Läufe), Partei Bennett (17), Partei Barak (10) und Partei Sa'ar (9). Gegenprobe Neuheitsbonus, er klingt mit einer Halbwertszeit von einem halben Jahr ab und ist an der zweiten Wahl nach der Gründung praktisch weg. Er erklärt das Überleben also nicht. Die neuen Parteien halten sich über Position und Spitze, und nichts im Spiel schwächt sie nach der ersten Legislatur (echt Zerfall durch Abgänge, Zusammenschlüsse, Rückkehr der Wähler). Problemliste.
3. Wahlbeteiligung. Die Höhe liegt innerhalb eines Drittels, der Verlauf fehlt. Echt stieg die arabische Beteiligung 2020 mit der Vereinten Liste auf 66 % und fiel 2021 nach ihrer Spaltung auf 44,5 %, im Spiel bleibt sie zwischen 47 und 51. Problemliste.

## Punkt A, Auflösung durch den Ministerpräsidenten nach der Entscheidung vom 4. Dezember (217, im Standard)

Was gebaut ist (kern/koalition.py, Schalter KT_AUS=aufloesung_a). Der Kopf löst aus eigenem Recht nur noch ohne Mehrheit auf, unzufriedene Partner zählen für ihn nicht (weder beim Verlust noch bei der Chance noch bei der Auflösung). Die Ausnahme 186 gilt nur, wenn in dieser Legislatur ein Partner von sich aus gegangen ist, und ihr Wert der breiteren Mehrheit (5 je Sitz, höchstens 6) kommt zum gedeckelten Anreiz hinzu. Doc-Zeilen Kopf und wackelnde Mehrheit in doc_aenderungen 217.

Rauswurf ohne Mehrheit geprüft. Er geht nur über die Nachverhandlung mit +10 oder wenn der Kopf die Neuwahl will (Anreiz über 10). Unter A kann der Kopf mit Mehrheit die Neuwahl nur noch im Fall 186 wollen, der Weg über den Anreiz ist also kein automatischer mehr. Ein Rauswurf, nach dem 61 Sitze bleiben, ist nach dem Doc erlaubt.

Einzeln gemessen, v216 gegen v211 (Rohdaten uebergabe/daten/verlauf_v216, Text uebergabe/berichte/verlauf_v216_A.txt, Skript uebergabe/diag/aufloesung_zeitraum.py).

| Prüfung | v211 | v216 (A) | Anspruch |
| --- | --- | --- | --- |
| Block ab 61, Wahl bis Mitte 2018 (feste Prüfung) | 11 von 29 | 9 von 29 | höchstens 7, NEIN |
| Auflösungen bis Mitte 2018 nach Grund | Likud löst auf 6, YB löst auf 5, Bestätigung gescheitert 5, Likud bringt Gesetz ein 4 | Bestätigung gescheitert 7, Likud bringt Gesetz ein 7, keine Auflösung des Kopfs mit Mehrheit | |
| Weg Dezember 2018 (Austritt, dann Auflösung) | 3 Läufe | 1 Lauf (Lauf mit Austritt von YB im März 2019, Likud löst auf) | bleibt möglich, ok |
| erste Wahl 2019 vor dem 1. Juli | 5 | 1 | Auskunft |
| Auflösungen 2022 (echt Juni) | 10 Läufe | 10 Läufe | unverändert, ok |
| Bildung scheitert nach Wahl (Mai 2019) | 10 mal | 15 mal | nicht seltener, ok |
| Wahlen 2019 bis 2022, Läufe mit 2 und mehr | 10 | 13 | nicht seltener, ok |
| Austritte und Rauswürfe je Lauf | 5,2 | 6,6 | |
| nicht im Band | 10 | 9 | |

Zerlegt. Die 9 frühen Wahlen in v216 beginnen alle mit dem Abgang von Shas oder UTJ (Austritt oder Rauswurf mit verbleibender Mehrheit) und einem späteren zweiten Abgang, danach fehlt die Mehrheit. Dann löst der Likud ohne Mehrheit auf (5) oder die jährliche Bestätigung scheitert (3), einmal bringt das Jüdische Heim nach dem Austritt der ZU das Gesetz ein. Das entspricht der Entscheidung vom 4. Dezember. Übrig bleibt die Unzufriedenheit der Haredim, daran setzt Punkt B an. Die Dauer von v216 (1318 s) ist nicht gültig, weil während des Laufs eine Probe lief, sie wird auf dem Gesamtstand ohne fremde Last neu gemessen.

## Punkt B, DQ im Standard (220), gemessen gegen den Stand nach A

v217 = v216 plus DQ (Rohdaten uebergabe/daten/verlauf_v217, Text uebergabe/berichte/verlauf_v217_B.txt).

| Prüfung | v216 (A) | v217 (A, DQ) | Anspruch |
| --- | --- | --- | --- |
| Block ab 61, Wahl bis Mitte 2018 (feste Prüfung) | 9 von 29 | 8 von 29 | höchstens 7, NEIN |
| Austritte und Rauswürfe je Lauf | 6,6 | 4,5 | |
| Gründe der Auflösung bis Mitte 2018 | Bestätigung gescheitert 7, Likud bringt Gesetz ein 7 | Bestätigung gescheitert 12, sonst je 1 bis 2 | |
| Wahlen 2019 bis 2022 mit 2 und mehr | 13 | 9 | |
| Regierung ohne Likud | 8 | 14 | im Band |
| Mittepartei über 30 | 0 | 1 | |
| Rotation | 21 | 18 | |
| nicht im Band | 9 | 9 | |
| Dauer | ungültig | 1207 s, ebenfalls mit einer kurzen Probe nebenher, Neumessung auf dem Gesamtstand | unter 1200 |

Zerlegt. DQ wirkt wie gedacht, die Austritte der Haredim fallen fast weg. Von den 8 frühen Wahlen kommen jetzt 7 aus derselben Lage. Die Startregierung 2015 ist Likud, Kulanu, Jüdisches Heim, Shas und Yisrael Beiteinu mit einer Rotation, Lieberman ab dem 15. März 2017 Ministerpräsident (in 12 von 36 Läufen, seit v211 unverändert, echt keine Rotation und UTJ statt Yisrael Beiteinu). Nach dem Wechsel ist der Likud Partner mit Neuwahlanreiz 30 und stimmt bei der jährlichen Bestätigung am 3. April 2017 mit Nein, die Regierung platzt. Lauf 0 im Einzelnen (uebergabe/diag/bildung_2015.py, Sondierung): Option mit UTJ, Likud 1,9, alle ja, Option mit Yisrael Beiteinu, Likud 9,0, alle ja. Der Likud nimmt die Option mit Yisrael Beiteinu und gibt in der Verhandlung die Rotation zu. Im Code reicht dafür, dass seine eigene Summe danach über 0 bleibt (kern/vt/vtest.py, zugestehen). Die Option mit UTJ, die ihn nichts kostet, wird dabei nicht mehr verglichen. Das Doc sagt beim Verhandler „nachgeben, ablehnen oder andere Option“ und „der Computer nimmt die beste nach Wert“. Frage DU mit Vorschlag, hinter Schalter gebaut (siehe unten).

## Punkt C, Patt (DN im Standard als 218, gemessen gegen den Stand nach B)

v218 = v217 plus DN (uebergabe/daten/verlauf_v218, uebergabe/berichte/verlauf_v218_DN.txt).

| Prüfung | v217 | v218 (DN) | echt |
| --- | --- | --- | --- |
| Wahlen 2019 bis 2022, Läufe mit 2 und mehr | 9 | 16 (davon 3 Wahlen 6, 4 Wahlen 3) | 5 Wahlen |
| Block ab 61, Wahl bis Mitte 2018 | 8 | 8 | höchstens 7 |
| Regierungen des Likud 2019 bis 2022 mit Mitte-links | 11 | 13 | 1 (Mai 2020 in der Notlage) |
| davon in 2019 | 15 | 9 | 0 |
| mit Yisrael Beiteinu | 8 | 6 | 0 |
| rechts mit Kulanu ab 61, 2019a | 32 (v216) | 28 | 60 Sitze, also nein |
| nicht im Band | 9 | 8 | |
| Dauer | 1207 | 1234 s (mit Lesearbeit nebenher, Neumessung folgt) | unter 1200 |

Zerlegt.
1. Rechts ohne Yisrael Beiteinu kommt im Spiel fast immer auf 61, weil Kulanu zu stark ist. 2019a Kulanu Mitte 7 Sitze (echt 4), 2020 11 (echt 0, im Likud aufgegangen). Ohne Kulanu läge rechts mit Haredim bei 56,5 (echt 56). Das ist der größte Teil des fehlenden Patts und gehört zu Punkt D.
2. Die rote Linie wirkt, sobald die Anklage angekündigt ist. Von den 9 Regierungen des Likud mit Mitte-links 2019 entstehen 7 in Läufen, in denen die Ankündigung erst 2020 bis 2022 kommt. Der Zeitpunkt der Ankündigung ist im Spiel zufällig (echt 28. Februar 2019), das ist kein Fehler von DN.
3. Yisrael Beiteinu tritt unter Anklage ein, weil die rote Linie nach der Entscheidung nur für Parteien außerhalb des Lagers gilt, und Yisrael Beiteinu gehört zum Lager des Likud. Echt verweigerte Lieberman 2019 den Eintritt nicht wegen der Anklage, sondern wegen des Gesetzes zum Wehrdienst der Ultraorthodoxen.
4. Das Gesetz Wehrdienst für Ultraorthodoxe ist für Yisrael Beiteinu keine Bedingung und keine Priorität. Bedingungen haben nur Klientelparteien (kern/vt/vtest.py, bedingungen), Yisrael Beiteinu ist Personenpartei. Die Prioritäten werden aus den Gewichten abgeleitet und sind Konversion, Zivilehe und Gelder der Autonomiebehörde. Das Kerninteresse am Wehrdienst gehört im Doc nur den Ultraorthodoxen (Haltung −1), für Shas und UTJ ist das Gesetz in der Richtung Pflicht beim vollen Abstand schwarz. Die Feindschaft läuft also nur über die Achse Religion (165 Punkte Abstand), nicht über das Gesetz. Frage DS.

Gegenproben. Keine Regierung mit Blau-Weiß nach April und September 2019, erfüllt in den Läufen mit angekündigter Anklage. Eintritt in der Notlage (Mai 2020) in 3 Läufen 2020 mit Partei Gantz oder Yesh Atid.
