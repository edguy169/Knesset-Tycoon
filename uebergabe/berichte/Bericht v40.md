# Bericht v40 (14. Dezember 2026, Folgeauftrag zu Bericht v38, nach Großlauf 1, wird nach jedem Schritt fortgeschrieben)

**Stand für den Großlauf.** Commit d0e656e auf fable (Spielcode wie gemessen in v443 und v444). Standard an sind 297, 299, 300, 301, 303, 304, 306, 307, 308 (FAO 1), 309, 310, 311, abschaltbar mit KT_AUS. Aus und nur mit KT_AN wählbar sind reg_chance, enthaltung_traegt (FAO 2, nein), kandidat_junior (FAP, nein), yaalon_chance, kleine_ministerien, klein_relativ. Großlauf 2 braucht keinen Schalter mehr (FAO 1 ist Standard, KT_AN bleibt leer). Dauer v443 1856 s (mit festen Tests nebenher) und v444 1692 s für je 36 Läufe auf zwei Prozessen, Rechenzeit je Lauf 90,1 und 90,7 s, also wie Großlauf 1 (dort 73.304 s Rechenzeit für 300 Läufe, etwa 244 s je Lauf auf Pascals Rechner bei 12 Prozessen). Ab hier keine Änderung am Spiel bis zum Ergebnis von Großlauf 2.

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v38 (nur das Absurde, kein Band, keine neuen Mechanismen). Nachtrag 1 zu v37 ist in Bericht v39 erledigt |
| Werkzeuge | wie Bericht v38. Neu, lauf.py schreibt buendnis_log (je Anschluss und Fusion Lager und Abstand zum Zeitpunkt), kern/buendnis.py gibt mit KT_DBG_ANSCHL=1 je geprüftem Paar Summe, Lager, Gespräch und Abstand aus (nur Ausgabe) |
| Nächste Nummer | doc_aenderungen 312, Fragen ab FAR, Problemliste ab 92 |

## Schritt 1, FAO 1 im Standard

308, Schalter KT_AUS=aufgedeckt_ja. Feste Tests grün (12).

## Befund, Großlauf 1 lässt sich hier nicht genau nachrechnen

Derselbe Commit da57595 mit KT_AN=aufgedeckt_ja und PYTHONHASHSEED=0 gibt hier (Linux, Python 3.13.18 und 3.14.6, numpy 2.5) die Wahl 2015 gleich, die erste Wahl ab 2019 schon anders (Lauf 41 und 6 ab November 2019, Lauf 28 ab Juni 2020). Auch PYTHONUTF8=1 wie im Starter ändert nichts. Die Läufe sind auf demselben Rechner bitgleich, über Betriebssysteme hinweg nicht, vermutlich wegen kleiner Unterschiede in den mathematischen Funktionen, die der chaotische Verlauf vergrößert. Für die Zerlegung nehme ich deshalb gleichartige Fälle aus meinen eigenen Messungen (v439, v440), die hier genau nachrechenbar sind.

## Schritt 2, Anschluss an eine andere Partei

### b. Zerlegung (Werkzeug KT_DBG_ANSCHL, Summe a der kleineren, b der größeren Partei, ja ab 0, Gegenangebot von −15 bis 0)

