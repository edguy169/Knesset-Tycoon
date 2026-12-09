# Bericht v27 (9. Dezember 2026, Folgeauftrag zu Bericht v26, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Endstand v247 (Bericht v26), Stand 993a86d |
| Entscheidungen | EC ja (232), 231 ja, Rand nein, 227 ja im Paket, EA 0 ins Doc (234), EB ja (233), ED nein |
| Reihenfolge | 1 Paket EC, 231, 227, EB messen, feste Tests, Standard. 2 Kulanu zerlegen (a je Milieu gegen Ortsdaten, b je Mechanismus, c Doc gegen Code). 3 Problemliste. 4 Dauer. 5 alles zusammen |
| Nächste Nummer | doc_aenderungen 236, Fragen ab EF |

## Schritt 1, Paket EC, 231, 227, EB

Gebaut als Standard (Schalter KT_AUS=bruch_waehlerlager, verhasst_milieu, rel_eigen, Messwert KT_HAMAS_A). Neue Eichung des Wahltags für das ganze Paket in drei Runden, ausgehend von der Eichung für 227. Messung v249 läuft.

## Schritt 2, Kulanu zerlegt

Werkzeuge uebergabe/diag/kulanu_zerlegung.py (Wahlabsicht an einem Stichtag, je Mechanismus einzeln zurückgesetzt), uebergabe/diag/kulanu_mechanik.py (Verlauf je Halbjahr), echte Ortsdaten mit uebergabe/diag/echt/wahl_echt_sektoren.py. Gerechnet am neuen Standard (Paket aus Schritt 1), Läufe 0, 3, 5, 9.

### a, Kulanu je Milieu, Spiel gegen echt

| Milieu im Spiel | 2015 (Woche nach der Wahl) | April 2019 (Wahlabsicht) | echt, Orte dieser Art 2015 | echt April 2019 |
| --- | --- | --- | --- | --- |
| Säkulares Zentrum | 5,7 bis 5,9 | 5,5 bis 10,1 | 7,3 (Ramat HaSharon, Hod HaSharon, Givatayim, Kiryat Tivon) | 2,8 |
| Säkulare Peripherie | 11,0 bis 11,7 | 14,3 bis 15,0 | 7,6 (Entwicklungsstädte) | 4,2 |
| Traditionelle | 16,3 bis 18,2 | 7,8 bis 16,3 | 7,6 (Entwicklungsstädte), 10,7 (Rischon, Petach Tikwa, Netanja) | 4,2 und 4,9 |
| Russischsprachige | 11,0 bis 11,7 | 7,8 bis 13,3 | 7,9 (Nazareth Illit, Karmiel, Ariel, Katzrin) | 3,9 |
| Drusen | 27 bis 30 | 36 bis 42 | 18,8 | 9,2 |
| Land | 8,4 bis 9,1 | 8,4 bis 9,7 | 7,5 | 3,5 |

Echt verlor Kulanu überall etwa die Hälfte. Im Spiel steht Kulanu schon 2015 zu stark bei den Traditionellen (17 gegen 8) und den Drusen und zu schwach im Zentrum, und bis April 2019 wächst Kulanu in der Peripherie und bei den Drusen weiter. Umfragen im Spiel 2016 bis 2018 etwa 10 Sitze (v247, echt 2018 etwa 6).

### b, was jeder Mechanismus Kulanu von 2015 bis Ende 2018 bringt oder kostet (Stichtag 31. Dezember 2018)

