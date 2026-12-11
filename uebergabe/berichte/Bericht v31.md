# Bericht v31 (11. Dezember 2026, Folgeauftrag zu Bericht v30, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v296 (239 bis 245), Stand 9ae6003 |
| Schritt 1 | Entscheidungen 1 bis 10 eingebaut (246, 247), Standard v301, feste Tests 12 grün |
| Parallel | ein zweiter Agent legt die Prüfung Doc gegen Code ab, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 251, Fragen ab EW |
| Standard | v307 (246 bis 250, 248 A), Dauer 1085 s, feste Tests 12 grün, 6 Werte außerhalb des Bands |

## Schritt 1, Entscheidungen 1 bis 10

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| 1 EJ | Schwelle 60 | kern/politiker.py GRUEND_BEK 60 |
| 2 ES b | wer sein Ressort behält, ist nicht übergangen | kern/politiker.py (aemter), Schalter KT_AUS=platz_fortf |
| 3 | EJ und ES b zusammen | beide im Standard |
| 4 EM | Levy-Abekasis Bekanntheit 65 | daten/politiker_2015.json und daten/personen2015.json. Regelfrage zu Überzeugten in der Problemliste (42) |
| 5 EN | Marzel und Gopstein Überzeugte | daten/personen2015.json führte beide noch als Volkstribune (vom Verhandlungstest und vom Wählermodell gelesen), angeglichen. Doc-Text in 246 |
| 6 EO | Rettung bleibt | Doc-Text in 246 |
| 7 EP | 0,5 mit Begründung ins Doc | Doc-Text in 246 |
| 8 | 68 bleibt, DT aus | unverändert |
| 9 EQ | Startdaten geprüft | Die Startdaten kennen die gemeinsame Fraktion (Fraktion JH mit Jüdischem Heim und Tkuma, Listen 2013 in kern/listen.py). Mit 62 bleibt test_listen_2015 rot (heute nachgeprüft). 69 bleibt, 62 im Doc als überholt mit Begründung (246) |
| 10 ER | Ereignis Listen kommunal an der echten Frist | 34 Tage vor der Wahl (Listen für den 31. Oktober 2023 am 27. und 28. September, Wikipedia, 2024 Israeli municipal elections), 247, Schalter KT_AUS=listen_kommunal_frist |

Messung v301 (Standard mit 1 bis 10, gegen v296). Feste Tests 12 von 12 grün (uebergabe/daten/feste_v301).

| Größe | v296 | v301 | Ziel |
| --- | --- | --- | --- |
| Dauer | 1183 | 953 | unter 1200 |
| Werte außerhalb des Bands | 11 | 11 | |
| Block der Startwahl, Wahlen 2015 bis 2026 | ok, ok | ok, ok | fest |
| Rotation | 2 NEIN | 5 ok | Beobachtung |
| Regierung ohne Likud | 9 ok | 6 ok | |
| Mittepartei über 30 | 1 NEIN | 3 NEIN | |
| Likud 2019a, 2021, 2022, 2026 (10 % / Mitte) | 22 / 27, 19,5 / 26,5, 13 / 26,5, 6,3 / 21,7 | 19,9 / 29, 19,8 / 27,5, 12,6 / 26,5, 9,4 / 16,4 | 35, 30, 32, 27 |
| Gantz da (mit Lapid) | 36 (23) | 34 (22) | |
| Gründungen Regev, Danon, Sa'ar | 32, 26, 7 | 26, 0, 9 | |
| neue Parteien | 335 | 224 | |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 15) | 11 (8 bis 13) | 10 bis 13 |

Die Dauer fiel von 1183 auf 953 s. Ein Teil ist der Rechner (Rechenzeit je Lauf schwankt seit dem Neustart gestern um 10 %), ein Teil sind die 111 Parteien weniger, die das Wählermodell und die Verhandlungen rechnen müssen. Gantz fehlt in 2 Läufen, das prüfe ich in Schritt 2 (Gründer von außen sollen weiter gründen).

## Schritt B, Startwahl des Likud (249)

