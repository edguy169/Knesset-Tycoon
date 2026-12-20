# Bericht v61 (20. Dezember 2026, Folgeauftrag zu Bericht v60)

**Stand für den Großlauf.** Nein. G9 (G8 mit 399, Zehut nach 400 und den Berichtigungen 402 und der Eichung) hält den Likud im Rahmen, und die festen Tests sind 12 von 12 grün. Die Haredim treffen an der ersten Wahl die Stimmen (11,6 %, echt 11,8). Blau-Weiß liegt bei 26 (Ziel ab 30), und die Haredim liegen an der 2. und 3. Wahl bei 11,6 % (echt 13,5 und 13,7). Absurdes ist 1 von 72 (Netanyahu verlässt 2024 den Likud). Der Standard bleibt unverändert. Fragen FDP und FDS.

| | |
| --- | --- |
| Zweig | fable |
| Standard | unverändert (366, 367, 370, 371) |
| Entscheidungen eingetragen | FDN (399) ja, Haredim an den Stimmen, FDO ja, Zehut als Abspaltung |
| Neu | 400 Zehut als Abspaltung (entschieden, in G9), Berichtigung der Eichung für 223 (Nachtrag zu 400), 402 aufgelöste Parteien und Verzicht nicht wählbar (Berichtigung nach Doc, in G9), 401 (FDP, zwei Fassungen hinter Schaltern), FDR (aus) |
| Messungen | G9 (s578, v792/v793, 72). G9 mit 401 erste Fassung (s579, v794, 36), zweite Fassung (s581, v796, 36). FDR (s580, abgebrochen). Proben gy_woche60, gy_probe60, nutzen_cf, zehut_probe60, zehut_teile60 |
| Feste Tests | G9 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,52 %) |
| Nächste Nummer | Änderung 403, Frage FDT, Problemliste 196, Bericht v62 |

## Zieltabelle

Likud Mitte an 2019a / 2019b / 2020 / 2021 / 2022, Haredim als Stimmen an der 1. / 2. / 3. Wahl ab 2019.

| Variante | Likud | unter 12 | zwei größte 1. / 2. / 3. Wahl | Blau-Weiß | Haredim Stimmen | Traditionelle Likud / Blau-Weiß | Gantz erste Umfrage / Höchstwert allein | Otzma ohne Sitz | Absurdes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ziel und echt | ab 29 (35 / 32 / 36 / 30 / 32) | 0 | 70 / 65 / 69 | ab 30 (35) | 11,8 / 13,5 / 13,7 | 47 bis 55 / 22 bis 39 | 12 bis 15 / 19 bis 24 | höchstens 9 | ok |
| G8 (v60) | 34,5 / 32 / 32,5 / 32,5 / 33 | 3 | 61 / 55 / 53 | 27 | 11,2 / 11,3 / 11,4 | 54,5 / 18,4 | 11 / 27,5 | 17 / 18 | ok / ok |
| **G9** | **34 / 31 / 31 / 34 / 31,5 und 33 / 30 / 30 / 31 / 29,7** | 1 | 61 / 55 / 52 | **26** | **11,6 / 11,6 / 11,6** | 53,8 / 17,8 | 11 / 27 | 15 / 14 | **1 von 72** |
| G9 mit 401 erste Fassung (36) | 30 / 30,5 / 26 / 32 / 30 | 6 | 52,5 / 49,5 / 50 | 23 | 11,9 / 12,1 / 11,9 | 50,8 / 11,4 | 12 / 18,5 | 14 | ok |
| G9 mit 401 zweite Fassung (36) | 33,5 / 33,5 / 31 / 33 / 32 | 4 | 58 / 58 / 53 | 26 | 11,7 / 11,7 / 11,3 | 53,6 / 15,3 | 12 / 21 | 15 | ok |

Weitere Punkte G9. Startwahl ok (Block 61 in 54 von 72). Frühe Wahl bei Block ab 61 13 von 63. Regierung ohne Likud 5 von 72. Liste Gantz mit Yesh Atid an der ersten Wahl der Partei Gantz 48 von 68. Säkulares Zentrum Likud 11,2 %.