| Mechanismus | Wirkung auf Kulanu im Land | Befund |
| --- | --- | --- |
| Ausgangswert klingt ab (96, 127) | +2,0 bis +2,7 Punkte | größter Teil. Der Ausgangswert von Kulanu (−0,47) wirkt nach 127 nur in den Zielmilieus Peripherie und Traditionelle und klingt mit einem Jahr Halbwertszeit ab. Danach steht Kulanu dort wieder auf dem Grundwert des Modells, Peripherie 8 auf 14, Traditionelle 9 auf 15 % |
| Bonus für das Amt (Sammlung hinter dem Likud) | am Start −2,0, Ende 2018 nur noch −0,0 bis −0,65, also +1,4 bis +1,6 | die Sammlung hängt an der Chance aus der letzten Umfrage, mit dem schwächeren Likud wird sie kleiner |
| Beliebtheit von Kahlon | 0 bis −0,2 | Kahlon bleibt bei 50 bis 61 (Start 55), Bekanntheit 80 auf 90. Die Ministerbilanz trifft ihn für das Wohnen nur mit einem Drittel (Finanzen), sein Ansehen ändert sich kaum. Mit 227 zählt er bei den Traditionellen (sein Milieu) +20 |
| Haftung für das Ressort Wohnen | etwa −0,1 (Nutzen −0,013 bis −0,016, weniger als beim Likud mit −0,04) | Kulanu hält Bau in 0 von 34 Regierungen 2015 (meist Finanzen und Inneres, v247), haftet also nur zu einem Drittel und nur für die Verschlechterung seit dem Amtsantritt (Druck Wohnen 0,33 auf 0,56) |
| Wohnen als aktuelles Thema | +0,02 bis +0,05 im Nutzen | Kulanu gewinnt durch die Wohnkosten, weil sie für alle drei Gesetze ist |
| Laune mit der Regierung | Laune in Peripherie und bei den Traditionellen positiv (+2,7 bis +6,6 bei Pragmatischen und Prinzipientreuen), Partner ein Viertel | die Wohnkosten zählen nur als Änderung gegen den Bezugswert, nach der Gewöhnung kosten sie nichts |
| Ärger über Koalitionspartner, erwartete Koalition | −0,1 bis −0,35 im Nutzen, gleich wie beim Likud | trennt Kulanu nicht vom Likud |
| Bindung | 0,10 bis 0,16 | ohne Wirkung |
| Neuheitsbonus von Blau-Weiß | vor April 2019 keiner | im Spiel gründet Gantz meist im Juli 2019, weil die erste Wahl erst im Herbst kommt. An der ersten Wahl 2019 (v247) hat Kulanu im Zentrum 2,3 % (echt 2,8), dort wirkt Gantz wie echt |
| Hürde, verlorene Stimmen | keine | Kulanu steht nie nahe an der Hürde |

Antwort auf die Frage, ob Kulanu für die Wohnkosten etwas verliert, praktisch nein. Etwa 0,1 Punkte über die Haftung, dafür +0,02 bis +0,05 im Nutzen über das Thema.

### Schritt 1, Ergebnis des Pakets mit 227 (v249)

Eichung für das Paket in drei Runden (uebergabe/daten/eich/eich_wahltag_fuer_paket_v27_v1.json). Ergebnis, der Block der Startwahl kippt wieder (63 in 3 Läufen, 90 % bei 63), und die feste Prüfung test_richtung wird rot. Bei den kompromisslosen Nationalreligiösen liegt das Jüdische Heim mit 46 % vor Tkuma mit 34 % (verlangt Tkuma vorn oder gleichauf, Entscheidung AR). Ursache ist 227, Bennett bekommt im eigenen Milieu +20. Ohne 227 ist test_richtung grün (geprüft). Die Prüfung rechnet ohne Ausgangswert, die Eichung kann das also nicht lösen. Nach deiner Regel bleibt 227 aus und steht mit Begründung in der Problemliste. Der Standard ist jetzt EC (232), 231 und EB (233) mit der Eichung 214/215, Messung v250 läuft, danach die festen Tests.

Sonst im Paket v249. Likud 2019a 32, 2019b 31, 2020 25, 2021 25, 2022 26, 2026 21,9. Regierung ohne Likud 2 (NEIN), Rotation 3 (NEIN), Mittepartei über 30 1, Wahlen 2015 bis 2026 Mitte 4 (NEIN), Otzma 2026 ohne Sitz 17. Dauer 1013 s.

### Schritt 1, neuer Standard (v250, EC, 231, EB, Eichung 214/215)

Feste Tests 12 von 12 grün (uebergabe/daten/feste_v250). Startwahl ok (Block ok, Wahlabsicht Mittel rechts 49,53). Likud 2019a 30, 2019b 29, 2020 25, 2021 26, 2022 26,5, 2026 23,5. Likud in einem Halbjahr unter 10 Sitzen in 5 Läufen, Anschluss an eine andere Partei in 2. Regierung ohne Likud 4 ok, Rotation 3 NEIN, Mittepartei über 30 2 NEIN, Wahlen 2019 bis 2022 mit 2 und mehr 10 Läufe, Wahlen 2015 bis 2026 Mitte 4 NEIN, Überfall der Hamas ok (bis 2023 15 von 24). Kulanu in den Umfragen 2016 bis 2018 9,4 bis 10, an der ersten Wahl 2019 8. nicht im Band 11. Dauer 830 s.

