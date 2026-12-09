# Bericht v26 (9. Dezember 2026, Folgeauftrag zu Bericht v25, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v222 (Bericht v25), Stand d8cf42f |
| Reihenfolge des Auftrags | 1 DU und DS einzeln, dann zusammen, 2 DZ, 3 DY und DX a und b, 4 Spanne der Peripherie, 5 Rotationen 2020 und 2021, 6 Dauer, 7 alles zusammen und Problemliste |
| Standard am Ende | 224 (DU), 225 (DS), 226 (DZ), 229 (Themenanteil 0,10), 230 (Polarisierung), Eichung 214/215 |
| Hinter Schaltern, aus | 227 (KT_AN=rel_eigen mit eigener Eichung), 231 (KT_HAMAS_A=0.05), EB (KT_AN=verhasst_milieu), EC (KT_AN=bruch_waehlerlager), ED (KT_AN=themenhoheit), EA (KT_ZETA), DX (KT_AN=zehut_fans), 223, DT |
| Nächste Nummer | doc_aenderungen 232, Fragen ab EE |
| Neue Werkzeuge | uebergabe/diag/arabische_listen.py, beliebtheit_mp.py, hamas_zeit.py, bildung_optionen.py, likud_wanderung.py, Aufzeichnung umfrage_likud_kulanu_hj und beliebtheit_mp im Verlaufstest |

## Schritt 1, DU und DS (Gegnerschaft)

DS gebaut als 225. Die Regel Gegnerschaft aus dem Doc (Abschnitt Prioritäten) stand in kern/vt/abgeleitet.py (gegnerschaft, prioritaeten) und wirkte nur mit dem Zusatz „--gegner“ in der Kommandozeile. Die Liste REGELN in kern/regierung.py enthält den Zusatz zwar, die Prioritäten der Startfraktionen entstehen aber ohne ihn, und kern/gesetze.py ruft die Prioritäten im Spiel ohne ihn auf. Jetzt gilt sie immer, Messschalter KT_AUS=gegnerschaft.

Prüfung, ob sie greift. Die Regel verlangt, dass die Zielmilieus der Partei das Milieu mit dem Kerninteresse im Schnitt mit −1 oder schlechter sehen und die Partei dagegen steht.

| Partei | Zielmilieus | Verhältnis zu den Ultraorthodoxen | greift | Prioritäten vorher | Prioritäten mit 225 |
| --- | --- | --- | --- | --- | --- |
| Yisrael Beiteinu | Russischsprachige | −1 | ja | Konversion, Zivilehe, Gelder der Autonomiebehörde | Wehrdienst für Ultraorthodoxe, Konversion, Zivilehe |
| Yesh Atid | Säkulares Zentrum | −1 | ja | Verkehr am Schabbat, Kernfächer an ultraorthodoxen Schulen, Konversion | Wehrdienst für Ultraorthodoxe, Verkehr am Schabbat, Kindergeld |
| Likud | Peripherie, Traditionelle | zu den arabischen Bürgern −2 | ja | Gelder der Autonomiebehörde, Zuweisungen an die Städte, Wohnungsbau | Gelder der Autonomiebehörde, Zivildienst für arabische Bürger, Zuweisungen an die Städte |
| Jüdisches Heim | Nationalreligiöse, Traditionelle | zu den arabischen Bürgern −2 | ja | Gelder der Autonomiebehörde, Zuweisungen, Baubudget Judäa und Samaria | Gelder der Autonomiebehörde, Zivildienst für arabische Bürger, Zuweisungen an die Städte |

Ein zweites Zielmilieu hebt den Schnitt bei keiner dieser Parteien über −1, die Drusen sind bei keiner Zielmilieu.

### DU einzeln gegen den Standard v222 (v227, KT_AN=gegen_alternative)

| Prüfung | v222 | v227 (DU) | Anspruch |
| --- | --- | --- | --- |
| Block ab 61, Wahl bis Mitte 2018 | 8 NEIN | 0 ok | höchstens 7 |
| Block der Startwahl | ok | ok | |
| Rotation | 23 | 1 NEIN | ab 4 |
| Wahlen 2019 bis 2022 mit 2 und mehr | 19 | 11 (einmal 5 Wahlen) | 5 Wahlen |
| Regierung ohne Likud | 13 | 5 | ab 4 |
| Mittepartei über 30 | 0 | 1 | ab 4 |
| nicht im Band | 9 | 14 | 0 |
| Dauer | 1268 s | 968 s | unter 1200 |

Neu außerhalb des Bands mit DU sind die Haredim 2019a und 2019b (Mitte 13 und 13,5, echt 16) und die arabischen Listen 2019b und 2020 zu tief (11, echt 13 und 15). Die Haredim regieren jetzt meist von 2015 an (echte Startregierung) und tragen die Kosten des Regierens, die arabischen Listen kommen nicht wieder zusammen (DZ folgt).

## Punkt 8, Doc-Tabellen der Positionen

Eingetragen als doc_aenderungen 228 (Otzma Religion +80 und Wirtschaft +10 nach dem Text, Yachad auf allen fünf Achsen nachgetragen). Code und Daten unverändert, sie standen schon richtig.

## Punkt 7, DT (koalitionsgerichtetes Wählen)

Bleibt aus, steht in der Problemliste. Zu meiner Aussage im Bericht v25. Gelesen habe ich den Volltext von Bargsted und Kedar (AJPS 53, 307 bis 323, Fassung auf web.mit.edu/okedar). Tabelle 2 (bedingtes Logit, Bezug Kadima) zeigt den Effekt der Erwartung nur bei Arbeitspartei (−0,009, Standardfehler 0,005) und Likud (0,018, Standardfehler 0,006), bei Meretz, Shas, Yisrael Beiteinu und Mafdal ist er nicht signifikant. Die Autoren erklären das damit, dass Arbeitspartei und Likud die beiden möglichen Koalitionen bestimmen. Gemessen wurde die Erwartung als Chance des Likud in der Regierung minus Chance der Arbeitspartei, also nur für zwei Parteien, deshalb lässt die Studie die Wirkung bei kleinen Parteien offen. Mein Satz „nur bei den Parteien, die die Koalition bestimmen“ war für die Studie zu weit, belegt ist nur, dass er bei diesen beiden auftrat und bei den übrigen vier nicht nachweisbar war. Dein Einwand stimmt, auf die großen Parteien begrenzt zählte F doppelt mit der Sammlung.

