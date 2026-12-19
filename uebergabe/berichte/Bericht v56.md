# Bericht v56 (19. Dezember 2026, Folgeauftrag zu Bericht v55)

**Stand für den Großlauf.** Nein. Der Gesamtlauf G3 (G1 mit 386 und 387) bringt das Duell zum größten Teil zurück (Blau-Weiß 28 statt 21, zwei größte an der ersten Wahl ab 2019 58 statt 52) und die echte erste Regierung 2015 (52 von 72 statt 17 von 71, test_spiel_2015 grün). Der Likud liegt an zwei bis drei von fünf Wahlen knapp unter 29 (27 bis 28), Blau-Weiß knapp unter 30. Alle 12 festen Tests sind auf G3 grün, test_richtung grün.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert (366, 367, 370, 371) |
| Neu hinter Schaltern | 386 Sperre gegen den Ministerpräsidenten ab der Ermittlung (KT_AN=sperre_ermittlung, Ergänzung zu 364), 387 Ärger außerhalb der Zielmilieus halb (KT_AN=aerger_ziel, Frage FDC) |
| Entscheidungen eingetragen | FCX und FDA (Doc-Text zu 381, Otzma voll), FCZ (384 in den Gesamtlauf), FCY nein, FDB nicht jetzt |
| Messungen (eigene Eichung, 72 Läufe) | G1 aus v55 (v756/v760, 71 Läufe), G1 mit 386 (s558, v761/v762), G3 Gesamtlauf G1 mit 386 und 387 (s559, Eichung aus s558, 387 wirkt nicht auf die Eichung, v763/v764) |
| Proben | sperren2019.py, bonus_wahl.py, duell_beta.py, duell_stand.py, regierung2015.sh (test_spiel_2015 je Stand), bildung55_dump.py und bildung55_teile.py (Zerlegung der Bildung 2015) |
| Nächste Nummer | Änderung 388, Frage FDD, Problemliste 174, Bericht v57 |

Gesamtlauf heißt 378, Paket (375 mit 364), 353, 381 (Otzma voll nach FDA), 382 Sicherheit 2,67, 384, Neuheitsbonus 2,3, dazu 386 und 387.

## Zieltabelle (Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022, Startwert 0 und 100)

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl ab 2019 | zwei größte an den Tagen 2019a bis 2022 | Blau-Weiß | Traditionelle Likud / Blau-Weiß | Säkulares Zentrum Likud / Blau-Weiß / Arbeitspartei / Meretz | Band | Absurdes | erste Regierung 2015 echt (Läufe / test_spiel_2015) | test_richtung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | 70 / 65 / 69 / 47 / 56 | ab 30 (35) | 47 bis 55 / 22 bis 39 % | Tel Aviv 2019 Likud 19, Blau-Weiß 46, Meretz 9 % | 12 / 12 | ok | Mehrheit / ab 11 von 20 | grün |
| G1 (v55) | 29 / 28 / 27 / 28 / 26 und 29 / 29 / 28 / 27 / 27 | 3 | 52 / 48 / 47 | 49 / 46 / 47 / 45 / 46 | 21 | 49,2 / 16 | 9,1 / 46 / 15 / 22 | 9 / 9 | ok / NEIN (1) | 17 von 71 / 7 | grün |
| G1 mit 386 | 30 / 29,5 / 29 / 29 / 29 und 31 / 30 / 29 / 30 / 29,5 | 1 | 56,5 / 52 / 52 | 50 / 49 / 49 / 47 / 47 | 22 | 50,6 / 16,4 | 10,2 / 50,5 / 14,1 / 23,1 | 10 / 6 | ok / NEIN (1) | 17 von 72 / nicht gemessen | grün |
| **G3 Gesamtlauf mit 386 und 387** | 28 / 27,1 / 27 / 28,9 / 28,9 und 30 / 29,5 / 27 / 28 / 28 | 2 | 58 / 54,5 / 54 | 51 / 49 / 49 / 49 / 49 | **28** | 49,6 / 19,9 | 4,2 / 56,5 / 14,1 / 23,4 | 7 / 11 | ok / NEIN (1) | **52 von 72 / 16 von 20** | grün |

Weitere Punkte G3. Startwahl ok (Block 60 bis 62, jede Liste auf einen Sitz in 71 von 72). Netanyahu verliert oder geht nie (0 von 72). Kulanu allein an der ersten Wahl ab 2019 Mitte 4,5 (echt 4, nur 18 Läufe allein, sonst auf gemeinsamer Liste). Otzma ohne Sitz 2019a 14 und 14 von 36 (Grenze 9). Wahl vor Mitte 2018 bei Block ab 61 in 15 und 16 von 33 (v55 11 bis 17). Gantz erste Umfrage allein 14 (Anker 12 bis 15), Höchstwert allein im ersten halben Jahr 32 (Anker 19 bis 24, über 24 in 52 von 69). Band verfehlt bei Likud 2019a und 2020, rechter Block 2020 und 2022, Haredim 2019 und 2020 (14 statt 16).

