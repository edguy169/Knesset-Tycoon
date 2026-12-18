# Bericht v52 (18. Dezember 2026, Folgeauftrag zu Bericht v51)

**Stand für den Großlauf.** Nein. Der Likud ist im Rahmen, Blau-Weiß nicht (19 an den Wahlen statt ab 30), die zwei größten auch nicht. Der Start der Partei Gantz stimmt im Zeitplan mit den Quellen überein, zu klein sind Neuheitsbonus und gemeinsame Liste. Neuer Standard ist 371 (FCO). 370 (FCQ) und 372 (FCR) bleiben Vorschläge hinter Schaltern. Feste Tests 12 grün.

| | |
| --- | --- |
| Zweig | fable |
| Standard | 366, 367 und 371 im Standard (Commit d9a39dc), Schlussmessung v690/v691 (s526), feste Tests s526 |
| Messungen | v690/v691 (371), v692/v693 (355), v694/v695 (355 mit 370), v696/v697 (Bonus 1,6), v698/v699 (Bonus 1,6 mit 370), Spur v682 Lauf 21, Probe gantz_probe 24 Läufe |
| Nächste Nummer | Änderung 373, Frage FCS, Problemliste 150, Bericht v53 |

## Zieltabelle

| Punkt | Ziel | Standard v690/v691 (371) | 370 v682/v683 | 355 v692/v693 | Bonus 1,6 v696/v697 | Bonus 1,6 mit 370 v698/v699 | im Rahmen (Standard) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | ab 29 | 33 / 31 / 31 / 32 / 30,5 | 34 / 31 / 32 / 33 / 32 | 31 / 29,5 / 29 / 31 / 29 | 33 / 31 / 30 / 31 / 30 | 34 / 30 / 31 / 32,5 / 32 | ja |
| Likud Mitte (Startwert 100) | ab 29 | 34 / 31 / 31 / 32 / 30,5 | 35 / 32 / 33 / 33,5 / 32,5 | 30 / 29 / 28 / 30 / 29 | 33 / 31 / 31 / 31 / 30 | 34 / 31 / 32 / 33 / 32 | ja |
| Likud unter 12 (72 Läufe) | 0 | 1 (2026) | 1 (2024) | 13 | 2 (2026) | 3 | knapp nein |
| Netanyahu verliert oder geht | nie | nie | nie | einmal (Flügel) | nie | nie | ja |
| zwei größte 2019a / 2019b / 2020 | ab 62 | 51,5 / 47 / 47 | 55 / 47,5 / 51 | 56 / 54 / 52 | 53 / 48 / 49 | 56,5 / 50,5 / 51 | nein |
| Blau-Weiß an den Wahlen 2019 bis 2022 | ab 30 | 19 | 21 | 24 | 22 | 23 | nein |
| Blau-Weiß bei den Traditionellen | echt 22 bis 39 % | 6,0 % | | 9,4 % | 7,4 % | 8,7 % | nein |
| Gantz allein in den Umfragen (erstes halbes Jahr) | echt 12 bis 15, nach der Rede 19 bis 24 | 9,6 (Spitze 13) | | 21,4 (Spitze 26,5) | 15 (Spitze 18) | 15,2 (Spitze 20) | nein |
| Liste Gantz mit Yesh Atid, erste 5 Wochen | echt 35 bis 36 | 18 | | 25 | 21,5 | 22,8 | nein |
| Startwahl, nicht im Band, Absurdes | wie v590/v591 | Block 61 bis 62, 13 / 13, ok | 12 / 12, zweite Wahl 2015 NEIN | 11 / 13, NEIN | 12 / 12, ok | 12 / 14, zweite Wahl 2015 NEIN | ja |
| Startumfrage Likud, Kulanu | 23,76 / 7,61 % | 23,81 / 7,63 | | | | | ja |
| feste Tests | 12 grün | 12 grün (s526) | | | | | ja |

## 0. Entscheidungen umgesetzt

