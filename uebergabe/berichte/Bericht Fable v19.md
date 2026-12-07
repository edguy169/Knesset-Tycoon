# Bericht Fable v19 (7. Dezember 2026, Übernahme nach Bericht v18)

Gültiger Testlauf v140, 36 Läufe, 11,8 Minuten auf der Uhr (710 Sekunden, reine Rechenzeit aller Läufe 1381 Sekunden). Vergleichsläufe v138 (nur AP und AR) und v139 (dazu AS). S heißt frei gesetzt, Ü hochgerechnet oder vereinfacht.

Ich halte an, weil vier Entscheidungen fehlen und der Platz dieses Gesprächs zur Neige geht. Fertig sind die Punkte 1 und 2 der Arbeitsliste. Die Punkte 3 bis 5 sind je Glied gemessen, ein Glied von Punkt 4 ist gebaut und markiert, behoben sind sie nicht. Die Punkte 6 bis 8 sind neu gemessen.

## Kritisches

1. AS trägt allein nicht. Gantz allein kommt jetzt auf 5 bis 11 Sitze (Mitte 7, vorher 4 bis 7, echt 13 bis 15). Der Hebel ist begrenzt, selbst mit 80 % der ganzen Aussicht seines Lagers käme er nur auf 9 Sitze (Lauf 1, uebergabe/diag/as_probe.py). Was ihm vor allem fehlt, ist die Bindung der Wähler. In der Liberalen Mitte hat Yesh Atid 0,36 bis 0,87, die Arbeitspartei bis 0,25, eine neue Partei 0 (uebergabe/diag/gantz_nutzen.py). Mittepartei über 30 weiter in 0 von 36 Läufen.
2. AS brauchte zwei Zusätze, sonst zeigte es falsches Verhalten. Erstens die Antwort „keiner von ihnen“. Ohne sie bekam ein Kandidat mit Ansehen 51 die ganze Eignung seines Lagers, die Union verlor 2015 so 2,5 Punkte an Meretz. Zweitens zählen Partner in der Regierung eines anderen nicht als Bewerber. Ohne das hatte Kahlon als beliebter Finanzminister 2018 mehr Aussicht auf das Amt als Netanyahu (Eignungsanteil 0,53 bis 0,63 gegen 0). Der zweite Zusatz ist ohne deine Entscheidung gebaut und markiert, Frage AU.
3. Die Laufzeit kam nicht aus dem Code. Auf derselben Maschine braucht der Stand v137 695 Sekunden, der Stand v133 762. Zurückzubauen war nichts, siehe Punkt 1.
4. Rechts scheitert weiter keine Liste an der Hürde. Die Stimmen rechts vom Likud stimmen, sie sitzen im Spiel aber auf gemeinsamen Listen (Jüdisches Heim mit Tkuma in 17 Läufen, in 13 weiteren dazu Yachad, Otzma oder eine neue Partei, gezählt in v139). Die Neue Rechte entstand nie, weil Bennett wegen einer Sperre gar keinen Wunsch haben konnte. Die Sperre ist gelockert (148, markiert, Frage AV). Er geht jetzt in 3 von 36 Läufen, in einem vor April 2019, und holt dort 10 Sitze. Zehut bekommt in keinem Lauf einen Sitz und praktisch keine Stimmen.
5. test_richtung ist grün, die Zelle der Kompromisslosen aber nur um 0,2 Punkte (Tkuma 37,9, Jüdisches Heim 47,7, Grenze 10). Tkuma liegt weiter hinter dem Jüdischen Heim. Die Nähe ist für beide gleich (−0,04), es entscheiden Bennett als Kandidat und der Bonus für das Amt. Das ist nicht behoben.
6. Der Aufruf sh tests/verlauf/start.sh 18 rechnet 18 Läufe, nicht 36. Die gültigen Läufe sind mit start.sh 36 gerechnet.

## Entscheidungen für dich

