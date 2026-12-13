# Bericht v38 (13. Dezember 2026, Folgeauftrag zu Bericht v37, wird nach jedem Schritt fortgeschrieben)

**Stand für den Großlauf.** Commit 8463eb6 (Spielcode, danach nur Bericht und Doc). Standard an sind 297, 299, 300, 301, 303, 304, 306, 307 (abschaltbar mit KT_AUS). Aus und nur mit KT_AN wählbar sind reg_chance, aufgedeckt_ja (FAO 1), enthaltung_traegt (FAO 2), kandidat_junior (FAP), yaalon_chance, kleine_ministerien, klein_relativ. Dauer v439 1723 s (92,9 s je Lauf), v440 1607 s (86,3 s je Lauf), also etwa 90 s je Lauf, 300 Läufe auf zwei Kernen etwa 4 Stunden. Sagst du ja zu FAO 1 und FAO 2, läuft der Großlauf mit KT_AN=aufgedeckt_ja,enthaltung_traegt (v441, v442 81,0 und 91,7 s je Lauf). Ab hier keine Änderung am Spiel bis zum Ergebnis des Großlaufs.

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v422 (v417 mit 300, 302, 303), Stand a912ce9 |
| Jetzt | dazu 304 (FAN 1), 305 (Doc R3), 306 und 307 (Berichtigungen Regierungsbildung und Neuwahlanreiz), feste Tests grün (12), Abschlussmessung v439 bis v442 fertig, Stand für den Großlauf oben |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 308, Fragen ab FAR, Problemliste ab 89 |

## Schritt 1, FAN 1 und FAN 2

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FAN 1 | Minderheit vergleicht in der Nachverhandlung mit dem Weiterregieren | Standard, KT_AUS=nv_vergleich, doc_aenderungen 304 mit Doc-Zusatz |
| FAN 2 | R3 bleibt hinter dem Schalter | doc_aenderungen 305, Zeile Pragmatisch und neuer Absatz mit Grund und Messungen v427 bis v430, Problemliste 83 geschlossen |

## Schritt 2, keine Regierung aus der Wahl 2015 (Punkt 3)

### a. Zerlegung (Läufe nachgespielt mit lauf.py, Ausgabe der Antworten je Versuch mit KT_DBG_FORM=1, uebergabe/diag/bildung_2015.py)

| Lauf | Sitze Likud, Kulanu, JH, Shas, UTJ, YB | Block | was die Bildung versucht | woran es scheitert |
| --- | --- | --- | --- | --- |
| v417/v422 Lauf 17 | 28, 10, 9, 7, 6, 7 | 60 | Mehrheit, drei Versuche des Likud. 1 Likud, Kulanu, JH, Shas, YB (Summe YB −5,3, verdeckt +2,2, gegen), 2 Likud, ZU, Kulanu (ZU −2,2, verdeckt −2,6, gegen), 3 kein frischer Versuch. Gantz und Yesh Atid gibt es noch nicht, die ZU hat keine Option, bei der alle ja sagen. Dann Minderheit, wieder Likud, Kulanu, JH, Shas, YB und tote Optionen, die Minderheiten kommen nie dazu | YB und ZU sagen gegen, ein Gegenangebot gibt es nicht, weil der Likud nicht unter seine beste andere Option fallen darf (224), und diese Option ist die jeweils andere schon gescheiterte. In der Bildung mit Tolerierern verbraucht jede tote Option einen Versuch, eine Minderheit wird nie geprüft. Die Minderheit mit YB als Tolerierer bekäme YB −5,1, damit nein, eine Enthaltung trägt seit Entscheidung V keine Minderheit |
| v417/v422 Lauf 26 | 30, 9, 10, 7, 6, 6 | 62 | drei Versuche, alle mit YB (Likud, Kulanu, JH, Shas, YB, dann Likud, ZU, Kulanu, YB, dann Likud, Kulanu, JH, YB, UTJ). Die Option Likud, Kulanu, JH, Shas, UTJ (62 Sitze, alle ja, Wert 113,5) wird nie versucht | YB sagt jedes Mal gegen (Strippenzieher, Ja ab 5, Summe 0,7, dann −14,6 und −10,4). Ein aufgedeckter Partner zählt in der Erfolgschance schon ab −15 als Erfolg, also bleiben alle Optionen mit YB vorn, obwohl er gegen sagt und kein Gegenangebot kommt |
| v423 Lauf 16 | 29, 10, 8, 7, 6, 6 | 60 | wie Lauf 17 | wie Lauf 17 |