## Punkt 4, Spanne der Säkularen Peripherie bei Religion und Staat (−60 bis −10)

Quellen.

| Quelle | Befund |
| --- | --- |
| Pew 2016, Israel's Religiously Divided Society, Kapitel Religion, Politik und öffentliches Leben | Hilonim (Säkulare) 94 % gegen das Einstellen des öffentlichen Verkehrs am Schabbat, 88 % für die Trennung von Religion und Regierung, 65 % für Trauungen durch konservative und Reformrabbiner. Masortim (Traditionelle) gespalten, 44 % für das Einstellen, 52 % dagegen, bei Religion und Regierung etwa hälftig. Eine Aufteilung nach Aschkenasim und Mizrahim gibt die Seite nicht |
| IDI 2019, Religion and State, Israelis Seek Change in Existing Arrangements | 79 % der Säkularen und Nichtreligiösen für offene Geschäfte und Verkehr am Schabbat, Religion und Staat entscheidet aber nur für 15,5 % die Wahl |
| Hiddush, Religion and State Index (Ynet) | über 60 % würden Religion und Staat ganz trennen, 27 % für den Status quo bei der Kaschrut |

Ergebnis. Die Quellen zeigen bei Säkularen keinen erheblichen Teil, der den Status quo will. Wer den Status quo will, sind die Traditionellen, und die haben im Spiel ein eigenes Milieu mit der Spanne −10 bis +40. Eine Aufteilung der Säkularen nach Herkunft (Mizrahim) habe ich nicht gefunden. Nach deiner Regel messe ich deshalb keine breitere Spanne. Was die Quellen dagegen zeigen, ist die geringe Bedeutung des Themas für die Wahl (15,5 %), das passt zum Gewicht 10 der Achse bei der Peripherie (Randachse). Die Nähe des Likud bei der Peripherie liegt danach nicht an der Spanne. Offen bleibt, warum Kulanu bei den Pragmatischen der Peripherie vor dem Likud liegt, das nehme ich mit den Rotationen (Schritt 5) wieder auf.

## Folgeauftrag 2 zu v25, Punkt 1, was den Likud nach 2019 drückt

### b, wohin die Wähler des Likud gehen (v222, uebergabe/diag/likud_wanderung.py, Anteil im Milieu, Likud mit jeder Liste, auf der er steht)

| Milieu | Wahl 1 (meist 2019) | Wahl 2 | Wahl 3 | Wahl 4 | Wahl 5 | Gewinner |
| --- | --- | --- | --- | --- | --- | --- |
| Säkulare Peripherie | 42,6 | 43,1 | 34,7 | 16,9 | 19,6 | Kulanu (11,5 auf 27,5 bei Wahl 4) |
| Traditionelle | 52,0 | 44,8 | 29,4 | 15,9 | 17,6 | Kulanu (9,4 auf 22,9), Shas (9,8 auf 18) |
| Russischsprachige | 18,0 | 13,9 | 7,8 | 7,8 | 3,7 | Yisrael Beiteinu, Kulanu, Partei Gantz |
| Säkulares Zentrum | 3,0 | 4,9 | 4,5 | 3,4 | 3,7 | gleich niedrig |

Der Verlust des Likud nach 2019 ist fast ganz ein Verlust an Kulanu bei den Peripherie- und Traditionellenwählern (dazu Shas bei den Traditionellen). Kulanu steht bei den Pragmatischen dieser Milieus auf allen Achsen in der Mitte und ist für sie die nächstbeste Partei, sobald der Likud Nutzen verliert. Woher dieser Verlust kommt (Beliebtheit Netanyahus, Laune, Regieren), zeigt c.

### Likud je Stand (Mitte der Läufe, Sitze 2019a, 2020, 2021, 2022, 2026, aus den abgelegten Verläufen)

| Stand | 2019a | 2020 | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- | --- |
| v180 | 27,5 | 23,5 | 23,5 | 21,4 | 18,5 |
| v198 (202 bis 205) | 26,5 | 23,0 | 24,0 | 21,4 | 17,2 |
| v199 (206 bis 209) | 24,5 | 18,0 | 18,5 | 17,8 | 14,0 |
| v203 (nur 213) | 23,9 | 17,5 | 18,5 | 14,0 | 10,9 |
| v211 (Standard 211 bis 215) | 30,5 | 25,0 | 25,5 | 24,0 | 16,8 |
| v218 (DN) | 30,0 | 22,5 | 19,0 | 17,5 | 16,8 |
| v222 | 28,5 | 20,0 | 19,5 | 15,0 | 10,5 |
| v224 (mit 223) | 28,4 | 22,0 | 20,3 | 16,9 | 14,8 |
| v227 (DU) | 31,5 | 21,0 | 22,0 | 18,0 | 14,0 |
| v228 (225) | 29,5 | 21,0 | 20,5 | 16,0 | 17,2 |

Die Streuung zwischen Ständen ohne echte Änderung ist groß (v222 und v224 unterscheiden sich 2026 um 4,3 Sitze bei sonst kleiner Änderung). Sichtbare Stufen sind 206 bis 209 (v199, 2020 minus 5) und 213 (v203). Die Einzelmessungen am heutigen Standard folgen.