### c, Doc gegen Code und was gebaut ist

Geprüft wie bei 207, DU, DZ und der Gegnerschaft, alle Stellen, an denen Kulanu 2015 bis 2019 Stimmen verlieren könnte.

| Stelle | Doc | Code | Befund |
| --- | --- | --- | --- |
| Ausgangswert | klingt mit der Zeit ab, ein Jahr Halbwertszeit (96), wirkt nur in den Zielmilieus (127) | so gebaut | kein Widerspruch. Folge für Kulanu, der negative Wert sitzt in Peripherie und Traditionellen, nach dem Abklingen steht Kulanu dort auf dem Grundwert des Modells (14 bis 16 %). DJ (Wert von Kulanu klingt nicht ab) hast du abgelehnt |
| Haftung für das Ressort | Wohnen zu zwei Dritteln Bau, zu einem Drittel Finanzen (78), nur die Verschlechterung seit Amtsantritt (Entscheidung zu v8) | so gebaut | kein Widerspruch. Kulanu wählt Finanzen vor Bau (Wunschressorts Finanzen 20,5, Bau 5,8), Bau geht an Likud oder Union |
| Ministerbilanz | Ansehen folgt den Kennzahlen des eigenen Ressorts | so gebaut, Finanzen trägt ein Drittel des Wohnens | kein Widerspruch |
| Laune bei der Wahl, Partner | ein Viertel | so gebaut | kein Widerspruch, Laune in den Zielmilieus von Kulanu ist positiv |
| Bonus für das Amt | mal Knappheit des Rennens (Befund 112) | so gebaut | kein Widerspruch, mit einem führenden Likud ist das Rennen nicht knapp, die Sammlung wird kleiner |
| Eichung der Kosten des Regierens | „im Verlaufstest an den Kosten des Regierens, … dazu Kulanu 2019 und Yesh Atid 2015“ | geeicht nur an der Partei des Regierungschefs (10) | der Prüffall Kulanu ist nicht erfüllt. Mit den vorhandenen Werten lässt er sich nicht erreichen, weil Kulanu für das Wohnen kaum haftet und die Laune in seinen Milieus positiv ist |

Ergebnis. Keine Stelle, an der der Code vom Doc abweicht. Es fehlt ein Weg, auf dem Kulanu für sein gebrochenes Hauptversprechen bezahlt. Deshalb neuer Mechanismus als Frage EE, gebaut hinter KT_AN=versprechen_haftung (kern/milieus.py, versprechen_haftung, doc_aenderungen Frage EE). Eine Regierungspartei haftet für eine Kennzahl, die eines ihrer Prioritätsgesetze verbessert, wie der Halter des ganzen Ressorts, für die Verschlechterung seit dem Eintritt in die Regierung. Stärke KT_VERS_PUNKTE (S), nach dem Doc an Kulanu 2019 geeicht.

### Messung EE (v251, Stärke 200, gegen den Standard v250)

| Prüfung | v250 | v251 (EE 200) | echt |
| --- | --- | --- | --- |
| Kulanu in den Umfragen 2016 H1, 2017 H1, 2018 H1, 2018 H2 | 10,0, 9,7, 9,8, 9,4 | 9,8, 8,3, 7,3, 7,9 | 2018 etwa 6 |
| Kulanu an der ersten Wahl 2019 | 8,0 | 7,0 | 4 |
| Kulanu in der Peripherie, bei den Traditionellen (erste Wahl 2019) | 11,6, 9,6 | 6,5, 7,8 | Entwicklungsstädte 4,2 |
| Likud in den Umfragen 2018 H2, an der ersten Wahl 2019 | 26,9, 30,5 | 28,6, 32,5 | 32, 35 |
| Partei Gantz an der ersten Wahl 2019 | 13,5 | 20,5 | Blau-Weiß 35 |
| Shas 2018 H2 | 8,3 | 6,9 | 4 bis 6 |
| Regierung ohne Likud | 4 | 5 ok | ab 4 |
| Rotation | 3 NEIN | 6 ok | |
| Mittepartei über 30 | 2 | 0 | ab 4 |
| Läufe mit 2 und mehr Wahlen 2019 bis 2022 | 10 | 10 | 5 Wahlen |
| Startwahl | ok | ok | |
| nicht im Band | 11 | 11 | |
| Dauer | 830 s | 913 s | |

