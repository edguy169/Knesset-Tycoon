# Bericht v25 (9. Dezember 2026, Folgeauftrag zu Bericht v24, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Standard | v222, also v211 plus 217 (A), 218 (DN), 220 (DQ), 221 (Themenwähler aus der Vorauswahl), 222 (Daten Zehut wie Doc) und der Umbau mf_schnell (bis aufs Bit gleich). Feste Tests alle 12 grün |
| Feste Prüfungen rot | frühe Wahl bis Mitte 2018 (8 von 29, Weg Frage DU), Mittepartei über 30 (0, hängt an Kulanu, Frage DR), Dauer 1268 s (mit DU 1152 s) |
| Abschlussbedingung | nicht erreicht, 9 Werte außerhalb des Bands, siehe Problemliste v25 |
| Schalter im Standard an, Messschalter KT_AUS | aufloesung_a, rote_linie_anklage, protest_deckel, thema_vorauswahl, mf_schnell, dazu wie bisher russ_gewichte, trad_bindung, anklage_einmal, liste_modell, rat_liste |
| Schalter aus (Fragen oder gemessen ohne Gewinn) | KT_AN=gegen_alternative (DU), koalitionswahl (DT, F), zehut_fluegel (223), zehut_fans (DX), fluegel_s (219), liste_eigen (DO), KT_THEMA_ANTEIL (DY, Standard 0,20) |
| Rohdaten | uebergabe/daten/verlauf_v216 bis verlauf_v226, kurze Läufe kurz_e5a bis kurz_e5c, Texte uebergabe/berichte/verlauf_v216 bis v226 |
| Nächste Nummer | doc_aenderungen 224, Fragen ab DZ |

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

## Folgeauftrag 3, Punkt 1 und 2, Positionen gegen das Doc

Zehut. Die Position −40 steht jetzt auch in daten/daten_2015.json (222). Gemessen hatte das Spiel Zehut schon bei −40, denn Zehut kommt erst nach der Startwahl ins Wählermodell (kern/spiel.py, _zehut) und nimmt dort die Position aus den Daten der Verhandlung (daten/daten.json, R −40). Probe Lauf 0 nach der Startwahl, Zehut im Wählermodell bei R −40 mit und ohne die Änderung. Die 0 war ein totes Datum, die Einzelmessung ist deshalb bis aufs Bit gleich und braucht keinen Verlauf. Der veraltete Satz beim Gesetz Cannabis ist in doc_aenderungen 222 berichtigt.

Abgleich aller Positionen (uebergabe/diag/positionen_abgleich.py, Tabellen „Positionen auf der Achse …“ gegen daten/daten_2015.json für das Wählermodell und daten/daten.json für die Verhandlung).

| Partei, Achse | Doc, Spalte Wert | Wählermodell | Verhandlung | Befund | Was ich tue |
| --- | --- | --- | --- | --- | --- |
| Otzma, Religion | +65 | +80 | +80 | Text der Zeile nennt +55 seit der Trennung, doc_aenderungen 80a seit 6. Dezember +80 (S). Die Spalte Wert ist veraltet | nichts am Code, Doc-Tabelle nach 80a |
| Otzma, Wirtschaft | −20 | +10 | +10 | Text der Zeile „seit der Trennung von Yachad +10“, die Spalte Wert ist veraltet | nichts am Code, Doc-Tabelle auf +10 |
| Shas, Religion | +70 | +70 | +70 | daten/daten_2015.json hat +80, daten/final_v2.json setzt im Wählermodell +70 darüber (das Skript rechnet die Änderungen aus final_v2 mit) | nichts |
| Yachad, alle Achsen | fehlt in den Tabellen | 80, 75, 80, −40, 55 | gleich | stimmt mit der Parteiliste im Doc überein (Sicherheit +80, Nation +75, Religion +80, Wirtschaft −40, Freiheit +55) | Doc-Tabellen um Yachad ergänzen |
| alle übrigen | | gleich | gleich | | |

## Punkt E mit Folgeauftrag 2 (Zehut, Themenpartei CL)