### Erster Schritt danach, DU und 225 zusammen (v229, Standard S1, Themenanteil zum Vergleich noch 0,20)

| Prüfung | v222 | v229 (DU und 225) | Anspruch |
| --- | --- | --- | --- |
| Block ab 61, Wahl bis Mitte 2018 | 8 NEIN | 1 ok | höchstens 7 |
| Rotation | 23 | 4 ok | ab 4 |
| Wahlen 2019 bis 2022 mit 2 und mehr | 19 | 12 | 5 Wahlen |
| Regierung ohne Likud | 13 | 4 ok | ab 4 |
| Mittepartei über 30 | 0 | 1 | ab 4 |
| nicht im Band | 9 | 11 | |
| Dauer | 1268 s | 1058 s ok | unter 1200 |

225 einzeln (v228 gegen v222). Läufe mit 2 und mehr Wahlen 2019 bis 2022 19 auf 18, darunter jetzt 3 Läufe mit 5 oder 6 Wahlen (vorher 0), frühe Wahlen 8 auf 10 (DU behebt das), Regierungen des Likud 2019 und 2020 mit Yisrael Beiteinu und Haredim 2 auf 5 von 20 und 24 (Gegenprobe verfehlt, kleine Zahlen). Echt scheiterte das an Lieberman und dem Wehrdienst, im Spiel steht der Wehrdienst jetzt bei Yisrael Beiteinu vorn, die Koalition mit den Haredim kommt trotzdem in einigen Läufen zustande. Das sehe ich mir mit den Rotationen (Schritt 5) an.

### a, Einzelmessungen am Standard S1

| Stand | 2020 | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- |
| v229 (S1) | 20,6 | 20,0 | 16,5 | 16,0 |
| v230 (S1 ohne 218, rote Linie) | 20,1 | 19,5 | 16,5 | 15,2 |
| v231 (S1 ohne 213, Listen im Wählermodell) | 18,8 | 21,0 | 18,2 | 16,0 |
| v232 (S1 ohne 206, 207 und 208) | 25,0 | 23,5 | 21,0 | 23,5 |
| v233 (S1 ohne 206, Führung der Lager) | 21,0 | 21,5 | 15,5 | 13,0 |

| v234 (S1 ohne 208, Schätzung mit dem heutigen Feld) | 22,0 | 20,0 | 17,0 | 19,6 |
| v235 (S1 ohne 207, Lager in der Regierungsbildung) | 23,0 | 23,0 | 23,5 | 22,5 |

Ursache gefunden, 207. Ohne 207 hat der Likud 2022 und 2026 6 bis 7 Sitze mehr. Mechanismus (Rohdaten, Feld bruch). Tritt eine Partei in eine Regierung ein, in der die Mehrheit der Sitze der Partner nicht zu ihrem Lager gehört, bricht ihre Bindung in allen Milieus (Pragmatische 5 %, Prinzipientreue 25 %, Kompromisslose 50 %, dauerhaft, kern/milieus.py bruch_regierung). Seit 207 zählt dafür das politische Lager der Verhandlung. Je 36 Läufe bricht die Bindung des Likud so mit 207 61 mal (2019 15, 2023 14), ohne 207 3 mal. Auslöser sind zum Teil echte Regierungen über die Lager hinweg (Likud mit ZU und Kulanu 6 mal, mit Gantz und Yesh Atid 3 mal), zum Teil rein rechte Regierungen (etwa Likud, Kulanu, Shas, UTJ, Jüdisches Heim, Yachad, Tkuma, Otzma), in denen Partner beim Eintritt nach ihrer Position dem anderen Führenden zugerechnet werden, weil sie noch mit keinem der beiden regieren. 207 ist so gebaut, wie das Doc es sagt (der Ärger der Wähler beim Eintritt in eine Regierung des anderen Lagers ist dort ausdrücklich genannt). Deshalb Frage EC.

Frage EC, mein Vorschlag. Für den Bruch der Bindung zählt das Lager so, wie es die Wähler sehen (Verhältnis der Wählerschaften, wie vor 207). Bindung ist eine Sache der Wähler, und Wähler des Likud sehen Shas oder Kulanu nicht als anderes Lager, nur weil deren Positionen in einer Rechnung näher an einem anderen Führenden liegen. Die Verhandlung behält das politische Lager. Gebaut hinter KT_AN=bruch_waehlerlager, Messung folgt.

### c, Beliebtheit und Laune (v230, neue Aufzeichnung bis 2026)

Netanyahu sinkt im Landeswert von 56 (2015) auf 45 (2022), in jedem Milieu gleich (Abnutzung und Regierungsbilanz im Landeswert). Die Laune mit der Regierung bricht 2022 in allen Milieus ein (Peripherie 1,1 auf −9,5, Traditionelle −2,4 auf −10,4, Nationalreligiöse −3,5 auf −17,1). Ursache ist der Überfall der Hamas, den das Spiel meist 2021 und 2022 auslöst (2020 1, 2021 11, 2022 16 Läufe, 8 nie, echt Oktober 2023). In den 27 Läufen mit dem Überfall vor der Wahl 2022 hat der Likud 2022 im Mittel 13 Sitze, in den 9 übrigen 20. Echt fiel der Likud nach dem 7. Oktober 2023 in den Umfragen ähnlich stark, die Wirkung ist also plausibel, der Zeitpunkt ist zu früh. Der Rest des Verlusts bis 2021 geht an Kulanu (siehe b).

## Folgeauftrag 2 zu v25, Punkt 2, Polarisierung (230, im Standard)

Gebaut nach deiner Entscheidung (kern/beliebtheit.py, kern/modell.py BEL_OFF, doc_aenderungen 230). Einzeln gemessen v236 gegen S1 (v229).

