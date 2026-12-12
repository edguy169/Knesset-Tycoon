# Bericht v34 (12. Dezember 2026, Folgeauftrag zu Bericht v33, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v356, Stand b0bd5b5, Verlauf und Messungen bis v368 in Bericht v33 |
| Jetzt | Standard v374 (272 bis 282, 283, 284, 273 zurückgenommen), 10 außerhalb des Bands, feste Tests grün, Dauer 1387 s (74,2 s je Lauf, 7,1 Wahlen, 10,5 s je Wahl). Likud-Einbruch durch Partei Regev, B behebt ihn (v382 Band 8), B wegen absurder Verteilung nicht im Standard (Frage FS) |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 285, Fragen ab FAD, Problemliste ab 71 |
| Messschalter für den alten Stand | KT_AUS=anklage_junior (FT), amt_entzug (FI), unruhen_anschlag (FM), ki_nation_arab (FD), liste_gleich (FU) |
| Vorschläge hinter Schaltern | KT_AN=kleine_ministerien (B), klein_relativ (FX), jh_justiz (FS), tribun_buehne, tribun_kand (FV), prio_frisch (FW), anliegen_beitritt (FJ), kopf_fordert (FAA), KT_VERHASST_AB und KT_VERHASST_VOLL (FZ). Verworfen und nur zum Vergleich klein_kopf (FQ), patt_chance (FAB), kopf_zuletzt (FAC), jh_justiz_wunsch, streit (FH), levy_prinz. Kommunal Arcade über KT_KOMMUNAL=arcade. Alter Stand 283 und 284 über KT_SITZ_AUFGABE=0.2 und KT_AUS=sitz_austritt |
| Startwerte | Gegenproben zu einzelnen Personen mit beiden Sätzen (KT_SAAT_VERSATZ=0 und 100, 72 Läufe) |

## Schritt 1, Entscheidungen 1 bis 8

| Nr | Entscheidung | Umsetzung | doc_aenderungen |
| --- | --- | --- | --- |
| FT | angeklagter Egoist nicht als Juniorpartner | Standard, KT_AUS=anklage_junior | 272 |
| FE | Gesetz gegen Überläufer (seit 1991) | zurückgenommen nach Nachtrag 1, die Regel gibt es schon als 115 (sitz_binden, gebunden, KT_AUS=sitz_recht) | 273 zurückgenommen |
| FI | Verlust des eigenen Ressorts wie gebrochene Zusage | Standard, KT_AUS=amt_entzug | 274 |
| FM | Unruhen wie ein mittlerer Anschlag | Standard, KT_AUS=unruhen_anschlag | 275 |
| FD | Nationalstaatsgesetz Kerninteresse der arabischen Bürger | in daten/daten.json (KI_MIL), KT_AUS=ki_nation_arab, Wählermodell unverändert | 276 |
| FU | Partner einer Liste binden wie ihr stärkster Partner | Standard, KT_AUS=liste_gleich | 277 |
| FC | Regel gilt, Prüffall berichtigt, kein Ressort Wohnen | nur Doc | 278 |
| FO | radikale Flügel in Punkten jenseits der Spanne | schon so gebaut (269) | 279 |

### Messung v369 (neuer Standard, Startwerte 0 bis 35) gegen v365 (alter Standard, gleiche Startwerte, Verlauf gleich v356)

| Wert | v365 | v369 |
| --- | --- | --- |
| nicht im Band | 11 | 9 |
| außerhalb | 2019a arabisch, likud, haredim, 2019b arabisch, likud, haredim, 2020 likud, 2021, 2022 und 2026 arabisch, 2022 haredim | 2019a arabisch, likud, 2019b arabisch, haredim, 2020 likud, 2021, 2022 und 2026 arabisch, 2022 haredim |
| Likud Mitte 2019a / 2019b / 2020 / 2022 (echt 35 / 32 / 36 / 32) | 27,5 / 26,0 / 22,4 / 30,0 | 27,0 / 26,0 / 24,5 / 26,0 |
| Likud 10 % 2026 | 13,5 | 4,0 |
| Wahlen 2015 bis 2026, Median (echt 7) | 5 | 7 |
| Mittepartei über 30 Sitze 2019 bis 2020 | 0 | 3 |
| Regierung ohne Likud, Rotation | 8, 4 | 7, 6 |
| feste Tests | grün | grün (12) |
| Dauer, Rechenzeit je Lauf, Wahlen je Lauf, je Wahl | 1278 s, 68,1 s, 5,9, 11,6 s | 1450 s, 79,0 s, 6,9, 11,4 s |

Befund. Das Band wird um 2 besser (2019a und 2019b Likud bzw. Haredim fallen heraus), die Zahl der Wahlen trifft jetzt den Median von 7. Die Dauer steigt um 172 s, das kommt ganz aus den Wahlen (Rechenzeit je Wahl gleich, 11,4 gegen 11,6 s, mehr Wahlen je Lauf), dazu ist die Maschine zur Zeit langsam (v356 brauchte bei gleichem Verlauf wie v365 9,4 s je Wahl). Kritisch, der Likud fällt in den schwachen Läufen 2026 auf 4 Sitze (untere 10 %), echt 27.

Gegenprobe v370 (neuer Standard, Startwerte 100 bis 135) gegen v361 (alter Standard, gleiche Startwerte)

| Wert | v361 | v370 |
| --- | --- | --- |
| nicht im Band | 10 | 10 |
| Likud 10 % 2020 / 2022 / 2026 | 16,0 / 16,5 / 8,0 | 12,6 / 8,4 / 0,0 |
| Likud Mitte 2022 / 2026 | 23,0 / 18,9 | 24,5 / 21,4 |
| Wahlen 2015 bis 2026, Median | 6 | 7 |
| Regierung ohne Likud, Rotation | 10, 6 | 11, 4 |
| Startleute des Likud weg je Lauf, davon vor 2019 | 7,2, 83 | 5,1, 27 |
| Dauer, Rechenzeit je Lauf, Wahlen je Lauf, je Wahl | 1237 s, 66,9 s, 6,0, 11,1 s | 1421 s, 74,1 s, 7,5, 9,9 s |

Befund. Das Gesetz gegen Überläufer wirkt wie gewollt, vor 2019 gehen nur noch 27 statt 83 Startleute des Likud. Der Likud bricht aber im unteren Zehntel weiter ein, mit beiden Sätzen von Startwerten (Problemliste 67). Messungen mit je einer Entscheidung aus (v371 ohne FT, v372 ohne FE, Startwerte 100 bis 135) laufen. Die Dauer wächst mit den Wahlen, je Wahl bleibt sie gleich oder sinkt.

## Nachtrag 1, 115 statt 273 (Überläufer)

273 ist aus dem Code entfernt und in doc_aenderungen als zurückgenommen gekennzeichnet, 115 gilt. v369 und v370 enthielten 273, der Standard ohne 273 wird mit v372 (Startwerte 100 bis 135, Stand v369 mit KT_AUS=ueberlaeufer) und neu gemessen.

### Wirkung von 273 und der Zerfall des Likud (Startwerte 100 bis 135)

