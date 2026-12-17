# Bericht v50 (17. Dezember 2026, Folgeauftrag zu Bericht v49)

**Stand für den Großlauf.** Nein. Der Likud ist im Rahmen, Blau-Weiß nicht (18 an den Wahlen statt ab 30), die zwei größten auch nicht. Die Inhaltsprüfung findet keine Daten, die eine Quelle zu ändern erlaubt. Was Blau-Weiß klein hält, sind Regeln, vor allem die Bindung der prinzipientreuen Traditionellen an den Likud. Feste Tests 12 grün. Offen Fragen FCL und FCM (neu), Empfehlung zu FCJ und FCH.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert Commit 773b230 (Datenkorrekturen keine), Code mit den Schaltern 366 und 367 (aus) Commit 875ffa3, Schlussmessung v672/v673 |
| Messungen | Proben am Wahltag (inhalt_probe, nutzen_probe, telem_probe, erw_probe, Läufe 0 und 3), v674/v675 (366), v676/v677 (367), je 72 Läufe |
| Nächste Nummer | Änderung 368, Frage FCO, Problemliste 145, Bericht v51 |

## Zieltabelle

| Punkt | Ziel | Standard v672/v673 | 366 v674/v675 | 367 v676/v677 | im Rahmen (Standard) |
| --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | ab 29 | 33,5 / 30 / 31 / 30,5 / 30,5 | 33 / 31 / 31 / 31 / 30 | 32 / 30 / 29 / 32,5 / 31 | ja |
| Likud Mitte (Startwert 100) | ab 29 | 33 / 30,5 / 31 / 31,5 / 30,5 | 34 / 31 / 31 / 32 / 31 | 32,5 / 30,5 / 30,5 / 31 / 30,5 | ja |
| Likud unter 12 (72 Läufe) | 0 | 1 (2023) | 2 (2026) | 1 (2025) | knapp nein |
| Netanyahu verliert oder geht | nie | nie | 1 Lauf (2025 zu Kulanu) | nie | ja |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | ab 62 | 50 / 48 / 46 | 51 / 47 / 46 | 51 / 48 / 47 | nein |
| Blau-Weiß an den Wahlen 2019 bis 2022 | ab 30 | 18 | 18 | 19 | nein |
| Startwahl, nicht im Band, Absurdes | wie v590/v591 | 69 von 72, 11 / 12, ok | 69 von 72, 11 / 13, 1 | 69 von 72, 12 / 11, ok | ja |
| feste Tests | 12 grün | 12 grün (Schlusslauf s518, Commit 875ffa3) | | | ja |

## 1. Inhalte von Blau-Weiß nach Milieu

### 1a Quellen gegen das Spiel (erste Wahl ab 2019, Mitte über 70 Läufe, v672/v673, milieu_bw.py)

| Milieu im Spiel | Spiel Blau-Weiß / Likud / Arbeitspartei mit Meretz / Kulanu | echt | Quelle |
| --- | --- | --- | --- |
| Traditionelle (26 % der Wahlberechtigten) | 4,7 / 61,5 / 12,6 / 6,5 | 2020 nicht religiöse Traditionelle Blau-Weiß 39, Likud 47, religiöse Traditionelle Blau-Weiß 22, Likud 55. Vor April 2019 wollten 38 % der Traditionellen Likud wählen | INES März 2021 nach JPPI, IDI Februar und März 2019 |
| Säkulare zusammen (Zentrum, Peripherie, Russischsprachige, nach Stimmen gewogen) | 30,9 / 15,9 / 31,4 / 3,1 | vor April 2019 wollten 36 % der Säkularen Blau-Weiß wählen. März 2021 Yesh Atid 31, Likud 17, Blau-Weiß, Arbeitspartei und Meretz je etwa 10 | IDI 2019, IDI 2021 |
| Säkulares Zentrum | 45,5 / 3,0 / 48,3 / 1,5 | Tel Aviv April 2019 Blau-Weiß 46 % (Tel Aviv ist nicht das Milieu) | Bericht v49 |
| Säkulare Peripherie | 5,5 / 42,9 / 15,6 / 5,6 | keine eigene Quelle nach dieser Abgrenzung | |
| Russischsprachige | 17,3 / 24,4 / 4,4 / 5,0 (Yisrael Beiteinu 38,0) | April 2019 Yisrael Beiteinu 40,2, Likud 26,7, Blau-Weiß 15,1 | Hanin (Times of Israel) |

