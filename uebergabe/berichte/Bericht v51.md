# Bericht v51 (18. Dezember 2026, Folgeauftrag zu Bericht v50)

**Stand für den Großlauf.** Nein. Der Likud ist im Rahmen, Blau-Weiß nicht (19 an den Wahlen statt ab 30), die zwei größten auch nicht. Keine Eichung der Bindung hält beide Teile des Zielrahmens zugleich, die Bindung bleibt beim Faktor 2,67. Neuer Standard ist 366 und 367 (Entscheidungen FCL, FCM). Vorschlag 370 (Frage FCP) hebt beide Großen. Feste Tests 12 grün. Offen Fragen FCO, FCP.

| | |
| --- | --- |
| Zweig | fable |
| Standard | 366 und 367 im Standard (Commit 8fe76fe), Code mit 369 und 370 (ohne Schalter ohne Wirkung) Commit a3b60de, Schlussmessung v686/v687 |
| Messungen | v678/v679 (A), v680/v681 (B), v682/v683 (370), v684/v685 (370 mit A), v686/v687 (Standard), v688/v689 (362 und 364), Proben wechsel_probe, amt_probe, Spur v675 Lauf 28 |
| Nächste Nummer | Änderung 371, Frage FCQ, Problemliste 147, Bericht v52 |

## Zieltabelle

| Punkt | Ziel | Standard vorher v672/v673 | Standard jetzt v686/v687 (366, 367) | 370 v682/v683 | im Rahmen (Standard) |
| --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | ab 29 | 33,5 / 30 / 31 / 30,5 / 30,5 | 33 / 31 / 31 / 32 / 30,5 | 34 / 31 / 32 / 33 / 32 | ja |
| Likud Mitte (Startwert 100) | ab 29 | 33 / 30,5 / 31 / 31,5 / 30,5 | 34 / 31 / 31 / 31,5 / 31 | 35 / 32 / 33 / 33,5 / 32,5 | ja |
| Likud unter 12 (72 Läufe) | 0 | 1 (2023) | 1 (2026) | 1 (2024) | knapp nein |
| Netanyahu verliert oder geht | nie | nie | nie | nie | ja |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | ab 62 | 50 / 48 / 46 | 51,5 / 47 / 47 | 55 / 47,5 / 51 | nein |
| Blau-Weiß an den Wahlen 2019 bis 2022 | ab 30 | 18 | 19 | 21 | nein |
| Lieberman 2015 bis 2018 in der Regierung | echt Mai 2016 | 1 von 36 | 54 von 72 | | ja |
| Startwahl, nicht im Band, Absurdes | wie v590/v591 | 69 von 72, 11 / 12, ok | 69 von 72, 13 / 13, ok | 71 von 72, 12 / 12, zweite Wahl 2015 in 2 von 4 knappen | ja (Band 1 bis 2 Werte schlechter) |
| feste Tests | 12 grün | 12 grün | 12 grün (s525, Commit a3b60de) | | ja |

## 0. Entscheidungen umgesetzt

| Punkt | Umsetzung |
| --- | --- |
| FCM (367) | Standard, Messschalter KT_AUS=ki_konsens |
| FCL (366) | Standard, Messschalter KT_AUS=erw_rang |
| v675 Lauf 28 | zerlegt (368). Am 4. Januar 2021 verurteilt, Regev wird Chefin, am selben Tag begnadigt, Vorsitz bleibt bei Regev. Treue als Person nach der Wahl 2021 von 73 auf 62 (354), Herausforderung im Juni 2023 verloren (44,9 zu 55,1), Treue weg, Dezember 2024 Wechsel zu Kulanu (Groll 96, Alternative). Jeder Schritt folgt dem Doc, Regelfrage FCO (gestellt 0:40) |
| betroffene feste Tests | test_neue_rechte, test_abspaltung, test_verlauf_kurz, test_versagen grün (s519) |

## 1. Bindung an echten Wechseln eichen

### 1a Quellen