## 1 Blau-Weiß, zuerst die Läufe ohne gemeinsame Liste

a) Woran die Liste scheitert (Spur der Verhandlung, gy60.py, ya_ereignis60.py).

| | G8 (72) | G9 (72) |
| --- | --- | --- |
| Läufe ohne Liste Gantz mit Yesh Atid | 18 | 20 |
| davon Gantz allein beim Ereignis Listen schon vor dem Likud | 11 | 17 |
| Läufe mit Liste, in denen Gantz allein vor dem Likud liegt | 0 von 52 | 0 von 48 |
| Yesh Atid beim Ereignis Listen, Stimmen Mitte, ohne / mit Liste | 1,2 / 3,0 % | 1,5 / 2,9 % |
| übrige Fälle in G8 | Yesh Atid auf einer Liste mit Hatnua, Meretz oder Kulanu 4, Versteigerung an eine andere neue Partei verloren 1, Yesh Atid sagt nein 1 (frühe Wahl 2018, beide bei 5,5 %), Gantz sagt nein 1 | |

Liegt Gantz allein vor dem Likud, hat er keinen eigenen Grund mehr für die Liste (Platz 1 hat er schon), und Yesh Atid bringt ihm mit 1 bis 2 % nichts. Lapid verlangt mit 398 nicht mehr. In G8 lehnt er in 18 Läufen ein einziges Mal ab, und ein Gegenangebot von ihm gibt es nicht.

Warum Yesh Atid einbricht, Probe Woche für Woche (gy_woche60.py, Lauf 12 auf G8).

| Woche | Yesh Atid | Gantz | ohne Bonus für das Amt |
| --- | --- | --- | --- |
| vor der Gründung | 7,1 % | | Yesh Atid 8,8 |
| Gründung (5. August 2019) | 3,3 % | 9,1 % | Yesh Atid 4,0, Gantz 11,2 |
| Gantz überholt die Arbeitspartei (26. August) | 1,8 % | 24,1 % (Woche davor 7,2) | Yesh Atid 4,2, Gantz 14,3 |

Echt lag Yesh Atid vor der Liste bei 9 bis 14 Sitzen, Gantz allein im Januar bei 12 bis 15 und im Februar bei 18 bis 24, der Likud vorn. Yesh Atid stand schon vor Gantz höher als im Spiel, 2017 bei 20 bis 27, Anfang 2018 bei 16 bis 25, Ende 2018 bei 11 bis 16 Sitzen (Wikipedia, Umfragen zur Wahl April 2019). Im Spiel sind es 2016 bis 2018 je Halbjahr 10 bis 11 Sitze.

b) An der Verhandlung um die Liste finde ich keinen Fehler gegen das Doc. Der Sprung kommt aus Regel 370: Nur der Führende eines Lagers bekommt den Bonus für das Amt, und zwar ganz. Überholt Gantz die Arbeitspartei, wechselt der ganze Bonus in einer Woche. Das Doc sagt dagegen „Tauschen zwei Bewerber den Platz, springt nichts“. Daraus wird Frage FDP. Zwei Fassungen sind gemessen (Zieltabelle). Die erste schwächt auch Likud und Blau-Weiß, die zweite trifft den Anker für Gantz allein (21) und hält den Likud. Blau-Weiß bleibt aber bei 26, weil Yesh Atid schon in der Woche der Gründung die Hälfte verliert und vorher zu schwach ist (Problemliste 190 und 191).

c) Traditionelle (nutzen_cf.py auf G8, Läufe 0, 3, 7, erste Wahl ab 2019, Woche vor der Wahl, Anteile in %).

