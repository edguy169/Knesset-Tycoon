# Bericht v29 (10. Dezember 2026, Folgeauftrag zu Bericht v28, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v253, Stand 0040580 |
| Entscheidungen | 236 keine Grenze für Parteien, 237 frühere Spitzenleute behalten die Bekanntheit, EF, EG, EH und 227 aus |
| Reihenfolge | 1 236 und 237 einzeln, dann zusammen in den Standard. 2 Stärke von Gantz beim Ereignis Listen (a Position Hosen L'Yisrael, b Zeitpunkt der Gründung und Regel 192, c Liste mit Lapid aus der Stärke). 3 Problemliste (Rotation, Wahlen 2019 bis 2022, Ben Gvir). 4 Dauer und alles zusammen |
| Arbeitsweise | Fragen kommen in den Bericht, gearbeitet wird ohne Halt weiter |
| Nächste Nummer | doc_aenderungen 238, Fragen ab EI |

## Schritt 1, Bau

236. Beide Grenzen sind im Code aus (kern/politiker.py, zu_viele_parteien gibt ohne KT_AN=partei_grenze immer falsch zurück, die Grenze von 2 Gründungen je Legislatur gilt nur noch mit diesem Schalter). Auch der Austritt einzeln statt als Gruppe ab 20 Parteien und die Prüfung beim Streit um die Richtung hängen an derselben Funktion. Doc-Text in doc_aenderungen 236.

237. Wer eines der höchsten Ämter hat oder hatte, ist markiert (Feld spitzenamt, in den Daten 13 Personen, im Spiel jeder, der Ministerpräsident, Präsident, Verteidigung, Finanzen oder Äußeres bekommt, dazu Quereinsteiger aus dem Generalstab). Die Bekanntheit sinkt bei ihnen nicht mehr. Probe Lauf 3, Ende 2018 Gantz 90, Ashkenazi 90, Ya'alon 90, Barak 95, Lapid 95.

Quellenprüfung Generalstabschef. In einer Umfrage von Kanal 2 im November 2015 lag Gantz im Zweikampf mit 44 % vor Netanyahu mit 32 % (Jerusalem Post, 21. November 2015). Im Peace Index Ende 2018 nannten 39 % der jüdischen Israelis Gantz als Wunsch für das Amt des Ministerpräsidenten, nach Netanyahu mit 46 % (IDI). Wer im Zweikampf mit dem amtierenden Ministerpräsidenten vorn liegt, ist fast allen bekannt. 80 ist zu niedrig. Neu 90 als Mindestwert früherer Generalstabschefs zum Start und 85 bis 95 für neue Quereinsteiger aus dem Generalstab (Ü). Zum Vergleich in den Daten Minister 80, Lapid und Lieberman 95.

Messungen laufen (v258 nur 236, v259 nur 237, v260 beide, danach feste Tests).

## Schritt 2, Stärke von Gantz beim Ereignis Listen

### a Position von Hosen L'Yisrael

| Achse | Daten | Quelle | Urteil |
| --- | --- | --- | --- |
| Sicherheit | +30 | Programm von Blau-Weiß 2019 nach Ynet ein Spagat zwischen rechts und links, Wahlwerbung mit den Einsätzen in Gaza, Jordantal und Siedlungsblöcke bleiben | passt, gleich Kulanu |
| Nation | +40 | Gantz im Januar 2019, das Nationalstaatsgesetz sei als Gesetz über den Nationalstaat richtig, die Gleichheit soll in ein eigenes Grundgesetz daneben (Jerusalem Post). Programm Gleichheit als Grundgesetz, nicht Aufhebung (Times of Israel) | passt, zwischen Yesh Atid 35 und Kulanu 50 |
| Religion | −50 | Programm mit eingetragener Partnerschaft auch für gleichgeschlechtliche Paare (Jewish Virtual Library), Yesh Atid −65 | passt (Wert nach 134) |
| Wirtschaft | +10 | keine klare Festlegung | bleibt |
| Freiheit | −30 | Schutz der Gerichte, wie Yesh Atid | passt |

Kein Wert ist nach den Quellen falsch, an der Position ändert sich nichts. Dass der Neuheitsbonus nur im Säkularen Zentrum wirkt, liegt an der Regel der Zielmilieus einer Personenpartei (Lücke 90, ziele_aus_chef). Gantz ist pragmatisch, in Frage kommen Milieus mit Verhältnis ab 0 zum Säkularen Zentrum. Dort liegt er auf den wichtigen Achsen außerhalb der Spannen.

| Milieu | Verhältnis | wichtige Achse außerhalb |
| --- | --- | --- |
| Säkulare Peripherie | 0 | Nation 40, Spanne ab 50 |
| Traditionelle | 0 | Nation 40, Spanne ab 50 |
| Russischsprachige | 0 | keine, aber Sicherheit 30 und Nation 40 genau auf dem Rand (das ist EG, bleibt aus) |
| Drusen | 1 | Religion und Wirtschaft |

Echt wählten die Russischsprachigen im April 2019 zu etwa 15 % Blau-Weiß (Bericht v20, Hanin). Vorschlag dazu als neue Frage EI hinter Schalter (KT_AN=neuheit_breit), der Neuheitsbonus wirkt in jedem Milieu mit eigener Partei, gewählt wird die neue Partei dort nur, wenn sie in der Vorauswahl ist. Messung folgt.

### b Zeitpunkt der Gründung und Regel 192

Regel 192 gilt nach dem Doc ausdrücklich auch für die Gründung durch Parteilose (Text in doc_aenderungen 192, „Abschnitt Gründung durch Parteilose, Abwägung, und Abschnitt Abspaltung“, Vorbild ist Gantz selbst). Ein Widerspruch zwischen Doc und Code besteht nicht. Der Vergleich mit dem echten Ablauf hängt am Zeitpunkt des Ereignisses Listen. Im Spiel liegt es 16 Wochen vor der Wahl (Doc, Ablauf vor jeder Wahl), echt war die Frist für die Listen am 21. Februar 2019, sieben Wochen vor der Wahl.

| | echt | Spiel |
| --- | --- | --- |
| Gründung vor der Wahl | 14,7 Wochen (27. Dezember 2018) | 16 bis 18 Wochen |
| Gründung vor den Listen | 8 Wochen | bis 2 Wochen |
| Umfragen 2 Wochen nach der Gründung | 13 bis 15 Sitze, Yesh Atid 10 bis 14 (Kanal 12 und Kan, Januar 2019) | Stand beim Ereignis Listen |
| nach der ersten Rede (29. Januar 2019) | 19 bis 24 Sitze, Yesh Atid 9 bis 12 | kein Gegenstück |

Gemessen an der Wahl gründet Gantz im Spiel also früher als echt, nicht später. Was im Spiel fehlt, ist die Zeit zwischen Gründung und Entscheidung über die Liste. Echt lag dazwischen der Sprung nach der ersten Rede, und Lapid verhandelte erst danach. Im Spiel entscheidet das Ereignis Listen mit dem Stand zwei Wochen nach der Gründung, das entspricht echt dem Gleichstand mit Yesh Atid im Januar. Früher gründen hilft im Spiel nicht von selbst, der Neuheitsbonus klingt ab der Gründung ab und wächst nicht. Gemessen wird trotzdem wie beauftragt, Messwert KT_GRUEND_SPAET (Wochen vor dem Ereignis Listen, Standard 2, Messung mit 8).

Berichtigung ohne Nummer. In 192 steht „Halbwertszeit drei Monate, 183“, seit dem Nachtrag zu 183 gilt sechs Monate. Eintrag in doc_aenderungen.

## Schritt 1, Messung v258 (nur 236, KT_AUS=spitzen_bek)

| Größe | v253 (Standard) | v258 nur 236 | Ziel |
| --- | --- | --- | --- |
| Dauer | 886 s | 1119 s | unter 1200 |
| Gantz an der ersten Wahl ab 2019 da | 22 von 36 | 29 von 36 | fast alle |
| davon gemeinsame Liste mit Yesh Atid | 8 | 8 | |
| Liste von Gantz an dieser Wahl, Mitte in % | 10,3 | 9,5 | echt Blau-Weiß 26,1 |
| Yesh Atid allein, Mitte in % | 15,1 | 8,3 | |
| Listen mit Sitzen je Wahl ab 2016, Mitte (Spanne) | 11 (8 bis 13) | 11 (8 bis 14) | etwa 10 bis 13 |
| Parteien mit Sitzen je Wahl, Mitte | 17 | 17 | |
| gegründete Parteien im Spiel (36 Läufe) | 71 | 132 | |
| davon nach der zweiten Wahl verschwunden | 20 (28 %) | 30 (23 %) | etwa die Hälfte |
| Abspaltungen | 42 | 68 | |
| davon nach der zweiten Wahl verschwunden | 5 (12 %) | 25 (37 %) | etwa die Hälfte |
| Werte außerhalb des Bands | 10 | 10 | |
| Likud 2019a Mitte | 29 | 27 | 35 |
| Mittepartei über 30 | 3 NEIN | 1 NEIN | fest |
| Rotation | 3 NEIN | 3 NEIN | fest |
| Block der Startwahl | ok | ok, gleich | fest |

Wo Gantz fehlt (7 Läufe). In 3 Läufen gibt es 2019 keine Wahl (vorgezogen 2016, nächste November 2020). In 3 Läufen gründet er, steht aber an der ersten Wahl 2019 auf keiner Liste. In 3 Läufen (15, 24, 35) gründet er gar nicht. Ursache wird nach dem Ende der Messkette nachgerechnet (Lauf 15 einzeln), um die Messung der Dauer nicht zu stören.

Die Zahl der Parteien bleibt ohne Grenze im Rahmen, die Knesset hat je Wahl 8 bis 14 Listen. Es entstehen fast doppelt so viele Gründungen, und weniger davon verschwinden wieder (gegründete 23 %, echt etwa die Hälfte). Die Dauer steigt um ein Viertel, liegt aber unter 1200.

## Schritt 1, Messung v259 (nur 237, KT_AN=partei_grenze)

| Größe | v253 | v259 nur 237 |
| --- | --- | --- |
| Dauer | 886 s | 996 s |
| Gantz an der ersten Wahl ab 2019 da | 22 | 23 |
| davon gemeinsame Liste mit Yesh Atid | 8 | 13 |
| Liste von Gantz, Mitte in % | 10,3 | 16,7 |
| Rotation | 3 NEIN | 7 ok |
| Mittepartei über 30 | 3 NEIN | 1 NEIN |
| Likud 2019a Mitte | 29 | 29 |
| Werte außerhalb des Bands | 10 | 11 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 13) | 11 (8 bis 14) |
| gegründete Parteien, davon nach der zweiten Wahl weg | 71, 20 | 57, 15 |
| Otzma 2026 ohne Sitz | 10 | 13 (Grenze 9) |
| Block der Startwahl | ok | ok |

