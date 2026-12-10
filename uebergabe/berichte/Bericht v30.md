# Bericht v30 (10. Dezember 2026, Folgeauftrag zu Bericht v29, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v267 (236, 237, 238), Stand a35af2e. Ende der Runde Standard v296 (239 bis 245, Umbau für die Laufzeit), 1183 s, feste Tests grün. Seit 245 ist der Verlaufstest gleich dem Spiel ohne Messung |
| Entscheidungen | 1 Abwägung bei Gründungen nach dem Doc (239). 2 Ereignis Listen 7 Wochen vor der Wahl, Gründung bis 8 Wochen davor (240). 3 EI aus, EK in die Problemliste, Prüfung über ziele_aus_chef nach 1 und 2 |
| Parallel | ein zweiter Agent legt uebergabe/Pruefung Doc gegen Code v1.md ab, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 246, Fragen ab ET |
| Letzte Messungen | v288 bis v290 (Vorschläge EJ, EP, EO auf dem Standard v287), v291 neuer Standard mit 244, v292 bis v294 Vorschlag ES, v295 und v296 Standard mit 245, v297 und v298 Vorschlag ES auf dem reinen Stand, v299 und v300 EJ allein und mit ES b |

## Schritt 1, Abwägung bei Gründungen (239), Bau

| Teil | vorher (Übergang) | jetzt nach dem Doc |
| --- | --- | --- |
| Wert der eigenen Partei | (Milieu 10 plus Spitze) mal Hürdenchance mal Neigung | (Nähe voll 20 mal Inhaltegewicht, Milieu 10, Aussicht als Chef, Spitze) mal Hürdenchance mal Neigung |
| Aussicht als Chef | fehlte | 20 mal Ämtergewicht seines Typs mal Anteil an einem Amt, erwartete Sitze am Wahltag an 61 mal 10 Ressorts mal Chance zu regieren, höchstens 1 (der Chef nimmt eines) |
| erwartete Sitze | nur für die Hürde | aus derselben Probeumfrage (mit allen anderen Parteien und Messfehler der eigenen Umfrage) |
| Chance zu regieren einer neuen Partei | | wie die nächste Partei mit Sitzen, höchstens 0,5 (Ü) |
| Gegenwert | fest 20 | das beste echte Angebot einer Partei (Summe beim Beitritt mit der Zusage, die sie beim Anwerben gäbe, nur Parteien, die ihn nehmen würden) und seine jetzige Partei |
| Entschluss je Jahr | 50 % an der Schwelle 20 bis 100 % ab Wert 100 | 50 % am Gegenwert bis 100 % bei 80 darüber |
| Austritt, um zu gründen | jederzeit, wenn die eigene Partei über 20 lag | nur im letzten Jahr vor einer Wahl (Doc Zeitpunkt), sonst geht er nur mit einer anderen Partei oder ab dem Groll ohne Alternative |
| Abspaltung | Flügel nach Groll (Doc ohne Abwägung), Streit um die Richtung mit Sitzen aus der Probeumfrage gegen die jetzigen | unverändert, dort steht kein fester Wert |

Schalter KT_AUS=gruend_abwaegung (alles wie vorher) und KT_AUS=austritt_fenster (nur der Zeitpunkt beim Austritt wie vorher). Ausgaben für Einzelläufe KT_DBG_GRUEND=Name (Gründung, Austritt, Anwerbung).

Nachgerechnet in Lauf 1 (Einzellauf).

| Person | Zeitpunkt | Wert eigene Partei | Hürdenchance | erwartete Sitze | jetzige Partei | bestes Angebot |
| --- | --- | --- | --- | --- | --- | --- |
| Danon (Egoist, 55) | Juni 2015, Groll 53 | 136,5 | 0,57 | 4,2 | Likud 19,3 | 12 |
| Regev (Volkstribun, 70) | März 2015, Groll 60 | 85 | 0,99 | 8,7 | Likud 25,3 | 0 |
| Gantz (Egoist, 90) | Juli 2019 | 279 | 1,0 | 12 | | 43,4 |

Auch mit der Abwägung nach dem Doc gründet Danon. Den Ausschlag gibt die Spitze, beim Egoisten 20 mal Ämtergewicht 1,5 mal 3 = 90, zusammen mit der Neigung 2, gegen eine Summe in seiner Partei von 19. Mit dem Gründungsfenster tritt er 2015 nicht mehr aus, um zu gründen. In Lauf 1 treten Regev und Danon im Oktober 2015 trotzdem aus, mit Groll 100 ohne Alternative, als die Regierung um Yisrael Beiteinu erweitert wird (Groll der Übergangenen, Erdan wechselt zur gleichen Zeit mit Groll 86 zu Kulanu). Das ist ein eigener Befund, siehe Problemliste v30, Punkt 33.

Messungen laufen, v269 (239) und v270 (239 mit Schwelle 60).

## Schritt 1, Messung 239 (v269 Schwelle 40, v270 Schwelle 60, gegen v267)

| Größe | v267 Standard | v269 239, Schwelle 40 | v270 239, Schwelle 60 | Ziel |
| --- | --- | --- | --- | --- |
| Werte außerhalb des Bands | 10 | 8 | 10 | |
| Likud 2019a, 10 % und Mitte | 20,5 / 27,5 | 21 / 30 | 22,7 / 29,5 | 35 |
| Likud 2022, 10 % und Mitte | 9 / 19,8 | 17,2 / 26,5 | 13,2 / 23,5 | 32 |
| Likud 2026, 10 % und Mitte | 0 / 15,5 | 4,2 / 17,8 | 2,1 / 16,4 | 27 |
| Gantz da (mit Yesh Atid) | 36 (24) | 36 (20) | 35 (20) | fast alle |
| Liste von Gantz, Mitte in % | 17,1 | 16,7 | 17 | 26,1 |
| Rotation | 4 ok | 5 ok | 4 ok | fest |
| Mittepartei über 30 | 0 NEIN | 0 NEIN | 1 NEIN | fest |
| Wahlen 2015 bis 2026 | ok | NEIN | ok | fest |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (9 bis 13) | 11 (8 bis 14) | 11 (8 bis 14) | 10 bis 13 |
| Gründungen (36 Läufe), davon nach der zweiten Wahl weg | 115, 23 % | 178, 29 % | 115, 24 % | |
| Partei Regev, Danon, Sa'ar, Netanyahu | 23, 18, 21, 10 (v260) | 32, 28, 11, 8 | 21, 0, 17, 11 | echt nur Sa'ar 2020 |
| Partei Barak (echt 2019) | 12 | 16 | 12 | möglich |
| Dauer | 1179 | 1361 (Fremdlast) | 1184 (Fremdlast) | unter 1200 |

Die Abwägung nach dem Doc bremst die Gründungen nicht, sie öffnet sie. Vorher stand ein festes Angebot von 20 dagegen, jetzt das beste echte Angebot, und das ist für einen Parteilosen oft 0 (kaum eine Partei nimmt jemanden, der mit Groll ausgetreten ist). Der Likud steht trotzdem besser, weil die Personenparteien aus dem Likud jetzt erst im Gründungsfenster entstehen und in der Mehrzahl an der Hürde scheitern, statt Jahre vorher auszutreten.