Seit welchem Standard. Die Zeile 2015 im Verlaufstest lag seit v159 bei Likud Mitte 28, mit 245 (v295) bei 27, davor (v50 bis v158) bei 28 bis 30. Ursache ist keine Änderung am Spiel, sondern die Messung. Für 2015 verglich der Test die Wahlabsicht eine Woche nach der Startwahl, neu gerechnet mit dem Bonus für das Amt im Zustand nach der Wahl. Mit 245 rechnet diese gedachte Wahlabsicht ohne die Störung durch die Kennzahlen, daher 27.

Die gezählte Startwahl (v296, 36 Läufe, aus der Chronik) liegt genau.

| Liste | echt | Mittel | Spanne |
| --- | --- | --- | --- |
| Likud | 30 | 30,1 | 27 bis 34 |
| Zionistische Union | 24 | 23,9 | 22 bis 26 |
| Vereinte Liste | 13 | 13,0 | 13 |
| Yesh Atid | 11 | 10,7 | 5 bis 12 |
| Kulanu | 10 | 9,7 | 8 bis 11 |
| Jüdisches Heim | 8 | 8,2 | 8 bis 9 |
| Shas | 7 | 7,1 | 7 bis 8 |
| Yisrael Beiteinu | 6 | 6,3 | 5 bis 7 |
| UTJ | 6 | 6,0 | 6 |
| Meretz | 5 | 4,8 | 4 bis 5 |

Block rechts 51,7 (echt 51). Behoben über 249, die Startwahl wird am gezählten Ergebnis gemessen wie April 2019, die gedachte Wahlabsicht steht daneben (wahlabsicht). v302 ist im Spiel in allen 36 Läufen gleich v301, die Zeile 2015 jetzt Likud 28 / 30 / 31,5 (10 % / Mitte / 90 %), alle vier Werte 2015 ok, 9 statt 11 Werte außerhalb des Bands. Der Likud 2019b und 2020 wird weiter als Wahlabsicht am echten Wahltag gemessen (im Spiel fällt dort meist keine Wahl), daran ändert 249 nichts (2019b Mitte 26,5, 2020 26,5).

## 250, gedachte Rechnungen und die Ausgaben zur Fehlersuche

Beim Zerlegen von Regev lief ein Lauf mit Ausgabe zur Fehlersuche anders als ohne (Lauf 1, Katz Chef des Likud 2015 statt 2023). Ursache, die Ausgabe zog eine Probeumfrage, deren Messfehler aus dem Zufall des Spiels kommt. Die Ausgaben laufen jetzt ohne Wirkung (Zufall, Probeumfragen und Modell danach zurückgesetzt), Lauf 1 bis 2018 mit und ohne Ausgabe gleich. Dabei gefunden, die Probeumfrage und die Wahlabsicht ohne Bonus setzten M.R zurück, die Teilung ähnlicher Parteien nicht (wie 243, 245). Berichtigt (250), gemessen v304 ohne Wirkung (36 von 36 Läufen gleich v302).

## Schritt 2, A, Gründungen mit abnehmendem Ertrag und Aufstiegsaussicht (248, Standard v307)

Bau (Formen S, Begründung in doc_aenderungen 248).
a. Spitze mal min(1, erwartete Ämter), erwartete Ämter wie bei der Aussicht als Chef (erwartete Sitze aus der Probeumfrage an 61 mal 10 mal Chance zu regieren). Voll ab einem erwarteten Ressort, also für jede Partei, die realistisch mitregiert.
b. Wert der jetzigen Partei. Amt abgestuft, erwartete Ämter durch (Rang plus 1). Chance, Chef zu werden, 1 durch (1 plus Zahl der Mitglieder mit höherem Politikerwert) mal (Abgang des Chefs nach Alter plus Rest mal Sieg in einer Wahl des Vorsitzes nach dem erwarteten Anteil der Mitglieder), eine verlorene Wahl gegen diesen Chef viertelt sie. Mal der Spitze dieser Partei nach a.
c. Gleich für Gründung (gegen bestes Angebot und jetzige Partei), Wechsel (nur zu einer Partei, die mehr wert ist als die jetzige mit Aufstiegsaussicht) und Abspaltung im Streit um die Richtung (Spitze und Aussicht der neuen Partei gegen die jetzige). Der Austritt ohne Alternative ab dem Groll bleibt (AX).

Messungen (je 36 Läufe, gegen v304, Spiel gleich v301 mit 249 und 250).

