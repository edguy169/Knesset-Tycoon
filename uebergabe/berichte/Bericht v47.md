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
| Läufe mit Likud unter 12 | 0 | 21 von 36 | 5 von 36 | 0 |
| zwei größte 2019a / 2019b / 2020 | ab 62 | 49,5 / 43 / 42 | 52 / 45 / 45 | 70 / 65 / 69 |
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
