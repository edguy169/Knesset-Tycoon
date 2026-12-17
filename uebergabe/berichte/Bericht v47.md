# Bericht v47 (16. Dezember 2026, Folgeauftrag zu Bericht v46 mit Nachtrag 1)

**Stand für den Großlauf.** STAND

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag Opus zu Bericht v46 v1 und Nachtrag 1 (16. Dezember 2026, Zielrahmen von Pascal festgelegt) |
| Arbeitskopie | /home/claude/knesset-tycoon, Zweig fable |
| Messungen | MESSUNGEN |
| Werkzeuge | /home/claude/werkzeug und uebergabe/diag (neu ziel.sh, herausf.py, spur_auswert.py, sperre_absturz.py, eich_bf.sh) |
| Nächste Nummer | NUMMERN |

## Zielrahmen (Pascal, Nachtrag 1)

ZIELTABELLE

## Berichtigung vorab

| Punkt | Berichtigung |
| --- | --- |
| Gewicht der Bindung | Im Spiel steht es auf 0,9 (Eichung daten/final_v2.json), nicht auf 1,5 wie in Bericht v46 (1,5 ist nur der Rechentest). Die Bindung bewegt den Nutzen höchstens um 0,45, 0,72 und 0,9 (Pragmatische, Prinzipientreue, Kompromisslose). „Verdoppeln“ heißt hier Faktor 2 (0,9 auf 1,8), die Messpunkte 2,0 und 4,0 von 1,5 aus heißen Faktor 1,33 und 2,67 |
| FBV | WAHLEN_VOR_2015 steht für Kulanu schon auf 0, das betrifft nur die Obergrenze der Startbindung. Der Hebel für „wie eine neue Partei abklingen“ ist der Teil des Ausgangswerts, der Neuheitsbonus ist (353) |
| FCA erste Fassung | Die Dauer bis zum Urteil ist seit 193 (CW) 1 bis 10 Jahre, nicht 2 bis 4. Die erste Fassung der Frage stützte sich auf die alte Zeile der Konzeptdatei v338, sie ist zurückgezogen |

## 3. FBU, Herausforderungen im Likud

### 3a Zahlen über 72 Läufe

| Größe | v570/v571 (mit 147) | v590/v591 (ohne 147) |
| --- | --- | --- |
| Herausforderungen im Likud | 73 | 85 |
| davon gegen Netanyahu als amtierenden Chef | 3 (6 mit Spur), alle von Netanyahu gewonnen | 7, alle von Netanyahu gewonnen |
| gegen einen Nachfolger, gewonnen | 20 von 70 | 27 von 78 |
| Netanyahu gesperrt (Verurteilung) | 29 Läufe | 33 Läufe |
| Netanyahu verlässt den Likud | 0 | 2 (beide nach Verurteilung, Begnadigung und verlorener Herausforderung gegen den Nachfolger) |

### 3a Bestandteile der Zustimmung (Spur in 12 Läufen, Mittel über die Gruppen, KT_SPUR_VORSITZ, nur Messung)

Die Spalten sind Lauf, Tag, Chef, Herausforderer, Sieger, erste Runde Herausforderer und Chef in %, Summe Chef und Herausforderer, beim Chef Politikerwert, Nähe, Treue, Bilanz, Bonus Ministerpräsident, Groll, beim Herausforderer Politikerwert und Nähe. Der Politikerwert ist (Bekanntheit plus 3 mal Ansehen) mal 5/4 durch 5, Milieu und Anteil zählen seit AE halb (10 und 5), der Zufall je Gruppe ±5 ist nicht enthalten.