Ya'alon (Telem 2019) gründet in keinem Lauf, Barak in 12 bis 16. Ya'alon ist Überzeugter, und der gründet nach dem Doc nur, wenn seine Kernachse sonst niemand vertritt. Levy-Abekasis und Shelah gründen ebenfalls nie. Beide sind in den Daten Überzeugte (Levy pragmatisch mit Bekanntheit 55, Shelah prinzipientreu mit 35) und Abgeordnete. Sie müssten erst austreten (Groll ab 60 mit Alternative, ab 80 ohne) und dann an derselben Regel vorbei. Zur Bekanntheit von Levy. Ihre noch namenlose Partei lag im März 2018 in einer Umfrage bei 5 Sitzen und im April 2018 bei 8 (Times of Israel, Al-Monitor), nach der Gründung im Dezember 2018 bei 4 bis 5 (Israel Hayom). Wer ohne Liste und Namen 5 bis 8 Sitze holt, ist breit bekannt, 55 ist eher zu niedrig, Vorschlag 65 (Ü). Gesher scheiterte im April 2019 mit 1,73 %. Shelah (früher Journalist, Abgeordneter seit 2013) passt zu 35, Tnufa zog 2021 vor der Wahl zurück. Die Schwelle anzupassen löst das nicht, die Sperre ist die Regel für Überzeugte. Frage EM.

Zu 239 d. Danon gründet mit der Abwägung nach dem Doc bei 40 weiter (28 von 36), bei 60 nie. Den Ausschlag gibt beim Egoisten die Spitze (90) mal Neigung 2, und als Parteiloser hat er kein Angebot dagegen. Ausgetreten ist er vorher wegen Groll 100 aus der Erweiterung der Regierung (siehe 241). Vorschlag für das Doc. Schwelle 60 bleibt, wie im Doc (Gründung durch Parteilose, Bedingung „Bekanntheit ab 60“), 40 fällt weg. Frage EJ ist damit beantwortet, wenn Pascal zustimmt. Bis dahin bleibt 40 im Standard, weil v269 mit 40 nicht schlechter ist als v270 und die Entscheidung bei Pascal liegt.

## Folgeauftrag 2 zu v29

| Punkt | Stand |
| --- | --- |
| 1a Regeln in jeder Verhandlung (242 a) | gebaut, Schalter KT_AN=regeln_immer, Messung v273. Die Wochenschritte der Koalition (Nachverhandlung, Erweiterung, Rauswurf, Misstrauen, Neuwahlanreiz) und die Prüfung „würde sprengen“ laufen mit der Kommandozeile REGELN wie die Regierungsbildung |
| 1b Chance zu regieren aus der Umfrage (242 b) | gebaut, KT_AN=chance_umfrage, Messung v274. Chance, dass die Parteien in der ersten Wahl eines Kandidaten nach der Umfrage mit Messfehler auf 61 kommen (Messfehler und Bewegung wie bei der Hürde). Erste Wahl (Ü) heißt, nach der öffentlichen Schätzung aus 68 geht die Partei eher in seine Regierung als nicht. Wer in beiden ersten Wahlen steht, zählt beide (höchstens 1). Gilt beim Anwerben, Beitritt, Gründen (Aussicht als Chef aus 239) und im Neuwahlanreiz, dort mit den eigenen erwarteten Sitzen der Partei |
| 1c zwei Bedingungen für neue Fraktionen (242 c) | gebaut, KT_AN=bed_zwei, Messung v275 |
| 1d Lücke je Milieu und Anteil (242 d) | gebaut, KT_AN=luecke_doc, Messung v276. Wähler mit ihrer Beteiligung gegen alle Wähler in Sitze, nahe Gruppen je Milieu und Anteil über die Schmerzgrenzen (Kern und Neben nach Anteil), statt Spannen. Der Boykott war schon draußen (er ist keine Gruppe im Wählermodell), der Prüfbericht irrt dort |
| 1 zusammen | Messung v277 |
| 2 Sammelentscheidung | in doc_aenderungen eingetragen, Ruhewert Lapid (60) und Lieberman (65) in den Startdaten (Feld ruhe), im Code nur noch der Messwert KT_LAPID |
| 3a Tkuma 62 | gebaut (Gegenvorschlag 69 nur noch mit KT_TKUMA_69=1), Messung v282 mit festen Tests, damit die Listenbildung 2015 geprüft ist |
| 3b Eintrag 68 | Zerlegung unten, Messung ohne 68 v279 |
| 3c Rettung an der Hürde | Messung ohne Rettung v280 |
| 3d Bonus für das Amt zwischen den Wahlen | Herkunft unten, Messung mit 0 (Doc ohne 33) v281 |
| 3e Marzel und Gopstein | Frage EN unten |
| dazu 241 | Übergangen nur bei Bildung oder Verlust des Amts, Messung v278 |

### 3d Herkunft der „Entscheidung vom 5. Dezember 2026“ (Eintrag 33)

Gesucht in allen Berichten, Problemlisten und im Prompt. Eintrag 33 entstand mit v91 (Bericht Fable v10 bis v11). In der Problemliste v4 (Stand 5. Dezember 2026 abends) steht 33 unter „Entscheidungen offen“ mit meinem Vorschlag „bleibt“. Eine Antwort von Pascal dazu steht nirgends, auch in keinem Folgeauftrag. Das Datum im Code ist das Datum des Vorschlags, keine Entscheidung. Frage bleibt offen, gemessen wird mit 0 (der alte Doc-Text, zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl).

### 3e Marzel und Gopstein (Eintrag 169), Frage EN

Im Konzept stehen beide als Volkstribune, in den Daten als Überzeugte. 169 hat den Typ als Vorschlag umgestellt, damit die Regel zur Mäßigung vor der Wahl (BR, entschieden) belegtes Verhalten abbildet. Am 17. März 2019 schloss das Höchstgericht Ben-Ari aus und ließ Ben-Gvir zu, am 25. August 2019 schloss es Marzel und Gopstein wegen Hetze zum Rassismus aus und wies den Antrag gegen Ben-Gvir ab (Times of Israel, Jerusalem Post, Israel Hayom, wie in 169). Ben-Gvir mäßigte seinen Auftritt (Anfang 2020 nahm er auch das Bild von Goldstein in seinem Wohnzimmer ab), Marzel und Gopstein taten das nicht. Als Überzeugte tragen sie das Risiko 25 % je Wahl, als Volkstribune 5 %. Vorschlag, Überzeugte bleiben in den Daten, das Doc wird angepasst. Das ist eine Frage an Pascal, weil sich damit der Typ zweier Personen aus dem Konzept ändert.

## Schritt 2 und 3, Messung 240 allein (v271) und 239 mit 240 (v272, neuer Standard)