Echt hätte Netanyahu bei 60 eine Minderheit mit Duldung gebildet oder Lieberman geholt. Gegenrede zum Absurden bei 60, im Mai 2019 lag der Block ohne Yisrael Beiteinu bei 60, Lieberman verweigerte sich, es kam zur Neuwahl, genau das ist das Vorbild von Entscheidung V. Bei 62 ist die Neuwahl dagegen klar ein Fehler.

### b. Warum test_regierung_2015 grün ist

Der Test ruft nur regierung.bilden mit 100 verdeckten Werten auf, mit den echten Sitzen 2015 aus dem Verhandlungstest (Likud 30, Block 61), ohne Spiel. Block 60 und die Sitze der Läufe kommen dort nie vor, Lauf 26 (Block 62) mit Kulanu 9 und JH 10 auch nicht.

### c. Behoben mit den vorhandenen Mechanismen (306, Standard) und Vorschläge (FAO 1, FAO 2)

| Nr | Was | Art |
| --- | --- | --- |
| 306 a | eine schon gescheiterte Option ist keine andere Option mehr für den Boden der Gegenangebote (224, Doc „übrige Optionen“) | Berichtigung, Standard, KT_AUS=alt_gescheitert |
| 306 b | in der Bildung mit Tolerierern verbraucht eine schon versuchte oder chancenlose Option keinen Versuch (Lücke 266 galt nur für die Bildung mit Mehrheit) | Berichtigung, Standard, KT_AUS=tol_frisch |
| FAO 1 | ein aufgedeckter Partner zählt in der Erfolgschance nur, wenn er ohne Gegenangebot ja sagt (Ja-Grenze 0, Strippenzieher 5, statt −15) | Vorschlag, KT_AN=aufgedeckt_ja |
| FAO 2 | eine Enthaltung des Tolerierers trägt die Minderheit wieder, wenn sie mehr Ja als Nein hat (Doc vor Entscheidung V), die Kosten der Minderheit bleiben | Vorschlag, KT_AN=enthaltung_traegt |
| 307 | bis zur sechsten Umfrage seit der Wahl gibt es keinen positiven Neuwahlanreiz (Doc Wissen „wartet so von selbst“). Vorher trat die Union aus der Regierung Likud, ZU, Kulanu am Tag des Amtsantritts aus und erzwang die zweite Wahl 2015 | Berichtigung, Standard, KT_AUS=anreiz_warten |
| FAP | der andere Kandidat geht ohne Rotation nur mit −20 als Juniorpartner (alte Regel --kandidat des Verhandlungstests, nie im Doc) | Vorschlag, KT_AN=kandidat_junior |

Proben (nachgespielt bis Juni 2015). 306 allein, Lauf 17 versucht jetzt im dritten Versuch die Minderheit Likud, Kulanu, JH, Shas, UTJ mit YB als Tolerierer, YB sagt nein, weiter Neuwahl. Mit FAO 1, Lauf 26 bildet im zweiten Versuch Likud, Kulanu, JH, Shas, UTJ. Mit FAO 1 und FAO 2, Lauf 17 bildet die Minderheit Likud, Kulanu, JH, Shas, UTJ mit YB als Tolerierer. v423 Lauf 16 (Block 60) mit FAO 1 allein weiter Neuwahl.