| Teil | Stand |
| --- | --- |
| 1, Themenwähler nur aus der Vorauswahl (221) | gebaut, im Standard, Schalter KT_AUS=thema_vorauswahl. Je Stützstelle zählt der Themenwähler nur, wo die Liste der Partei wählbar ist. Gilt für jede Themenpartei. Messung folgt |
| 2, Position Religion und Staat (222) | Daten auf −40 wie im Doc, im Spiel ohne Wirkung (siehe Folgeauftrag 3) |
| 3, Fans des Programms (223) | Flügel Nationalliberale gebaut, im Standard, Schalter KT_AUS=zehut_fluegel, Größe aus den Ortsdaten (uebergabe/diag/echt/zehut_orte.py). Eichung und Messung folgen |
| 4, Fans des Chefs | gemessen, Feiglin kostet Zehut in jedem Milieu Nutzen, siehe unten, Frage DX |
| 5, Anteil der Themenwähler neu eichen | nach 1 und 3 |
| 6, Säkulares Zentrum unter der alten Regel | geklärt, siehe unten |

Echt je Ort (zehut_orte.py, April 2019, 744 jüdische Orte). Zehut je Wähler etwa 2,4 % bei den übrigen Juden, etwa 10 % bei Wählern der nationalreligiösen Listen, 0,7 % bei den Haredim. Gestaffelt nach dem Anteil der nationalreligiösen Listen 2,3 %, 3,5 %, 4,6 % und 6,0 %, nach dem Anteil von Yisrael Beiteinu nur 2,8 bis 3,2 %.

Feiglin als Kandidat (Probe Lauf 0 nach der Startwahl, Nutzen des Kandidaten der Liste Zehut je Milieu, Pragmatische). Säkulares Zentrum −0,28, Peripherie −0,17, Traditionelle −0,06, Nationalreligiöse −0,17, Russischsprachige −0,17. Der Kandidat wirkt über Ansehen mal Bekanntheit (eta 1, (35 − 50) / 50 mal 0,55 = −0,17, mit dem Verhältnis der Milieus verschoben). Der Bonus für einen Kandidaten aus dem eigenen Milieu (zeta) steht auf 0 und der für die Liste des eigenen Milieus (xi) gilt nur für Listen, die einem Milieu gehören. Feiglin bringt Zehut also nirgends etwas, auch nicht bei den Nationalreligiösen. Das liegt nicht an der Vorauswahl, sondern daran, dass das Ansehen ein Mittel ist und seine Fans darin verschwinden. Vorschlag über vorhandene Mechanismen (Frage DX), Bindung der Wähler im Flügel Nationalliberale an Zehut als Fans des Chefs (Bindung je Milieu und Flügel wie bei 215, Wert S, etwa 0,5). Vorbild, Feiglin holte mit Manhigut Yehudit in den Vorwahlen des Likud 2012 etwa ein Viertel. Nicht gebaut, weil das Thema und der Flügel zuerst gemessen werden.

Säkulares Zentrum. Nach der alten Regel zählte nur ein Milieu, für dessen Pragmatische Zehut in Frage kommt (Verhältnis zu den Zielmilieus mindestens 0). Die Zielmilieus von Zehut sind Peripherie und Nationalreligiöse, das Zentrum hat zu ihnen 0 und −1, im Mittel −0,5. Damit fiel das Zentrum heraus, obwohl es die Haltung zum Cannabis teilt. Russischsprachige (Verhältnis 0) und Peripherie (1,0) blieben drin, daher die hohen Werte dort. Mit 221 zählt zusätzlich die Vorauswahl je Stützstelle.

## Punkt D, Kulanu und Peripherie

Zerlegt (uebergabe/diag/naehe_achsen.py, Probe am Starttag). Für die pragmatische Peripherie liegt der Likud 0,68 fern, davon 0,38 über die Sicherheit und 0,24 über Religion und Staat, Kulanu 0,16. Ursache auf der Sicherheit, der Hauptflügel lag auf der ganzen Spanne, seine Pragmatischen bei 20 (Peripherie) und 7,5 (Traditionelle), also bei den Tauben, die es als eigenen Flügel schon gibt. Im Wahlkampf 2019 verliert Kulanu im Spiel 10,7 auf 7,8 % an die Sammlung (Likud plus 7,5), echt 7,5 auf 3,5 % und schon 2018 in den Umfragen bei etwa 6 Sitzen.

