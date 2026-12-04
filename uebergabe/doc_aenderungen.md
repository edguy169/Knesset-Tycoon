# Änderungen am Konzeptdoc (Vorschläge vom Branch fable)

Jeder Eintrag ist ein Suchen und Ersetzen im Konzept v338. Ü heißt belegt oder gemessen, S heißt frei gesetzt.

## 1 Gegenreaktion, verhasste Partei kommt in die Regierung

Abschnitt Wahlbeteiligung und Mobilisierung, Gegenreaktion, Tabelle der Auslöser.

Alter Text

| verhasste Partei kommt in die Regierung | 2 | Raam 2021 für die rechten Milieus, Otzma 2022 für die arabischen Bürger |

Neuer Text

| verhasste Partei kommt neu in die Regierung | 2 | Raam 2021 für die rechten Milieus, Otzma 2022 für die arabischen Bürger. Es zählt nur eine Partei, die in der Regierung davor nicht saß, auch gegenüber der Regierung zum Start 2015. Eine Nachverhandlung oder Neubildung mit denselben Partnern löst nichts aus (Ü) |

Warum. Die Beteiligung 2015 ist unter einer Regierung mit Likud und Jüdischem Heim geeicht. Im Code kam die Empörung trotzdem bei jeder Regierungsbildung und jeder Nachverhandlung neu dazu. Die arabische Beteiligung sprang so gleich nach der Wahl 2015 von 58 auf 68 % und bis Ende 2015 auf 78 % (gemessen mit uebergabe/diag/spur2.py, Startwert 0).

## Ohne Änderung am Doc (der Code wich ab)

| Stelle im Doc | Was der Code falsch machte | Wirkung |
| --- | --- | --- |
| Vom Wähler zur Partei, Teilgruppen in der Spanne („Bei der Wirtschaft, die nicht dazugehört, stehen alle Anteile in der Mitte“) | galt im Code nur für Milieus mit Kernachse. Das säkulare Zentrum hat keine, seine Kompromisslosen standen bei Wirtschaft auf +37, Awoda und Meretz lagen für sie jenseits der Schmerzgrenze, 85 % wählten Yesh Atid | ohne Ausgangswert Zionistische Union 12,0 statt 9,9 %, Yesh Atid 9,5 statt 11,0 %, Fehler Land 65 statt 103 |