Proben zu 307 und FAP. 307, 7 Läufe mit Likud, ZU, Kulanu nachgespielt bis Juni 2016, keine zweite Wahl, die Union bleibt. FAP (mit FAO 1, FAO 2, 307), nachgespielt bis Juli 2015, v433 Läufe 14 und 15 (Block 62 und 63) bilden Likud, Kulanu, JH, Shas, UTJ, Läufe 21 und 31 (62 und 61) und alle 5 Läufe mit Block 60 weiter mit der Union. In Lauf 31 bewertet der Likud die Union mit 118,5 vor Likud, Kulanu, JH, Shas, UTJ mit 116,8 (weniger Partner, mehr Ressorts), die Union kommt mit dem Abzug noch auf 8,4 und sagt ja.

### d. Gegenproben (Prüfung auf Absurdes und uebergabe/diag, Werkzeug gegenprobe.py, erste Regierung aus der Wahl 2015)

| Messung | Stand | ohne Regierung 2015 | zweite Wahl 2015 | ab 61 Sitzen | bei 60 Sitzen |
| --- | --- | --- | --- | --- | --- |
| v431 | Standard mit 306, Startwerte 0 | 2 (17, 26) | 3 (12 Austritt der Union, 17, 26) | LKJSU 25, Likud ZU Kulanu 4, LKJS mit YB 2, keine 1 | Likud ZU Kulanu 2, LKJS mit YB 1, keine 1 |
| v432 | dasselbe, Startwerte 100 | 1 (16) | 4 (1, 17, 34 Austritt der Union, 16) | LKJSU 29, LKJS mit YB 1, Likud ZU Kulanu 1 | Likud ZU Kulanu 4, keine 1 |
| v433 | mit FAO 1 und FAO 2, Startwerte 0 | 0 | 1 (12 Austritt der Union) | LKJSU 26, Likud ZU Kulanu 4, LKJS mit YB 2 | Likud ZU Kulanu 2, LKJSU toleriert von YB 1, LKJS mit YB 1 |
| v434 | dasselbe, Startwerte 100 | 0 | 3 (1, 17, 34 Austritt der Union) | LKJSU 29, LKJS mit YB 1, Likud ZU Kulanu 1 | Likud ZU Kulanu 4, LKJSU toleriert von YB 1 |
| v439 | Standard mit 306 und 307, Startwerte 0 | 2 (17, 26) | 2 (17, 26) | LKJSU 25, Likud ZU Kulanu 4, LKJS mit YB 2, keine 1 | Likud ZU Kulanu 2, LKJS mit YB 1, keine 1 |
| v440 | dasselbe, Startwerte 100 | 1 (16) | 1 (16) | LKJSU 29, LKJS mit YB 1, Likud ZU Kulanu 1 | Likud ZU Kulanu 4, keine 1 |
| v441 | Standard mit FAO 1, FAO 2, FAP, Startwerte 0 | 0 | 0 | LKJSU 28, Likud ZU Kulanu 2, LKJS mit YB 2 | Likud ZU Kulanu 3, LKJS mit YB 1 |
| v442 | dasselbe, Startwerte 100 | 0 | 0 | LKJSU 29, LKJS mit YB 1, Likud ZU Kulanu 1 | Likud ZU Kulanu 4, LKJSU toleriert von YB 1 |

LKJSU heißt Likud, Kulanu, JH, Shas, UTJ, LKJS mit YB heißt Likud, Kulanu, JH, Shas, Yisrael Beiteinu. Startwahl in allen Messungen im Band (Block 60 bis 62 in 31 bis 34 von 36 Läufen, Anspruch erfüllt). Feste Tests mit 306 und 307 grün (12).

Ergebnis. Erfüllt mit FAO 1, FAO 2 und 307 (v441, v442), eine Regierung aus der Wahl 2015 in allen 72 Läufen, keine zweite Wahl 2015. Der neue Standard allein (v439, v440) hat noch 3 Läufe ohne Regierung und danach eine zweite Wahl 2015, der Austritt der Union ist mit 307 weg. Nicht erfüllt, bei 61 und mehr Sitzen bildet der Likud in 1 bis 4 Läufen mit der Union und Kulanu (mit FAP 2 und 1 statt 4 und 1) und in 1 bis 2 Läufen mit Yisrael Beiteinu statt UTJ, bei 60 in 2 bis 4 Läufen mit der Union. Beides ist nach dem Doc gerechnet, der Likud bewertet die Option höher und der Partner sagt ja. Gegen die Union der Vorschlag FAP, gegen Yisrael Beiteinu statt UTJ kein Vorschlag (echt galten die sechs Sitze von Yisrael Beiteinu als fest eingeplant, Lieberman sagte am 4. Mai 2015 ab, zwei Tage vor der Frist, Times of Israel und AFP bei Ahram). Zur Union, nach Liebermans Absage spielten Likud und Union eine Einheitsregierung herunter (Al Jazeera, 4. Mai 2015).

