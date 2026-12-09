# Bericht v26 (9. Dezember 2026, Folgeauftrag zu Bericht v25, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v222 (Bericht v25), Stand d8cf42f |
| Reihenfolge des Auftrags | 1 DU und DS einzeln, dann zusammen, 2 DZ, 3 DY und DX a und b, 4 Spanne der Peripherie, 5 Rotationen 2020 und 2021, 6 Dauer, 7 alles zusammen und Problemliste |
| Nächste Nummer | doc_aenderungen 225 (Gegnerschaft), Fragen ab EA |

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