| Größe | v304 | v305 a, b | v306 a, b, c beim Wechsel | v307 a, b, c ganz (Standard) |
| --- | --- | --- | --- | --- |
| Dauer | 1028 | 1028 | 1065 | 1085 |
| Werte außerhalb des Bands | 9 | 11 | 8 | 6 |
| Rotation, Regierung ohne Likud | 5, 6 | 7, 5 | 6, 4 | 6, 3 NEIN |
| Mittepartei über 30 | 3 NEIN | 0 NEIN | 0 NEIN | 0 NEIN |
| Likud 2019a, 2022, 2026 (10 % / Mitte) | 19,9 / 29, 12,6 / 26,5, 9,4 / 16,4 | 21,5 / 28, 14 / 24,5, 3 / 21 | 20,3 / 28, 13,5 / 25,5, 3,5 / 16,8 | 20,5 / 27,5, 14,3 / 25, 3,5 / 18 |
| Listen mit Sitzen je Wahl | 11 (8 bis 13) | 11 (8 bis 14) | 11 (8 bis 13) | 11 (8 bis 14) |
| neue Parteien | 224 | 231 | 232 | 225 |

Gegenproben als Fälle (erster Wechsel je Lauf, 36 Läufe).

| Person | echt | v304 | v307 | Weg im Spiel |
| --- | --- | --- | --- | --- |
| Regev | blieb, 2015 Kulturministerin | bleibt 3, eigene Partei 23, Kulanu 5, neue Partei 5 | bleibt 10, eigene Partei 18, Kulanu 5, neue Partei 3 | Spur Lauf 1, als Flügelführerin im Streit um die Richtung blockiert, Groll gegen den Likud steigt je Prüfung um 8 bis 15 (Groll aus Blockade), ab 80 Austritt ohne Alternative (Kränkung, AX), 2019 Gründung. Ohne Ministerium, der Likud hat 3 der 10 Ressorts |
| Danon | blieb, Herbst 2015 UN-Botschafter | bleibt 5, neue Partei 19, Kulanu 11 | bleibt 5, neue Partei 27, Kulanu 3 | gründet nicht mehr (Bekanntheit 55 unter 60). Startgroll 30 gegen Netanyahu (Entlassung 2014) plus Groll aus Entscheidungen, ab 70 Austritt ohne Alternative, danach Beitritt zu neuen Parteien. Mit c wechselt er nicht mehr früh zu Kulanu (2015 in 5 statt 0 Läufen) |
| Sa'ar | Vorwahl Dezember 2019 verloren, Dezember 2020 Neue Hoffnung | bleibt 15 | bleibt 17, Kulanu 8, eigene Partei 4 | Die Vorwahl löst nicht aus. Herausforderungen durch Sa'ar in 8 Läufen, gegen Netanyahu nur 1 (2024). Zerlegt, der Egoist fordert nur heraus, wenn seine Bekanntheit mindestens 80 % der des Chefs ist (75 gegen 0,8 mal 99 = 79,2), und tritt nur an, wenn er mindestens 40 % der Mitglieder erwartet (205). Echt bekam er 27,5 % |
| Netanyahu | blieb | geht 3 | geht 6 | Als Chef im Streit um die Richtung, wenn der Likud unter die Grenze für den Chef fällt. Mit c seltener (v306 9, v307 6) |
| Gantz, Bennett | gründeten | Gantz 34, Bennett 34 | Gantz 35, Bennett 33 | Gründer von außen gründen weiter |
| Ya'alon | ging 2016 nach Verlust der Verteidigung | bleibt 33 | bleibt 33 | Austritt aus Kränkung löst fast nie aus |

Neue Parteien. Von den gegründeten Parteien mit Sitzen an ihrer ersten Wahl haben an der zweiten 71 von 76 keine Sitze mehr, bei den Abspaltungen 45 von 50 (v307). Echt verschwindet etwa die Hälfte nach ein bis zwei Legislaturen. Problemliste 43.

Danon und Posten außerhalb des Kabinetts. Das Doc kennt keine Posten außerhalb des Kabinetts (gesucht nach Botschafter, Knessetsprecher, Ausschussvorsitz, Vize-Minister, nur als Beschreibung in den Startdaten). Lücke als Frage ET.