| Fall | Auslöser | a, b | Eigenständigkeit | Lager nach Wählermischung, politisch | Gespräch nach Doc (Fenster 50 je Kernachse, Bindeglied) | Weg |
| --- | --- | --- | --- | --- | --- | --- |
| v440 Lauf 12, YB zum Jüdischen Heim, Dezember 2019 | YB 3,84 %, Chance zu scheitern 30 % | −14,7 und 8,5 | 44,5 | 0,24, beide Lager 0 | nein, Religion 120 auseinander (Gewichte 3 und 2) | Gegenangebot, das Heim gibt 10 mal Ämtergewicht ab, YB kommt über 0. Mit dem Likud lag YB bei −6,9 und 8,0, gewählt wird nach der vollen Summe |
| v439 Lauf 29, YB zu Tkuma, Oktober 2020 | YB 0,71 %, Chance zu scheitern 97 % | −13,7 und 10,1 | 36,3 | 0,03, beide Lager 1 | nein, Religion 145 auseinander, für beide Kernachse, ohne Bindeglied | Gegenangebot |
| v440 Lauf 25, Likud zu Yesh Atid, Oktober 2026 | Likud 1,82 %, Chance zu scheitern 68 % | −4,0 und 5,1 | 41,7 | 0,26, beide Lager 0 | nein, Sicherheit 61 auseinander (Gewichte 3 und 2) | Gegenangebot. Awoda lag ebenso im Bereich (−7,4 und 11,9), ebenfalls ohne Gespräch nach Doc |
| v440 Lauf 27, Likud zu Partei Gantz, Dezember 2026 | Likud 8,38 %, Chance zu scheitern 16 % | −14,8 und 43,2 | 13,8 | 0,08, beide Lager 0 | ja, auf den Kernachsen Sicherheit 39 und Nation 30 auseinander | Gegenangebot, bleibt auch mit 309 möglich |

Was den Anschluss auslöst. Immer der Bedeutungsverlust mit Not an der Hürde (Doc Befund 115). Der Wert der Sitze dominiert, weil der drohende Verlust an der Hürde doppelt zählt. Die Inhalte zählen gegen das Alleinbleiben nur als Kosten und sind auf −20 begrenzt (doppelt beim Anschluss), das Lager nur mit −10 (Doc, Nähe macht billiger, aber nicht lohnend). Beziehungswert und Groll habe ich nicht einzeln zerlegt, die Ausgabe fasst sie mit dem Lager zusammen. Am Ende entscheidet das Gegenangebot, die größere Partei will und gibt nach, die kleinere kommt von knapp unter −15 über 0.

Lager. Beide Lagerbegriffe des Spiels halten den Likud und Yesh Atid, Awoda oder die Partei Gantz in diesen Fällen im selben Lager. Nach der Wählermischung ist das Verhältnis positiv (0,08 bis 0,26), politisch (198) führen die Partei des Ministerpräsidenten und die stärkste Partei außerhalb seiner Koalition die Lager, ein Likud mit 2 bis 8 % ordnet sich nach seinen Positionen dem näheren zu. Ein festes rechtes Lager kennt das Spiel nicht.

Steht das so im Doc. Der Auslöser ja. Die Prüfung des Gesprächs gilt im Code nur beim Ereignis Listen, das Doc verlangt sie in der Not an der Hürde, und der Bedeutungsverlust setzt diese Not voraus. Das ist die Abweichung, berichtigt in 309.

Schwäche des Likud. Ja, sie ist die Ursache. Ohne Not an der Hürde gibt es keinen Anschluss. In den 15 Läufen des Großlaufs mit einem Anschluss des Likud außerhalb des rechten Lagers hatte der Likud bei der Wahl davor in 10 Läufen 5 bis 15 Sitze, in 8 Läufen hatten sich vorher Parteien vom Likud abgespalten (Partei Netanyahu, Regev, Barkat und andere), in zwei Läufen (121, 127) brach er nach 27 und 34 Sitzen in den Umfragen ein. Das ist Problemliste 67 und 79 (Abspaltungen, fehlende Bündelung), kein Fehler im Anschluss selbst.

### c. Berichtigung und Frage

| Nr | Was | Art |
| --- | --- | --- |
| 309 | Anschluss und Fusion nur nach einem Gespräch nach der Regel der Not an der Hürde (Fenster 50 je Kernachse, über 50 auf einer Achse, die für beide Kernachse ist, kein Gespräch) | Berichtigung nach dem Doc, Standard, KT_AUS=anschluss_gespraech |
| kein Lager | das Lager wie bei Listen in Not („nur innerhalb eines Lagers“) habe ich nicht übernommen. Es steht im Doc nur für Listen, und in allen vier Fällen sagten beide Lagerbegriffe gleiches Lager, es hätte nichts verhindert | keine Frage nötig, die Messung ist ohne Fall |

## Schritt 3, Erweiterung und Bildung einer Minderheit

