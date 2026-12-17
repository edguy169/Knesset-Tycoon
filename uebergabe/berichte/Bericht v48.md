# Bericht v48 (17. Dezember 2026, Folgeauftrag zu Bericht v47)

**Stand für den Großlauf.** Ja, der neue Standard (358 bis 360, Lagerbindung aus). Alle 12 festen Tests grün im Gesamtlauf. Empfehlung, der Großlauf läuft auf dem neuen Standard, nicht mit Lagerbindung. Keine Stufe der Lagerbindung erreicht den Zielrahmen, jede ist beim Likud schlechter als der Standard, und Blau-Weiß und die zwei größten bleiben auch dort weit unter dem Ziel.

| | |
| --- | --- |
| Zweig | fable |
| Standard | Commit 3bcbfa6 (358 bis 360), gemessen als v634/v635 (gleich) und v646/v647 (mit Spur der Listenverhandlung) |
| Messungen | Standard v634/v635 und v646/v647 (mit Spur), L 2/3 v650/v651 (v640 nur Auskunft, vor der Berichtigung), L 1/3 v652/v653, L 1/2 v654/v655, L 2/3 mit β 2 v656/v657, Kopien /tmp/s500 bis s505 |
| Nächste Nummer | doc_aenderungen 362, Fragen FCG, Problemliste 139, Bericht v49 |

## Zieltabelle

| Punkt | Ziel | neuer Standard v634 / v635 | beste Stufe Lagerbindung L 1/3 v652 / v653 | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | ab 29 | 33 / 30 / 29 / 31,5 / 32 | 31 / 29 / 28,5 / 30,5 / 27,5 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 | 0 von 72 | 0 | 8 | 0 |
| zwei größte an den Wahlen 2019 bis 2022 (Mitte) | ab 62 | 52 | 50 | 70 / 65 / 69 |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | ab 62 | 51 / 48 / 48 | 49,5 / 45 / 45 | 70 / 65 / 69 |
| Blau-Weiß (Gantz mit Yesh Atid) an den Wahlen | ab 30 | 20 | 20 | 35 |
| Partei Gantz an den festen Tagen 2019a / 2019b / 2020 | ab 30 | 17 / 9 / 18 | 18 / 11 / 17 | 35 / 33 / 33 |
| Netanyahu verliert oder tritt aus | 0 | 0 | 0 | 0 |
| Startwahl Block 60 bis 62, jede Liste auf einen Sitz, Likud / Kulanu % | wie v590/v591 | 69, 66 von 72, 23,81 / 7,63 | 70, 67 von 72, 23,76 / 7,62 | 61, 23,76 / 7,61 |
| nicht im Band | wie v590/v591 (8 / 11) | 11 / 11 | 13 / 13 | |
| Absurdes | ok | ok / ok | je 1 rot | |
| feste Tests | 12 grün | 12 grün | 12 grün | |

Erreicht ist der Likud (Standard). Offen bleiben Blau-Weiß und die zwei größten, mit und ohne Lagerbindung.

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

### 2d Messung L 1/2 (v654 Startwert 0, v655 Startwert 100, s503)

| Punkt | Standard v634 / v635 | L 1/2 v654 / v655 | Ziel | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0 / 100) | 33 / 30 / 29 / 31,5 / 32 und 33 / 31 / 31 / 31,5 / 30,5 | 30 / 28 / 28 / 28,5 / 27 und 30 / 29 / 28 / 29 / 28 | ab 29 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 | 0 von 72 | 17 von 72 | 0 | 0 |
| zwei größte an den Wahlen 2019 bis 2022 | 52 (45 bis 58) | 50 (42 bis 56) | ab 62 | |
| Gantz mit Yesh Atid an den Wahlen | 20 in 93 von 173 | 21 in 88 von 154 | ab 30 | 35 |
| Arbeitspartei, Yesh Atid, Meretz, Liste mit Gantz an den Wahlen (Mitte) | 9 / 16 / 8 / 15 | 8 / 19 / 8 / 17 | | |
| Säkulares Zentrum bis 2022, Punkte im Milieu (Arbeitspartei, Meretz, Gantz und Yesh Atid) | −11,0 / −4,5 / +16,8 | −14,1 / −7,5 / +22,6 | | |
| Startwahl Block, jede Liste auf einen Sitz, Likud / Kulanu % | 69 von 72, 66 von 72, 23,81 / 7,63 | 69 von 72, 66 von 72, 23,76 / 7,59 | | 23,76 / 7,61 |
| nicht im Band | 11 / 11 | 11 / 10 | wie Standard | |
| Absurdes | ok / ok | ok / 1 rot (keine Regierung 2015) | ok | |
| test_richtung | grün | grün, Meretz 3,57 % | grün | |

