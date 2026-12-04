# Problemliste v1 (Stand 4. Dezember 2026, 23 Uhr)

Sammlung aller offenen Probleme der Eichung und des Verlaufs, mit dem, was wir über sie wissen, was probiert wurde und was wir daraus gelernt haben. Grundlage sind der Verlaufstest v49 (18 Läufe, Datei verlauf_v49.txt), das Prüfskript für M vom Abend und die Arbeit der letzten Tage. Der Rabbiner (Commit 56771e9) ist nach v49 eingebaut und noch nicht im Verlaufstest geprüft.

Kennzeichen Ü heißt übernommen oder belegt, S heißt frei gesetzt.

## Übersicht

| Nr | Problem | Stand | Vorrang |
| --- | --- | --- | --- |
| 1 | Kulanu zu stark, kein Anschluss an den Likud | offen, Ursache gefunden | hoch |
| 2 | Shas bricht ein | weitgehend gelöst | prüfen |
| 3 | nationalreligiöses Lager zu groß, Otzma zu stark | offen | hoch |
| 4 | Auflösungen und gescheiterte Bestätigungen | offen, Richtung hat sich gedreht | hoch |
| 5 | Yesh Atid verschwindet, der Einbruch der Zionistischen Union fehlt, keine große Mittepartei 2019 | offen | hoch |
| 6 | Likud zu schwach | offen | hoch |
| 7 | Tkuma fällt weg | besser | mittel |
| 8 | Haredim leicht zu klein | offen | mittel |
| 9 | arabische Listen zu stark | offen | mittel |
| 10 | Listenverhandlung 2015 (Yachad und Otzma) | offen | mittel |
| 11 | Stichwahl Jerusalem mit Kahanisten | offen, nach O1 bis O3 nicht neu geprüft | niedrig |
| 12 | keine Rotationsregierungen | offen | mittel |
| 13 | Unruhen der Nationalreligiösen | offen | mittel |
| 14 | Startkoalition und ältere Vorschläge | offen | niedrig |
| 15 | Zustand bleibt im selben Prozess hängen | offen | niedrig |
| 16 | Groll Lapid und Lieberman, Doc gegen Daten | offen | niedrig |
| 17 | Wirtschaftsflügel je Milieu (K) | geplant | hoch |
| 18 | Protestpartei der Ultraorthodoxen, Rat oder Rabbiner | Entscheidung offen | niedrig |
| 19 | Ältere Punkte (Renteneintrittsalter, Audit 12 bis 17, Kipppunkt Autonomiebehörde Befund 102, Auslöser arabischer Unruhen, Befunde v4 hochladen) | offen | niedrig |

## Verlaufstest v49 im Überblick

| Wahl | Größe | echt | 10 % | Mitte | 90 % | trifft |
| --- | --- | --- | --- | --- | --- | --- |
| 2015 | rechts / arabisch / Likud / Haredim | 51 / 13 / 30 / 13 | | 53 / 14 / 31 / 13 | | ja |
| 2019a | Likud | 35 | 12 | 25 | 31 | nein |
| 2019a | arabisch | 10 | 15 | 16 | 18 | nein |
| 2019a | Haredim | 16 | 12 | 13 | 19 | knapp |
| 2020 | Likud | 36 | 16 | 25 | 33 | nein |
| 2022 | Haredim | 18 | 12 | 14,5 | 17 | nein |
| 2022 | rechts | 64 | 44 | 57,5 | 64 | knapp |
| 2026 | arabisch | 19 | 14 | 15 | 17 | nein |

Weitere Zahlen aus v49. Wahlen 2019 bis 2022 im Median 3 (echt 5). Rotation in 0 von 18 Läufen. Mittepartei über 30 Sitze 2019 bis 2020 in 0 von 18. Regierung ohne Likud in 11 von 18. Unruhen je Milieu über alle Läufe Araber 43, Nationalreligiöse 34, Peripherie 3. Otzma allein 2019a in 2 Läufen bei 15 Sitzen. Läufe ohne Tkuma 2019a 4, ohne Yesh Atid 2019a 4 und 2022 14, ohne Shas 0.

## Der wichtigste Befund vom 4. Dezember (gilt für fast alle Probleme)

Der Ausgangswert (eine Konstante je Liste, seit P neu geplant je Partei und Milieu) gleicht 2015 aus, was das Modell nicht selbst erklärt. Er halbiert sich bei jeder Wahl. Nach zwei bis drei Wahlen entscheidet also fast nur noch der Rest des Modells (Positionen, Bindung, Kandidaten, Laune, Wahlkampf). Das Doc sagt dazu, das Modell soll selbst erklären, was bisher der Ausgangswert ausglich, damit sein Abklingen nichts kippt.