| Prüfung | v229 (S1) | v236 (S1 und 230) | echt |
| --- | --- | --- | --- |
| Likud 2019a, 2019b | 29,0 und 27,5 | 31,0 und 30,0 | 35 und 32 |
| Likud 2020, 2021 | 20,6 und 20,0 | 25,0 und 25,0 | 36 und 30 |
| Likud 2022, 2026 | 16,5 und 16,0 | 19,0 und 21,0 | 32 und 27 |
| Netanyahu, Landeswert 2015 und 2022 | 56 und 45 (v230) | 57 und 54 | |
| nicht im Band | 11 | 8 | |
| Block der Startwahl | ok | ok, Startwahl bleibt geeicht | |
| Block ab 61, Wahl bis Mitte 2018 | 1 | 3 ok | höchstens 7 |
| Dauer | 1058 s | 1165 s | unter 1200 |

Netanyahu verliert seine Beliebtheit nicht mehr überall, der Likud gewinnt 2020 bis 2026 4 bis 5 Sitze. Bennett 2021 und 2022 ist in den Aufzeichnungen noch nicht getrennt erfasst (die Aufzeichnung je Milieu gilt dem Chef des Likud), Gegenprobe folgt.

## Schritt 5, warum es 2020 und 2021 so oft eine Option ohne Rotation gibt

Messung uebergabe/diag/bildung_optionen.py, Lauf 10, Bildung im Juli 2020 (Stand mit DU und 225). Sitze Likud 27, Partei Gantz mit Yesh Atid 26, Jüdisches Heim mit Tkuma, Yachad und Otzma 13, Shas 8, Kulanu 6, UTJ 6, Yisrael Beiteinu 5. Von 124 Optionen sagen in 11 alle ja, darunter eine rein rechte Mehrheit mit Kulanu, Shas, Yisrael Beiteinu und UTJ (65 Sitze). Gebildet wird Likud mit Gantz und der Rechten ohne Rotation, Gantz sagt mit Summe 29 ja.

Ursache. Nach dem Doc (Pokern) verlangt ein Partner die Rotation nur, wenn es ohne seine Partei keine Mehrheit gibt. Weil es fast immer eine rechte Mehrheit mit Kulanu oder Yisrael Beiteinu gibt, ist Gantz nicht unentbehrlich und pokert nicht. Echt fehlte 2020 die rechte Mehrheit (rechts mit Haredim 58, Kulanu im Likud aufgegangen, Yisrael Beiteinu außerhalb). Es ist also dieselbe Ursache wie beim fehlenden Patt, zu starkes Kulanu (Problemliste 2) und bisher zu viele Regierungen des Likud mit Yisrael Beiteinu und den Haredim. Kein Widerspruch zwischen Doc und Code gefunden. Die Rotation wird mit dem Patt wiederkommen, eine eigene Regel braucht es nicht.

## Frage EC gemessen (v237, Bindungsbruch nach dem Lager der Wähler, KT_AN=bruch_waehlerlager, sonst wie v236)

| Kennzahl | v236 (Standard) | v237 (EC) | echt |
| --- | --- | --- | --- |
| Likud 2019a, 2020, 2021, 2022, 2026 (Mitte) | 31, 25, 25, 19, 21 | 31, 26, 25, 25,5, 23 | 35, 36, 30, 32, 27 |
| Likud 2022 und 2026, 10 % der Läufe | 11,6 und 7,8 | 15,5 und 12,6 | |
| Bindungsbrüche je 36 Läufe, davon Likud | 2015, 413 | 325, 44 | |
| Wahlen 2015 bis 2026 (Mitte, Band) | 6, ok | 4, NEIN | 7 |
| Läufe mit 2 und mehr Wahlen 2019 bis 2022 | 9 | 8 | 5 Wahlen |
| frühe Wahl bis 2018 | 5 | 5 | 0 |
| Regierung ohne Likud | 5, ok | 2, NEIN | |
| Rotation | 6 | 4 | |
| nicht im Band | 8 | 9 | |
| Dauer | 1165 s | 1100 s | |

Ergebnis. EC hält den Likud nach 2019 deutlich stabiler, der untere Rand 2022 steigt von 11,6 auf 15,5 Sitze. Dafür werden die Regierungen zu stabil, weniger Wahlen, kaum noch Regierungen ohne Likud, zwei feste Kennzahlen kippen auf NEIN. EC bleibt aus. Frage EC bleibt offen, Vorschlag im Abschnitt Fragen am Ende.

## Schritt 2, DZ (226, Verdruss im Wert einer gemeinsamen Liste, im Standard)

Kein neuer Doc-Text nötig. Das Doc verlangt es schon (Summe eines Bündnisses, Zeile Sitze, „zuzüglich der Wirkung auf den Verdruss“), der Code rechnete ohne. Eintrag doc_aenderungen 226. Einzeln gemessen v238 gegen v236 (beide Themenanteil 0,20, ohne 227).

| Prüfung | v236 | v238 (226) | echt |
| --- | --- | --- | --- |
| Angebote Hadash mit mindestens zwei arabischen Parteien, davon zustande | 71, 14 | 75, 33 | |
| Nein von Hadash bei solchen Angeboten | 32 | 25 | |
| Vereinte Liste nach dem Zerfall wieder ganz zusammen (Läufe) | 5 | 1 | September 2019 und 2020 |
| Arabische Listen je Wahl ab 2019 | 2,13 | 2,02 | 2019a 2, 2019b und 2020 1, 2021 2, 2022 3 |
| Ra'am tritt 2020 bis 2022 ohne Hadash an (Läufe) | 8 | 8 | 2021 |
| Ra'am ab 2019 einmal allein (Läufe) | 14 | 5 | 2021 und 2022 |
| Ra'am bei der Wahl 2026 ohne Sitz | 14 | 5 | 2022 mit 5 Sitzen |
| Arabische Sitze 2020, 2021, 2022 (Mitte) | 12, 13, 14 | 12, 13, 14 | 15, 10, 10 |
| Likud 2020, 2021, 2022, 2026 | 25, 25, 19, 21 | 24, 24, 16,4, 16,5 | 36, 30, 32, 27 |
| Rotation, Regierung ohne Likud | 6, 5 | 9, 6 | |
| nicht im Band | 8 | 8 | |
| Dauer | 1165 s | 1046 s | |