Sa'ar. Die Mechanik ist da, löst aber nicht aus (Schwelle der Bekanntheit für den Egoisten und 40 % Mindestaussicht). Frage EU.

## Schritt 4, C, arabische Wahlbeteiligung (Problemliste 7, 10, 41)

a. Zerlegung je Wahl, Spiel ohne Test (Standard v307, Läufe 0, 1, 2, 10, nur lesen, Skript /home/claude/werkzeug/arab_spur.py, Beteiligung der arabischen Bürger ohne Boykottierer, in Klammern mit ihnen).

| Wahl | Verdruss vorher | Bilanz (enttäuschte Hoffnung) | Zerfall und Vereinigung | Verdruss an der Wahl | Empörung | Boykott | Beteiligung | echt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 | 0 | 0 | 0 | 0 | 0 | 9,3 % | 64,6 (58,6) | 63,5 |
| erste Wahl danach (2019) | 0 | 28 bis 29 | Zerfall +28 | 54 bis 55 | 18 bis 46 | 8,7 bis 11,2 % | 51,3 bis 51,5 (45,6 bis 47,0) | 49,2 (April 2019) |
| Lauf 10, 2020 | 40 | 28 | 0 | 65 | 36 | 13,6 % | 48,8 (42,2) | 64,8 (2020) |
| Lauf 10, 2021 | 50 | 17 | 0 | 63 | 28 | 16 % | 49,1 (41,3) | 44,6 |
| Lauf 10, 2022 | 54 | 0 (unter 6 Monaten) | 0 | 52 | 54 | 17,7 % | 52,0 (42,8) | 53,2 |
| Lauf 2, 2020 | 47 | 0 (unter 6 Monaten) | 0 | 45 | 35 | 11,1 % | 54,5 (48,5) | 64,8 |
| Lauf 2, 2021 | 35 | 29 | 0 | 61 | 26 | 10,9 % | 49,8 (44,3) | 44,6 |

Warum sie kaum schwankt.
1. Die Vereinte Liste zerfällt an der ersten Wahl nach 2015 in 29 von 36 Läufen (Balad tritt allein an) und findet danach fast nie wieder zusammen (v307, an allen Wahlen ab 2019 vereint 8, getrennt 155). Die Vereinigung (minus 15 mal Anteil) greift deshalb fast nie. Echt kam die Liste im September 2019 und 2020 wieder zusammen, darauf folgten 59,2 und 64,8 %.
2. Die Bilanz trifft die arabischen Bürger an jeder Wahl, die mindestens 6 Monate nach der letzten liegt, voll (ihre Parteien haben keine Aussicht aufs Regieren, 18). Der Verdruss bleibt zwischen 45 und 65 und klingt mit der Halbwertszeit von zwei Jahren zwischen dicht folgenden Wahlen kaum ab. Deine Vermutung stimmt, aber nur zusammen mit 1.
3. Ab Verdruss 50 löscht der Verdruss die Empörung ganz (17). Die Empörung (17 bis 54) wirkt deshalb fast nie.
4. Der Boykott wächst mit dem Verdruss (5 % der Kompromisslosen je Jahr mal Verdruss durch 100), von 9 auf 18 %.

b. Doc gegen Code. Bilanz (mit der Aussicht aufs Regieren, 18), Zerfall, Vereinigung, Abbau, Wirkung (Empörung gedämpft, 17), Boykott und Boykottaufruf stimmen mit Doc und doc_aenderungen überein. Kein Widerspruch. Die Probe im Doc (September 2019 56,7, 2020 57,9) setzt die wiedervereinte Liste voraus, die im Spiel fehlt. Wo der Zerfall entschieden wird, ist das Ereignis Listen, dort rechnet Balad den Verdruss schon als Faktor auf die Stimmen (Zerfall mal 0,7, Vereinigung mal 1,15). Warum Balad trotzdem allein bleibt, zerlege ich als Nächstes (Problemliste 44). Ein neuer Mechanismus kommt nur hinter Schalter als Frage.

Gegenproben (v307, Mitte der Sitze der arabischen Listen). 2020 11 (echt 15), 2021 12 (10), 2022 13,5 (10), 2026 14 (19). Ra'am und die Spaltung 2021 bleiben möglich (getrennte Listen in 155 von 163 Wahlen ab 2019).