Die Läufe 166, 202, 12 und 211 des Großlaufs lassen sich hier nicht nachrechnen (siehe Befund oben). In meinen Messungen seit v431 (8 mal 36 Läufe) gibt es die Vereinte Liste mit Likud, JH, Bennett oder YB nur einmal (v434 Lauf 35, über die Nachverhandlung). Geprüft habe ich deshalb die Wege im Code gegen die Nachverhandlung.

| Prüfung der Nachverhandlung | Erweiterung | Bildung einer Minderheit |
| --- | --- | --- |
| Vergleich mit der Alternative (304, FAN 1) | fehlte. Die Alternative ist das Weiterregieren, gezählt hat jede Summe über 0. Lauf 1, Oktober 2015, der Likud bewertete die Erweiterung um die Vereinte Liste mit 36,2 gegen 116,8 für das Weiterregieren. Berichtigt in 310 | vorhanden, die Alternative ist die Neuwahl (0), wie in der Bildung jeder Regierung |
| alte Partner rechnen ihre Summe mit dem Neuen, unter −15 keine Option | vorhanden (dasselbe Verfahren) | strenger, jeder Partner muss ja sagen, jeder Tolerierer auch (Entscheidung V) |
| Ärger der Wähler in der Summe | vorhanden (summe mit allen Partnern) | vorhanden, Tolerierer zählen halb (tolq) |
| Liste als Ganzes (297) | vorhanden (aerger_sitze) | vorhanden |
| Ja-Grenze für aufgedeckte Partner (FAO 1) | entfällt | fehlte, galt nur bei den Mehrheitsoptionen. Berichtigt in 311 |

Mit 310 liegen in Lauf 1 Vereinte Liste, Zionistische Union und Meretz bei −80,6, −76,5 und −22,6, Yisrael Beiteinu bei +13,5, die Erweiterung um YB kommt im April 2016 (echt Mai 2016). Für die Bildung einer Minderheit mit der Vereinten Liste als Partner von Bennett, Likud oder YB habe ich keine fehlende Prüfung gefunden. Dort entscheidet allein die Summe der Partner (Ärger, Beziehungswert durch 5, Inhalte). Ob das die Fälle 202 und 12 erklärt, zeigt erst die Messung (Prüfpunkt) und Großlauf 2.

## Schritt 2 d und 3 c, Gegenproben (v443, v444, Standard mit 308 bis 311)

| Gegenprobe | v443 (Startwerte 0) | v444 (Startwerte 100) | Ergebnis |
| --- | --- | --- | --- |
| Kulanu schließt sich weiter dem Likud an | 5 | 9 | ok |
| kleine Parteien gehen weiter in verwandten auf | 68 Anschlüsse (YB zum Likud 12, Kulanu zum Likud 5, Partei Gantz zu Kulanu 4, Awoda zu Yesh Atid 3, Meretz zur Awoda 2) | 63 (YB zum Likud 13, Kulanu zum Likud 9, Partei Gantz zur Awoda 3) | ok, v439 90 und v440 76 |
| Likud nie außerhalb des rechten Lagers | 0 (nur Kulanu) | 0 (Tkuma, Partei Netanyahu) | ok |
| YB nie in einer religiösen Partei | 0 | 0 | ok |
| Ra'am allein als Partner bleibt möglich | 0 | 0 | Weg unverändert. Ra'am kam im Großlauf in allen 6 Läufen über die Bildung einer Regierung in die Regierung, die 309 bis 311 nicht berühren (311 nur Optionen mit Tolerierern). Ra'am tritt hier 2021 nur in 2 und 3 Läufen allein an, vorher (v431) 2 Läufe als Partner |
| Band nicht schlechter | 8 (v439 9) | 11 (v440 9) | zusammen 19 gegen 18. Die Mitten sind gleich (Likud 2021 22,0 und 21,4, 2022 20,5 und 21,5, rechts 2022 58,0 und 55,0), neu außerhalb in v444 sind Likud 2021 und 2022 und rechts 2022 am 90 %-Quantil (29,0, 31,0, 63,0 gegen echt 30, 32, 64). Das untere Quantil des Likud steigt (2022 10,6 und 13,1 gegen 7,5 und 12,8), weil er sich nicht mehr anderen Parteien anschließt |
| feste Tests | grün (12) | | ok |