| Größe | echt | Quelle |
| --- | --- | --- |
| Likud-Wähler 2015, Absicht März 2019 | 67 % Likud, 9 % Blau-Weiß, 5 % Neue Rechte, 2 % Kulanu (Rest unentschieden oder andere) | Panels für Maariv, 1. März 2019, 1.046 Befragte |
| Wähler der Zionistischen Union 2015, Wahl 2019 | 50 % Blau-Weiß, 28 % Arbeitspartei | INES 2019 (nach Yokota, AJAMES 39) |
| Wähler der Arbeitspartei 2015 | Mehrheit 2019 bis 2020 für Blau-Weiß | Shamir und Rahat, The Elections in Israel 2019 bis 2021 |
| Kulanu-Wähler | 2019 von 10 auf 4 Sitze, nach der Fusion mit dem Likud im September 2019 eher Blau-Weiß als Likud | Times of Israel |
| Likud-Wähler nach Religiosität 2015 | säkular 34,9, traditionell 29,5, traditionell religiös 21,6, religiös 12,4, ultraorthodox 1,7 % | INES 2015 (Oxford Research Encyclopedia, Electoral Choice and Religion: Israel) |
| Kulanu-Wähler nach Religiosität 2015 | säkular 43,2, traditionell 39,2, traditionell religiös 16,2, religiös 1,4 % | ebenda |
| Likud-Wähler nach Religiosität 2021 | säkular 34, traditionell nicht religiös 30, traditionell religiös 18 % | INES März 2021 nach JPPI |
| Traditionelle 2020 | nicht religiös Likud 47, Blau-Weiß 39 %, religiös Likud 55, Blau-Weiß 22 % | INES März 2021 nach JPPI |
| Selbsteinstufung Januar 2019 | traditionell religiös rechts 71, Mitte-rechts 14, Mitte 8,5 %, traditionell nicht religiös rechts 46, Mitte-rechts 23, Mitte 17, Mitte-links 7, links 3 % | IDI Wahlumfrage 1/2019 |

Wechselquoten nach Religiosität gibt es in den gefundenen Quellen nicht. Die Eichung nutzt deshalb (1) die Treue der Likud-Wähler (Panels, ohne Unentschiedene etwa 80 %, an Blau-Weiß etwa 11 %), (2) den Weg der Union zu Blau-Weiß (INES 50 zu 28), (3) die Anteile bei den Traditionellen 2020 (JPPI) und (4) die über 2015 und 2021 fast gleiche Zusammensetzung der Likud-Wähler (die Hälfte traditionell).

### 1b Wechsel im Spiel (Standard mit 366 und 367, s519, 12 Läufe, wechsel_probe.py, Absicht am Wahltag ohne Zufall)

Das Modell führt keine einzelnen Wähler. Wechsel zeigen sich als Änderung der Anteile je Gruppe (Milieu und Anteil) von der Startwahl 2015 zur ersten Wahl ab 2019 und im Verlauf der Bindung (Anteil an der Obergrenze, Mittel über die Flügel).

| Gruppe | Likud | Union/Arbeitspartei | Kulanu | Yesh Atid allein | Blau-Weiß | Bindung Likud (Anteil an der Obergrenze) |
| --- | --- | --- | --- | --- | --- | --- |
| Traditionelle pragmatisch (45 %) | 23 → 47 | 25 → 10 | 22 → 11 | 11 → 0 | 0 → 13 | 0,99 → 0,84 |
| Traditionelle prinzipientreu (42 %) | 53 → 73 | 15 → 13 | 18 → 2 | | 0 → 0 | 0,81 → 0,74 |
| Traditionelle kompromisslos (13 %) | 72 → 77 | 15 → 13 | 3 → 0 | | 0 → 0 | 0,81 → 0,75 |
| Säkulare Peripherie pragmatisch | 12 → 32 | 47 → 18 | 23 → 10 | 10 → 0 | 0 → 20 | 0,87 → 0,70 |
| Säkulare Peripherie prinzipientreu | 18 → 48 | 16 → 12 | 15 → 1 | | 0 → 0 | 0,85 → 0,66 |
| Säkulares Zentrum pragmatisch | 6 → 5 | 58 → 36 | 5 → 3 | 17 → 0 | 0 → 36 | 0,16 → 0,15 |
| Säkulares Zentrum prinzipientreu | 7 → 1 | 48 → 30 | | 27 → 0 | 0 → 45 | 0,16 → 0,15 |
| Russischsprachige pragmatisch | 46 → 33 | 15 → 7 | 10 → 9 | 14 → 0 | 0 → 20 | 0,68 → 0,76 |
| Russischsprachige prinzipientreu | 57 → 23 | 5 → 1 | 3 → 2 | 15 → 0 | 0 → 17 | 0,60 → 0,66 |