Mit der höheren Bekanntheit ist Gantz stärker, die Liste mit Yesh Atid entsteht öfter (aus der Stärke, ohne eigene Regel), und die Rotation kommt in 7 Läufen. Leichtere Gründungen von Personenparteien zeigen sich nicht, die Zahl der Gründungen sinkt sogar (57 statt 71, mit der Grenze). Otzma 2026 ohne Sitz 13 ist Streuung zwischen Messungen um die Grenze (v258 9, v253 10), es hängt an Punkt 17 der Problemliste.

## Schritt 1, Messung v260 (236 und 237 zusammen, neuer Standard)

Feste Tests 12 von 12 grün (uebergabe/daten/feste_v260). Dauer 1159 s.

| Größe | v253 | v258 nur 236 | v259 nur 237 | v260 beide | Ziel |
| --- | --- | --- | --- | --- | --- |
| Dauer | 886 | 1119 | 996 | 1159 | unter 1200 |
| Gantz an der ersten Wahl ab 2019 da | 22 | 29 | 23 | 36 | fast alle |
| davon mit Yesh Atid auf einer Liste | 8 | 8 | 13 | 24 | |
| Liste von Gantz, Mitte in % | 10,3 | 9,5 | 16,7 | 16,3 | echt 26,1 |
| Mittepartei über 30 | 3 NEIN | 1 NEIN | 1 NEIN | 0 NEIN | fest |
| Rotation | 3 NEIN | 3 NEIN | 7 ok | 3 NEIN | fest |
| Likud 2019a, 10 % der Läufe und Mitte | 22,5 / 29 | 20 / 27 | 24,5 / 29 | 18 / 27 | echt 35 |
| Likud 2022, 10 % und Mitte | 19,6 / 28 | 13,8 / 23,5 | 16,7 / 27 | 12,4 / 21,5 | echt 32 |
| Likud 2026, 10 % und Mitte | 4,9 / 22,2 | 5,3 / 17,4 | 9,9 / 20 | 4,2 / 14,8 | echt 27 |
| Werte außerhalb des Bands | 10 | 10 | 11 | 15 | |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 13) | 11 (8 bis 14) | 11 (8 bis 14) | 11 (8 bis 15) | etwa 10 bis 13 |
| neue Parteien je Lauf (Gründung und Abspaltung) | 3,1 | 5,6 | 2,7 | 5,5 | echt 2015 bis 2026 etwa 15 |
| gegründete, nach der zweiten Wahl weg | 28 % | 23 % | 26 % | 23 % | etwa die Hälfte |
| Abspaltungen, nach der zweiten Wahl weg | 12 % | 37 % | 20 % | 50 % | etwa die Hälfte |
| Block der Startwahl | ok | ok | ok | ok | fest |