| Punkt | Umsetzung |
| --- | --- |
| FCP (370) neu gemessen | v682/v683 liefen schon auf dem neuen Standard (Arbeitskopie s522 mit 366 und 367 an), Vergleich gegen v686/v687. Likud im Rahmen und höher, Blau-Weiß 21 statt 19, zwei größte 55 / 47,5 / 51 statt 51,5 / 47 / 47, nicht im Band 12 / 12 statt 13 / 13, Abstürze 1 von 72 wie Standard. Schlechter ist die zweite Wahl 2015, 3 von 9 Startwahlen mit 60 Sitzen (Standard 0 von 6), Startwert 0 2 von 4 (NEIN, Grenze ein Drittel). Deshalb Frage FCQ, 370 bleibt hinter dem Schalter |
| Zweite Wahl 2015 (v682 Lauf 21, Spur KT_DBG_FORM) | Likud 30, ZU 24, rechter Block 60, Yachad scheitert mit 2,92 %. Rechter Block ohne Yisrael Beiteinu 60, mit ihm sagt ein Partner nein (Chance 0). Einheitsregierung Likud, ZU, Kulanu, die ZU sagt in allen drei Runden nein (Summe 0,7, verdeckt −2,3, zusammen −1,6 unter der Ja-Grenze 0), zugestehen bringt nichts. Neuwahl 12. Oktober 2015. Im Standard sagt die ZU in allen 6 Läufen mit Block 60 knapp ja. Kein Fehler gegen das Doc |
| FCO (371) | gebaut, Standard, Messschalter KT_AUS=gnade_rueckkehr. kern/personen.py, sperre merkt bei Urteil den Vorsitz, begnadigung setzt den Chef zurück, Nachfolger Groll +60 mal Typ und Anteil, Treue über 337 zurück. Messung v690/v691, 7 von 36 Läufen weichen ab, alle erst ab einer Begnadigung (Lauf 28 Ben-Gvir bleibt Chef von Otzma, Lauf 29 Bennett, Lauf 9 Bennett). Zielrahmen gleich wie Standard |
| FCJ (362), FCH (364) | bleiben hinter Schaltern |

## 1. Start der Partei Gantz gegen echte Umfragen

### 1a Quellen

| Zeitpunkt | echt | Quelle |
| --- | --- | --- |
| vor der Gründung (2018) | geeignet als Ministerpräsident Netanyahu 38 %, Gantz 12 % | Jerusalem Post (Umfrage Ende 2018) |
| Gründung 27. Dezember 2018 bis Ende Januar 2019 | Partei Gantz 12 bis 15 Sitze (Kan 13, Maagar Mochot 13, Kanal 12 13), Yesh Atid 10 bis 14, Likud 30 bis 32, Arbeitspartei 6 bis 11 | Israel Hayom 31.12.2018, 3.1.2019, 17.1.2019, Times of Israel |
| nach der ersten Rede 29. Januar 2019 | Partei Gantz 19 bis 24 (Kanal 13 24, Kan 22, Israel Hayom 19), Likud 28 bis 32 | Times of Israel, Calcalist 31.1.2019, World Israel News 7.2.2019 |
| geeignet nach der Rede | Kanal 13 42 zu 42, Israel Hayom 38 zu 22 | Jerusalem Post, Israel Hayom 1.2.2019 |
| vor der Liste (Februar) | Gantz im Mittel 22, Yesh Atid 11 | Jewish Press 22.2.2019 |
| Liste Blau-Weiß 21. Februar 2019 | 35 bis 36 (Kanal 12 36 zu Likud 30, Kanal 13 36 zu 26, Kan 35 zu 32), Israel Hayom 36 zu 31 | Ynet, Jerusalem Post, Israel Hayom 22. und 25.2.2019 |
| geeignet nach der Liste | 37 zu 36 (TV, 21. Februar), 46 zu 40 (Kanal 13), 41 zu 40 Gantz vorn (Kan, 1. März), 45 zu 36 (Israel Hayom) | Jerusalem Post, Times of Israel |
| Wahl 9. April 2019 | Blau-Weiß 35, Likud 35, Arbeitspartei 6 | Wahlergebnis |

### 1b Spiel, 72 Läufe Standard (v690/v691)