Befund. Bei den Russischsprachigen stimmt das Spiel. Die Lücke liegt bei den Traditionellen (Blau-Weiß 5 statt 22 bis 39 %, Likud 62 statt 47 bis 55 %) und kleiner bei den Säkularen (Blau-Weiß 31 statt 36 bis 41 %, Arbeitspartei mit Meretz 31 statt etwa 20 %). Die Traditionelle sind der größte jüdische Block, ein Rückstand von gut 25 Punkten dort sind etwa 8 Sitze.

### 1b Positionen der Partei Gantz und von Yesh Atid gegen Quellen

| Achse | Partei Gantz / Yesh Atid im Spiel | Programm Blau-Weiß März 2019 und Selbsteinstufung | Urteil |
| --- | --- | --- | --- |
| Sicherheit | 30 / 5 | Siedlungsblöcke stärken, Jordantal als Ostgrenze, Jerusalem ungeteilt, keine zweite Räumung, dazu Trennung von den Palästinensern und Gespräche | passt, zwischen Yesh Atid (+5) und Kulanu (+30) |
| Religion und Staat | −40 / −65 | Zivilunion, begrenzter Verkehr am Schabbat, Mini-Markt-Gesetz aufheben, Wehrdienst für Ultraorthodoxe | eher noch säkularer als −40, keine Korrektur Richtung Mitte |
| Nation | 40 / 35 | jüdischer Staat, Nationalstaatsgesetz mit Gleichheitsklausel für Drusen | passt |
| Wirtschaft | 10 / 20 | Mittelschicht, Wachstum, Gesundheit | passt |
| Freiheit und Ordnung | −30 / −30 | Rechtsstaat, Begrenzung der Amtszeit | passt |
| Selbsteinstufung der Wähler | | Blau-Weiß und Yesh Atid etwa die Hälfte Mitte, 20 bis 30 % rechts oder links | passt zur Mitte |

Keine Korrektur. Die Quellen stützen die Positionen, eine Verschiebung zu den Traditionellen wäre gegen das Programm.

### 1c Welcher Teil des Nutzens Blau-Weiß klein hält (Probe am Wahltag, s516, Läufe 0 und 3, inhalt_probe.py, nutzen_probe.py)

Verhältnis der Gruppen zu Blau-Weiß. Die Partei Gantz hat nur das Säkulare Zentrum als Zielmilieu. Traditionelle stehen dazu bei 0, also pragmatisch +1, prinzipientreu und kompromisslos 0. Die Vorauswahl lässt Blau-Weiß damit für alle Traditionellen zu.

| Änderung (Lauf 0 / Lauf 3) | Traditionelle Blau-Weiß / Likud | Peripherie Blau-Weiß / Likud | Land Blau-Weiß / Likud |
| --- | --- | --- | --- |
| gerechnet | 6,4 / 58,5, 4,2 / 60,8 | 8,4 / 42,0, 4,9 / 39,2 | 15,6 / 24,5, 12,9 / 24,9 |
| eine Achse der Partei Gantz auf die Mitte der Traditionellen (je Achse, beste) | höchstens +0,3 | höchstens +0,3 | höchstens +0,1 |
| Traditionelle als weiteres Zielmilieu | +3,3 / +3,4 | gleich | +0,9 / +1,0 |
| ohne Kerninteressen | +1,7 / +1,1 | +2,5 / +1,6 | gleich |
| ohne Kandidat | −0,7 / −0,1 | −2,5 / −0,7 | −2,0 / −0,7 |
| ohne Bonus für das Amt | +0,6 / +0,7 (Likud −7 / −8) | gleich (Likud −8) | Likud −4 |
| ohne Bindung | 16,5 / 27,6, 10,2 / 29,5 | 23,2 / 24,1, 12,8 / 21,3 | 23,5 / 13,4, 18,7 / 13,1 |
| ohne Bindung und ohne Kerninteressen | 24,5 / 24,8, 14,8 / 27,4 | 33,8 / 20,3, 19,1 / 19,4 | |

