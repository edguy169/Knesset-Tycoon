Nachtrag 2 zu Folgeauftrag Opus zu v45 v1 (Knesset-Tycoon, Branch fable, 16. Dezember 2026)

Gilt zusätzlich zum Folgeauftrag zu v45 und zu Nachtrag 1. Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis alles erledigt ist.

ENTSCHEIDUNG PASCAL (16. Dezember 2026). 147 ENTFÄLLT

Die Chance auf das Amt richtet sich nur nach den Sitzen im eigenen Lager (Sitze hoch 3 durch die Summe im Lager, 176). Knappheit (342) und Lager bei großer Koalition (345) bleiben. Die Eignung des Spitzenkandidaten fällt aus der Chance heraus.

Begründung von Pascal. Das Ansehen wirkt schon in der Wahlentscheidung (Wert des Kandidaten, Gewicht eta). Wer so ungeeignet gilt, dass er deshalb nicht gewählt wird, verliert dort die Sitze. Für alle anderen bestimmt allein die Chance, wer das Amt bekommt. 147 verteilt den Bonus im Lager nach dem Ansehen um, das ist ein zweiter Kanal für dasselbe Ansehen und keine bloße Verteilung. Der Zweck von 147 (Gantz 2019, neue Partei mit angesehenem Gründer bleibt klein) ist inzwischen über den Neuheitsbonus (183) gelöst, und schon der Eintrag 147 stellte fest, dass Gantz vor allem die Bindung fehlte.

Erwartung. Die Chance des Likud im eigenen Lager steigt von 0,44 bis 0,59 auf über 0,9 (Sitze 25 gegen 9, 6, 6). Damit wird geprüft, ob der Absturz des Likud an der Flachheit des Sogs liegt.

1. MESSUNG ZUERST (vor dem Umbau, ohne neuen Code)

a) In die laufende Schlange direkt nach dem Lauf, der gerade rechnet. KT_AUS=amt_ansehen,amt_partner, sonst Standard, 72 Läufe.
b) Dasselbe zusammen mit 350 (Sog nach Unmut), falls 350 bis dahin noch Vorschlag ist.
c) Der Lauf zu 348 (Verfahren polarisieren) setzt bei der Eignung in der Chance an. Er rückt ans Ende der Schlange und läuft nur noch, wenn a) den Absturz nicht löst. Die Läufe β=2 laufen wie geplant weiter, im Bericht neben a) stellen.

Prüfpunkte, jeweils gegen Standard v46 (v570/v571) und gegen echt.

| Punkt | echt |
| --- | --- |
| Likud 2019a, 2019b, 2020, 2021, 2022 | 35, 32, 36, 30, 32 |
| Läufe mit Likud mindestens einmal unter 12 Sitzen (davon mit Netanyahu als Chef) | keiner |
| zwei größte Listen zusammen 2019 bis 2022 | 65 bis 70 |
| Blau-Weiß 2019a, 2019b, 2020 | 35, 33, 33 |
| Startwahl 2015 Likud und Kulanu in Prozent | 23,76 und 7,61 |
| Startwahl Block, jede Liste auf einen Sitz | 60 bis 62, 72 von 72 |
| Band 2019 bis 2026 | |

Außerdem angeben, wohin die Stimmen des Likud in a) gehen und woher sie kommen (nach Milieu, vor allem die Traditionellen), im Vergleich zu Standard.

2. UMBAU (wenn a) beim Likud hilft und Startwahl, Gantz 2019 und Kulanu 2015 nicht schlechter werden)

a) 147 aus dem Code nehmen, nicht nur den Schalter umstellen. Betroffen sind kern/waehler.py (Eignungsanteil in amt_setzen, AMT_PARTNER), kern/koalition.py amt_partner, kern/wahlkampf.py und kern/spiel.py (Aufrufe). Was nur 147 dient, fällt weg. Die Eignung als Rechenwert darf bleiben, wenn sie anderswo noch gebraucht wird (Anzeige, Herleitung 344), das im Bericht angeben.
b) Neuer Eintrag in uebergabe/doc_aenderungen.md mit der nächsten freien Nummer (351, falls nicht schon vergeben). Inhalt. 147 wird zurückgenommen, Text im Abschnitt Wählermodell, Wahl des Regierungschefs, ohne „zur Hälfte nach der Eignung des Spitzenkandidaten im Lager (147)“. Begründung wie oben. 344 behält die Startwerte des Ansehens, nur die Herleitung im Doc wird angepasst (die Rückrechnung über die Eignungsformel bleibt als Herleitung der Startwerte stehen, aber ohne Bezug auf die Chance).
c) Hilft a) nicht oder verschlechtert es Startwahl, Gantz oder Kulanu, nichts umbauen, Ergebnis mit Zahlen in den Bericht und als Frage FBU an Pascal.

3. TESTS

Feste Tests nie lockern. Hängt ein fester Test an Werten aus 147, nicht anpassen, sondern im Bericht melden. Nur die betroffenen Testdateien laufen lassen, ein Gesamtlauf der festen Tests am Ende reicht (der steht ohnehin am Ende der Schlange).

4. BERICHT

Alles in Bericht v46, eigener Abschnitt „147 entfällt“ mit der Tabelle aus 1, Gegenüberstellung zu β=2 und gegebenenfalls 348. Nach jedem Schritt committen und pushen auf fable.