| Größe | v267 | v271 nur 240 | v272 239 und 240 | Ziel |
| --- | --- | --- | --- | --- |
| Werte außerhalb des Bands | 10 | 11 | 12 | |
| Gantz beim Ereignis Listen, Mitte in % | 11,6 | 14,1 | 13,5 | echt Januar 2019 etwa 11 bis 12, nach der Rede im Februar 16 bis 19 |
| Yesh Atid beim Ereignis Listen, Mitte in % | 7,1 | 4,6 | 4,5 | etwa 8 bis 10 |
| Gantz vor Lapid beim Ereignis Listen | 36 von 36 | 36 von 36 | 36 von 36 | ja |
| Gantz auf Platz 1 der gemeinsamen Liste | 24 von 24 | 22 von 22 | 28 von 28 | ja |
| Liste von Gantz an der ersten Wahl ab 2019, Mitte in % | 17,1 | 19 | 18,7 | 26,1 (35 Sitze) |
| Arbeitspartei, Mitte in % | 9,1 | 7,9 | 8,6 | 4,4 |
| Kulanu, Mitte in % | 6,5 | 6,7 | 7,1 | 3,5 (4 Sitze) |
| Partei Bennett, Mitte in % | 7,1 | 7,5 | 8,4 | 3,22 |
| Mittepartei über 30 | 0 NEIN | 0 NEIN | 2 NEIN | fest |
| Rotation | 4 ok | 1 NEIN | 6 ok | fest |
| Wahlen 2015 bis 2026 | ok | NEIN | ok | fest |
| Likud 2019a, 10 % und Mitte | 20,5 / 27,5 | 21,5 / 28 | 21,5 / 28,5 | 35 |
| Likud 2022, 10 % und Mitte | 9 / 19,8 | 13 / 23,5 | 16,5 / 24 | 32 |
| Likud 2026, 10 % und Mitte | 0 / 15,5 | 6,3 / 18,4 | 5,6 / 19,5 | 27 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (9 bis 13) | 11 (9 bis 13) | 11 (8 bis 14) | 10 bis 13 |
| Block der Startwahl | ok | ok | ok | fest |
| feste Tests | 12 grün | | 12 grün | |
| Dauer ohne Fremdlast | 1179 | 1403 | 1492 | unter 1200 |

Die Stimmteilungsabkommen bleiben beim Ereignis 2 Wochen vor der Wahl, unverändert. Der Wahlkampf beginnt am Stichtag mit den geltenden Listen, beim Ereignis Listen werden Grenzen und Wahlkampfwert umgelegt (Gantz gründet im Mittel 15 Wochen vor der Wahl, also gut eine Woche vor dem Stichtag, und zählt dort als neue Liste mit der Grenze für neue Listen).

239 und 240 sind Entscheidungen von Pascal und damit Standard (v272). Die festen Tests sind grün, die Dauer liegt mit 1492 s über 1200. Umbau läuft (Schritt 3), ohne Grenze für Parteien.

Wo die Zeit hingeht (Profil Lauf 1, v272 gegen v263). Der Zuwachs kommt fast ganz aus der Prüfung der Bündnisse alle 4 Wochen (buendnis.pruefen, 40 auf 69 s im Profil). Mit 239 gibt es mehr kleine, an der Hürde gescheiterte Parteien, und jede prüft Anschluss und Fusion mit jeder größeren Partei, je Paar einmal das ganze Wählermodell mit der gemeinsamen Liste (_wert, 1.001 auf 1.813 Aufrufe).

## Schritt 3, Umbau für die Laufzeit (gleiches Ergebnis oder belegt ohne Wirkung)

| Umbau | Ergebnis | Prüfung |
| --- | --- | --- |
| Würfe der Chance auf 61 Sitze (block3.bchance) in C (kern/vt/c/bchance.c, beim ersten Aufruf übersetzt, ohne Compiler Python wie vorher, Schalter KT_AUS=bchance_c) | gleich | dieselben Zufallszahlen aus random.Random(7) als Feld (numpy RandomState([7]) liefert dieselbe Folge), dieselben Rechenschritte, auch die Summe nach Neumaier wie sum() in Python 3.13. 300 zufällige Fälle ohne Abweichung, Lauf 3 ganz gleich bis auf die Rechenzeit. Je Aufruf 6,5 ms auf 0,45 ms |
| Vorprüfung der Bündnisse (buendnis.pruefen) ohne Wählermodell der gemeinsamen Liste, ein Paar fällt weg, wenn seine Summe dort mehr als 30 Punkte unter −15 liegt (Schalter KT_AUS=buendnis_vorpruefung) | spart 57 % der Rechnungen mit Wählermodell | 4.077 Paare aus 4 Läufen (2, 5, 7, 11), die Summe mit Wählermodell liegt höchstens 20,4 Punkte über der ohne, kein übersprungenes Paar hätte −15 erreicht. Die Chancen aus der Vorprüfung werden nicht behalten |

Messung des Standards mit beiden Umbauten läuft (v283, danach feste Tests).

## Folgeauftrag 2, Messung 1a (v273, Regeln in jeder Verhandlung, gegen v272)

| Größe | v272 | v273 |
| --- | --- | --- |
| Werte außerhalb des Bands | 12 | 12 |
| Likud 2019a, 10 % und Mitte | 21,5 / 28,5 | 14 / 26 |
| Likud 2022, 10 % und Mitte | 16,5 / 24 | 6,3 / 20,5 |
| Abgänge aus dem Likud (Abspaltung, Streit um die Richtung) | 25 | 49 |
| Rotation | 6 ok | 7 ok |
| Mittepartei über 30 | 2 NEIN | 3 NEIN |
| Wahlen 2015 bis 2026 | ok | ok |
| Regierungen bis 2019 im Mittel | 1,31 | 1,25 |

Mit den Regeln in der Nachverhandlung verdoppeln sich die Abgänge aus dem Likud. Ursache wird nachgerechnet, sobald die Messung der Dauer durch ist (keine Fremdlast bis dahin). Vermutung, Groll im eigenen Haus (--hausgroll) und das Amt des Ministerpräsidenten in jeder Nachverhandlung ändern, wer bei einer Erweiterung Ressorts verliert, und 241 (Groll der Übergangenen nur bei Verlust) gehört dazu.

### Messung v283 (Standard mit C und Vorprüfung, ohne Fremdlast)

Dauer 1297 s (v272 1492), Summe der Rechenzeiten 2.493 s (v272 2.894). Feste Tests 12 von 12 grün (uebergabe/daten/feste_v283). Werte außerhalb des Bands 12, Rotation 5 ok, Mittepartei 2 NEIN, Wahlen 2015 bis 2026 NEIN (v272 ok, Grenzfall), Likud 2019a 28,5, 2022 24,5, 2026 20,1.

Die Läufe sind nicht mehr gleich v272 (34 von 36 verschieden), obwohl die Vorprüfung kein Paar überspringt, das zählen würde. Nachgerechnet, mit KT_AUS=buendnis_vorpruefung ist Lauf 3 wieder genau gleich v272, die C-Fassung von bchance ändert nichts. Ursache ist ein Befund im Wählermodell. Jede Rechnung mit einer gedachten gemeinsamen Liste verändert den Stand des Modells für die nächste echte Umfrage (Probe Lauf 2, September 2016, nach 10 gedachten Listen Anteile bis 0,2 Punkte anders, nach partei_anteile 0,25). Schon zwei Umfragen hintereinander ohne Änderung weichen um 0,007 Punkte ab, das Modell trägt einen Teil seines Stands von Aufruf zu Aufruf weiter (Amt, Knappheit und mehr). Wie viele Listen das Spiel durchrechnet, verschiebt damit den Verlauf. Das ist kein Fehler der Vorprüfung, es macht die Läufe nur empfindlich für jede Änderung an der Zahl der Rechnungen. Problemliste v30, Punkt 35.