Gebaut und gemessen (219, unkritisch, Bereich des Hauptflügels auf der Sicherheit 20 bis 80 und 20 bis 90). Probe am Starttag, Likud in den Entwicklungsstädten 34,6 auf 37,2 % (echt 37,8), Kulanu im Land 10,7 auf 10,0. Eichung des Wahltags neu (2 Runden, uebergabe/daten/eich/eich_wahltag_fuer_219_v1.json). Einzeln im Verlauf v219 gegen v218.

| Prüfung | v218 | v219 (219) | echt |
| --- | --- | --- | --- |
| Kulanu 2019a, Mitte | 7 | 8 | 4 |
| Kulanu 2020 | 11 | 11 | 0 |
| Block ab 61, Wahl bis Mitte 2018 | 8 | 13 | höchstens 7 |
| Startregierung mit Yisrael Beiteinu und Rotation | 13 und 12 | 16 und 14 | keine |
| Wahlen 2019 bis 2022 mit 2 und mehr | 16 | 7 | 5 Wahlen |
| nicht im Band | 8 | 12 | |

Ergebnis, 219 bringt nichts und ist wieder aus (an mit KT_AN=fluegel_s). Warum. Die Eichung setzt das Ergebnis 2015 wieder auf das echte, der Ausgangswert von Kulanu wird nur etwas weniger negativ (Grundwert 10,0 statt 10,7 %, echt 7,5). Der Ausgangswert klingt mit einem Jahr Halbwertszeit ab, danach steht Kulanu dort, wo das Modell es sieht, also wieder bei etwa 10 %. Das war schon die Ursache in Frage DJ, die Pascal abgelehnt hat. Die Verschiebung bei der Startregierung (mehr Yisrael Beiteinu mit Rotation) kommt aus der neuen Eichung und macht die frühen Wahlen schlechter (Frage DU).

Was übrig bleibt. Der Grundwert von Kulanu liegt mit jeder Spanne bei etwa 10 %, weil Kulanu bei den Pragmatischen von Peripherie und Traditionellen in der Mitte aller Achsen sitzt. Der zweite Teil des Abstands zum Likud liegt an seiner Position bei Religion und Staat (+20 gegen die Spanne der Peripherie −60 bis −10, das Doc nennt das ausdrücklich). Das ist eine Frage (DR). Vorbilder für den Verlust von Kulanu in der Wirklichkeit sind die Sammlung am Wahltag und der Verlust des Neuheitswerts von Kahlon, beides gibt es im Spiel als Mechanismus. Gegenproben echt, Kulanu in den Entwicklungsstädten 7,6 (2015) und 4,2 % (April 2019), dort Likud 37,8 und 44,0 %.

## Fragen an Pascal (die Arbeit läuft weiter)