| Lauf | Tag | Chef | Herausf. | Sieger | % H / C | Summe C / H | Wert C | Nähe C | Treue | Bilanz | MP | Groll | Wert H | Nähe H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v590 12 | 2020-07-20 | Netanyahu | Regev | Netanyahu | 40,5 / 59,5 | 108,8 / 86,0 | 76,1 | 17,4 | 16,0 | −7,3 | 0 | 0 | 63,4 | 15,0 |
| v591 33 | 2020-08-03 | Netanyahu | Regev | Netanyahu | 42,1 / 57,9 | 103,3 / 85,6 | 68,7 | 17,1 | 16,3 | −10,8 | 15 | −9,7 | 63,4 | 14,6 |
| v590 26 | 2022-10-03 | Netanyahu | Sa'ar | Netanyahu | 23,8 / 36,4 | 109,7 / 85,4 | 74,5 | 15,5 | 16,5 | −15,0 | 15 | −4,1 | 61,1 | 17,0 |
| v590 20 | 2023-02-06 | Netanyahu | Ya'alon | Netanyahu | 24,0 / 36,6 | 106,8 / 83,5 | 76,5 | 15,6 | 12,7 | 0 | 0 | −4,4 | 64,5 | 12,6 |
| v590 17 | 2023-12-18 | Netanyahu | Regev | Netanyahu | 32,5 / 49,1 | 115,4 / 93,1 | 77,9 | 15,8 | 15,5 | −10,1 | 15 | −4,7 | 77,0 | 16,1 |
| v590 31 | 2026-04-13 | Netanyahu | Sa'ar | Netanyahu | 34,6 / 50,5 | 101,5 / 80,1 | 78,4 | 14,8 | 3,6 | 0 | 0 | 0 | 63,9 | 16,2 |
| v590 0 | 2026-04-20 | Netanyahu | Danilovich | Netanyahu | 25,2 / 37,8 | 113,1 / 89,8 | 87,1 | 14,1 | 7,5 | 0 | 0 | −1,1 | 77,4 | 12,4 |
| v591 12 | 2021-08-09 | Regev (nach Sperre Netanyahus) | Netanyahu (begnadigt) | Regev | 49,0 / 51,0 | 100,7 / 97,2 | 79,2 | 14,4 | 0 | 0 | 0 | 0 | 80,4 | 16,8 |
| v591 17 | 2026-02-23 | Ya'alon (nach Sperre) | Netanyahu | Ya'alon (Gleichstand) | 50,0 / 50,0 | 105,3 / 106,3 | 72,1 | 12,2 | 1,7 | −0,8 | 15 | −0,8 | 84,4 | 16,0 |
| v591 19 | 2021-08-23 | Katz (nach Sperre) | Netanyahu | Netanyahu | 31,9 / 25,1 | 88,3 / 102,1 | 58,7 | 16,9 | 0 | −8,0 | 15 | 0 | 79,6 | 16,0 |
| v590 21 | 2025-11-10 | Katz (nach Sperre) | Netanyahu | Netanyahu | 39,3 / 35,7 | 92,3 / 97,2 | 59,2 | 15,8 | 0 | 0 | 15 | −2,9 | 78,5 | 12,7 |

### 3b Befund

| Frage | Antwort |
| --- | --- |
| Verliert Netanyahu als Chef? | Nein. 13 von 13 Herausforderungen gegen ihn als amtierenden Chef gewonnen (v570, v571, v590, v591), im Mittel etwa 107 zu 86 Punkte. Treue (12 bis 16 Punkte) und Politikerwert tragen ihn, auch bei negativer Bilanz |
| Warum gewinnt Regev? | Nur als Chef nach der Sperre Netanyahus. Dann hat sie den Bonus des Amtsinhabers (Ministerpräsident 15, Gleichstand bleibt beim Amtsinhaber), Netanyahu fehlen Treue und Bilanz, weil er nicht mehr Chef ist |
| Warum ohne 147 öfter? | Gegen Netanyahu nicht öfter (7 statt 6). Mehr Herausforderungen und Siege gibt es gegen die Nachfolger (78 statt 70, 27 statt 20 gewonnen), weil Netanyahu öfter gesperrt ist (33 statt 29) und die Nachfolger mit Treue 30 schwach sind |
| Fehler im Code | keiner. Ein gesperrter Politiker fordert nicht heraus (Lücke 187), in v591 Lauf 12 und 17 war Netanyahu vorher von Präsident Rivlin begnadigt (Doc, nach dem Urteil 20 %, im eigenen Lager doppelt) |
| Ursache für den Prüfpunkt | Verurteilung (193, Urteil 1 bis 10 Jahre nach der Anklage, 70 % Verurteilung), Begnadigung, Herausforderung als Egoist gegen den Nachfolger, verloren, Groll, Austritt. Jeder Schritt folgt dem Doc |

### 3c Frage FCA (gestellt 21:40)

Soll der Prüfpunkt „Netanyahu verlässt den Likud (Grenze 0)“ auch Fälle zählen, in denen ihn vorher ein Gericht verurteilt hat und er den Vorsitz dadurch verloren hat? Vorschlag. Getrennt ausweisen, nicht als absurd zählen, absurd bleibt jeder Austritt ohne vorheriges Urteil. Vorbild Deri, nach Urteil und Sperre zurück an der Spitze von Shas. Bis zur Antwort weise ich beide Zahlen aus.