| Nr | Frage in einfachen Worten | Mein Vorschlag |
| --- | --- | --- |
| AU | Wenn Wähler überlegen, wer Ministerpräsident werden kann, soll dann ein Parteichef zählen, der gerade als Minister in der Regierung eines anderen sitzt | Nein, er zählt nicht als Bewerber gegen seinen eigenen Regierungschef. Vorbilder Lapid 2013 bis 2014 und Gantz 2020 bis 2021 unter Netanyahu, Bennett stieg 2020 erst in der Opposition (diese drei aus dem Gedächtnis, nicht nachgeschlagen). Gebaut und markiert (147) |
| AV | Ein ehrgeiziger Chef will seine Partei für ein neues Milieu öffnen. Bisher ging das nur, wenn er selbst in dieses Milieu passt (deine Entscheidung vom 4. Dezember wegen Marzel). Soll es auch reichen, wenn ein bekannter Mitstreiter aus diesem Milieu in der Partei ist | Ja. Vorbild Bennett mit Shaked Ende 2018, er religiös, sie säkular. Otzma bleibt gesperrt, dort gibt es keinen solchen Mitstreiter. Gebaut und markiert (148) |
| AW | Welches Ministerium will Yisrael Beiteinu am meisten. Im Spiel steht die Religion vorn (Stärke 21,0), dann Verteidigung (16,8) und Inneres (9,3), ausgerechnet aus den Gesetzen | Verteidigung als festes erstes Wunschressort, so wie beim Jüdischen Heim die Bildung (Ü). Belege unten. Lieberman verlangte nie das Religionsministerium, seine Forderungen zu Religion und Staat waren Gesetze. Nicht geändert |
| AX | Wann verlässt ein Chef die eigene Partei, um eine breitere zu gründen. Heute erst, wenn sich über Jahre genug Ärger angesammelt hat, und der baut sich fast so schnell ab, wie er entsteht (etwa 5 Punkte in 4 Wochen dazu und etwa 5 weg, in drei von vier verfolgten Läufen blieb er unter 25, die Schwelle ist 50) | Den Schritt an die Wahl binden. Hat er den Wunsch, wird er blockiert und verspricht ihm die Probeumfrage mehr Sitze als die alte Partei, geht er im Jahr vor der Wahl bis zum Stichtag der Listen, so wie Parteilose in diesem Fenster gründen. Vorbild Bennett im Dezember 2018 direkt nach dem Beschluss der Neuwahl. Nicht gebaut |

Belege zu AW. 2015 wurden ihm das Außenministerium und ein zweites Ressort angeboten, er lehnte wegen des Inhalts ab (Nationalstaatsgesetz, Zugeständnisse an die Ultraorthodoxen bei Konversion und Wehrdienst). 2016 nannte er drei Bedingungen, Verteidigung, Rentenreform für Einwanderer und Todesstrafe für Terroristen, und bekam Verteidigung und Einwanderung. 2019 verlangte er wieder Verteidigung und Einwanderung, dazu das Wehrdienstgesetz ohne Änderung. Quellen am Ende.

## Punkt 1, Laufzeit

Beide Stände auf derselben Maschine, je 36 Läufe mit 2 Prozessen (uebergabe/diag/laufzeit_alle.sh).

| | v133 | v137 |
| --- | --- | --- |
| Dauer auf der Uhr | 762 s | 695 s |
| Rechenzeit aller Läufe | 1482 s | 1347 s |
| Koalition je Woche (Sondierung vor dem Rauswurf) | 144 s | 156 s |
| Misstrauen | 88 s | 93 s |
| Regierungsbildung | 328 s | 254 s (381 statt 473 Bildungen) |
| Knessetwahl | 251 s | 171 s (192 statt 247 Wahlen) |

Die neuen Regeln kosten zusammen etwa 20 Sekunden Rechenzeit, die geringere Zahl von Wahlen spart 150. Die 18,2 Minuten des Vorgängers kamen von der Maschine. Der Verlaufstest schreibt jetzt Dauer auf der Uhr und Rechenzeit in die erste Zeile, damit man beides trennen kann.

## Punkt 2, AP bis AS

| Entscheidung | Umsetzung | Messung |
| --- | --- | --- |
| AP Abkommen 2015 als Startdaten | 144 | Block 61 in 23 Läufen, 62 in 4, 60 in 5, 59 in 2, 63 in 2 (v137 61 in 14, darunter 17) |
| AQ Prüfung getrennt | 146 | Block ab 61, Wahl bis Mitte 2018 in 2 von 29, grün. Block 60, in allen 5 Läufen Regierung mit Yisrael Beiteinu, keine zweite Wahl 2015, grün |
| AR test_richtung | 145 | grün, siehe Kritisches 5 |
| AS Eignung des Spitzenkandidaten | 147 | Gantz allein 5, 7, 11 Sitze (unten, Mitte, oben), Liste mit Yesh Atid in 12 statt 7 Läufen |