Die Proben rechnen am Wahltag ohne den Zufall des Wahltags, ihr Ausgangswert weicht je Probe um bis zu 2 Punkte ab, verglichen wird nur innerhalb einer Probe. Achse auf die Mitte und Traditionelle als Zielmilieu aus inhalt_probe.py, die übrigen Zeilen aus nutzen_probe.py.

Nach Anteil (Lauf 0, gerechnet). Pragmatische Traditionelle Blau-Weiß 14,5 %, prinzipientreue 0 %, kompromisslose 0 %. Ohne Bindung prinzipientreue 10 %.

Befund
- Die Positionen sind nicht der Hebel. Jede Achse der Partei Gantz auf die Mitte der Traditionellen bringt dort höchstens 0,3 Punkte.
- Der Hebel ist die Bindung. Die prinzipientreuen Traditionellen (42 % des Milieus, Obergrenze der Bindung 80) hängen am Likud und wählen Blau-Weiß nie. Echt wählten 22 % der religiösen Traditionellen Blau-Weiß. Die Bindung ist Regel (Startwert, Obergrenze je Anteil), keine Datenfrage. 361 und 365 sind entschieden (nicht Standard), hier wird nichts neu aufgerollt.
- Zweiter Teil sind die Kerninteressen der Peripherie und der Traditionellen (Wohnungsbau, Zuweisungen an die Städte). Die Partei Gantz steht dort nach der Regel im Doc auf o (Wirtschaft ist ihre Randachse, Schritt 3 der Haltung neuer Parteien), fast alle anderen Parteien auf +. Regelfrage FCM, Vorschlag 367.
- Der Bonus für das Amt hilft dem Likud bei den Traditionellen 7 bis 8 Punkte, Blau-Weiß kaum, weil es dort zu klein ist, um mitzuziehen.

## 2. Der rechte Flügel von Blau-Weiß

### 2a Gibt es ihn im Spiel (v672/v673, 72 Läufe)

| Punkt | Ergebnis |
| --- | --- |
| Ya'alon verlässt den Likud vor 2019 | 0 von 72. Wechsel nur nach 2022 (4 Läufe, zu Kulanu, Zehut, Partei 105, eigene Partei 2026) |
| Ya'alon gründet vor 2019 eine Partei | 0 |
| sonst | Ruhestand 24, Staatspräsident 20, stirbt 13 |
| Erweiterung der Regierung um Yisrael Beiteinu 2015 bis 2018 gelungen | 1 von 36 (v672) |

Den Flügel gibt es nicht.

### 2b Warum (Kette nach dem Doc, Spur Lauf 3, erw_probe.py)

| Glied | Im Spiel |
| --- | --- |
| Lieberman tritt 2016 ein und bekommt die Verteidigung | nein. Seine Summe liegt 2015 bis 2017 bei −26 bis −31 (Groll gegen Netanyahu −13,9, UTJ in der Koalition −9,4, Beziehung zu Netanyahu +19). Ein Koalitionsgesetz gibt es nicht, weil alle drei Prioritäten (Wehrdienst, Konversion, Zivilehe) ein Kerninteresse von Shas oder UTJ treffen |
| Ya'alon verliert die Verteidigung (274, Groll +60) | entfällt |
| Austritt und Gründung (252, Anliegen Freiheit und Ordnung) | entfällt |
| Liste mit Gantz | entfällt |

