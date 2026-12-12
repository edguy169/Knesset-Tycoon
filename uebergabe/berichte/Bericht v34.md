# Bericht v34 (12. Dezember 2026, Folgeauftrag zu Bericht v33, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v356, Stand b0bd5b5, Verlauf und Messungen bis v368 in Bericht v33 |
| Jetzt | Standard v369 (272 bis 279), 9 außerhalb des Bands, feste Tests grün, Dauer 1450 s (79 s je Lauf, 6,9 Wahlen je Lauf). Gegenprobe v370 läuft |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 280, Fragen ab FV, Problemliste ab 68 |
| Messschalter für den alten Stand | KT_AUS=anklage_junior (FT), amt_entzug (FI), unruhen_anschlag (FM), ki_nation_arab (FD), liste_gleich (FU) |
| Vorschläge hinter Schaltern | KT_AN=kleine_ministerien (B, dazu klein_kopf FQ verworfen, jh_justiz FS), streit (FH, bleibt aus), levy_prinz (alt, ersetzt durch Schritt FJ) |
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

### Warum trotz 115 Abwerbungen 2015 (Spur)

Im alten Standard v365 (mit 115, ohne 273) gingen 2015 40 Likud-Leute durch Abwerben in eine andere Partei mit Sitzen (27 Karrieristen, 13 Strippenzieher), alle am 30. März 2015, der ersten Woche, in der Abwerben erlaubt ist (vorher gelten die Startdaten bis zur ersten Wahl). Meist Ayoob Kara (Jüdisches Heim) und Ze'ev Elkin (Yisrael Beiteinu).

Spur Lauf 17, Stand 23. März 2015 (werkzeug, Aufruf mit summe_beitritt)

| Person | Typ, Bekanntheit | gebunden | Likud (eigene) | Ziel mit Zusage | Ziel ohne Zusage | Kosten Sitz |
| --- | --- | --- | --- | --- | --- | --- |
| Ayoob Kara | Karrierist, 40 | ja (Likud) | 33,9 | Jüdisches Heim 42,1, Kulanu 44,1, Yisrael Beiteinu 43,3 | 22,0, 16,1, 16,6 | 8,0 |
| Ze'ev Elkin | Strippenzieher, 50 | ja (Likud) | 41,7 | Yisrael Beiteinu 44,9, Jüdisches Heim 38,4 | 24,9, 23,3 | 10,0 |

Befund. Die Bindung ist gesetzt (nach der Wahl 2015 aus den Sitzen), die Kosten der Aufgabe des Sitzes werden in der Summe abgezogen, auch beim Angebot. Es liegt am Wert. Die Zusage eines Amts bringt dem Karrieristen bis +40 (20 mal Chance zu regieren mal Ämtergewicht 2), netto rund +20, der Sitz kostet ihn bei Bekanntheit 40 nur 8. Rechtlich ist der Weg möglich (wer seinen Sitz vorher aufgibt, ist kein Abtrünniger), echt kam er bei bekannten Likud-Leuten 2015 bis 2019 nie vor. Eichung von SITZ_AUFGABE (S) mit 0,2, 0,5, 0,8 und 1,2 bis April 2019 eingereiht (k02 bis k12). Gegenprobe Gabbay, er kann wie echt austreten (Groll nach dem Eintritt von Lieberman) und später als Parteiloser frei der Arbeitspartei beitreten, dort zählen die Kosten nicht. Spur Lauf 17, Juni 2016, Gabbay gebunden, Bekanntheit 32, Kulanu 18,7, Arbeitspartei 22,2 mit Kosten 6,4.

### Prüfung, ob diese Runde weitere Regeln doppelt gebaut hat (nach Inhalt in doc_aenderungen, Code, Berichten und Problemlisten)

| Regel dieser Runde | gefunden | Ergebnis |
| --- | --- | --- |
| 272 (FT) angeklagter Egoist nicht als Juniorpartner | 21, 41, 178, 216 Abzug der Partner unter einem angeklagten Verhandler, 191 Ankündigung | kein Doppel, die alten Regeln gelten für Partner unter einem angeklagten Kopf, 272 für den angeklagten Chef als Partner |
| 274 (FI) Ressort verloren wie gebrochene Zusage | 241 (Übergangen in der Nachverhandlung, +30 mal Typ, wer sein Amt verliert) | kein Doppel, aber gestapelt. Wer in der Nachverhandlung sein Ressort verliert, bekommt beides, 30 mal Typ als übergangen und 60 als gebrochene Zusage. So gemessen in v340, aber im Bericht v33 nicht genannt |
| 275 (FM) Unruhen auf die Stimmung | 70 (gemessen ohne Änderung), Lage der Regionen (lage_reize) bei Unruhen | kein Doppel, Unruhen wirkten bisher nur auf Lage, Diskriminierung und Verhältnis |
| 276 (FD) Nationalstaatsgesetz Kerninteresse arabisch | 54, 63 (Empörung der arabischen Bürger 2018 nach den Auslösern des Docs) | kein Doppel, das Wählermodell kennt das Gesetz schon als verhasst, 276 gilt für die Parteien |
| 277 (FU) Bindung auf der Liste | Entscheidung vom 6. Dezember, Schalter liste_alle | Fortsetzung, kein Doppel |
| FH Streit (aus) | 148 Streit um die Richtung, Verdruss beim Zerfall einer Liste | kein Doppel, 148 löst Abspaltungen aus, der Verdruss gilt nur für Listen |
| 262, 263, 268, 270 | Berichtigungen und Eichung bestehender Regeln | kein Doppel |

Fehler von mir. Im Bericht v33 stand, das Doc kenne die Regel gegen Überläufer nicht. 115 war gebaut, ich hatte nur nach dem Gesetz und nicht nach dem Inhalt gesucht.

## Fragen an Pascal

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FF (aus v33) | Levin und Hotovely auf prinzipientreu? | beide kompromisslos in den Daten, ohne Beleg für einen Austritt oder eine Abstimmung gegen die Partei | ja |
| FS (aus v33) | Justiz 2015 beim Jüdischen Heim | offen bis die Verteilungsregel aus Punkt B steht | neu messen nach B |
