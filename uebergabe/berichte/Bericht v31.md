# Bericht v31 (11. Dezember 2026, Folgeauftrag zu Bericht v30, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v296 (239 bis 245), Stand 9ae6003 |
| Schritt 1 | Entscheidungen 1 bis 10 eingebaut (246, 247), Standard v301, feste Tests 12 grün |
| Parallel | ein zweiter Agent legt die Prüfung Doc gegen Code ab, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 248 (A), 249 (Messung Startwahl), Fragen ab ET |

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