Startdaten sind nicht die Ursache (Ya'alon 2015 im Likud mit der Verteidigung wie echt, Lieberman mit Groll 42 aus den Startdaten). Es liegt an einer Regel. Die Prüfliste im Doc (Prioritäten der Parteien) erwartet bei Yisrael Beiteinu den Rentenzuschlag für Einwanderer, das Modell rechnet Wehrdienst, Konversion, Zivilehe (Problemliste 50 kennt die Abweichung für Likud, Jüdisches Heim und Kulanu). Frage FCL, Vorschlag 366. Mit 366 tritt Yisrael Beiteinu im September 2015 ein (Summe +69 mit dem Rentenzuschlag), Ya'alon verliert die Verteidigung. Messung in 5.

### 2c Was ein rechter Flügel auf der Liste bringt (Probe am Wahltag, telem_probe.py, Probepartei mit Position, Typ und Werten Ya'alons, Zielmilieu Säkulare Peripherie, ohne Bindung)

| Lauf 0 / Lauf 3 | Traditionelle Blau-Weiß | Peripherie Blau-Weiß | Russischsprachige Blau-Weiß | Säkulares Zentrum Blau-Weiß | Land Blau-Weiß |
| --- | --- | --- | --- | --- | --- |
| gerechnet | 6,4 / 4,9 | 8,4 / 6,6 | 22,5 / 20,4 | 48,9 / 47,2 | 15,6 / 14,4 |
| mit rechtem Flügel | 7,6 / 7,2 | 9,4 / 8,1 | 22,2 / 21,0 | 44,0 / 42,4 | 15,0 / 14,2 |
| mit Haltung + zu Wohnungsbau und Zuweisungen (367) | 8,1 / 6,4 | 10,9 / 8,7 | 22,5 / 20,4 | 48,8 / 47,2 | 16,2 / 14,9 |
| beides | 8,1 / 7,4 | 10,3 / 8,7 | 22,3 / 20,6 | 45,1 / 43,5 | 15,4 / 14,5 |

Befund. Ein rechter Flügel bringt bei Traditionellen und Peripherie 1 bis 2 Punkte, kostet aber im Säkularen Zentrum 5 Punkte, im Land bleibt nichts. Eine gemeinsame Liste zählt für die Wähler mit der Partei, die ihnen am nächsten liegt, und fällt für eine Gruppe ganz, wenn ein Partner aus ihrer Vorauswahl fällt. Telem ist für Blau-Weiß im Modell kein Hebel. Wert hätte 366 für den Verlauf 2016 (Lieberman in der Regierung, Ya'alon geht).

## 3. Arbeitspartei und Meretz im Säkularen Zentrum

| Punkt | Spiel | echt | Quelle |
| --- | --- | --- | --- |
| Arbeitspartei mit Meretz bei den Säkularen | 31 % (Zentrum 48, Peripherie 16, Russischsprachige 4) | etwa 20 % (März 2021), April 2019 bei 8,1 % im Land (Arbeitspartei 4,43, Meretz 3,63) eher weniger | IDI 2021 |
| Selbsteinstufung der Säkularen | Flügel Friedenslager 40 % des Säkularen Zentrums, etwa 8 % aller Wahlberechtigten | Januar 2019 links 13, Mitte-links 10, Mitte 26, Mitte-rechts 20, rechts 25 % der Säkularen | IDI Wahlumfrage 1/2019 |
| Anteil Säkulare unter den Wählern | | Meretz 93 %, Arbeitspartei 75 % (2021) | IDI 2021 |

Befund. Der Flügel Friedenslager ist mit 40 % des Säkularen Zentrums etwa so groß wie der linke Teil der Säkularen nach IDI (23 % von etwa 38 % aller Wahlberechtigten, gut 8 %), die Daten stimmen. Was zu viel ist, sind die Stimmen der Liberalen Mitte für Arbeitspartei und Meretz und dass das Friedenslager ganz links bleibt. Echt wählte 2019 ein Teil der Linken Blau-Weiß, um Gantz vorn zu haben. Im Spiel hält die Bindung 10 bis 13 Punkte bei Union und Meretz (v49, 3c), der Bonus für das Amt bringt Blau-Weiß nur 0,5 bis 0,8. Beides ist Regel und von Pascal entschieden (361, 365, FCC zurückgezogen), keine Datenkorrektur.

## 4. Die übrige Lücke der zwei größten (nur geprüft)

### 4a Rechte Listen (erste Wahl ab 2019, 70 Läufe, rechts_arab.py)

| Punkt | Spiel | echt April 2019 |
| --- | --- | --- |
| Partei Bennett | auf einer gemeinsamen Liste 48, allein 18 (davon draußen 15, Mitte 1,2 %), tritt nicht an 4 | allein, 3,22 %, draußen |
| Zehut | allein 67 (Mitte 0,86 %, immer draußen), auf einer Liste 3 | allein, 2,74 %, draußen |
| Stimmen unter der Hürde | Mitte 2,5 % (10 % bis 90 % 2,3 bis 6,7) | Neue Rechte 3,22, Zehut 2,74, Gesher 1,73 |
| rechte Listen ohne Likud | Mitte 14 Sitze | 5 |

Befund. Die 7 Sitze mehr rechts entsprechen den 2019 an der Hürde verlorenen rechten Stimmen (Neue Rechte und Zehut zusammen knapp 6 %, etwa 7 Sitze). Im Spiel tritt die Partei Bennett meist auf einer gemeinsamen Liste an, das Ereignis Listen erlaubt das bei Auslöser Hürde. Zehut ist mit 0,9 % schwächer als echt (2,7 %), verliert aber ohnehin. Kein Fehler im Code gegen das Doc gefunden.

### 4b Arabische Listen und Beteiligung (Wahlen 2019 bis 2022, v672/v673)

| Punkt | Spiel | echt |
| --- | --- | --- |
| erste Wahl ab 2019 vereint / getrennt | 60 / 10 | April 2019 getrennt |
| arabische Beteiligung vereint / getrennt | 52,7 / 47,3 % | getrennt April 2019 49,2, vereint September 2019 59,2, 2020 64,8 % |
| jüdische Beteiligung | 66,4 % | April 2019 etwa 72 % (gerechnet aus gesamt 68,5 und arabisch 49,2 bei etwa 15 % arabischen Wahlberechtigten) |
| arabische Sitze erste Wahl ab 2019 | Mitte 14 | 10 |

Befund. Nach einer Spaltung sinkt die arabische Beteiligung wie im Doc (Verdruss, Zerfall). Die arabischen Sitze sind zu hoch, weil die Vereinte Liste im Spiel meist zusammenbleibt und die jüdische Beteiligung 5 bis 6 Punkte zu niedrig liegt. Kein Fehler im Code gegen das Doc gefunden, die jüdische Beteiligung ist eine Frage der Eichung (Problemliste 144).

## 5. Messung

### 5a Datenkorrekturen

Keine. Positionen (1b), Milieu-Verhältnisse und Startdaten der Politiker (2b) passen zu den Quellen oder haben keine Quelle, die eine Änderung trägt. Der Standard bleibt Commit 773b230, eigene Eichung war nicht nötig. Was Blau-Weiß klein hält, sind Regeln (Bindung der prinzipientreuen Traditionellen, Haltung neuer Parteien zu Kerninteressen, Koalitionsgesetz bei der Erweiterung). Die beiden neuen Regelfragen sind als Vorschläge hinter Schaltern gebaut und gemessen, ohne Eichung (beide wirken erst nach der Startwahl).

### 5b Messung der Vorschläge (je 72 Läufe, Startwert 0 und 100, gegen v672/v673)

| Punkt | Standard v672 / v673 | 366 Erweiterung v674 / v675 | 367 Kerninteressen v676 / v677 | Ziel |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33,5 / 30 / 31 / 30,5 / 30,5 | 33 / 31 / 31 / 31 / 30 | 32 / 30 / 29 / 32,5 / 31 | ab 29 |
| Likud Mitte (Startwert 100) | 33 / 30,5 / 31 / 31,5 / 30,5 | 34 / 31 / 31 / 32 / 31 | 32,5 / 30,5 / 30,5 / 31 / 30,5 | ab 29 |
| Likud unter 12 (72 Läufe) | 1 (2023) | 2 (2026) | 1 (2025) | 0 |
| Netanyahu verliert oder verlässt den Likud | nie | 1 Lauf (v675 Lauf 28, Januar 2025 Wechsel zu Kulanu) | nie | nie |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | 50 / 48 / 46 | 51 / 47 / 46 | 51 / 48 / 47 | ab 62 |
| Blau-Weiß an den Wahlen (gemeinsame Liste) | 18 in 99 von 175 | 18 in 69 von 157 | 19 in 114 von 180 | ab 30 |
| Blau-Weiß Traditionelle / Peripherie (erste Wahl ab 2019) | 4,7 / 5,5 | 4,5 / 5,5 | 5,7 / 7,5 | echt 22 bis 39 |
| Lieberman tritt 2015 bis 2018 in die Regierung ein | 1 von 36 | 54 von 72 | | echt Mai 2016 |
| Ya'alon tritt bis 2018 aus / Partei Ya'alon an der ersten Wahl ab 2019 | 0 / 0 | 2 / 1 | | echt 2016 / Telem mit Gantz |
| Startwahl, nicht im Band, Absurdes | 69 von 72, 11 / 12, ok | 69 von 72, 11 / 13, v675 Absurdes 1 (Netanyahu) | 69 von 72, 12 / 11, ok | wie Standard |

Befund 366. Lieberman tritt jetzt wie echt in die Regierung ein (54 von 72), das erste Glied der Kette steht. Ya'alon verliert die Verteidigung, geht aber nur in 2 Läufen, weil er als Überzeugter erst im letzten Jahr vor einer Wahl gründen darf (239 c) und ohne Alternative nur mit Aussicht auf eine eigene Partei austritt (336), beides entschieden. Für Blau-Weiß bringt 366 nichts (18), die gemeinsame Liste kommt seltener zustande, und in einem Lauf verlässt Netanyahu 2025 den Likud. Nicht Standard.

Befund 367. Blau-Weiß gewinnt bei Traditionellen 1 und in der Peripherie 2 Punkte, an den Wahlen 19 statt 18 Sitze, die gemeinsame Liste steht öfter (114 von 180 statt 99 von 175), die zwei größten wachsen um 1. Der Likud bleibt im Rahmen (2020 bei Startwert 0 genau 29), Startwahl, Band und Absurdes bleiben wie im Standard. 367 verschlechtert den Zielrahmen nicht, ist aber eine Regel und keine Datenkorrektur, deshalb nicht im Standard. Empfehlung zu FCM ja.

### 5c 362 und 364 auf dem Stand dieses Berichts (FCJ, FCH)

Der Standard hat sich nicht geändert. Die Messung v666/v667 (362 und 364 mit 363, Bericht v49, 1d) gilt deshalb weiter, v672/v673 zeigt, dass der Standard Lauf für Lauf gleich v664/v665 ist.

| Punkt | Standard v672 / v673 | 362+364 v666 / v667 |
| --- | --- | --- |
| Likud unter 12 | 1 | 0 |
| Blau-Weiß an den Wahlen | 18 in 99 von 175 | 17 in 82 von 168 |
| Gantz im Lager des Likud | 31 von 171 (v660/v661) | 10 von 168 |
| nicht im Band | 11 / 12 | 14 / 12 |

Empfehlung zu FCJ und FCH. Beide hinter dem Schalter lassen. Sie machen die Lager echter und nehmen dem Likud den letzten Absturz, kosten aber Blau-Weiß einen Sitz und mehr (die Arbeitspartei führt öfter das andere Lager) und 1 bis 3 Werte im Band. Solange Blau-Weiß das offene Ziel ist, arbeiten sie dagegen. Neu prüfen, wenn die Bindung der Traditionellen entschieden ist.


## 6. Abschluss

### 6a Feste Tests

Ein Gesamtlauf auf dem Stand mit den neuen Schaltern (aus), Kopie s518 von Commit 875ffa3 (fest2.sh). Alle 12 grün. Kein Test gelockert.

### 6b Stand für den Großlauf

Nicht erreicht. Der Likud ist im Rahmen, Blau-Weiß nicht. Die Inhaltsprüfung zeigt, dass Positionen, Kandidat und Daten der Partei Gantz zu den Quellen passen. Die Lücke liegt bei den Traditionellen (Spiel 5 %, echt 22 bis 39 %), und dort hält die Bindung die prinzipientreuen Traditionellen (42 % des Milieus) vollständig beim Likud. Über Daten mit Quelle ist das nicht zu schließen. Der Großlauf wartet.

### 6c Fragen

| Frage | Worum es geht | Vorschlag |
| --- | --- | --- |
| FCL (gestellt 22:45) | Kommt bei der Erweiterung keine der drei Forderungen des Neuen in Frage, nimmt er das nächste Kerninteresse seiner Wähler (Lieberman 2016 den Rentenzuschlag, 366) | als Schalter behalten, nicht Standard. Lieberman tritt dann wie echt ein (54 von 72), für Blau-Weiß bringt es nichts, und in einem Lauf verlässt Netanyahu den Likud |
| FCM (gestellt 22:45) | neue Parteien übernehmen bei Kerninteressen, bei denen drei Viertel aller Parteien gleich stehen, diese Haltung (Wohnungsbau, Zuweisungen an die Städte, 367) | ja, Standard. Blau-Weiß +1 Sitz, Zielrahmen nicht schlechter |
| FCJ | 362 als Standard | nein, solange Blau-Weiß offen ist (kostet Blau-Weiß einen Sitz) |
| FCH | 364 als Standard | nein, wie FCJ |
| FCN | wie weiter mit den Traditionellen | Echt wählten 22 % der religiösen Traditionellen Blau-Weiß, im Spiel binden die prinzipientreuen Traditionellen (Obergrenze 80) ganz an den Likud. Lagerbindung (361, 365) ist entschieden. Vorschlag, den Zielrahmen für Blau-Weiß auf das zu setzen, was ohne neue Bindungsregel erreichbar ist (an den Wahlen etwa 18 bis 20), und den Großlauf damit freizugeben, oder einen eigenen Auftrag nur zur Bindung neuer Parteien bei Prinzipientreuen |

## Quellen

- IDI, Religion and the race for the Knesset (Jerusalem Post, 5. April 2019), Säkulare 36 % Blau-Weiß, Traditionelle 38 % Likud
- JPPI, Masortim and Masortiyut in Israel (INES März 2021), Traditionelle und Blau-Weiß 2020
- IDI, Voting Patterns of Jewish Israelis in the March 2021 Elections by Religious Affiliation (https://en.idi.org.il/articles/39417)
- IDI, The Demographic Characteristics of Voters (https://en.idi.org.il/articles/39409)
- IDI, Wahlumfrage 1/2019 (https://en.idi.org.il/media/12148/election-survey_1-2019_eng.pdf), Selbsteinstufung nach Religiosität
- Hanin, nach Times of Israel (https://www.timesofisrael.com/russians-are-coming-to-the-polls-israeli-politicians-are-finally-waking-up/), Russischsprachige April 2019
- Times of Israel, Blue and White releases its political platform (https://www.timesofisrael.com/blue-and-white-releases-its-political-platform-no-second-disengagement/)
- Tony Blair Institute, The Parties in Israel's 2019 Parliamentary Election (https://institute.global/advisory/parties-israels-2019-parliamentary-election)
- Times of Israel, Full election results April 2019 (https://www.timesofisrael.com/4335320-ballots-cast-who-got-what/)
- IDI, The April 2019 Elections (https://en.idi.org.il/israeli-elections-and-parties/elections/2019-1/)