| Größe | Spiel (Mitte, 10 bis 90 %) | echt |
| --- | --- | --- |
| Partei Gantz gegründet | 65 von 72 Läufen, 2018 9, 2019 48, später 8 | 27. Dezember 2018 |
| Gründung bis zur Wahl | 3,2 Monate (3,2 bis 3,5) | 3,4 Monate |
| erste Umfrage allein | 9 (5 bis 12) | 12 bis 15 |
| erstes halbes Jahr allein, Mittel / Spitze | 9,6 / 13 | 13, nach der Rede 19 bis 24 |
| Umfeld vor der Gründung | Likud 29, Yesh Atid 15, Arbeitspartei (Union) 14 | Likud 30 bis 32, Yesh Atid 10 bis 14, Arbeitspartei 6 bis 11 |
| gemeinsame Liste vor der ersten Wahl | 47 von 65, Gründung bis Liste 1,8 Monate | 21. Februar 2019, 1,8 Monate |
| Liste in den ersten 5 Wochen | 18 (15 bis 20) | 35 bis 36 |
| erste Wahl, Liste mit Gantz | 18 (8 bis 21) | 35 |
| Knappheit und Chance am Wahltag (6 Läufe, amt_probe) | Knappheit 0,9, Chance Likud 0,81, Gantz 0,72, Arbeitspartei 0,24 | Rennen offen (geeignet 37 zu 36 bis 46 zu 40) |

### 1c Zerlegung (gantz_probe, 24 Läufe, 5 Wochen nach der Gründung, Sitze ohne Messfehler und Hürde)

| Teil | Gantz allein (Mitte) | Wirkung |
| --- | --- | --- |
| Standard | 9,8 | |
| ohne Neuheitsbonus | 5,5 | Bonus +4,3 |
| Neuheitsbonus mal 2,67 (wie die Bindung seit 358) | 16,9 | +7,1 |
| ohne Bonus für das Amt | 9,3 | Amt +0,5 |
| ohne Teilung mit ähnlichen Parteien (Sichtbarkeit) | 11,1 | Teilung −1,3 |
| Liste mit Yesh Atid | 15,7 | getrennt 9,8 und 7,2, Liste −1,6 |
| Liste mit Yesh Atid, Bonus mal 2,67 | 20,1 | |
| Kandidat bei der Gründung | Bekanntheit 90, Ansehen 68 (59 bis 78) | Bonus voll (ab 80 und ab 60) |

Befund. Zeitplan (Gründung kurz vor dem Ereignis Listen, 192, Liste nach 1,8 Monaten) und Kandidat passen zu den Quellen. Der Neuheitsbonus ist der größte Teil und wurde gegen die Bindung vor 358 geeicht, seither verlieren neue Parteien gegen die alten (wie schon FCB, 355). Die Liste mit Yesh Atid ist kleiner als beide getrennt, weil sie je Wähler mit ihrer besten Partei zählt (Doc), echt gewann die Liste 2 bis 3 Sitze. Den Rest halten Arbeitspartei im Säkularen Zentrum und Likud bei den Traditionellen (Bindung, Punkte 140 und 146).

### 1d Einordnung

| Befund | Art | Folge |
| --- | --- | --- |
| Gründung, Liste, Kandidat | stimmt mit Quellen | nichts zu ändern |
| Neuheitsbonus zu klein seit 358 | Regel (Wert S) | Vorschlag 372 (Bonus 1,6), Frage FCR, für alle neuen Parteien |
| Liste kleiner als die Summe | Doc (beste Partei der Liste) | kein Fehler, Punkt 148 |
| Bonus für das Amt klein (+0,5) | Doc | mit 370 mehr (FCQ) |

### 1e Messungen (72 Läufe je Zeile)