## 1. FBY, Gewicht der Bindung

### 1a Bau und Eichung

| Punkt | Umsetzung |
| --- | --- |
| Schalter | KT_BIND_FAKTOR (352), Gewicht im Nutzen 0,9 mal Faktor |
| Startbindung | uebergabe/diag/eich_bindung.py beta_fest schreiben (β bleibt 1,0, Entscheidung FBX), Daten daten/vg_fluegel_gegen_bf<Faktor>.json |
| Wahltag | 8 Runden (3 mit Schritt 0,7, 5 gedämpft mit 0,3), daten/eich_wahltag_gegen_bf<Faktor>.json |
| Räte der Ultraorthodoxen | Im Flügel, der dem Rat folgt (161), wirkt zwischen UTJ und Shas nur die Bindung. Mit Faktor 2 wuchs der Abstand mit, UTJ lag zur Startwahl bei 6,3 statt 5,07 % und der Wahltag konnte es nicht ausgleichen (v600, Block 62 bis 63, keine Startwahl mit jeder Liste auf einen Sitz). Berichtigt, der Faktor stärkt die Bindung an den Block der Räte, der Abstand zwischen den Räten bleibt wie vorher. v600 zählt nur als Auskunft |

### 1b Messung Faktor 2 (v608, Startwert 0, v609 mit 100 folgt)

| Punkt | Ziel | Standard v590 | Faktor 2 v608 | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | ab 29 | 24,5 / 24 / 20 / 22,7 / 21,1 | 33 / 29 / 28,5 / 29 / 29 | 35 / 32 / 36 / 30 / 32 |
| Likud 10 % 2019a / 2022 | | 18,5 / 7,5 | 29 / 21 | |
| Läufe mit Likud unter 12 | 0 | 24 von 36 | 5 von 36 | 0 |
| zwei größte 2019a / 2019b / 2020 | ab 62 | 50 / 43,5 / 41 | 52 / 45 / 45 | 70 / 65 / 69 |
| Blau-Weiß 2019a / 2019b / 2020 | ab 30 | 24 / 18 / 21 | 20 / 11 / 18 | 35 / 33 / 33 |
| Kulanu 2019a / 2019b | | 6 / 6 | 6 / 5 | 4 / im Likud |
| Startwahl Block, jede Liste auf einen Sitz | wie v590 | 59 bis 63, 31 von 36 | 59 bis 62, 34 von 36 | 61 |
| Startwahl Likud / Kulanu | wie v590 | 23,79 / 7,58 | im Mittel genau (Eichung) | 23,76 / 7,61 |
| Band, Absurdes | wie v590 | 8, 1 rot | 11, ok | |
| Meretz ohne Ausgangswert (test_richtung) | ab 3,25 | 3,15 | 3,18 | |

Woher und wohin der Likud 2022 (Änderung seit der Startwahl, Punkte der Stimmen im Land, Mittel)

| Milieu | Standard v590 | Faktor 2 v608 |
| --- | --- | --- |
| Traditionelle | Likud −3,3, Links −1,7, Kulanu −1,2, Lager JH +1,1, Likud-Abspaltungen +2,6 | Kulanu −3,3, Links −2,3, Lager JH +0,7, Likud +3,2 |
| Russischsprachige | YB −1,5, Likud −1,2, Lager JH +0,5, Likud-Abspaltungen +0,9 | Likud −2,4, Links −0,6, Lager JH +0,5, YB +0,8 |

Befund. Mit doppelter Bindung hält der Likud die Traditionellen (Abspaltungen ziehen dort nichts mehr) und gewinnt die Wähler von Kulanu, wie 2019. Bei den Russischsprachigen verliert er an Yisrael Beiteinu (echt 2019b Lieberman 8 Sitze). Parteien mit wenig Bindung bleiben beweglich (Yesh Atid 2019a 20, 2019b 7, 2020 20, Kulanu fällt, Partei Bennett 2019b in 32 von 36 Läufen ohne Sitz). Meretz bleibt unter der Grenze des Tests, die Bindung allein macht test_richtung nicht grün.

## 2. FBW neu, doppeltes Gewicht des Bonus für das Amt auf dem neuen Stand

### 2a und 2b Messung (Startwert 0, je 36 Läufe, Startwert 100 folgt)

