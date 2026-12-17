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

## 2. Lagerbindung (361, Vorschlag hinter KT_AN=lagerbindung, KT_LAGER_ANTEIL)

### 2a Bau

| Teil | Umsetzung |
| --- | --- |
| Bindung im Nutzen | kern/modell.py lager_mix, je Gruppe und Flügel nach der Obergrenze (1 minus L) mal Bindung an die Partei plus L mal höchste Bindung an eine Partei desselben Lagers. Ebenso in der Aufteilung zwischen den Räten (dort mit der Bindung der besten Partei je Liste) |
| Lager | kern/waehler.py _lager_p_setzen in amt_setzen, aus den Lagern der Listen bei der Wahl des Regierungschefs (198, 203, 345). Liste ohne Lager (etwa Klientel) ohne Lageranteil, ohne zwei Lager gar keiner |
| Partei auf keiner Liste (neu gegründet, Probe bei der Gründung) | Lager nach dem Abstand der Positionen zu den beiden Führenden wie in 198, aufgelöste Parteien (ohne Chef) ohne Lager. Berichtigung während der Runde, in der ersten Fassung bekamen neue Parteien den Lageranteil erst auf einer Liste, Gantz wurde dadurch seltener gegründet (v640, nur Auskunft) |
| Bilanz, gemeinsame Liste | unverändert |
| Eichung | je Stufe Startbindung (eich_bindung.py beta_fest schreiben) und 8 Runden Wahltag in eigener Kopie, Startwahl danach wie im Standard (Block 69 von 72 in 60 bis 62 bei L 2/3, Likud 23,74 %, Kulanu 7,59 %) |
| Messspur | KT_SPUR_LISTE=1, Teile der Summe von Yesh Atid für die Liste mit Gantz (kern/vt/block3.py, nur Messung), Lager an jeder Wahl in lauf.py (lager_wahl) |

### 2b Messung L 2/3 (v650 Startwert 0, v651 Startwert 100, s501)

| Punkt | Standard v634 / v635 | L 2/3 v650 / v651 | Ziel | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33 / 30 / 29 / 31,5 / 32 | 26,5 / 26 / 26 / 25 / 24,5 | ab 29 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 | 0 von 72 | 28 von 72 | 0 | 0 |
| zwei größte an den Wahlen 2019 bis 2022 | 52 (45 bis 58) | 47 (39 bis 56) | ab 62 | 70 / 65 / 69 |
| Gantz mit Yesh Atid an den Wahlen | 20 in 93 von 173 Wahlen | 22 in 82 von 157 | ab 30 | 35 |
| Liste mit Gantz insgesamt an den Wahlen | 15 | 17 | | |
| Startwahl Block, jede Liste auf einen Sitz | 69 von 72, 66 von 72 | 69 von 72 in 60 bis 62, 65 von 72 | | |
| nicht im Band | 11 / 11 | 13 / 16 | wie Standard | |
| Absurdes | ok / ok | je 2 rot (Likud unter 10 vor 2019, Likud geht in einer anderen Partei auf, keine Regierung 2015) | ok | |
| test_richtung | grün, Meretz 3,62 % | rot, Nationalreligiöse kompromisslos Jüdisches Heim 40,1 vor Tkuma 34,3 (Entscheidung AR verlangt Tkuma vorn oder gleichauf), Meretz 3,53 % | grün | |

### 2c Messung L 1/3 (v652 Startwert 0, v653 Startwert 100, s502)

| Punkt | Standard v634 / v635 | L 1/3 v652 / v653 | Ziel | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0 / 100) | 33 / 30 / 29 / 31,5 / 32 und 33 / 31 / 31 / 31,5 / 30,5 | 31 / 29 / 28,5 / 30,5 / 27,5 und 31 / 29 / 28,5 / 28,5 / 28,5 | ab 29 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 | 0 von 72 | 8 von 72 | 0 | 0 |
| zwei größte an den Wahlen 2019 bis 2022 | 52 (45 bis 58) | 50 (42 bis 56) | ab 62 | |
| Gantz mit Yesh Atid an den Wahlen | 20 in 93 von 173 | 20 in 108 von 194 | ab 30 | 35 |
| Arbeitspartei, Yesh Atid, Meretz, Liste mit Gantz an den Wahlen (Mitte) | 9 / 16 / 8 / 15 | 10 / 17 / 8 / 16,5 | | |
| Säkulares Zentrum bis 2022, Punkte im Milieu (Arbeitspartei, Meretz, Gantz und Yesh Atid) | −11,0 / −4,5 / +16,8 | −9,0 / −7,6 / +17,1 | | |
| Startwahl Block, jede Liste auf einen Sitz, Likud / Kulanu % | 69 von 72, 66 von 72, 23,81 / 7,63 | 70 von 72, 67 von 72, 23,76 / 7,62 | | 23,76 / 7,61 |
| nicht im Band | 11 / 11 | 13 / 13 | wie Standard | |
| Absurdes | ok / ok | je 1 rot (arabische Liste als Partner des Likud, keine Regierung 2015) | ok | |
| test_richtung | grün | grün, Meretz 3,60 % | grün | |