Gegenproben. Gemeinsame Listen mit Hadash kommen mehr als doppelt so oft zustande, Ra'am 2026 ohne Sitz wird seltener (14 auf 5), ein Ra'am ohne Hadash 2021 bleibt möglich (8 Läufe). Verfehlt ist die volle Wiedervereinigung der vier Parteien, sie wird seltener (5 auf 1), weil jetzt meist eine Liste aus drei Parteien bestehen bleibt und Ra'am dann selten allein ist. Die arabischen Sitze ändern sich nicht. Der Likud 2022 und 2026 sinkt, das liegt nicht an den arabischen Listen (der Block rechts 2022 53 auf 52,5), ich sehe es als Streuung zwischen zwei Messungen mit 36 Läufen und prüfe es in der Gesamtmessung. 226 bleibt nach deiner Entscheidung im Standard.

## Folgeauftrag 2 zu v25, Punkt 2, Gegenproben aus der neuen Aufzeichnung (v238, uebergabe/diag/beliebtheit_mp.py, Versatz je Milieu gegen den Landeswert)

| Netanyahu | Zentrum | Peripherie | Traditionelle | Nationalreligiöse | Ultraorthodoxe | Russischsprachige | Arabische Bürger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2016 | −1,3 | +0,6 | −0,3 | +0,8 | −0,4 | +1,3 | −1,9 |
| 2019 | −4,9 | +0,6 | −0,4 | +1,0 | −1,1 | +1,1 | −5,6 |
| 2022 | −9,1 | −0,1 | −2,6 | −0,5 | −3,3 | +0,8 | −10,8 |
| 2026 | −13,8 | −2,2 | −5,2 | −3,5 | −6,5 | −2,4 | −16,1 |

Netanyahu wird im Zentrum und bei den arabischen Bürgern unbeliebt, in Peripherie, Nationalreligiösen und Russischsprachigen hält er sich bis 2021, Gegenprobe erfüllt. Bei den Traditionellen liegt er leicht im Minus, weil deren Laune mit der Regierung meist unter 0 liegt (Teuerung, Wohnen). Ab 2022 sinkt er auch bei den eigenen Leuten, das ist der Überfall der Hamas, der im Spiel zu früh kommt (Problemliste). Bennett regiert nur in 2 von 36 Läufen, bei den Nationalreligiösen fällt sein Versatz von −0,9 auf −2,8, die Richtung stimmt, die Zahl ist zu klein für ein Urteil.

## Schritt 3, DY (229, Themenanteil 0,10, im Standard), einzeln ohne DX (v239 gegen v236)

| Prüfung | v236 (0,20) | v239 (0,10) | Anspruch |
| --- | --- | --- | --- |
| Zehut im Land, erste Wahl nach 2015 | 1,89 % | 1,09 % | echt 2019 2,7 % (April), danach Verzicht |
| Zehut bei den Russischsprachigen | 8,35 % | 4,5 % | höchstens etwa 5 % |
| Zehut in der Säkularen Peripherie | 10,2 % | 5,5 % | höchstens etwa 5 % |
| Likud bei den Russischsprachigen | 20,1 % | 21,2 % | echt 26,7 % |
| Likud 2020, 2021, 2022, 2026 (Mitte) | 25, 25, 19, 21 | 23, 25, 19,5, 17,5 | 36, 30, 32, 27 |
| Likud 2026, 10 % der Läufe | 7,8 | 3,8 | nichts Absurdes |
| Rotation, Regierung ohne Likud | 6, 5 | 2 NEIN, 9 | |
| nicht im Band | 8 | 9 | |
| Dauer | 1165 s | 1129 s | |

Ergebnis. Der Anspruch bei Zehut ist bei den Russischsprachigen erfüllt, in der Peripherie knapp (5,5). Die übrigen Unterschiede liegen in der Streuung zwischen zwei Messungen, die Zehut selbst nicht erklärt (Zehut verliert 0,8 Punkte im Land, der Block rechts bleibt gleich). Auffällig ist der untere Rand des Likud 2026, in 4 von 36 Läufen unter 5 Sitzen. Das ist schon in v236 so (10 % bei 7,8) und steht als „nichts Absurdes“ in der Problemliste.

## Folgeauftrag 2 zu v25, Punkt 3, Themenhoheit (Frage ED, KT_AN=themenhoheit, v240 gegen v236)

| Prüfung | v236 | v240 (ED) | Anspruch |
| --- | --- | --- | --- |
| Likud 2019a, 2019b | 31, 30 | 33, 32,5 | 35, 32 |
| Likud 2020, 2021 | 25, 25 | 22,5, 23 | 36, 30 |
| Likud 2022, 2026 | 19, 21 | 19, 20,5 | 32, 27 |
| Likud 2022, 10 % und 90 % der Läufe | 11,6 und 34 | 7 und 36 | |
| Block rechts 2019a, 2022 | 57,5, 53 | 59, 55,5 | 56, 64 |
| Startwahl 2015 | ok | gleich (Bedrohung 0 am Start) | unverändert |
| Block ab 61, Wahl bis Mitte 2018 | 3 | 3 ok | höchstens 7 |
| Mittepartei über 30 | 1 | 1 | ab 4 möglich |
| nicht im Band | 8 | 8 | |
| Dauer | 1165 s | 1057 s | |