| Variante | Likud Mitte 0 / 100 | unter 12 | Blau-Weiß | zwei größte 2019a | Traditionelle Blau-Weiß | Absurdes |
| --- | --- | --- | --- | --- | --- | --- |
| Standard v690/v691 | 33/31/31/32/30,5 und 34/31/31/32/30,5 | 1 | 19 | 51,5 | 6,0 % | ok |
| 355 Bonus mal 2,67 v692/v693 | 31/29,5/29/31/29 und 30/29/28/30/29 | 13 | 24 | 56 | 9,4 % | NEIN (Startwert 0) |
| 355 mit 370 v694/v695 | 33/30/31/32,5/32 und 33/31/31,5/32/31 | 3 | 25 | 58 | 9,3 % | NEIN (zweite Wahl 2015, Netanyahu gründet neu) |
| Bonus 1,6 v696/v697 | 33/31/30/31/30 und 33/31/31/31/30 | 2 | 22 | 53 | 7,4 % | ok |
| Bonus 1,6 mit 370 v698/v699 | 34/30/31/32,5/32 und 34/31/32/33/32 | 3 | 23 | 56,5 | 8,7 % | NEIN (zweite Wahl 2015) |

Keine Variante hält den Likud-Rahmen, ohne etwas schlechter zu machen. Bonus 1,6 kommt am nächsten (ein Absturz mehr, beide spät 2026). Keine Variante bringt Blau-Weiß auf 30.

## 2. Abschluss

| Punkt | Stand |
| --- | --- |
| in den Standard | 371 (FCO, Entscheidung) |
| Vorschläge hinter Schaltern | 370 (FCQ, KT_AN=amt_fuehrende), 372 (FCR, KT_NEU_BONUS=1.6), 355 (KT_AN=neuheit_faktor, nicht empfohlen), 362, 364 |
| Datenkorrekturen | keine (Gantz-Daten und Zeitplan stimmen mit den Quellen) |
| Codefehler | keine gefunden (zweite Wahl 2015 und Start Gantz folgen dem Doc) |
| feste Tests | voller Lauf auf s526 (Standard mit 371), 12 von 12 grün |
| Großlauf | nein, Blau-Weiß und zwei größte nicht im Rahmen |

### Fragen

| Frage | Worum es geht | Vorschlag |
| --- | --- | --- |
| FCQ | 370 (Bonus für das Amt nur für die beiden Führenden) bringt Likud höher, Blau-Weiß 21, zwei größte 55. Dafür bei knappen Startwahlen mit 60 Sitzen öfter Neuwahl 2015 (3 von 9), weil die Union die große Koalition knapp ablehnt | in den Standard, die Neuwahl bei 60 Sitzen ist plausibel und selten (3 von 72) |
| FCR | Neuheitsbonus 1,6 statt 1,0 für alle neuen Parteien. Gantz startet dann wie echt (14 bis 15 Sitze), Blau-Weiß 22, Likud im Rahmen, ein Absturz mehr (2026) | in den Standard, wenn ein später Absturz mehr tragbar ist, sonst nein |

## Quellen

| Quelle | Inhalt |
| --- | --- |
| Times of Israel, Survey shows Gantz's popularity holding steady (Februar 2019) | 19 bis 24 Sitze nach der ersten Rede, vorher 12 bis 15 |
| Israel Hayom 31.12.2018, 3.1.2019, 17.1.2019 | Gantz 13, Yesh Atid 13 / 10 bis 14, Likud 31 bis 32 |
| Calcalist 31.1.2019 | Kanal 13 Gantz 24, Likud 30 |
| World Israel News 7.2.2019 | Kan Likud 32, Gantz 22 |
| Israel Hayom 1.2.2019 | Likud 28, Gantz 19, geeignet 38 zu 22 |
| Jerusalem Post (Kanal 13, 30.1.2019) | geeignet 42 zu 42 |
| Jewish Press 22.2.2019 | Gantz allein im Mittel 22, Yesh Atid 11 |
| Ynet, Jerusalem Post, Israel Hayom 22.2.2019 | Blau-Weiß 36 / 36 / 35, Likud 30 / 26 / 32 |
| Israel Hayom 25.2.2019 | Blau-Weiß 36, Likud 31, geeignet 45 zu 36 |
| Times of Israel 2.3.2019 | Kan geeignet Gantz 41, Netanyahu 40, Kanal 13 46 zu 40 |
| Jerusalem Post (Ende 2018) | geeignet Netanyahu 38, Gantz 12 |
