# Bericht v32 (11. Dezember 2026, Folgeauftrag zu Bericht v31, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v307, Stand b180ffe |
| Jetzt | Standard v327 (251 bis 257, feste Tests grün, Dauer 1177 s, Ergebnisse gleich v325) |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 258, Fragen ab FC, Problemliste ab 52 |

## Schritt 1, Entscheidungen 1, 2 und 4

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| ET | nein | Code ganz entfernt (Posten, Vergabe, Grenze der Bekanntheit), nichts im Doc. Auch der Vorschlag zu EU aus v31 (leichtere Herausforderung bei angeschlagenem Chef) ist entfernt, EU ist jetzt 251 |
| EU (251) | Wahl des Vorsitzes in Anteilen | Jede Gruppe teilt ihre Stimmen nach Logit über die Zustimmung (mit den Würfen je −5 bis +5), Breite 60 (S). Geeicht an Sa'ar Dezember 2019. Im Spiel liegt der Abstand der Zustimmung zu Netanyahu je Gruppe bei −49 bis −70 (Spur Lauf 0, Dezember 2019, Netanyahu mit Bilanz 9 und Bonus des Ministerpräsidenten 15), das ergibt etwa 27 %. Die Aussicht des Herausforderers ist derselbe Anteil am erwarteten Abstand. Schalter KT_AUS=vorsitz_anteile |
| 42 (252) | Überzeugte nach Vorrang | Sein Anliegen ist die Achse, auf der er am weitesten von der Mitte der Spanne seines Milieus abweicht (Levy W −50, Lebenshaltungskosten, Ya'alon F −40, Anstand). Eine Partei mit Sitzen hat es vorn, wenn die Achse ihre Kernachse ist oder eines ihrer drei Gesetze mit Vorrang darauf liegt, sie dort auf seiner Seite steht und er ihr beitreten würde. Formen S. Schalter KT_AUS=ueberz_vorrang |

Was 252 für die Gegenproben heißt, schon vor der Messung aus den Daten. Ya'alon (F) findet keine Partei, die F vorn hat und für ihn in Frage kommt (Hatnua, Meretz, Arbeitspartei liegen weit links), er kann gründen. Levy (W) findet Kulanu, das W als Kernachse hat (Stellenwert 3) und mit W −15 auf ihrer Seite steht. Sie gründet nach dieser Regel nicht, solange Kulanu Sitze hat und sie Kulanu beitreten würde. Echt war Kulanu 2018 schon geschwächt, die Wohnkosten galten als gescheitert.

Zu EU vorab. Mit Anteilen erwartet Sa'ar etwa 27 %, er tritt aber nach 205 erst ab 40 % erwarteter Mitglieder an (CHANCE_MIN). Die Gegenprobe Sa'ar 2019 braucht deshalb auch eine niedrigere Schwelle. Gemessen als v315 (KT_CHANCE_MIN=0,25), Frage EX.

## Schritt 1, Messung

| Lauf | Inhalt | Dauer s | nicht im Band | Regierung ohne Likud | Mittepartei über 30 | Likud 2019a Mitte | Herausforderungen alle (gewonnen) | im Likud (gewonnen) | Sa'ar gegen Netanyahu | neue Parteien |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v307 | alter Standard | 1085 | 6 | 3 NEIN | 0 NEIN | 27,5 | 152 (116) | 12 (4) | 1 | 225 |
| v312 | nur 251 | 1283 | 11 | 11 ok | 1 NEIN | 27,5 | | 56 (7) | 8 | 189 |
| v313 | nur 252 | 1252 | 6 | 3 NEIN | 0 NEIN | 27,5 | | 12 (4) | 0 | 224 |
| v314 | 251 und 252, neuer Standard | 1229 | 11 | 8 ok | 1 NEIN | 27,5 | 341 (127) | 60 (9) | 8 | 209 |
| v315 | v314 mit Schwelle 205 bei 25 % (KT_CHANCE_MIN=0.25) | 1405 (fremde Last) | 9 | 4 ok | 1 NEIN | 27,0 | 463 (118) | 139 (3) | 17, davon 2019 eine | |

Feste Tests mit v314 grün (12 von 12). Die Dauer liegt über 1200 s. Die Rechenzeit aller Läufe stieg von 2105 auf 2408 s schon mit v313 und v312 je allein, beide Läufe sind inhaltlich verschieden, die Ursache klärt Schritt 8 (Umbau für die Laufzeit mit gleichem Ergebnis).

Die fünf zusätzlichen Werte außerhalb des Bands in v314 liegen am Rand (arabisch 2019a echt 10, Lauf 10 % 10,5, Ultraorthodoxe 2019b 13 statt 16, 2022 15 statt 18). 251 berührt sie nicht unmittelbar, die Läufe verlaufen nur anders.

Fälle (v314, 36 Läufe). Sa'ar bleibt 18, eigene Partei 12 (v307 4). Netanyahu bleibt 34. Regev eigene Partei 21, bleibt 10. Danon neue Partei 22, bleibt 12. Gantz bleibt 33. Bennett eigene Partei 33, davon 30 im Jahr 2019.

Sa'ar fordert Netanyahu achtmal heraus, aber nie 2019, sondern 2020 bis 2025, Netanyahu gewinnt jedes Mal. Die Anteile der ersten Runde stehen erst ab v316 im Protokoll (nur Messung, ohne Wirkung).

Was 251 an der Zahl der Herausforderungen ändert. Mit dem Anteil statt „alles oder nichts“ heißt 40 % erwartet (205) jetzt etwa 24 Punkte Abstand der Zustimmung, vorher etwa einen Punkt. Deshalb treten mehr an, gewonnen wird kaum öfter. Echt gab es im Likud von 2015 bis 2026 eine Herausforderung (Sa'ar 2019), im Spiel jetzt im Mittel 1,7 je Lauf. Das gehört zu Frage EX.

Gegenproben zu 252. Levy und Ya'alon verlassen im Spiel ihre Partei 2016 nicht (v314, Levy bleibt in 15 von 36 Läufen bei Yisrael Beiteinu, sonst Wechsel meist 2019 zum Likud, 13 Läufe, Ya'alon bleibt 35 von 36, geht in 11 Läufen in den Ruhestand). Echt gingen beide 2016, Ya'alon nach dem Verlust der Verteidigung an Lieberman, Levy, als Lieberman in die Regierung ging. Damit kommt 252 bei ihnen gar nicht zum Tragen. Neu als Problemliste 48. Bei Levy steht 252 zudem gegen die Gegenprobe, solange Kulanu Sitze hat (siehe oben), Frage EY.

## Schritt 2, Punkt A (253, Spitze gemeinsamer Listen nach 248 a)

Gebaut hinter KT_AN=spitze_aemter, gemessen v316 (Standard v314 plus A).

| Kennzahl | v314 | v316 (A) |
| --- | --- | --- |
| Dauer s | 1229 | 1205 (fremde Last durch Spuren) |
| nicht im Band | 11 | 11 |
| Liste Gantz mit Yesh Atid an der ersten Wahl ab 2019 | 28 | 18 |
| Gantz allein | 5 | 15 |
| Stimmen der Liste Gantz (Mitte) | 20,4 | 17,0 |
| arabische Listen, eine gemeinsame an der 3. Wahl | 6 von 36 | 9 von 36 |
| Rotation | 6 | 10 |

Gegenproben ohne Spiel (Listenbildung 2015, 200 Würfe, kern/listen.py). Vereinte Liste 200 von 200 mit und ohne A. Jüdisches Heim mit Tkuma 200 von 200 mit und ohne A, ohne A bekommt Tkuma in 48 Würfen die Spitze als Zugeständnis (echt führte Bennett), mit A nie. Zionistische Union (Awoda mit Hatnua) 200 von 200, die Rotation mit Livni entsteht in beiden Fällen nicht, weil Hatnua auch ohne Zugeständnis beitritt (Gegenangebote gibt es nur bei einem Nein). Das ist ein eigener Befund, Problemliste 49.

Warum Blau-Weiß mit A seltener entsteht (Spur Lauf 10). Ohne A hat Yesh Atid für die Liste unter Gantz den Wert +2,2, mit A −4,9. Grund ist ein Widerspruch zwischen Doc und Code beim Ämtergewicht. Block 3 rechnete bisher nach der Tabelle Was die Typen tun (Überzeugter 0,5, Egoist für den Parteivorsitz 3). Die Formel aus 248 a in kern/politiker.py nimmt eine eigene Tabelle (Karrierist, Egoist, Strippenzieher 1,5, alle anderen 1) und rechnet beim Egoisten 1,5 mal 3, also 4,5. Lapid (Überzeugter) zahlt für die Spitze dadurch 19,7 statt 10, Gantz (Egoist) verlangt 90 statt 60. Berichtigt als 255 nach dem Doc, für 248 a und für A, Schalter KT_AUS=aemter_doc. Messung v320 (Standard mit 255) und v321 (mit 255 und A).

v320, Standard mit 255 (feste Tests grün, damit neuer Standard v320).

| Kennzahl | v314 | v320 |
| --- | --- | --- |
| Dauer s | 1229 | 1394 (fremde Last durch Spuren und Zeitmessung, nicht verwertbar) |
| nicht im Band | 11 | 11 |
| Regierung ohne Likud | 8 | 11 |
| Likud 2022 und 2026 Mitte | 26,0 und 21,0 | 24,5 und 16,9 |
| Liste Gantz mit Yesh Atid, erste gemeinsame | 28 | 29 |
| Sa'ar eigene Partei | 12 | 17 |
| Regev bleibt | 10 | 7 |
| Danon bleibt | 12 | 7 |
| eine arabische Liste an Wahl 3 und 4 | 6 und 4 | 11 und 11 |

255 ist eine Berichtigung nach dem Doc und bleibt drin. 255 ändert für beide das Gewicht der Spitze (Regev Volkstribunin 0,5 statt 1, Danon Egoist 3 statt 4,5), warum sie öfter gehen, ist noch nicht gespurt. Der Likud fällt 2026 tiefer.

v321 (255 und A, damit neuer Standard v321, feste Tests grün, Lauf 3 gleich v321).

| Kennzahl | v320 | v321 (A) |
| --- | --- | --- |
| nicht im Band | 11 | 12 |
| erste Liste Gantz mit Yesh Atid | 29 | 25 |
| Rotation der Spitze an Yesh Atid (Blau-Weiß) | 5 | 4 |
| eine arabische Liste an Wahl 3 | 11 | 8 |
| Regierung ohne Likud | 11 | 10 |
| Regev bleibt, Danon bleibt | 7, 7 | 6, 8 |
| Likud 2026 Mitte | 16,9 | 19,5 |

A ist entschieden und jetzt im Standard (253). Die Gegenproben im Spiel werden mit A eher schlechter, mit A nach dem Doc (255) aber weniger als in v316.

## Schritt 3, Punkt B, Vereinte Liste

a. Die Parteien rechnen ihre Sitze beim Ereignis Listen mit dem Wählermodell, der Verdruss steckt darin (226). Der alte Faktor für Verdruss in Block 3 kommt noch dazu, er zählt also doppelt. Vorschlag KT_AN=verdruss_einfach, Messung v319. Ergebnis v319 gegen v314. Arabische Wahlbeteiligung (Mitte) an den Wahlen 2 bis 5 im Spiel 48,2, 47,1, 50,8, 47,9 (v314 49,2, 48,8, 45,1, 43,0), echt nach 2015 49,2, 59,2, 64,8, 44,6, 53,2. Eine gemeinsame Liste an Wahl 3 in 7 Läufen (v314 6), arabische Sitze Mitte 11, 13, 13, 14. Rotation 2 von 36 (NEIN, v314 6), sonst gleich. Ohne den doppelten Verdruss ändert sich am Bruch nichts, das hängt an Ursache 1 und 2 unten. Vorschlag, die doppelte Zählung abschalten (verdruss_einfach in den Standard), wenn Ursache 1 behoben ist, gemeinsam messen. Frage FA.

b. Warum Balad im Spiel die stärkste arabische Partei ist. Am Start liegt Hadash vorn (Wählermodell 3,5 gegen Balad 2,8, Ta'al 2,9, wie 2013, Hadash 2,99 % gegen Balad 2,56 %). Balad wird erst im Lauf stärker. Keine Korrektur an den Daten.

c. Wie die Liste zerbricht und warum sie nicht wieder zusammenkommt (v314, 36 Läufe).

| Wahl im Spiel | eine arabische Liste | zwei Listen |
| --- | --- | --- |
| 1 (2015) | 36 | 0 |
| 2 | 3 | 33 |
| 3 | 6 | 30 |
| 4 | 4 | 26 |

Echt nach 2015 zwei, eine, eine, zwei, drei Listen. Im Spiel geht an der zweiten Wahl meist Hadash (17 von 36), dann Balad (9), Ta'al nur 6 (echt ging Ta'al im Streit um die Plätze).

Ursache 1, ein Fehler in der Rechnung (Spur Lauf 0). Die alte Liste wird mit den Kosten gerechnet (Doc, Nähe macht billiger, aber nicht lohnend), die Rückfallposition (beste Teilliste, Entscheidung 42) mit der vollen Summe. Die Teilliste bekommt so Lager +10, Beziehungswert und Inhalte als Plus, die alte Liste nicht. Hadash hat für die Viererliste 30,9, für die Teilliste mit Ra'am und Balad nach Kosten 19,8, voll 54,2. Verglichen wird 30,9 mit 54,2, Hadash geht. Mit gleichem Maß auf beiden Seiten bleibt die Liste in dieser Spur. Zwei Varianten gebaut, KT_TEIL_MASS=kosten (beides nach Kosten) und =voll (beides voll), Messung v322 und v323. Frage EZ.

Messung (Standard v320 ohne A, je 36 Läufe).

| Kennzahl | v320 (bisher) | v322 (beides nach Kosten) | v323 (beides voll) | echt |
| --- | --- | --- | --- | --- |
| alte Viererliste gehalten / zerbrochen (alle Wahlen) | 0 / 37 | 180 / 0 | 178 / 2 | 2019 zerbrochen, dann wieder vereint, 2021 und 2022 zerbrochen |
| eine arabische Liste an Wahl 2, 3, 4 | 5, 11, 11 | 36, 35, 33 | 36, 35, 33 | zwei, eine, eine |
| arabische Sitze Mitte an Wahl 2 bis 4 | 11, 13, 13 | 14, 14, 15 | 14, 14, 14 | 10, 13, 15 |
| Regierung ohne Likud | 11 | 5 | 5 | |
| nicht im Band | 11 | 13 | 12 | |
| Dauer s | 1394 | 1464 | 1287 | alle mit fremder Last |

Beide Varianten geben fast dasselbe. Der Bruch kam bisher allein aus dem ungleichen Maß. Mit gleichem Maß hält die Liste immer, auch dort, wo sie echt brach. Die echten Gründe greifen im Spiel nicht. Ta'al 2019 (Streit um die Plätze), im Spiel liegt der Anteil von Ta'al in der Umfrage beim alten Schlüssel (Spur Lauf 0, 0,15 gegen 0,154), es fehlt also kein Platz. Ra'am 2021 (Inhalt und Chance zu regieren), dafür gibt es im Spiel keinen Anlass. Neu Problemliste 51. Vorschlag zu EZ, gleiches Maß nach Kosten (wie das Doc für den Vergleich mit allein antreten), und die Brüche über 51 klären. Weil das Doc dieselbe Summe wie für eine neue Liste verlangt, ist das ein Widerspruch zwischen Doc und Code. Berichtigt als 256 nach Kosten, im Standard mit der nächsten Gesamtmessung. Die alte Rechnung lieferte die Spaltung 2019 nur zufällig.

Ursache 2, nach dem Bruch fehlt der Auslöser. Eine Viererliste ist danach eine neue Liste, und jede Partei braucht einen eigenen Auslöser (Hürde, Nähe ab Beziehungswert 60 oder Platz 1). Hadash liegt allein sicher über der Hürde, Ra'am ist Klientelpartei und hat nur die Hürde. Die Wiedervereinigung im September 2019 ist so nicht möglich. Erst messen, wie oft die Liste mit Ursache 1 behoben noch bricht.

## Schritt 4, Punkt C (254, Haltung aus dem Abstimmungsverhalten)

Gemessen v317 (Standard v314 plus KT_AN=ki_stimme). Keine Wirkung auf die Gegenprobe. Kulanu bei den Drusen an der ersten Wahl ab 2019 Mitte 28,2 % (v314 28,1, echt etwa 8 %), Peripherie 10,5 (10,1). Zwei Befunde aus der Spur (Lauf 1 bis April 2019).

| Befund | Folge |
| --- | --- |
| Das Nationalstaatsgesetz kommt in Lauf 1 bis April 2019 nicht zur Abstimmung | ohne Abstimmung keine Haltung, die Gegenprobe Drusen kann nicht greifen. Ab v324 steht jedes beschlossene Gesetz mit Kerninteresse im Protokoll (nur Messung) |
| Enthaltung zählte als dagegen | die arabischen Parteien standen beim Förderprogramm für arabische und drusische Gemeinden als dagegen da, weil sie sich als Opposition enthielten. Berichtigt, Enthaltung zählt nicht, dagegen heißt Nein wie bei der Rechnung zum Verrat. Messung v324 |

v324 (Standard v320 plus C mit der Berichtigung, Protokoll der Gesetze). Kulanu bei den Drusen an der ersten Wahl ab 2019 Mitte 26,3 % (v320 29,3, echt etwa 8). Das Nationalstaatsgesetz wurde in 36 Läufen 18 mal beschlossen, nie vor 2021, meist in Richtung nein. Am häufigsten beschlossen Zuweisungen an die Städte (354) und Wohnungsbau (272). Regierung ohne Likud 2 (NEIN, v320 11), Rotation 3 (NEIN), Likud 2021 und 2022 Mitte 30 und 29 (v320 28 und 24,5), nicht im Band 12 (v320 11). C ist entschieden und im Standard ab v325, die Gegenprobe Drusen bleibt offen, solange das Gesetz nicht wie echt 2018 kommt (Problemliste 50).

Zerlegung Kulanu (Wahlabsicht März 2019, Läufe 1, 2, 4, uebergabe/diag/kulanu_zerlegung.py).

| Teil | Lauf 1 | Lauf 2 | Lauf 4 |
| --- | --- | --- | --- |
| Kulanu in der Peripherie | 15,6 | 15,9 | 13,9 |
| mit dem Ausgangswert wie am Start | 9,6 | 9,7 | 8,3 |
| Kahlon wie am Start | 15,6 | 15,9 | 13,8 |
| ohne Zusatz (Laune, Haftung) | 26,7 | 20,2 | 15,9 |
| Kulanu bei den Drusen | 24,3 | 28,1 | 34,7 |

Etwa 6 der 14 bis 16 Punkte in der Peripherie kommen daher, dass der Ausgangswert von Kulanu (Start −0,41) mit jeder Wahl halbiert wird und das Modell Kulanu ohne ihn stärker sieht als 2015. Kahlon selbst trägt nichts bei. Der Zusatz (Ärger über die Koalition, Erwartung) drückt Kulanu schon. Bei den Drusen bewegt der Ausgangswert nichts, dort trägt das Modell selbst Kulanu. Der Hebel für die Drusen ist das Nationalstaatsgesetz (Punkt C), für die Peripherie das Abklingen des Ausgangswerts, das ist ein Befund, kein Vorschlag. Das Nationalstaatsgesetz ist im Modell keine Priorität des Likud, die Prüfliste im Doc nennt es an erster Stelle (Problemliste 50). Deshalb kommt es selten zur Abstimmung.

## Schritt 7, Baustelle Patt (Stand v320)

| Wahltag | rechts Mitte (echt) | Kulanu (echt) | Yisrael Beiteinu (echt) | rechts mit Kulanu ab 61 |
| --- | --- | --- | --- | --- |
| April 2019 | 55 (56) | 9 (4) | 5 (5) | 34 von 36 |
| September 2019 | 54 (55) | 9 (0) | 5 (8) | 29 |
| 2020 | 54,5 (58) | 10,5 (0) | 5 (7) | 33 |
| 2021 | 56 (52) | 11 (0) | 4,5 (7) | 34 |

Der rechte Block selbst stimmt. Das Patt fehlt, weil Kulanu mit 9 bis 11 Sitzen dem Likud die Mehrheit gibt. Echt fiel Kulanu auf 4 und ging dann im Likud auf. Wahlen 2019 bis 2022 im Spiel meist eine (23 von 36), echt fünf.

Nutzen Ende 2018 (Lauf 1, uebergabe/diag/gantz_nutzen.py), Säkulare Peripherie pragmatisch.

| Partei | Anteil | Nähe | Bindung | Kerninteresse | Kandidat | Summe |
| --- | --- | --- | --- | --- | --- | --- |
| Likud | 24,6 | −0,64 | 0,38 | 0,30 | 0,25 | 0,62 |
| Kulanu | 21,6 | −0,28 | 0,09 | 0,30 | 0,40 | 0,50 |
| Yesh Atid | 17,7 | −0,45 | 0,10 | 0,15 | 0,21 | 0,29 |
| Gantz | 14,7 | −0,15 | 0 | 0 | 0,27 | 0,12 |

Kulanu hält die Peripherie über Nähe, Kerninteresse und Kahlon als Kandidat (0,40, mehr als Netanyahu mit 0,25). Gantz ist dort näher, hat aber kein Kerninteresse der Peripherie (nur Säkulares Zentrum als Zielmilieu). Echt verlor Kulanu 2019 vor allem an Blau-Weiß (deine Begründung zu EE). Im Modell fehlt dafür ein Weg, Kahlon bleibt als Finanzminister beliebt (Lauf 1 57 bis 60, Start 55), die Ministerbilanz kostet ihn nur 0,2 Punkte, die Haftung für die Wohnkosten bleibt bei etwa 0,01. Frage FB.

## Schritt 7 b, Otzma und Ben Gvir (Problemliste 17)

| Stichtag | v320 Mittel der Sitze (Läufe ohne Sitz) | v321 | echt |
| --- | --- | --- | --- |
| April 2019 | 3,2 (20) | 2,8 (20) | 0 |
| 2021 | 4,6 (16) | 5,9 (12) | auf der Liste Religiöser Zionismus |
| 2022 | 5,6 (12) | 6,2 (11) | 6 |
| 2026 | 6,9 (13) | 5,5 (16) | 8 bis 9 |

Im Mittel liegt Otzma nahe an echt, aber in einem Drittel bis fast der Hälfte der Läufe ohne Sitz. Der Aufstieg ab 2021 als feste Größe fehlt. Die Ursache aus Bericht v29 (EK, Otzma nur Partei der Nationalreligiösen, Religion 80 außerhalb der Spanne der Traditionellen) gilt weiter, EK steht nach deiner Entscheidung in der Problemliste. Kein neuer Befund in dieser Runde.

## Gesamtmessung v325 (251, 252, 253, 254, 255, 256, ohne fremde Last)

| Kennzahl | v307 (Ausgang) | v325 |
| --- | --- | --- |
| Dauer s | 1085 | 1303 |
| Rechenzeit aller Läufe s | 2105 | 2498 |
| nicht im Band | 6 | 11 |
| Rotation | 6 | 7 |
| Regierung ohne Likud | 3 (NEIN) | 4 (ok) |
| Mittepartei über 30 | 0 | 0 |
| Likud Mitte 2019a, 2022, 2026 | 27,5, 25, 18 | 27,5, 26, 17 |
| erste Liste Gantz mit Yesh Atid | 26 | 28 |
| eine arabische Liste an Wahl 2, 3, 4 | 3, 6, 4 (v314) | 36, 36, 33 |
| Kulanu bei den Drusen | 24,1 | 27,9 |
| Sa'ar eigene Partei | 4 | 15 |
| Regev bleibt, Danon bleibt | 10, 5 | 5, 4 |

Feste Tests grün (12 von 12). Außerhalb des Bands liegen vor allem arabische Sitze (die Liste hält jetzt immer, 14 statt echt 10 im April 2019) und Ultraorthodoxe. Die Dauer liegt bei 1303 s, Schritt 8 läuft.

## Schritt 8, Dauer (257)

| Lauf | Inhalt | Dauer s | Rechenzeit s | gleich v325 |
| --- | --- | --- | --- | --- |
| v307 damals | alter Standard | 1085 | 2105 | |
| v307 heute | derselbe Code heute, ohne fremde Last | 1316 | 2525 | gleich v307 in 36 von 36 |
| v325 | neuer Standard | 1303 | 2498 | |
| v326 | Umbau (Notlage, Chance des Kandidaten, Wunsch gemerkt) | 1265 | 2430 | 36 von 36 |
| v327 | dazu Reihenfolge der Läufe nach v326, Feld der besten Partei nur bei Bedarf | 1177 | 2317 | 36 von 36 |

Der Anstieg der Dauer in dieser Runde kam vor allem von der Maschine. Der alte Standard braucht heute 1316 statt 1085 s bei gleichen Ergebnissen. Mit dem Umbau liegt der neue Standard bei 1177 s, unter 1200. Feste Tests grün. Der Abstand zur Grenze ist mit 23 s knapp, jede neue Regel braucht wieder einen Umbau.

## Punkt D, neue Parteien (Problemliste 43), Lesefehler im Bericht v31

Der Befund in v31 war falsch. Die Auswertung (uebergabe/diag/lebensdauer_neue.py) zählt (Art, Sitze an der ersten Wahl, weg an der zweiten). Ich habe die dritte Spalte als „hat Sitze“ gelesen, sie heißt „weg“. Richtig ist (v307) von 76 gegründeten Parteien mit Sitzen an ihrer ersten Wahl haben 71 an der zweiten wieder Sitze, allein oder auf einer Liste, 5 nicht (ohne Sitze oder aufgelöst und angeschlossen). Bei Abspaltungen 45 von 50. Echt kommen nach deiner Reihe 8 von 11 wieder hinein. Das Spiel liegt mit 93 % darüber. Es gibt nichts zu beheben, der Auftrag D entfällt. Geprüft habe ich deine Reihe an Gil (IDI nach den Daten des Wahlausschusses, 2006 7 Sitze mit 5,9 %, 2009 0,5 % ohne Sitz), die übrigen Zahlen entsprechen den bekannten Ergebnissen, ein Abgleich mit dem Wahlausschuss Zeile für Zeile steht aus.

## Punkt E, Verteilung der Ressorts (Block 2) gegen das Doc

Die Zahl stimmt mit dem Doc. Der Prüffall im Doc selbst (Abschnitt Verteilung der übrigen Ressorts) gibt 2015 Kulanu 2, Jüdischem Heim 2, Shas 2, UTJ 1 und dem Likud den Rest, also 3 der 10 Ressorts. Kein Widerspruch in der Zahl.

Ein Unterschied in der Wahl. Das Doc nennt für den Likud Verteidigung, Außen und Inneres, Kulanu danach Bau. Im Spiel (v307, 22 von 36 Läufen mit der Regierung von 2015) wählt der Likud Verteidigung, Außen und Bau, Kulanu bekommt Inneres. Grund ist die Rangfolge der Wunschressorts aus den Gesetzen (Likud Bau 9,0, Inneres 3,0). Echt bekam der Likud 2015 Inneres (Shalom), Kulanu Bau (Galant). Das ist ein Wert in den Daten der Gesetze, kein Mechanismus, offen als Problemliste 47.

Warum Regev trotzdem übergangen ist. Nach Gewicht ist der Likud versorgt, Verteidigung 3, Außen 3, Bau 2 und das Amt des Ministerpräsidenten (4) ergeben 12 bei erwarteten 11,8 (Sitzanteil an der Koalition mal Topf 24). Nach der Zahl erwartet er 4 Plätze (162 und 246 ziehen das Amt und die behaltenen Ressorts ab), hat aber nur 3 Ressorts. Die Regel Übergangen zählt Plätze, das Standardangebot in Block 1 zählt Gewicht. Echt (Gamson) hielt der Likud mit 49 % der Sitze der Koalition 12 von 20 Ministern, das Spiel bildet mit 10 Ressorts die schweren ab. Vorschlag EW hinter Schalter (KT_AN=plaetze_gewicht). Leere Plätze zählen nur, wenn die Partei weniger Gewicht bekommen hat, als ihr nach Sitzanteil zusteht (Toleranz ein Punkt, S). Messung v318.

Messung v318 (Standard v314 plus EW). Ohne Wirkung auf die Gegenprobe. Regev bleibt 9 von 36 (v314 10), Danon 8 (12), die Ressorts der ersten Regierung sind gleich (Likud im Mittel 2,92, Verteidigung, Außen und Bau in 27 Läufen). Regev geht meist erst 2019 oder 2023, also nicht wegen der Bildung 2015. EW bringt nichts und bleibt aus. Was Regev und Danon später treibt, spure ich mit dem neuen Standard (255 ändert den Wert der eigenen Partei für Regev als Volkstribunin von 20 auf 10).

Spur mit dem Stand nach 255 (Lauf 10, bis 2024).

| Wer | Wann | Woher der Groll |
| --- | --- | --- |
| Danon | Austritt 15. Juni 2015 (Groll 73) | Gesetze, nicht Ressorts. Groll gegen den Likud 14 auf 32 nach dem Wehrdienst für Ultraorthodoxe (18. Mai), 31 auf 45, als der Likud die Gelder der Autonomiebehörde einbringt (15. Juni), dazu Groll gegen Netanyahu 29 aus den Startdaten. Regel Entscheidung (Doc, Kern +30, Neben +15, Rand +5 gegen die eigene Partei, wenn sie dafür stimmt) |
| Regev | führt 2019 und 2020 einen Flügel im Likud, Austritt Juni 2020 (Groll 100), gründet 2023 und holt 22 Sitze, der Likud 8 | Flügel und Groll, nicht die Bildung 2015 |

Echt ging Danon im August 2015 als Botschafter zur UNO (Posten außerhalb des Kabinetts, ET, von dir abgelehnt). Ohne diesen Posten bleibt im Spiel nur der Groll aus den Gesetzen. Mit dem Doc stimmt die Rechnung überein, ein Widerspruch ist das nicht. Problemliste 45 bleibt offen, Gegenprobe Danon und Regev nicht erfüllt.

## Fragen an Pascal

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| EX | Bleibt die Schwelle von 205 bei 40 %? | Mit 25 % fordern im Likud 139 mal Leute Netanyahu heraus (v314 60, echt seit 2015 einmal), gewonnen nur 3. Sa'ar tritt trotzdem fast nie im Dezember 2019 an. Was ihn dort hält, ist nicht die Schwelle, sondern die Regel des Egoisten, Bekanntheit mindestens 80 % der des Chefs (Sa'ar Start 75, Netanyahu 99, nötig 79,2) | Schwelle 40 % lassen. Für Sa'ar 2019 seinen Startwert der Bekanntheit prüfen (im Doc ohne Quelle), das ist eine Datenfrage, kein Mechanismus |
| EZ | Mit welchem Maß vergleicht ein Mitglied einer alten Liste sie mit der besten Teilliste? | Bisher die alte Liste nur nach Kosten, die Teilliste voll. Damit zerbricht die Vereinte Liste an der zweiten Wahl fast immer, meist geht Hadash. Mit gleichem Maß bricht sie nie (v322, v323), auch nicht dort, wo sie echt brach | Gleiches Maß nach Kosten, als Berichtigung 256 schon im Standard (alt mit KT_TEIL_MASS=alt). Dazu Problemliste 51 für die echten Gründe (Ta'al, Ra'am). Willst du das anders, ist es ein Schalter |
| FA | Den alten Faktor für Verdruss in Block 3 abschalten, weil das Wählermodell den Verdruss schon enthält? | Sonst rechnen die Parteien die Folgen einer Vereinigung oder eines Bruchs doppelt. Gemessen v328 auf v327 (KT_AN=verdruss_einfach), nicht im Band 10 statt 11, Rotation 8 statt 7, Regierung ohne Likud 4 wie vorher, Vereinte Liste hält weiter (eine Liste an Wahl 4 in 35 statt 33), arabische Beteiligung an Wahl 3 bis 5 49,8, 48,5, 51,1 (v327 51,2, 53,8, 53,5), Dauer 1138 s | Ja, in den Standard. Wenig Wirkung, aber die doppelte Zählung ist ein Fehler |
| FB | Woran soll Kulanu 2018 bis 2019 verlieren? | Ohne den Verlust gibt es kein Patt. Spur Lauf 1 bis März 2019. Kahlon steht bei 57 bis 60 (Start 55), die Ministerbilanz kostet ihn zusammen nur 0,2 Punkte, weil der Druck der Kennzahlen seines Ressorts (Finanzen, darunter die Hälfte von Wohnen) nur von 0,045 auf 0,057 steigt. Die andere Hälfte von Wohnen liegt bei Bau, und Bau hält im Spiel der Likud, nicht Kulanu (Problemliste 47, echt Galant von Kulanu) | Zuerst 47 klären (Rangfolge Bau 9,0 gegen Inneres 3,0 in den Daten der Gesetze). Dann prüfen, ob die Kennzahl Wohnen 2015 bis 2018 im Spiel wie echt steigt, Quelle Preisindex Wohnungen des Statistikamts. Kein neuer Mechanismus |
| EY | Gilt 252 auch, wenn die Partei, die das Anliegen vorn hat, damit gescheitert ist? | Levy hat das Anliegen Lebenshaltungskosten. Kulanu hat es als Kernachse und hat Sitze, also darf sie nach 252 nicht gründen. Echt gründete sie Gesher im Januar 2019, als Kulanu mit den Wohnkosten als gescheitert galt | Erst Problemliste 48 lösen (sie muss 2016 überhaupt gehen). Danach messen, ob Kulanu 2018 im Spiel noch stark ist. Ist es das, liegt der Fehler bei Kulanu, nicht bei 252. Bis dahin bleibt 252 wie entschieden |