Gegenprobe „kein Gewinn des Likud ohne Bedrohung“ lässt sich über die Läufe nicht sauber prüfen. Die Sicherheitslage liegt 2019 in fast allen Läufen über dem Stand 2015 (Mitte 46 gegen 33,7), der Bonus wirkt also überall ein wenig. Läufe mit hoher Lage am Wahltag sind meist die nach dem Überfall der Hamas, in denen die Regierung ohnehin verliert. Am Start wirkt ED nicht, die Startwahl bleibt gleich.

Ergebnis. ED hebt den Likud 2019 um 2 bis 2,5 Sitze, 2020 und 2021 liegt er 2 bis 2,5 Sitze tiefer, 2022 und 2026 gleich, die Streuung wird größer. Das liegt im Bereich der Streuung zwischen zwei Messungen. Blue-White über 30 wird nicht häufiger. Vorschlag, ED nicht übernehmen, der Gewinn ist zu klein für eine neue Regel im Doc. Schalter bleibt aus.

## Schritt 3, DX a (227, Kandidat im eigenen Milieu +2, eingeschaltet, Frage), Eichung und Messung (v241 gegen v236)

Neue Eichung des Wahltags mit 227 in drei Runden (uebergabe/daten/eich/eich_wahltag_fuer_227_v1.json), die Startwahl verschiebt sich kaum (Likud vor der ersten Runde 23,91 gegen echt 23,76 %), danach wie geeicht.

| Prüfung | v236 | v241 (227) | echt |
| --- | --- | --- | --- |
| Partei Gantz 2019a, 2020 (Mitte, allein und auf Listen) | 14,5, 14,5 | 20,5, 16,5 | Blau-Weiß 35, 33 |
| Likud 2019a, 2020, 2021, 2022, 2026 | 31, 25, 25, 19, 21 | 30,5, 21, 20, 20, 19,3 | 35, 36, 30, 32, 27 |
| Kulanu 2019a, 2020 | 8, 12 | 7,5, 12,5 | 4, im Likud |
| Block rechts 2020 | 55 ok | 53 NEIN | 58 |
| Block ab 61, Wahl bis Mitte 2018 | 3 | 4 ok | höchstens 7 |
| Mittepartei über 30 | 1 | 1 | ab 4 |
| nicht im Band | 8 | 9 | |
| Dauer | 1165 s | 1010 s | |

Ergebnis. 227 stärkt Kandidaten mit großem Heimatmilieu, vor allem Gantz (Säkulares Zentrum), um 2 bis 6 Sitze. Der Likud verliert 2020 und 2021 weitere 4 bis 5 Sitze, 2022 gleich. Die Richtung bei Gantz stimmt, beim Likud verschärft es Problem 6. Die Regel ist eine Behebung eines Versehens (das Doc lässt das Feld leer, der Code las 0). Vorschlag, 227 bleibt im Standard, weil sonst ein Kandidat zu Hause nicht besser dasteht als in einem fremden Milieu mit Verhältnis 0. Das Problem des Likud muss an seiner eigenen Ursache gelöst werden (Bindungsbruch, Frage EC, und der Absturz in einzelnen Läufen, siehe unten).

## Neu gefunden, Absturz des Likud in einzelnen Läufen (nichts Absurdes)

Neue Aufzeichnung umfrage_likud_kulanu_hj (Umfrage je Halbjahr 2019 bis 2026, Listen mit Likud und mit Kulanu), ausgewertet an v241.

| Befund | Zahl |
| --- | --- |
| Läufe, in denen der Likud in einem Halbjahr unter 10 Sitzen steht | 15 von 36 |
| davon im Halbjahr nach dem Überfall der Hamas | 11 |
| Likud vor dem Überfall, Halbjahr danach, 1,5 Jahre danach (Mitte, 22 Läufe) | 20, 14,2, 23,2 |
| echt (Umfragen vor dem 7. Oktober, Winter 2023/24, Ende 2024) | 32, 17 bis 18, 24 |
| Likud schließt sich einer anderen Partei an (v239) | 5 Läufe, meist Kulanu |
| Netanyahu verlässt den Likud im Streit um die Richtung (v241) | 4 Läufe, immer nach dem Sturz als Chef und bei tiefer Umfrage |

Ursache. Der Einbruch nach dem Überfall ist mit −30 % eher kleiner als echt (−45 %), die Erholung danach stimmt. Absurd wird es, weil der Likud schon vorher zu tief steht (Mitte 20 statt 32). Von dort führt der Einbruch unter 10 Sitze, an die Hürde, und dann greifen Regeln, die für kleine Parteien gemacht sind (Anschluss bei Gefahr an der Hürde nach Befund 115, Abgang mit Probeumfrage). Keine eigene Regel nötig, die Ursache ist Problem 6 (Likud nach 2019). Der Überfall kommt außerdem zu früh (2021 und 2022 statt 2023), die Probe für das Aufrüsten der Hamas läuft.

## Schritt 3, DX b (Frage EA, „Einer von uns“ 0,4 statt 0), eigene Eichung und Messung (v242 gegen v236, ohne 227)

| Prüfung | v236 (zeta 0) | v242 (zeta 0,4) | Anspruch |
| --- | --- | --- | --- |
| Zehut im Land, bei den Russischsprachigen, in der Peripherie | 1,89, 8,35, 10,2 % | 1,94, 8,35, 9,9 % | Gegenprobe Feiglin |
| Likud 2020, 2021, 2022, 2026 | 25, 25, 19, 21 | 23, 24,5, 21, 16,5 | 36, 30, 32, 27 |
| Block rechts 2020 | 55 | 51,5 | 58 |
| Mittepartei über 30 | 1 | 2 | ab 4 |
| nicht im Band | 8 | 10 | |
| Dauer | 1165 s | 1066 s | |