| Punkt | Ziel | Standard v590 | β 2 v602 | Faktor 2 v608 | Faktor 2 mit β 2 v604 | echt |
| --- | --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | ab 29 | 24,5 / 24 / 20 / 22,7 / 21,1 | 30,5 / 31,5 / 25 / 25,4 / 23,4 | 33 / 29 / 28,5 / 29 / 29 | 36 / 32 / 30,5 / 34 / 31 | 35 / 32 / 36 / 30 / 32 |
| Läufe mit Likud unter 12 | 0 | 24 | 15 | 5 | 7 | 0 |
| zwei größte 2019a / 2019b / 2020 | ab 62 | 50 / 43,5 / 41 | 60 / 53,5 / 48 | 52 / 45 / 45 | 56,5 / 49 / 46 | 70 / 65 / 69 |
| Blau-Weiß 2019a / 2019b / 2020 | ab 30 | 24 / 18 / 21 | 31 / 19 / 20 | 20 / 11 / 18 | 11 / 8 / 13 | 35 / 33 / 33 |
| Startwahl Block, jede Liste auf einen Sitz | wie v590 | 59 bis 63, 31 | 59 bis 63, 29 | 59 bis 62, 34 | 57 bis 61 (rot), 15 | |
| Startwahl Likud / Kulanu | wie v590 | 23,79 / 7,58 | 23,56 / 7,66 | genau | 23,00 / 7,40 | 23,76 / 7,61 |
| Band | wie v590 | 8 | 8 | 11 | 11 | |
| Absurdes | wie v590 | 1 rot | 3 rot (Likud unter 10 vor 2019 zweimal, Netanyahu verlässt den Likud, Likud geht auf) | ok | 2 rot (Block der Startwahl, Mittepartei über 30) | |

Befund. β 2 sammelt (zwei größte 60 und Blau-Weiß 31 im April 2019), macht aber den Likud unruhig (10 % bei 14 bis 19 Sitzen, drei Prüfpunkte rot). Zusammen mit Faktor 2 trifft der Likud das Ziel in jeder Wahl, Blau-Weiß fällt aber auf 8 bis 13. Die Startwahl wird mit β 2 und Faktor 2 schlechter, auch nach 8 Runden Eichung (Block 57 bis 61).

### 2c Rechnung zum Duell auf dem Stand Faktor 2 mit β 2 (6 Läufe, Anteile der Stimmen am Wahltag, duell_probe.py)

| Wahl | gerechnet | ohne Bonus | reines Duell (je Lager eine Liste mit Chance 1, Knappheit 1) | Duell mit doppeltem Bonus | führend im linken Lager | Knappheit |
| --- | --- | --- | --- | --- | --- | --- |
| Startwahl 2015 (Mittel) | 42,0 | 28,0 | 56,6 | 70,2 | Zionistische Union | 1,0 |
| Lauf 0, 2019-11 | 50,6 | 39,2 | 59,0 | 68,9 | Gantz mit Yesh Atid | 0,59 |
| Lauf 1, 2019-11 | 43,5 | 34,9 | 54,7 | 66,1 | Yesh Atid allein | 0,53 |
| Lauf 2, 2019-08 | 46,8 | 32,9 | 52,0 | 64,9 | Gantz mit Yesh Atid | 0,97 |
| Lauf 3, 2019-03 | 50,3 | 36,7 | 53,7 | 64,9 | Yesh Atid allein | 0,96 |
| Lauf 4, 2019-11 | 49,4 | 34,5 | 54,1 | 66,6 | Yesh Atid mit Gantz | 0,88 |
| Lauf 5, 2019-11 | 53,3 | 35,2 | 56,5 | 69,6 | Yesh Atid, Meretz, Hatnua | 0,98 |

Echt April 2019 zwei größte 52,6 % der Stimmen (70 Sitze). Welcher Teil fehlt.

| Teil | Wirkung | Befund |
| --- | --- | --- |
| Gewicht β | mit β 2 schon im Stand | über 2 hinaus kippt die Startwahl |
| Chance im Lager (Sitze hoch 3, 176) | gerechnet gegen reines Duell 3 bis 11 Punkte | wo das linke Lager zwei ähnlich große Listen hat (Yesh Atid und Gantz getrennt), teilt sich der Bonus |
| Knappheit (342) | 0,53 bis 0,98 | in zwei von sechs Wahlen halbiert sie den Bonus, weil der Likud weit vorn liegt |
| Bindung | mit Faktor 2 im Stand | hält die kleinen Listen (Awoda, Meretz), echt fielen sie 2019 auf 6 und 4 |
| Bündnis | in 10 von 36 Läufen kein Blau-Weiß im April 2019 | der größte Teil des Abstands. Ohne gemeinsame Liste gibt es keinen zweiten großen Block |