| Probe | Blau-Weiß | Likud | Shas und UTJ | links | rechts |
| --- | --- | --- | --- | --- | --- |
| mit allem | 22 bis 27 | 50 bis 57 | 5 bis 6 | 6 bis 9 | 2 bis 8 |
| ohne Bonus für das Amt | 11 bis 12 | 40 bis 46 | 11 bis 12 | 14 bis 21 | 4 bis 16 |
| ohne Kandidaten | 22 bis 28 | 46 bis 53 | 7 bis 9 | 8 bis 10 | 2 bis 9 |
| ohne Bindung | 40 bis 53 | 23 bis 30 | 7 bis 12 | 3 bis 4 | 2 bis 17 |

Blau-Weiß holt die Traditionellen fast nur über den Bonus für das Amt, die Bindung hält sie beim Likud. An den Wahlen aller 72 Läufe liegt Blau-Weiß bei den Traditionellen bei 18,4 % (G8) und 17,8 % (G9), echt 22 bis 39. 396 hält dort nicht mehr als echt. Mit allem wählen die Traditionellen zu 5 bis 6 % Shas und UTJ (an den Wahlen 7 bis 8 %), echt wählten 2021 die religiösen Traditionellen zu 10 % Shas (IDI).

## 2 Zehut als Abspaltung vom Likud

a) Gebaut wie entschieden (400). Mit 223 und 400 geeicht wurde test_richtung rot, bei den kompromisslosen Nationalreligiösen lag der Likud bei 11,2 % vor Otzma (8,8). Die Ursache war nicht Zehut, der Test läuft vor der Gründung. Die Eichung der Startbindung nimmt den letzten Flügel eines Milieus als Gegenflügel (173, ohne Hauptpartei). 223 hängt die Nationalliberalen hinten an, deshalb galten sie als Gegenflügel. Die Moderaten der Nationalreligiösen bekamen dadurch den Likud als Hauptpartei (Bindung 1,0 statt 0,03, Likud 83 statt 35 %). Ich habe das berichtigt wie beim Flügel Mitte (376), der Test ist unverändert. Danach ist test_richtung grün (Tkuma 34,0, Jüdisches Heim 42,1, Otzma 9,3, Likud 6,4). Ohne 223 ändert sich an der Eichung nichts. Der Vorschlag FDQ (Lage des Flügels) ist damit nicht nötig und bleibt aus.

b) Quellen. Feiglin führte im Likud seine Gruppe Manhigut Yehudit und holte 2012 bei der Wahl um den Vorsitz 23 %. Nach der Vorwahl (Platz 36) trat er Anfang Januar 2015 aus und gründete Zehut. Zehut holte im April 2019 2,73 %, Umfragen im März sahen bis zu 7 Sitze.

c) Gemessen in G9 (72). Zehut liegt nach der Startwahl bei 0,77 % und löst sich an der ersten Wahl ab 2019 in 57 Läufen auf (Verzicht 5, angetreten 10, dabei Mitte 0,2 %). Der Flügel Nationalliberale wählt nach der Startwahl (Lauf 0 und 5) so:

| Milieu | Zehut | Yisrael Beiteinu | Likud |
| --- | --- | --- | --- |
| Nationalreligiöse | 58 bis 61 | 8 | 26 bis 29 |
| Russischsprachige | 20 | 53 bis 54 | 20 |
| Traditionelle | 16 bis 17 | 60 | 12 |
| Säkulare Peripherie | 6 | 83 | 4 |

400 bringt Zehut die Hälfte der Bindung an den Likud, der Flügel geht aber vor allem zu Yisrael Beiteinu. Das ist auch ohne Kandidaten, ohne Bindung, ohne Bonus für das Amt, ohne Kerninteressen, ohne Verhältnis der Milieus und mit allen drei Milieus als Zielmilieus von Zehut so (zehut_teile60.py). Die Lage von Zehut passt genau zum Flügel (Wirtschaft +95, Religion −40, Sicherheit +90, Freiheit −50, Nation +85). Die Ursache ist offen. Den Flügel ohne Hauptpartei zu eichen (FDR) bringt nichts (Zehut 0,58 %), FDR bleibt aus. Problemliste 186.

d) doc_aenderungen 400 mit Quelle und Nachtrag zur Eichung.

## 3 Verfallene Stimmen