### Erste Fassung von 307 verworfen

Die erste Fassung (v435, v436) ließ das Warten auch in den Rechnungen vorab gelten, ob jemand eine neue Regierung gleich wieder sprengen würde (Entscheidung B, spiel.py) und ob der Erste die Rotation hält. Entscheidung B griff nach Wahlen dann nicht mehr. Startwerte 100, v432 gegen v436, Wahlen je Lauf 7,22 gegen 6,06, keine Regierung nach der Wahl 116 gegen 75 Fälle, Wochen in Minderheit 2176 gegen 1165, Rotationen 16 gegen 9. Jetzt gilt das Warten nur in der wöchentlichen Entscheidung, die Rechnung vorab nimmt den Anreiz, wie er nach dem Warten gilt. Probe v431 Lauf 12 und v432 Lauf 17 bis Juni 2016, keine zweite Wahl, feste Tests grün (12).

## Berichtigung zu Bericht v37

In der Tabelle der Werte außerhalb des Bands stand „Wahlen 2019 bis 2022, 12 Läufe mit nur einer Wahl“ bei v423 und „bei den ersten Startwerten im Band“. Richtig ist, v422 (Startwerte 0) hat 12 Läufe mit nur einer Wahl (NEIN), v423 (Startwerte 100) 5 (ok).

## Schritt 3, Abschlussmessung (Punkt 4)

| Messung | Fassung | außerhalb des Bands | Prüfung auf Absurdes | Regierungen mit Tolerierer | Wochen in Minderheit (Summe) | Rotationen | Wahlen je Lauf | Dauer, je Lauf |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v431 | Standard mit 304, 306, Startwerte 0 | 9 | keine Regierung 2015 2 | 60 | 1717 | 8 | 6,69 | 1701 s, 93,3 s |
| v432 | dasselbe, Startwerte 100 | 10 | keine Regierung 2015 1 | 85 | 2176 | 16 | 7,22 | 1739 s, 92,3 s |
| v439 | Standard mit 304, 306, 307, Startwerte 0 | 9 | keine Regierung 2015 2, Tkuma oder Otzma als Tolerierer mit arabischer Liste 1 (Lauf 10, Februar 2026) | 100 | 2935 | 12 | 7,03 | 1723 s, 92,9 s |
| v440 | dasselbe, Startwerte 100 | 9 | keine Regierung 2015 1 | 65 | 2567 | 9 | 6,08 | 1607 s, 86,3 s |
| v441 | Standard mit FAO 1, FAO 2, FAP, Startwerte 0 | 9 | 0 | 70 | 2623 | 11 | 6,58 | 1512 s, 81,0 s |
| v442 | dasselbe, Startwerte 100 | 9 | Likud unter 10 Sitzen vor 2019 1 (Lauf 28, Partei Regev 21 Sitze im April 2016, Problemliste 67) | 70 | 2757 | 15 | 6,47 | 1674 s, 91,7 s |

Gegen v431 und v432 zusammen. Wahlen 472 gegen 501 (−6 %), Läufe mit nur einer Wahl 2019 bis 2022 21 gegen 20, außerhalb des Bands 18 gegen 19, Wochen in Minderheit 5502 gegen 3893 (+41 %), Minderheiten über 2 Jahre 16 gegen 7. Die Wahlen gehen in den beiden Sätzen gegenläufig (Startwerte 0 +0,34, Startwerte 100 −1,14 je Lauf), das spricht für Streuung. Die längeren Minderheiten gehen in beiden Sätzen nach oben. 307 sperrt nur die ersten Wochen nach einer Wahl, die langen Minderheiten (bis 1676 Tage) reichen weit darüber hinaus, zerlegt habe ich sie nicht (Frage FAQ).