| Nr | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- |
| DR | Kulanu bleibt zwischen den Wahlen zu stark (2019 etwa 7 bis 8 Sitze statt 4), weil der Likud für die säkularen Wähler der Peripherie bei Religion und Staat zu religiös steht (+20, ihre Spanne −60 bis −10). Das Doc nennt diese Lage ausdrücklich und hält sie über die Bündelregel für tragbar | Likud bei Religion und Staat auf 0 bis +10 (Status quo, aber kein Partner der Haredim im Programm), nur mit neuer Eichung, Startwahl bleibt geeicht. Alternativ nichts ändern und Kulanu über den Wahlkampf verlieren lassen |
| DS | Echt scheiterte 2019 jede Regierung des rechten Lagers daran, dass Lieberman das Gesetz zum Wehrdienst der Ultraorthodoxen unverändert wollte und Shas und UTJ es ablehnten. Im Spiel ist das Gesetz für Yisrael Beiteinu weder Bedingung noch Priorität, Yisrael Beiteinu tritt in 6 bis 8 Läufen 2019 bis 2022 unter dem Likud ein | Die Russischsprachigen bekommen das Gesetz als Kerninteresse dazu (Haltung +1, wie Zivilehe), dann steht es bei Yisrael Beiteinu unter den Prioritäten und ist für Shas und UTJ schwarz. Wert in einem vorhandenen Mechanismus, berührt aber die Wahl (Nutzen der Russischsprachigen), deshalb als Frage |
| DT | Koalitionsgerichtetes Wählen (Punkt F), Wähler verlassen eine Partei ihres Lagers, die keine Aussicht auf die Regierung ihres Wunschkandidaten hat, stärker bei knappem Rennen | gebaut hinter Schalter (KT_AN=koalitionswahl), Messung folgt |
| DU | Der Likud gibt 2015 Lieberman die Rotation, obwohl die Regierung mit UTJ ihm mehr bringt, 2017 platzt sie darüber (7 von 8 frühen Wahlen) | Der Verhandler gibt nur zu, was ihn nicht unter seine beste andere Option bringt (KT_AN=gegen_alternative), Messung v220 |
| DZ | Echt kam die Vereinte Liste im September 2019 nach dem Einbruch der arabischen Beteiligung (49 %) wieder zusammen, Umfragen zeigten, dass eine gemeinsame Liste ein Viertel der Nichtwähler zurückholt. Im Spiel steigt der Verdruss nach dem Zerfall wie im Doc und drückt die Beteiligung, die Parteien rechnen das beim Ereignis Listen aber nicht ein. Hadash bleibt als stärkste arabische Partei allein | Die Parteien rechnen beim Wert einer gemeinsamen Liste den Abbau des Verdrusses ihres Milieus durch die Vereinigung mit ein (Doc Verdruss, Vereinigung minus 15 mal Anteil), als Stimmen über die Beteiligung. Neuer Teil der Rechnung im Ereignis Listen, deshalb nur als Frage |
| DY | Zehut erreicht den echten Landeswert (2,74 %) nur, wenn mehr Themenwähler aus Peripherie und Russischsprachigen kommen, dann wählen dort 13 bis 15 % Zehut (echt höchstens etwa 4) | Anteil 0,10 mit DX (Zehut etwa 1,1 %, aber richtig verteilt), der Rest fehlt, weil Zehut im Spiel schon vor dem Wahlkampf unter der Hürde steht. Bis zur Entscheidung bleibt 0,20 |
| DX | Feiglin bringt Zehut nirgends Stimmen, weil sein Ansehen ein Mittel ist (35) und seine Fans darin verschwinden | Bindung der Wähler im neuen Flügel Nationalliberale an Zehut (etwa 0,5, Wert S), vorhandener Mechanismus Bindung je Flügel |

## Frage DU gemessen (v220, Stand v218 plus KT_AN=gegen_alternative)

| Prüfung | v218 | v220 (DU) | Anspruch |
| --- | --- | --- | --- |
| Block ab 61, Wahl bis Mitte 2018 (feste Prüfung) | 8 von 29 NEIN | 0 von 29 ok | höchstens 7 |
| Startregierung 2015 | echte Koalition 18, mit Yisrael Beiteinu 13 | echte Koalition 26, mit Yisrael Beiteinu 2, Likud mit ZU und Kulanu 6 | Likud, Kulanu, Jüdisches Heim, Shas, UTJ |
| Rotation in der Startregierung | 12 | 0 | keine |
| Rotation überhaupt (Band ab 4 von 36) | 22 | 2 NEIN | echt 2 von 4 Regierungen bis 2022 |
| Wahlen 2019 bis 2022, Läufe mit 2 und mehr | 16 | 11 | 5 Wahlen |
| Wahlen 2015 bis 2026 (Band) | ok | knapp NEIN (90 %-Wert 6, echt 7) | |
| nicht im Band | 8 | 11 | |
| Dauer | 1234 | 1152 s ohne Last | unter 1200 |

Ergebnis. DU behebt die frühen Wahlen ganz und bringt die echte Startregierung in 26 von 36 Läufe. Dafür fallen fast alle Rotationen weg, weil der Verhandler fast immer eine andere Option ohne Rotation hat, bei der alle ja sagen. Echt kamen die Rotationen 2020 (Gantz) und 2021 (Bennett) gerade dann, wenn es keine andere Mehrheit gab. Mein Vorschlag, DU einschalten und als zweiten Schritt prüfen, warum es im Spiel 2020 und 2021 so oft eine andere Option gibt (vor allem das zu starke Kulanu, Frage DR). DU bleibt bis zur Entscheidung aus, weil es mehr als eine feste Prüfung berührt.