Gegenproben zu AS. Kahlon 2015, Kulanu 7,64 % statt 7,59 % (echt 7,61). Netanyahu 2015, Likud 23,63 % statt 23,67 % (echt 23,76). Gabbay hat Ansehen 50 und damit keine Eignung. Die Startwahl musste nicht neu geeicht werden. Doppelt gezählt wird nichts, die Beliebtheit steckt schon als Wert des Kandidaten im Nutzen, AS verteilt nur den vorhandenen Bonus im Lager anders.

## Punkt 3, Mittepartei am 9. April 2019 (v140)

| Glied | echt | v137 | v140 |
| --- | --- | --- | --- |
| Gantz allein | 13 bis 15 (Ü) | 4 bis 7 | 5, 7, 11 (14 Läufe) |
| Liste mit Yesh Atid | Februar 2019 | 7 Läufe | 12 Läufe |
| Größe der gemeinsamen Liste | 35 | 11 bis 19 | 13, 15, 19 |
| Arbeitspartei daneben | 6 | 11 bis 16 | 12, 13, 17 |
| Yesh Atid allein | | | 9, 11, 13 (17 Läufe) |

Nächstes Glied ist die Bindung. Die Arbeitspartei hält neben der gemeinsamen Liste ihre Wähler, weil ihre Bindung und ihr Ausgangswert bleiben.

## Punkt 4, Scheitern an der Hürde

| Glied | echt | Spiel | Ursache |
| --- | --- | --- | --- |
| Chef verlässt mit Flügel die eigene Partei | Bennett Dezember 2018 | v139 in 0 Läufen, v140 in 3, davon 1 vor April 2019 | Wunsch war gesperrt (148). Danach fehlt der Ärger, er baut sich so schnell ab, wie er entsteht (Frage AX) |
| neue Liste scheitert | Neue Rechte 3,22 % | Partei Bennett 10 Sitze im einen Lauf | Probeumfrage 7,4 Sitze, kein Scheitern |
| Zehut allein | 2,74 % | kein Sitz, keine Stimmen | nicht untersucht |
| rechts unter der Hürde | 6,0 % | Mitte 0,0 %, über 2 % in 2 Läufen | folgt aus den drei Zeilen darüber |

## Punkt 5, arabische Listen

Sitze im April 2019 13, 14, 16 (echt 10), zwei Listen mit Sitz in 3 von 36 Läufen (echt zwei). Ursache des Anstiegs nach 2015. Die vier arabischen Parteien haben negative Ausgangswerte (−1,45 bis −2,2), das Modell gäbe ihnen von sich aus mehr. Der Ausgangswert halbiert sich mit jeder Wahl, die Liste wächst deshalb auf 14 bis 15. Im Modell wählen nur die Pragmatischen zionistische Parteien (18 % von ihnen, etwa 6 % aller arabischen Wähler). Nach meiner Erinnerung waren es echt deutlich mehr, das ist nicht nachgeschlagen. Die Spaltung selbst ist nicht untersucht. Nicht behoben, weil der Platz nicht reichte.

## Punkte 6 bis 8

| Thema | v137 | v140 |
| --- | --- | --- |
| Otzma ohne Sitz 2026 | 17, rot | 5, grün. Schon in v139 (4), also seit AS. Warum, habe ich nicht untersucht |
| Lieberman, Eintritt über Erweiterung bis Ende 2017 | 3 | 2 |
| Lieberman, Austritt 2017 bis April 2019 | 0 | 0 |
| erste Regierung ab 2019 ohne Yisrael Beiteinu | 23 | 30 |
| Ya'alon verlässt den Likud bis April 2019 | 1 | 5 |
| Kulanu in Umfragen | 10,8 fallend auf 7,2 | 10,5 fallend auf 6,9 (echt 6 bis 7) |
| Yesh Atid in Umfragen 2016 bis 2018 | 13,1 bis 14,8 | 13,5 bis 15,5, im zweiten Halbjahr 2018 10,2 (echt 19 bis 26) |
| Herzog gestürzt bis April 2019 | 14 | 20 |
| Regierung ohne Likud | 2, rot | 3, rot |
| Wahlen 2019 bis 2022 | Mitte 1, höchstens 5 | Mitte 1, höchstens 5, über 2 in 8 Läufen (v137 7), rot |

## Feste Prüfungen