Die Richtung stimmt überall, Kulanu fällt, der Likud gewinnt, Gantz wird stärker. Die Stärke reicht noch nicht für 6 Sitze 2018 und 4 im Jahr 2019. Messung mit Stärke 400 läuft (v252).

### Messung EE mit Stärke 400 (v252, gegen v250)

| Prüfung | v250 | v251 (200) | v252 (400) | echt |
| --- | --- | --- | --- | --- |
| Kulanu in den Umfragen 2018 H2 | 9,4 | 7,9 | 6,4 | etwa 6 |
| Kulanu an der ersten Wahl 2019 | 8,0 | 7,0 | 6,0 | 4 |
| Kulanu Peripherie, Traditionelle | 11,6, 9,6 | 6,5, 7,8 | 4,0, 6,2 | Entwicklungsstädte 4,2 |
| Likud in den Umfragen 2018 H2, erste Wahl 2019 | 26,9, 30,5 | 28,6, 32,5 | 31,1, 33,5 | 32, 35 |
| Shas 2018 H2 | 8,3 | 6,9 | 6,6 | 4 bis 6 |
| Block rechts ohne Kulanu, erste Wahl 2019 | 57 | | 60 | 56 |
| Regierung ohne Likud | 4 | 5 | 5 ok | ab 4 |
| Rotation | 3 NEIN | 6 | 1 NEIN | |
| Läufe mit 2 und mehr Wahlen 2019 bis 2022 | 10 | 10 | 5 | 5 Wahlen |
| Wahlen 2015 bis 2026 | NEIN | NEIN | ok | 7 |
| Mittepartei über 30 | 2 | 0 | 0 | ab 4 |
| Startwahl | ok | ok | ok | |
| nicht im Band | 11 | 11 | 11 | |
| Dauer | 830 s | 913 s | 862 s | |

Mit 400 trifft Kulanu 2018 und den Wahlkreis der Entwicklungsstädte, der Likud steht 2018 und 2019 fast wie echt. Die Wähler von Kulanu gehen aber zum Likud und bleiben rechts, der Block rechts ohne Kulanu steigt auf 60. Ein Patt entsteht dadurch nicht, Rotation und Wahlen 2019 bis 2022 werden eher seltener. Vorschlag in den Fragen unten.

## Schritt 3, Problemliste, warum es kein Patt gibt

Echt kam das Patt im April 2019 auch daher, dass rechts rund 6 % der Stimmen an der Hürde verloren gingen (Neue Rechte 3,22 %, Zehut 2,74 %). Im Spiel gehen rechts an der ersten Wahl 2019 in der Mitte 0,0 % verloren (v250, v252). Zehut tritt in allen 36 Läufen allein an und bleibt unter der Hürde (etwa 1 %, nach DY so gewollt). Die Partei Bennett gibt es an der ersten Wahl 2019 nur in 2 von 36 Läufen (v252).

Ursache gefunden, Fehler im Code (235). Bennett will das Jüdische Heim zu den Russischsprachigen öffnen, die Mitglieder blockieren, er wartet nach 192 mit dem Abgang bis in die letzten 2 Wochen vor dem Ereignis Listen. Der Streit um die Richtung wird aber nur alle 4 Wochen geprüft. In Lauf 3 kam die letzte Prüfung 2,1 Wochen vor dem Ereignis Listen, die nächste erst danach, er ging nie. Behoben, er geht jetzt bei der letzten Prüfung vor dem Ereignis Listen (doc_aenderungen 235, Schalter KT_AUS=richtung_letzte). Probe Lauf 3, Bennett geht am 1. Juli 2019, Partei Bennett holt an der Wahl 11 Sitze (echt 0, Neue Rechte 3,22 %). Messung des Standards mit 235 (v253) und mit EE 400 (v254) läuft.

### Messung 235 (v253, Standard mit 235, gegen v250)

Feste Tests 12 von 12 grün (uebergabe/daten/feste_v253), test_neue_rechte eingeschlossen. Startwahl ok.