Blau-Weiß umfasst Partei Gantz mit oder ohne Yesh Atid, Yesh Atid allein nur ohne Gantz.

Befund
- Bei den Traditionellen und in der Peripherie geht im Spiel fast der ganze Zerfall von Kulanu und ein Teil der Union zum Likud, nicht zu Blau-Weiß. Prinzipientreue Traditionelle 2015 Likud 53, Kulanu 18, 2019 Likud 73, Kulanu 2, Blau-Weiß 0. Echt verlor der Likud an Blau-Weiß etwa jeden neunten Wähler und Blau-Weiß bekam die Hälfte der Union.
- Die Bindung an den Likud fällt bei den Traditionellen von 0,81 auf 0,74 (prinzipientreu), bleibt also hoch, die der neuen Partei Gantz ist 0. Mit Faktor 2,67 und Obergrenze 80 wiegt das für Prinzipientreue rund 1,4 im Nutzen, mehr als jeder andere Teil.
- Bei Russischsprachigen und im Säkularen Zentrum stimmen die Wege in der Richtung (Likud verliert an Blau-Weiß und Yisrael Beiteinu, die Union zur Hälfte an Blau-Weiß).

### 1c Eichung der Bindung je Anteil (369, KT_BIND_ANT, je Satz eigene Startbindung und 8 Runden Versatz am Wahltag)

Gebaut als drei Faktoren je Anteil (pragmatisch, prinzipientreu, kompromisslos) statt 2,67 für alle (kern/modell.py BIND_ANT, bind_ant, wirkt im Nutzen, in der Aufteilung zwischen den Räten und im Zweig ohne Flügel). Ohne KT_BIND_ANT gleich dem Standard.

| Satz | pragmatisch / prinzipientreu / kompromisslos | Gedanke |
| --- | --- | --- |
| A | 2,67 / 1,0 / 2,67 | die prinzipientreuen Traditionellen lösen sich vom Likud |
| B | 1,5 / 1,5 / 4,0 | Mitte locker, harter Kern fester |
| C | Vorschlag 370 auf dem Standard (Punkt 2) | |

### 1d Messung

| Punkt | Standard v672/v673 | A v678/v679 | B v680/v681 | Ziel |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33,5 / 30 / 31 / 30,5 / 30,5 | 28 / 27 / 27 / 27,5 / 25 | 30 / 28 / 27,5 / 29 / 27 | ab 29 |
| Likud Mitte (Startwert 100) | 33 / 30,5 / 31 / 31,5 / 30,5 | 27,5 / 26,5 / 25,5 / 26 / 25 | 29 / 28 / 27 / 27 / 26,5 | ab 29 |
| Likud unter 12 (72 Läufe) | 1 | 16 | 4 | 0 |
| Netanyahu verliert oder geht | nie | 1 Lauf | nie | nie |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | 50 / 48 / 46 | 46 / 42 / 42 | 47 / 43,5 / 43 | ab 62 |
| Blau-Weiß an den Wahlen (gemeinsame Liste) | 18 in 99 von 175 | 21 in 100 von 165 | 21 in 96 von 169 | ab 30 |
| Traditionelle Blau-Weiß / Likud | 4,7 / 61,5 | 9,8 / 49,0 | 10,1 / 51,2 | echt 22 bis 39 / 47 bis 55 |
| Säkulare Peripherie Blau-Weiß / Likud | 5,5 / 42,9 | 13,6 / 37,4 | 12,3 / 38,8 | |
| Startwahl Likud / Kulanu 2015, Block 60 bis 62 | 23,81 / 7,63, 69 von 72 | 24,09 / 7,68, 69 von 72 | 23,90 / 7,64, 71 von 72 | 23,76 / 7,61 |
| Startwahl, jede Liste auf einen Sitz | 66 von 72 | 59 von 72 | 64 von 72 | wie Standard |
| Absurdes | ok | Wahl bis Mitte 2018 bei Block ab 61 zu oft, Netanyahu geht 1 | Wahl bis Mitte 2018 zu oft, Regierung ohne Likud 2 und 2 | ok |
| nicht im Band | 11 / 12 | 8 / 11 | 11 / 10 | wie Standard |

