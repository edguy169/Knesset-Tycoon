# Bericht v43 (15. Dezember 2026, Folgeauftrag zu Bericht v42 mit Nachtrag 1)

**Stand für den Großlauf.** Commit 2586cfb (Code), Zweig fable, ohne Schalter. Neu gegen v42 nur 327 (Tabelle „Anteil des Chefs“, Russischsprachige und Säkulare Peripherie +1) und Aufzeichnungen für die Auswertung. Gemessen auf 288d5a5, 2586cfb ändert nur Aufzeichnungen (Lauf 3 bis 2021 gleich geprüft). Feste Tests alle 12 grün (Gesamtlauf auf 2586cfb). Etwa 70 bis 74 s je Lauf (Linux, zwei Prozesse), 36 Läufe rund 22 Minuten. Band 12 und 13 (v42 12 und 12), Prüfpunkte ok, Startwahl mit Startwerten 0 knapp NEIN (Block 63 in 4 Läufen, Anspruch 90 % bis 62), mit 100 ok. Offen für Pascal ist FAO 2 neu (Enthaltung trägt), Messung unten.

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v42 (15. Dezember 2026, 11:41) und Nachtrag 1 (11:46) |
| Messungen | /tmp/erg_v486 bis v489 (neu), v484 und v485 (Stand v42) |
| Werkzeuge | /home/claude/werkzeug, neu dekomp.py (Zerlegung am Wahltag), ernte.py, likud_quelle.py, lage26.py, lage_unmut.py |
| Nächste Nummer | doc_aenderungen 329, Fragen ab FBJ, Problemliste ab 104 |

## Abschnitt 1, FBE (327)

| Punkt | Umsetzung |
| --- | --- |
| Tabelle „Anteil des Chefs“ | parteien.richtung, beim Chef einer Personenpartei pragmatisch ab Verhältnis 0, prinzipientreu ab +1, kompromisslos +2. Vorher für alle ab 0 (Abweichung, berichtigt) |
| Verhältnis | Russischsprachige und Säkulare Peripherie +1 in beide Richtungen (daten.json REL, kern/modell.py Verhältnis im Wählermodell) |
| Doc | Satz zu YB „höchstens die Säkulare Peripherie und die Drusen (beide +1)“ (327) |