Weiterer Umbau ohne Änderung des Ergebnisses, ein Zwischenspeicher für die Sitze in Block 3 (block3.sitze, Schlüssel sind die Listen in ihrer Reihenfolge und alle Eingaben, Lauf 3 mit und ohne gleich, 47 % der Aufrufe aus dem Speicher, Schalter KT_AUS=sitze_speicher). Messung v284.

### 3b Eintrag 68 zerlegt (erwartete Koalition bei der Wahlentscheidung)

| Teil | 68 (im Standard) | DT koalitionsgerichtetes Wählen (aus) | Sammlung hinter dem Kandidaten (Bonus für das Amt, im Standard) |
| --- | --- | --- | --- |
| Frage der Gruppe | geht diese Partei mit dem Kandidaten, den ich loswerden will | kommt diese Partei in die Regierung meines Kandidaten | wer wird Ministerpräsident, welche Liste trägt meinen Kandidaten |
| Richtung | Abzug für den Verdacht der Zusammenarbeit mit dem Gegner | Abzug für fehlende Aussicht beim eigenen Kandidaten | Zuschlag für die stärkste Liste im eigenen Lager |
| wer | Kompromisslose ganz, Prinzipientreue halb, Pragmatische nicht | Pragmatische ganz, Prinzipientreue halb, Kompromisslose nicht | nach Anteil (93) |
| Stärke | 0,6 mal Wahrscheinlichkeit, bis doppelt mit der Empörung, wenn der Gegner regiert | 0,3 mal (1 minus Aussicht) mal Knappheit des Rennens | 1,18 mal Chance mal Knappheit |
| Wahrscheinlichkeit | öffentliche Schätzung (koalition_wahrscheinlich, Regierungswille, Lager, Anklage, Beziehung, Groll, Geschichte, logistisch durch 15) | dieselbe Schätzung | Umfrage |
| gerechnet | zu den Terminen der öffentlichen Umfragen, auch zur Startwahl, steckt in der Eichung | wie 68, nur in den letzten 16 Wochen | jede Umfrage, zwischen den Wahlen halb |

Überschneidung. 68 und DT nutzen dieselbe Schätzung und schauen von zwei Seiten auf dieselbe Partei. Für eine prinzipientreue Gruppe zählt eine Partei, die eher zum Gegner geht, in beiden Regeln als schlecht, einmal als Verräter (68), einmal als aussichtslos (DT). Mit beiden an würde das doppelt zählen, deshalb ist es richtig, dass DT aus ist. Mit dem Bonus für das Amt überschneidet sich 68 kaum, der Bonus belohnt die größte Liste, 68 bestraft eine Partei für einen möglichen Partner.

Was 68 heute bewirkt, misst v279 (ohne 68). Vorschlag nach der Messung im Abschnitt Fragen.

### Messung v284 (Standard mit Speicher für die Sitze, ohne Fremdlast)

Alle 36 Läufe genau gleich v283, der Speicher ändert nichts am Ergebnis. Summe der Rechenzeiten 2.315 s (v283 2.493), Dauer 1210 s. Die Reihenfolge der Läufe (längste zuerst) kam noch aus den Rechenzeiten vom 9. Dezember (tests/verlauf/dauern.json). Mit den Rechenzeiten aus v284 ergibt die Verteilung auf zwei Kerne nachgerechnet 1160 statt 1197 s reine Rechenzeit, die Datei ist erneuert. Die Reihenfolge ändert kein Ergebnis. Erwartete Dauer damit etwa 1175 s, gemessen wird sie im nächsten Standardlauf.

| Stand | Dauer | Summe Rechenzeit |
| --- | --- | --- |
| v267 (vor 239 und 240) | 1179 | |
| v272 (239 und 240) | 1492 | 2.894 |
| v283 (C, Vorprüfung) | 1297 | 2.493 |
| v284 (dazu Speicher für die Sitze) | 1210 | 2.315 |

## Folgeauftrag 2, Messungen gegen v284 (Standard mit 239, 240 und Umbau, vor 243)

| Messung | außerhalb Band | Likud 2019a (10 % / Mitte) | Likud 2022 | Likud 2026 | Rotation | Mittepartei über 30 | Wahlen 2015 bis 2026 | Gantz mit Lapid |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v284 Standard | 12 | 21,5 / 28,5 | 18 / 24,5 | 11,2 / 20,1 | 5 ok | 2 NEIN | NEIN | 24 |
| v273 1a Regeln immer | 12 | 14 / 26 | 6,3 / 20,5 | 0 / 18,6 | 7 ok | 3 NEIN | ok | 21 |
| v274 1b Chance aus der Umfrage | 10 | 20,5 / 29 | 13,1 / 24 | 4,8 / 18,4 | 4 ok | 1 NEIN | ok | 23 |
| v275 1c zwei Bedingungen | 12 | gleich | gleich | 11,2 / 20,6 | 5 ok | 2 NEIN | NEIN | 24 |
| v276 1d Lücke nach dem Doc | 12 | gleich | gleich | gleich | 5 ok | 2 NEIN | NEIN | 24 |
| v277 1a bis 1d | 11 | 14,5 / 26,5 | 7,8 / 24,2 | 3,8 / 18 | 9 ok | 1 NEIN | ok | 22 |
| v278 241 Übergangen | 7 | 20,5 / 26,5 | 11,1 / 23,5 | 0 / 17,5 | 2 NEIN | 2 NEIN | ok | 26 |
| v279 ohne 68 | 8 | 19,5 / 27 | 13,5 / 22 | 1,4 / 19 | 4 ok | 2 NEIN | ok | 16 |
| v280 ohne Rettung an der Hürde | 5 | 24 / 32 | 19,5 / 29 | 6,6 / 22,5 | 4 ok | 6 ok | NEIN | 25 |
| v281 Amt zwischen den Wahlen 0 | 9 | 19,5 / 26,5 | 12,2 / 23 | 1,8 / 17,9 | 7 ok | 1 NEIN | ok | 26 |

1c verändert 4 von 36 Läufen (v275), 1d keinen (v276). Die Lücke erreicht in keinem Lauf die 4 Sitze, die eine Gründung aus einem Milieu braucht, weder mit der alten noch mit der neuen Rechnung. 1a verdoppelt in v273 die Abgänge aus dem Likud und lässt ihn in einzelnen Läufen einbrechen (Lauf 28, Erweiterung im Oktober 2015 mit der Zionistischen Union, Regev mit Groll 100 aus dem Likud, 2016 Rauswurf der Union, Danon mit Groll 115 zu Kulanu, danach Regierung unter Yesh Atid mit dem Likud als Juniorpartner). Gemessen wird 1a zusammen mit 241 (v285) und alles zusammen mit 241 (v286).

### 3c Rettung an der Hürde (Eintrag 43), Sitze an der ersten Wahl ab 2019