### 1d Verlauf über den Faktor (Startwert 0)

| Faktor | Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | Likud unter 12 | zwei größte 2019a / 2019b / 2020 | Blau-Weiß 2019a / 2019b / 2020 | Kulanu 2019a / 2019b | Startwahl jede Liste | Band | Meretz test_richtung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (v590) | 24,5 / 24 / 20 / 22,7 / 21,1 | 24 von 36 | 50 / 43,5 / 41 | 24 / 18 / 21 | 6 / 6 | 31 | 8 | 3,15 |
| 2 (v608) | 33 / 29 / 28,5 / 29 / 29 | 5 | 52 / 45 / 45 | 20 / 11 / 18 | 6 / 5 | 34 | 11 | 3,18 |
| 2,67 (v610) | 35 / 31 / 32 / 33 / 31,5 | 2 (beide 2026) | 52,5 / 48,5 / 48,5 | 17 / 8 / 17 | 6 / 4 | 35 | 10 | 3,16 |
| 1,33 | folgt | | | | | | | |

Parteien mit wenig Bindung. Yesh Atid bleibt beweglich (Faktor 2, 2019a 20, 2019b 7, 2020 20). Neue Parteien werden mit wachsendem Faktor kleiner, die Liste Gantz sinkt von 24 auf 17 Sitze im April 2019. Das ist die Kehrseite. Wer keine Bindung hat, verliert gegen die alten Parteien mehr, je stärker die Bindung wirkt.

### 1e test_richtung (Meretz ohne Ausgangswert, Grenze 3,25 %)

| Stand | Meretz |
| --- | --- |
| Standard | 3,15 |
| Bindung mal 2 / mal 2,67 | 3,18 / 3,16 |
| β 2 / Bindung mal 2 mit β 2 | 1,83 / 1,82 |
| β 2 nur für Pragmatische (Prinzipientreue 0,25, Kompromisslose 0,125) | 2,68 |
| Standard, Bonus für das Amt bei Prinzipientreuen und Kompromisslosen 0,25 und 0,25 (bisher 0,5 und 0,25, Frage DD) | 3,56 |
| Bindung mal 2, dazu 0,25 und 0,25 | 3,61 |
| Bindung mal 2, Sammlung im Lager Sitze hoch 5, dazu 0,25 und 0,25 | 3,50 |
| Bindung mal 2, Sammlung im Lager Sitze hoch 5 | 3,04 |

Befund. Die Bindung macht den Test nicht grün. Meretz verliert ohne Ausgangswert an die Arbeitspartei über den Bonus für das Amt, und zwar vor allem bei den Prinzipientreuen. Echt sind Meretz-Wähler ideologisch und wählen selten strategisch (2015 und April 2019 je knapp 4 %, obwohl die Union und Blau-Weiß um das Amt kämpften). Der Test wird über das Gewicht der Prinzipientreuen grün, gemessen in v616 und v618.

## Nachtrag 2, Punkt 1. Die Treue gehört der Person (354, Entscheidung FCA)

| Punkt | Umsetzung |
| --- | --- |
| Regel | wie von Pascal entschieden (doc_aenderungen 354), Messschalter KT_AUS=treue_person, im Standard |
| Code | kern/treue.py (z_person, verloren, Abklingen ein Viertel auf 30 nach jeder Knessetwahl, kein Aufbewahren beim Wechsel nach verlorener Herausforderung), kern/politiker.py (Zuschlag in abstimmung, aussicht, vorsitzwahl, wer die Wahl des Vorsitzes verliert, verliert die Treue) |
| Probe v591 Lauf 12 | vorher Regev gegen Netanyahu (nach Urteil und Begnadigung) 51 zu 49, Netanyahu tritt aus. Mit 354 Netanyahu mit Treue +14,1 als Person, gewinnt 54,8 zu 45,2 und führt den Likud wieder |
| Messung v624 (Bindung mal 2, Bonus für das Amt bei Prinzipientreuen und Kompromisslosen 0,25, mit 354) gegen v616 (dasselbe ohne 354) | Werte des Zielrahmens gleich (Likud 31 / 28 / 27 / 28 / 28, unter 12 in 2 von 36, Startwahl 36 von 36, Absurdes ok), Netanyahu verlässt den Likud 0. Netanyahu als früherer Chef fordert in 2 Läufen heraus und gewinnt jetzt deutlicher (Lauf 14, 55,3 zu 34,8 statt 49,9 zu 39,0, Lauf 31, 51,6 zu 28,9 statt 46,8 zu 31,9) |