### 2e Verlauf über L

| Punkt | L 0 (Standard) | L 1/3 | L 1/2 | L 2/3 | Ziel |
| --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a (Startwert 0) | 33 | 31 | 30 | 26,5 | ab 29 |
| Likud Mitte 2022 (Startwert 0) | 32 | 27,5 | 27 | 24,5 | ab 29 |
| Likud unter 12 (72 Läufe) | 0 | 8 | 17 | 28 | 0 |
| zwei größte an den Wahlen | 52 | 50 | 50 | 47 | ab 62 |
| Gantz mit Yesh Atid an den Wahlen | 20 | 20 | 21 | 22 | ab 30 |
| Säkulares Zentrum zu Gantz und Yesh Atid (Punkte im Milieu) | +16,8 | +17,1 | +22,6 | +22,0 | |
| Kulanu Mitte 2019a / 2020 | 6 / 6 | 6 / 8 | 7 / 8 | 10 / 11 | 4 / dann im Likud |
| Startwahl, Band, Absurdes, test_richtung | gut | gut, Band 13, Absurdes je 1 rot | gut | Absurdes je 2 rot, test_richtung rot | |

Wohin der Likud je Milieu bis 2022 geht (Punkte der Stimmen im Land, milieu_empf.py)

| Milieu | Standard | L 1/3 | L 2/3 |
| --- | --- | --- | --- |
| Traditionelle | Likud +4,3, Kulanu −3,8 | Likud +3,8, Kulanu −2,8 | Likud +2,4, Kulanu −0,4, Abspaltungen +1,0, Lager JH −1,4 |
| Russischsprachige | Likud −3,0, YB +1,4, Abspaltungen +0,7 | Likud −3,5, YB +2,1 | Likud −3,4, Abspaltungen +1,3, YB +0,6 |
| Säkulares Zentrum | Links −3,3, Mitte +2,2 | Links −3,8, Mitte +3,1 | Links −3,3, Mitte +2,0, Kulanu +0,6 |
| Säkulare Peripherie | Likud +2,0, YB −1,1 | Likud +1,5, YB −0,9 | Likud +1,4, YB −2,0, Kulanu +0,6, Abspaltungen +0,8 |

Haredim. Band der Haredim wie im Standard (Mitte 13 bis 14, echt 16 bis 18). Shas und UTJ ändern sich mit L kaum (UTJ 5 bis 6, Shas 7 bis 9, Haredim Mitte 12,5 bis 14), pragmatische Ultraorthodoxe gehen über den Lageranteil nicht merklich zu anderen Parteien. Ursache für UTJ weiter offen (Problemliste 136).

### 2f Zerlegung, welcher Teil des Nutzens die Wähler wo hält (L 2/3)

Probe am Wahltag (lager_probe.py, Lauf nachgerechnet in s501), Anteile wie gerechnet, ohne Lageranteil, ohne Bonus für das Amt, ohne Bindung.