Befund. Beide Sätze holen die Traditionellen in die Nähe der Quellen (Likud 49 bis 51 wie echt 47 bis 55), Blau-Weiß steigt auf 21. Aber beide werfen den Likud aus dem Rahmen (Mitte unter 29, Abstürze 16 und 4) und machen die Startjahre schlechter (frühe Neuwahl bei knapper Mehrheit). Blau-Weiß bleibt bei den Traditionellen mit 10 % weit unter echt, die frei werdenden Wähler gehen auch zur Arbeitspartei, zu Kulanu und nach rechts. Damit schafft die Eichung der Bindung allein beides nicht zugleich, weiter nach Punkt 2. Nicht Standard.

## 2. Was echt die Likud-Wähler hielt und die anderen ziehen ließ

### 2a Zerlegung (aus v49 3c, v50 1c und 1b oben)

| Teil | echt 2019 | Modell |
| --- | --- | --- |
| Bindung | Likud-Wähler zu etwa 80 % treu, Union-Wähler zur Hälfte zu Blau-Weiß | die Bindung hält beide Seiten gleich fest (Arbeitspartei bei den Säkularen wie der Likud bei den Traditionellen). Schwächer gemacht (1c) verliert der Likud genauso wie die Union |
| Bonus für das Amt | Gantz war ab Februar 2019 in Umfragen gleichauf mit Netanyahu (beide etwa 30 bis 35), Wähler der Arbeitspartei wechselten zum Herausforderer | Gantz führt das andere Lager, bekommt aber nur 40 bis 72 % der Chance Netanyahus, und die Arbeitspartei behält im selben Lager 24 bis 47 % (Koordination 176, Sitze hoch 3 durch die Summe im Lager) |
| Kandidat | Netanyahu und Gantz beide sehr bekannt | Gantz Bekanntheit 90, Ansehen 68, bringt Blau-Weiß im Land etwa 2 Punkte (v50) |
| Kerninteressen | | mit 367 Blau-Weiß +1 Sitz |
| Positionen | | an den Quellen geprüft, ohne Wirkung (v50) |

Bonus für das Amt am Tag der ersten Wahl ab 2019 (Standard, s519, amt_probe.py)

| Lauf | Chance Likud / Gantz / Arbeitspartei | Knappheit | Führende |
| --- | --- | --- | --- |
| 0 | 0,81 / 0,72 / 0,24 | 0,91 | Likud, Gantz |
| 1 | 0,94 / 0,61 / 0,34 | 0,71 | Likud, Gantz |
| 2 | 0,83 / 0,50 / 0,47 | 0,79 | Likud, Gantz |
| 3 | 0,87 / 0,66 / 0,31 | 0,90 | Likud, Gantz |
| 4 | 0,92 / 0,41 / 0,47 (führt) | 0,64 | Likud, Arbeitspartei |

Warum der Bonus Blau-Weiß nur 0,5 bis 0,8 Punkte bringt, dem Likud 4 bis 4,6
- Im Lager des Likud ist der Likud fast allein groß (Chance 0,81 bis 0,94), im anderen Lager teilen sich Gantz und die Arbeitspartei den Bonus. Was Gantz bekommt, bekommt die Arbeitspartei zur Hälfte bis fast gleich, der Abstand zwischen beiden ist klein, die Wähler bleiben.
- Der Bonus zählt je Anteil wie der Kandidat (pragmatisch 1, prinzipientreu und kompromisslos 0,25, 359). Bei den Traditionellen wählen die Prinzipientreuen also kaum strategisch.
- Der Likud steht in den großen Gruppen (Traditionelle, Peripherie) nahe 50 %, dort verschiebt derselbe Zuschlag am meisten. Blau-Weiß steht dort bei 5 bis 15 %.

### 2b Vorschlag 370, nur die Führenden der Lager bekommen den Bonus (Frage FCP, Schalter KT_AN=amt_fuehrende)

Doc (Wahl des Regierungschefs). Wähler stärken im eigenen Lager die Partei, die den Ministerpräsidenten stellen kann, Kandidaten für das Amt sind die Führenden der Lager (206). Bisher bekommt jede Liste eines Lagers einen Teil der Chance (176). Mit 370 bekommen nur die beiden Führenden Chance 1 (mal Knappheit), alle anderen 0. Gilt für alle Parteien, auch im Lager des Likud (Jüdisches Heim, Kulanu, Yisrael Beiteinu bekommen nichts mehr). Eichung nur Versatz am Wahltag (s522, 8 Runden).