Spur aller Herausforderungen mit einem früheren Chef als Herausforderer (v624, Summe der Zustimmung im Mittel über die Gruppen)

| Lauf | Tag | Partei | Chef | früherer Chef | Treue als Person | Summe früherer Chef / Chef | Sieger | erste Runde % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14 | 2023-01-09 | Likud | Katz | Netanyahu | +13,3 | 124,3 / 96,1 | Netanyahu | 55,3 / 34,8 |
| 31 | 2025-03-10 | Likud | Katz | Netanyahu | +11,7 | 116,3 / 79,3 | Netanyahu | 51,6 / 28,9 |
| 5 | 2025-01-27 | Awoda | Herzog | Gantz | +0,1 | 82,7 / 85,6 | Herzog | 48,5 / 51,5 |
| 14 | 2026-08-31 | Partei Bennett | Quereinsteiger | Bennett | +0,2 | 79,6 / 77,7 | Bennett | 52,3 / 47,7 |
| 15 | 2026-07-20 | Otzma | Marzel | Ben-Gvir | +1,3 | 78,6 / 70,6 | Ben-Gvir | 35,8 / 32,6 |
| 20 | 2025-10-27 | Otzma | Marzel | Ben-Gvir | +0,2 | 70,7 / 72,3 | Marzel (Gleichstand) | 50,0 / 50,0 |
| 27 | 2023-06-05 | Otzma | Marzel | Ben-Gvir | −0,2 | 72,4 / 72,0 | Ben-Gvir | 50,5 / 49,5 |
| 33 | 2025-03-10 | Yachad | Quereinsteiger | Yishai | +0,5 | 69,9 / 68,5 | Yishai | 51,7 / 48,3 |

Befund. Netanyahu kommt nach einer Sperre mit seiner Treue zurück und gewinnt klar, wie Pascal es erwartet. Bei Chefs mit Treue um 30 (Normalfall) ändert 354 fast nichts.

## Nachtrag 2, Punkt 2. Blau-Weiß zerlegt

### Vorab zur Messung

„2019b“ und „2020“ im Zielrahmen sind feste Tage (17. September 2019 und 2. März 2020, tests/verlauf/lauf.py TAGE) mit der Umfrage an dem Tag. Zwischen den Wahlen zeigt sie die aufrichtige Wahl ohne Bonus für das Amt, gemeinsame Listen gibt es dann oft nicht (Gantz und Yesh Atid getrennt in 60 von 72 Läufen am 17. September 2019). Nur „2019a“ ist die erste Wahl 2019 im Spiel (gibt es keine, die Umfrage am 31. Dezember 2019). Im Spiel finden 2019 bis 2022 meist 2 bis 3 Wahlen statt (echt 5). Für Blau-Weiß und die zwei größten zählt deshalb unten jede echte Knessetwahl im Spiel von 2019 bis 2022 (bw2.py).

### 2a Gantz und Yesh Atid an den Wahlen 2019 bis 2022 im Spiel

| Variante | Wahlen | Gantz mit Yesh Atid | Sitze dann, Mitte (10 bis 90 %) | Gantz ohne Yesh Atid, Sitze | keine Liste Gantz | Yesh Atid ohne Gantz, Sitze | zwei größte, Mitte |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Standard v590/v591 | 186 | 110 | 24 (19 bis 29) | 64, 12 | 12 | 69, 8 | 50 |
| Bindung mal 2 v608 | 83 | 54 | 21 (17 bis 24) | 23, 8 | 6 | 29, 8 | 51 |
| Bindung mal 2,67 v610 | 75 | 38 | 19 (16 bis 23) | 17, 8 | 20 | 37, 11 | 53 |
| β 2 v602 | 66 | 40 | 32 (23 bis 37) | 16, 6 | 10 | 21, 14 | 62 |
| Bindung mal 2 mit β 2 v604 | 74 | 24 | 22 (8 bis 29) | 39, 7 | 11 | 49, 12 | 54 |
| Bindung mal 2, Prinzipientreue 0,25 v616 | 110 | 66 | 22 (18 bis 25) | 43, 8 | 1 | 44, 10 | 49 |