| Lauf, Wahl | Milieu | Liste | gerechnet | ohne Lageranteil | ohne Amt | ohne Bindung |
| --- | --- | --- | --- | --- | --- | --- |
| 3, Juli 2019 | Land | Likud | 16,4 | 20,2 | 14,9 | 9,1 |
| | Land | Kulanu | 9,3 | 5,5 | 10,4 | 10,7 |
| | Land | Partei Gantz | 9,1 | 5,3 | 8,8 | 12,8 |
| | Traditionelle | Likud | 43,9 | 55,3 | 39,5 | 22,3 |
| | Traditionelle | Kulanu | 18,3 | 8,6 | 19,9 | 21,6 |
| | Säkulares Zentrum | Partei Gantz | 28,1 | 16,4 | 25,0 | 36,6 |
| | Säkulares Zentrum | Yesh Atid | 19,2 | 26,7 | 21,4 | 14,0 |
| 0, November 2020 | Land | Likud mit YB | 18,7 | 25,9 | 18,1 | 11,2 |
| | Land | Kulanu mit neuer Partei | 16,0 | 8,3 | 16,1 | 19,4 |
| | Traditionelle | Likud mit YB | 31,3 | 46,1 | 29,5 | 13,7 |
| | Traditionelle | Kulanu mit neuer Partei | 31,5 | 14,4 | 31,3 | 34,9 |
| | Säkulares Zentrum | Partei Gantz | 34,8 | 22,0 | 31,9 | 41,7 |

Befund
- Der Lageranteil gibt den kleineren Parteien des Lagers die Bindung der größten. Bei den Traditionellen bekommt Kulanu so die Bindung an den Likud, der Likud verliert dort 11 bis 15 Punkte im Milieu und im Land 4 bis 7. Gantz gewinnt im Säkularen Zentrum ebenso 12 Punkte im Milieu, aber auf Kosten von Yesh Atid, das im selben Lager steht. Die Summe von Gantz und Yesh Atid wächst dadurch kaum, die Arbeitspartei verliert mehr an beide (Abschnitt 2e).
- Der Bonus für das Amt bewegt in beiden Proben je Liste 0,1 bis 1,9 Punkte im Land. Er ist das einzige Gegengewicht, das Wähler im Lager zur führenden Liste zieht, und bei β 1 zu klein gegen den Lageranteil.
- Die Lager sind nach 198, 203 und 206 an etwa jeder sechsten Wahl schief. An den Wahlen 2019 bis 2022 in v652 führen Yisrael Beiteinu (6), JH (4) oder Kulanu (3) das andere Lager, Gantz steht in 16 von 97 Wahlen im Lager des Likud (nach den Positionen liegt Gantz dem Likud nahe, 206 nennt 0,16). Dort bekommt Gantz den Lageranteil des Likud und nicht den der Arbeitspartei. Die Lager sind entschieden (206), ich rolle sie nicht neu auf, sie wirken mit der Lagerbindung aber stärker als beim Bonus für das Amt.

Mechanismus nach Doc. Das Doc nennt für das Sammeln im Lager die Koordination auf den Kandidaten für das Amt (176, der Effekt des Herausforderers geht überproportional an die führende Liste des eigenen Lagers). Mit Lagerbindung trennt die Bindung die Parteien im Lager kaum noch, dann muss diese Koordination das Sammeln tragen. Gebaut ist dafür nichts Neues, β ist freigegeben. Gemessen wird L 2/3 mit β 2 (eigene Eichung, s504, v656/v657).

### 2g L 2/3 mit β 2 (s504, eigene Eichung, v656 Startwert 0)

| Punkt | Standard v634 | L 2/3 v650 | L 2/3 mit β 2 v656 | Ziel |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | 33 / 30 / 29 / 31,5 / 32 | 26,5 / 26 / 26 / 25 / 24,5 | 28 / 29 / 24,5 / 25 / 24 | ab 29 |
| Likud unter 12 | 0 von 36 | 13 von 36 | 23 von 36 | 0 |
| zwei größte an den Wahlen | 52 | 48 | 52 (42 bis 62) | ab 62 |
| Gantz mit Yesh Atid an den Wahlen | 20 | 23 | 26 (17 bis 31) | ab 30 |
| Startwahl jede Liste auf einen Sitz | 33 von 36 | 35 von 36 | 29 von 36 | |
| test_richtung | grün | rot | rot, 4 Abweichungen, Meretz 2,4 % | grün |