Rechnung ohne Ausgangswert, Liste 2015, Stimmen in Prozent (Prüfskripte m_null.py und m_null2.py)

| Variante | Fehler Land | Likud | ZU | Yesh Atid | Kulanu |
| --- | --- | --- | --- | --- | --- |
| heute (Gewicht 2,6, Schmerzgrenze prag 80, prinz 60) | 102 | 25,8 | 10,0 | 11,0 | 9,0 |
| Gewicht der Positionen 6 | 107 | 23,3 | 10,7 | 12,3 | 11,1 |
| Gewicht 12 | 180 | 19,1 | 11,4 | 13,3 | 15,6 |
| Schmerzgrenze prag 50 | 128 | 20,5 | 10,5 | 12,6 | 11,7 |
| prag 35, prinz 40 | 227 | 17,1 | 9,4 | 14,1 | 13,2 |
| Bindung 1,5 statt 0,9 | 105 | 27,8 | 10,7 | 10,4 | 6,5 |
| Bindung 2,5 | 128 | 29,8 | 11,9 | 9,5 | 4,4 |
| Lage der Pragmatischen 0,5 statt 0,25 | 129 | 26,4 | 8,8 | 10,9 | 8,3 |
| Kandidat eta 1,0 statt 2,3 | 101 | 21,5 | 10,8 | 12,0 | 8,6 |
| echt 2015 | | 23,8 | 19,0 | 9,0 | 7,6 |

Gelernt
- Mehr Gewicht auf den Positionen und engere Schmerzgrenzen machen Kulanu stärker, weil Kulanu geometrisch in der Mitte von Peripherie, Traditionellen, Drusen und Russischsprachigen liegt. Ohne Ausgangswert holt Kulanu 33 % der Peripherie, 29 % der Drusen, 16 % der Russischsprachigen.
- Die Zionistische Union erklärt das Modell nur zur Hälfte (etwa 10 statt 19 %), in allen Varianten. Daher kommt ihr Einbruch im Spiel.
- Eine stärkere Bindung hält etablierte Parteien und schwächt neue Personenparteien, das passt zu Israel. Sie macht aber Yachad und Meretz sehr klein und UTJ größer, also nicht frei erhöhen, sondern mit eichen.
- Ein Fehler im Zwischenspeicher der Geometrie ließ geänderte Schmerzgrenzen wirkungslos (behoben). Prüfskripte vom 4. Dezember vor diesem Fix, die Schmerzgrenzen änderten, sind ungültig.

## 1 Kulanu zu stark, kein Anschluss an den Likud

Echt. Kulanu 2015 10 Sitze, April 2019 allein 4 Sitze, danach auf der Liste des Likud.

Wissen
- Im Spiel nimmt Kulanu bei pragmatischen Nationalreligiösen etwa 24 %. Grund war die Schmerzgrenze 80 der Pragmatischen und das kleine Gewicht der Positionen.
- Der Kandidat (Kahlon) wirkt nur, wo die Partei Vorauswahl und Schmerzgrenze besteht. Der Code entspricht hier dem Doc.
- Der Anschluss läuft über den Wert in buendnis._wert, die Zusage an den Chef zählt mal Ämtergewicht ((20 × Chance + 10) × Ämtergewicht).

Probiert
- M2 (engere Schmerzgrenze der Pragmatischen) und höheres Gewicht der Positionen. Ergebnis siehe Tabelle oben, beides verschlimmert Kulanu ohne Ausgangswert.

Gelernt
- Kulanu ist kein Problem der Nationalreligiösen allein, sondern der Geometrie in Peripherie, Drusen und Russischsprachigen. Die pragmatische Peripherie liegt auf Sicherheit bei etwa +20, der Likud bei +65, Kulanu bei +30.
- Ob der Anschluss nach den Änderungen der letzten Tage zustande kommt, ist nicht neu geprüft.

## 2 Shas bricht ein

Wissen und Versuche
- Befund 125, zwei Parteien mit eigenem Rat teilen sich keine Wähler als ähnliche Parteien.
- D, Anhänger einer geistigen Führung haben keine Angst vor der Hürde.
- N, wer einer geistigen Führung folgt, wechselt zwischen ihnen nur über die Bindung (im Modell wird für prinzipientreue und kompromisslose Ultraorthodoxe alles außer der Bindung über die Listen mit geistiger Führung gemittelt).
- Wirksamkeit aus dem Schnitt der letzten 3 Umfragen, vorher kippte eine einzelne Umfrage Shas zwischen 16 und 27 % bei den Haredim.

Stand v49. Shas fehlt in keinem Lauf. Mit P neu kommt Shas bei den Ultraorthodoxen auf 31 % (Ziel etwa 28).

