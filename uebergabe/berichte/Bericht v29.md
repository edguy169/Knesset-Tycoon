# Bericht v29 (10. Dezember 2026, Folgeauftrag zu Bericht v28, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v253, Stand 0040580 |
| Entscheidungen | 236 keine Grenze für Parteien, 237 frühere Spitzenleute behalten die Bekanntheit, EF, EG, EH und 227 aus |
| Reihenfolge | 1 236 und 237 einzeln, dann zusammen in den Standard. 2 Stärke von Gantz beim Ereignis Listen (a Position Hosen L'Yisrael, b Zeitpunkt der Gründung und Regel 192, c Liste mit Lapid aus der Stärke). 3 Problemliste (Rotation, Wahlen 2019 bis 2022, Ben Gvir). 4 Dauer und alles zusammen |
| Arbeitsweise | Fragen kommen in den Bericht, gearbeitet wird ohne Halt weiter |
| Nächste Nummer | doc_aenderungen 238, Fragen ab EI |

## Schritt 1, Bau

236. Beide Grenzen sind im Code aus (kern/politiker.py, zu_viele_parteien gibt ohne KT_AN=partei_grenze immer falsch zurück, die Grenze von 2 Gründungen je Legislatur gilt nur noch mit diesem Schalter). Auch der Austritt einzeln statt als Gruppe ab 20 Parteien und die Prüfung beim Streit um die Richtung hängen an derselben Funktion. Doc-Text in doc_aenderungen 236.

237. Wer eines der höchsten Ämter hat oder hatte, ist markiert (Feld spitzenamt, in den Daten 13 Personen, im Spiel jeder, der Ministerpräsident, Präsident, Verteidigung, Finanzen oder Äußeres bekommt, dazu Quereinsteiger aus dem Generalstab). Die Bekanntheit sinkt bei ihnen nicht mehr. Probe Lauf 3, Ende 2018 Gantz 90, Ashkenazi 90, Ya'alon 90, Barak 95, Lapid 95.

Quellenprüfung Generalstabschef. In einer Umfrage von Kanal 2 im November 2015 lag Gantz im Zweikampf mit 44 % vor Netanyahu mit 32 % (Jerusalem Post, 21. November 2015). Im Peace Index Ende 2018 nannten 39 % der jüdischen Israelis Gantz als Wunsch für das Amt des Ministerpräsidenten, nach Netanyahu mit 46 % (IDI). Wer im Zweikampf mit dem amtierenden Ministerpräsidenten vorn liegt, ist fast allen bekannt. 80 ist zu niedrig. Neu 90 als Mindestwert früherer Generalstabschefs zum Start und 85 bis 95 für neue Quereinsteiger aus dem Generalstab (Ü). Zum Vergleich in den Daten Minister 80, Lapid und Lieberman 95.

Messungen laufen (v258 nur 236, v259 nur 237, v260 beide, danach feste Tests).

## Schritt 2, Stärke von Gantz beim Ereignis Listen

### a Position von Hosen L'Yisrael

| Achse | Daten | Quelle | Urteil |
| --- | --- | --- | --- |
| Sicherheit | +30 | Programm von Blau-Weiß 2019 nach Ynet ein Spagat zwischen rechts und links, Wahlwerbung mit den Einsätzen in Gaza, Jordantal und Siedlungsblöcke bleiben | passt, gleich Kulanu |
| Nation | +40 | Gantz im Januar 2019, das Nationalstaatsgesetz sei als Gesetz über den Nationalstaat richtig, die Gleichheit soll in ein eigenes Grundgesetz daneben (Jerusalem Post). Programm Gleichheit als Grundgesetz, nicht Aufhebung (Times of Israel) | passt, zwischen Yesh Atid 35 und Kulanu 50 |
| Religion | −50 | Programm mit eingetragener Partnerschaft auch für gleichgeschlechtliche Paare (Jewish Virtual Library), Yesh Atid −65 | passt (Wert nach 134) |
| Wirtschaft | +10 | keine klare Festlegung | bleibt |
| Freiheit | −30 | Schutz der Gerichte, wie Yesh Atid | passt |

Kein Wert ist nach den Quellen falsch, an der Position ändert sich nichts. Dass der Neuheitsbonus nur im Säkularen Zentrum wirkt, liegt an der Regel der Zielmilieus einer Personenpartei (Lücke 90, ziele_aus_chef). Gantz ist pragmatisch, in Frage kommen Milieus mit Verhältnis ab 0 zum Säkularen Zentrum. Dort liegt er auf den wichtigen Achsen außerhalb der Spannen.

| Milieu | Verhältnis | wichtige Achse außerhalb |
| --- | --- | --- |
| Säkulare Peripherie | 0 | Nation 40, Spanne ab 50 |
| Traditionelle | 0 | Nation 40, Spanne ab 50 |
| Russischsprachige | 0 | keine, aber Sicherheit 30 und Nation 40 genau auf dem Rand (das ist EG, bleibt aus) |
| Drusen | 1 | Religion und Wirtschaft |

Echt wählten die Russischsprachigen im April 2019 zu etwa 15 % Blau-Weiß (Bericht v20, Hanin). Vorschlag dazu als neue Frage EI hinter Schalter (KT_AN=neuheit_breit), der Neuheitsbonus wirkt in jedem Milieu mit eigener Partei, gewählt wird die neue Partei dort nur, wenn sie in der Vorauswahl ist. Messung folgt.

### b Zeitpunkt der Gründung und Regel 192

Regel 192 gilt nach dem Doc ausdrücklich auch für die Gründung durch Parteilose (Text in doc_aenderungen 192, „Abschnitt Gründung durch Parteilose, Abwägung, und Abschnitt Abspaltung“, Vorbild ist Gantz selbst). Ein Widerspruch zwischen Doc und Code besteht nicht. Der Vergleich mit dem echten Ablauf hängt am Zeitpunkt des Ereignisses Listen. Im Spiel liegt es 16 Wochen vor der Wahl (Doc, Ablauf vor jeder Wahl), echt war die Frist für die Listen am 21. Februar 2019, sieben Wochen vor der Wahl.

| | echt | Spiel |
| --- | --- | --- |
| Gründung vor der Wahl | 14,7 Wochen (27. Dezember 2018) | 16 bis 18 Wochen |
| Gründung vor den Listen | 8 Wochen | bis 2 Wochen |
| Umfragen 2 Wochen nach der Gründung | 13 bis 15 Sitze, Yesh Atid 10 bis 14 (Kanal 12 und Kan, Januar 2019) | Stand beim Ereignis Listen |
| nach der ersten Rede (29. Januar 2019) | 19 bis 24 Sitze, Yesh Atid 9 bis 12 | kein Gegenstück |

Gemessen an der Wahl gründet Gantz im Spiel also früher als echt, nicht später. Was im Spiel fehlt, ist die Zeit zwischen Gründung und Entscheidung über die Liste. Echt lag dazwischen der Sprung nach der ersten Rede, und Lapid verhandelte erst danach. Im Spiel entscheidet das Ereignis Listen mit dem Stand zwei Wochen nach der Gründung, das entspricht echt dem Gleichstand mit Yesh Atid im Januar. Früher gründen hilft im Spiel nicht von selbst, der Neuheitsbonus klingt ab der Gründung ab und wächst nicht. Gemessen wird trotzdem wie beauftragt, Messwert KT_GRUEND_SPAET (Wochen vor dem Ereignis Listen, Standard 2, Messung mit 8).

Berichtigung ohne Nummer. In 192 steht „Halbwertszeit drei Monate, 183“, seit dem Nachtrag zu 183 gilt sechs Monate. Eintrag in doc_aenderungen.

## Schritt 1, Messung v258 (nur 236, KT_AUS=spitzen_bek)

| Größe | v253 (Standard) | v258 nur 236 | Ziel |
| --- | --- | --- | --- |
| Dauer | 886 s | 1119 s | unter 1200 |
| Gantz an der ersten Wahl ab 2019 da | 22 von 36 | 29 von 36 | fast alle |
| davon gemeinsame Liste mit Yesh Atid | 8 | 8 | |
| Liste von Gantz an dieser Wahl, Mitte in % | 10,3 | 9,5 | echt Blau-Weiß 26,1 |
| Yesh Atid allein, Mitte in % | 15,1 | 8,3 | |
| Listen mit Sitzen je Wahl ab 2016, Mitte (Spanne) | 11 (8 bis 13) | 11 (8 bis 14) | etwa 10 bis 13 |
| Parteien mit Sitzen je Wahl, Mitte | 17 | 17 | |
| gegründete Parteien im Spiel (36 Läufe) | 71 | 132 | |
| davon nach der zweiten Wahl verschwunden | 20 (28 %) | 30 (23 %) | etwa die Hälfte |
| Abspaltungen | 42 | 68 | |
| davon nach der zweiten Wahl verschwunden | 5 (12 %) | 25 (37 %) | etwa die Hälfte |
| Werte außerhalb des Bands | 10 | 10 | |
| Likud 2019a Mitte | 29 | 27 | 35 |
| Mittepartei über 30 | 3 NEIN | 1 NEIN | fest |
| Rotation | 3 NEIN | 3 NEIN | fest |
| Block der Startwahl | ok | ok, gleich | fest |

Wo Gantz fehlt (7 Läufe). In 3 Läufen gibt es 2019 keine Wahl (vorgezogen 2016, nächste November 2020). In 3 Läufen gründet er, steht aber an der ersten Wahl 2019 auf keiner Liste. In 3 Läufen (15, 24, 35) gründet er gar nicht. Ursache wird nach dem Ende der Messkette nachgerechnet (Lauf 15 einzeln), um die Messung der Dauer nicht zu stören.

Die Zahl der Parteien bleibt ohne Grenze im Rahmen, die Knesset hat je Wahl 8 bis 14 Listen. Es entstehen fast doppelt so viele Gründungen, und weniger davon verschwinden wieder (gegründete 23 %, echt etwa die Hälfte). Die Dauer steigt um ein Viertel, liegt aber unter 1200.

## Schritt 1, Messung v259 (nur 237, KT_AN=partei_grenze)

| Größe | v253 | v259 nur 237 |
| --- | --- | --- |
| Dauer | 886 s | 996 s |
| Gantz an der ersten Wahl ab 2019 da | 22 | 23 |
| davon gemeinsame Liste mit Yesh Atid | 8 | 13 |
| Liste von Gantz, Mitte in % | 10,3 | 16,7 |
| Rotation | 3 NEIN | 7 ok |
| Mittepartei über 30 | 3 NEIN | 1 NEIN |
| Likud 2019a Mitte | 29 | 29 |
| Werte außerhalb des Bands | 10 | 11 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 13) | 11 (8 bis 14) |
| gegründete Parteien, davon nach der zweiten Wahl weg | 71, 20 | 57, 15 |
| Otzma 2026 ohne Sitz | 10 | 13 (Grenze 9) |
| Block der Startwahl | ok | ok |

Mit der höheren Bekanntheit ist Gantz stärker, die Liste mit Yesh Atid entsteht öfter (aus der Stärke, ohne eigene Regel), und die Rotation kommt in 7 Läufen. Leichtere Gründungen von Personenparteien zeigen sich nicht, die Zahl der Gründungen sinkt sogar (57 statt 71, mit der Grenze). Otzma 2026 ohne Sitz 13 ist Streuung zwischen Messungen um die Grenze (v258 9, v253 10), es hängt an Punkt 17 der Problemliste.