Gegenproben zu Schritt 1. Gantz gründet jetzt in allen Läufen (ok). Die Knesset hat je Wahl 8 bis 15 Listen (ok, eine Wahl mit 15). Es entstehen nicht zu viele Parteien, 5,5 je Lauf sind weniger als echt (Gesher, Hosen L'Yisrael, Neue Rechte, Telem, Demokratisches Israel, Derech Eretz, Neue Hoffnung, Tnufa, die Israelis, Neue Wirtschaftspartei, Yashar, die Reservisten und weitere, etwa 15). Abspaltungen verschwinden zur Hälfte (ok), Gründungen nur zu einem Viertel. Die Startwahl ist unverändert. Gantz behält seine Bekanntheit bis 2019 (Probe Lauf 3, 90). Personenparteien entstehen nicht übermäßig, aber an falscher Stelle, siehe unten.

Befund, der Likud verliert an Personenparteien aus dem Likud. Likud und diese Parteien zusammen bleiben fast gleich (2022 Mitte 27 in v253, 24 in v260), der Likud allein fällt (26 auf 19,5).

| Personenparteien aus dem Likud, 36 Läufe | v253 | v260 |
| --- | --- | --- |
| Partei Regev | 8 | 23 |
| Partei Sa'ar | 9 | 21 |
| Partei Danon | 8 | 18 |
| Partei Netanyahu | 4 | 10 |
| Abspaltungen vom Likud | 6 | 36 |
| Netanyahu verlässt den Likud im Streit um die Richtung | 0 | 7 |

Nachgerechnet in Lauf 0 und 1 (Einzelläufe, Chronik). Danon tritt im Juni 2015 mit Groll 53 aus dem Likud aus, „um zu gründen“, und gründet nach 192 im Juli 2019. Echt blieb er im Likud. In Lauf 0 steht der Likud im Frühjahr 2019 in den Umfragen bei 10 Sitzen, Netanyahu erwartet mit einer eigenen Partei 11,5 und geht (Chef mit unter 20 Sitzen, CHEF_MAX_SITZE, S). Der Abgang des Chefs folgt also aus der Schwäche des Likud, er ist nicht ihre Ursache. Vorher hielt die Grenze von 20 Parteien diese Gründungen auf.

Eichung an den Gründungsbedingungen (Auftrag, Punkt 1). Die Zahl ist nicht zu hoch, die Gründungen treffen aber die falschen Köpfe. Echt gründeten Gantz (90), Barak (95), Ya'alon (85), Levy-Abekasis (55), Huldai (65), Shelah (35), echt nicht Danon (55), Regev (70), Barkat (65), Hotovely (55). An der Bekanntheit allein lässt sich das nicht trennen, Levy-Abekasis und Danon stehen beide bei 55. Gemessen wird trotzdem die alte Schwelle 60 (GRUEND_BEK, S, Entscheidung offen seit 5. Dezember), Messwert KT_GRUEND_BEK, v263.

Neue Frage EJ (Folge von 236). Personenparteien aus dem Likud ziehen den Likud 2022 und 2026 aus dem Band. Vorschlag, wie zuvor nur messen (v263), danach je nach Ergebnis Eichung an der Schwelle oder an der Neigung zur Gründung je Typ (NEIGUNG, S).

## Schritt 3, Problemliste (Rotation, Wahlen 2019 bis 2022, Ben Gvir), Stand v260

### Rotation und Wahlen 2019 bis 2022

Nachgerechnet in Lauf 5 (Einzellauf mit Chronik). An der Wahl im November 2019 hat der Likud 29 Sitze, Kulanu und Yachad 15, die Liste von Bennett mit Tkuma, Jüdischem Heim und Otzma 10, Shas 7, UTJ 6. Das sind 67 Sitze rechts, ohne Yisrael Beiteinu. Gebildet wird beim ersten Versuch eine Regierung Likud, Kulanu, Yachad, Gantz und Yesh Atid (64). Gantz ist dort nötig, verlangt aber keine Rotation, weil der Likud genug andere Wege zur Mehrheit hat. Echt hatte das rechte Lager im April 2019 ohne Yisrael Beiteinu 60 Sitze, weil die Neue Rechte (3,22 %) und Zehut (2,74 %) an der Hürde scheiterten und Kulanu auf 4 Sitze fiel.

| Lage nach der ersten Wahl 2019 (v260, 30 Läufe mit Wahl 2019) | Läufe |
| --- | --- |
| Regierung beim ersten Versuch | 23 |
| Regierung erst nach mehreren Versuchen | 6 |
| keine Regierung bis zur nächsten Wahl | 1 |

Ursache wie in Bericht v26, das Patt fehlt, weil rechts zu viel übrig bleibt. Die Teile davon stehen schon in der Problemliste, Kulanu zu stark (2, an der ersten Wahl 2019 Mitte 6,7 % statt 3,5 %) und Partei Bennett zu stark (24, 7,7 % statt 3,22 %). Ohne Patt keine Rotation, beide Punkte hängen daran. Kein Widerspruch zwischen Doc und Code gefunden, die Rotation wird angeboten, wenn der Partner ohne sie nicht verzichtbar ist (vtest.zugestehen), und das ist er selten.

### Aufstieg von Ben Gvir und Otzma

| Sitze von Otzma (Anteil auf gemeinsamen Listen nach Köpfen) | 2019a | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- |
| v253, Mittel | 0,9 | 1,8 | 2,0 | 3,1 |
| v260, Mittel | 0,7 | 1,1 | 1,7 | 2,4 |
| v260, Läufe mit 4 und mehr | 0 | 1 | 5 | 8 |
| echt | 0 | 1 (Ben Gvir auf der Liste des Religiösen Zionismus) | 6 | 8 bis 9 in Umfragen |

Bis 2021 stimmt das Spiel mit echt überein, der Aufstieg danach fehlt. Echt wuchs Otzma aus zwei Gründen. Erstens vermittelte Netanyahu 2019 und 2021 gemeinsame Listen, damit keine rechten Stimmen an der Hürde verfallen (im Spiel gibt es dafür den Verzicht gegen eine Zusage, in Lauf 1 verzichtet Otzma 2019 gegen eine Zusage des Likud). Zweitens wurde Ben Gvir nach den Unruhen in den gemischten Städten im Mai 2021 und durch seine Auftritte in den Medien landesweit bekannt. Im Spiel bleibt seine Bekanntheit niedrig, in Lauf 1 macht er erst 2025 PR-Aktionen, in Lauf 5 wechselt er 2020 im Groll zum Jüdischen Heim. Die Unruhen im Spiel treffen fast nur arabische Bürger (68 von 72 in 36 Läufen) und wirken nicht auf die Bekanntheit eines Volkstribuns. Frage EK im Abschnitt Fragen.

## Schritt 2, Messung v261 (Frage EI, Neuheitsbonus in jedem Milieu mit eigener Partei, KT_AN=neuheit_breit, gegen v260)

| Größe | v260 | v261 EI | echt |
| --- | --- | --- | --- |
| Gantz beim Ereignis Listen, Mitte in % | (noch nicht erfasst) | 17,9 | Januar 2019 etwa 11 bis 12 |
| Yesh Atid beim Ereignis Listen, Mitte in % | | 5,7 | etwa 9 bis 11 |
| Gantz vor Yesh Atid beim Ereignis Listen | | 31 von 31 | ja |
| Liste mit Yesh Atid | 24 | 3 | ja |
| Liste von Gantz an der ersten Wahl ab 2019, Mitte in % | 16,3 | 19,6 | 26,1 (mit Yesh Atid) |
| Mittepartei über 30 | 0 NEIN | 16 ok | fest |
| Rotation | 3 NEIN | 8 ok | fest |
| Kulanu, Mitte in % | 6,7 | 4,6 | 3,5 |
| Partei Bennett, Mitte in % | 7,7 | 6,7 | 3,22 |
| Likud 2019a, 10 % und Mitte | 18 / 27 | 17,5 / 22,4 | 35 |
| Likud 2022, 10 % und Mitte | 12,4 / 21,5 | 0 / 15,5 | 32 |
| Regierung ohne Likud | 8 | 19 | echt 1 von 6 Regierungen |
| Werte außerhalb des Bands | 15 | 14 | |
| Dauer | 1159 | 1412, mit Fremdlast (Einzelläufe nebenher), nicht gültig | |

EI macht Gantz stark genug für die Mittepartei und die Rotation, trifft aber jede neue Partei. Yesh Atid bricht auf 5,7 % ein, sodass die Liste mit Lapid kaum noch entsteht, und der Likud verliert an die Personenparteien aus dem Likud noch mehr. In dieser Form kein Vorschlag für den Standard. Bleibt aus. Die Richtung stimmt, Gantz braucht Wähler außerhalb des Säkularen Zentrums, aber nicht auf Kosten des Likud über die Abspaltungen.

## Schritt 2b, Messung v262 (Gründung bis 8 Wochen vor dem Ereignis Listen, KT_GRUEND_SPAET=8, gegen v260)

| Größe | v260 | v262 | echt |
| --- | --- | --- | --- |
| Gantz beim Ereignis Listen, Mitte in % | | 11,4 | etwa 11 bis 12 |
| Yesh Atid beim Ereignis Listen, Mitte in % | | 5,5 | etwa 9 bis 11 |
| Gantz vor Yesh Atid beim Ereignis Listen | | 31 von 31 | ja |
| Liste mit Yesh Atid | 24 | 27 | ja |
| Liste von Gantz, Mitte in % | 16,3 | 17,8 | 26,1 |
| Mittepartei über 30 | 0 NEIN | 1 NEIN | fest |
| Rotation | 3 NEIN | 2 NEIN | fest |
| Likud 2019a, 10 % und Mitte | 18 / 27 | 18 / 27 | 35 |
| Likud 2022, 10 % und Mitte | 12,4 / 21,5 | 12,3 / 23 | 32 |
| Likud 2026, 10 % und Mitte | 4,2 / 14,8 | 1,8 / 16,9 | 27 |
| Werte außerhalb des Bands | 15 | 9 | |
| Dauer | 1159 | 1122 | unter 1200 |

Früher gründen schadet Gantz nicht, die Liste mit Lapid kommt etwas öfter, und es fallen weniger Werte aus dem Band (Likud 2021 und 2022, Haredim 2019, Wahlen 2015 bis 2026). Die festen Prüfungen zu Gantz (Mittepartei, Rotation) ändern sich nicht. Ein Teil der 6 Werte kann Streuung sein. Echt lagen alle drei Vorbilder von 192 etwa 8 Wochen vor der Frist für die Listen (Gantz 27. Dezember 2018 und Bennett 29. Dezember 2018 vor dem 21. Februar 2019, Sa'ar 8. Dezember 2020 vor dem 4. Februar 2021), aber 14 bis 15 Wochen vor der Wahl. Das Ereignis Listen liegt im Spiel 16 Wochen vor der Wahl, also früher als die echte Frist. Ob sich der Wert am Abstand zu den Listen oder am Abstand zur Wahl messen soll, ist Frage EL. Kein Widerspruch zwischen Doc und Code, deshalb nicht im Standard.

Auffällig in v261 und v262, Yesh Atid steht beim Ereignis Listen nur bei 5,5 %, an der Wahl allein aber bei 15 bis 18 %. Der Wert beim Ereignis kommt aus der eigenen Umfrage der Parteien (partei_anteile mit Messfehler). Wird nachgerechnet.

## Schritt 1, Eichung an den Gründungsbedingungen, Messung v263 (Schwelle der Bekanntheit 60, KT_GRUEND_BEK=60, gegen v260)

| Größe | v260 | v263 Schwelle 60 |
| --- | --- | --- |
| Läufe | 36 | 35 (Lauf 9 brach ab, Division durch 0 in block3.summe, berichtigt, siehe doc_aenderungen) |
| Likud 2019a, 10 % und Mitte | 18 / 27 | 23 / 28 |
| Likud 2020, 10 % und Mitte | 14,8 / 22 | 20 / 24 |
| Likud 2022, 10 % und Mitte | 12,4 / 21,5 | 13,6 / 23,1 |
| Likud 2026, 10 % und Mitte | 4,2 / 14,8 | 4,9 / 16,1 |
| Werte außerhalb des Bands | 15 | 11 |
| Gantz an der ersten Wahl ab 2019 da | 36 | 32 von 35 |
| davon mit Yesh Atid | 24 | 16 |
| Mittepartei über 30, Rotation | 0 NEIN, 3 NEIN | 1 NEIN, 3 NEIN |
| Partei Danon, Regev, Sa'ar, Netanyahu (Gründungen in allen Läufen) | 18, 23, 21, 10 | 0, 16, 25, 7 |
| neue Parteien je Lauf | 5,5 | 5,3 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 15) | 11 (8 bis 14) |
| Dauer | 1159 | 1116 |

Die Schwelle 60 ist der Wert im Doc (Abschnitt Gründung durch Parteilose, Zeile Bedingung). 40 kam mit Änderung 39 als Vorschlag, die Entscheidung ist seit dem 5. Dezember offen. Mit 60 fällt Danon (55) weg, der Likud steht an den Wahlen 2019 und 2020 im Band, später nicht. Regev (70), Sa'ar (75) und Netanyahu bleiben, ihre Gründungen hängen nicht an der Schwelle. Echt hätte die Schwelle 60 auch Levy-Abekasis (55, Gesher 2018) und Shelah (35, Tnufa 2020) ausgeschlossen, beide scheiterten an der Hürde oder kamen nur über eine Liste hinein. Frage EJ.

Nächste Messung v264, beide Werte zusammen (Gründung bis 8 Wochen vor dem Ereignis Listen und Schwelle 60).

## Messung v264 (Gründung bis 8 Wochen vor den Listen und Schwelle 60 zusammen, gegen v260)

| Größe | v260 | v262 nur 8 Wochen | v263 nur Schwelle 60 | v264 beide |
| --- | --- | --- | --- | --- |
| Werte außerhalb des Bands | 15 | 9 | 11 | 10 |
| Likud 2019a, 10 % und Mitte | 18 / 27 | 18 / 27 | 23 / 28 | 23 / 29 |
| Likud 2022, 10 % und Mitte | 12,4 / 21,5 | 12,3 / 23 | 13,6 / 23,1 | 14,5 / 24,5 |
| Likud 2026, 10 % und Mitte | 4,2 / 14,8 | 1,8 / 16,9 | 4,9 / 16,1 | 0 / 14,5 |
| Gantz an der ersten Wahl ab 2019 da | 36 | 36 | 32 von 35 | 32 |
| davon mit Yesh Atid | 24 | 27 | 16 | 23 |
| Liste von Gantz, Mitte in % | 16,3 | 17,8 | 15,5 | 17,5 |
| Rotation | 3 NEIN | 2 NEIN | 3 NEIN | 6 ok |
| Mittepartei über 30 | 0 NEIN | 1 NEIN | 1 NEIN | 0 NEIN |
| Wahlen 2015 bis 2026 | ok | ok | ok | NEIN |
| Dauer | 1159 | 1122 | 1116 | 1084 |

Wo Gantz mit der Schwelle 60 fehlt (v264, 4 Läufe), gründet er erst 2022 oder 2023. Nachgerechnet in Lauf 1 (Einzellauf mit Ausgabe, Schalter KT_DBG_GRUEND). In der Woche vom 20. Mai 2019, eine Woche bevor sein Fenster aufgeht (8,1 Wochen vor dem Ereignis Listen), wirbt ihn die Partei Barak an. Mit weniger Gründungen ist die Partei Barak größer und ihr Angebot besser als die eigene Partei, die er erst später gründen dürfte. Echt warben Arbeitspartei und Yesh Atid um Gantz, er gründete trotzdem selbst.

## Schritt 3, Messung v265 (Frage EK, Bühne für Volkstribune der harten Linie, KT_AN=tribun_buehne, gegen v260)

| Sitze von Otzma, Mittel (Läufe mit 4 und mehr) | 2019a | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- |
| v260 | 0,7 (0) | 1,1 (1) | 1,7 (5) | 2,4 (8) |
| v265 EK | 0,8 (0) | 1,0 (2) | 1,6 (4) | 2,2 (6) |
| echt | 0 | 1 | 6 | 8 bis 9 |

Ohne Wirkung, die Unterschiede liegen in der Streuung. Werte außerhalb des Bands 13, Rotation 2, Mittepartei 1, Startwahl gleich. Die Dauer (1469 s) ist nicht gültig, nebenher liefen Einzelläufe. Die Bekanntheit von Ben Gvir ist also nicht der Engpass. Wahrscheinlicher ist es die Lage von Otzma auf den Achsen (Religion 80, außerhalb der Spanne der Traditionellen, −10 bis 40), echt holte Ben Gvir 2022 viele Stimmen bei jungen Traditionellen. EK bleibt aus, Punkt 17 offen.

Quellen zu den Wählern von Otzma 2022. Nach dem Israel Democracy Institute wuchs die Liste Religiöser Zionismus mit Otzma über ihren religiösen Kern hinaus, bei den Nationalreligiösen von 30 % (2021) auf 45 % (2022), dazu mehr Stimmen von Traditionellen und Säkularen (Jerusalem Post). Tamar Hermann (IDI) beschreibt die Wähler als meist junge Männer, überwiegend nicht aschkenasisch, aus der sozialen Peripherie (Jewish Insider, Oktober 2022). Dazu kamen junge Ultraorthodoxe (AP, Oktober 2022). Im Spiel ist Otzma nur Partei der Nationalreligiösen, Ben Gvir liegt mit Religion 60, Otzma mit 80 außerhalb der Spanne der Traditionellen (−10 bis 40) und der Säkularen Peripherie. Frage EK neu gefasst, ob Otzma unter Ben Gvir die Traditionellen als Zielmilieu aufnehmen kann (Programmwechsel über den Druck der Mitglieder steht im Doc, verlangt aber, dass das Milieu schon Mitglieder stellt). Kein Bau ohne Entscheidung, die Lage auf den Achsen ist Teil der Startdaten.

## Schritt 4, Standard ohne Fremdlast, v266 (236 und 237, Stand vor 238)

Dauer 1146 s ohne Fremdlast, Ergebnisse gleich wie v260 (15 außerhalb des Bands, Startwahl gleich, Rotation 3, Mittepartei 0). Feste Tests 12 von 12 grün (uebergabe/daten/feste_v266). Die Läufe sind wiederholbar, die Messungen v261 und v265 mit Fremdlast gelten in den Werten, nur ihre Dauer nicht.

## Schritt 4, neuer Standard v267 (236, 237 und 238)

Feste Tests 12 von 12 grün (uebergabe/daten/feste_v267). Dauer 1179 s ohne Fremdlast, unter 1200, aber knapp.

| Größe | v253 (Ausgang) | v266 (236, 237) | v267 (dazu 238) | Ziel |
| --- | --- | --- | --- | --- |
| Werte außerhalb des Bands | 10 | 15 | 10 | |
| Gantz an der ersten Wahl ab 2019 da | 22 | 36 | 36 | fast alle |
| davon mit Yesh Atid | 8 | 24 | 24 | |
| Liste von Gantz, Mitte in % | 10,3 | 16,3 | 17,1 | 26,1 |
| Rotation | 3 NEIN | 3 NEIN | 4 ok | fest |
| Mittepartei über 30 | 3 NEIN | 0 NEIN | 0 NEIN | fest |
| Wahlen 2015 bis 2026 | ok | ok | ok | fest |
| Likud 2019a, 10 % und Mitte | 22,5 / 29 | 18 / 27 | 20,5 / 27,5 | 35 |
| Likud 2022, 10 % und Mitte | 19,6 / 28 | 12,4 / 21,5 | 9 / 19,8 | 32 |
| Likud 2026, 10 % und Mitte | 4,9 / 22,2 | 4,2 / 14,8 | 0 / 15,5 | 27 |
| Listen mit Sitzen je Wahl, Mitte (Spanne) | 11 (8 bis 13) | 11 (8 bis 15) | 11 (9 bis 13) | etwa 10 bis 13 |
| Block der Startwahl | ok | ok | ok | fest |
| Dauer | 886 | 1146 | 1179 | unter 1200 |

238 bringt die Werte außerhalb des Bands von 15 auf 10 zurück, die Rotation in den Bereich, die Knesset bleibt bei 9 bis 13 Listen. Offen bleibt der Likud ab 2020 (Punkt 29, Frage EJ).

## Messung v268 (Gründung bis 8 Wochen vor den Listen und Schwelle 60, mit 238, gegen v267)

| Größe | v267 Standard | v268 |
| --- | --- | --- |
| Werte außerhalb des Bands | 10 | 11 |
| Likud 2019a, 10 % und Mitte | 20,5 / 27,5 | 22,2 / 29 |
| Likud 2020, 10 % und Mitte | 15,7 / 21,5 | 20 / 23,5 |
| Likud 2022, 10 % und Mitte | 9 / 19,8 | 14,3 / 25 |
| Likud 2026, 10 % und Mitte | 0 / 15,5 | 2,1 / 17 |
| Gantz da, davon mit Yesh Atid | 36, 24 | 36, 24 |
| Liste von Gantz, Mitte in % | 17,1 | 16,6 |
| Rotation | 4 ok | 2 NEIN |
| Mittepartei über 30 | 0 NEIN | 0 NEIN |
| Dauer | 1179 | 1038 |

Mit 238 verliert Gantz durch die Schwelle 60 keine Läufe mehr (36 von 36). Der Likud steht 2020 bis 2022 deutlich besser, 2026 bleibt er zu schwach. Die Rotation fällt dafür unter die Grenze. Beide Werte brauchen eine Entscheidung (EJ, EL), deshalb nicht im Standard.

## Fragen an Pascal

| Nr | Worum es im Spiel geht | Gemessen | Vorschlag |
| --- | --- | --- | --- |
| EI | Der Neuheitsbonus einer neuen Partei wirkt nur in ihren Zielmilieus. Bei Gantz ist das nur das Säkulare Zentrum, echt wählten ihn auch Russischsprachige und Traditionelle | v261, Mittepartei über 30 in 16 Läufen und Rotation 8, aber Yesh Atid fällt auf 5,7 %, die Liste mit Lapid entsteht kaum noch, der Likud verliert an alle neuen Parteien | nein, bleibt aus (KT_AN=neuheit_breit) |
| EJ | Ab welcher Bekanntheit ein Parteiloser gründen darf. Im Doc steht 60, seit Änderung 39 läuft 40 als offener Vorschlag. Mit 40 gründen Likud-Leute wie Danon (55) eigene Parteien und ziehen den Likud nach unten | v263 und v268, mit 60 Likud 2022 Mitte 25 statt 19,8, Danon gründet nicht mehr, Gantz unverändert da | ja zu 60 (Doc-Wert), zusammen mit EL messen ist geschehen (v268). Nachteil, echt gründeten auch Levy-Abekasis (55) und Shelah (35) |
| EL | Wie lange vor dem Ereignis Listen ein Gründer mit Neuheitsbonus losgehen darf (192, jetzt 2 Wochen). Echt gründeten Gantz, Bennett und Sa'ar etwa 8 Wochen vor der Frist für die Listen, aber 15 Wochen vor der Wahl, das Ereignis Listen liegt im Spiel schon 16 Wochen vor der Wahl | v262, 9 statt 15 Werte außerhalb des Bands, Liste mit Lapid etwas öfter, feste Prüfungen unverändert | offen. Nach dem Abstand zur Wahl passt 2, nach dem Abstand zu den Listen 8. Vorschlag 8 zusammen mit EJ (v268), wenn der Likud wichtiger ist als die Rotation |
| EK | Aufstieg von Ben Gvir. Echt wuchs Otzma 2022 vor allem bei jungen Traditionellen und in der Peripherie. Im Spiel ist Otzma nur Partei der Nationalreligiösen, die Lage auf den Achsen (Religion 80) liegt außerhalb der Spanne der Traditionellen | v265, mehr Bekanntheit in unruhigen Zeiten bringt nichts (aus) | Frage, ob Otzma unter einem Chef wie Ben Gvir die Traditionellen als Zielmilieu aufnehmen darf, obwohl seine Religion außerhalb ihrer Spanne liegt. Ohne Entscheidung kein Bau |

## Stand der Gegenproben

| Gegenprobe | Stand v267 | |
| --- | --- | --- |
| Gantz gründet in fast allen Läufen | 36 von 36 | ok |
| Parteien in der Knesset je Wahl etwa 10 bis 13 | Mitte 11, Spanne 9 bis 13 | ok |
| Lebensdauer neuer Parteien, etwa die Hälfte weg nach 1 bis 2 Legislaturen | Abspaltungen 50 %, Gründungen 23 % | teils |
| Startwahl unverändert | Block gleich, feste Tests grün | ok |
| Gantz behält die Bekanntheit bis 2019 | 90 | ok |
| Personenparteien nicht übermäßig | 5,5 neue Parteien je Lauf, echt etwa 15 in elf Jahren, aber zu viele aus dem Likud | teils, EJ |
| Gantz kurz nach der Gründung klar vor Yesh Atid | beim Ereignis Listen in allen Läufen | ok |
| Blau-Weiß im April 2019 etwa 35 Sitze | Liste von Gantz 17,1 % (etwa 21) | nein |
| Mittepartei über 30 (fest) | 0 | nein |
| Arbeitspartei April 2019 etwa 4,4 % | 9,1 % | nein |
| Neue Rechte unter oder nahe der Hürde | Partei Bennett 7,1 % | nein |
| Kulanu etwa 4 Sitze | 6,5 % (etwa 8) | nein |
| Block rechts ohne Kulanu etwa 56 | Mitte 54 | ok |
| Likud 2019 bis 2026 im Band | 2019a 27,5, 2022 19,8, 2026 15,5 | nein, EJ |
| Dauer unter 1200 | 1179 | ok, knapp |

Die Schwäche der Mitte an der Wahl 2019 hängt weiter an der Arbeitspartei, Kulanu und der Partei Bennett, die alle zu stark bleiben (Problemliste 2, 24). Die Arbeitspartei hält 2019 bei den Traditionellen 11 % und in der Säkularen Peripherie 13 % (v262), echt ging sie landesweit auf 4,4 %.

## Für den Nachfolger, Stand am Ende der Runde

| Was | Stand |
| --- | --- |
| Standard | v267, 236, 237 und 238, feste Tests grün, Dauer 1179 s |
| Schalter aus | EI (neuheit_breit), EK (tribun_buehne), Messwerte KT_GRUEND_SPAET, KT_GRUEND_BEK, KT_PARTEIEN_MAX mit KT_AN=partei_grenze |
| Ausgaben | KT_DBG_GRUEND=Name (Gründung und Anwerbung), KT_CHRONIK=1 (Chronik im Einzellauf, VERLAUF_ORDNER) |
| Neue Skripte | uebergabe/diag/listen_je_wahl.py |
| Dauer | knapp unter 1200. Teuer sind die Listenwerte (block3.summe, Wählermodell je Liste) und die Prüfung der Bündnisse (buendnis.pruefen), beide wachsen mit der Zahl der Parteien |
| Nächste Nummer | doc_aenderungen 239, Fragen ab EM |