Fehler gegen das Doc gefunden (402). Eine Partei, die sich auflöst oder verzichtet, bekam nur in ihren Zielmilieus den Abzug. Anderswo und über die Themenwähler im Wahlkampf blieb sie wählbar. Zehut holte nach der Auflösung im Mittel 0,77 % (G8, 65 von 65 Fällen), Hatnua nach dem Verzicht 0,19 %. Mit 402 sind es 0,03 %. 402 ist in G9.

| Wahl | G9 Listen ohne Sitz (rechts / übrige) plus feste übrige 1,53 | Sitze je Prozent G9 | echt |
| --- | --- | --- | --- |
| 1. ab 2019 | 2,1 % (1,3 / 0,2) plus 1,53 | 1,23 | April 2019 etwa 9 %, Neue Rechte 3,22, Zehut 2,73, Gesher 1,73 |
| 2. | 1,6 % (0,3 / 0,7) plus 1,53 | 1,22 | September 2019, Otzma 1,88 |
| 3. | 2,4 % (0,9 / 1,1) plus 1,53 | 1,23 | 2020 so wenig wie nie |
| 5. | 3,0 % plus 1,53 | 1,24 | 2022 fast 9 % (Meretz 3,16, Balad 2,90) |

Sitze damit erklärt. Echt im April 2019 gab ein Prozent der Stimmen etwa 1,32 Sitze, im Spiel 1,23. Die Haredim mit echt 11,8 % kamen so auf 16 Sitze, im Spiel geben 11,6 % 14. Der Likud mit echt etwa 26,5 % kam auf 35 bis 36 Sitze, im Spiel auf 33 bis 34. Blau-Weiß fehlen damit an der ersten Wahl etwa 2 Sitze, der Rest der Lücke liegt bei Yesh Atid (Abschnitt 1). Die Partei Bennett tritt an ihrer ersten Wahl in G8 in 47 von 64 Läufen allein an und scheitert davon in 37 (Mitte 2,6 %), echt 3,22 %. In G9 scheitert sie an der ersten Wahl ab 2019 in 27 von 72 Läufen. Dass im Spiel weniger verfällt, liegt zu einem großen Teil an Zehut, das sich im Spiel auflöst, statt wie echt mit 2,73 % zu scheitern (Abschnitt 2).

## 4 Gesamtlauf, Standard, Großlauf

a) G9 siehe Zieltabelle. b) Nicht erfüllt, Blau-Weiß 26, die Haredim an der 2. und 3. Wahl unter den Stimmen, dazu 1 Fall Absurdes. Nichts in den Standard. c) Beste Fassung ist G9 mit 401 in der zweiten Fassung (Likud im Rahmen, Gantz am Anker, Absurdes ok, zwei größte höher), Lücke Blau-Weiß und Haredim. d) Feste Tests auf G9 12 von 12 grün. e) Für die Runde nach dem Großlauf vorgemerkt: 172 zwei größte, 182 Likud unter 12, 176 Russischsprachige, 174 Säkulares Zentrum, 178 Otzma ohne Sitz, 188 verfallene Stimmen, 192 Netanyahu verlässt den Likud. Neu sind 190 und 191 (Yesh Atid) sowie 186 (Zehut), siehe Frage FDS.

## Fragen