| Punkt | Standard v672/v673 | 370 v682/v683 | Ziel |
| --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33,5 / 30 / 31 / 30,5 / 30,5 | 34 / 31 / 32 / 33 / 32 | ab 29 |
| Likud Mitte (Startwert 100) | 33 / 30,5 / 31 / 31,5 / 30,5 | 35 / 32 / 33 / 33,5 / 32,5 | ab 29 |
| Likud unter 12 (72 Läufe) | 1 (2023) | 1 (2024) | 0 |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | 50 / 48 / 46 | 55 / 47,5 / 51 | ab 62 |
| zwei größte an den Wahlen | 51 | 54 | |
| Blau-Weiß an den Wahlen (gemeinsame Liste) | 18 in 99 von 175 | 21 in 110 von 182 | ab 30 |
| erste Wahl ab 2019 Blau-Weiß / Arbeitspartei / Likud | 18 / 16 / 32 | 21 / 11 / 34 | echt 35 / 6 / 35 |
| Traditionelle Blau-Weiß / Likud | 4,7 / 61,5 | 7,5 / 63,0 | 22 bis 39 / 47 bis 55 |
| Startwahl Block 60 bis 62, jede Liste auf einen Sitz | 69 / 66 von 72 | 71 / 70 von 72 | |
| Absurdes | ok | v682 zweite Wahl 2015 bei Block 60 in 2 von 4 Läufen (Grenze ein Drittel), Regierung ohne Likud 1 und 2 | ok |
| nicht im Band | 11 / 12 | 12 / 12 | wie Standard |

Befund 370. Beide Großen wachsen, Blau-Weiß auf 21 (die Arbeitspartei fällt von 16 auf 11), der Likud auf 34, die zwei größten an den Wahlen auf 54. Der Likud bleibt im Rahmen. Blau-Weiß bleibt unter 30, weil die Traditionellen nicht folgen (7,5 %). Kleine Verschlechterung bei Absurdes (zweite Wahl 2015 in 2 von 4 knappen Startwahlen in v682).

### 2c 370 zusammen mit Satz A (s523, v684/v685, Startbindung und Versatz am Wahltag geeicht)

| Punkt | 370 allein v682/v683 | 370 und A v684/v685 |
| --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0 / 100) | 34 / 31 / 32 / 33 / 32, 35 / 32 / 33 / 33,5 / 32,5 | 30,5 / 29 / 29 / 29 / 29, 31 / 28,5 / 29 / 29 / 29 |
| Likud unter 12 | 1 | 2 |
| Netanyahu verlässt den Likud | nie | 2 Läufe |
| zwei größte 2019a / 2019b / 2020 | 55 / 47,5 / 51 | 47 / 44 / 44 |
| Blau-Weiß an den Wahlen | 21 | 19 |
| Traditionelle Blau-Weiß / Likud | 7,5 / 63,0 | 7,1 / 53,5 |
| nicht im Band | 12 / 12 | 8 / 6 |
| Startwahl jede Liste auf einen Sitz | 70 von 72 | 63 von 72, frühe Neuwahl bei Block ab 61 zu oft |

Befund. Mit der schwächeren Bindung der Prinzipientreuen fällt der Likud an die Grenze 29, Blau-Weiß gewinnt nichts dazu. Verworfen.

## 3. Abschluss

### 3a Standard

In den Standard kommen nur 366 und 367 (von Pascal entschieden). Keine Eichung der Bindung hält beide Teile des Zielrahmens (1d, 2c), der Faktor bleibt 2,67 für alle Anteile. 370 bleibt Vorschlag hinter dem Schalter bis zur Entscheidung FCP.

Schlussmessung des neuen Standards (v686/v687, s519). Likud 33 / 31 / 31 / 32 / 30,5 (Startwert 0), ein Absturz 2026, zwei größte 51,5 / 47 / 47, Blau-Weiß an den Wahlen 19 in 85 von 163, Traditionelle Blau-Weiß 6,0 und Likud 62,1, Lieberman tritt 2015 bis 2018 in 54 von 72 Läufen in die Regierung ein, Ya'alon tritt in 3 aus. Nicht im Band 13 / 13 statt 11 / 12 (neu Likud 2020 knapp unter der Grenze von 90 %, Ultraorthodoxe 2021).