Gegenprobe Feiglin. Zehut gewinnt mit 0,4 nichts, weil Feiglin nach seiner Lage in den Spannen der Milieus fast nirgends als einer von ihnen zählt (die Regel wirkt nur in der Mitte der Spannen). Sonst mehr Streuung, zwei Kennzahlen mehr außerhalb des Bands. Vorschlag, 0 bleibt, das Doc bekommt den Wert der Eichung (Zeile Kandidatenorientierung, „Einer von uns“ +0,4 ersetzen durch „Einer von uns“ 0, die Regel bleibt für später stehen, geeicht wirkt sie nicht). Eichung abgelegt unter uebergabe/daten/eich/eich_wahltag_fuer_zeta04_v1.json.

## Schritt 7, erste Gesamtmessung (v243, alles zusammen mit 227) und Folge

v243 hat alles aus diesem Auftrag zusammen, mit 227 und seiner Eichung. Die Prüfung des Blocks der Startwahl kippt auf NEIN (63 in 3 statt 2 Läufen, 90 % der Läufe bei 63, Anspruch 60 bis 62). Ursache ist ein einziger Lauf (25), in dem mit 227 ein Sitz von der Union zu Shas wandert (Restsitz). Dasselbe schon in v241 (227 allein). Feste Prüfungen werden nicht gelockert, deshalb ist 227 jetzt aus (KT_AN=rel_eigen) und die Eichung wieder die von 214 und 215, wie bei 223. Frage, siehe unten. Neue Gesamtmessung ohne 227 läuft (v246), danach die festen Tests und EB und EC am neuen Standard.

## Schritt 7, zweite Gesamtmessung (v246, ohne 227, mit 231)

Feste Tests am Stand v246 alle 12 grün (uebergabe/daten/feste_v246). Im Verlaufstest kippt jetzt die Prüfung der Startwahl (Wahlabsicht eine Woche nach der Wahl, Mittel rechts 48,94, Anspruch mindestens 49, vorher 49,03). Ursache ist ein Lauf (5), der mit dem langsameren Aufbau der Hamas in der Woche nach der Wahl anders weiterläuft (Likud 26 auf 22), die Startwahl selbst ist gleich. Die Prüfung hat damit einen Rand von 0,03 und kippt bei fast jeder Änderung, die schon in den ersten Wochen wirkt. Nach der Regel bleibt 231 aus (Frage). Dritte Gesamtmessung ohne 227 und 231 läuft (v247), danach feste Tests, EB und EC am Endstand.

## Schritt 7, Endstand (v247, Standard 224, 225, 226, 229, 230, Eichung 214/215)

| Prüfung | v222 (Ausgang) | v247 (Endstand) | Anspruch |
| --- | --- | --- | --- |
| Startwahl (Block, Wahlabsicht) | ok | ok, gleich | ok |
| Block ab 61, Wahl bis Mitte 2018 | 8 von 29 NEIN | 3 von 29 ok | höchstens 7 |
| Rotation | 23 | 5 ok | |
| Regierung ohne Likud | 13 | 6 ok | |
| Läufe mit 2 und mehr Wahlen 2019 bis 2022 | 19 | 6 NEIN | 5 Wahlen |
| Wahlen 2015 bis 2026 (Mitte) | | 4,5 NEIN | 7 |
| Mittepartei über 30 | 0 NEIN | 0 NEIN | ab 4 |
| Likud 2019a, 2020, 2021, 2022, 2026 | | 31, 24, 24, 17, 14 | 35, 36, 30, 32, 27 |
| Likud in einem Halbjahr unter 10 Sitzen | | 17 von 36 | nichts Absurdes |
| Likud schließt sich einer anderen Partei an | | 5 von 36 | nichts Absurdes |
| Zehut im Land, bei den Russischsprachigen, in der Peripherie | 1,89, 8,35, 10,2 % (Themenanteil 0,20, v236) | 1,06, 4,45, 5,4 % | höchstens etwa 5 % |
| Arabische Listen je Wahl ab 2019, Ra'am 2026 ohne Sitz | | 2,02, 5 von 21 | |
| Überfall der Hamas 2021 und 2022 | | 23 von 25 | echt Oktober 2023 |
| nicht im Band | 9 | 8 | |
| Dauer | 1268 s | 1047 s ok | unter 1200 |

Feste Tests am Endstand siehe unten. Die Messungen zwischen zwei Ständen streuen beim Likud um 2 bis 4 Sitze, Prüfungen am Rand kippen schon bei einer Änderung in einem einzigen Lauf (227 und 231). Das bleibt bei 36 Läufen so.

Feste Tests am Endstand v247 alle 12 grün (uebergabe/daten/feste_v247).

## Frage EB gemessen (v244, KT_AN=verhasst_milieu, gegen den Endstand v247)

Bis 2025 in allen 36 Läufen gleich wie v247, erst 2026 kleine Unterschiede (Likud 14 auf 13,5, Regierung ohne Likud 6 auf 5). Der Auslöser (ein Zielmilieu des Chefs sieht ein Zielmilieu des Partners mit −2) kommt in den Regierungen der Läufe kaum vor. Eine Regierung mit Ra'am, das Vorbild der Frage, entsteht in keinem Lauf mit Bennett an der Spitze. Vorschlag, EB trotzdem übernehmen, weil es denselben Grundsatz wie 230 durchzieht und nichts verschlechtert, Schalter bleibt bis zur Entscheidung aus. Dauer 1161 s.

## Frage EC am Endstand gemessen (v245, KT_AN=bruch_waehlerlager, gegen v247)

| Prüfung | v247 (Endstand) | v245 (EC) | Anspruch |
| --- | --- | --- | --- |
| Likud 2020, 2021, 2022, 2026 (Mitte) | 24, 24, 17, 14 | 26, 27, 26,5, 23,2 | 36, 30, 32, 27 |
| Likud 2022 und 2026, 10 % der Läufe | 10,8 und 5,8 | 13,5 und 11,9 | nichts Absurdes |
| Likud 2020 und 2022 im Band | NEIN, NEIN | ok, ok | |
| Likud in einem Halbjahr unter 10 Sitzen | 17 | 6 | |
| Likud schließt sich einer anderen Partei an | 5 | 1 | 0 |
| Regierung ohne Likud | 6 ok | 3 NEIN | ab 4 |
| Wahlen 2015 bis 2026 (Mitte) | 4,5 NEIN | 4 NEIN | 7 |
| Rotation | 5 | 6 | |
| Startwahl, Block ab 61 und frühe Wahl | ok | ok | |
| nicht im Band | 8 | 8 | |
| Dauer | 1047 s | 1079 s | |

