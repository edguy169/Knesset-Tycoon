# Letzte Nachmeldung zur Eichrunde 1.2 (v3, 1. Januar 2027)

Hol dir zuerst fable neu (git fetch, merge). Danach baue ich an den Regeln nichts mehr um, du kannst fertig eichen. Deine laufenden Versuche, Gantz und Yesh Atid öfter zusammenzubringen, bitte verwerfen, das ist als Regel gelöst (327, 328).

## Berichtigung zu deiner Erklärung für 2023
Die Gesetze gehen nicht aus. 2023 wollen die Milieus des Likud noch rund 40 von 84 Gesetzen ändern. Die Kasse war leer. verhaeltnis() teilte auch Steuersätze durch das Bevölkerungswachstum, das Defizit lief auf 5 bis 9 %, bezahlt() sperrte fast alles (bezahlbare Wunschgesetze 24 im Jahr 2015, 10 in 2023, 4 in 2027), und jedes Defizit über 3 % ärgerte alle Milieus. Nichts um dieses Loch herum eichen.

## Neu im Code
| Nr. | Regel | Stellschraube |
|---|---|---|
| 320 | Steuersätze und Leistungen je Person sinken nicht mehr mit der Bevölkerung, nur Budgets | keine |
| 321 | Wichtigkeit der Achsen mit Gewöhnung (es zählt, ob mehr geschieht als in den letzten Jahren). Gesetze auf der Achse, die dran ist, bringen mehr Freude und mehr Ärger | GRENZE und START in kern/wichtigkeit.py |
| 322 | Nach Anschlägen wechselnde Forderungen statt immer Todesstrafe | keine |
| 323, 326 | Die gewünschte Antwort auf einen Angriff bringt Freude, die falsche Ärger, beides bis vierfach bei einem Überfall | KT_ANTWORT (0,4) |
| 324 | Ab 4 % Defizit ein Sparpaket aus mehreren Schritten, bis das laufende Jahr unter 3 % liegt | keine |
| 325 | Weltkrisen stapeln sich nicht und klingen schneller ab | keine |
| 256 | Gewinn für beschlossene Gesetze von 8 und 4 auf 5 und 2,5 gesenkt, sonst Likud 38 bis 40 | KT_GESETZ_BRINGT |
| 327 | Parteien rechnen die Aussicht auf Platz 1 in eine gemeinsame Liste ein, keine feste Obergrenze mehr, dafür mehr Reibung je weiterer Partei aus demselben Milieu | P1_SD (3), P1_AB (0,1), RIVALE_MEHR (0,5), zum Messen KT_AUS=aussicht |
| 328 | Liste wegen Platz 1, der Wechsel im Amt zwischen Nummer 1 und 2 ist fest vereinbart. Ab Nummer 3 bleiben nur Ressorts | keine |

## Stand gemessen (6 Läufe, Startwerte 1 bis 6, ohne 328, mit 328 in 4 Läufen fast gleich)
| | 1. Wahl nach 2015 | 2. Wahl | 3. Wahl |
|---|---|---|---|
| Likud | 35 (31 bis 40) | 35 (30 bis 40) | 35 (26 bis 44) |
| Größte Gegenliste (ohne arabische Liste) | 23 (18 bis 28) | 21 (16 bis 24) | um 20 |
| Ziel Likud (G13) | 34,5 | 35 | 32 |

Sechs Läufe sind wenig, miss das mit deinen 12 nach.

## Was du noch machst
1. **Alle Ziele auf diesem Stand neu messen** und nur nachstellen, was danebenliegt. Maßstab für den Zweikampf ist G13 (zwei größte Listen 61 / 55 / 53, Likud unter 12 in höchstens 6 % der Läufe). Der Likud soll auch nach oben nicht festkleben, in der 3. Wahl eher 32 als 40.
2. **Otzma wächst mit der Radikalisierung rechts** (Regel von Pascal). Je radikaler die Stimmung rechts, desto mehr Wähler ziehen sie überhaupt in Betracht, vor allem bei den Flügeln der Nationalreligiösen und anderen nationalen Flügeln. Prüfe zuerst, ob Strömung und Flügel das schon leisten. Als allgemeine Regel bauen, nicht für Otzma allein. Ohne Radikalisierung bleibt sie klein.
3. **Kulanu im Zentrum:** 11 % sind in Ordnung, wenn mehr den Zweikampf kostet. Nicht weiter erzwingen.
4. **Größere Demos (281)** bleiben so.
5. **Nicht wieder einführen:** Todesstrafe als Dauerthema, stärkerer Sog, Sonderregeln für einzelne Parteien oder für den Spieler.
6. **Zum Schluss:** wahl_2015, regierung_2015, listen_2015, richtung und spieler_aktionen müssen grün sein. Höchstens 72 Läufe hier, keine GitHub Actions. Den Großlauf ab 300 macht Pascal auf seinem PC, leg ihm dafür das Paket mit packen.py bereit.

Neue Nummern von dir ab 330. Ergebnis auf fable hochladen, kurzer Bericht mit Tabelle vorher und jetzt je Ziel.