| Prüfung | v137 | v138 | v140 (gültig) |
| --- | --- | --- | --- |
| Werte außerhalb des Bands | 7 | 6 | 6 (arabisch 2019a, 2021, 2022, 2026, Likud 2020, rechts 2022) |
| Wahl bis Mitte 2018, alle Läufe | 14, rot | 6 | 5 |
| davon zweite Wahl 2015 | 8 | 3 | 2 (beide mit Block 59) |
| Block ab 61, Wahl bis Mitte 2018 | 2 von 19 | 1 von 27 | 2 von 29, grün |
| Block 60, zweite Wahl 2015 | 8 von 17 | 1 von 7 | 0 von 5, grün |
| Startwahl, Block 60 bis 62 | 61 in 14, 60 in 15 | 33 von 36 | 32 von 36, Band 60 bis 62, grün |
| Wahlen 2019 bis 2022 | Mitte 1, rot | Mitte 1, rot | Mitte 1, rot |
| Regierung ohne Likud | 2, rot | 1, rot | 3, rot |
| Mittepartei über 30 Sitze | 0, rot | 0, rot | 0, rot |
| Netanyahu gestürzt | 4, ok | 4, ok | 6, ok |
| Rotation in der Startregierung 2015 | 4 | 2 | 1 |
| Otzma ohne Sitz 2026 | 17, rot | 15, rot | 5, grün |
| Meretz ohne Sitz April 2019 | 2 | 3 | 3 |
| Einzeltests | 11 von 12 | | 12 von 12 |

## Für den Nachfolger

Stand ist der Branch fable. Verlaufstest mit sh tests/verlauf/start.sh 36. Neue Schalter zum Vergleich KT_AUS=abkommen_start, amt_ansehen, amt_partner, richtung_mitstreiter. Neue Prüfskripte unter uebergabe/diag, laufzeit_alle.sh (Rechenzeit je Funktion über alle Läufe), april2019.py und gegenproben_laeufe.py (lesen die Läufe des Verlaufstests aus /tmp/verlauf), as_probe.py (Hebel der Aussicht auf das Amt), richtung_chef.py (warum ein Chef nicht geht). Zur Fehlersuche im Streit um die Richtung KT_DBG="Naftali Bennett" KT_DBG_ALLE=1. Während ein Verlaufstest läuft, den Code unter kern nicht ändern, jeder Lauf lädt ihn neu.

Nächste Schritte in dieser Reihenfolge. Bindung in der Mitte (warum hält Yesh Atid 0,65 bis 0,87 bei den Prinzipientreuen und Kompromisslosen der Liberalen Mitte, wie entsteht Bindung bei einer neuen Partei, Maß ist Kulanu 2015). AX bauen, wenn entschieden, dann messen, ob die neue Liste scheitert. Zehut (warum keine Stimmen). Arabische Listen (Wähler zionistischer Parteien mit Quelle nachschlagen, Spaltung nach dem Listenschlüssel). Tkuma gegen Jüdisches Heim bei den Kompromisslosen. Lieberman Austritt 2018.

## Quellen

- Lieberman 2015, [Times of Israel](https://www.timesofisrael.com/liberman-says-he-wont-join-netanyahu-coalition/amp/), [Reuters](https://uk.news.yahoo.com/israels-lieberman-says-wont-join-government-124202126.html), [Tablet](https://www.tabletmag.com/jewish-news-and-politics/190861/avigdor-lieberman-netanyahu/?print=1)
- Lieberman 2016, [Arutz Sheva](https://www.israelnationalnews.com/news/212785), [Jerusalem Post](https://m.jpost.com/israel-news/politics-and-diplomacy/netanyahu-welcomes-liberman-into-coalition-we-are-joining-hands-to-move-israel-forward-454964), [NPR über WNYC](https://wnyc.org/story/lieberman-named-israels-defense-minister-after-his-party-joins-coalition/)
- Lieberman 2019, [Jerusalem Post](https://m.jpost.com/israel-news/libermans-ultimatum-accept-all-demands-or-we-go-to-opposition-589577)

## Dateien

uebergabe/doc_aenderungen.md (144 bis 148 neu), uebergabe/Problemliste v19.md, uebergabe/berichte/verlauf_v138.txt bis verlauf_v140.txt, april2019_v140.txt, gegenproben_v140.txt, tests/verlauf (Laufzeit, Prüfung nach Block), tests/test_richtung.py, uebergabe/diag/richtung_pruefung.py, kern/waehler.py, kern/spiel.py, kern/wahlkampf.py, kern/listenereignis.py, kern/parteien.py.
