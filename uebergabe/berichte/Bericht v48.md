# Bericht v48 (17. Dezember 2026, Folgeauftrag zu Bericht v47)

**Stand für den Großlauf.** STAND

| | |
| --- | --- |
| Zweig | fable |
| Standard | Commit 3bcbfa6 (358 bis 360), gemessen als v634/v635 (gleich) und v646/v647 (mit Spur der Listenverhandlung) |
| Messungen | MESSUNGEN |
| Nächste Nummer | NUMMERN |

## Zieltabelle

ZIELTABELLE

## 1. Entscheidungen zu v47 im Standard

| Punkt | Umsetzung |
| --- | --- |
| Bindung mal 2,67 mit eigener Eichung (358) | kern/waehler.py BIND_STANDARD 2,67, kern/modell.py ebenso, Daten des Kandidaten jetzt in daten/vg_fluegel_gegen.json und daten/eich_wahltag_gegen.json, alte Daten als _bf1 |
| FCD (359) | Bonus für das Amt bei Prinzipientreuen und Kompromisslosen 0,25 ohne Schalter (kern/waehler.py AMT_PRINZ_STD, AMT_KOMPR_STD), die Gewichte der Kandidaten bleiben 1, 0,5 und 0,25 |
| FCE (360) | 356 ohne Schalter an, aus nur zum Messen mit KT_AUS=kern_mitglieder |
| 354 | bleibt Standard |
| 350, 353, 355, 357 | bleiben hinter ihren Schaltern |

Gleichheit. Lauf 0 des neuen Standards ohne Schalter ist bis auf die Rechenzeit gleich v634 Lauf 0. test_richtung (Meretz 3,62 %) und test_land grün.