Wo das Verhältnis sonst wirkt. Wähler (Ansehen des Kandidaten, 10 mal Verhältnis zum Milieu des Kandidaten, Lieberman bei der Peripherie, Netanyahu und Sa'ar aus der Peripherie bei den Russischsprachigen, die Vorauswahl nutzt nur negative Werte). Ärger über Koalitionen (Identität). Beziehungs- und Lagerwert in Verhandlungen und Listen. Gruppen und Abspaltung (nahe Gruppen ab +1). Machtkampf (Gegendruck aus einem Milieu mit +1 nur ein Viertel). Typ Brücke. Kommunalwahlen.

Folgen (Startwerte 0, Startwahl Lauf 0). Säkulare Peripherie, Likud 25,1 auf 22,4 %, YB 20,8 auf 24,1 %. Russischsprachige, Likud 28,5 auf 33,3 %, YB 28,8 auf 26,6 %. Sitze unverändert. Regierung nach der ersten Wahl ab 2019 mit Likud und YB häufiger (10 und 13 auf 17 und 15 Läufe). Likud später etwas schwächer (Mitte 2022 23,0 auf 20,0, Startwerte 100 21,6 auf 18,5).

| Gegenprobe | v484, v485 | v486, v487 | Befund |
| --- | --- | --- | --- |
| Lieberman nimmt die Säkulare Peripherie | 36, 36 | 36, 34 | ok |
| Partei Sa'ar nimmt die Russischsprachigen | 3, 3 | 0, 1 | Sa'ar kommt aus der Peripherie (prinzipientreu), mit +1 darf er die Russischsprachigen weiter nehmen. Frage FBH |
| Partei Regev nimmt die Russischsprachigen | 2, 3 | 0, 0 | ok |
| Startwahl Block | ok, ok | NEIN (63 in 4 Läufen), ok | knapp, mit 100 im Anspruch |

## Abschnitt 2, FBF, wer es versucht und ob es klappt

Berichtigung zu Bericht v42. Dort stand, der Likud verliere in den späten Jahren, weil Partei Bennett die Traditionellen und Partei Gantz die Russischsprachigen nimmt. Das war nicht zerlegt. Die Zerlegung zeigt, dass beide dort wenig holen.

Zerlegung am Wahltag (dekomp.py, je Kanal einzeln weggenommen, Anteil im Milieu in %).

| Kanal | Bennett bei den Traditionellen (v484 Lauf 7, Übernahme Mai 2020, Wahl Oktober 2021) | Gantz bei den Russischsprachigen (v484 Lauf 0, Übernahme August 2021, Wahl April 2023) |
| --- | --- | --- |
| Stand | Bennett 2,8, Likud 42,8 | Gantz 7,6, YB 39,6 |
| ohne das neue Zielmilieu (Verhältnis, Vorauswahl) | 2,8 und 42,8, Kanal 0 | 7,5 und 39,6, Kanal +0,1 |
| ohne Wahlkampf im Milieu | 2,5 und 42,9, Kanal +0,3 | 6,3 und 39,8, Kanal +1,3 |
| Position vom Tag der Übernahme | 2,7, Kanal +0,1 | 7,5, Kanal +0,1 |
| Bindung an Likud bzw. YB auf 0 | Bennett 4,6, Likud 21,7 | Gantz 8,3, YB 21,8 |
| Bindung an Likud bzw. YB voll | Bennett 2,3, Likud 46,5 | Gantz 7,3, YB 41,1 |

Warum das Verhältnis nichts tut. Im Wählermodell zählt das Verhältnis nur negativ (lam_neg 1, lam_rel 0) und in der Vorauswahl (ab 0). Bennett stand bei den Traditionellen schon bei +1, Gantz bei den Russischsprachigen bei 0, das Mittel über die Zielmilieus springt, wirkt aber nicht. Der Vorschlag aus dem Auftrag (Verhältnis wächst mit der Bindung) hätte deshalb keine Wirkung, er ist nicht gebaut.

Über alle Läufe (ernte.py, Anteil der Liste mit der Partei im Milieu, letzte Wahl vorher, erste und zweite danach).

| Messung | Bennett bei den Traditionellen | Likud dort | Gantz bei den Russischsprachigen | YB dort |
| --- | --- | --- | --- | --- |
| v484 | 3,9, 8,6, 5,1 | 45,6, 43,3, 38,3 | 22,7, 19,0, 23,5 | 34,2, 43,4, 39,4 |
| v485 | 4,2, 5,0, 10,3 | 44,3, 34,3, 31,4 | 20,9, 20,1, 23,9 | 39,1, 40,0, 39,7 |
| v486 | 5,1, 6,0, 7,0 | 42,1, 35,9, 36,5 | 19,2, 17,6, 15,8 | 35,0, 45,2, 46,0 |
| v487 | 3,8, 5,7, 8,1 | 44,2, 33,4, 29,1 | 19,2, 17,8, 22,5 | 35,3, 37,7, 32,6 |

| Punkt | Befund |
| --- | --- |
| b Doc Bindung | Bindung je Gruppe und Partei als laufende Bilanz ist gebaut (waehler.bindung_nach_wahl, ein Viertel je Wahl), die Lagerbindung ergibt sich aus mehreren Bindungen in einer Gruppe. Sie bremst wie gemeint, ohne Bindung an den Likud hätte Bennett 4,6 statt 2,8 % und der Likud 21,7 statt 42,8 %. Keine Abweichung |
| c Lager | Bennett holt bei den Traditionellen 1 bis 6 Punkte, Gantz bei den Russischsprachigen nichts (die Wähler von Gantz dort hatte er schon vorher, aus dem säkular-liberalen Flügel). Das passt zum Doc |
| d Gegenproben | YB hält die Peripherie (2022 22,0 und 17,4 %). Bennett holt Wähler, halbiert den Likud nicht |
| woher der Likud verliert | bei den Traditionellen mehr, als Bennett gewinnt (2026, likud_quelle.py, an Kulanu, Partei Gantz, Partei Netanyahu, Partei Sa'ar), in der Peripherie und bei den Russischsprachigen an YB. Netanyahu verlässt den Likud in 6 und 9 Läufen (v486, v487), im Stand v42 5 und 6, im Stand v41 3 und 1. Nicht weiter zerlegt, Frage FBI |

## Abschnitt 3, Haredim (Auskunft)

Shas bei den Traditionellen 2019 im Mittel 11,2 und 11,1 % (alt), 11,4 und 11,0 % (v484, v485). Partei Bennett nimmt Shas dort nichts. Haredim Mitte 2019a, 2019b, 2022 13 bis 16, im alten Stand gleich (13 bis 15). Keine Abweichung gefunden, 2 behebt nichts.

## Abschnitt 4, Nachtrag 1

### 4.1 Enthaltung trägt eine Minderheit (FAO 2 neu)

Doc v338 Minderheitsregierung „Regierung steht, wenn sie mehr Ja- als Nein-Stimmen hat“, Tolerierer von −15 bis 0 enthält sich. Pascal hat das mit 119 (V b) geändert, „eine Enthaltung reicht nicht mehr“, Vorbild Mai 2019. Der Code folgt 119. KT_AN=enthaltung_traegt stellt den Satz aus v338 her.

| Messung | Band | Minderheiten | Dauer Mitte | über 1 Jahr | über 2 Jahre | längste (Tage) | getragen mit Enthaltung | Lage wie 2026 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v486 ohne | 12 | 69 in 20 Läufen | 154 | 29 % | 12 % | 1099 | 0 | 0 |
| v488 mit | 12 | 79 in 21 Läufen | 143 | 28 % | 8 % | 1099 | 3 in 3 Läufen | 3 (je ein Tolerierer mit Enthaltung, Ja von anderen) |
| v487 ohne, Startwerte 100 | 13 | 93 in 22 Läufen | 175 | 22 % | 10 % | 2170 | 0 | 0 |
| v489 mit, Startwerte 100 | 14 | 89 in 22 Läufen | 175 | 24 % | 10 % | 2170 | 3 in 3 Läufen | 3 |

Echt Rabin 781 Tage. Fälle mit Enthaltung (Lauf, Datum, Regierung, Tolerierer, Ja, Nein, Enthaltung) v488 Lauf 30 2020-01 Likud+UTJ, Shas, Otzma+Yachad+Tkuma, YB 58 zu 55 bei 7. Lauf 31 2023-10 Partei Gantz+Likud+Awoda, YB+Kulanu, Shas 60 zu 52 bei 8. Lauf 24 2025-11 Likud, Partei 2023-11-20, Kulanu, YB, Tolerierer Shas, Awoda, YA, UTJ 59 zu 55 bei 6. v489 Lauf 6 2021-07 Likud+Kulanu 57 zu 53 bei 10, Lauf 28 2022-11 Kulanu, Partei Bennett 2, Awoda 58 zu 54 bei 8, Lauf 5 2020-11 Kulanu, YB, Bennett, Gantz, Yesh Atid mit Shas+UTJ 57 zu 49 bei 14. Prüfpunkte und Startwahl gleich. Vorschlag wie im Auftrag, KT_AN=enthaltung_traegt in den Standard (wenig Wirkung, 3 Regierungen je 36 Läufe, dafür doc-gemäß und durch den 10. Dezember 2026 belegt). Pascal entscheidet.

### 4.2 Prüfpunkt Vereinte Liste nach der Lage

Prüfer neu in tests/verlauf/auswertung.py. Arabische Liste als Partner mit Likud, JH, Bennett oder YB bleibt absurd (wie bisher). Neu, arabische Liste als Tolerierer einer Regierung mit YB oder Bennett ist absurd, wenn der Unmut-Bonus bei ihr oder bei YB oder Bennett 0 ist, mit Bonus Auskunft (Datum, Empörung, Bonus). Dazu die Aufzeichnung der Lage je Bildung (spiel, bildung_lage). Ergebnis in allen vier Messungen 0 absurd, 0 erlaubt.

Stellt das Spiel die Lage her (lage_unmut.py). Der Bonus ist gebaut (regierung._bewertung, Empörung der eigenen Wähler über 50, je Punkt +1, höchstens 30, vtest.summe nur gegenüber einem neuen Kopf). Keine Abweichung.

| Messung | Bildungen | nach harter rechter Regierung (Likud mit Otzma oder Tkuma) | Empörung Zentrum über 50 | Empörung Arabische Bürger über 50 | Bonus Vereinte Liste | Bonus YB, Bennett, Yesh Atid |
| --- | --- | --- | --- | --- | --- | --- |
| v486 | 271 | 32 | 2 | 16 | 14 | 3 |
| v487 | 250 | 21 | 0 | 9 | 9 | 3 |

Befund. Die Vereinte Liste kommt nach harten Regierungen oft in den Unmut, die Mitte fast nie, weil die Empörung im Säkularen Zentrum selten über 50 steigt. Die Lage von 2026 entsteht deshalb im Spiel kaum (Problemliste 103).

### 4.3 Bennett, Verhindern kostet auch die Eigenen

Im Code gibt es Groll der Gruppen beim Eintritt in eine Regierung (Partner, die sie nicht mögen, koalition.start, milieus.gespraech) und Groll von Politikern bei gebrochenen Zusagen. Für ein Nein zu einer Regierung, die die eigenen Gruppen und Politiker wollen, gibt es nichts. Das Doc nennt dafür auch nichts (Groll nur beim Eintritt, „Kommt sie gar nicht in die Regierung, verfällt die Zusage ohne Groll“). Kein fehlendes Glied, Frage FBG mit Vorschlag.

### 4.4 Doc und Gegenproben

Doc Minderheitsregierung, Zeile Partner und Tolerierer, Satz zu Lieberman berichtigt (328). Die Gegenprobe „YB nicht mit den Haredim“ gilt nur für 2019 bis 2022. Im Bericht steht sie nur als „nach der ersten Wahl ab 2019 Regierung mit Likud und YB“ (yb_gegenprobe.py, erste Wahl ab 2019), danach wird nichts geprüft.

## Abschnitt 5, Abschlussmessung

| Messung | Stand | nicht im Band | Wahlen 2019 bis 2022 | Prüfpunkte | YB geht auf (Läufe) | YB eigene Partei bis Ende 2022 | YB in der Peripherie 2015, 2019b, 2022 | Anschlüsse | erste Regierung 2015 ohne YB, Beitritt 2016, Austritt 2018, nach der ersten Wahl ab 2019 mit Likud und YB | Dauer s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v484 | Standard neu (Folgeauftrag zu v41) | 12 | ok | ok | 1 | 35 | 19,7, 17,0, 13,7 | 17 | 36, 0, 0, 10 | 1162 |
| v486 | Standard v43 | 12 | ok | ok | 1 | 35 | 23,0, 19,9, 22,0 | 18 | 34, 0, 0, 17 | 1300 |
| v488 | Standard v43 mit enthaltung_traegt | 12 | ok | ok | 2 | 35 | 23,0, 19,9, 22,0 | 19 | 34, 0, 0, 16 | 1314 |
| v485 | Standard neu, Startwerte 100 | 12 | ok | ok | 2 | 36 | 20,1, 17,0, 16,6 | 21 | 35, 0, 0, 13 | 1228 |
| v487 | Standard v43, Startwerte 100 | 13 | ok | ok | 2 | 36 | 23,3, 20,9, 17,4 | 24 | 35, 1, 0, 15 | 1336 |
| v489 | dasselbe, Startwerte 100 | 14 | ok | ok | 3 | 36 | 23,3, 20,9, 18,7 | 24 | 35, 1, 0, 15 | 1488 |

Likud Mitte und 10 % je Wahl.

| Messung | 2019a | 2019b | 2020 | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| echt | 35 | 32 | 36 | 30 | 32 | 27 |
| v484 | 25,0 und 20,5 | 24,0 und 18,0 | 21,0 und 16,5 | 21,5 und 16,5 | 23,0 und 13,0 | 18,9 und 6,0 |
| v486 | 24,0 und 17,2 | 24,0 und 19,0 | 21,0 und 15,0 | 21,0 und 10,0 | 20,0 und 10,5 | 16,9 und 5,8 |
| v488 | 24,0 und 17,2 | 24,0 und 19,0 | 21,0 und 15,0 | 21,0 und 10,0 | 20,0 und 10,5 | 16,4 und 5,2 |
| v485 | 26,5 und 20,6 | 26,0 und 17,4 | 20,0 und 16,5 | 22,0 und 13,3 | 21,6 und 10,9 | 13,6 und 7,0 |
| v487 | 24,5 und 18,6 | 24,0 und 18,2 | 19,5 und 14,5 | 20,5 und 13,0 | 18,5 und 12,9 | 11,9 und 4,9 |

Haredim Mitte 2019a, 2019b, 2022, v486 14, 13, 15, v487 14, 14, 16 (echt 16, 16, 18).

Bennett und Gantz je Lauf (ernte.py). Bennett nimmt die Traditionellen in 27 und 29 Läufen (2016 bis 2024), Gantz die Russischsprachigen in 23 und 31 Läufen (2021 bis 2024), was sie dort holen in Abschnitt 2.

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag | Schalter |
| --- | --- | --- | --- | --- |
| FAO 2 neu | Trägt eine Enthaltung eine Minderheitsregierung (zurück zum Doc v338, 119 zurücknehmen)? | Mit 119 reicht eine Enthaltung nicht, Eisenkot wäre am 10. Dezember 2026 gescheitert. Gemessen 3 Regierungen mehr je 36 Läufe, Band und Prüfpunkte gleich | ja, KT_AN=enthaltung_traegt in den Standard | KT_AN=enthaltung_traegt |
| FBG | Kostet ein Nein zu einer Regierung, die die eigenen Gruppen und Politiker wollen, Groll? | Bennett verhinderte 2026 eine Regierung, die seine Fraktion wollte, alle sechs gingen zu Eisenkot. Im Spiel kostet nur der Eintritt Groll, nicht das Nein | spiegelbildlich zum Eintritt, beim Nein auf eine wirklich verhandelte Option (326 a bis c) Groll der Gruppen, deren Groll gegen die Partner dieser Option kleiner ist als ihr Gewinn aus dem Regieren (Regierungswille aus der Summe), dazu Groll der Politiker mit Ämtergewicht ab 1 (Karrieristen, Strippenzieher, Egoisten) gegen die eigene Partei, 15 mal Ämtergewicht (S). Austritt, Wechsel und Abspaltung laufen dann über die vorhandenen Schwellen | keiner, nicht gebaut |
| FBH | Darf Sa'ar (Säkulare Peripherie, prinzipientreu) nach 327 die Russischsprachigen nehmen? | Mit +1 zwischen beiden Milieus erlaubt die Tabelle es ihm, gemessen 0 und 1 Läufe | ja, das folgt aus der Entscheidung, Sa'ar ist säkular rechts wie Lieberman | keiner |
| FBI | Soll der Verlust des Likud in den späten Jahren weiter zerlegt werden (an Kulanu, Gantz, Netanyahu, Sa'ar, YB)? | Likud Mitte 2026 11,9 bis 16,9 statt 27. Bennett und Gantz sind nicht die Ursache | ja, als eigener Punkt im nächsten Auftrag | keiner |