### 3b 362 und 364 auf dem neuen Stand (v688/v689, s524, Versatz am Wahltag neu geeicht)

| Punkt | Standard v686/v687 | 362+364 v688/v689 |
| --- | --- | --- |
| Likud Mitte 2019a bis 2022 (Startwert 0) | 33 / 31 / 31 / 32 / 30,5 | 33 / 32 / 31 / 31,5 / 32 |
| Likud unter 12 | 1 | 3 |
| Regierung ohne Likud | 0 / 0 | 1 / 1 |
| Blau-Weiß an den Wahlen | 19 | 18 |
| zwei größte 2019a / 2019b / 2020 | 51,5 / 47 / 47 | 51 / 48 / 47,5 |
| Gantz im Lager des Likud | nicht gemessen | 14 von 157 |
| nicht im Band | 13 / 13 | 11 / 13 |

Empfehlung zu FCJ und FCH. Beide hinter dem Schalter lassen. Auf dem neuen Stand verlieren sie ihren Vorteil (3 statt 1 Absturz, in v49 waren es 0 statt 1), Blau-Weiß sinkt um einen Sitz.

### 3c Feste Tests

Betroffene Testdateien nach 366 und 367 (test_neue_rechte, test_abspaltung, test_verlauf_kurz, test_versagen) grün, ein Gesamtlauf am Ende auf Commit a3b60de (s525, fest2.sh), alle 12 grün. Kein Test gelockert.

### 3d Fragen

| Frage | Worum es geht | Vorschlag |
| --- | --- | --- |
| FCO (gestellt 0:40) | Ein Chef, der den Vorsitz nur durch die Sperre verloren hat, bekommt ihn bei der Begnadigung nicht zurück (v675 Lauf 28) | er kehrt bei der Begnadigung sofort in den Vorsitz zurück, mit seiner alten Treue (wie 337), der Nachfolger bekommt Groll wie bei einer gebrochenen Zusage. Als Schalter bauen und messen |
| FCP (gestellt 3:30) | Bonus für das Amt nur für die beiden Führenden der Lager (370) | ja |
| FCJ, FCH | 362 und 364 | hinter dem Schalter lassen |

### 3e Wie weiter mit Blau-Weiß

Mit Bindung, Positionen, Kandidat, Kerninteressen und Bonus für das Amt kommt Blau-Weiß im besten Fall auf 21. Die Lücke liegt bei den Traditionellen (echt 22 bis 39 %, im Spiel 6 bis 10 %). Wird ihre Bindung schwächer, gehen sie nicht zu Blau-Weiß, sondern zur Arbeitspartei, zu Kulanu und nach rechts, und der Likud fällt aus dem Rahmen. Echt gingen sie zu einem neuen Herausforderer, der in Umfragen gleichauf mit Netanyahu lag. Im Spiel startet Gantz bei 12 bis 17 Sitzen und kommt nie in diese Lage. Nächster Hebel wäre der Start der Partei Gantz (Neuheitsbonus, Sichtbarkeit, Zeitpunkt der Gründung), das ist eine eigene Runde.

## Quellen

- Panels für Maariv, 1. März 2019, nach Knesset Jeremy (https://knessetjeremy.com/2019/03/02/maariv-poll-blue-white-35-likud-29-hadash-taal-11-utj-7-url-7-right-religious-bloc-63/)
- Yokota, AJAMES 39, nach INES 2019 (https://www.jstage.jst.go.jp/article/ajames/39/2/39_33/_pdf/-char/en)
- Shamir und Rahat, The Elections in Israel 2019 bis 2021 (Routledge 2022)
- Times of Israel, For both major parties it isn't about winning (https://www.timesofisrael.com/for-both-major-parties-it-isnt-about-winning-its-about-staying-in-the-ring/)
- Oxford Research Encyclopedia, Electoral Choice and Religion: Israel, INES 2015
- JPPI, Masortim and Masortiyut in Israel, INES März 2021 (https://jppi.org.il/en/%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%AA%D7%99%D7%9D/s/3.1.3/)
- IDI, Wahlumfrage 1/2019 (https://en.idi.org.il/media/12148/election-survey_1-2019_eng.pdf)