Nach den festen Tagen (bw.py, wie im Zielrahmen) liegt die gemeinsame Liste am 17. September 2019 in 0 bis 3 von 36 Läufen vor, am 2. März 2020 in 17 bis 26.

### 2b Warum

| Fall | Spur | Befund |
| --- | --- | --- |
| Liste bleibt aus (v608 Lauf 12, Wahl 4. November 2019, KT_DBG_LISTE) | Runde 1, Gantz bietet Yesh Atid die Liste mit Fraktion an. Summe für Gantz +55,7 (Spitze +44), für Yesh Atid −3,8 (Sitze +5,1, Spitze und Rang −8,9, Inhalte und Beziehung zählen gegen das Alleinbleiben nur als Kosten). Mit dem verdeckten Wert der Beziehung (Zufall, zweimal ±10 halbiert) liegt Yesh Atid unter 0, die Zugeständnisse (Plätze, Spitze, Rotation an der Spitze, Zusage) schließen die Lücke hier nicht. Danach gilt die Liste als versucht (177) | kein Fehler im Code. Wo die Liste steht, hat Gantz Yesh Atid meist die Rotation an der Spitze gegeben (in listen_zug 1 bis 9 Mal je Variante als Zugeständnis vermerkt, wie echt Gantz und Lapid) |
| Liste steht und bleibt klein | Die Liste zählt je Wähler mit ihrer besten Partei (kern/modell.py, Liste gleich beste Partei der Liste), die Bindung an Yesh Atid wirkt also auf der Liste, wie es das Doc verlangt. Startbindung im Säkularen Zentrum, Friedenslager Arbeitspartei 1,0, Yesh Atid 0,01 bis 0,17, Liberale Mitte Arbeitspartei 0,03 bis 0,46, Yesh Atid 0,25, Säkulare Peripherie Arbeitspartei 1,0 (Tauben), Yesh Atid höchstens 0,25 | Yesh Atid hat nach der Altersregel der Startbindung (eine Wahl vor 2015, höchstens 1 − 0,75 = 0,25 der Obergrenze) kaum Stammwähler, die Arbeitspartei als Hauptpartei die volle Obergrenze. Stärkere Bindung hält deshalb Arbeitspartei und Meretz, nicht Blau-Weiß. Blau-Weiß mit Yesh Atid ist etwa Yesh Atid allein plus Gantz allein, ohne Zuwachs aus der Sammlung |

### 2c Frage FCB (gestellt 00:50)

Mit stärkerer Bindung verlieren neue Parteien gegen die alten, weil der Neuheitsbonus (höchstens 1,0) gleich bleibt, die Bindung aber von höchstens 0,9 auf 1,8 steigt. Vorschlag. Der Neuheitsbonus wächst mit demselben Faktor (355, KT_AN=neuheit_faktor, S).

Messung v626 (Bindung mal 2, Prinzipientreue 0,25, mit 355) gegen v624 (dasselbe ohne 355), Startwert 0

| Punkt | v624 | v626 mit 355 | echt |
| --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | 31 / 28 / 27 / 28 / 28 | 29 / 27 / 25 / 29 / 27,5 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 | 2 von 36 | 6 von 36 | 0 |
| Blau-Weiß an den Wahlen 2019 bis 2022 (Gantz mit Yesh Atid, Mitte) | 22 | 23 | 35 / 33 / 33 |
| Liste Gantz an den festen Tagen 2019a / 2019b / 2020 | 20 / 11 / 21 | 24 / 20 / 22 | |
| zwei größte an den Wahlen 2019 bis 2022 | 49 | 52 | 65 bis 70 (2019 bis 2020) |
| neue Parteien allein, Spitze in 13 Wochen / erste Wahl | Gantz 14,7 / 2,3, Bennett 4,3 / 1,0 | Gantz 23,3 / 1,7, Bennett 11,3 / 5,2, Sa'ar 18,6 / 8,3 | Gantz Januar 2019 13, dann 21 bis 24, Neue Rechte 6 bis 14 / 0, New Hope 15 bis 21 / 6 |
| Startwahl, Absurdes | 36 von 36, ok | 36 von 36, ok | |