| Partei | mit Rettung, Mitte (Läufe ohne Sitz) | ohne Rettung |
| --- | --- | --- |
| Partei Bennett | 10 (2) | 12 (3) |
| Zehut | 0 (31) | 0 (34) |
| Meretz | 6 (1) | 8 (4) |
| Kulanu | 9 (0) | 9 (2) |
| Otzma | 0 (20) | 0 (29) |
| Yachad | 6 (13) | 6 (15) |
| Tkuma | 5 (12) | 0 (25) |
| Jüdisches Heim | 4,5 (14) | 0 (25) |

Der Partei Bennett bringt die Rettung nichts, sie liegt in der Regel klar über der Hürde (8,4 % im Mittel). Zehut scheitert so oder so fast immer. Gerettet werden vor allem Tkuma, das Jüdische Heim und Otzma, also die kleinen Parteien rechts von Bennett. Ohne Rettung stehen der Likud und die Mitte besser im Band (5 statt 12 Werte außerhalb, Mittepartei über 30 in 6 Läufen und damit ok), dafür fällt die Zahl der Wahlen 2015 bis 2026 unter die Prüfung (Läufe mit 3 Wahlen 10 statt 3). Echt scheiterten im April 2019 die Neue Rechte und Zehut, das Jüdische Heim und Tkuma kamen nur auf einer Liste mit Otzma hinein. Vorschlag in den Fragen (EO).

### 3d Bonus für das Amt zwischen den Wahlen

Mit 0 (v281) 9 statt 12 Werte außerhalb des Bands, Rotation 7, der Likud an den Wahlen etwas schwächer. Wie stark der Likud in den Umfragen zwischen den Wahlen steht (der Grund für 33, echt 2016 bis 2018 im Mittel 25,7 Sitze), wird nachgerechnet. Frage EP.

### Zusammen mit 241 (v285 1a und 241, v286 1a bis 1d und 241, gegen v284)

| Größe | v284 | v273 1a | v285 1a und 241 | v277 1a bis 1d | v286 1a bis 1d und 241 |
| --- | --- | --- | --- | --- | --- |
| außerhalb Band | 12 | 12 | 9 | 11 | 9 |
| Likud 2019a (10 % / Mitte) | 21,5 / 28,5 | 14 / 26 | 19,5 / 26 | 14,5 / 26,5 | 23 / 27 |
| Likud 2022 | 18 / 24,5 | 6,3 / 20,5 | 14,5 / 23 | 7,8 / 24,2 | 16,9 / 26 |
| Likud 2026 | 11,2 / 20,1 | 0 / 18,6 | 7,3 / 20,5 | 3,8 / 18 | 10,1 / 23 |
| Rotation | 5 ok | 7 ok | 2 NEIN | 9 ok | 4 ok |
| Wahlen 2015 bis 2026 | NEIN | ok | NEIN | ok | NEIN |

241 fängt die Einbrüche des Likud aus 1a ab. Beides gehört zusammen in den Standard.

## Schritt 3 und Folgeauftrag 2, neuer Standard v287

Im Standard 239, 240, 241, 242 a bis d, 243 und der Umbau für die Laufzeit (bchance in C, Vorprüfung der Bündnisse, Speicher für die Sitze, Reihenfolge der Läufe). Tkuma bleibt bei 69 (Frage EQ). Feste Tests 12 von 12 grün (uebergabe/daten/feste_v287). Dauer 1178 s ohne Fremdlast, Summe der Rechenzeiten 2.330 s.

| Größe | v267 (Ausgang) | v272 (239, 240) | v287 (Standard v30) | Ziel |
| --- | --- | --- | --- | --- |
| Dauer | 1179 | 1492 | 1178 | unter 1200 |
| feste Tests | 12 grün | 12 grün | 12 grün | |
| Werte außerhalb des Bands | 10 | 12 | 7 | |
| Block der Startwahl | ok | ok | ok | fest |
| Wahlen 2015 bis 2026 | ok | ok | ok | fest |
| Rotation | 4 ok | 6 ok | 2 NEIN | fest |
| Mittepartei über 30 | 0 NEIN | 2 NEIN | 0 NEIN | fest |
| Likud 2019a (10 % / Mitte) | 20,5 / 27,5 | 21,5 / 28,5 | 18,2 / 27,5 | 35 |
| Likud 2021 | | 18 / 24 | 12,2 / 29 | 30 |
| Likud 2022 | 9 / 19,8 | 16,5 / 24 | 11,6 / 24,5 | 32 |
| Likud 2026 | 0 / 15,5 | 5,6 / 19,5 | 4,4 / 20,5 | 27 |
| Gantz da (mit Lapid, Gantz auf Platz 1) | 36 (24) | 36 (28, 28) | 36 (26, 25) | |
| Gantz beim Ereignis Listen, Mitte in % (Lapid) | 11,6 (7,1) | 13,5 (4,5) | 13,4 (4,2) | Gantz klar vor Lapid |
| Liste von Gantz an der ersten Wahl ab 2019 | 17,1 | 18,7 | 18,8 | 26,1 |
| Arbeitspartei | 9,1 | 8,6 | 6,6 | 4,4 |
| Kulanu | 6,5 | 7,1 | 6,2 | 3,5 |
| Partei Bennett | 7,1 | 8,4 | 9 | 3,22 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (9 bis 13) | 11 (8 bis 14) | 11 (8 bis 14) | 10 bis 13 |
| Gründungen von Regev, Danon, Sa'ar, Netanyahu | 23, 18, 21, 10 (v260) | 33, 34, 7, 6 | 32, 21, 10, 4 | echt nur Sa'ar |

## Vorschläge auf dem neuen Standard (v288 bis v290, je einzeln gegen v287)

Gleicher Stand wie v287, je ein Schalter. v288 Schwelle 60 für Gründungen durch Parteilose (EJ), v289 Bonus für das Amt zwischen den Wahlen 0,25 (EP), v290 ohne Rettung an der Hürde (EO). Rohdaten in uebergabe/daten/verlauf_v288 bis v290, feste Tests für v290 in uebergabe/daten/feste_v290.

| Größe | v287 Standard | v288 Schwelle 60 | v289 Amt 0,25 | v290 ohne Rettung |
| --- | --- | --- | --- | --- |
| Dauer | 1178 | 937 | 1140 | 1144 |
| feste Tests | 12 grün | nicht berührt | nicht berührt | test_richtung ROT |
| Werte außerhalb des Bands | 7 | 12 | 11 | 6 |
| Wahlen 2015 bis 2026 | ok | ok | ok | ok |
| Rotation | 2 NEIN | 7 ok | 4 ok | 4 ok |
| Mittepartei über 30 | 0 NEIN | 0 NEIN | 1 NEIN | 5 ok |
| Likud 2019a (10 % / Mitte) | 18,2 / 27,5 | 21 / 26 | 17,5 / 27 | 19,9 / 29 |
| Likud 2021 | 12,2 / 29 | 16,8 / 24 | 7,5 / 24 | 19,6 / 31 |
| Likud 2022 | 11,6 / 24,5 | 13 / 25,5 | 5,8 / 22,5 | 16,5 / 24,5 |
| Likud 2026 | 4,4 / 20,5 | 3,1 / 17,2 | 0 / 17,5 | 8,5 / 23,5 |
| Likud in den Umfragen 2016 bis 2018 (echt 25,7) | 27,3 | 27,3 | 25,7 | 28,4 |
| Gantz da (mit Lapid) | 36 (26) | 34 (19) | 35 (21) | 36 (23) |
| Liste von Gantz an der ersten Wahl ab 2019 | 18,8 | 17,7 | 17,6 | 20,1 |
| Arbeitspartei, Kulanu, Partei Bennett | 6,6, 6,2, 9 | 7,6, 6,3, 8,5 | 7,9, 6,6, 9 | 6, 8,5, 9,8 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 14) | 11 (8 bis 14) | 11 (8 bis 14) | 9 (7 bis 12) |
| Gründungen Regev, Danon, Sa'ar, Netanyahu | 32, 21, 10, 4 | 26, 0, 10, höchstens 2 | 33, 27, 8, 9 | 31, 34, 11, höchstens 5 |
| neue Parteien in 36 Läufen (davon Salah) | 340 (32) | 246 (0) | 378 (30) | 354 (31) |