Befund. β 2 sammelt die Mitte (Blau-Weiß 26, in jeder zehnten Wahl über 30), der Likud bricht aber weiter ein (23 von 36 Läufen unter 12), und test_richtung wird deutlich rot. Nicht empfohlen. Mit dem Gegenlauf (v657, Startwert 100) über 72 Läufe Likud unter 12 in 43, Blau-Weiß an den Wahlen 27 (19 bis 31) in 103 von 177 Wahlen, zwei größte 53 (44 bis 64). Die Spur ohne Lagerbindung (v646/v647) ist gleich v634/v635 (Blau-Weiß 20 in 93 von 173, zwei größte 52).

### 2h Listenverhandlung Yesh Atid mit Gantz (Spur KT_SPUR_LISTE, bestes Angebot je Wahl, Mitte je Teil)

| Teil | Standard v646 | L 1/3 | L 1/2 | L 2/3 | L 2/3 mit β 2 |
| --- | --- | --- | --- | --- | --- |
| Sitze | +5,1 | +6,5 | +8,9 | +8,1 | +12,0 |
| Spitze und Rang | +0,7 | −4,2 | −6,6 | −6,0 | −1,4 |
| Summe | +34,5 | +21,5 | +29,7 | +26,3 | +33,3 |
| Summe positiv | 60 von 68 | 148 von 176 | 111 von 127 | 109 von 128 | 63 von 67 |
| gemeinsame Liste an den Wahlen | 93 von 173 (Standard v634/v635) | 108 von 194 | 88 von 154 | 82 von 157 | 45 von 88 |

Befund. Für Yesh Atid lohnt die Liste mit Gantz in 84 bis 94 % der Wahlen, mit und ohne Lagerbindung. Die gemeinsame Liste steht trotzdem nur an gut der Hälfte der Wahlen. Die Lücke liegt also nicht an der Summe von Yesh Atid, sondern an der anderen Seite der Verhandlung (Gantz, Zugeständnisse, Versuch schon verbraucht nach 177). Das ist unabhängig von der Lagerbindung und Problemliste 138.


## 3. Abschluss

### 3a Gesamtlauf der festen Tests

| Stand | Ergebnis |
| --- | --- |
| neuer Standard (Kopie s505 des Zweigs, ohne Schalter) | alle 12 grün, test_richtung Meretz 3,62 % |
| beste Stufe der Lagerbindung, L 1/3 (s502, KT_AN=lagerbindung KT_LAGER_ANTEIL=0.3333) | alle 12 grün, Meretz 3,60 % |
| L 1/2 und L 2/3 (nur test_richtung) | L 1/2 grün (3,57 %), L 2/3 rot (Nationalreligiöse kompromisslos), L 2/3 mit β 2 rot (4 Abweichungen, Meretz 2,4 %) |

Kein Test gelockert, keiner hängt an einem alten Wert.

### 3b Empfehlung

Großlauf auf dem neuen Standard. Die Lagerbindung bleibt hinter ihrem Schalter, ich empfehle sie nicht.

Warum, mit den Zahlen aus 2e und 2f. Der Lageranteil gibt jede Bindung an alle Parteien des Lagers weiter, nicht nur an Gantz. Im rechten Lager hält Kulanu damit die Bindung des Likud, im linken Lager teilen sich Gantz und Yesh Atid den Gewinn. Die Summe der Mitte wächst kaum (Blau-Weiß 20 bis 22), der Likud verliert mit jeder Stufe mehr (unter 12 in 8, 17 und 28 von 72 Läufen). Das Gegengewicht nach Doc, die Koordination auf den Kandidaten für das Amt, bringt bei β 1 zu wenig und zerlegt bei β 2 den Likud und test_richtung.

### Frage FCG

Worum es im Spiel geht. Die Lagerbindung (Bindung vor allem an das Lager) macht das rechte Lager brüchig, ohne die Mitte groß zu machen.

Vorschlag. 361 nicht in den Standard, Schalter und Daten bleiben für spätere Messungen. Blau-Weiß und die zwei größten nicht weiter über die Bindung angehen. Offen als nächster Punkt ist die Seite Gantz in der Listenverhandlung (Problemliste 138), ohne die gemeinsame Liste an jeder Wahl kommt Blau-Weiß auch mit mehr Wählern nicht über 30.