Nachtrag C. Zerlegung am Ereignis Listen (Lauf 10, erste Wahl nach 2015, Ausgabe KT_DBG_LISTE ohne Wirkung). Die alte Vereinte Liste wird zuerst angeboten. Kopf ist Balad (stärkste Partei der Liste nach der eigenen Umfrage dieses Laufs). Wert der alten Liste minus Wert der besten Teilliste je Partei: Hadash −31,7, Ra'am +21,0, Balad −2,2, Ta'al −36,3. Der Kopf sagt nein, Balad geht. Drei von vier Parteien rechnen eine Teilliste besser als die ganze Liste, das trägt der Platz auf der Liste nach Schlüssel und der Wert der Spitze in der Teilliste. Der Verdruss geht als Faktor auf die Stimmen ein (Zerfall 0,7), reicht aber nicht.

Wert im vorhandenen Mechanismus, gemessen. Vereinigung 30 statt 15 (KT_VEREINIGUNG=30, v308) ändert fast nichts (vereint an 10 statt 8 Wahlen, arabische Sitze 2020 Mitte 11 wie vorher, 8 statt 6 Werte außerhalb des Bands). Nicht übernommen, 15 bleibt.

Neuer Mechanismus hinter Schalter (Vorschlag EV, KT_AN=einheit). Eine gemeinsame Liste der vorletzten Wahl, die an der letzten zerfallen ist, wird zuerst wieder angeboten, mit dem Schlüssel von damals. Gebaut und an Lauf 10 geprüft. An der Wahl 2020 wird die Vereinte Liste wieder angeboten, Balad sagt wieder nein (Hadash −31, Ra'am +25, Balad −18, Ta'al −32). Ohne Wirkung, deshalb nicht in 36 Läufen gemessen. Die Ursache liegt in der Summe für die Liste (Teilliste besser als ganze Liste), nicht im Angebot. Frage EV.

## Vorschläge ET und EU hinter Schaltern, gemessen gegen v307

| Größe | v307 Standard | v309 EU (herausf_angeschlagen) | v310 ET (posten_extra) |
| --- | --- | --- | --- |
| Dauer | 1085 | 1121 | 1199 |
| Werte außerhalb des Bands | 6 | 7 | 9 |
| Rotation, Regierung ohne Likud | 6, 3 NEIN | 3 NEIN, 13 | 9, 4 |
| Likud 2019a, 2022, 2026 (10 % / Mitte) | 20,5 / 27,5, 14,3 / 25, 3,5 / 18 | 19,8 / 27, 9,8 / 26, 3,8 / 20,5 | 10,8 / 28, 12,4 / 25, 9,4 / 21,9 |
| Regev bleibt (eigene Partei) | 10 (18) | 6 (21) | 14 (19) |
| Danon bleibt (eigene Partei, neue Partei) | 5 (1, 27) | 3 (0, 30) | 26 (10, 0) |
| Sa'ar bleibt, Herausforderung gegen Netanyahu | 17, 1 | 21, 0 | 32 |

EU wirkt nicht. Spur Lauf 0 (Spiel ohne Test, nur lesen). Sa'ar sinkt ohne Posten von Bekanntheit 75 auf 62 (2019) und steigt bis 2022 auf 87. Der erwartete Anteil der Mitglieder gegen Netanyahu (aussicht, 205) liegt die ganze Zeit bei 0,0, auch als Netanyahu angeschlagen ist. Die Wahl des Vorsitzes gibt jede Gruppe sicher dem Chef, sobald sein Wert mehr als 10 Punkte über dem des Herausforderers liegt (zwei Würfe je −5 bis +5), Netanyahu hat dazu Rückhalt 80 und den Bonus des Ministerpräsidenten. Echt bekam Sa'ar 27,5 %. EU so nicht, die Ursache liegt im Modell der Wahl des Vorsitzes (Frage EU neu gefasst).

ET wirkt bei Danon. Mit einem Posten bleibt er in 26 statt 5 Läufen, in 10 gründet er später doch eine eigene Partei, weil der Posten seine Bekanntheit über 60 hebt (Grenze des Amts 80). Regev bleibt in 14 statt 10 Läufen. Dafür 9 statt 6 Werte außerhalb des Bands, der Likud fällt im April 2019 in den schwachen Läufen tiefer (10 % 10,8 statt 20,5), und die Dauer steigt auf 1199 s. Vorschlag ET mit Posten, aber ohne Wachstum der Bekanntheit über die Grenze eines Abgeordneten ohne Amt hinaus (Botschafter sind weit weg), und neu messen.