## Punkt E, Teil 1 gemessen (221, v221 gegen v218)

| Kennzahl, erste Wahl nach 2015 | v218 | v221 (221) | echt April 2019 |
| --- | --- | --- | --- |
| Zehut im Land, Mitte | 2,87 % | 1,95 % | 2,74 % |
| Zehut bei den Russischsprachigen | 14,7 % | 8,4 % | höchstens etwa 4 % |
| Zehut in der Säkularen Peripherie | 13,8 % | 10,5 % | etwa 2,4 % |
| Zehut im Säkularen Zentrum und bei den Traditionellen | 0 | 0 | etwa 2 bis 2,5 % |
| Likud bei den Russischsprachigen | 16,7 % | 18,0 % | 26,7 % |
| nicht im Band | 8 | 9 | |

Die Vorauswahl nimmt Zehut bei den Russischsprachigen und in der Peripherie ein gutes Drittel, die Verteilung bleibt aber schief, weil das Thema nur in den Milieus mit derselben Haltung zum Cannabis und gutem Verhältnis wirkt. Teil 3 (Flügel) und Teil 5 (neue Eichung des Anteils) folgen. Dauer v221 1401 s ohne Last, siehe Abschnitt Dauer.

## Dauer des Verlaufstests

| Stand | Dauer | Rechenzeit aller Läufe | Wahlen | Last nebenher |
| --- | --- | --- | --- | --- |
| v211 | 1079 s | 2134 s | 169 | keine |
| v218 (A, DQ, DN) | 1234 s | 2389 s | 182 | kurze Lesearbeit |
| v220 (dazu DU) | 1152 s | 2253 s | 167 | keine |
| v221 (dazu 221, ohne DU) | 1401 s | 2698 s | 190 | keine |
| v222 (v221 mit Umbau mf_schnell) | 1268 s | 2445 s | 190 | keine |

Gemessen, je Spiel schwankt die Rechenzeit mit dem Verlauf stark. Zwei Läufe (5 und 23) brauchen im Stand v211 158 s und im neuen Stand 114 s, die Zeit für Bündnisse zwischen den Wahlen (buendnis.pruefen) schwankt dabei zwischen 18 und 54 s, je nachdem, wie viele Parteien an der Hürde stehen. Die neuen Regeln machen den Test also nicht grundsätzlich langsamer, mehr Wahlen und Patts kosten aber Zeit (v221 190 Wahlen gegen 169).

Umbau ohne Änderung am Ergebnis (mf_schnell, kern/listenereignis.py). Beim Wert einer gemeinsamen Liste im Wählermodell (213) wird der Stand danach aus einem Schnappschuss zurückgesetzt, statt das Wählermodell für die geltenden Listen neu vorzubereiten. Geprüft bis aufs Bit, v222 gegen v221 in 36 von 36 Läufen gleich (alle Rohdaten außer der Rechenzeit). Rechenzeit minus 9 %. Der Stand ohne DU liegt damit noch über 20 Minuten. Mit DU (Frage DU) lag er bei 1152 s. Weitere Umbauten ohne Änderung am Ergebnis sind möglich, aber klein (Monte Carlo der Chance zu regieren in block3, Vorbereitung des Wählermodells), die großen Posten sind das Gleichgewicht des Wählermodells und die Umfragen.

## Punkt E, Teil 3 gemessen (223, v223 gegen v222) und Teil 5 (Eichung des Anteils)

Eichung des Wahltags für 223 (eine Runde reichte, alle Listen auf 0,1 Punkte, uebergabe/daten/eich/eich_wahltag_fuer_223_v1.json).

| Kennzahl | v222 (ohne Flügel) | v223 (Flügel Nationalliberale) | echt |
| --- | --- | --- | --- |
| Zehut im Land an der ersten Wahl | 1,95 % | 1,90 % | 2,74 % |
| Russischsprachige, Peripherie | 8,4 und 10,5 % | 8,8 und 9,7 % | höchstens 4 und etwa 2,4 % |
| Block ab 61, Wahl bis Mitte 2018 | 8 | 6 (ok) | höchstens 7 |
| Mittepartei über 30 | 0 (NEIN) | 4 (ok) | |
| Block der Startwahl | ok | knapp NEIN (29 von 36 in 60 bis 62, vorher 30) | |
| nicht im Band | 9 | 11 | |