```
FDP Bonus für das Amt beim Wechsel der Führung im Lager (401). Heute bekommt nur der Führende eines Lagers den Bonus, und zwar ganz. Überholt Gantz die Arbeitspartei, springt er in einer Woche von 7 auf 24 %, im Doc steht dagegen „Tauschen zwei Bewerber den Platz, springt nichts“. Vorschlag, zweite Fassung. Der Bonus wächst von 0 bei Gleichstand bis voll, sobald der Führende ein Viertel mehr Sitze hat als die zweite Liste seines Lagers. Weit vorn bleibt alles wie bisher, die Startwahl ist nicht berührt. Gemessen (36 Läufe): Gantz allein Höchstwert 21 statt 27 (Anker 19 bis 24), Likud 33,5 / 33,5 / 31 / 33 / 32, zwei größte 58 / 58 / 53, Absurdes ok, Blau-Weiß bleibt 26. Die erste Fassung (Bonus immer mal Vorsprung) schwächt auch den Likud (2020 26) und Blau-Weiß (23), deshalb nein. Vorschlag ja, zweite Fassung in G10.

FDS Was blockiert den Großlauf noch. Blau-Weiß 26 liegt vor allem an Yesh Atid. Es steht 2016 bis 2018 bei 10 bis 11 Sitzen (echt 16 bis 27) und verliert in der Woche, in der Gantz gründet, die Hälfte (auch ohne Bonus für das Amt von 8,8 auf 4,0 %, echt blieb es bei 9 bis 14). Die Haredim treffen die Stimmen an der ersten Wahl (11,6 zu 11,8 %), an der 2. und 3. fehlt der Zuwachs von Shas bei den Traditionellen (echt 13,5 und 13,7 %). Vorschlag, eine Runde vor dem Großlauf, nur Yesh Atid zerlegen (vor der Gründung und in der Woche der Gründung, welcher Teil des Nutzens, gegen die Umfragen). Die Haredim an der 2. und 3. Wahl kommen nach dem Großlauf, weil der Zuwachs von Shas 2019 aus dem Wahlkampf bei den Traditionellen kam und nicht an Haredim hängt.
```

## Quellen

- Wikipedia, Umfragen zur Wahl April 2019 (Yesh Atid, Gantz, Arbeitspartei), https://en.wikipedia.org/wiki/Opinion_polling_for_the_April_2019_Israeli_legislative_election
- Times of Israel, Gantz 19 bis 24 Sitze nach der ersten Rede, https://www.timesofisrael.com/survey-shows-gantzs-popularity-holding-steady-week-after-campaign-launch/
- Israel Hayom, Umfragen 17. Januar 2019, https://www.israelhayom.com/2019/01/17/polls-show-likud-in-lead-gantz-and-yesh-atid-far-behind/
- Times of Israel, Ergebnisse April 2019 (Neue Rechte 3,22, Zehut 2,73, Gesher 1,73), https://www.timesofisrael.com/4335320-ballots-cast-who-got-what/
- Tablet, 391.330 verfallene Stimmen April 2019, https://www.tabletmag.com/sections/israel-middle-east/articles/israel-rematch-elections
- IDI, Wahl 2022, fast 9 % verfallen, https://en.idi.org.il/articles/46229
- Times of Israel, Meretz 3,16 und Balad 2,9 % 2022, https://www.timesofisrael.com/netanyahu-won-8-seat-majority-over-his-opponents-despite-near-parity-in-raw-votes/
- Globes, verfallene Stimmen 2019 und 2020, https://www.globes.co.il/news/article.aspx?did=1001365144
- IDI, Shas je Wahl, https://en.idi.org.il/israeli-elections-and-parties/parties/shas
- Wikipedia, Wahl September 2019 (Shas 7,44, UTJ 6,06), https://en.wikipedia.com/wiki/September_2019_Knesset_election
- Jewish Virtual Library, Wahl 2020 (Shas 7,70, UTJ 5,98), https://www.jewishvirtuallibrary.org/israeli-electoral-history-2010-elections-to-the-23rd-knesset
- Jerusalem Post, Zuwachs von Shas September 2019, https://m.jpost.com/israel-elections/ultra-orthodox-voters-for-non-ultra-orthodox-parties-declines-602880
- IDI, Wahl 2021 nach religiöser Selbstzuordnung, https://en.idi.org.il/articles/39417
- Wikipedia, Moshe Feiglin, https://en.wikipedia.org/wiki/Moshe_Feiglin
- Wikipedia, Manhigut Yehudit, https://en.wikipedia.org/wiki/Manhigut_Yehudit
- Wikipedia, Zehut, https://en.wikipedia.org/wiki/Zehut
- Jewish Journal, Feiglin verlässt den Likud (6. Januar 2015), https://jewishjournal.com/israel/153133/