Befund. 355 gibt neuen Parteien den Verlauf in Umfragen zurück (Gantz, Sa'ar, Bennett nahe an echt), Blau-Weiß an der Wahl wächst aber nur um einen Sitz, und der Likud verliert 1 bis 2 Sitze und stürzt öfter ab. Nicht empfohlen, solange die Sammlung fehlt. Blau-Weiß bleibt klein, weil an der Wahl die Bindung der alten Parteien (Arbeitspartei, Meretz) hält und der Bonus für das Amt nicht genug zieht.


## Feste Tests auf dem Kandidaten (Bindung mal 2, Bonus für das Amt bei Prinzipientreuen und Kompromisslosen 0,25, mit 354)

Gesamtlauf in s493 mit KT_BIND_FAKTOR=2 KT_AMT_PRINZ=0.25 KT_AMT_KOMPR=0.25, alle 12 grün (test_abspaltung, test_groll_quelle, test_land, test_listen_2015, test_listen_frei, test_neue_rechte, test_regierung_2015, test_richtung, test_spiel_2015, test_verlauf_kurz, test_versagen, test_wahl_2015). test_richtung Meretz ohne Ausgangswert 3,61 %.

### 2c Frage FCC (gestellt 01:40)

Warum Blau-Weiß an der Wahl klein bleibt. Die Bindung hält die Wähler der Arbeitspartei, weil die Startbindung im Säkularen Zentrum die Arbeitspartei als Hauptpartei fest auf die Obergrenze setzt (Doc, Parteiidentifikation, ANKER in kern/waehler.py), Yesh Atid nach der Altersregel höchstens ein Viertel. Wahlgeschichte im Säkularen Zentrum (Ersatzgröße Tel Aviv). 2009 lag Kadima in Tel Aviv weit vorn (34 %, Arbeitspartei 15 %, Jerusalem Post), 2013 Yesh Atid (20,7 %, Likud Beitenu 17,5 %, Times of Israel), 2015 die Union. Die Arbeitspartei war dort vor 2015 also nicht durchgehend die stärkste.

Vorschlag. Die Hauptpartei steht zum Start nur auf der Obergrenze, wenn sie im Milieu bei den Wahlen vor 2015 durchgehend die stärkste war, sonst wird ihr Wert wie die übrigen geeicht. Gilt für alle Milieus. Genauer nach dem Doc wäre, die Startbindung mit der Regel des Docs selbst aus der Wahlgeschichte zu rechnen (je Wahl ein Viertel auf das Ziel, die stärkste Partei bekommt die Obergrenze als Ziel), für 2003 bis 2015. Dafür fehlen Ergebnisse je Milieu, es gäbe nur Ersatzgrößen (Städte, Sektoren). Nicht gebaut, Entscheidung offen.

Gesamtlauf auch mit Bindung mal 2,67 und Prinzipientreuen 0,25 (s491, KT_BIND_FAKTOR=2.67 KT_AMT_PRINZ=0.25 KT_AMT_KOMPR=0.25), alle 12 grün.

### Bindung mal 2,67 mit Prinzipientreuen 0,25 (v622, Startwert 0)

| Punkt | Ziel | Standard v590 | v622 | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 | ab 29 | 24,5 / 24 / 20 / 22,7 / 21,1 | 33 / 30 / 29 / 32 / 32 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 | 0 | 24 von 36 | 1 von 36 (2025) | 0 |
| zwei größte 2019a / 2019b / 2020 | ab 62 | 50 / 43,5 / 41 | 51 / 48 / 47,5 | 70 / 65 / 69 |
| Blau-Weiß an den Wahlen 2019 bis 2022 (Gantz mit Yesh Atid) | ab 30 | 24 | 19 | 35 |
| Startwahl Block, jede Liste auf einen Sitz | wie v590 | 59 bis 63, 31 | 59 bis 62, 35 | 61 |
| Startwahl Likud / Kulanu | wie v590 | 23,79 / 7,58 | 23,80 / 7,63 | 23,76 / 7,61 |
| Band | wie v590 | 8 | 11 | |
| Absurdes | wie v590 | 1 rot | ok | |
| test_richtung | grün | rot | grün (3,60) | |

### Frage FCD (gestellt 02:05)

test_richtung wird nur über das Gewicht des Bonus für das Amt bei Prinzipientreuen und Kompromisslosen grün (0,25 und 0,25 statt 0,5 und 0,25). FBX (Bonus für alle kleiner) ist abgelehnt, weil es das Sammeln schwächt. Hier behalten die Pragmatischen 1,0, nur die Prinzipientreuen sammeln weniger. Echt wählen Wähler mit fester Überzeugung selten strategisch (Meretz 2015 und April 2019 je knapp 4 % trotz Duell um das Amt). Vorschlag. 0,25 für Prinzipientreue in den Standard, zusammen mit Bindung mal 2,67 und der Eichung dazu.