Probe am Jahresende 2015 (Lauf 5, ohne Wahlkampf). Die Flügel verdoppeln den Grundwert von Zehut (0,43 auf 0,95 %), die Nationalliberalen wählen aber auch an ihren eigenen Stützstellen überwiegend Likud und Jüdisches Heim, weil dort die Bindung an diese Parteien gilt und Feiglin Nutzen kostet. Im Wahlkampf gehen sie dann über Sammlung und Hürde zum Likud zurück. Die Flügel allein bringen Zehut also kaum Stimmen am Wahltag, Frage DX (Fans des Chefs als Bindung) ist dafür nötig.

Eichung des Anteils der Themenwähler mit kurzen Läufen bis Ende 2019 (36 Läufe).

| Lauf | Anteil Thema | Bindung Fans (DX) | Zehut Land | Russischsprachige | Peripherie |
| --- | --- | --- | --- | --- | --- |
| v223 | 0,20 | aus | 1,90 % | 8,8 % | 9,7 % |
| A | 0,10 | 0,5 | 1,16 % | 5,0 % | 4,9 % |
| B | 0,10 | 1,0 | 1,06 % | 5,0 % | 4,9 % |
| C | 0,30 | 1,0 | 2,81 % | 13,0 % | 14,6 % |

Ergebnis, Frage DY. Zehut erreicht 2,74 % nur über einen höheren Anteil der Themenwähler, und die kommen nach der Regel von CL nur aus der Peripherie und den Russischsprachigen (gleiche Haltung zum Cannabis und Verhältnis zu den Zielmilieus mindestens 0, das Säkulare Zentrum liegt bei −0,5). Mit 0,30 ist der Landeswert getroffen, die Gegenprobe der Russischsprachigen (höchstens etwa 4 %) aber klar verfehlt. Die Fans (Flügel und Bindung) bringen am Wahltag wenig, weil Zehut in den Umfragen unter der Hürde steht und Sammlung und Hürde die Fans zum Likud zurückholen. Echt stand Zehut im März 2019 in Umfragen über der Hürde und verlor erst am Wahltag. Den Kreis der Themenwähler habe ich nicht geöffnet. Der Anteil bleibt bis zur Entscheidung bei 0,20.

| Weg | Folge |
| --- | --- |
| 1, Anteil 0,30 und DX an | Land 2,8 %, Russischsprachige 13 %, Peripherie 15 % |
| 2, Anteil 0,10 und DX an (mein Vorschlag) | Land etwa 1,1 %, Russischsprachige 5 %, Verteilung je Ort näher an echt, Zehut zu klein |
| 3, Kreis der Themenwähler über die Haltung allein (ohne Verhältnis zu den Zielmilieus) | würde das Zentrum öffnen, nach Folgeauftrag 2 ausgeschlossen, nicht gemessen |

## Punkt G, alles Angenommene zusammen (v224 mit 223, danach 223 wieder aus)

Standard v224 = v211 plus 217 (A), 218 (DN), 220 (DQ), 221 (Themenwähler aus der Vorauswahl), 222 (Daten Zehut), 223 (Flügel Nationalliberale mit Eichung), Umbau mf_schnell. Aus bis zur Entscheidung, DU, DT (F), DX, 219, DO. v224 ist bis aufs Bit gleich v223 (36 von 36 Läufen, der zweite Teil des Umbaus ändert nichts am Ergebnis).

| Prüfung | v211 | v224 | Anspruch |
| --- | --- | --- | --- |
| nicht im Band | 10 | 11 | 0 |
| Block ab 61, Wahl bis Mitte 2018 | 11 NEIN | 6 ok | höchstens 7 |
| Block der Startwahl | ok | knapp NEIN (29 von 36 in 60 bis 62) | |
| Wahlen 2019 bis 2022 mit 2 und mehr | 10 | 7 | 5 Wahlen |
| Rotation | 18 | 16 | ab 4 |
| Regierung ohne Likud | 7 | 11 | ab 4 |
| Mittepartei über 30 | 0 NEIN | 4 ok | ab 4 |
| Dauer | 1079 s | 1263 s ohne Last, NEIN | unter 1200 |