Befund EJ (v288). Mit 60 gründet Danon nie, Netanyahu kaum. Der Likud steht trotzdem schlechter (12 statt 7 Werte außerhalb, 2026 Mitte 17,2), weil Regev weiter in 26 Läufen gründet. Regev ist Abgeordnete und fällt nicht unter die Schwelle für Parteilose. Die Schwelle löst also nur den Fall Danon, nicht Eintrag 36. Mit 60 fällt auch die Partei Salah weg (32 Gründungen in v287, 0 in v288), siehe Eintrag 38 der Problemliste. Rotation 7 statt 2 liegt in der Streuung (v278 2, v286 9). Vorschlag bleibt 60, weil das Doc es so sagt, mit dem Hinweis, dass der Verlauf dadurch nicht besser wird.

Befund EP (v289). Mit 0,25 trifft der Likud in den Umfragen 2016 bis 2018 genau den echten Wert (25,7). Dafür steigt die Zahl der neuen Parteien von 340 auf 378, Danon 27, Netanyahu 9, und der Likud fällt 2021 bis 2026 aus dem Band (2026 Mitte 17,5, 10 % bei 0). Der schwächere Amtsbonus macht die Regierenden zwischen den Wahlen schwächer, die Gründer sehen mehr Aussicht. Vorschlag 0,5 bleibt (Umfragen 1,6 Sitze über echt, Verlauf deutlich besser).

Befund EO (v290). Ohne Rettung ist der Verlauf auf dem neuen Standard am besten (6 Werte außerhalb, Mittepartei über 30 in 5 Läufen ok, Wahlen 2015 bis 2026 jetzt ok, anders als in v280 auf dem alten Stand). Aber die feste Prüfung test_richtung wird rot, Meretz kommt ohne Ausgangswert nur auf 2,74 % statt mindestens 3,25 %. Dazu sinkt die Zahl der Listen mit Sitzen auf 9 (Ziel 10 bis 13). Feste Prüfungen werden nicht gelockert, die Rettung bleibt deshalb im Standard. Frage an Pascal, ob die Prüfung für Meretz mit oder ohne Rettung gemeint war.

## 244, Raed Salah gründet nicht mehr (Berichtigung nach 163), neuer Standard v291

Beim Zählen der neuen Parteien für v288 fiel die Partei Salah auf, 32 Gründungen in 36 Läufen (v287), mit Schwelle 60 keine. Raed Salah lehnt nach 163 Wahlen zur Knesset ab (Doc, Startdaten, „boykottiert Wahlen, verboten ab November 2015“) und darf keine Partei gründen. Die Sperre fehlte in drei Wegen der Gründung (Gründung durch Parteilose, Gründung für eine Lücke, Mitgründer). Vor 239 war das verdeckt, sein Wert lag unter dem alten Bezugswert (v267 0, v269 28, v272 32 Läufe mit Partei Salah). Berichtigt ohne Frage, Eintrag 244, Schalter wie bei 163 (KT_AUS=knesset_nein).