ET zweite Fassung (v311, Posten ohne Wachstum der Bekanntheit über die Grenze ohne Amt, KT_AN=posten_extra). Danon bleibt in 28 Läufen (eigene Partei 8, früher Austritt nur noch ab 2019), Regev bleibt in 13, Sa'ar in 33, Netanyahu in 31. Gantz mit Lapid in 27 Läufen, Liste 20,2 %. Dafür 11 statt 6 Werte außerhalb des Bands (Likud 2019b und 2021 rechts neu draußen, Haredim 2019b und 2022), Dauer 1101 s. Die Fälle werden echter, das Band schlechter. Entscheidung bei Pascal (ET).

## Fragen an Pascal

| Nr | Worum es im Spiel geht | Gemessen | Vorschlag |
| --- | --- | --- | --- |
| ET (Problemliste 45) | Posten außerhalb des Kabinetts. Danon wurde 2014 entlassen und im Herbst 2015 UN-Botschafter, im Spiel tritt er aus Kränkung aus (31 von 36 Läufen). Das Doc kennt nur die 10 Ressorts, keine Botschafter, keinen Knessetsprecher, keine Ausschussvorsitze | v307 | Gebaut (KT_AN=posten_extra) und gemessen (v310). Der Regierungschef vergibt bei der Bildung bis zu drei Posten (Knessetsprecher, Ausschussvorsitz, UN-Botschafter) an Politiker seiner Partei ohne Ressort, zuerst mit Groll gegen ihn, dann Übergangene. Danon bleibt in 26 statt 5 Läufen, Regev in 14 statt 10. Zweite Fassung ohne Wachstum der Bekanntheit (v311), Danon bleibt in 28, Regev in 13, Sa'ar in 33 Läufen, aber 11 statt 6 Werte außerhalb des Bands. Vorschlag ja, weil die Fälle echter werden, die Bandwerte gehören zur Baustelle Patt |
| EU (Problemliste 46) | Sa'ar fordert Netanyahu nicht heraus. Der Egoist fordert nur heraus, wenn er mindestens 80 % der Bekanntheit des Chefs hat (Sa'ar 75 gegen 79,2), und tritt nur an, wenn er mindestens 40 % der Mitglieder erwartet (205). Echt trat Sa'ar im Dezember 2019 mit 27,5 % an, nach zwei gescheiterten Regierungsbildungen und der Anklage | v307, 1 Herausforderung gegen Netanyahu in 36 Läufen | Gebaut (KT_AN=herausf_angeschlagen, v309), ohne Wirkung. Sa'ar erwartet gegen Netanyahu 0 % der Mitglieder, weil die Wahl des Vorsitzes jede Gruppe sicher dem Chef gibt, sobald dessen Wert mehr als 10 Punkte höher ist. Echt 27,5 %. Frage, ob die Würfe der Gruppen in der Wahl des Vorsitzes breiter werden sollen (etwa je −15 bis +15), damit ein klar Unterlegener 20 bis 30 % holt wie Sa'ar 2019 und Peretz 2017 |
| EV (Problemliste 44) | Die Vereinte Liste findet nach dem Zerfall nicht wieder zusammen, die Teilliste ist für drei von vier Parteien mehr wert als die ganze Liste. Echt kam sie im September 2019 und 2020 zusammen, weil die Wähler die Spaltung im April bestraft hatten (Beteiligung 49,2 %) | v308, Lauf 10 mit KT_AN=einheit | Die Bestrafung durch die Wähler als Lehre. Hat eine Spaltung an der letzten Wahl die Beteiligung im Milieu gesenkt, rechnet jede Partei der alten Liste beim nächsten Ereignis Listen den Verdruss aus dem Zerfall wie einen eigenen Verlust (auf ihre Stimmen und die der ganzen alten Liste), nicht nur als Faktor auf die eigenen Stimmen. Hinter Schalter bauen und messen |
| 42 | Dürfen Überzeugte gründen, wenn ihr Anliegen (Levy Lebenshaltungskosten, Ya'alon Sicherheit und Anstand) in keiner Partei Platz hat? Jetzt nur, wenn keine Partei ihre Kernachsen vertritt | | Ja, wenn ihr Kerninteresse in keiner Partei mit Sitzen Vorrang hat (Priorität 1 oder 2), unabhängig von den Achsen |

## Schritt 5, Baustelle Patt, Stand auf dem Standard v307

| Größe | v307 | echt |
| --- | --- | --- |
| Liste von Gantz an der ersten Wahl ab 2019, Stimmen | 19,4 % | 26,1 % (April 2019) |
| Mittepartei über 30 Sitze 2019 bis 2020 | 0 von 36 | Blau-Weiß 35 |
| Kulanu, Partei Bennett, Arbeitspartei an der ersten Wahl ab 2019 | 6,6, 8,7, 7,2 % | 3,5, 3,2, 4,4 % |
| Likud an der ersten Wahl ab 2019 | 23,1 % | 26,5 % |
| Arabische Listen 2020 | Mitte 11 Sitze | 15 |
| Regierung ohne Likud | 3 von 36 | 2021 |

Wählerschaft der Liste von Gantz je Milieu an der ersten Wahl ab 2019 (v307, Mitte der Läufe, Anteil im Milieu). Säkulares Zentrum 58,5 %, Russischsprachige 29,4 %, Säkulare Peripherie 13,9 %, Drusen 13,3 %, Traditionelle 9,0 %. Kulanu hält in der Peripherie 10,8 % und bei den Traditionellen 10,2 %, bei den Drusen 23,7 %. Die Partei Bennett holt bei den Russischsprachigen 7,5 %. Die fehlenden Stimmen von Gantz stehen also vor allem bei Kulanu (Problemliste 2, Abklingen des negativen Ausgangswerts) und bei der Partei Bennett (Problemliste 24, voller Neuheitsbonus am Wahltag). Die echten Anteile je Milieu (Entwicklungsstädte, Drusen, Russischsprachige) suche ich als Nächstes mit Quelle, ohne sie geht kein Wert.

Otzma ab 2021 (v307). Die Liste mit Otzma hat 2021 Mitte 4,5 Sitze, 2022 4,5 (echt 2021 Religiöser Zionismus mit Otzma 6, 2022 14). Der rechte Block 2022 Mitte 56,5 (echt 64).

Echte Anteile April 2019 zum Vergleich (Quellen unten).

| Milieu im Spiel | echte Probe | Blau-Weiß | Likud | Kulanu | Spiel (v307) Gantz, Likud, Kulanu |
| --- | --- | --- | --- | --- | --- |
| Drusen | drusische Orte (Rudnitzky, Bayan 17, Mai 2019) | 34,3 | 10,7 | 7,8 | 13,3, 1,6, 23,7 |
| Säkulare Peripherie | Be'er Scheva, Aschdod, Eilat | 16 bis 26 | 34 bis 43 | | 13,9, 49,5, 10,8 |
| Säkulares Zentrum | Tel Aviv, Givatayim, Ramat HaScharon | 46 bis 55,5 | 17 bis 20 | | 58,5, 1,4, 1,8 |

Befund. Bei den Drusen ist Kulanu im Spiel dreimal so stark wie echt und Gantz bei einem Drittel, in der Peripherie Kulanu um ein Vielfaches zu stark und der Likud höher als in den großen Städten der Peripherie. Im Säkularen Zentrum ist der Likud im Spiel fast weg (1,4 %), echt holte er dort 17 bis 20 %. Das Säkulare Zentrum im Spiel ist enger gefasst als die Städte (es enthält keine Likud-Wähler der Mittelschicht), die Zahl ist deshalb nur die Richtung. Der größte gesicherte Hebel für Gantz ist Kulanu bei Drusen und in der Peripherie (Problemliste 2). Ein Wert ohne Entscheidung wird hier nicht geändert.

Quellen. Bayan 17 (Dayan Center, Mai 2019) mit der Aufteilung der drusischen Stimmen, Jerusalem Post „Which Israeli cities voted for Netanyahu? Which for Gantz?“ (April 2019), Times of Israel „Rehovot, usually Israel's Ohio“ und „Polls apart“ (2019), Al-Monitor zu Aschdod (April 2019).