Ergebnis. EC behebt den größten Teil von Problem 6, der Likud liegt 2020 bis 2026 in jedem Jahr im Band und stürzt viel seltener ab. Dafür regiert er zu oft, eine Regierung ohne Likud gibt es nur in 3 Läufen (echt 2021 Bennett und Lapid). Das ist der Preis eines stärkeren Likud und liegt an Problem 2 und 3 (Kulanu und die immer vorhandene rechte Mehrheit), nicht an EC selbst.

## Vorschlagspaket EC und 231 zusammen (v248, KT_AN=bruch_waehlerlager KT_HAMAS_A=0.05, gegen v247)

| Prüfung | v247 (Endstand) | v248 (EC und 231) | Anspruch |
| --- | --- | --- | --- |
| Likud 2020, 2021, 2022, 2026 | 24, 24, 17, 14 | 25, 26, 26,5, 23,5 | 36, 30, 32, 27 |
| Likud in einem Halbjahr unter 10, Anschluss an andere Partei | 17, 5 | 5, 2 | 0 |
| Überfall der Hamas, Jahre | 2021 10, 2022 13 | 2023 10, 2024 8, 2022 4 | Oktober 2023 |
| Wahlabsicht der Startwahl, Mittel rechts | 49,03 ok | 49,53 ok | ab 49 |
| Block der Startwahl | ok | ok | |
| Regierung ohne Likud | 6 | 4 ok | ab 4 |
| Rotation | 5 | 3 NEIN | ab 4 |
| Mittepartei über 30 | 0 | 2 | ab 4 |
| nicht im Band | 8 (Likud 2020 und 2022 darunter) | 11 (Likud 2020, Haredim 2019a, 2019b, 2022, arabisch 2020 neu) | |
| Dauer | 1047 s | 1019 s | |

Mit EC zusammen hält 231 die Prüfung der Startwahl (49,53), allein kippte sie (48,94). Das zeigt, wie stark diese Prüfung an einem einzigen Lauf hängt. Der Überfall kommt mit 231 meist 2023 und 2024. Die Haredim liegen in v248 öfter unter dem Band (13 statt 16), das ist Streuung zwischen Messungen, sie wirken auf keine der beiden Regeln.

## Fragen an dich (Stand Ende des Zugs)

| Nr | Worum es im Spiel geht | Gemessen | Mein Vorschlag |
| --- | --- | --- | --- |
| EC | Wann verlieren Wähler die Bindung an ihre Partei, weil sie mit dem anderen Lager regiert? Heute zählt das Lager der Verhandlung, dann gelten etwa Shas oder Kulanu für den Likud manchmal als anderes Lager, und die Bindung bricht auch in rein rechten Regierungen | v245, Likud 2020 bis 2026 im Band, Abstürze 17 auf 6, Regierung ohne Likud 6 auf 3 | ja, für den Bruch der Bindung zählt das Lager, wie die Wähler es sehen. Die Verhandlung behält ihr Lager |
| 231 | Wie schnell rüstet die Hamas auf? Heute erreicht sie ihre Stärke für den großen Überfall 2019, der Überfall kommt 2021 oder 2022 | v246 und v248, mit 0,05 meist 2023 und 2024. Allein kippt die Prüfung der Startwahl um einen Lauf, mit EC zusammen nicht | ja, 0,05, zusammen mit EC |
| Rand | Die Prüfung der Wahlabsicht der Startwahl (Mittel rechts ab 49) liegt bei 49,03 und kippt, wenn ein einziger Lauf eine Woche nach der Wahl anders weiterläuft. Ebenso der Block der Startwahl (ein Restsitz in einem Lauf) | v241, v243, v246, v248 | Prüfung bleibt, wie sie ist. Ich schlage vor, sie am Tag der Wahl zu messen statt eine Woche danach, wie den Block. Nur mit deiner Entscheidung, weil es eine feste Prüfung ist |
| 227 | Ein Kandidat bekommt in seinem eigenen Milieu den Aufschlag wie für ein befreundetes Milieu (+2). Heute zählt das eigene Milieu 0, weil das Feld in der Tabelle leer ist | v241, Gantz 2019 +6, Likud 2020 und 2021 −4, kippt den Block der Startwahl um einen Restsitz | ja, mit eigener Eichung, wenn du die Prüfung am Rand entscheidest |
| EA | „Einer von uns“ gibt einem Kandidaten im passenden Milieu Rückenwind. Das Doc sagt +0,4, die Eichung hat 0 | v242, Feiglin gewinnt nichts, zwei Kennzahlen mehr außerhalb | 0 bleibt, das Doc bekommt 0 |
| EB | Wer mit einer verhassten Partei regiert, verliert 10 Punkte Ansehen. Heute überall, mit EB nur in den Milieus, die den Partner hassen | v244, fast ohne Wirkung, der Fall kommt selten vor | ja, gleicher Grundsatz wie die Polarisierung |
| ED | Bei Bedrohung zählt mehr, wer regiert (Themenhoheit bei Sicherheit) | v240, Wirkung kleiner als die Streuung | nein |

Wenn du EC und 231 annimmst, ist der nächste Schritt eine Messung des Pakets mit EB und dann die Probleme 2 und 3 (Kulanu und die immer vorhandene rechte Mehrheit), die nach EC die Regierungen ohne Likud zu selten machen.