## Schritt 5, Abschlussmessung

| Messung | Band außerhalb | Prüfpunkte Absurdes | Minderheiten (Auskunft) | Wahlen je Lauf | Dauer, Rechenzeit je Lauf |
| --- | --- | --- | --- | --- | --- |
| v443, Startwerte 0 | 8 | ok (alle 7 bei 0) | 76 Regierungen mit Tolerierer, über 2 Jahre 4, längste 1456 Tage | 6,11 | 1856 s (mit festen Tests nebenher), 90,1 s |
| v444, Startwerte 100 | 11 | ok (alle 7 bei 0) | 63, Mitte 238 Tage, über 1 Jahr 38 %, über 2 Jahre 14 %, längste 1771 Tage (Lauf 15) | 6,44 | 1692 s, 90,7 s |

Die Abschlussmessung ist grün nach Punkt 4 b, alle Prüfpunkte sind in beiden Sätzen ok. Außerhalb des Bands bleiben dieselben Werte wie im Großlauf (Likud 2019a bis 2022, arabisch 2019a bis 2026, Mittepartei), in v444 dazu rechts 2022, in v443 Wahlen 2019 bis 2022 (9 Läufe mit einer Wahl).

Auskunft. Yisrael Beiteinu geht weiter oft im Likud auf (v443 12, v444 13 von 36 Läufen, Großlauf 69 Fälle), echt trat YB seit 1999 immer an, 2013 als gemeinsame Liste mit dem Likud. Das ist kein Prüfpunkt, steht als Problemliste 91.

## Schritt 4 a, Prüfpunkte Absurdes (parallel)

Neue Fälle in tests/verlauf/auswertung.py, alle Fälle sind Prüfpunkte mit Grenze 0 (NEIN ab einem Lauf), dazu die Zeile „Prüfpunkte Absurdes ok oder NEIN“. Der Fall „arabische Liste als Partner von Likud, JH, Bennett oder YB“ prüft jede Regierung in regierung_bw, also auch Erweiterung und Minderheit, er zählt die 4 Läufe aus dem Befund schon (12, 166, 202, 211). Der Likud-Fall nimmt das politische Lager aus dem neuen Protokoll buendnis_log, in Läufen ohne Protokoll eine Liste der Parteien außerhalb des rechten Lagers.

| Prüfpunkt | Großlauf 1 (300) | v439 | v440 |
| --- | --- | --- | --- |
| arabische Liste als Partner von Likud, JH, Bennett oder YB | 4 NEIN | 0 | 0 |
| Tkuma, RZ oder Otzma als Tolerierer mit arabischer Liste | 0 | 1 NEIN | 0 |
| Partei Netanyahu mit Hadash oder Balad | 0 | 0 | 0 |
| keine Regierung aus der Wahl 2015 bei Block ab 61 | 0 (mit FAO 1) | 1 NEIN (ohne FAO 1) | 0 |
| Likud unter 10 Sitzen vor 2019 | 0 | 0 | 0 |
| Likud schließt sich einer Partei außerhalb des rechten Lagers an | 15 NEIN | 0 | 2 NEIN |
| YB geht in einer religiösen Partei auf | 30 NEIN | 2 NEIN | 1 NEIN |

Auskunft Großlauf 1. Der Likud schließt sich an Kulanu 17, Yesh Atid 8, Partei Netanyahu 4, Partei Gantz 4, Awoda 3 und weitere. Wahlen ohne Liste mit dem Likud 2021 5, 2022 8, 2023 19, 2024 18, 2025 23, 2026 26, ohne Likud bei der Wahl 2026 in 32 Läufen. YB geht in 161 von 300 Läufen in einer anderen Partei auf (Likud 69, Jüdisches Heim 19, Kulanu 12, Partei Bennett 12, Tkuma 11).