## 1 Warum die Sperren 2019 fehlten (386)

a) G1, erste Wahl ab 2019 (71 Läufe).

| Verfahren gegen Netanyahu an dieser Wahl | Läufe | Sperren | Bonus |
| --- | --- | --- | --- |
| Anklage | 33 | aus 364 meist Awoda, Gantz, Yesh Atid, Meretz (Anteil 0,4 bis 0,6) | meist 2,0 bis 2,67 |
| Ankündigung | 9 | dieselben | 1,8 bis 2,67 |
| Ermittlung läuft | 13 | keine aus 364, höchstens Yisrael Beiteinu über Groll (Anteil bis 0,10) | 1,0 |
| eingestellt | 14 | keine | 1,0 |
| keins | 2 | keine | 1,0 |

Sperren insgesamt 107 aus 364, 16 über Groll ab 60. Anteil Mitte 0,10, Bonus Mitte 1,0. Mit Bonus ab 2,0 (27 Läufe) zwei größte 62, Liste Gantz 30, Likud 35, mit Bonus 1,0 (38 Läufe) 50, 15,5, 30.

b) Die Verfahren gegen Netanyahu stehen im Doc nicht als Ereignis mit Datum. Sie laufen über die Altlast (157, 30 % im Jahr, „kein Ereignis mit Datum, die Taten sind Startdaten, den Verlauf entscheidet das Spiel“) und die Stärke der Beweise (196, Einstellung mit 20 %). Der Code rechnet das so, kein Fehler gegen das Doc.

c) Es lag an der Stufe. 364 galt erst ab der Ankündigung. 386 lässt 364 gegen den amtierenden Ministerpräsidenten schon ab der Ermittlung gelten, für jeden Ministerpräsidenten, für Sperre und Lager. Der Abzug in der Bildung (178) bleibt bei der Ankündigung.

d) G1 mit 386 (eigene Eichung, test_richtung grün, Meretz ohne Ausgangswert 3,56 %).

| Wahl ab 2019 | Bonus über 1,0 (G1 → mit 386 → G3) | Bonus ab 2,0 | Bonus Mitte | Anteil der Sperren Mitte |
| --- | --- | --- | --- | --- |
| 1. | 33 → 46 → 43 | 27 → 35 → 37 | 1,0 → 1,97 → 2,03 | 0,10 → 0,43 → 0,45 |
| 2. | 27 → 45 → 47 | 15 → 27 → 37 | 1,0 → 1,84 → 2,05 | 0,00 → 0,40 → 0,45 |
| 3. | 25 → 47 → 39 | 12 → 30 → 31 | 1,0 → 2,02 → 1,99 | 0,10 → 0,44 → 0,44 |
| 4. | 27 → 29 → 30 | 11 → 15 → 20 | 1,0 → 1,67 → 1,18 | 0,13 → 0,36 → 0,24 |
| 5. | 14 → 21 → 30 | 7 → 8 → 18 | 1,0 → 1,32 → 1,74 | 0,12 → 0,28 → 0,38 |

Der Bonus steigt an den ersten drei Wahlen und ist an der vierten schwächer, wie gewollt. Lücke. Auch mit Bonus um 2 bleibt das Duell kleiner als echt. In G3 nach Verfahren an der ersten Wahl ab 2019 Ankündigung oder Anklage (38 Läufe) zwei größte 61, Liste Gantz 24,5, Bonus 2,40. Ermittlung (16) 62,5 / 25 / 2,57. Eingestellt (10) 54,5 / 25 / 1,0. Keins (8) 51,5 / 23,5 / 1,0. Bei den Säkularen im Zentrum hält Meretz 23 % und die Arbeitspartei 14 % (Tel Aviv 2019 Meretz 9 %). Die linken Wähler sammeln sich nicht auf die Liste Gantz (Problemliste 172).

## 2 test_spiel_2015 im Gesamtlauf (Problemliste 171, 387)

a) Je Stand mit eigener Eichung (20 Läufe ohne Zufall am Wahltag, echte Koalition Likud, Kulanu, Jüdisches Heim, Shas, UTJ).

| Stand | echte Koalition | Likud mit ZU und Kulanu | Likud mit ZU und YB | Likud mit YB und JH |
| --- | --- | --- | --- | --- |
| Standard | 17 | 1 | 0 | 1 |
| Paket | 17 | 2 | 0 | 0 |
| Mitte (376) | 17 | 3 | 0 | 0 |
| Mitte mit Paket | 18 | 2 | 0 | 0 |
| Mitte mit Positionen 2,67 | 11 | 2 | 3 | 3 |
| H (378, Paket, Positionen 2,67) | 9 | 9 | 1 | 0 |
| A1 (378, Paket, Sicherheit 2,67) | 7 | 8 | 4 | 1 |
| G1 | 7 | 8 | 4 | 1 |
| G1 ohne 353 / Neuheitsbonus 1,0 / ohne Paket | je 7 | 8 | 4 | 1 |
| G1 ohne Positionen (Eichung von G1) | 8 | 7 | 5 | 0 |
| **G1 mit 387** | **16** | 3 | 0 | 1 |
| Standard mit 387 | 17 | 1 | 0 | 1 |