Lauf 10 aus v439. Die Minderheit Shas und UTJ mit der Partei Gantz (toleriert von Likud, JH mit Otzma und YA) verliert im Februar 2026 die Partei Gantz, in der Nachverhandlung kommen Vereinte Liste und Kulanu dazu, die Tolerierer bleiben in der Liste. Ursache nicht weiter zerlegt, der Weg ist die Nachverhandlung nach einem Austritt (Problemliste 87).

Werte außerhalb des Bands im neuen Standard (echt, Mitte v439 und v440, Ursache in einem Satz, nur wo belegt).

| Wert | echt | Mitte v439, v440 | Ursache |
| --- | --- | --- | --- |
| arabisch 2019a | 10 | 14,0 und 14,0 | die arabische Beteiligung fällt im Spiel nicht wie echt auf 49 %, weil der Verdruss erst mit dem Ereignis Listen kommt und die Vereinte Liste meist zusammenbleibt (Bericht v36 Schritt 7) |
| arabisch 2019b | 13 | 15,0 und 15,0 | echt kehrte die wiedervereinte Liste nach dem Einbruch auf 13 zurück, im Spiel gibt es den Einbruch nicht |
| arabisch 2021, 2022 | 10, 10 | 15,0 und 15,0, 14,0 und 15,0 | Ra'am tritt nur in wenigen Läufen allein an, sonst bleibt die Vereinte Liste mit 14 bis 15 Sitzen zusammen (echt Ra'am 4 und 5, die übrigen Listen 6 und 5, Bericht v37) |
| arabisch 2026 | 19 | 15,0 und 15,0 | die arabische Beteiligung bei der Wahl liegt im Spiel in der Mitte bei 49,0 und 51,6 % (jüdisch 65,6 und 66,0), echt stieg sie im Oktober 2026 auf etwa 80 % (Al Jazeera, frühe Zahlen), über 800.000 Stimmen für Ra'am und die Gemeinsame Liste, über 60 % mehr als 2022 (Gulf News nach dem Wahlausschuss). Im Mai 2026 erwartete eine Umfrage des Dayan-Zentrums 53 %, so viel wie im Spiel, den späten Anstieg bildet das Spiel nicht ab |
| Likud 2019a, 2019b, 2020 | 35, 32, 36 | 23,5 bis 20,0 | die Bündelung auf zwei große Listen fehlt (Problemliste 79), der Likud verliert an Abspaltungen und neue Parteien |
| Likud 2021 (v440) | 30 | 22,0 | wie 2019 bis 2020 |
| Haredim 2019b (v439) | 16 | 13,5, 90 % bei 15 | die Haredim liegen in allen Messungen dieser Runde in der Mitte 2 bis 3 Sitze unter echt, ob das 90 %-Quantil das echte Ergebnis erreicht, hängt an 1 bis 2 Läufen (2022 v431 17, v432 19, v439 18,5) |
| Wahlen 2019 bis 2022 (v440) | 5 | 12 Läufe mit nur einer Wahl | die erste Wahl ab 2019 kommt zum regulären Termin (9 von 12 im November 2019, echt vorgezogen im April 2019) und bringt sofort eine Regierung bis 2023, Likud mit Bennett, Lieberman, Haredim oder mit Gantz und Yesh Atid. Warum das Patt nach der ersten Wahl fehlt, ist nicht zerlegt (Problemliste 86) |
| Mittepartei über 30 Sitze 2019 bis 2020 | Blau-Weiß 35 | 2 und 2 Läufe von 36 | die Liste mit Gantz kommt nur auf etwa 18,6 % der Stimmen, das Bündnis aus drei Listen entsteht nicht (Problemliste 79) |
| keine Regierung aus der Wahl 2015 | nie | 2 und 1 Läufe | siehe Schritt 2, mit FAO 1 und FAO 2 keiner |