| Prüfung | v250 | v253 (235) | echt |
| --- | --- | --- | --- |
| Partei Bennett an der ersten Wahl 2019 | 2 von 36 | 33 von 36, alle über der Hürde, Mitte 7,2 % | Neue Rechte 3,22 %, an der Hürde gescheitert |
| rechts unter der Hürde (erste Wahl 2019) | 0,0 % | 1,7 % | etwa 6 % |
| Likud 2019a, 2019b, 2020, 2021, 2022 | 30, 29, 25, 26, 26,5 | 29 NEIN, 26,5, 25,5, 27,6, 28 | 35, 32, 36, 30, 32 |
| Mittepartei über 30 | 2 | 3 | ab 4 |
| Regierung ohne Likud | 4 | 6 ok | |
| Rotation | 3 NEIN | 3 NEIN | |
| Läufe mit 2 und mehr Wahlen 2019 bis 2022 | 10 | 7 | |
| nicht im Band | 11 | 10 | |
| Dauer | 830 s | 886 s | |

Die Abspaltung der Neuen Rechten kommt jetzt wie im Doc erwartet. Die Partei Bennett ist aber zu stark (Mitte 7,2 % statt 3,22 %), sie hat am Wahltag den vollen Neuheitsbonus, weil sie kurz vor dem Ereignis Listen gegründet wird. Echt stand die Neue Rechte nach der Gründung in den Umfragen bei 6 bis 8 Sitzen und fiel bis zur Wahl. 235 bleibt als Behebung eines Fehlers im Standard. Neuer Punkt 24 in der Problemliste.

## Schritt 5, alles zusammen mit dem Vorschlag EE (v254, Standard mit 235 und EE 400, gegen v253)

| Prüfung | v253 (Standard) | v254 (mit EE 400) | echt |
| --- | --- | --- | --- |
| Kulanu Umfragen 2018 H2, erste Wahl 2019 | 9,4, 8 | 6,4, 7 | etwa 6, 4 |
| Kulanu Peripherie, Traditionelle | | 4,5, 7,2 | Entwicklungsstädte 4,2 |
| Likud Umfragen 2018 H2 | 26,9 | 31,1 | 32 |
| Likud 2019a, 2019b, 2020, 2021, 2022 | 29 NEIN, 26,5, 25,5, 27,6, 28 | 32, 30,5, 26 NEIN, 28, 25,5 | 35, 32, 36, 30, 32 |
| Likud in einem Halbjahr unter 10 Sitzen | | 10 | |
| Partei Bennett an der ersten Wahl 2019 | 7,2 % | 7,6 % | 3,22 % |
| rechts unter der Hürde 2019a | 1,7 % | 2,0 % | etwa 6 % |
| Wahlen 2015 bis 2026 | NEIN | ok | 7 |
| Läufe mit 2 und mehr Wahlen 2019 bis 2022 | 7 | 9 | 5 Wahlen |
| Regierung ohne Likud | 6 | 4 ok | ab 4 |
| Rotation | 3 NEIN | 3 NEIN | ab 4 |
| Mittepartei über 30 | 3 | 0 | ab 4 |
| Startwahl | ok | ok | |
| nicht im Band | 10 | 8 | |
| Dauer | 886 s | 939 s | unter 1200 |

## Fragen an dich

| Nr | Worum es im Spiel geht | Gemessen | Mein Vorschlag |
| --- | --- | --- | --- |
| EE | Eine Regierungspartei, die eine Kennzahl zu ihrem Versprechen gemacht hat (Prioritätsgesetz), haftet für deren Verschlechterung seit dem Eintritt wie der Halter des ganzen Ressorts. Kulanu bezahlt so für die Wohnkosten | v251 (200), v252 (400), v254 (400 mit 235). Mit 400 Kulanu 2018 6,4 Sitze, Peripherie 4 bis 4,5 %, Likud 2018 31, nicht im Band 8. Die Wähler bleiben rechts, Rotation und Mittepartei über 30 werden nicht besser | ja, Stärke 400 (S), nach dem Doc am Prüffall Kulanu 2019 geeicht. Shas haftet mit (Wohnungsbau ist auch seine Priorität) und fällt 2018 von 8,3 auf 6,6, echt 4 bis 6 |

Danach als nächster Hauptpunkt die Partei Bennett (Punkt 24). Sie entsteht jetzt, ist aber zu stark, und damit fehlen weiter die verlorenen Stimmen rechts, die echt im April 2019 das Patt brachten.