Außerhalb des Bands. Likud 2019a, 2020, 2021, 2022 zu tief (Mitte 28, 22, 20, 17, echt 35, 36, 30, 32), rechts 2020 und 2022 zu tief, arabische Listen 2020 zu tief und 2021, 2022, 2026 zu hoch, Likud 2015 (Sitze nach der Bildung, wie bisher). Die Zahl der Läufe mit mehreren Wahlen 2019 bis 2022 schwankt zwischen den Ständen stark (v218 16, v224 7), 36 Läufe sind für diese Kennzahl wenig.

Nachtrag zu G. Die festen Tests am Stand v224 zeigen test_richtung rot, Ursache 223 (siehe doc_aenderungen, Nachtrag zu 223). 223 ist deshalb aus, der Standard ist jetzt v222 (v211 plus 217, 218, 220, 221, 222 und der Umbau). Feste Tests an diesem Stand alle 12 grün. Werte von v222, nicht im Band 9, frühe Wahlen 8 von 29 (NEIN), Mittepartei über 30 0 (NEIN), Dauer 1268 s (NEIN).

## Punkt F gemessen (v225, Standard v224 plus KT_AN=koalitionswahl)

| Prüfung | v224 | v225 (F) | echt |
| --- | --- | --- | --- |
| nicht im Band | 11 | 9 | |
| Wahlen 2019 bis 2022 mit 2 und mehr | 7 | 15 | 5 Wahlen |
| Block ab 61, Wahl bis Mitte 2018 | 6 | 12 NEIN | höchstens 7 |
| Kulanu 2019a | 9 | 8 | 4 |
| rechts 2019a | 55 | 53 | 56 |
| arabische Listen 2019a und 2020 | 12 und 12 | 12 und 12 | 10 und 15, Gegenprobe kein Einbruch, ok |
| Mittepartei über 30 | 4 | 2 | |
| Dauer | 1263 | 1405 | unter 1200 |

Ergebnis. F wirkt, mehr Patts und mehr Wahlen 2019 bis 2022, Kulanu einen Sitz weniger, die arabischen Listen brechen nicht ein. Es verschiebt aber schon die Umfragen zwischen 2015 und 2018 und damit die Neuwahlanreize (frühe Wahlen 6 auf 12), weil der Mechanismus jede Woche wirkt und nicht nur im Wahlkampf. Vorschlag zu DT, F nur in den letzten 16 Wochen vor einer Wahl (ab dem Ereignis Listen) wirken lassen, wie in der Literatur die Erwartung vor der Wahl, dann neu messen. Bleibt aus bis zur Entscheidung.

Nachtrag F, nur in den letzten 16 Wochen (v226 gegen den Standard v222, Schalter KT_AUS=koalitionswahl_16 stellt die Fassung jeder Woche her).

| Prüfung | v222 | v226 (F, 16 Wochen) |
| --- | --- | --- |
| nicht im Band | 9 | 11 |
| Block der Startwahl | ok | NEIN (F wirkt auch im Wahlkampf 2015, eine Eichung fehlt) |
| Block ab 61, Wahl bis Mitte 2018 | 8 | 11 |
| Wahlen 2019 bis 2022 mit 2 und mehr | 19 | 12 |
| rechts mit Kulanu ab 61, 2019a | 28 (v218) | 34 |
| Dauer | 1268 s | 1134 s |

Ergebnis. Auch auf den Wahlkampf begrenzt hilft F dem Patt nicht, rechts mit Kulanu kommt öfter auf 61 (Kulanu verliert nichts, es gilt als sicherer Partner des Likud und bekommt eher Stimmen von Parteien ohne Aussicht). Die Literatur fand den Effekt nur bei den Parteien, die die Koalition bestimmen (Arbeitspartei, Likud), im Spiel wirkt er auf alle Parteien des Lagers. Mein Vorschlag zu DT, nicht einführen, solange Kulanu zu stark ist. F bleibt aus.