Aus v37 nachgetragen. rechts 2022 (v423, 55 statt 64, in v439 und v440 im Band). Im Spiel gehen fast keine Stimmen an der Hürde verloren (Mitte-links 0,3 bis 0,4 %, rechts 0,0 bis 0,1 %), echt scheiterten Meretz mit 3,16 % und Balad mit etwa 2,9 %, zusammen rund 289.000 Stimmen (Times of Israel, Jerusalem Post), das gab dem rechten Lager Sitze über seinen Stimmenanteil. Die rechten Listen haben im Spiel 44,5 bis 48,4 % der Stimmen (Mitte), wie viel davon zum Abstand beiträgt, ist nicht weiter zerlegt.

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FAO 1 | Soll ein aufgedeckter Partner in der Erfolgschance einer Option nur zählen, wenn er ohne Gegenangebot ja sagt? | Heute zählt ein Partner, dessen verdeckter Wert aufgedeckt ist, schon ab Summe −15 als Erfolg. So versucht der Likud 2015 dreimal Optionen mit Yisrael Beiteinu, obwohl Lieberman jedes Mal nein sagt und kein Gegenangebot kommt, die Option mit Kulanu, JH, Shas, UTJ (62 Sitze, alle ja) kommt nie dran (v422 Lauf 26) | ja, mit der Ja-Grenze (0, Strippenzieher 5). Messung siehe unten |
| FAO 2 | Soll die Enthaltung eines Tolerierers die Minderheit wieder tragen, wenn sie mehr Ja als Nein hat? | Seit Entscheidung V trägt nur ein Ja eine Minderheit. Bei Block 60 (2015) hätte Netanyahu echt mit Duldung regiert oder Lieberman geholt, im Spiel bleibt nur die Neuwahl. Gegenrede, im Mai 2019 lag der Block ohne Lieberman bei 60, er verweigerte sich, es kam zur Neuwahl, das ist das Vorbild von Entscheidung V. Die Kosten der Minderheit (303) bleiben | ja, zusammen mit FAO 1. Allein reicht FAO 1 nicht (v423 Lauf 16 mit FAO 1 allein weiter Neuwahl, Lauf 17 braucht beide). Gemessen mit FAP v441 und v442, je 9 außerhalb des Bands wie der Standard, Regierung 2015 in allen 72 Läufen, keine arabische Liste mit Likud, JH, Bennett oder YB, Wochen in Minderheit 5380 (Standard 5502), Dauer 81,0 und 91,7 s je Lauf |
| FAP | Soll der andere Kandidat ohne Rotation nur mit −20 als Juniorpartner eintreten? | Bei 61 bis 63 Sitzen bildet der Likud in einigen Läufen mit der Union und Kulanu (weniger Partner, mehr Ressorts), die Union sagt ja. Echt blieb Herzog 2015 in der Opposition, beide Seiten spielten eine Einheit herunter. Die Regel steht nur im alten Verhandlungstest (nie im Doc), es wäre also eine neue Doc-Zeile. Mit Rotation zählt sie nicht (Gantz 2020) | nein. Gemessen mit FAO 1 und FAO 2 (v441, v442), bei 61 und mehr Sitzen mit der Union 2 und 1 Läufe (Standard v439, v440 4 und 1), bei 60 3 und 4 (2 und 4). Die Wirkung ist klein, mehr ginge nur über einen höheren Wert, also Eichung, und es wäre eine neue Doc-Zeile |
| FAQ | Soll 307 im Standard bleiben, obwohl die Wochen in Minderheit in beiden Sätzen steigen? | 307 ist eine Berichtigung nach dem Doc (bis zur sechsten Umfrage wartet jede Partei) und beendet den Austritt der Union am Tag des Amtsantritts 2015. In 72 Läufen steigen aber die Wochen ohne eigene Mehrheit um 41 % und die Minderheiten über 2 Jahre von 7 auf 16, ohne dass ich die langen Fälle auf 307 zurückführen konnte | ja, im Großlauf lassen. 300 Läufe zeigen, ob der Anstieg Streuung ist (die Wahlen gehen in den beiden Sätzen gegenläufig). Bleibt er, ein Vergleich mit KT_AUS=anreiz_warten |