Gelernt. Eine Umfrage als Grundlage für Entscheidungen der Wähler ist zu unruhig. Rabbiner und Rat sind seit heute getrennt (siehe 18), das muss im Verlaufstest neu geprüft werden.

## 3 Nationalreligiöses Lager zu groß, Otzma zu stark

Echt. Otzma 2019b allein 1,88 %, unter der Hürde.

Wissen
- Der Ausgangswert hing an der Liste. Mit Regel 49 behielt eine Partei, die eine Liste von 2015 verlässt, deren Wert in ihren Zielmilieus. Otzma bekam so bei den Nationalreligiösen den vollen Wert der Liste Yachad.
- Marzel ist Chef von Otzma (Volkstribun, kompromisslos). O3 verhindert, dass er Otzma zu den Traditionellen zieht. Seine Abspaltungen sind weg.

Gewünschte Reihenfolge bei den Nationalreligiösen (Entscheidung des Nutzers)

| Anteil | Reihenfolge |
| --- | --- |
| pragmatisch | JH vor Likud vor Tkuma, Otzma mit viel Abstand |
| prinzipientreu | JH vor Tkuma, Tkuma knapp vor oder gleich Likud, Otzma mit Abstand |
| kompromisslos | Tkuma und JH ähnlich, dann Otzma, Likud kaum |

P neu im Prüfskript (Ausgangswert je Partei und Milieu, Stand 2015)

| Gruppe | JH | Tkuma | Likud | Otzma | Kulanu |
| --- | --- | --- | --- | --- | --- |
| pragmatisch | 30,1 | 17,2 | 32,1 | 12,9 | 7,3 |
| prinzipientreu | 40,7 | 28,3 | 16,2 | 14,2 | 0,1 |
| kompromisslos | 32,5 | 44,5 | 4,2 | 18,3 | 0,0 |

Gelernt. Werte, die nur innerhalb einer Liste stimmen, aber nicht mit den anderen Listen im selben Milieu geeicht sind, fliegen auseinander, sobald sich Listen ändern. Deshalb P neu.

## 4 Auflösungen und gescheiterte Bestätigungen

Ursprünglich zu viele Auflösungen. In v49 im Median nur 3 Wahlen 2019 bis 2022 (echt 5), Spanne 1 bis 6. Nach den Änderungen am Wählermodell nicht neu untersucht. Der Verlaufstest schreibt die Ursachen der Neuwahlen mit (neuwahl_ursachen).

## 5 Yesh Atid, Einbruch der Zionistischen Union, keine große Mittepartei

Echt. Die ZU fiel 2016 bis 2018 in den Umfragen, Yesh Atid stieg. 2019 kam Blau Weiß mit über 30 Sitzen.

Wissen
- Im Spiel stürzt die falsche Partei ab, Yesh Atid fehlt 2022 in 14 von 18 Läufen.
- Ohne Ausgangswert erklärt das Modell die ZU nur zur Hälfte.
- Eine große Mittepartei 2019 bis 2020 gibt es in keinem Lauf. Gantz, Ashkenazi und Barak stehen in den Startdaten mit Partei Zehut als Platzhalter.

Probiert. Flüsse der Wähler mit fluss.py und fluss2.py, wohin Lapid seine Wähler verliert (Ergebnis damals Awoda statt umgekehrt).

## 6 Likud zu schwach

2019a im Schnitt 22,6 bis 25 statt 35. Ohne Ausgangswert ist der Likud 2015 nicht zu schwach (25,8). Verluste entstehen also im Verlauf, über Laune, Kandidaten, Abspaltungen oder Bindung. Nicht im Detail untersucht.

## 7 Tkuma

Echt war Tkuma 2015 die Nummer 1 der Radikaleren, JH die der Gemäßigteren, Otzma die radikale Randgruppe. Tkuma fehlte 2019a vorher in 7, jetzt in 4 Läufen.

Probiert und gelernt
- F, Positionen und Gewichte so, dass Tkuma radikaler ist als JH.
- G, weiche Wahl innerhalb einer gemeinsamen Liste, mit derselben Streuung wie zwischen Listen. Vorher hatte Tkuma bei gemäßigten Nationalreligiösen 0 %, Teil einer Liste zu sein war ein Nachteil.
- 7, die Eichung rechnet mit dem eigenen Chef jedes Partners als Kandidat wie das Spiel. Vorher zog Uri Ariel Tkuma im Spiel um 0,67 herunter, die Eichung kannte das nicht.

## 8 Haredim leicht zu klein

13 bis 14,5 statt 16 bis 18 nach 2019. Wachstum des Milieus und Beteiligung nicht untersucht.

## 9 Arabische Listen zu stark

15 bis 16,5 statt 10 bis 13 (2019a, 2021, 2022). Nicht untersucht. Unruhen sind bei den Arabern am häufigsten (43).