Zerlegung Lauf 1. Zwischen Standard und G1 unterscheidet sich in den Tabellen der Bildung nur der Wählermix je Liste. Likud 2015 hat in G1 17,8 % Wähler aus dem Säkularen Zentrum statt 7,4 %, weil die Falken ihn wählen (378), dafür weniger Russischsprachige (16,9 statt 23 %). Teil der Bildung ist der Ärger der Wähler. Der Ärger des Likud in der echten Koalition steigt von −24,8 auf −29,6, davon Säkulares Zentrum Identität (Verhältnis zu Ultraorthodoxen und Nationalreligiösen je −1) −2,0 → −4,8, Sache (Positionen der Partner außerhalb der Spanne des Milieus) −3,0 → −7,2. Sein Wert für die echte Koalition in der Sondierung fällt von 131,7 auf 126,9, Likud mit ZU und Kulanu bleibt bei 125 bis 127. Wunschkoalition, Nähe der Partner, Lager, Abzüge, Kosten und Angebote unterscheiden sich nicht.

b) Kein Fehler gegen das Doc, die Regel rechnet den Ärger aller Wähler gleich. Vorschlag 387 (Frage FDC) Ärger der Wähler aus den eigenen Zielmilieus voll, der übrigen halb. G1 mit 387 16 von 20, Standard unverändert 17. In den vollen Läufen (mit Zufall am Wahltag) kommt die echte erste Regierung in G3 52 von 72 mal, in G1 17 von 71 (dort meist Likud mit ZU und Kulanu, 38). Regierung ohne Likud nach 2015 in G3 9 und 4 von 36 (Grenze nicht verletzt).

## 3 Gesamtlauf und Standard

a) G3 siehe Zieltabelle. Zwei größte an den Tagen 51 / 49 / 49 / 49 / 49 gegen echt 70 / 65 / 69 / 47 / 56, an der ersten Wahl ab 2019 58 (48 bis 68). Blau-Weiß 28, bei den Traditionellen 19,9 % (Quelle 22 bis 39), im Säkularen Zentrum 56,5 % (Tel Aviv 46).

| Milieu, erste Wahl ab 2019 | G3 Likud / Blau-Weiß | Quelle |
| --- | --- | --- |
| Traditionelle | 49,6 / 19,9 | 47 bis 55 / 22 bis 39 % |
| Säkulares Zentrum | 4,2 / 56,5 | Tel Aviv Likud 19, Blau-Weiß 46 % |
| Säkulare Peripherie | 37,2 / 32,0 | |
| Russischsprachige | 22,6 / 27,4 | April 2019 Likud 26,7, Blau-Weiß 15,1 % |

b) und c) Nichts in den Standard, der Zielrahmen hält nicht ganz. Likud an 2019b, 2020 und 2021 27 bis 28, Blau-Weiß 28. Die Lücke ist das Duell. Auch mit Bonus 2 bis 2,6 kommt die Liste Gantz an der ersten Wahl nur auf 24 bis 25 und die zwei größten auf 61 bis 62. Die Arbeitspartei und Meretz halten im Säkularen Zentrum zusammen 37 % (echt in Tel Aviv 2019 etwa 15 %), Kulanu und die Rechten halten bei den Traditionellen und der Peripherie zusammen 12 bis 14 %. Frage FDD.

d) Ein Gesamtlauf der festen Tests auf G3 (s559, alle Schalter des Gesamtlaufs mit 386 und 387), 12 von 12 grün, darunter test_spiel_2015 (16 von 20) und test_richtung.

## Fragen

```
FDC 387 Ärger außerhalb der Zielmilieus halb. Bringt die echte erste Regierung 2015 zurück (16 von 20, volle Läufe 52 von 72), Standard unverändert. Vorschlag ja.
FDD Duell zu klein auch mit Bonus 2. Probe (bonus_reichweite.py, 3 Läufe) zeigt, die Liste Gantz steht bei allen gemessenen Milieus und Lagen in der Vorauswahl, der Bonus erreicht also alle. Er wirkt aber bei Prinzipientreuen und Kompromisslosen nur mit 0,25 (359, FCD), voll nur bei Pragmatischen. 359 wurde entschieden, als der Bonus nach der Startwahl immer galt. Seit 375 ist er nur bei Sperren gegen den Ministerpräsidenten hoch, also gerade im Duell. Vorschlag, mit 375 und 386 das Gewicht der Prinzipientreuen auf 0,5 messen (wie vor 359, Kompromisslose bleiben 0,25), eigene Eichung, 72 Läufe. Ziel Liste Gantz an der ersten Wahl ab 2019 über 30, zwei größte über 62, ohne dass der Likud unter 29 fällt.
```

## Abschluss

Commits auf fable bis dem Commit dieses Berichts. Bericht und Problemliste in Drive.