| Wert | v361 alter Standard | v370 neu mit 273 | v371 neu ohne FT, mit 273 | v372 neu ohne 273 |
| --- | --- | --- | --- | --- |
| nicht im Band | 10 | 10 | 11 | 12 |
| Likud 10 % 2019a / 2020 / 2022 / 2026 | 17,8 / 16,0 / 16,5 / 8,0 | 16,5 / 12,6 / 8,4 / 0,0 | 16,5 / 12,6 / 7,3 / 5,4 | 23,0 / 17,0 / 16,5 / 5,9 |
| Likud Mitte 2019a / 2022 / 2026 | 28,0 / 23,0 / 18,9 | 26,5 / 24,5 / 21,4 | 26,0 / 23,5 / 26,0 | 27,0 / 24,0 / 22,7 |
| Startleute des Likud weg je Lauf, vor 2019 | 7,2, 83 | 5,1, 27 | | 6,6, 95 |
| Wahlen Median | 6 | 7 | 6 | 7 |
| Dauer | 1237 s | 1421 s | 1656 s | 1616 s |

Befund. Der Einbruch des Likud im unteren Zehntel 2020 bis 2022 kam von 273 (ohne FT bleibt er, ohne 273 ist er weg). Wie 273 das bewirkte, ist nicht geklärt (mit 273 gingen vor 2019 weniger Startleute, 27 statt 95), mit der Rücknahme entfällt die Frage. Mit 273 zurückgenommen ist das Problem 67 bis auf 2026 erledigt (10 % 5,9 statt 8,0, bei 36 Läufen im Rauschen). Die Dauer der Messungen dieser Stunden ist durch Prüfläufe neben der Kette verfälscht.

### Warum trotz 115 Abwerbungen 2015 (Spur)

Im alten Standard v365 (mit 115, ohne 273) gingen 2015 40 Likud-Leute durch Abwerben in eine andere Partei mit Sitzen (27 Karrieristen, 13 Strippenzieher), alle am 30. März 2015, der ersten Woche, in der Abwerben erlaubt ist (vorher gelten die Startdaten bis zur ersten Wahl). Meist Ayoob Kara (Jüdisches Heim) und Ze'ev Elkin (Yisrael Beiteinu).

Spur Lauf 17, Stand 23. März 2015 (werkzeug, Aufruf mit summe_beitritt)

| Person | Typ, Bekanntheit | gebunden | Likud (eigene) | Ziel mit Zusage | Ziel ohne Zusage | Kosten Sitz |
| --- | --- | --- | --- | --- | --- | --- |
| Ayoob Kara | Karrierist, 40 | ja (Likud) | 33,9 | Jüdisches Heim 42,1, Kulanu 44,1, Yisrael Beiteinu 43,3 | 22,0, 16,1, 16,6 | 8,0 |
| Ze'ev Elkin | Strippenzieher, 50 | ja (Likud) | 41,7 | Yisrael Beiteinu 44,9, Jüdisches Heim 38,4 | 24,9, 23,3 | 10,0 |

Befund. Die Bindung ist gesetzt (nach der Wahl 2015 aus den Sitzen), die Kosten der Aufgabe des Sitzes werden in der Summe abgezogen, auch beim Angebot. Es liegt am Wert. Die Zusage eines Amts bringt dem Karrieristen bis +40 (20 mal Chance zu regieren mal Ämtergewicht 2), netto rund +20, der Sitz kostet ihn bei Bekanntheit 40 nur 8. Rechtlich ist der Weg möglich (wer seinen Sitz vorher aufgibt, ist kein Abtrünniger), echt kam er bei bekannten Likud-Leuten 2015 bis 2019 nie vor. Eichung von SITZ_AUFGABE (S) siehe unten. Gegenprobe Gabbay, er kann wie echt austreten (Groll nach dem Eintritt von Lieberman) und später als Parteiloser frei der Arbeitspartei beitreten, dort zählen die Kosten nicht. Spur Lauf 17, Juni 2016, Gabbay gebunden, Bekanntheit 32, Kulanu 18,7, Arbeitspartei 22,2 mit Kosten 6,4.

### Eichung SITZ_AUFGABE (doc_aenderungen 283, bis April 2019, Startwerte 0 bis 35)

| Wert | Abwerben gesamt | Bekanntheit ab 40 | aus dem Likud, Bekanntheit ab 40 | Gabbay geworben |
| --- | --- | --- | --- | --- |
| 0,2 | 215 | 125 | 48 (Elkin 20, Erdan 10, Shalom 8, Kara 4) | 11, meist Awoda |
| 0,5 | 161 | 54 | 14 (Kara 7, Elkin 3) | 17, meist Awoda |
| 0,8 | 123 | 43 | 4 (Galant 3 nach seinem Wechsel in den Likud, Elkin 1) | 14, meist Awoda |
| 1,2 | 70 | 28 | 1 | 6, Yesh Atid |

Zweiter Befund (Gegenproben mit uebergabe/diag/wechsel_gegen.py auf v372). Neben dem Abwerben gab es einen Weg ohne Kosten, Austritt und späterer Beitritt als Parteiloser. Der Code band nur Mitglieder, das Doc bindet jeden, der bei der letzten Wahl Mitglied war. Ya'alon ging so in 9 von 36 Läufen zu Kulanu. Berichtigt als 284 (KT_AUS=sitz_austritt).