| Größe | v287 | v291 (mit 244) |
| --- | --- | --- |
| Dauer | 1178 | 1158 |
| feste Tests | 12 grün | 12 grün (uebergabe/daten/feste_v291) |
| Werte außerhalb des Bands | 7 | 9 |
| Rotation | 2 NEIN | 10 ok |
| Mittepartei über 30 | 0 NEIN | 0 NEIN |
| Wahlen 2015 bis 2026 | ok | ok |
| Arabische Listen 2021, 2022 (10 % / Mitte / 90 %, echt 10) | 10 / 12 / 14 ok, 10 / 13,5 / 15 ok | 10,5 / 12 / 15 NEIN, 10,5 / 13,5 / 14,5 NEIN |
| Likud 2019a, 2022, 2026 (10 % / Mitte) | 18,2 / 27,5, 11,6 / 24,5, 4,4 / 20,5 | 18,2 / 27, 10,1 / 24,4, 5,9 / 17 |
| Likud in den Umfragen 2016 bis 2018 (echt 25,7) | 27,3 | 27,7 |
| Gantz da (mit Lapid) | 36 (26) | 36 (23) |
| Liste von Gantz an der ersten Wahl ab 2019 | 18,8 | 18,2 |
| neue Parteien (Regev, Danon, Sa'ar, Netanyahu, Salah) | 340 (32, 21, 10, 4, 32) | 315 (28, 23, 11, 7, 0) |

Die zwei neuen Werte außerhalb des Bands sind die arabischen Listen 2021 und 2022, um einen halben Sitz über echt an der unteren Grenze, weil keine Stimmen mehr an eine Partei Salah unter der Hürde gehen. Rotation springt bei fast gleichem Stand zwischen 2 und 10 (v278 2, v286 9, v287 2, v288 7, v291 10), die Prüfung misst bei 36 Läufen vor allem die Streuung (Eintrag 37).

## Eintrag 36, Regev nach der Regierungsbildung übergangen, Vorschlag ES (v292 bis v294, gegen v291)

Spur Lauf 0 (v291). Regev hat ab dem 23. März 2015 Groll 60 gegen Netanyahu. Nach dem Doc (Übergangen) erwartet der Likud 4 Plätze (Sitzanteil an der Koalition mal 24 minus 4 für das Amt des Ministerpräsidenten, durch 2, nach 162), hat aber nur 3 der 10 Ressorts. Ya'alon und Katz behalten ihre Ressorts (Fortführung), Shalom bekommt Außen, Regev steht auf Platz 4 ohne Ressort, kein Amt trotz Anspruch +30, mal Volkstribun und kompromisslos 60. Ab 80 tritt sie ohne Alternative aus und gründet 2019. Echt bekam sie Kultur und Sport, der Likud hatte 2015 zwölf Minister. Zwei Vorschläge hinter Schaltern.

a (KT_AN=minister_rest). Fehlen der Partei Ressorts bis zu ihrer Erwartung, besetzt sie die leeren Plätze mit Ministern ohne eines der 10 Ressorts im Spiel (das Amt „Minister“ gibt es schon für Zusagen). Wer hinter seinem Anspruch landet, bekommt +10 je Platz wie bei den Ressorts.
b (KT_AN=platz_fortf). Wer sein Ressort nach der Fortführung behält, besetzt einen der erwarteten Plätze, die Erwartung der übrigen zählt ohne ihn. Vorher zählte der Rang ab dem ersten freien Ressort, die Erwartung aber mit allen Plätzen. Mit a allein bekam der Likud 2015 deshalb 6 Ämter statt 4.

| Größe | v291 | v292 a | v293 b | v294 a und b |
| --- | --- | --- | --- | --- |
| Dauer (Rechner seit 20:20 Uhr langsamer, siehe unten) | 1158 | 1228 | 1233 | 1214 |
| Werte außerhalb des Bands | 9 | 9 | 7 | 9 |
| Rotation | 10 | 7 | 9 | 4 |
| Likud 2019a, 2022, 2026 (10 % / Mitte) | 18,2 / 27, 10,1 / 24,4, 5,9 / 17 | 10,5 / 26, 6,3 / 24, 2,4 / 18,3 | 17,9 / 25, 12,5 / 24,5, 5,6 / 18 | 17,1 / 29, 15,8 / 26,5, 7 / 19,5 |
| Gantz mit Lapid | 23 | 13 | 24 | 20 |
| Gründungen Regev, Danon | 28, 23 | 27, 31 | 26, 26 | 27, 31 |

Befund. Keiner der beiden Vorschläge senkt die Gründungen von Regev. Der Groll aus der Regierungsbildung ist nicht der Hauptweg. Bei der Spur fiel auf, dass Regev in Lauf 6 im Spiel ohne Test bis August 2019 im Likud bleibt (Groll 31), im Verlaufstest aber im November 2018 mit Groll 60 austritt. Daraus folgt 245.

## 245, die Messung im Verlaufstest veränderte den Lauf (Berichtigung, Problemliste 39), Standard v295 und v296

Der Verlaufstest ist seit 245 gleich dem Spiel ohne Messung. Vorher wich Lauf 6 ab dem 4. Mai 2015 ab. Ursache ist die Rechnung für die Kennzahlen an jeder Wahl (Wahlbeteiligung, Wählerwanderung). Sie rief das Wählermodell auf und ließ dessen Stand der letzten Rechnung (M.R, TEILUNG_F) verändert zurück, wie die gedachten Listen vor 243. Gefunden durch Halbieren der Messungen. Jetzt wird der Stand danach zurückgesetzt (tests/verlauf/lauf.py, Schalter KT_AUS=mess_rein). Lauf 6 ist danach bis August 2019 gleich dem Spiel ohne Test. Alle früheren Messungen sind Läufe eines leicht gestörten Spiels. Als Vergleich untereinander bleiben sie gültig, die absoluten Werte gelten ab v295 neu.

Rechner. Nach dem Neustart der Umgebung um 20:20 Uhr rechnet derselbe Lauf langsamer (Lauf 3 mit dem Stand v291 allein 60,8 s, vorher im Verlaufstest 54,2 s, Ergebnis gleich). v295 lag deshalb bei 1218 s. Umbau für die Laufzeit mit gleichem Ergebnis. Reihenfolge der Läufe aus den Rechenzeiten von v295 (tests/verlauf/dauern.json), Schlüssel im Speicher für den Ärger der Partner mit einem Griff über die Achsen (kern/vt/vtest.py, Schalter KT_AUS=aerger_griff). v296 ist in allen 36 Läufen gleich v295, Dauer 1183 s, feste Tests 12 von 12 grün.

| Größe | v291 (mit Störung) | v296 (Standard, rein) | Ziel |
| --- | --- | --- | --- |
| Dauer | 1158 (alter Rechner) | 1183 | unter 1200 |
| feste Tests | 12 grün | 12 grün | |
| Werte außerhalb des Bands | 9 | 11 | |
| Block der Startwahl, Wahlen 2015 bis 2026 | ok, ok | ok, ok | fest |
| Rotation | 10 ok | 2 NEIN | fest |
| Mittepartei über 30 | 0 NEIN | 1 NEIN | fest |
| Likud 2019a (10 % / Mitte) | 18,2 / 27 | 22 / 27 | 35 |
| Likud 2021 | 12,6 / 24 | 19,5 / 26,5 | 30 |
| Likud 2022 | 10,1 / 24,4 | 13 / 26,5 | 32 |
| Likud 2026 | 5,9 / 17 | 6,3 / 21,7 | 27 |
| Likud in den Umfragen 2016 bis 2018 (echt 25,7) | 27,7 | 28,1 | |
| Gantz da (mit Lapid) | 36 (23) | 36 (23) | |
| Liste von Gantz an der ersten Wahl ab 2019 | 18,2 | 18,7 | 26,1 |
| Wahlen in 36 Läufen | 162 | 149 | |
| neue Parteien (Regev, Danon) | 315 (28, 23) | 335 (32, 26) | |

Der Likud steht im reinen Spiel an den Wahlen besser (10 % 2019a 22 statt 18,2, 2021 19,5 statt 12,6), dafür neu außerhalb des Bands der rechte Block 2015 und die Ultraorthodoxen 2022. Rotation fällt auf 2 (Streuung, Eintrag 37).

## Vorschlag ES auf dem reinen Standard (v297 b, v298 a, je gegen v296)

| Größe | v296 Standard | v297 b (platz_fortf) | v298 a (minister_rest) |
| --- | --- | --- | --- |
| Dauer | 1183 | 1140 | 1089 |
| Werte außerhalb des Bands | 11 | 9 | 13 |
| Rotation | 2 NEIN | 4 ok | 3 NEIN |
| Mittepartei über 30 | 1 NEIN | 2 NEIN | 1 NEIN |
| Wahlen 2015 bis 2026 | ok | ok | ok |
| Likud 2019a, 2021, 2022, 2026 (10 % / Mitte) | 22 / 27, 19,5 / 26,5, 13 / 26,5, 6,3 / 21,7 | 23 / 27,5, 17,5 / 24,5, 12,4 / 24, 3,8 / 24 | 19 / 26, 13,1 / 25, 8,7 / 23, 8,2 / 18,1 |
| Gantz mit Lapid | 23 | 23 | 25 |
| Liste von Gantz an der ersten Wahl ab 2019 | 18,7 | 19,7 | 20,2 |
| Gründungen Regev, Danon | 32, 26 | 24, 29 | 26, 30 |
| neue Parteien | 335 | 289 | 317 |

Befund. b senkt die Gründungen von Regev (32 auf 24) und die Zahl der neuen Parteien (335 auf 289), 2 Werte weniger außerhalb des Bands, Rotation wieder ok. Danon gründet etwas öfter (26 auf 29), sein Weg ist EJ (Schwelle 60). a ist schlechter (13 außerhalb). Vorschlag b in den Standard, wenn Pascal zustimmt. Es ist eine Klarstellung des Docs (die Plätze sind die Ressorts der Partei, wer sein Ressort behält, sitzt schon auf einem), aber nicht eindeutig genug, um es ohne Frage als Berichtigung einzubauen. a nicht.

## EJ auf dem reinen Standard und zusammen mit ES b (v299, v300, gegen v296)

| Größe | v296 | v297 ES b | v299 Schwelle 60 | v300 Schwelle 60 und ES b |
| --- | --- | --- | --- | --- |
| Dauer | 1183 | 1140 | 1092 | 1095 |
| Werte außerhalb des Bands | 11 | 9 | 10 | 10 |
| Rotation | 2 NEIN | 4 ok | 11 ok | 10 ok |
| Regierung ohne Likud | 9 ok | 7 ok | 6 ok | 2 NEIN |
| Mittepartei über 30 | 1 NEIN | 2 NEIN | 1 NEIN | 1 NEIN |
| Likud 2019a, 2021, 2022, 2026 (10 % / Mitte) | 22 / 27, 19,5 / 26,5, 13 / 26,5, 6,3 / 21,7 | 23 / 27,5, 17,5 / 24,5, 12,4 / 24, 3,8 / 24 | 21 / 28, 19,5 / 25, 14,5 / 27, 8,4 / 21 | 22 / 29, 19,5 / 27,5, 16 / 27, 6,2 / 19,2 |
| Likud in den Umfragen 2016 bis 2018 (echt 25,7) | 28,1 | 27,8 | 27,1 | 27,5 |
| Gantz mit Lapid | 23 | 23 | 24 | 20 |
| Gründungen Regev, Danon | 32, 26 | 24, 29 | 22, 0 | 21, 0 |
| neue Parteien | 335 | 289 | 247 | 248 |

Befund. Auf dem reinen Stand ist die Schwelle 60 eine Verbesserung (anders als v288 auf dem gestörten Stand). Danon gründet nie, Regev seltener (22), 88 neue Parteien weniger, Rotation ok, alle anderen Prüfungen wie v296. Zusammen mit ES b steht der Likud im Mittel am besten (2019a 29, 2021 27,5), aber die Regierung ohne Likud kommt nur noch in 2 Läufen vor, die Prüfung wird NEIN. Vorschlag EJ (60) in den Standard, wenn Pascal zustimmt, ES b einzeln wie oben. Beide zusammen nicht, solange die Prüfung der Regierung ohne Likud daran scheitert.

## Fragen an Pascal

| Nr | Worum es im Spiel geht | Gemessen | Vorschlag |
| --- | --- | --- | --- |
| EJ (239 d, Prüfung Zeile 3) | Ab welcher Bekanntheit ein Parteiloser überhaupt gründen darf. Mit der Abwägung nach dem Doc gründet Danon bei 40 weiter (Spitze und Neigung des Egoisten gegen kein Angebot), bei 60 nie | v269, v270, v288 (gestörter Stand, 12 statt 7 außerhalb), auf dem reinen Stand v299 10 statt 11 außerhalb, Danon 0, Regev 22, Rotation ok | 60 wie im Doc. Zusammen mit ES b (v300) scheitert die Prüfung Regierung ohne Likud (2), deshalb nur eins von beiden oder beide mit neuer Messung |
| Prüfung Zeile 4 | Chance auf den Entschluss im Jahr steigt mit dem Wert der eigenen Partei. Seit 239 gemessen am Abstand zum Gegenwert (bestes Angebot, jetzige Partei) statt zu 20 | in v272 und v287 | so lassen, es ist dieselbe Abwägung |
| EM | Levy-Abekasis und Shelah gründeten echt als Abgeordnete, Ya'alon nach dem Austritt. Im Spiel sind alle drei Überzeugte, die nur gründen, wenn ihre Kernachse sonst niemand vertritt. Dazu ist die Bekanntheit von Levy zu niedrig (55, ihre Partei ohne Namen lag 2018 bei 5 bis 8 Sitzen) | | Levy 65 (Ü, Wert). Ob Überzeugte auch gründen dürfen, wenn ihr Anliegen (Levy Lebenshaltungskosten, Ya'alon Sicherheit und Anstand) in keiner Partei Platz hat, ist eine Regelfrage |
| EN (169) | Marzel und Gopstein sind in den Daten Überzeugte, im Konzept Volkstribune. Als Überzeugte mäßigen sie sich vor der Wahl nicht, Ausschluss 25 % statt 5 % (echt 2019 ausgeschlossen, Ben-Gvir zugelassen) | | Überzeugte, Doc anpassen |
| EO (43) | Rettung an der Hürde. Sie rettet vor allem Tkuma, das Jüdische Heim und Otzma, der Partei Bennett und Zehut bringt sie nichts | v280, auf dem neuen Standard v290 (6 statt 7 außerhalb, alle Prüfungen des Verlaufs ok, Listen mit Sitzen 9), aber feste Prüfung test_richtung ROT (Meretz ohne Ausgangswert 2,74 %) | bleibt, weil die feste Prüfung sonst rot wird. Frage, ob die Prüfung für Meretz die Rettung voraussetzen darf |
| EP (33) | Bonus für das Amt zwischen den Wahlen. Eine Entscheidung von Pascal ist nicht belegt | v281, 9 statt 12 außerhalb, Rotation 7, Likud in den Umfragen 2016 bis 2018 24 Sitze (mit 0,5 28,1, echt 25,7) | 0,25 gemessen (v289), Umfragen genau echt, aber 378 neue Parteien und Likud ab 2021 aus dem Band. Vorschlag 0,5 bleibt und kommt ins Doc |
| 68 | Erwartete Koalition bei der Wahlentscheidung (Zerlegung oben) | v279 ohne 68, 8 statt 12 außerhalb, Gantz mit Lapid nur noch in 16 statt 24 Läufen | 68 bleibt. Es trägt die Liste von Gantz und Lapid, und mit DT zusammen würde es doppelt zählen, DT bleibt aus |
| EQ (3a) | Tkuma 62 ist entschieden, macht aber die feste Prüfung test_listen_2015 rot (Tkuma in 60 von 300 Fällen ohne das Jüdische Heim). Eine Eichung, die das behebt, gibt es nicht | v282 | Entweder der Wähleranteil von Tkuma (2,65, Schätzung 80 % der Nationalen Union 2009) ist zu hoch, oder die Prüfung muss sagen, warum Tkuma 2015 nicht allein antrat (gemeinsame Fraktion seit 2013). Bis zur Antwort 69 im Standard, 62 mit KT_TKUMA_62=1 |
| ES (Eintrag 36) | Nach der Regierungsbildung ist im Likud übergangen, wer nach Rang einen Platz erwartet, für den die Partei kein Ressort hat (10 Ressorts im Spiel, echt 12 Likud-Minister 2015). a leere Plätze mit Ministern ohne Spiel-Ressort besetzen, b behaltene Ressorts zählen gegen die Erwartung | v292 bis v294 auf dem gestörten Stand ohne Wirkung, auf dem reinen Stand v297 b Regev 24 statt 32, 9 statt 11 außerhalb, Rotation ok, v298 a 13 außerhalb | b in den Standard (Klarstellung, die Erwartung zählt sonst die behaltenen Ressorts doppelt), a nicht |
| ER | Das Ereignis Listen kommunal bleibt bei 16 Wochen, die Entscheidung galt für die Knesset | | kommunal ebenfalls nach der echten Frist, wenn Pascal das will |