## 10 Listenverhandlung 2015

Yachad und Otzma sollen 2015 gemeinsam antreten, im Spiel landen sie zum Teil auf der Liste von JH. Nicht untersucht.

## 11 Stichwahl Jerusalem

Marzel wurde in einem Lauf mit UTJ Bürgermeister von Jerusalem. Seit O1 bis O3 (Bekanntheit nach Parteistärke, PR nur bis zur Grenze, Zug nur in passende Milieus) nicht neu geprüft.

## 12 Rotation

0 von 18 Läufen. Rotation ist im Doc ein Verhandlungspunkt mit Wechsel zur Halbzeit. Warum sie nie zustande kommt, ist nicht untersucht.

## 13 Unruhen der Nationalreligiösen

34 über alle Läufe, ein Lauf hat 19 Unruhen insgesamt. Nicht untersucht.

## 14 Startkoalition und ältere Vorschläge

Ermittlungen, Puffer bei Koalitionen, eigene Ministerien des Ministerpräsidenten zur Hälfte, Partner ohne Ministerium. Startkoalition kam zuletzt in 17 von 20 Prüfungen zustande (Befund 125).

## 15 Zustand im selben Prozess

Mehrere Spiele im selben Prozess beeinflussen sich (Befund 123, Startprüfung deshalb mit eigenem Prozess je Startwert). Ursache nicht ganz beseitigt.

## 16 Groll Lapid und Lieberman

Im Doc stehen 50 und 40, in den Daten 70 und 65 (Befund 121). Klären, was gilt.

## 17 Wirtschaftsflügel je Milieu (K)

Geplant. Sozialer Flügel links mit mehr Gewicht auf Wirtschaft, liberaler Flügel rechts, Größe aus den Lebenslagen, nur wo es wirkt (macht keinen Haredi zum Awoda-Wähler). Erklärt Shas bei den Traditionellen über die Sozialpolitik. Kann auch Kulanu in der Peripherie betreffen.

## 18 Protestpartei der Ultraorthodoxen

Seit heute hängt ein Rabbiner an einer Person, ein Rat an der Partei. Haredi Public 2026 ist Vorbild für einen Rabbiner, eine Protestpartei der prinzipientreuen oder kompromisslosen Ultraorthodoxen bekommt nach dem Doc aber einen Rat. Vorschlag ist ein Rabbiner, Entscheidung des Nutzers offen.

## Allgemeine Lehren

- Keine Sonderregeln. Jede Lösung muss ein Mechanismus sein, der für alle Parteien gilt, Varianten je Milieu sind erlaubt, wenn jedes Milieu seine Version hat.
- Ziel der Eichung sind immer die echten Stimmen, nicht der letzte Stand des Modells.
- Eichungen müssen genau so rechnen wie das Spiel (gleiche Kandidaten, gleiche Listen, gleiche Zusätze).
- Eine Normierung im Logarithmus muss über die Summe der Exponentialwerte laufen, nicht über den Mittelwert (sonst war die Liste aufgebläht, Likud 19 und ZU 34 beim Start).
- Streuung ist nicht Zufall. Sie verteilt zwischen realistischen Optionen.
- Pragmatisch heißt nicht, alles ist egal, sondern Kompromisse eingehen, um wenigstens einen Teil zu bekommen.
- Die Beliebtheit nach einer Wahl wird gegen die Erwartung (Schnitt der letzten 3 Umfragen) gemessen, nicht gegen die alten Sitze.

## Werkzeuge

| Werkzeug | Zweck |
| --- | --- |
| sh tests/verlauf/start.sh 18 | Verlaufstest, 18 Läufe, etwa 14 Minuten, Ausgabe in /tmp/verlauf, Auswertung am Ende |
| python3 -m pytest -q tests/test_listen_2015.py | Listen 2015, etwa 40 Sekunden |
| uebergabe/diag/m_eich.py | P neu eichen, Aufruf mit Gewicht und Schmerzgrenzen |
| uebergabe/diag/m_null.py, m_null2.py | Bild ohne Ausgangswert |
| uebergabe/diag/fenster4.py | Zerlegung des Nutzens je Gruppe (Startwert, von, bis, Parteien, Milieu) |
| uebergabe/diag/spur.py, ausw.py | Anteile im Zeitverlauf |
| uebergabe/diag/parteien.py | mittlere Sitze je Partei über ein Verlaufsverzeichnis |
| uebergabe/diag/fluss.py, fluss2.py | Wählerflüsse zwischen zwei Tagen |
| uebergabe/diag/zus.py, zus2.py, start2.py | Zusammensetzung nach Milieu und Untergruppe |

Die Skripte stammen aus /tmp/diag und haben dort zum Teil feste Pfade, vor dem Einsatz prüfen.