| Gegenprobe v372 (alter Wert, ohne 284) | Ergebnis | echt |
| --- | --- | --- |
| Bekannte Likud-Leute in Partei mit Sitzen bis April 2019 | 78 (Kara 24, Erdan 18, Elkin 17, Ya'alon 8) | 0 |
| Ya'alon | bleibt 19, Kulanu 9, gründet 6 | Sitz aufgegeben 2016, gründet 2019 |
| Levy-Abekasis | bleibt 15, sonst meist Likud nach einer Wahl | bleibt allein, gründet Gesher |
| Sa'ar | bleibt 16, gründet 9 (2019 bis 2026), Kulanu 5 | gründet Dezember 2020 |
| Chikli | bleibt 36 | Abtrünniger 2022 (Yamina) |
| Gabbay | bleibt 11, sonst verstreut | 2016 zur Arbeitspartei |

Chikli steht nicht in den Startdaten (2015 nicht in der Politik), sein Fall ist im Spiel nicht nachstellbar. Neue Messung der Gegenproben mit 0,8 und 284 in v374 und v380.

Gewählt 0,8. Echt gab es keinen solchen Wechsel, mit 0,8 bleiben 4 in 36 Läufen. Mit 1,2 geht Gabbay nicht mehr zur Arbeitspartei. Regierung 2015 bei allen Werten gleich. Ab v374 im Standard. Gegenproben Ya'alon, Levy-Abekasis, Sa'ar, Chikli folgen aus v374 und v380 (ganze Läufe).

### Messung v374 (Standard mit 283 und 284, Startwerte 0 bis 35) gegen v369 (mit 273)

| Wert | v369 | v374 |
| --- | --- | --- |
| nicht im Band | 9 | 10 |
| Likud 10 % 2019a / 2020 / 2022 / 2026 | | 12,5 / 9,0 / 7,2 / 3,8 |
| Likud Mitte 2019a / 2020 / 2026 | | 26 / 21 / 19 |
| Bekannte Likud-Leute in Partei mit Sitzen bis April 2019 | | 15 (Ya'alon 13 nach Zehut, ohne Sitze, frei) |
| Abwerben aus dem Likud ab Bekanntheit 40 bis April 2019 | | 2 |
| Rotation | | 7 |
| Dauer | 1450 s, 79,0 s je Lauf, 6,9 Wahlen | 1387 s, 74,2 s je Lauf, 7,1 Wahlen, 10,5 s je Wahl |

Befund. Das Abwerben ist behoben, aber der Likud bricht im unteren Viertel wieder ein (wie mit 273). Ursache in den Läufen mit 13 bis 15 Likud-Sitzen 2019 (4, 6, 13, 18, 22, 23) ist die Partei Regev. Regev tritt in 11 von 36 Läufen vor 2019 aus (Groll 90 gegen Netanyahu, Anteil Ämter 90, sie bekommt kein Ressort), gründet jetzt statt zu wechseln und holt 10 bis 19 Sitze aus dem Likud. Wahlen bis 2020 mit Partei Regev, v365 2, v372 3, v369 6, v374 26. Mit 273 war es derselbe Weg, deshalb kam der Einbruch damals mit 273.

Echt war Regev ab 2015 Ministerin für Kultur und Sport. Kultur ist eines der kleinen Ministerien aus Punkt B, im Standard noch aus. Die Messung mit den kleinen Ministerien (v382, v383) ist deshalb vorgezogen. Behebt B den Austritt nicht, bleibt die Frage, ob ein Volkstribun ohne Amt mit Groll 90 gehen soll und ob seine Gründung so viele Likud-Wähler zieht (Problemliste 67).

Gegenproben v374

| Person | Spiel | echt |
| --- | --- | --- |
| Gabbay | Arbeitspartei 2016 bis 2018 in 12 Läufen, gründet 2019 in 8, bleibt 8 | 2016 Austritt, 2017 Chef der Arbeitspartei |
| Ya'alon | bleibt 17, Zehut 2019 in 14 (Partei ohne Sitze, frei), gründet 4 | Sitz aufgegeben 2016, gründet 2019 |
| Levy-Abekasis | bleibt 15, Likud nach einer Wahl 7, gründet 2 | bleibt allein, gründet Gesher |
| Sa'ar | bleibt 20, gründet 2022 bis 2025 in 11, Kulanu 2023 in 2 | gründet Dezember 2020 |

Gegenprobe mit Startwerten 100 bis 135 (v380, Standard wie v374). 12 außerhalb des Bands, Likud 10 % 2019a 17,5, 2020 12,5, 2022 8,8, 2026 6,2, Startleute weg 4,7 je Lauf (24 vor 2019). Abwerben aus dem Likud ab Bekanntheit 40 bis April 2019 1. Ya'alon Zehut 11, gründet 6. Levy bleibt 19, gründet 2. Sa'ar bleibt 24, gründet 7. Gabbay gründet 2019 in 14, Arbeitspartei 2016 bis 2018 in 8. Dauer 1476 s, 79,6 s je Lauf, 7,7 Wahlen, 10,3 s je Wahl. Feste Tests auf diesem Stand grün (12).

Befund Ya'alon. Der Weg zu Zehut ist nach 115 frei (Partei ohne Sitze). Echt trat Ya'alon keiner bestehenden Partei bei. Ob ein Überzeugter mit Bekanntheit 68 einer kleinen Partei ohne Sitze beitritt statt zu gründen, regelt die Summe beim Beitritt, nicht 115. Nicht geändert, in der Problemliste (68).

### Prüfung, ob diese Runde weitere Regeln doppelt gebaut hat (nach Inhalt in doc_aenderungen, Code, Berichten und Problemlisten)

| Regel dieser Runde | gefunden | Ergebnis |
| --- | --- | --- |
| 272 (FT) angeklagter Egoist nicht als Juniorpartner | 21, 41, 178, 216 Abzug der Partner unter einem angeklagten Verhandler, 191 Ankündigung | kein Doppel, die alten Regeln gelten für Partner unter einem angeklagten Kopf, 272 für den angeklagten Chef als Partner |
| 274 (FI) Ressort verloren wie gebrochene Zusage | 241 (Übergangen in der Nachverhandlung, +30 mal Typ, wer sein Amt verliert) | kein Doppel, aber gestapelt. Wer in der Nachverhandlung sein Ressort verliert, bekommt beides, 30 mal Typ als übergangen und 60 als gebrochene Zusage. So gemessen in v340, aber im Bericht v33 nicht genannt |
| 275 (FM) Unruhen auf die Stimmung | 70 (gemessen ohne Änderung), Lage der Regionen (lage_reize) bei Unruhen | kein Doppel, Unruhen wirkten bisher nur auf Lage, Diskriminierung und Verhältnis |
| 276 (FD) Nationalstaatsgesetz Kerninteresse arabisch | 8 und 17 (Empörung der arabischen Bürger 2018 nach den Auslösern des Docs) | kein Doppel, das Wählermodell kennt das Gesetz schon als verhasst, 276 gilt für die Parteien |
| 277 (FU) Bindung auf der Liste | Entscheidung vom 6. Dezember, Schalter liste_alle | Fortsetzung, kein Doppel |
| FH Streit (aus) | 148 Streit um die Richtung, Verdruss beim Zerfall einer Liste | kein Doppel, 148 löst Abspaltungen aus, der Verdruss gilt nur für Listen |
| 262, 263, 268, 270 | Berichtigungen und Eichung bestehender Regeln | kein Doppel |

Berichtigung zu Bericht v33. Dort stand, das Doc kenne die Regel gegen Überläufer nicht, das war falsch (115).

## Schritt 2, A Otzma (FP, Problemliste 17, 60)

### a. Ben-Gvir als Kandidat

Stand v369. Otzma eigene Stärke 2022 1,7 % (echt um 5 %), Traditionelle für die Liste mit Otzma 2021 3,9 % (echt um 4 %), 2022 im Median 0 (echt um 14 %). Ben-Gvir wird in 20 von 36 Läufen Chef von Otzma, meist 2019 und 2020 (Ausschluss nach 7A trifft Marzel).

Spur Lauf 16 (Stand ohne 273, werkzeug bengvir_kand.py). Ben-Gvir wird im April 2021 Chef, seine Bekanntheit bleibt bei 30, sein Ansehen bei 48 bis 50. Ohne Amt und Sitze wächst er nach dem Doc nicht (Grenze nach den Sitzen der Partei). Die Bühne (KT_AN=tribun_buehne) greift nur bei Unruhen oder Lage im Mittel ab 50, in diesem Lauf gab es 2019 bis 2022 keins von beiden.

Warum er nicht zieht. Der Kandidat wirkt mit 1,0 mal (Ansehen minus 50) durch 50 mal Bekanntheit durch 100, mal Gewicht der Gruppe (pragmatisch 1, prinzipientreu 0,5, kompromisslos 0,25), dazu das Ansehen je Milieu über das Verhältnis (+10 je Stufe, Nationalreligiöse zu Traditionellen +1). Bei den Traditionellen also (59 − 50) durch 50 mal 0,30, rund +0,05. Tibi bei den arabischen Bürgern liegt im eigenen Milieu bei (65 + 20 − 50) durch 50 mal 0,8, rund +0,56. Echt wurde Ben-Gvir binnen eines Jahres der beliebteste Politiker der radikalen Rechten, vor allem durch seinen Widerstand gegen Ra'am in der Regierung (Al-Monitor, Juli 2022), Wähler von Religiöser Zionismus zogen ihn Smotrich vor (Kanal 13, Juli 2022). Im Spiel fehlt beides, die Bekanntheit wächst nicht und das Ansehen bleibt bei 50.

Messungen eingereiht, v374 (Stand ohne 273) und v375 (dazu KT_AN=tribun_buehne), mit Ben-Gvir je Halbjahr (bengvir_halbjahr).

Ergebnis v374 (Standard) gegen v375 (Bühne an), Ben-Gvir je Halbjahr im Median der 36 Läufe

| Halbjahr | Bekanntheit v374 | v375 | Ansehen v374 / v375 | Chef von Otzma v374 / v375 |
| --- | --- | --- | --- | --- |
| Dezember 2019 | 26,5 | 30,0 | 45 / 45 | 11 / 6 |
| Dezember 2020 | 30,0 | 33,5 | 45 / 45 | 13 / 13 |
| Juni 2021 | 30,0 | 38,0 | 45 / 45 | 17 / 14 |
| Juni 2022 | 30,0 | 37,0 | 45 / 45 | 19 / 16 |

| Gegenprobe | echt | v374 | v375 |
| --- | --- | --- | --- |
| Traditionelle für die Liste mit Otzma 2021 | um 4 % | 3,0 % | 2,5 % |
| Traditionelle für die Liste mit Otzma 2022 | um 14 % | 3,5 % | 4,4 % |
| Otzma eigene Stärke 2022 | um 5 % | 1,7 % | 1,4 % |
| Sitze der Liste mit Otzma 2022 (Mitte) | 14 | 6,7 | 7,3 |
| nicht im Band | | 10 | 11 |
| Dauer | | 1387 s | 1498 s |

Befund. Die Bühne bringt Bekanntheit (+8), aber sein Ansehen liegt im Mittel bei 45, unter 50. Mit mehr Bekanntheit wird sein Abzug als Kandidat überall größer, nur bei den Traditionellen hebt das Verhältnis (+10 je Stufe) ihn knapp über 50. Deshalb zieht er trotz Bühne nicht. Eichen ohne neuen Mechanismus heißt hier die Regel FV (Milieu-Verhältnisse beim Volkstribun anderthalbfach, Doc), sie hebt ihn bei den Traditionellen von 59 auf 64. Messung v376 (Bühne und FV). Hilft das nicht, bleibt als Wert nur sein Startansehen (45, S), das ich ohne Beleg nicht ändere.

Ergebnis v376 (Bühne und FV). Bekanntheit Juni 2022 42, Ansehen 46, Chef von Otzma in 20 Läufen. Traditionelle für die Liste mit Otzma 2021 1,9 %, 2022 3,8 %, eigene Stärke 2022 1,2 %, Sitze der Liste 2022 5,9. 8 außerhalb des Bands (im Rauschen), Dauer 1828 s, 89,8 s je Lauf, 7,9 Wahlen, 11,3 s je Wahl.

Befund A. Mit dem vorhandenen Mechanismus kommt Otzma nicht hoch, auch mit Bühne und FV nicht. Was echt den Sprung brachte (Widerstand gegen Ra'am in der Regierung, Al-Monitor Juli 2022), entsteht im Spiel nicht, weil nie eine arabische Partei in eine Regierung kommt. A hängt damit an Schritt 6 (FAB, v386). Bühne und FV nicht in den Standard, beide ohne messbare Wirkung auf die Gegenproben.

### b. Zwei Anlässe

Regierung mit einer arabischen Partei. In 72 Läufen (v369, v370) sitzt nie eine arabische Partei in einer Regierung. Der Anlass entsteht also gar nicht, das gehört zu Ra'am 2021 im Patt (Schritt 6).

Wie das Doc ihn wirken lässt, wenn er entsteht. Gegenreaktion, Zeile „verhasste Partei kommt in die Regierung“, Empörung (Beteiligung) und Ärger 7,5 gegen die Regierung (Anteile). Nicht als Stimmung auf Nation. Das Doc nennt Ra'am 2021 für die rechten Milieus als Beispiel. Nach der Formel des Docs (ab 100 Punkten außerhalb der Spanne steigend bis 30 bei 140, S) gibt Ra'am aber nur bei den Nationalreligiösen 18,8, bei Traditionellen und Säkularer Peripherie 0 (90 Punkte außerhalb), bei den Russischsprachigen 0 (80). Widerspruch im Doc zwischen Beispiel und Formel.

| Partei kommt in die Regierung | Milieu | außerhalb | Stärke Doc (100 bis 140) | Vorschlag (60 bis 150) |
| --- | --- | --- | --- | --- |
| Ra'am | Traditionelle, Säkulare Peripherie | 90 | 0 | 10 |
| Ra'am | Russischsprachige | 80 | 0 | 6,7 |
| Ra'am | Nationalreligiöse | 125 | 18,8 | 21,7 |
| Otzma | Arabische Bürger | 150 | 30 | 30 |
| Bennett (Person) bzw. Jüdisches Heim | Arabische Bürger | 130 | 22,5 | 23,3 |
| Likud | Arabische Bürger | 115 | 11,3 | 18,3 |

Mit 60 bis 150 löst Ra'am bei den rechten Milieus aus, Bennett bleibt schwächer als Ben-Gvir (23 gegen 30), wie im Doc. Werte S, zum Eichen über KT_VERHASST_AB und KT_VERHASST_VOLL gebaut, Standard unverändert, Messung folgt. Ein Likud, der nach einer Zeit in der Opposition neu in die Regierung kommt, löst bei den arabischen Bürgern dann 18 statt 11 aus.

Messung v377 (FZ, Schwellen 60 bis 150, Startwerte 0 bis 35). 9 außerhalb des Bands, aber Likud schwächer (Mitte 2019a 25, 2019b 21,5, 2022 19,9, v374 26, 24, 21), Otzma ohne Gewinn (Liste 2022 5,6 Sitze, eigene Stärke 1,4 %). Weil keine arabische Partei in eine Regierung kommt, wirkt FZ nur über andere verhasste Parteien. Wahlen je Lauf 8,0, Dauer 1556 s, 83,4 s je Lauf. Nicht in den Standard, FZ bleibt offen bis Ra'am regieren kann.

Bruch des Versprechens (Yamina 2022). Das Doc lässt ihn bewusst ohne eigene Regel, angekündigte Linien gibt es nicht, die Wirkung kommt aus dem Ärger der Wähler über Partner („der Gantz 2020 und Bennett 2021 getroffen hat“). Der Ärger über Koalitionen ist gebaut (milieus.koalitionsaerger, 0,07 je Stufe Abneigung je Partner). Mit Ra'am, Yesh Atid, Meretz und der Arbeitspartei als Partnern wären es für Wähler von Bennett aus den rechten Milieus mehrere Stufen je Partner. Da die Regierung im Spiel nie entsteht, wird Yamina dafür auch nie bestraft. Kein Widerspruch zum Doc, der Anlass fehlt.

## Schritt 3, B kleine Ministerien, Verteilung (Problemliste 62)

Gebaut (Entscheidung). In der Verteilung nach Gewicht nimmt eine Partei kein Ressort, das ihr nichts wert ist (Wert aus den Gesetzen 0), solange ein Partner es will. Wer so nichts findet, setzt die Runde aus. Der Vorsprung des Regierungsbildners bleibt wie in v358 (das Amt zählt nicht gegen seinen Anspruch, FR). Schalter KT_AUS=klein_wert.

Quelle zu FR. Ansolabehere, Snyder, Strauss und Ting (American Journal of Political Science 49, 2005, 550 bis 563) finden in Koalitionen 1946 bis 2001 einen deutlichen Bonus der Partei, die die Regierung bildet, über ihr Stimmgewicht hinaus, ebenso Snyder, Ting und Ansolabehere (American Economic Review 95, 2005). Gegenstimme, Laver (Arbeitspapier 2008) sieht in den echten Daten keinen robusten Vorteil des Regierungsbildners.

Befund 1, die Regel greift 2015 nicht (8 Würfe, Verteilung genau gleich mit und ohne). Der Wert der kleinen Ressorts kommt vor allem aus ihren Budgets (Achse Wirtschaft, Betrag). Jede Partei, die mehr Ausgaben will, wertet jedes Budget etwas, Kulanu und Shas je 0,9, UTJ 0,6, der Likud und das Jüdische Heim 0. UTJ ist Kultur also nicht nichts wert. Vorschlag FX, relativ statt absolut (KT_AN=klein_relativ, S), eine Partei nimmt ein Ressort nicht, wenn ein Partner es mindestens doppelt so hoch wertet. 2015 (8 Würfe) hält UTJ Kultur dann nie (vorher 2), der Likud zweimal.

Befund 2, Berichtigung. Die Wunschressorts und die Rangfolge im Verhandlungstest wurden beim Laden einmal gerechnet und nur für neue Fraktionen erneuert. Haltungen und Positionen ändern sich im Lauf, auch die Kulturförderung, die Rangfolge blieb die von 2015 (der Likud wertete Kultur dort mit 0, im Spiel nach dem Start mit 2,8). Jetzt vor jeder Bildung neu aus den Gesetzen (Doc, Wunschressorts). Schalter KT_AUS=wr_frisch. Ohne Paket bis 2018 gleicher Verlauf (Lauf 5). Prioritäten und Bedingungen stehen ebenso auf dem Stand von 2015, Vorschlag FW hinter KT_AN=prio_frisch, nicht gemessen.

Befund 3, warum der Likud trotzdem kaum kleine Ressorts hält. Er nimmt als größter Anspruch zuerst Verteidigung, Außen, Bau, Inneres und Justiz (zusammen 12 von seinem Anspruch 11,3), für kleine bleibt kein Anspruch. Echt hielt er Justiz nicht, das Jüdische Heim hatte sie. Das hängt an FS, bleibt offen bis zur Messung.

Messungen des Pakets folgen auf dem neuen Standard (mit Punkt C und D).

### Messung B (Startwerte 0 bis 35), v374 Standard, v382 kleine Ministerien, v383 dazu relativ (FX)

| Wert | v374 | v382 | v383 |
| --- | --- | --- | --- |
| nicht im Band | 10 | 8 | 11 |
| Likud 10 % 2019a / 2020 / 2022 / 2026 | 12,5 / 9,0 / 7,2 / 3,8 | 22,5 / 18,5 / 15,5 / 10,6 | 23,0 / 20,5 / 6,0 / 0,0 |
| Likud Mitte 2019a / 2022 / 2026 | 26 / 21 / 19 | 27 / 26 / 26 | 28 / 23 / 22,5 |
| Regev tritt vor 2019 aus | 11 | 0 | 0 |
| Startleute des Likud weg je Lauf, vor 2019 | 5,0, 29 | 2,3, 0 | 3,8, 1 |
| Rotation | 7 | 7 | 3 |
| Wahlen je Lauf (echt 7) | 7,1 | 8,2 | 8,6 |
| Dauer, je Lauf, je Wahl | 1387 s, 74 s, 10,5 s | 1577 s, 86 s, 10,5 s | 1716 s, 92 s, 10,7 s |
| Wachstum, Defizit, Schuld 2022 | 1,90 / 2,23 / 65,8 | 1,88 / 2,42 / 67,2 | 2,02 / 2,29 / 67,0 |
| Rating | AA ab 2018 | AA ab 2018 | AA ab 2018 |

Wirtschaft in derselben Größenordnung. Die Dauer wächst nur mit der Zahl der Wahlen, je Wahl gleich.

Verteilung der ersten Regierung 2015 (v382 und v383 je 33 Läufe mit Regierung, echt Mai 2015)

| Ressort | echt | v382 | v383 |
| --- | --- | --- | --- |
| Verteidigung, Außen, Bau | Likud | Likud 33 | Likud 33 |
| Inneres | Likud (Shalom, ab 2016 Shas) | Likud 31 | Likud 31 |
| Justiz | Jüdisches Heim | Likud 32 | Likud 32 |
| Kultur und Sport | Likud (Regev) | JH 23, UTJ 6, Likud 4 | JH 26, Likud 7 |
| Wissenschaft | Likud | UTJ 23 | UTJ 29 |
| Landwirtschaft | Jüdisches Heim | UTJ 27 | UTJ 27 |
| Energie | Likud | JH 28 | JH 28 |
| Tourismus | Likud | Kulanu 18, Likud 10 | Kulanu 20, Likud 7 |
| Aliyah und Integration | Likud (Elkin) | Shas 16, Likud 11 | Shas 16, Likud 11 |
| Verteidigung beim Eintritt von YB bis 2019 | YB 2016 | YB 26 | YB 25 |

Befund. B behebt den Austritt von Regev (sie bekommt ein Ressort) und damit den Einbruch des Likud, v382 hat das beste Band dieser Runde. Absurd bleibt die Verteilung. Der Likud nimmt mit dem größten Anspruch Justiz, UTJ bekommt Wissenschaft und Landwirtschaft, das Jüdische Heim Energie. Nach Punkt d deshalb nicht in den Standard. FX (relativ) nimmt UTJ Kultur ganz weg, das Band wird aber schlechter (im Rauschen von 36 Läufen nicht sicher).

FS neu bewertet (Punkt b). Mit B und FX und der Bedingung Justiz für das Jüdische Heim (KT_AN=jh_justiz) bildet sich die Regierung 2015 in 6 von 6 Würfen, die Verteilung liegt fast genau auf 2015. Likud Verteidigung, Außen, Bau, Inneres, Kultur, Energie, Wissenschaft, Aliyah (5), Tourismus (3). JH Justiz und Bildung. Shas Wirtschaft und Religion. Kulanu Finanzen, Landwirtschaft (3). UTJ Gesundheit, Tourismus (3). Ohne B hatte FS die Regierung 2015 verhindert. Volle Messung v387 vorgezogen.

Messung v387 (B, FX und FS, Startwerte 0 bis 35)

| Wert | v374 | v382 | v387 |
| --- | --- | --- | --- |
| nicht im Band | 10 | 8 | 9 |
| Likud 10 % 2019a / 2020 / 2022 / 2026 | 12,5 / 9,0 / 7,2 / 3,8 | 22,5 / 18,5 / 15,5 / 10,6 | 20,0 / 16,5 / 11,2 / 9,1 |
| Regierung 2015 gebildet | 35 | 33 | 30 |
| Wahlen je Lauf | 7,1 | 8,2 | 7,6 |
| Dauer, je Lauf, je Wahl | 1387 s, 74 s, 10,5 s | 1577 s, 86 s, 10,5 s | 1589 s, 87 s, 11,3 s |
| Feste Tests | grün | | test_regierung_2015 rot |

Verteilung 2015 in v387 (30 Regierungen). Likud Verteidigung, Außen, Bau, Inneres, Kultur, Energie (je 30), Wissenschaft 28, Landwirtschaft 14, Tourismus 13. Jüdisches Heim Justiz und Bildung (30). Shas Wirtschaft und Religion (30). Kulanu Finanzen (30), Aliyah 13. UTJ Gesundheit (30), Tourismus 17, Landwirtschaft 10. Verteidigung an YB bei seinem Eintritt 31. Wirtschaft gleiche Größenordnung (2022 Wachstum 2,16, Defizit 2,30, Schuld 66,7, AA).

Befund. Die Verteilung liegt nahe an 2015, aber in 6 von 36 Läufen bildet sich 2015 keine Regierung (Neuwahl im Oktober 2015, echt nie), und die feste Prüfung test_regierung_2015 wird rot. Im Verhandlungstest bildet der Likud mit dieser Bedingung in 100 von 100 Würfen mit der Zionistischen Union und Kulanu. Feste Prüfungen werden nicht gelockert, FS bleibt deshalb aus und B ohne FS hat die absurde Verteilung. B geht nicht in den Standard. Personen-Gegenproben mit 72 Läufen (Punkt e) erst, wenn ein Paket steht. Frage FS erweitert.

Vorschlag FAC verworfen (KT_AN=kopf_zuletzt, Partner wählen zuerst, der Regierungsbildner nimmt den Rest). 6 Würfe, YB sitzt 2015 in 5 Regierungen mit Verteidigung, der Likud verliert Außen und Verteidigung.

## Schritt 4, C Kommunalwahlen in zwei Modi

Gebaut. Realistisch ist Standard (kommunal.MODUS), Arcade über KT_KOMMUNAL=arcade. Im Modus Realistisch wählen die 10 Großstädte am 30. Oktober 2018, danach alle 5 Jahre, die letzte Wahl vor dem Start gilt am 22. Oktober 2013 (für den kommunalen Verdruss). Keine Regionalräte, keine fiktiven Vorsitzenden, keine Koalitionsrunden in den Restregionen. Die 17 Regionen bleiben für alles andere. Spur Lauf 3, Wahl am 30. Oktober 2018 in allen 10 Städten, nächste am 30. Oktober 2023.

Verschieben. Die vorhandene Regel (Gesetz Wahlen verschieben, Lücke 122) verschob nur die Knessetwahl, jetzt auch Kommunalwahlen, die im nächsten Jahr anstehen (282). Ob das Gesetz im Spiel je beschlossen wird, stand nicht in den Ergebnissen, Messgröße ergänzt. Echt kam die Verschiebung 2023 als eigenes Gesetz gleich nach dem Überfall.

Doc. doc_aenderungen 281 (Abschnitte Kommunalwahlen, Landesaufbau, Ratsgrößen, Wahltermine der Bezirke, Startsitze der Regionalräte, Startkoalitionen, Regionales Personal, Tab Bildschirme mit der Auswahl beim Spielstart) und 282. Feste Tests und Messung folgen im neuen Standard.

Gegenproben Realistisch (v374 ist der erste Standard mit Realistisch)

| Gegenprobe | Ergebnis |
| --- | --- |
| Start 2015 genau | v374 alle Werte 2015 auf dem echten Wert (rechts 52, Likud 30, arabisch 13, Haredim 13), Block 61 im Median |
| Band nicht schlechter | v374 10 außerhalb (v369 im alten Modus 9, dazwischen 283 und 284, der Likud-Einbruch durch Partei Regev kommt nicht aus C). v382 mit B 8 |
| Personal vor Ort | Lauf 3 bis 2025, Wahlen am 29. Oktober 2018 und 30. Oktober 2023 in allen 10 Städten, Bürgermeister sind Personen (Zeibert, Huldai, Barkat), Stichwahlen in Tel Aviv und Nazareth, 19 Personen mit kommunalem Amt |
| Verschiebung 2023 | in 72 Läufen (v374, v382) nie, das Gesetz wird nicht eingebracht (Frage FY) |
| Arcade (v381, ungeeicht) | nichts Absurdes, 12 außerhalb des Bands (v374 10), Block 2015 61, Wahlen je Lauf 7,6, Dauer 1639 s, 88,1 s je Lauf, 11,7 s je Wahl (Realistisch 10,5 s je Wahl, Arcade etwa 11 % langsamer) |

## Schritt 5, D Gesamtgewicht

Code und Doc nahmen an sieben Stellen feste 20 (Gesamtgewicht) bzw. 10 (Zahl der Ressorts), block3 Spitze und Kandidat, koalition Neuwahl, parteien Aufstieg, politiker Aussicht dreimal und Übergangen. Jetzt zentral in abgeleitet (ges_gewicht, n_ressorts), mit den kleinen Ministerien 23 bzw. 16. Ohne Paket gleiches Ergebnis (Lauf 5 bis 2018 gleich). Der Verhandlungstest selbst rechnete schon mit dem Topf aus den Gewichten. Die Ratsposten der Städte (Gewicht 20 für den Vize) sind eine eigene Regel und bleiben. doc_aenderungen 280.

## Entscheidung 8, FU, Spur der Listenverhandlung 2019 (Vereinte Liste)

Spur mit KT_DBG_LISTE (Läufe 0 und 2, Standard, Ereignis Listen vor der Wahl im November 2019, in beiden Läufen keine frühere Wahl). Skript uebergabe/diag/taal_spur.py.

| Partei | alter Schlüssel | eigene Umfrage auf der Liste | Wert der alten Liste (Lauf 0, Lauf 2) | Plätze gefordert |
| --- | --- | --- | --- | --- |
| Ta'al | 0,154 | 0,327, 0,379 | 85,9, 63,8 | keine, als Kopf nicht gefragt |
| Hadash | 0,385 | 0,251, 0,232 | 17,6, 18,9 | keine, liegt über der Umfrage |
| Ra'am | 0,231 | 0,216, 0,172 | 25,0, 27,6 | keine |
| Balad | 0,231 | 0,206, 0,217 | 12,5, 13,0 | keine |

Befund. Ta'al ist mit 33 bis 38 % die stärkste Partei der Liste und damit im Code der Kopf. Der Code fragt jedes Mitglied außer dem Kopf, ob es nach der Umfrage Plätze fehlen. Das Doc (doc_aenderungen 473, Entscheidung vom 5. Dezember) sagt „jedes Mitglied“ und „wer“, ohne Ausnahme. Das ist eine Abweichung zwischen Doc und Code. Eine Teilliste als Rückfall gibt es in beiden Läufen nicht (Teilliste leer), weil Ta'al als Kopf der alten Liste mehr hat als auf jeder Teilliste.

Vorschlag (gebaut hinter KT_AN=kopf_fordert). Auch der Kopf verlangt die fehlenden Plätze, Geber wie bei allen anderen, nie er selbst. Probe in denselben Läufen, Ta'al verlangt 3 und 4 Plätze, Hadash gibt sie (Wert 17,6 reicht für 3 Plätze zu je 5), die Liste hält mit Ta'al bei 0,33 und 0,38. Hadash rutscht dabei unter die eigene Umfrage und holt einen Platz zurück, der Geber gibt bis zu seinem ganzen Schlüssel und nicht nur seinen Überschuss (so im Doc). Den Bruch vom April 2019 erzeugt die Regel allein also nicht, sie bringt den Schlüssel auf die Stärke (echt bekam Ta'al im September 2019 und 2020 einen größeren Anteil). Weil es eine Abweichung vom Doc ist, schlage ich sie für den Standard vor, Messung v385 (Startwerte 0 bis 35) folgt. Frage FAA.

## Schritt 6, Baustelle Arabisch (Vorbereitung)

Befund v372. Die vier arabischen Parteien treten in allen 36 Läufen bei jeder Wahl auf einer Liste an (uebergabe/diag, arab_wahlen), echt 2019a, 2021 und 2022 getrennt. Daher 14 bis 16 Sitze statt 10 und kein Einbruch der Beteiligung. Zwei Hebel gebaut, beide hinter Schaltern und in der Kette.

| Hebel | Schalter | Spur | Messung |
| --- | --- | --- | --- |
| Kopf verlangt Plätze (FAA) | KT_AN=kopf_fordert | Ta'al bekommt 3 bis 4 Plätze von Hadash, Liste hält | v385 |
| Chance im Patt (FAB) | KT_AN=patt_chance | Lauf 0, November 2019, Ra'am allein bei 1,6 % fast nie über der Hürde, Wert der Liste sinkt nur von 24,9 auf 24,3 | v386 |

Messung v385 (FAA, Startwerte 0 bis 35, sonst Standard v374). 11 außerhalb des Bands (v374 10), arabische Sitze unverändert (Mitte 14 bis 15), die Viererliste bricht in 2 Läufen, nie 2019. Ta'al 2019 32 % der vier. Likud wie v374 (Partei Regev). Dauer 1464 s, 78,8 s je Lauf, 7,4 Wahlen, 10,6 s je Wahl. FAA folgt dem Doc und ändert am Band nichts, Vorschlag bleibt ja als Berichtigung, für den Bruch 2019 reicht es nicht.

Kritisch zu FAB. Der Wert der Liste für Ra'am besteht fast ganz aus der Hürde (Sitze 24,9, alles andere 0). Echt lag Ra'am im Februar 2021 in Umfragen oft unter der Hürde und ging trotzdem. Ob die Regel 2021 greift, hängt daran, ob Ra'am im Spiel dann nahe der Hürde liegt. Echt 2019a hatte Ra'am mit Balad 3,3 %, im Spiel hat Ra'am allein Ende 2019 rund 1,6 %.

Likud 2019a bis 2020 (Vorbereitung). Auch ohne den Einbruch (v382, v387) liegt der Likud 2019a in der Mitte bei 27 bis 29 (echt 35). Zweite Wahl im Lauf, Median der Läufe, Likud 26 / 27,5 / 29, Liste mit Gantz 24,5 / 26 / 24, die zwei größten Listen zusammen 47,5 / 53 / 52 (v374 / v382 / v387). Echt 70 (April 2019), 65 (September 2019), 69 (2020). Es fehlt die Bündelung auf die zwei Lager-Führer. Der Mechanismus ist da (Wahl des Regierungschefs, waehler.AMT_BETA 1,0, geeicht an 2015, dort Spiel 53,5 im Median gegen echt 54, dazu die Knappheit 4a(1 − a)). Ob die Stärke für ein Duell wie 2019 reicht, prüfe ich nach Arabisch, ohne Änderung bisher.

Haredim (Vorbereitung). Sitze im Median je Jahr (v374, v382). Shas 2019 7, 2020 8 bis 8,5, 2022 8 bis 8,75 (echt 8, 9, 11). UTJ 2015 bis 2022 durchgehend 6, 2022 in v382 7 (echt 2019 8, 2020 bis 2022 7). Die Lücke beim Band Haredim liegt also vor allem bei UTJ. Lauf 0 (Standard), UTJ im Land 5,04 % 2016, 5,19 % 2019, 5,41 % 2020, echt 5,03 % 2015 und 5,78 % April 2019. Ursache noch nicht gesucht (Erstwähler, Beteiligung oder Abfluss), kommt nach Arabisch und Likud.

Messung v386 (FAB, Startwerte 0 bis 35). 10 außerhalb des Bands, arabische Sitze unverändert (Mitte 14 bis 15). Die Viererliste bricht jetzt in 9 Läufen, aber fast immer geht Hadash allein (2019 1, 2021 1, 2022 4, danach öfter), nie Ra'am. Hadash hat mit Odeh einen pragmatischen Chef und steht außerhalb beider Lager, auf der Liste mit Balad zählt die Chance 0, allein nicht. Ra'am liegt allein meist unter der Hürde, die Chance ist dort fast 0. Eine arabische Partei kommt einmal in eine Regierung (Lauf 9, 2022, Gantz mit der ganzen Viererliste). Dauer 1469 s, 80,3 s je Lauf, 7,1 Wahlen, 11,3 s je Wahl.

Befund. FAB trifft in dieser Form die falsche Partei (echt blieb Hadash, Ra'am ging). Verworfen, Schalter bleibt zum Vergleich. Was Ra'am und Hadash echt unterschied, war die Bereitschaft, einen zionistischen Ministerpräsidenten zu stützen (Abbas ja, Odeh nur mit Bedingungen und nur Gantz 2019). Das steht im Spiel nicht in den Daten, ein Wert je Chef wäre neu. Ohne deine Entscheidung baue ich das nicht.

## Entscheidung 13, FJ (gebaut hinter KT_AN=anliegen_beitritt)

Tritt eine Partei einer Regierung bei (Bildung oder Erweiterung), bekommt jeder Überzeugte in ihr Groll gegen die eigene Partei wie bei einem Zugeständnis an die Partner (Kernachse 30 mal 0,5 eigene Partei mal 0,5 Partner, mal Typ 1,5, mal Anteil), wenn im Abkommen auf seiner Kernachse nichts für ihn herauskommt (kein Koalitionsgesetz der Partei auf dieser Achse, kein Ressort der Partei, dessen Hauptachse sie ist). Kernachse ist sein Anliegen nach 252 (die Achse mit der größten Abweichung von der Mitte seines Milieus), weil die Kernachse seines Milieus bei Levy Sicherheit wäre und Yisrael Beiteinu 2016 mit Verteidigung genau die bekam. Levy hat das Anliegen Wirtschaft.

Kritisch vorab. Mit diesen Faktoren sind es bei Levy (pragmatisch) 5,6 Punkte, sie tritt bei Groll 60 aus. Die Regel allein kann sie 2016 also nicht aus der Partei bringen, die Messung (v378, v379, 72 Läufe) zeigt, wie weit sie kommt. Soll der Beitritt ohne Anliegen mehr zählen, wäre das der volle Wert einer Entscheidung gegen die Kernachse (30 mal Typ mal Anteil, bei Levy 22,5) oder ein Wert je Gesetz der Partner in der Legislatur.

Messung v378 (FJ, Startwerte 0 bis 35, sonst Standard v374). 10 außerhalb des Bands wie v374, Austritte vor 2019 nach Typ genau wie v374 (Volkstribun 23, Überzeugter 20, Karrierist 4, Egoist 2), Startleute des Likud weg 5,08 je Lauf (v374 5,03). Levy tritt nie aus, bleibt 17, geht nach einer Wahl 6 mal zum Likud, gründet 4. Keine Massenaustritte. Dauer 1441 s, 77,5 s je Lauf, 7,2 Wahlen. Befund, wie vorab gerechnet reicht die Regel mit den Faktoren eines Zugeständnisses (5,6 Punkte bei Levy) nicht für ihren Austritt 2016. Die zwei stärkeren Fassungen stehen oben, Entscheidung bei dir. Gegenprobe v379 (Startwerte 100 bis 135) gegen v380, Austritte vor 2019 genau gleich (Volkstribun 18, Überzeugter 15, Karrierist 3), Levy bleibt 18 (v380 19), 12 außerhalb des Bands wie v380, Dauer 1399 s, 76,6 s je Lauf. Die Regel greift (Spur Lauf 0, Bildung 2015 mit YB, Einträge für Levy, Ariel und Smotrich), der Groll ist zu klein für eine Wirkung.

## Fragen an Pascal

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FF (aus v33) | Levin und Hotovely auf prinzipientreu? | beide kompromisslos in den Daten, ohne Beleg für einen Austritt oder eine Abstimmung gegen die Partei | ja |
| FS (aus v33, neu gemessen) | Soll das Jüdische Heim 2015 Justiz als Bedingung haben, auch wenn der Verhandlungstest 2015 dann mit der Zionistischen Union bildet? | ohne die Bedingung nimmt der Likud mit den kleinen Ministerien Justiz und lässt UTJ Wissenschaft und Landwirtschaft, mit ihr stimmt 2015 fast genau, aber in 6 von 36 Läufen keine Regierung und eine feste Prüfung rot | nein so. Geprüft, Likud und Jüdisches Heim werten Justiz aus den Gesetzen gleich (je 5,1), beim Jüdischen Heim erst an fünfter Stelle hinter Bildung 19,0, Finanzen 19,0, Verteidigung 16,3, Bau 8,6. Die Prüfliste in abgeleitet.py erwartet beim Jüdischen Heim „Richterwahl“. Geprüft auch Justiz als zweites Wunschressort des Jüdischen Heims statt als Bedingung (KT_AN=jh_justiz_wunsch), verworfen, der Likud nimmt Justiz trotzdem zuerst (größter Anspruch) und test_regierung_2015 wird rot. Die Ursache ist die Reihenfolge, der größte Anspruch wählt zuerst. Echt bekam jeder Partner seine Kernressorts, der Likud den Rest. Der volle Tausch (FAC, Partner zuerst) holt YB 2015 in die Regierung. Ohne neue Idee bleibt B aus, Entscheidung bei dir |
| FV | Sollen die Milieu-Verhältnisse beim Volkstribun auch sein Ansehen als Kandidat anderthalbfach treffen? | das Doc sagt „Milieu-Verhältnisse wirken bei ihm anderthalbfach“, der Code tut es nur für seine Partei. Ben-Gvir hätte bei den Traditionellen 64 statt 59 | gemessen (v376 mit Bühne), Ben-Gvir Juni 2022 Bekanntheit 42, Ansehen 46, Traditionelle für Otzma 3,8 % (v374 3,5), ohne messbare Wirkung. Ja als Berichtigung nach dem Doc, für Otzma aber nicht die Lösung |
| FW | Sollen Prioritäten und Bedingungen im Verhandlungstest vor jeder Bildung neu gerechnet werden? | sie stehen wie die Wunschressorts seit dem Laden auf dem Stand von 2015, Haltungen ändern sich im Lauf | gemessen (v388) und verworfen. Neu gerechnet verliert Kulanu 2015 Finanzen als Bedingung, der Likud nimmt Finanzen in 34 von 36 Läufen (echt Kahlon), Kulanu Inneres 35, YB sitzt 2015 mit Religion in der Regierung (echt nicht). 12 außerhalb des Bands, Likud 10 % 2019b 14,5. Prioritäten und Bedingungen bleiben auf 2015, Wunschressorts frisch |
| FX | Soll „nichts wert“ in der Verteilung relativ gelten (ein Partner wertet das Ressort mindestens doppelt so hoch)? | fast jede Partei hat an jedem Budget der kleinen Ministerien einen kleinen Wert, die Regel nach Wert 0 greift deshalb kaum | gemessen (v383), UTJ hält Kultur nie mehr, Wissenschaft und Landwirtschaft aber weiter. Nur zusammen mit B sinnvoll, B wartet auf FS |
| FY | Was bringt das Gesetz Wahlen verschieben auf die Tagesordnung? | die Regel verschiebt jetzt auch Kommunalwahlen, aber es gibt keinen Anlass, der das Gesetz einbringt. Echt kam 2023 ein eigenes Gesetz gleich nach dem Überfall, mit breiter Mehrheit | im Krieg (Überfall oder Einsatz mit großem Anlass) bringt die Regierung es für die Kommunalwahl ein, die in den nächsten 6 Monaten ansteht, Dauer 4 Monate wie 2023 (neue Regel, nicht gebaut) |
| FAA | Soll auch die stärkste Partei einer alten Liste Plätze nach ihrer Umfrage verlangen? | das Doc sagt „jedes Mitglied“, der Code nimmt die stärkste aus. Deshalb verlangt Ta'al 2019 mit einem Drittel der Stimmen der Liste nichts, obwohl der alte Schlüssel ihm 15 % gibt | ja, Berichtigung nach dem Doc, gebaut hinter KT_AN=kopf_fordert, Messung v385 |
| FAB | Soll eine Partei außerhalb beider Lager mit pragmatischem Chef die Chance zählen, im Patt die fehlenden Sitze zu bringen? | Vorbild Ra'am 2021, Abbas trennte sich von der Vereinten Liste, um mit jeder Seite verhandeln zu können. Auf einer Liste mit einem Partner, der niemanden empfiehlt (Balad), ist die Chance 0 | gemessen (v386) und verworfen, es geht Hadash statt Ra'am. Neuer Vorschlag, Bereitschaft zur Stütze als eigener Wert je Chef (Abbas ja, Odeh nein), nur mit dieser kann die Chance im Patt zählen. Neu in den Daten, deshalb deine Entscheidung. Kritisch vorab, auch dann geht Ra'am kaum, solange es allein bei 1,6 % liegt (echt 3,8 % 2021, Problemliste 57), die Chance im Patt ist allein fast 0 |
| FZ | Sollen die Schwellen der verhassten Partei auf 60 bis 150 statt 100 bis 140 Punkte außerhalb der Spanne? | das Doc nennt Ra'am 2021 für die rechten Milieus als Beispiel, nach der Formel löst Ra'am bei Traditionellen und Peripherie nichts aus (90 außerhalb) | gemessen (v377), ohne Nutzen solange Ra'am nie regiert, Likud schwächer. Zurückstellen bis 51 gelöst ist |
