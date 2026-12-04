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

## 2 Neuwahlanreiz, Wissen

Abschnitt Neuwahlanreiz, Tabelle, Zeile Wissen.

Alter Text

| Wissen | jede Partei rechnet mit dem Mittel ihrer letzten drei Umfragen seit der Wahl, eigene vor öffentlichen, mit Messfehler und vielleicht veraltet. Gibt es noch keine drei, rechnet sie mit ihren jetzigen Sitzen und wartet so von selbst (Entscheidung vom 3. Dezember 2026) |

Neuer Text

| Wissen | jede Partei rechnet mit ihren jetzigen Sitzen plus der Veränderung der Umfragen seit der Wahl. Die Veränderung ist das Mittel ihrer letzten drei Umfragen (eigene vor öffentlichen, mit Messfehler und vielleicht veraltet) minus das Mittel der ersten drei öffentlichen Umfragen nach der Wahl. Zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl, am Wahltag stärken die Wähler die Bewerber um das Amt des Regierungschefs. Die große Partei steht deshalb in jeder Umfrage unter ihren Sitzen und die kleinen darüber, ohne dass sich etwas bewegt hat. Gibt es noch keine sechs Umfragen seit der Wahl, rechnet sie mit ihren jetzigen Sitzen und wartet so von selbst. Eine Fraktion, die es bei den ersten Umfragen noch nicht gab, rechnet mit der Umfrage selbst. Die Chance zu regieren rechnet genauso (Lager des Ministerpräsidenten in erwarteten Sitzen) (Ü) |

Dazu im selben Abschnitt, Zeile Gewinn durch die Neuwahl. Suchen „Sitze nach der eigenen letzten Umfrage minus jetzige Sitze“, ersetzen durch „erwartete Sitze (siehe Wissen) minus jetzige Sitze“.

Warum. Nach der Wahl 2015 stand der Likud in den Umfragen sofort 6 bis 10 Sitze unter seinem Ergebnis und Kulanu 3 bis 7 darüber, nur weil der Bonus für das Amt außerhalb des Wahlkampfs fehlt. Kulanu wollte deshalb fast immer Neuwahlen (in 10 von 18 Läufen brachte Kulanu vor 2019 ein Auflösungsgesetz ein, danach in 1).

## 3 Druck durch schlechte Kennzahlen, bezahlte Budgets

Abschnitt Kerninteressen, Druck durch schlechte Kennzahlen.

Alter Text

und ein Budget erhöht er unter Druck nur, wenn es bezahlt ist, also bei einem Defizit unter 3 %.

Neuer Text

und was den Haushalt belastet (Budget erhöhen, Steuer senken), bringt eine Regierungspartei nur ein, wenn es bezahlt ist. Bezahlt heißt, das Defizit des laufenden Jahres bleibt mit dem Schritt unter 3 %. Gerechnet wird der laufende Haushalt nach dem heutigen Stand der Gesetze wie am Jahresende und nicht der Abschluss des Vorjahrs. Das gilt unter Druck, im Notfall und für eigene Vorhaben (Ü).

Warum. Die Regel schaute auf das Defizit des Vorjahrs (Start 2,15 %). In allen geprüften Läufen hob die Regierung 2015 das Verteidigungsbudget (5,6 Mrd.) und das Budget der Nachrichtendienste (7 Mrd.) an, das Defizit lag Ende 2015 bei 3,0 bis 3,2 % (echt 2,15 %), und jeder Partner verlor 20 Punkte Zufriedenheit. Das war der Hauptgrund für zerfallende Koalitionen 2016 und 2017. Echte Defizite 2015 bis 2018 lagen bei 2,1, 2,1, 1,9 und 2,9 %.
