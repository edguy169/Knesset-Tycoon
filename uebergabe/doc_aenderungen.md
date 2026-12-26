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

## 4 Ausgangswert je Partei

Abschnitt Parteiidentifikation, Absatz zum Ausgangswert.

Alter Text

Der Ausgangswert gilt je Partei und nicht je Liste. Wer eine neue gemeinsame Liste wählt, bekommt den Wert der Partei auf der Liste, die er wählt, die Listen von 2015 bleiben wie geeicht. Tritt eine Partei aus einer Liste von 2015 allein oder anders an, behält sie in ihren Zielmilieus den Wert der alten Liste, anderswo nur ihren eigenen. Sprechen mehrere Parteien der alten Liste dasselbe Milieu an, teilen sie sich den Wert dort nach dem Wähleranteil, zusammen also nie mehr als die Liste.

Neuer Text

Der Ausgangswert gilt je Partei und nicht je Liste. Jede Partei hat genau einen Wert, den Wert ihrer Liste von 2015 plus ihren geeichten Versatz, und er gilt überall gleich, egal ob sie allein, auf der alten oder auf einer neuen Liste antritt. Eine Liste hat keinen eigenen Wert. Eine Sonderrechnung für Zielmilieus gibt es nicht mehr (Ü).

Warum. Ein Teil des Werts hing im Code an der Liste und ein Teil an der Partei. Stellten dieselben Partner ihre Liste in anderer Reihenfolge neu auf (Otzma vor Yachad), galt sie als neue Liste. Otzma verlor seinen Abzug (−0,34) und bekam bei den Nationalreligiösen den vollen Wert der Liste (+0,56). In einem geprüften Lauf wählten ein Jahr nach der Wahl 2015 65 % der Nationalreligiösen die Liste von Otzma und Yachad. Danach liegt Otzma 2019 im Mittel bei 3,4 statt 6,9 Sitzen.

## 5 Kandidatengewicht

Die Zahl steht nicht im Doc, sondern in daten/einstellungen_ar2.json (eta). Geändert von 2,3 auf 1,0 (S).

Warum. Ohne Ausgangswert und mit dem Bonus für das Amt liegt der Fehler im Land mit 2,3 bei 97 und mit 1,0 bei 45, der Likud bei 31,9 und 28,3 % (echt 23,8). Mit 2,3 hing fast die ganze Stärke des Likud an einer Person. Achtung, im Verlauf ist das noch nicht abschließend bewertet, siehe Problemliste v2.

## 6 Chef, Ausgang einer Herausforderung

Abschnitt Chef, Zeile Ausgang einer Herausforderung.

Alter Text

Zustimmung ist Politikerwert durch 10, dazu +20 für dasselbe Milieu und +10 für denselben Anteil wie die Gruppe.

Neuer Text

Zustimmung ist Politikerwert durch 5, dazu +20 für dasselbe Milieu und +10 für denselben Anteil wie die Gruppe. Der Chef bekommt bei einer Herausforderung dazu seine Wahlbilanz, 1 Punkt je Sitz, den die Partei bei der letzten Wahl gewonnen hat, und −1 je verlorenem Sitz, höchstens 15 (S). Nach der ersten Wahl im Spiel sind die Sitze vom Januar 2015 der Bezug, auch für die Schonfrist nach einem Wahlsieg.

Warum. Mit durch 10 lagen Ministerpräsident (411) und ein Minister (362) nur 5 Punkte auseinander, bei ±5 Zufall je Gruppe und dem halben Groll der Gruppen gegen die Partei. Der Chef des Likud wurde im Mittel 1,6 mal je Lauf gestürzt, Netanyahu in 12 von 18 Läufen, schon 2016 (echt nie). Nach der Wahl 2015 fehlte außerdem jeder Bezug, der Wahlsieger hatte keine Schonfrist.

## 7 Groll gegen die eigene Partei

Abschnitt Personal, Anwerben und Austritt, Zeile Groll.

Alter Text

Eine Entscheidung einer Partei gegen seine Position (Abstimmung, Zugeständnis in einer Verhandlung, neue Haltung) bringt Groll gegen diese Partei, +30 auf einer Kernachse seines Milieus, +15 auf einer Nebenachse und +5 auf einer Randachse.

Neuer Text

Eine Entscheidung einer Partei gegen seine Position (Abstimmung, Zugeständnis in einer Verhandlung, neue Haltung) bringt Groll gegen diese Partei, +30 auf einer Kernachse seines Milieus, +15 auf einer Nebenachse und +5 auf einer Randachse. Gegen die eigene Partei zählt das halb (S), wer bleibt, trägt ihre Linie mit.

Warum. In einem geprüften Lauf bekamen die Politiker des Likud in vier Jahren Regierung 4.800 Punkte Groll, davon 2.600 aus Abstimmungen und 860 aus eingebrachten Gesetzen. Das sind im Schnitt etwa 70 Punkte je Politiker und Jahr bei einem Abbau von 65. Der Likud verlor so 15 bis 20 Politiker in vier Jahren (echt 1 bis 2), die meisten gingen zu Kulanu. Wirkung wird mit v58 gemessen.

## Ohne Änderung am Doc (der Code wich ab), Fortsetzung

| Stelle im Doc | Was der Code falsch machte | Wirkung |
| --- | --- | --- |
| Vom Wähler zur Partei, Vorauswahl („Eine gemeinsame Liste sehen die Wähler als Ganzes, die Vorauswahl gilt gegen jede Partei auf ihr“) | fehlte im Wählermodell und in der Listenverhandlung. Eine Liste aus Likud und UTJ verlor zusammen nur 1,5 Punkte, der Likud trat in mehreren Läufen mit UTJ an | jetzt verliert sie 7 Punkte, und die Parteien rechnen beim Ereignis Listen damit. Wer einer geistigen Führung folgt, wählt die Liste seiner Partei mit Rat trotzdem (Ü, sonst fiele Yachad mit Otzma 2015 bei den Ultraorthodoxen weg) |
| Listenschlüssel und Spitzenkandidat | Spitze einer neuen Liste war die Partei mit dem höchsten Ausgangswert, nicht die stärkste | jetzt die erste Partei der Liste, so wie das Ereignis Listen sie aufstellt |
| Ausgangswert („sorgt dafür, dass die Startwahl genau die Sitze von 2015 ergibt“) | die Eichung lief beim Laden ohne die Teilung ähnlicher Parteien, die Startwahl ohne Spiel lag bei Yesh Atid, Meretz und Yachad etwa einen halben Punkt zu tief, zwei Starttests waren auch auf main rot | Eichung am Ende des Moduls, von null aus und mit Toleranz 0,05 Punkte, Starttests grün |
| Abspaltung | Absturz des Programms, wenn kein passender Flügel übrig blieb | abgefangen |

## 8 Gegenreaktion, Wirkung der Empörung auf die Beteiligung

Abschnitt Gegenreaktion, Tabelle der Wirkungen, Zeile Wahlbeteiligung, und Abschnitt Verdruss, Punkt „Empörung überdeckt Verdruss“.

Alter Text (Gegenreaktion)

| Wahlbeteiligung | Abstand zur Obergrenze (95 %, für alle gleich) mal Empörung durch 100. Wer viel Luft nach oben hat, legt viel zu, wer schon fast vollzählig wählt, kaum |

Neuer Text

| Wahlbeteiligung | Abstand zur Obergrenze (95 %, für alle gleich) mal Empörung durch 100 mal (1 minus Verdruss durch 100). Wer viel Luft nach oben hat, legt viel zu, wer schon fast vollzählig wählt, kaum. Verdruss dämpft die Empörung, wer empört ist und zugleich glaubt, dass seine Stimme nichts bringt, bleibt zu Hause. Dasselbe gilt für die Boykottierer, die mitwählen (S) |

Alter Text (Verdruss)

- Empörung überdeckt Verdruss, weil sie danach rechnet und den Abstand zur Obergrenze schließt. 2026 bleibt nach vier Jahren Abbau ein Verdruss von etwa 14. Ohne Empörung wählten so rund 61 %, mit Empörung 70 wie in der Beispielrechnung rund 82 % auf Basis der Großstädte, die Boykottierer eingerechnet, echt waren es etwa 80 %.

Neuer Text

- Verdruss dämpft die Empörung (mal 1 minus Verdruss durch 100). 2026 bleibt nach vier Jahren Abbau ein Verdruss von etwa 14. Ohne Empörung wählten so rund 61 %, mit Empörung 70 rund 76 %, die Boykottierer eingerechnet, echt waren es etwa 80 %. Im April 2019 (Empörung etwa 40 nach dem Nationalstaatsgesetz, Verdruss etwa 55 nach der Spaltung der Vereinten Liste) ergibt die alte Regel 64 %, die neue 54 %, echt waren es 49,2 %.

Warum. Nach den Auslösern des Docs war die Empörung der arabischen Bürger 2018 und 2019 hoch (Nationalstaatsgesetz, Kaminitz-Gesetz), die Beteiligung fiel trotzdem auf 49 %. Mit der alten Regel lag sie im Spiel dauerhaft bei 60 bis 80 %, die arabischen Listen bei 15 bis 17 Sitzen. Gemessen in v60 gegen v58, Mitte 15 statt 16, untere Grenze 12,6 bis 14 statt 14.

## 9 Rechenzeit der Minderheitsregierungen (nur Code)

Bei mehr als 8 möglichen Partnern zählen für die Aufzählung der Minderheitsregierungen nur die 8 größten Fraktionen (Ü). Mit 13 Fraktionen brauchte eine einzige Nachverhandlung über 4 Minuten, ein Lauf des Verlaufstests hing über 15 Minuten. Ob das Doc dazu einen Satz braucht, entscheidet Pascal.

## 10 Laune bei der Wahl, Faktor 0,015 statt 0,03

Abschnitt Laune bei der Wahl. Die Zahl 0,03 steht in zwei Zeilen.

Alter Text (Partei des Regierungschefs)

ihr Nutzen ändert sich bei jeder Teilgruppe um 0,03 mal deren Laune gegenüber der Regierung (S, siehe Laune und Tempo).

Neuer Text

ihr Nutzen ändert sich bei jeder Teilgruppe um 0,015 mal deren Laune gegenüber der Regierung (S, geeicht im Verlaufstest an den Kosten des Regierens, siehe Laune und Tempo).

Alter Text (Umrechnung)

Eine Laune von minus 4 am Wahltag kostet die Regierung so gut 2 Punkte (Codereife 8b Wählermodell v3)

Neuer Text

Eine Laune von minus 4 am Wahltag kostet die Regierung so gut 1 Punkt. Im Verlauf liegt die Laune der Wähler der Regierung nach einigen Jahren meist bei −5 bis −20, bei Kompromisslosen bei −30 bis −60 (Verlaufstest v66)

Warum. Das Doc eicht die Laune an den Kosten des Regierens, 2 bis 3 Punkte je Legislatur. Gemessen über 36 Läufe und 197 Wahlen verlor die Partei des Regierungschefs mit 0,03 in der Mitte 6 Sitze, mit 0,015 in der Mitte 3 (Skript uebergabe/diag/regierkosten.py). Der Likud liegt 2019 bis 2021 in der Mitte bei 26 bis 28 statt 23,5 bis 25 Sitzen und fehlt 2026 in 4 statt 9 von 36 Läufen. Die Zahl 0,03 war mit einer Laune um −4 gerechnet, im Verlauf ist der Ärger durch Unruhen und Militäreinsätze drei- bis zehnmal so groß.

## 11 Druck aus Washington, nur das auslösende Gesetz (nur Code)

Abschnitt Rote Linien und Kipppunkte. Das Doc sagt „bekommt die Rücknahme des auslösenden Gesetzes beim Einbringen Druck". Der Code nahm bei der roten Linie Siedlungsausbau immer die Außenposten zurück, auch wenn das Baubudget oder das Abzugsgesetz der Auslöser war, und räumte so geduldete Außenposten. Jetzt zählt je roter Linie nur das Gesetz, das gerade im auslösenden Zustand steht. Keine Änderung am Doc nötig.

## 12 Druck gegen Kosten bei den eigenen Gruppen

Abschnitt Druck durch schlechte Kennzahlen, Tabelle, Zeile Regierung.

Alter Text

So handelt ein Minister auch ohne passende Haltung, und sogar gegen die eigene, wenn ihm Lage und Amt mehr wert sind als die Kosten bei den eigenen Wählern |

Neuer Text

So handelt ein Minister auch ohne passende Haltung, und sogar gegen die eigene, wenn ihm Lage und Amt mehr wert sind als die Kosten bei den eigenen Wählern. Gerechnet wird Druck gegen Groll. Der Druck zählt 6 mal Druck, die Kosten sind der größte Groll, den der Schritt bei einer eigenen Gruppe ab 10 % der Mitglieder auslöst, durch 10. Eine Kernachse zählt so 3, bei Kompromisslosen 6. Deckt der Druck die Kosten nicht, bringt die Partei das Gesetz nicht ein. Bei Druck aus Washington ist der Druck die Stärke der roten Linie durch 30 Punkte, voll also erst bei Stärke 3. Die Rücknahme für Protestierende und die Pflicht beim Defizit bleiben ohne diese Prüfung (S) |

Warum. Die Zeile nennt die Abwägung, der Code hatte sie nicht. In fast jedem Lauf beschloss eine rechte Regierung die Todesstrafe für Terroristen, ab 2021 drückte Washington unter den Demokraten mit Stärke 1, der Likud nahm das Gesetz zurück und bekam bei seinen kompromisslosen Gruppen 62,5 Groll. Mit dem nächsten Zugeständnis spaltete er sich. In 16 von 19 Läufen mit einem Likud unter 20 Sitzen im Jahr 2022 gab es 2021 oder 2022 eine solche Abspaltung (v67). Mit der Abwägung liegt der Likud in allen sechs Wahlen im Band (v68).

## 13 Rote Linien als Kosten vor der Entscheidung

Abschnitt Kerninteressen mit Betrag, Tabelle, Zeile Computer. Die Zeile steht bei den Beträgen, die Regel gilt jetzt für jedes Gesetz, das eine rote Linie auslöst.

Alter Text

Kosten sind der Ärger der Partner in der Koalition, Geld aus dem Haushalt und Reize über rote Linien, etwa beim Siedlungsbau gegenüber USA und EU.

Neuer Text

Kosten sind der Ärger der Partner in der Koalition, Geld aus dem Haushalt und Reize über rote Linien, etwa beim Siedlungsbau gegenüber USA und EU. Das gilt für jedes Gesetz, nicht nur für Beträge. Löst ein Schritt eine rote Linie neu aus, zählt ihr stärkster verschärfender Reiz als Kosten, Punkte durch 10, also 3 bei Stärke 3, 1,5 bei Stärke 2 und 0,5 bei Stärke 1. Eine Partei bringt den Schritt nur ein, wenn ihr das Gesetz mindestens so viel wert ist (Gewicht des Gesetzes mal Gewicht der Inhalte nach dem Typ des Chefs). Wer zu dem Gesetz keine Haltung hat, rechnet die Kosten beim Abstimmen als Abzug, 10 je Punkt, Stärke 3 zählt so 30 wie ein verletztes Kerninteresse und ist rot (S).

Warum. Ohne diese Kosten beschlossen rechte Regierungen in vielen Läufen das jüdische Gebet auf dem Tempelberg, die vollständige Abriegelung von Gaza oder den Entzug der Staatsbürgerschaft, weil der Likud ohne eigene Haltung zustimmte. Die Bremse war bisher allein der Druck aus Washington danach. Seit der Abwägung unter 12 blieben die Gesetze stehen, die Unruhen stiegen von 3 auf 12 je Lauf in der Mitte (v68). Mit den Kosten vorab sind es 7 (v69), der Likud liegt bei 34, 32,5, 31, 31, 30,5 und 25 Sitzen (echt 35, 32, 36, 30, 32, 27).

## 14 Laune bei der Wahl, Umkehr für Klientelparteien nur bei Freude

Abschnitt Laune bei der Wahl, Zeile Partei des Regierungschefs.

Alter Text

In den Zielmilieus einer Klientelpartei in der Koalition ist es umgekehrt, sie bekommt den vollen Wert und der Regierungschef ein Viertel, weil ihre Wähler den Erfolg der Partei zuschreiben, die ihn heimgebracht hat (Entscheidung vom 2. Dezember 2026)

Neuer Text

In den Zielmilieus einer Klientelpartei in der Koalition ist es bei Freude umgekehrt, sie bekommt den vollen Wert und der Regierungschef ein Viertel, weil ihre Wähler den Erfolg der Partei zuschreiben, die ihn heimgebracht hat (Entscheidung vom 2. Dezember 2026). Bei Ärger bleibt es beim Regierungschef, den Ärger über die Lage schreiben die Wähler ihm zu (S)

Warum. Die Begründung im Doc nennt nur den Erfolg. Im Verlauf ist die Laune der Traditionellen meist negativ (Unruhen, Militäreinsätze). Mit der alten Regel trug Shas diesen Ärger voll und der Likud nur zu einem Viertel, Shas fiel bei den Traditionellen von 103.000 auf 48.000 Stimmen (Lauf 3, 2015 bis 2018). Mit der neuen Regel liegen die Haredim in allen Wahlen im Band (obere Grenze 16 bis 18, echt 16 bis 18), v69 hatte drei Werte darunter.

## 15 Strömungen stapeln sich nicht

Abschnitt Strömungen und Ereignisse, neuer Satz nach der Tabelle der Ereignisse (vor „Ereignisse kommen teils zufällig").

Neuer Text

Strömungen stapeln sich nicht. Je Achse und Richtung zählt der stärkste Reiz voll und jeder weitere ein Viertel, wie bei der Stimmung auf Sicherheit (Entscheidung vom 3. Dezember 2026). Das gilt auch für die Prägung der Erstwähler (S).

Warum. Der Code gibt bei jedem Protest wegen der Sicherheitslage eine Strömung von 3 Punkten Richtung harte Linie und zählte alle zusammen. Mit den Anschlagswellen ab Herbst 2015 standen so nach zwei Jahren 25 Punkte, die Spanne des Säkularen Zentrums auf Sicherheit lag bei −43 bis 72 statt −70 bis 40. Die Arbeitspartei folgte ihren Wählern nach rechts (Sicherheit von −30 auf −3, Haltung für Außenposten und Baubudget), nahm Yesh Atid den Platz und Yesh Atid verschwand. Gemessen v71 gegen v70, Yesh Atid fehlt 2019a in 2 statt 6 und 2022 in 13 statt 21 von 36 Läufen, rechts liegt 2019 bis 2021 in der Mitte bei 56 bis 58 statt 59 bis 62 (echt 52 bis 58), Unruhen 5,5 statt 6 je Lauf.

Preis. Der Likud verliert den Rückenwind, Mitte 28, 28, 27, 25,5 und 28 statt 32, 31,5, 30,5, 32,5 und 30 (echt 35, 32, 36, 30, 32). 2019a und 2020 liegt die obere Grenze mit 32,5 und 33 wieder unter dem echten Wert. Insgesamt 8 statt 5 Werte außerhalb. Der Protest wegen der Sicherheit als Auslöser einer Strömung steht nicht im Doc (Tabelle der Ereignisse), Pascal entscheidet, ob er hinein soll.

## 16 Anwerben, wer selbst gründen kann, wägt das Angebot gegen die eigene Partei (nur Code)

Abschnitt Gründung durch Parteilose, Zeile Abwägung („Er gründet, wenn das mehr ist als das beste Angebot") und Abschnitt Anwerben („Stars mit eigenem Ego gehen nicht unter einen anderen"). Der Code ließ einen Parteilosen jedes Angebot annehmen, sobald es über 0 lag, weil er nur im letzten Jahr vor einer Wahl gründen darf. Gantz wurde so am Tag nach seiner Abkühlung (19. Februar 2018) in 7 von 8 Läufen von Yisrael Beiteinu, der Arbeitspartei oder Yesh Atid geworben, verlangte Wochen später den Vorsitz und trat wieder aus. Jetzt nimmt, wer selbst gründen kann (Bekanntheit ab 60, kein Loyalist, in einer Spanne) und dessen Gründungswert über 20 liegt, ein Angebot nur an, wenn es mehr wert ist als die eigene Partei. Gantz gründet in 8 statt 3 von 36 Läufen bis 2022. Keine Änderung am Doc nötig.

## 17 Verdruss löscht die Empörung, ab 50 ganz

Abschnitt Verdruss, Tabelle, Zeile Wirkung.

Alter Text

Beteiligung = Grundwert minus (Grundwert minus Untergrenze) mal Verdruss durch 100, danach Empörung, Politiker und Wahlkampf von diesem Wert aus.

Neuer Text

Beteiligung = Grundwert minus (Grundwert minus Untergrenze) mal Verdruss durch 100, danach Empörung, Politiker und Wahlkampf von diesem Wert aus. Die Empörung zählt dabei nur mit 1 minus Verdruss durch 50, ab Verdruss 50 gar nicht mehr (S). Wer glaubt, dass seine Stimme nichts bringt, bleibt auch empört zu Hause.

Dazu im selben Abschnitt den Satz „Empörung überdeckt Verdruss, weil sie danach rechnet und den Abstand zur Obergrenze schließt." streichen.

Warum. Eichfall sind die arabischen Bürger im April 2019. Neun Monate nach dem Nationalstaatsgesetz stand die Empörung nach den Regeln des Docs bei rund 35, der Verdruss aus Bilanz und Zerfall der Liste bei rund 51. Gewählt haben 49,2 %. Die Probe im Doc trifft das nur ohne Empörung (52,4 %), mit ihr wären es über 60 %. 2026 (Empörung 70, Verdruss 14) bleibt die Rechnung bei rund 77 % (echt etwa 80 %). Ersetzt die Regel 1 minus Verdruss durch 100 aus der Runde davor.

## 18 Bilanz des Verdrusses nach Aussicht aufs Regieren

Abschnitt Verdruss, Tabelle, Zeile Bilanz.

Alter Text

beim Ereignis Listen einer Knesset-Wahl plus 30 mal den Stimmenanteil des Milieus, der an Parteien ging, die bei der letzten Wahl Sitze gewonnen haben und danach nicht in der Regierung saßen.

Neuer Text

beim Ereignis Listen einer Knesset-Wahl plus 30 mal den Stimmenanteil des Milieus, der an Parteien ging, die bei der letzten Wahl Sitze gewonnen haben und danach nicht in der Regierung saßen, je Partei mal 1 minus ihrer Chance zu regieren (siehe Summe beim Beitritt, Kandidat für das Amt oder sein Lager 0,5, sonst 0,2) (S).

Warum. Das Doc nennt das Risiko selbst („Die Bilanz gilt für alle Milieus, also auch für Wähler einer Oppositionspartei"). Im Verlauf sammelte das Säkulare Zentrum mit der Arbeitspartei in der Opposition bei jeder Wahl 29 Punkte, der Verdruss stand 2021 bei 76, die Beteiligung fiel von 75 auf 64 % und die Summe aller Stimmen blieb von 2015 bis 2022 bei 4,1 Millionen (echt 4,2 auf 4,8). In echt blieben Wähler der Opposition mit Aussicht aufs Amt an der Urne, zu Hause blieben die arabischen Wähler in den Jahren, in denen ihre Listen zu keinem Lager gehörten (2019a, 2021, 2022), und sie kamen, als die Liste Gantz empfahl (September 2019 und 2020). Mit der Änderung steigt die Summe der Stimmen auf 4,65 Millionen 2021 und 4,84 Millionen 2022.

## 19 Daten, Ansehen von Ahmad Tibi 65 statt 40

Abschnitt Personen zum Start, Zeile Ahmad Tibi.

Alter Text

| Volkstribun, pragmatisch, normal | 80, 40 |

Neuer Text

| Volkstribun, pragmatisch, normal | 80, 65 |

Warum. Entscheidung vom 5. Dezember 2026. Das Ansehen wird laut Doc bei den Wählern gemessen, für die seine Partei in Frage kommt. Dort ist Tibi sehr angesehen, 40 war aus Sicht des ganzen Landes gesetzt.

## Ohne Änderung, Trennung einer Klientelpartei ab Beziehungswert −25 (getestet v74, zurückgenommen)

Mit der Grenze −25 und „blockiert" auch bei einem Beziehungswert des Listenkopfs bis −50 verlässt Ra'am die Fraktion der Vereinten Liste in jedem geprüften Lauf, aber zur falschen Zeit (eine Woche nach dem Ereignis Listen und gleich nach der Wahl) und ohne Folgen. Die Liste tritt trotzdem gemeinsam an, die Regierung nimmt Ra'am nicht auf, es bleibt eine Nachverhandlung der Koalition je Fall. Der Grund liegt davor. Ra'am steht allein bei 2,4 % und käme nicht über die Hürde (echt 3,3 bis 3,8 %), ein Alleingang lohnt sich im Spiel deshalb nie. Die Regel ist wieder wie im Doc.

## 20 Wahlbilanz bei der Herausforderung nur als Bonus

Abschnitt Chef, Zeile Ausgang einer Herausforderung. Die Zeile bekam in der Runde davor den Zusatz zur Wahlbilanz (je Sitz ±1, höchstens 15). Er lautet jetzt

Neuer Text

Hat die Partei bei der letzten Wahl Sitze gewonnen, bekommt der Chef je Sitz 1 Punkt Zustimmung dazu, höchstens 15 (S). Verlorene Sitze ziehen nichts ab, sie machen ihn schon schwach und laden zur Herausforderung ein (siehe Gegen den Chef).

Warum. Mit Abzug entschied die Bilanz die Abstimmung allein. Netanyahu (Zustimmung 78) verlor nach 7 bis 15 verlorenen Sitzen gegen Nachrücker mit 71 bis 74, in echt blieb er nach den Verlusten vom September 2019 und 2021 Chef. Netanyahu wird in 6 statt 13 bis 19 von 36 Läufen gestürzt (v75), der Test wertet das als im Rahmen.

## 21 Anklage gegen den Chef des Verhandlers

Abschnitt Summe eines Partners in der Koalitionsverhandlung (Block 1), Zeile Regierungswille, neuer Satz am Ende.

Neuer Text

Steht der Chef des Verhandlers unter Anklage, zieht jede Partei außerhalb seines Lagers 30 ab, wie bei einem verletzten Kerninteresse. Sein Lager bleibt (S, Entscheidung vom 5. Dezember 2026). Vorbild sind 2019 bis 2021.

Warum. Die echte Blockade 2019 bis 2021 kam daher, dass Parteien außerhalb des Lagers nicht unter einem angeklagten Regierungschef regieren wollten. Im Spiel wird gegen Netanyahu in 10 von 12 geprüften Läufen ermittelt, Anklage gibt es in 3 von 12 (November 2019 bis Februar 2021). Die Wirkung auf die Zahl der Wahlen ist deshalb klein, v77 gegen v75 ist die Verteilung fast gleich (Mitte 3, echt 5).

## 22 Daten, Ansehen von sechs Politikern

Abschnitt Personen zum Start. Entscheidung vom 5. Dezember 2026, das Ansehen wird bei den Wählern gemessen, für die die Partei in Frage kommt.

| Politiker | alt (Bekanntheit, Ansehen) | neu |
| --- | --- | --- |
| Haneen Zoabi | 60, 25 | 60, 40 |
| Raed Salah | 55, 15 | 55, 45 |
| Baruch Marzel | 35, 15 | 35, 40 |
| Itamar Ben-Gvir | 30, 20 | 30, 45 |
| Benzi Gopstein | 20, 10 | 20, 30 |
| Miri Regev | 70, 40 | 70, 55 |

Wirkung im Test (v78, v79) nicht von der Streuung zu trennen. Otzma bleibt in 19 von 36 Läufen bis 2022 eigenständig und schließt sich in 9 dem Jüdischen Heim an.

## 23 Eichung der Startwahl, echtes Ergebnis als Ziel und Abzug an der Hürde (nur Code und ein Satz)

Abschnitt Ausgangswert. Neuer Satz nach „Geeicht wird er mit dem Wahlkampf, den alle Computerparteien nach ihrem Plan führen".

Neuer Text

Geeicht wird auch mit dem Abzug an der Hürde (siehe Wirksamkeit), die Chance zu scheitern kommt dabei aus dem echten Ergebnis 2015. Bis zur ersten Wahl gilt im Spiel dieselbe Chance, erst danach die aus den Umfragen (S). Das echte Ergebnis enthält schon, wer eine Liste an der Hürde verlassen hat.

Warum. Zwei Fehler im Code. Erstens war das Ziel der Eichung im Spiel nicht das echte Ergebnis, sondern das Startbild neu gerechnet ohne Sichtbarkeit, mit Meretz bei 4,34 statt 3,99 % und Yachad bei 3,62 statt 3,02 %, also über der Hürde. Zweitens rechnete die Eichung ohne den Abzug, das Spiel mit ihm, und die Umfragen des Spiels schaukelten sich an der Hürde auf. Vorher zog Meretz 2015 in etwa einem Fünftel der Läufe ein (echt 5 Sitze), jetzt in 20 von 36, Yachad in 8 von 36 (echt knapp gescheitert). Das echte Ergebnis (Meretz drin, Yachad draußen) ist mit 16 von 36 Läufen das häufigste. Der Likud liegt bei der ersten Wahl in der Mitte bei 29 Sitzen (25 bis 35), die echte Koalition entsteht in 16 von 36 Läufen und ist die häufigste.

## 24 Kandidaten tolerieren keine Minderheitsregierung eines anderen Kandidaten

Abschnitt Minderheitsregierung, Tabelle, Zeile Tolerierer, neuer Satz am Ende.

Neuer Text

Wer selbst Kandidat für das Amt des Ministerpräsidenten ist, toleriert keine Minderheitsregierung eines anderen Kandidaten. Er kann als Partner eintreten oder auf die Neuwahl setzen (S, 5. Dezember 2026).

Warum. Bei der Regierungsbildung 2015 regierte in 9 von 36 Läufen die Zionistische Union allein mit 22 bis 28 Sitzen. Toleriert wurde sie vom Likud (in Lauf 10 mit 31 Sitzen) und von Kulanu, nicht von der Vereinten Liste. Der Likud hatte in diesen Läufen mit vier Partnern unter 61 Sitzen, Lieberman fällt wegen seines Grolls aus. Mit der Regel entstehen dort große Koalitionen aus Likud, Zionistischer Union und Kulanu oder eine Neuwahl (18 Läufe: echte Koalition 9, große Koalition 5, andere 4, Zionistische Union allein 0).

## 25 Parteien schätzen die Wahl beim Ereignis Listen mit der Regel der Wähler, neuer Auslöser Platz 1

Abschnitt Summe eines Bündnisses, Zeile Sitze, neuer Satz nach „aus der letzten eigenen Umfrage mit Messfehler".

Neuer Text

Beide Seiten, mit Bündnis und allein, werden mit der Regel der Wähler hochgerechnet, weil 16 Wochen vor der Wahl noch aufrichtig geantwortet wird. Jede Liste über der Hürde bekommt 1,18 mal ihre Chance auf das Amt (Stimmen zum Quadrat durch die Summe der Quadrate) mal die Knappheit, an der Hürde gehen 0,4 mal die Chance zu scheitern ab (siehe Wahl des Regierungschefs und Wirksamkeit). Umgerechnet wird über eine mittlere Streuung von 1,8 (S), die Stimmen bleiben im Lager der beiden stärksten Listen. Für den Chef einer Liste zählt die Chance, unter die beiden größten Listen zu kommen und damit Kandidat zu werden, mal die Chance zu regieren, mal dem Amt (+50, beim Egoisten dreifach). Ein Partner, der nicht Chef wird, rechnet seine erwarteten Ämter (Sitzanteil an 61 mal Gesamtgewicht 20, je Punkt 5 mal Ämtergewicht) mal dem Zuwachs der Chance zu regieren.

Abschnitt Auslöser, neue Zeile nach Nähe.

Neuer Text

| Platz 1 | Partner im eigenen Lager, mit denen die Liste nach der eigenen Umfrage wahrscheinlich die größte wird (Chance über 50 %), während keine Partei der Liste es allein wäre. Wer auf den Ersten aufspringt, ist kein Fall dafür. Der Auslöser steht hinter dem Gespräch wie die Nähe (wer nicht miteinander redet, hat ihn nicht), nur die Not an der Hürde überspringt das Gespräch. Für Klientelparteien gilt er nicht. Ob es sich lohnt, zeigt die Summe. Vorbilder sind die Zionistische Union 2015 und Blau-Weiß 2019 |

Berichtigt am 5. Dezember 2026 (v82). In der ersten Fassung reichte es, dass die Partei selbst allein nicht Erste wäre, und der Auslöser stand vor dem Gespräch. Gemessen v83 (87 Wahlen 2019 bis 2022, Auslöser je Liste mitgeschrieben). Der Auslöser Platz 1 kommt in der berichtigten Fassung bei keiner einzigen Liste vor. Die Listen des Likud (32 von 87 Wahlen, v75 8 von 91, mit Otzma oder Yachad 10, v75 3) haben beim Likud alle den Auslöser Nähe, beim Partner Nähe (Kulanu 11, Yisrael Beiteinu 3) oder Hürde (Yachad, Abspaltungen). Sie entstehen nur, wenn der Likud in der eigenen Umfrage nicht Erster ist. Mehr geworden sind sie durch die neue Schätzung der Sitze (Zulauf zur großen Liste), nicht durch den Auslöser. Vorbild gibt es (Kulanu trat im September 2019 auf der Liste des Likud an), 32 von 87 ist aber mehr als in echt (1 von 5). Entscheidung offen, siehe Punkt 28 und Problemliste Nachtrag 7.

Warum. Die Parteien sahen beim Verhandeln weder den Zulauf zu einer großen Liste noch den Abfluss von kleinen. Eine Liste brachte ohne Not an der Hürde kaum Sitze, kostete den Kleineren aber die Spitze. Gemessen v81 gegen v80. Eine Mittepartei über 30 Sitze gibt es 2019 bis 2020 in 2 statt 0 von 36 Läufen, Meretz bleibt bis 2022 in 12 statt 3 Läufen eigenständig und ist 2019 in 18 statt 27 Läufen aufgegangen. Die Zahl der Wahlen 2019 bis 2022 bleibt bei Mitte 2. Der Zweig für die Rangchance im Code (20 und 10 Punkte für Platz 1 und 2) wurde wegen der Reihenfolge nie erreicht, im Doc steht nur der Wert der Fraktion (der Chef zählt die Sitze der Partner halb). Er bleibt unerreicht, die Chance auf Platz 1 und 2 steckt jetzt in der Chance, Kandidat zu werden.

## 26 Startwert der Hürdenchance aus echten Umfragen (nur Code)

Zu Punkt 23. Bis zur ersten Wahl kommt die Chance zu scheitern für Meretz und Yachad aus den Umfragen vom Februar 2015 (Meretz etwa 4,1 %, Yachad etwa 3,5 %, nach Times of Israel vom 16. Februar 2015 und Americans for Peace Now vom 20. Februar 2015), für alle anderen aus dem Ergebnis. Am Ausgang der Startwahl ändert das nichts, weil die Eichung den Abzug ausgleicht.


## 27 Gegenangebot, wenn es die Lücke schließen kann

Abschnitt gemeinsame Listen (Block 3), Tabelle, Zeile Antwort.

Alter Text

wie in Block 1, ja ab 0, Gegenangebot von −15 bis 0, sonst nein, mit einem verdeckten Wert je Paar (siehe Wissen und Zufall).

Neuer Text

ja ab 0, mit einem verdeckten Wert je Paar (siehe Wissen und Zufall). Darunter macht der Gefragte ein Gegenangebot, wenn es die Lücke schließen kann, also wenn die Zugeständnisse seine Summe über 0 heben und die des Gebers nicht unter 0 drücken. Schließen sie die Lücke nicht, bleibt es beim Nein und nichts wird gebucht. Das gilt für alle Listen und Lager (Entscheidung vom 5. Dezember 2026). Der Strippenzieher sagt weiter erst ab +5 ja (so steht es im Code).

Warum. Das Fenster von −15 bis 0 schnitt Fälle ab, in denen ein Platz an der Spitze oder eine Rotation viel wert ist. Block 1 und das Anwerben behalten ihr Fenster von −15 bis 0. Gemessen v82 gegen v81, eine Mittepartei über 30 Sitze 2019 bis 2020 in 3 statt 2 von 36 Läufen, Rotation weiter in 0 von 36.


## 28 (ersetzt durch Punkt 30) Unsicherheit der Parteien an der Hürde 1,4 statt 0,8 Punkte (getestet v84, zurückgenommen)

Abschnitt Summe eines Bündnisses und Auslöser Hürde. Im Code rechnen die Parteien beim Ereignis Listen mit 0,8 Punkten Unsicherheit ihrer Umfrage (S), die Wähler bei der Wirksamkeit mit 1 Punkt (S, Doc). Gemessen (v83, 14 Läufe, 1.019 allein angetretene Parteien) liegt das Ergebnis 16 Wochen später bei Parteien bis 6,5 % im Mittel 0,2 bis 0,75 Punkte tiefer, mit einer Streuung von 1,2 bis 1,6 Punkten.

| Umfrage beim Ereignis Listen | Fälle | gescheitert | Chance zu scheitern, mit der die Partei rechnet (0,8) |
| --- | --- | --- | --- |
| 3,25 bis 4 % | 22 | 16 | 50 bis 17 % |
| 4 bis 5 % | 44 | 10 | 17 bis 1 % |
| 5 bis 6,5 % | 190 | 5 | unter 1 % |

Mein Vorschlag war 1,4 Punkte (gemessen statt frei gesetzt). Getestet v84, zurückgenommen. Außerhalb des Bands 10 statt 7 Werte (neu rechts 2022, Haredim 2022, arabisch 2019b), allein Gescheiterte 87 statt 97, also kaum weniger. Besser wurden Likud 2019a und 2020 (Mitte 31 und 30 statt 29 und 28), Listen des Likud 22 von 95 statt 32 von 87, Rotation 2 statt 0 von 36.

Wichtiger. Allein an der Hürde zu scheitern ist im Spiel seltener als in echt, nicht häufiger. Bis 2022 scheitern im Spiel 35 Parteien allein mit 1,5 bis 3,25 % in 118 Wahlen (0,3 je Wahl). In echt waren es 2019 bis 2022 sechs in fünf Wahlen (1,2 je Wahl, Neue Rechte 3,22 %, Zehut 2,73 %, Gesher 1,73 % im April 2019, Otzma im September 2019, Meretz 3,16 % und Balad 2,91 % 2022, Ü Times of Israel vom April 2019 und JNS). Eine Korrektur, die das Scheitern seltener macht, ginge also in die falsche Richtung.

Entscheidung offen. Mein Vorschlag, 0,8 bleibt. Wer die Parteien vorsichtiger haben will, nimmt 1,4 (eine Zahl in kern/vt/block3.py, Zeile SD).


## 29 Umfragen von 3 Instituten je Termin, Wähler richten sich nach 9 Umfragen

Abschnitt Wahl des Regierungschefs.

Alter Text

Die Chance kommt aus dem Schnitt der letzten 3 Umfragen (Entscheidung vom 4. Dezember 2026).

Neuer Text

Zu jedem Termin der öffentlichen Umfrage erscheinen Umfragen von 3 Instituten mit je 500 Befragten, jede mit eigenem Fehler (S). Die Chance kommt aus dem Schnitt der letzten 3 Termine, also aus 9 Umfragen (Entscheidung vom 5. Dezember 2026).

Abschnitt Wirksamkeit.

Alter Text

nach dem Schnitt der letzten 3 öffentlichen Umfragen und ihrem Messfehler (S, im Test 1 Punkt)

Neuer Text

nach dem Schnitt der Umfragen der letzten 3 Termine (3 Institute je Termin, also 9 Umfragen) und ihrem Messfehler (S, im Test 1 Punkt)

Warum. Ein einzelner Messfehler wurde über die Hürde und den Bonus für das Amt zu echter Bewegung. Im Code gilt für Anzeige, Sitze der Umfrage und alles andere weiter das erste Institut, nur die Wähler sehen den Schnitt. Entscheidung offen, ob die Anzeige alle drei zeigen soll. Die Umgehung bis zur ersten Wahl (feste Chance aus der Eichung) ist entfernt. Punkt 23 verliert damit den Satz „Bis zur ersten Wahl gilt im Spiel dieselbe Chance, erst danach die aus den Umfragen", Punkt 26 gilt nur noch für die Eichung.

Gemessen v86 gegen v83 (allein antretende Parteien 2016 bis 2026, wahre Umfrage beim Ereignis Listen gegen Ergebnis).

| Umfrage | Streuung vorher (v83, 14 Läufe) | nachher (v86, 36 Läufe) | Mittel vorher | nachher |
| --- | --- | --- | --- | --- |
| 3,25 bis 4 % | 1,25 | 1,54 | −0,75 | −0,83 |
| 4 bis 5 % | 1,61 | 1,65 | −0,30 | −0,40 |
| 5 bis 6,5 % | 1,15 | 1,11 | −0,21 | −0,35 |

Die Bewegung ist nicht kleiner geworden, sie kam also nicht aus der Rückkopplung des Messfehlers. Startwahl 2015 ohne Umgehung (v86 und v87 je 36 Läufe). Yachad zieht in 0 Läufen ein (mit Umgehung 8, vor der Umgehung 18), Meretz in 17 (mit Umgehung 20, davor 19). Das echte Ergebnis (Meretz drin, Yachad draußen) kommt in 17 von 36 vor, Meretz draußen in 19. Knapp, Entscheidung offen, ob das reicht.

## 30 Unsicherheit der Parteien aus Messfehler und Bewegung bis zur Wahl

Abschnitt Summe eines Bündnisses, Zeile Sitze, und Auslöser Hürde. Neuer Satz.

Neuer Text

Die Unsicherheit, mit der eine Partei ihr Ergebnis schätzt, hat zwei Teile. Erstens den Messfehler ihrer eigenen Umfrage nach der Zahl der Befragten (bei 4 % und 1.000 Befragten 0,87 Punkte), zweitens die Bewegung bis zur Wahl samt Wahltag, 1,3 Punkte (S, aus der Messung abgeleitet). Zusammen die Wurzel aus der Summe der Quadrate, bei 4 % etwa 1,6 Punkte. Damit rechnet sie die Chance, an der Hürde zu scheitern, und die Chance auf Platz 1 und 2.

Warum. Im Code stand ein fester Wert von 0,8 Punkten (S), das ist nur der Messfehler. Die Parteien unterschätzten ihr Risiko in eine Richtung. Eichung, Chance zu scheitern nach der eigenen Umfrage der Partei gegen das, was dann geschah (allein antretende Parteien 2016 bis 2026).

| eigene Umfrage | vorher gerechnet (0,8) | vorher gescheitert (v86) | nachher gerechnet | nachher gescheitert (v87) |
| --- | --- | --- | --- | --- |
| 2,5 bis 3,25 % | 69 % | 83 % (10 von 12) | 59 % | 67 % (12 von 18) |
| 3,25 bis 4 % | 29 % | 41 % (12 von 29) | 39 % | 39 % (14 von 36) |
| 4 bis 5 % | 7 % | 27 % (46 von 172) | 19 % | 19 % (18 von 96) |
| 5 bis 6,5 % | 0 % | 11 % (33 von 314) | 6 % | 6 % (22 von 360) |

Der mittlere Abfluss steckt schon in der Hochrechnung aus Teil A. Das Ergebnis liegt im Mittel nicht unter der eigenen Umfrage (+0,43, +0,23, −0,07 Punkte in den drei Spannen) und über der Hochrechnung (+1,0, +0,6, +0,3). Die Hochrechnung ist also eher zu vorsichtig. Wo die Partei die Chance zu scheitern aus der Hochrechnung nimmt (bei den erwarteten Sitzen), rechnet sie mit 40, 21 und 6 %, es scheitern 24, 14 und 2 %. Entscheidung offen. Mein Vorschlag, dort die Chance aus der eigenen Umfrage nehmen wie beim Auslöser, noch nicht gebaut.

Folgen im Verlauf (v87 gegen v86, zur Einordnung, kein Maßstab). Likud auf einer Liste in 13 von 96 Wahlen 2019 bis 2022 (v83 32 von 87), Mittepartei über 30 Sitze in 5 von 36 Läufen (vorher 2 bis 3), allein Gescheiterte 85 in 247 Wahlen (v86 105 in 217).


## 31 Bewegung je Partei aus ihren öffentlichen Umfragen, Entscheidung offen

Zu Punkt 30, Abschnitt Summe eines Bündnisses und Auslöser Hürde. Ersetzt in Punkt 30 den Satz „zweitens die Bewegung bis zur Wahl samt Wahltag, 1,3 Punkte (S, aus der Messung abgeleitet)".

Neuer Text

zweitens die Bewegung bis zur Wahl. Die Partei schätzt sie aus der Streuung ihrer öffentlichen Umfragen der letzten 2 Jahre (Schnitt der 3 Institute je Termin, 26 Termine), abzüglich des Messfehlers dieser Umfragen, plus 0,35 Punkte für den Zufall am Wahltag (S, gemessen an der ruhigsten Partei). Hat sie weniger als 8 Termine oder stand sie auf einer gemeinsamen Liste, gilt 1,3 Punkte (S, aus der Messung v86).

Warum. Eine Zahl für alle passt nicht. Gemessen v87, Bewegung von der wahren Umfrage beim Ereignis Listen bis zum Ergebnis, UTJ 0,35 Punkte (211 Fälle, 0 gescheitert), Yisrael Beiteinu 1,1, Shas 1,4, Jüdisches Heim 1,6, Kulanu 2,6. Mit 1,3 Punkten für alle bekam UTJ Hürdennot und stand in 34 von 96 Wahlen 2019 bis 2022 mit Otzma oder Yachad auf einer Liste. Mit der eigenen Bewegung (v88) kommt das unter den häufigsten Listen nicht mehr vor.

Eichung v88, Chance zu scheitern, wie die Partei sie selbst rechnet, gegen das, was geschah (allein antretende Parteien 2016 bis 2026).

| gerechnet | Fälle | Mittel gerechnet | gescheitert |
| --- | --- | --- | --- |
| 2 bis 10 % | 197 | 5 % | 8 % |
| 10 bis 20 % | 92 | 14 % | 13 % |
| 20 bis 35 % | 31 | 27 % | 26 % |
| 35 bis 60 % | 18 | 47 % | 56 % |
| 60 bis 90 % | 23 | 76 % | 83 % |

Dazu ein Fehler im Code berichtigt (ohne Doc-Änderung). In der Hochrechnung aus Punkt 25 rechneten die Parteien den Abzug der Wähler an der Hürde mit ihrer eigenen Unsicherheit statt mit 1 Punkt wie im Doc (Wirksamkeit).

Offen. Die Hochrechnung der Partei liegt bei kleinen Parteien 0,8 bis 1,4 Punkte unter dem Ergebnis (v88, 3,25 bis 5 %). Bei den erwarteten Sitzen rechnet die Partei deshalb mit 39 und 21 % Chance zu scheitern, es scheitern 18 und 11 %. Mein Vorschlag, bei den erwarteten Sitzen die Chance aus der eigenen Umfrage nehmen, nicht gebaut.

Folgen im Verlauf v88 (zur Einordnung). Likud auf einer Liste in 13 von 90 Wahlen 2019 bis 2022 (v83 32 von 87, in echt 1 von 5). Allein Gescheiterte 72 in 216 Wahlen (v86 105 in 217). 8 Werte außerhalb des Bands.


## 32 Alte Listen zuerst mit dem Schlüssel der letzten Wahl (von Pascal entschieden)

Abschnitt Ereignis Listen, Tabelle, Zeile Angebote.

Alter Text

In Runde 1 ist eine Liste der letzten Wahl das erste Angebot an ihre Mitglieder, mit dem Listenschlüssel nach den neuen Umfragen. Jedes Mitglied prüft sie mit derselben Summe wie eine neue Liste, sagt es nein, geht es

Neuer Text

In Runde 1 ist eine Liste der letzten Wahl das erste Angebot an ihre Mitglieder, mit dem Listenschlüssel der letzten Wahl. Jedes Mitglied prüft sie mit derselben Summe wie eine neue Liste. Wer nach seiner eigenen Umfrage mindestens einen Sitz mehr verdient oder unter seiner Schwelle liegt, verlangt die fehlenden Plätze über das Gegenangebot. Geber sind die Mitglieder, die nach dem alten Schlüssel mehr haben als nach der Umfrage, sonst der Kopf. Fiele ein Geber dadurch unter 0, bleibt die Lücke, und der Fordernde geht. Hält die Liste, gilt ihr Schlüssel samt Zugeständnissen bei der Wahl und als alter Schlüssel beim nächsten Mal

Im Code. Der Schlüssel 2015 kommt aus den Startdaten (Awoda 19 und Hatnua 5, Hadash 5, Ra'am 3, Balad 3, Ta'al 2, Jüdisches Heim 6 und Tkuma 2). Die Sitze je Partei nach der Wahl folgen jetzt dem Schlüssel der Liste, vorher immer der Stärke beim Abschluss.

Gemessen v90 und v91 (je 36 Läufe, Ereignisse Listen 2019 bis 2022). In echt zerbrach in diesen Jahren bei fast jeder Wahl mindestens eine Liste.

| | v90 | v91 |
| --- | --- | --- |
| Ereignisse mit alten Listen | 94 | 92 |
| davon mit mindestens einer zerbrochenen Liste | 57 | 60 |
| Vereinte Liste gehalten, zerbrochen | 92, 2 | 84, 3 |
| Awoda mit Hatnua | 63, 15 | 55, 17 |
| Jüdisches Heim mit Tkuma | 28, 1 | 20, 3 |
| Jüdisches Heim, Otzma, Tkuma, Yachad | 16, 9 | 15, 13 |

Insgesamt passt das Muster (in rund 60 % der Ereignisse zerbricht eine Liste), bei der arabischen Liste und bei Jüdisches Heim mit Tkuma ist es zu ruhig (echt zerbrach die arabische Liste in 3 von 5 Wahlen).

Ursache und Vorschlag (nicht gebaut, Entscheidung offen). Jede Partei vergleicht die Liste mit allein antreten. Die vier arabischen Parteien liegen allein an oder unter der Hürde (Hadash 3,9, Balad 2,8, Ra'am 2,4, Ta'al 1,6 %). Die Liste ist deshalb für jede viel wert, jeder Geber kann zahlen, und wer mehr verlangt, bekommt es. Aus demselben Grund verlangt nie einer die Spitze, ihr Wert wird mit der Chance gerechnet, allein über die Hürde zu kommen, bei Ta'al also mit fast 0. In echt verglichen sie nicht mit allein, sondern mit dem Paar (Hadash mit Ta'al, Ra'am mit Balad), das die Hürde auch schafft. Vorschlag, die Rückfallposition eines Mitglieds einer alten Liste ist die beste Teilliste der alten Partner, die die Hürde sicher schafft, nicht allein antreten. Das gilt dann für Summe, Wert der Spitze und die Prüfung der Geber. Erst damit können Egos (Typ des Chefs dreifach bei der Spitze) und Pokern greifen. Der Vergleich mit Teillisten allein war ohne den alten Schlüssel wirkungslos (v85).

## 33 Bonus für das Amt zwischen den Wahlen zur Hälfte (Entscheidung offen)

Abschnitt Wahl des Regierungschefs.

Alter Text

Strategisch gewählt wird nur im Wahlkampf (die 14 Wochen vor der Wahl), zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl.

Neuer Text

Im Wahlkampf (die 14 Wochen vor der Wahl) gilt der Bonus für das Amt voll, zwischen den Wahlen zur Hälfte (S). Echte Umfragen zeigen einen Teil des Zuschlags schon vorher. Beim Ereignis Listen rechnen die Parteien deshalb nur noch die andere Hälfte hoch.

Warum und Eichung. Der Likud lag zwischen den Wahlen etwa 8 Punkte unter seinem Wahlergebnis und war beim Ereignis Listen in 33 von 87 Fällen nicht Erster (v83). Echte Umfragen 2016 bis 2018 für den Likud, 15 Umfragen von September 2016 bis Januar 2018, 22 bis 31 Sitze, Mittel 25,7 (Ü Times of Israel, Globes, Jerusalem Post, Israel Hayom, Liste der Umfragen bei Wikipedia), bei 30 Sitzen in der Wahl 2015. Yesh Atid lag von September 2016 bis Ende 2017 in vielen davon vorn. Im Spiel mit der Hälfte (v91) liegt der Likud in den öffentlichen Umfragen von 2016 bis Mitte 2018 im Mittel bei 26,8 Sitzen (Zehntel 22,4 und 31,3) und führt in 67 % der Umfragen. Die Hälfte passt, ein zweiter Wert wurde nicht probiert.

Folgen v91 gegen v90. Likud beim Ereignis Listen nicht Erster in 19 von 92 Fällen (v83 33 von 87), Likud auf einer Liste in 15 von 92 Wahlen 2019 bis 2022.

## 34 Austritt, wer gründen kann, wägt die Alternative gegen die eigene Partei ab (Entscheidung offen)

Abschnitt Typen, Tabelle Austritt mit Alternative. Neuer Satz.

Neuer Text

Wer selbst gründen kann, wägt die beste Alternative gegen die eigene Partei ab wie beim Anwerben (Punkt 16). Ist ihm die eigene Partei mehr wert, tritt er aus, um zu gründen, und wechselt nicht.

Warum. Gesucht war, warum es kaum neue Parteien gibt. Die Änderung O2 ist nicht die Ursache.

| Prüfung | Ergebnis |
| --- | --- |
| Abspaltungen je Lauf in den gespeicherten Tests | v62 bis v67 Mitte 3 bis 5, ab v68 Mitte 0 bis 1. Der Bruch ist v68 (Druck gegen Kosten bei den eigenen Gruppen, gewollt, damit der Likud nicht zerfällt), nicht O2 (4. Dezember, vor v62) |
| v75 gegen v88 bis April 2019 | Abspaltungen 3 gegen 3, Gründungen 20 gegen 17 (je 36 Läufe). Kein Unterschied |
| Parteilose ohne Amt Ende 2018 (2 Läufe) | 4 und 12, davon Bekanntheit ab 60 je 2 (Barak, Gantz, Erdan), ab 40 je 4 und 5 |
| Schwelle 40 statt 60 | bringt in beiden Läufen keinen zusätzlichen Gründer. Der Wert einer eigenen Partei hängt an der Chance auf die Hürde aus Bekanntheit und Ansehen (3 mal Bekanntheit plus 2 mal Ansehen, unter 250 gleich 0), wer unter 60 liegt, kommt dort auf 0 |
| Groll gegen die eigene Partei | reicht. In einem Lauf erreichen bis Ende 2018 8 von 74 Politikern ihre Schwelle für den Austritt, 4 davon ohne Amt |
| Was die Bekannten dann tun | sie wechseln. Sa'ar (Bekanntheit 79 bis 86, eigene Partei 129 bis 156 wert) geht in 3 von 4 Läufen vom Likud zu Kulanu, Barkat zu Yisrael Beiteinu, Peretz zu Kulanu. Die Regel prüfte erst die Alternative und die Gründung nur, wenn es keine gab |

Mein früherer Satz „Abspaltungen stehen bei 0" war falsch gelesen, das Feld ist eine Zahl und steht im Mittel bei 0 bis 1 je Lauf.

Gemessen v89 gegen v86 (je 36 Läufe, ganzer Zeitraum). Gründungen 78 statt 57, Wechsel 913 statt 1.324. Neue Parteien, die allein mit mindestens 1,5 % antreten, weiter 0,08 je Wahl (vorher 0,05).

Zweite Ursache, nicht behoben (Entscheidung offen). Neue Parteien sind zu schwach. Von 94 Gründungen und Abspaltungen in v89 zieht 1 allein in die Knesset ein, 16 über eine gemeinsame Liste, 11 scheitern allein, 62 treten bei der nächsten Wahl nicht an (aufgelöst, verzichtet, angeschlossen). Die Partei Sa'ar startet in Lauf 11 bei 1,7 % und fällt in vier Wochen auf 0,7 %. Eine neue Partei hat weder Ausgangswert noch Bindung, und der Abzug an der Hürde drückt sie weiter. Der Gründer rechnet dagegen mit sicherem Einzug (Chance aus Bekanntheit und Ansehen). In echt holten neue Parteien bekannter Gründer 1,7 bis 14 % (Gesher 1,73, Zehut 2,73, Neue Rechte 3,22, Neue Hoffnung 4,7, Kulanu 7,5, Yesh Atid 2013 14,3 %). Vorschlag. Erstens rechnet der Gründer seine Chance mit der Probeumfrage, die es im Code schon gibt, statt aus Bekanntheit und Ansehen. Zweitens bekommt eine neue Partei einen Ausgangswert aus Bekanntheit und Ansehen ihres Gründers, geeicht an den sechs echten Fällen. Die Schwelle 60 kann dann fallen, weil die Abwägung entscheidet. Nicht gebaut, weil der Ausgangswert neuer Parteien eine neue Regel ist.

Nebenbefund. 25 bis 37 Parteiwechsel je Lauf in zwölf Jahren, darunter viele Quereinsteiger. In echt sind es deutlich weniger. Nicht untersucht.

## 35 Unsicherheit der Wähler an der Hürde 1,6 statt 1 Punkt (Entscheidung offen)

Abschnitt Wirksamkeit.

Alter Text

und ihrem Messfehler (S, im Test 1 Punkt)

Neuer Text

und einer Unsicherheit von 1,6 Punkten (S). Wie bei den Parteien steckt darin die Bewegung bis zur Wahl, nicht nur der Messfehler

Warum. Auftrag war, die Bewegung von Meretz vor der Startwahl 2015 in ihre Quellen zu zerlegen (36 Läufe je Zeile, Quelle abgeschaltet, Wahlabsicht in der Woche der Wahl).

| abgeschaltet | Meretz Mittel | Streuung | über der Hürde | Yachad über der Hürde |
| --- | --- | --- | --- | --- |
| nichts | 3,48 | 0,49 | 21 | 0 |
| Wirksamkeit an der Hürde | 4,25 | 0,22 | 36 | 34 |
| Bonus für das Amt | 3,53 | 0,41 | 25 | 0 |
| Wahlkampf und Werbung | 4,91 | 0,44 | 36 | 5 |
| Politiker (Personen) | 3,59 | 0,49 | 27 | 0 |
| Mobilisierung durch Politiker | 3,48 | 0,49 | 21 | 0 |
| alle sechs | 4,50 | 0,16 | 36 | 0 |

Die Streuung kommt fast ganz aus dem Abzug an der Hürde (0,49 mit, 0,22 ohne). Der Wahlkampf verschiebt das Mittel, das gleicht die Eichung aus, er streut aber kaum. Der Zufall am Wahltag steckt in dieser Messung nicht (siehe unten). Der Abzug mit 1 Punkt Unsicherheit ist bei 4 % so steil, dass eine Partei nicht bei 4 % stehen bleibt. Sinkt die Umfrage, steigt der Abzug, die Partei sinkt weiter. Meretz steht Mitte Februar bei 4,0 bis 4,3 % und landet in den verfolgten Läufen bei 3,2 bis 3,6 %. Das echte Ergebnis 3,93 % liegt genau auf der Kippe.

| Unsicherheit der Wähler | Meretz Mittel | Streuung | über der Hürde | Yachad über der Hürde |
| --- | --- | --- | --- | --- |
| 1,0 | 3,48 | 0,49 | 21 von 36 | 0 |
| 1,4 | 3,56 | 0,40 | 28 | 0 |
| 1,8 | 3,64 | 0,35 | 32 | 0 |

Gesetzt ist 1,6, der Wert, mit dem auch die Parteien bei 4 % rechnen (Punkt 30).

Messfehler meiner Auswertung, bitte beachten. Die Felder „Umfrage gegen Ergebnis" und „an der Hürde gescheitert" im Verlaufstest nehmen als Ergebnis die Wahlabsicht in der Woche der Wahl, ohne den Zufall am Wahltag. Die Eichung in Punkt 30 und 31 unterschätzt die Bewegung deshalb etwas. Offen, die Felder auf das gezählte Ergebnis umstellen.

## 36 Anzeige, alle drei Institute und ihr Schnitt (nur Oberfläche)

Zu Punkt 29, von Pascal entschieden. Im Umfragefenster werden alle drei Institute und ihr Schnitt angezeigt. Nichts gebaut, Punkt für die UI-Liste.

## 37 Geprüft, Messfehler bei der Bewegung je Partei nicht doppelt gezählt

Zu Punkt 31. Aus der Streuung der öffentlichen Umfragen wird deren eigener Messfehler abgezogen (Schnitt von 3 Instituten mit je 500 Befragten, bei 5 % etwa 0,8 Punkte), übrig bleibt die Bewegung. Der Messfehler der eigenen Umfrage der Partei (1.000 Befragte) kommt danach einmal dazu. Doppelt gezählt wird nichts. Ungenau bleibt der Abzug bei wenigen Terminen, deshalb gilt unter 8 Terminen der allgemeine Wert.


## 38 Fehler im Code, der Gründer einer neuen Partei zählte bei den Wählern nicht (nur Code)

Auftrag war, den Nutzen einer neuen Partei gegen den einer alten zu zerlegen (Skript uebergabe/diag/neue_partei_nutzen.py, Stand Ende 2018, Probepartei von Sa'ar mit Bekanntheit 65 und Ansehen 55).

| Größe | Stärke der neuen Partei |
| --- | --- |
| wie im Spiel vor der Berichtigung (Ausgangswert 0, keine Bindung, kein Abzug) | 4,58 % |
| Bekanntheit und Ansehen des Gründers geändert (30 und 30 bis 99 und 90) | immer 4,58 % |
| mit vollem Abzug an der Hürde (0,4) | 2,56 % |
| mit halbem Abzug (0,2) | 3,40 % |
| Ausgangswert 0,5, 1,0, 1,5 | 9,7, 18,8, 28,6 % |
| als Abspaltung mit halber Bindung der Mutterpartei in den Zielmilieus | 12,1 % |

Zum Vergleich die Ausgangswerte der alten Parteien Ende 2018 (seit 2015 einmal halbiert), von Meretz +1,0 und Awoda +0,6 bis UTJ −1,1, der Likud bei −0,6. Der Ausgangswert ist also nicht der Grund, die meisten alten Parteien liegen unter 0.

Ursache war ein Fehler. Der Spitzenkandidat einer Partei zählt mit dem für 2015 geeichten Wert plus seiner Veränderung seit dem Start, solange der Chef derselbe ist. Bei einer Partei, die erst im Spiel entsteht, galt ihr Gründer als Chef von 2015, mit dem Ersatzwert Bekanntheit 20, Ansehen 50 und ohne Milieu. Seine Bekanntheit, sein Ansehen und „einer von uns" zählten bei keiner neuen Partei. Berichtigt (kern/waehler.py, _aktuell), der geeichte Wert gilt nur für Parteien von 2015. Dieselbe Lücke hatte die Probeumfrage.

| Gründer nach der Berichtigung | Stärke ohne Abzug |
| --- | --- |
| Bekanntheit 30, Ansehen 30 | 4,3 % |
| 65 und 30 | 3,9 % |
| 65 und 55 (Sa'ar in diesem Lauf) | 5,4 % |
| 65 und 90 | 8,2 % |
| 99 und 90 | 11,0 % |

Das deckt die echten Fälle (1,7 bis 14 %) in der Größenordnung. Zweite Bremse bleibt der Abzug an der Hürde, mit vollem Abzug fällt Sa'ar von 5,4 auf 3,0 %.

Gemessen v93 gegen v89 (je 36 Läufe). Von den neuen Parteien ziehen bei der nächsten Wahl 4 allein ein (4 bis 7 Sitze, vorher 1), 23 über eine gemeinsame Liste (vorher 16), 8 scheitern allein, 57 treten nicht an (vorher 62). Bänder 6 Werte außerhalb.

## 39 Gründung, Chance auf die Hürde aus einer eigenen Umfrage, Schwelle 40 (Schwelle Entscheidung offen)

Abschnitt Gründung durch Parteilose, Zeile Bedingung.

Alter Text

Bekanntheit ab 60 (Startwert)

Neuer Text

Bekanntheit ab 40 (S)

Zeile Abwägung, ohne Änderung im Doc. Der Code folgt ihr jetzt. Die Chance auf die Hürde kam aus einer Übergangsformel (3 mal Bekanntheit plus 2 mal Ansehen, minus 250, durch 150), unter Bekanntheit 60 und Ansehen 35 immer 0. Jetzt rechnet der mögliche Gründer eine Probeumfrage (das Wählermodell kurz mit seiner Partei an seiner Position und ihm als Kandidaten, danach zurück), mit dem Messfehler seiner eigenen Umfrage (1.000 Befragte) und der Unsicherheit der Parteien (Messfehler und 1,3 Punkte Bewegung). Je Politiker höchstens alle 8 Wochen neu (Ü). Dasselbe gilt für „kann gründen" beim Austritt, beim Anwerben und beim Eintritt.

Zahlen dazu in der Problemliste, Nachtrag 9 (v94).

## 40 Geprüft, Nebenwirkung der Unsicherheit der Wähler von 1,6 Punkten (zu Punkt 35)

Anteil der Stimmen für Listen unter der Hürde je Wahl, 2016 bis 2022, mit den sonstigen Listen.

| | Mittel | Mitte | Zehntel |
| --- | --- | --- | --- |
| Spiel mit 1,0 Punkt (Vergleichslauf zu v93, 117 Wahlen) | 2,6 % | 2,0 % | 1,6 bis 4,8 % |
| Spiel mit 1,6 Punkten (v93, 131 Wahlen) | 2,9 % | 2,0 % | 1,6 bis 5,2 % |
| echt | etwa 4,5 % | | April 2019 etwa 8,5 %, September 2019 etwa 2,9 %, 2020 und 2021 niedrig, 2022 8,8 % (Ü Taub Center, IDI, Israel Hayom) |

Für 2015 liegt das Spiel bei 5,1 % (echt gut 5,5 %, Ü Times of Israel). Der flachere Abzug lässt kaum mehr Stimmen unter der Hürde, das Spiel bleibt in beiden Fällen unter den echten Werten. Grund sind die fehlenden kleinen Parteien, nicht der Abzug.

Berichtigung zu Punkt 35. Im vollen Verlaufstest zieht Meretz 2015 mit 1,6 Punkten in 18 von 36 Läufen ein, mit 1,0 in 17. Der Gewinn aus der kurzen Messung (28 bis 32 von 36) hat sich nicht bestätigt, sie rechnete ohne den Zufall am Wahltag und mehrere Läufe in einem Prozess. 1,6 bleibt gesetzt, weil es zu den Parteien passt und nicht schadet. Entscheidung offen.


## 41 Anklage gegen den Chef des Verhandlers, wer außerhalb seines Lagers steht (zu Punkt 21, Entscheidung offen)

Abschnitt wie Punkt 21.

Alter Text (aus Punkt 21)

zieht jede Partei außerhalb seines Lagers 30 ab

Neuer Text

zieht jede Partei 30 ab, die nach den Milieus nicht zu seinem Lager gehört, die selbst der andere Kandidat ist oder die dem anderen Kandidaten näher steht als ihm (Beziehungswert)

Warum. Gemessen v95 (36 Läufe). Gegen Netanyahu wird in 33 Läufen ermittelt, Anklage in 23, vor 2022 in 14. In den drei Jahren nach der Anklage gibt es 1 bis 4 Wahlen, Mitte 2 (echt 4 bis 5). Der Likud führt 25 von 28 Regierungen dieser Zeit, 20 davon mit Zionistischer Union, Awoda oder Yesh Atid. Der Abzug griff bei ihnen nie. Das Lager wird nach den Milieus gerechnet, und danach zählen Zionistische Union (+0,31) und Yesh Atid zum Lager des Likud, außerhalb stehen nur Meretz und die Vereinte Liste.

Gemessen v96. Der Likud führt nach einer Anklage noch 17 Regierungen, 8 davon mit Mitte-links (vorher 20), 9 führt eine andere Partei (vorher 3), 3 mal kommt keine Regierung zustande (vorher 0). Die Zahl der Wahlen in den drei Jahren danach bleibt bei Mitte 2. Die Regel wirkt jetzt, wie sie gemeint war, die Häufung der Wahlen erklärt sie aber nicht. Im Spiel entsteht dann eine Regierung ohne den Likud (wie in echt erst 2021).


## 42 Alte Listen, Rückfallposition ist die beste Teilliste (zu Punkt 32, von Pascal entschieden)

Abschnitt Ereignis Listen, Zeile Angebote, neuer Satz nach Punkt 32.

Neuer Text

Ein Mitglied einer alten Liste vergleicht sie nicht mit allein antreten, sondern mit der besten Teilliste der alten Partner. Eine Teilliste zählt, wenn sie die Hürde sicher schafft (Chance zu scheitern bis 5 %), keines ihrer Mitglieder gegen allein antreten verliert und jedes ihrer Mitglieder mit ihr mindestens so gut fährt wie mit der alten Liste. Wer die Teilliste anführen würde, auf der alten Liste aber nicht vorn steht, rechnet den Wert der Spitze dazu (20 mal Chance der Teilliste auf die Hürde, beim Egoisten dreifach). Das gilt für alle alten Listen.

Gemessen v98 (36 Läufe, Ereignisse Listen 2019 bis 2022).

| alte Liste | gehalten | zerbrochen |
| --- | --- | --- |
| Vereinte Liste (alle vier) | 1 | 42 |
| Balad, Ra'am, Ta'al | 12 | 19 |
| Awoda mit Hatnua | 51 | 11 |
| Jüdisches Heim mit Tkuma | 36 | 0 |
| Jüdisches Heim, Otzma, Tkuma, Yachad | 0 | 25 |
| Otzma mit Yachad | 17 | 3 |
| Kulanu mit Likud | 8 | 0 |

Die Zählung zeigt nur die erste Prüfung der alten Liste. In den Runden danach finden die Parteien oft wieder zusammen. Am Wahltag stehen die vier arabischen Parteien 2019a in 14, 2021 in 13 und 2022 in 12 von 36 Läufen auf einer Liste (in echt in 2 von 5 Wahlen). Getrennt tritt meist Hadash allein gegen Balad, Ra'am und Ta'al an, nicht wie in echt in zwei Paaren. Arabische Sitze 2019a Mitte 13 statt 15 (echt 10), 2022 im Band. Die Liste aus Jüdischem Heim, Otzma, Tkuma und Yachad zerbricht bei jeder Prüfung, das ist zu oft (in echt verließ Otzma sie 2019 einmal). Entscheidung offen, ob eine Liste, die gerade erst entstanden ist, einen Bonus fürs Halten bekommen soll.

Ohne die Bedingung, dass alle Mitglieder der Teilliste mitgehen (v97), war das Bild fast gleich (47 zu 1).

## 43 Rettung an der Hürde (Vorschlag von Pascal und dem anderen Claude, Entscheidung offen)

Abschnitt Wirksamkeit, neue Zeile.

Neuer Text

| Rettung | Wähler, für die die Partei in Frage kommt (Vorauswahl, Verhältnis zum Milieu mindestens 0), geben einer Partei an der Hürde einen Bonus von 1,2 mal Chance zu scheitern mal (1 minus Chance zu scheitern) (S). Am größten bei 50 %, klein bei sicher drin oder hoffnungslos. Der Abzug bleibt. Die Chance zu scheitern rechnen die Wähler über die öffentlichen Umfragen der letzten 4 Termine, zwischen den Wahlen sind das 4 Monate, im Wahlkampf 4 Wochen (S) |

Im Code. Die Eichung der Startwahl rechnet die Rettung mit. Der Bonus für das Amt bleibt bei 3 Terminen.

Eichung an der Startwahl 2015 (36 Läufe je Zeile, gezähltes Ergebnis mit Zufall am Wahltag).

| Stärke k, Unsicherheit der Wähler | Meretz Mittel | Streuung | Meretz drin | Yachad drin |
| --- | --- | --- | --- | --- |
| 0 und 1,6 | 3,33 | 0,83 | 18 | 3 |
| 1,0 und 1,6 | 3,65 | 0,88 | 22 | 2 |
| 1,6 und 1,6 | 3,74 | 0,84 | 23 | 2 |
| 1,2 und 1,0 | 3,74 | 0,89 | 21 | 0 |

Die Streuung von 0,8 bis 0,9 Punkten kommt jetzt vom Zufall am Wahltag (Doc, je Liste 0,1 auf den Nutzen, gemeinsamer Wurf auf der Achse Sicherheit). Ohne ihn lag sie bei 0,5. Mehr als etwa zwei Drittel der Läufe kann Meretz mit 3,93 % bei dieser Streuung nicht schaffen.

Voller Test v99 (k 1,2, Wähler 1,6) gegen v94 bis v98.

| Ziel | vorher | v99 | echt |
| --- | --- | --- | --- |
| Meretz 2015 mit Sitzen | 17 bis 18 von 36 | 22 | drin |
| allein gescheitert mit 1,5 bis 3,25 % je Wahl 2016 bis 2022 | 0,13 bis 0,17 | 0,13 | 1,2 |
| Stimmen unter der Hürde je Wahl 2016 bis 2022 | 2,6 bis 3,0 % | 2,6 % | etwa 4,5 % |
| neue Parteien, die allein einziehen | 7 | 11 (allein gescheitert 2) | |

Das erste Ziel wird erreicht, die beiden anderen nicht. Die Rettung senkt das Scheitern, sie kann es nicht erhöhen. Dass im Spiel zu wenige Parteien knapp scheitern, liegt weiter daran, dass zu wenige kleine Parteien antreten (Punkt 46).

Unsicherheit der Wähler. Bleibt bei 1,6 (Entscheidung offen). Mit 1,0 ist das Bild bei der Startwahl fast gleich (Meretz 21 statt 22 bis 23).

## 44 Bewegung bis zur Wahl mit dem gezählten Ergebnis, ohne Änderung (zu Punkt 30 und 31, Entscheidung offen)

Mit dem gezählten Ergebnis und der Rettung (v99) schätzen die Parteien ihr Risiko im mittleren Bereich zu hoch und ganz oben zu niedrig.

| gerechnet | Fälle | gescheitert |
| --- | --- | --- |
| 2 bis 10 % (Mittel 5) | 346 | 2 % |
| 10 bis 20 % (Mittel 14) | 126 | 6 % |
| 20 bis 35 % (Mittel 26) | 39 | 13 % |
| 35 bis 60 % (Mittel 46) | 39 | 38 % |
| 60 bis 90 % (Mittel 76) | 35 | 91 % |

Grund ist die Rettung. Parteien mit einer eigenen Umfrage von 3,25 bis 5 % landen im Mittel 0,9 Punkte höher, unter 3,25 % 0,3 Punkte tiefer. Die Streuung selbst passt (1,2 bis 1,8 Punkte gegen die eigene Umfrage, 1,5 gegen die wahre bei 3,25 bis 5 %).

Versuch, die Parteien rechnen die Rettung in ihr erwartetes Ergebnis ein (aus v99 abgeleitet). Zurückgenommen, der Listentest 2015 wurde rot. Mit der eingerechneten Rettung bilden die arabischen Parteien oder Jüdisches Heim und Tkuma 2015 nicht mehr in allen 300 Läufen eine Liste. In echt taten sie es, obwohl die Hürde gerade erst angehoben war. Die Parteien bleiben also vorsichtiger, als es im Nachhinein nötig war. Entscheidung offen, ob das so bleiben soll. Mein Vorschlag, ja.

## 45 Stimmen für eine gescheiterte Liste bauen keine Bindung auf (Entscheidung offen)

Abschnitt Parteiidentifikation, Regel für die Bindung nach der Wahl. Neuer Satz.

Neuer Text

Scheitert eine Liste an der Hürde, zählen ihre Stimmen bei ihren Parteien nicht für die Bindung, ihr Ziel ist dann 0.

Warum. Auftrag war, Yachads Anteil bei den Ultraorthodoxen zu zerlegen (Skript uebergabe/diag/yachad_haredim.py, Lauf 4).

| Zeitpunkt | Bindung Yachad, Shas, UTJ | Stimmen der Ultraorthodoxen in Tausend | Abzug an der Hürde Yachad |
| --- | --- | --- | --- |
| Wahl 2015 | 0,21, 0,69, 1,00 | 50, 136, 211 | −0,28 |
| Ende 2016 | 0,20, 0,67, 0,98 | 58, 139, 223 | −0,25 |
| Ende 2018 | 0,20, 0,64, 0,93 | 65, 151, 235 | −0,12 |
| Wahl 2019 (Yachad auf der Liste des Jüdischen Heims) | 0,22, 0,63, 0,93 | 67, 158, 240 | 0 |

Yachad hält etwa 13 bis 15 % der ultraorthodoxen Stimmen (nicht ein Viertel, das stand in einem späteren Jahr eines anderen Laufs). Sein Anteil besteht aus der Bindung von 0,2, die nach dem Scheitern 2015 nicht sinkt. Die Regel rückt die Bindung ein Viertel auf den Stimmenanteil zu, gleich ob die Liste einzieht. Der Abzug an der Hürde fällt weg, sobald Yachad auf einer sicheren Liste steht. Die Rabbiner-Regel hält die Wähler nicht fest, sie macht Yachad nur wählbar. Mit einem Ausgangswert von −1,05 liegt Yachad unter Shas (−0,56).

Gemessen v100 gegen v99. Ultraorthodoxe Stimmen für Listen mit Yachad am Ende des Laufs Mitte 70 statt 85 Tausend, Haredim 2019a Mitte 14,5 statt 14 (im Band), 2022 weiter 15 (echt 18). Die Wirkung ist klein, weil die Bindung je Wahl nur ein Viertel nachgibt und Yachad danach meist auf einer Liste mit Sitzen steht. Der Rest der Lücke bei den Haredim 2022 ist damit nicht erklärt.

## 46 Ohne Änderung, Auslöser Platz 1 mit der Hochrechnung (getestet v101, zurückgenommen)

Zu Punkt 25. In v99 hat von 1.380 Auslösern keiner den Grund Platz 1 (Hürde 1.140, Nähe 240). Versuch, die Parteien prüfen „die Liste würde die größte" mit ihrer Hochrechnung statt mit der rohen Umfrage. Ergebnis v101, wieder kein einziger Fall (Hürde 1.150, Nähe 229), alle Bänder wie v100, dazu 0,6 Minuten mehr Laufzeit. Zurückgenommen.

Stand der Mitte. Die größte Mitteliste 2019 bis 2020 ist fast immer Awoda mit Hatnua (75 von 108 Fällen in v99), Mitte 22 bis 23 Sitze, über 25 Sitze in 26 bis 28 von 108 Fällen, über 30 in 5 von 108. In echt entstand Blau-Weiß aus drei Parteien, deren Summe in den ersten gemeinsamen Umfragen vor dem Likud lag. Im Spiel wird paarweise geprüft, und ein Paar aus der Mitte liegt fast nie vor dem Likud. Vorschlag (nicht gebaut, Entscheidung offen), der Auslöser Platz 1 gilt auch für eine Liste aus drei Parteien, die zusammen vorn läge.


## 47 Wert der Eigenständigkeit, Abwägung statt fester Auflösung (von Pascal entschieden, Zahlen S)

Abschnitt Ebenen der Listen, Zeile Knesset.

Alter Text

Liegt eine Computerpartei dagegen klar unter der Hürde (Chance zu scheitern ab 80 %, S) und hat nach den 3 Runden weder Liste noch Anschluss, Fusion oder Verzicht gegen Zusage, löst sie sich auf, statt anzutreten (siehe Dynamisches Parteiensystem).

Neuer Text

Liegt eine Computerpartei dagegen klar unter der Hürde (Chance zu scheitern ab 80 %, S) und hat nach den 3 Runden weder Liste noch Anschluss, Fusion oder Verzicht gegen Zusage, wägt sie ab. Antreten bringt die Chance über die Hürde (20 mal Chance mal Ämtergewicht) plus den Wert der Eigenständigkeit, dagegen stehen die Kosten des Wahlkampfs (15 Punkte, doppelt, wenn die Kasse im Minus ist, S). Ist das über 0, tritt sie an, sonst löst sie sich auf. Vorbilder sind Otzma im September 2019 und das Jüdische Heim 2022.

Abschnitt Dynamisches Parteiensystem, Anschluss und Fusion, neuer Satz.

Neuer Text

Wer sich anschließt, fusioniert oder auflöst, zahlt den Wert der Eigenständigkeit, 10 plus 40 mal die stärkste Bindung eines Milieus an die Partei, mal dem Typ des Chefs (Egoist, Volkstribun und Überzeugter 1,5, Karrierist 0,5, sonst 1, S). Beim Anschluss zahlt ihn die Partei, die sich anschließt, bei der Fusion die kleinere ganz und die größere, die ihren Namen behält, zur Hälfte (S). Gemeinsame Liste und Verzicht für eine Wahl kosten ihn nicht.

Befund des anderen Claude nachgeprüft, er stimmt. Die Summe für Anschluss und Fusion ist die einer gemeinsamen Liste plus Zusage, allein antreten war beim Verzicht nur 20 mal die Chance über die Hürde wert.

Meretz. Eine Version, ab der es schlechter wurde, gibt es nicht. Eigenständig blieb Meretz bis 2022 schon vorher nur in 5 bis 12 von 36 Läufen (v80 5, v81 12, v88 8, v94 1, v100 0), der Rest war Verzicht (14 bis 28) und Anschluss an Hatnua oder Awoda (6 bis 18). In Lauf 0 zieht Meretz 2015 ein, fällt nach einer zweiten Wahl im Oktober 2015 von 4,1 auf 2,4 % und schließt sich Anfang 2016 Hatnua an.

Gemessen v102 und v104 gegen v100.

| | v100 | v102 | v104 |
| --- | --- | --- | --- |
| Meretz schließt sich an oder fusioniert bis 2022 | 18 | 0 | 2 |
| Meretz verzichtet mindestens einmal gegen eine Zusage | 18 | 29 | 31 |
| Meretz bleibt ganz eigenständig | 0 | 7 | 3 |
| allein gescheitert mit 1,5 bis 3,25 % je Wahl | 0,13 | 0,09 | 0,06 |
| Stimmen unter der Hürde je Wahl 2016 bis 2022 | 2,6 % | 2,7 % | 2,8 % |

Meretz verschwindet nicht mehr, steht aber meist klar unter der Hürde und verzichtet dann gegen eine Zusage von Awoda (Ministeramt und sichere Plätze auf deren Liste, die Partei besteht weiter). Das entspricht in echt am ehesten den gemeinsamen Listen von 2019 und 2020. Der Test zählt den Verzicht als „aufgegangen" (2019a 21 bis 25 von 36). Meretz sinkt, weil sein Ausgangswert (+1,0, der höchste aller Parteien) sich je Wahl halbiert und das Modell ohne ihn nur etwa die Hälfte der Stimmen erklärt (Problemliste Punkt 25 aus v3). Entscheidung offen, ob der Verzicht mit sicheren Plätzen im Test als gemeinsame Liste zählen soll.

Die beiden anderen Ziele werden nicht erreicht. Wer klar unter der Hürde liegt, bekommt meist ein Angebot zum Verzicht und nimmt es.

## 48 Zufall am Wahltag, Wurf je Liste 0,08 statt 0,1 und Wurf auf die Beteiligung berichtigt (Entscheidung offen)

Abschnitt Zufall am Wahltag, Tabelle.

Alter Text

| je Liste auf den Nutzen | Streuung 0,1 (S) | etwa 1 Sitz je Liste |

Neuer Text

| je Liste auf den Nutzen | Streuung 0,08 (S) | zusammen mit den beiden anderen Würfen etwa 0,6 Punkte bei einer Liste von 4 %. Die Abweichung echter Umfragen vom Ergebnis (etwa 1 Sitz) enthält auch den Fehler der Umfragen, im Spiel ist die wahre Wahlabsicht bekannt |

Gemessen (Skript uebergabe/diag/wahltag_wuerfe.py, Stand vor der Wahl 2015, je Variante 150 Zählungen, Streuung in Punkten).

| Liste | Anteil | alle Würfe vorher | nur Liste 0,1 | nur Sicherheit | alle Würfe jetzt | nur Liste 0,08 | nur Beteiligung |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Likud | 22,9 % | 1,84 | 1,59 | 1,12 | 1,68 | 1,27 | 0,46 |
| Zionistische Union | 19,7 % | 1,85 | 1,22 | 0,93 | 1,64 | 0,98 | 0,36 |
| Vereinte Liste | 10,7 % | 0,06 | 0,05 | 0,03 | 0,40 | 0,04 | 0,37 |
| Yesh Atid | 8,1 % | 1,07 | 1,05 | 0,07 | 0,86 | 0,84 | 0,11 |
| Kulanu | 7,7 % | 1,03 | 1,00 | 0,28 | 0,84 | 0,80 | 0,09 |
| Jüdisches Heim | 6,9 % | 0,63 | 0,61 | 0,14 | 0,56 | 0,49 | 0,24 |
| Shas | 5,8 % | 0,56 | 0,50 | 0,13 | 0,48 | 0,40 | 0,10 |
| Yisrael Beiteinu | 5,2 % | 0,53 | 0,32 | 0,36 | 0,53 | 0,26 | 0,17 |
| UTJ | 4,9 % | 0,03 | 0,03 | 0,01 | 0,15 | 0,02 | 0,14 |
| Meretz | 3,8 % | 0,68 | 0,57 | 0,35 | 0,59 | 0,45 | 0,11 |
| Yachad | 2,6 % | 0,34 | 0,32 | 0,14 | 0,30 | 0,26 | 0,06 |

Befunde. Der Verdacht stimmt für die mittleren Listen, Yesh Atid und Kulanu lagen bei gut 1 Punkt. Der Wurf auf der Achse Sicherheit trifft die großen Listen und Meretz, Otzma ist in dieser Messung nicht eigens ausgewiesen. Im Verlauf (v102, alle Wahlen) lag die Streuung durch den Wahltag bei 0,69 Punkten für Listen von 2 bis 5 %, 0,77 für 5 bis 9 %, 1,23 für 9 bis 15 % und 1,52 darüber.

Fehler im Code. Der Wurf auf die Beteiligung (5 % je Milieu) lief ins Leere, seit die Beteiligung ohne den alten Faktor gerechnet wird (v338, Lücke 229), Streuung 0,00 bei allen Listen. Berichtigt, er wirkt jetzt direkt auf die Beteiligung des Milieus. Ohne ihn konnte es keine Überraschung wie die arabische Beteiligung 2026 geben.

## 49 Listen der Wahl 2013 im Listentest 2015 (nur Code), Rettung weiter nicht eingerechnet (zu Punkt 44, Entscheidung offen)

Auftrag war, die Liste zu finden, die 2015 falsch herauskommt, wenn die Parteien die Rettung einrechnen. Es ist Jüdisches Heim mit Tkuma. Tkuma steht im Test bei 3,6 % (die 18 Sitze des Jüdischen Heims in den Umfragen 6 zu 2 geteilt, S), erwartet mit der Rettung 4,5 % und rechnet mit 21 % Chance zu scheitern, knapp an der Schwelle des Auslösers Hürde (20 %). In 48 von 120 Läufen blieb Tkuma allein.

Ursache 1, berichtigt. Der Test bildete die Listen 2015 aus dem Nichts, ohne die Listen der Wahl 2013 als erstes Angebot (Doc Ereignis Listen). Das Jüdische Heim trat 2013 mit Tkuma an, Ra'am mit Ta'al. Jetzt gehen beide als alte Listen in die Listenbildung 2015 (kern/listen.py).

Ursache 2, nicht berichtigt. Auch als alte Liste verlässt Tkuma das Jüdische Heim mit eingerechneter Rettung in 9 von 60 Läufen. Seine Summe für die Liste ist dann −4 (allein käme es durch, auf der Liste gibt es die Spitze ab), der verdeckte Wert entscheidet. Der Test verlangt 300 von 300. Ich habe ihn nicht gelockert und die Rettung deshalb weiter nicht eingerechnet. Die Parteien schätzen mittleres Risiko damit weiter zu hoch (Punkt 44). Entscheidung offen. Entweder der Test verlangt die Liste nur meistens (Tkuma verhandelte im Dezember 2014 auch mit Yishai, Ü fehlt, aus dem Gedächtnis), oder Tkumas Wert im Test wird belegt statt gesetzt.

## 50 Lager im Regierungswillen (Entscheidung offen)

Abschnitt Koalitionsverhandlungen, Tabelle Regierungswille, Zeile Lager.

Alter Text

Verhandler im eigenen Lager +10, sonst −10

Neuer Text

Verhandler im eigenen Lager +10, sonst −10. Nicht im eigenen Lager steht der Verhandler auch für eine Partei, die selbst der andere Kandidat ist oder dem anderen Kandidaten näher steht als ihm (Beziehungswert)

Punkt 41 (Anklage) nutzt dieselbe Abgrenzung.

Messung der Ursache (v101, Regierungen 2019 bis 2022). Von 64 Regierungen des Likud enthalten 40 Zionistische Union, Awoda, Yesh Atid, Hatnua oder Meretz. In allen 40 hatte das rechte Lager mit Kulanu und Yisrael Beiteinu zusammen 61 Sitze, der Likud nahm also Mitte-links, obwohl er sie nicht brauchte. In 9 der 40 war der Partner die zweitgrößte Liste. Im Doc kostet eine Regierung über die Lagergrenze 20 Punkte Regierungswillen (+10 gegen −10) und den Ärger der Wähler über Partner, dazu Empörung nur bei verhassten Parteien. Der Code setzt das um, rechnet das Lager aber nach den Milieus, und danach zählen Zionistische Union (+0,31) und Yesh Atid zum Lager des Likud. Sie bekamen +10. Eine Strafe der Wähler für den Eintritt in die Regierung des Gegners (Blau-Weiß nach 2020) sieht das Doc nicht vor.

Die Zerlegung der Summe in Ämter, Inhalte, Beziehung und Groll je Verhandlung habe ich nicht gemacht, nur die Messung oben und das Lesen von Doc und Code.

Gemessen v104 gegen v101.

| | v101 | v104 |
| --- | --- | --- |
| Regierungsbildungen 2019 bis 2022 | 94 | 118 |
| davon ohne Ergebnis, Neuwahl | 9 | 21 |
| im ersten Versuch (von den gelungenen) | 61 von 85 | 63 von 97 |
| Likud mit Mitte-links (von den Regierungen des Likud) | 40 von 64 | 34 von 85 |
| Wahlen 2019 bis 2022, Mitte | 2 | 3, im Band (neun Läufe mit 5 bis 8) |
| Wahlen 2015 bis 2026, Mitte | 8 | 10 (echt 7) |

Die Häufung 2019 bis 2022 ist erstmals im Band, dafür gibt es über den ganzen Zeitraum zu viele Wahlen. Entscheidung offen.

## 51 Ohne Änderung, Auslöser Platz 1 für drei Parteien (getestet v103, zurückgenommen)

Gebaut wie beauftragt (ein Paar hat den Auslöser auch, wenn es mit einem Dritten im Lager aller die größte Liste würde). In v103 hat von 1.924 Auslösern keiner den Grund Platz 1, ein Lauf mit Zähler bestätigt, dass er auch bei nicht zustande gekommenen Listen nie greift (9.137 mal kein Auslöser, 1.278 Hürde, 261 Nähe). Ursache ist die Bedingung des Gesprächs. An einem Listenereignis (Lauf 3, Januar 2019, Likud 22,6 %, Awoda 12,8 %) lägen Awoda, Kulanu und Hatnua zusammen mit 63 % Chance vorn, sie reden aber nicht miteinander (Abstand auf einer Kernachse über 25). Dasselbe gilt für alle geprüften Dreier der Mitte. Blau-Weiß (Gantz, Lapid, Ya'alon) wäre im Spiel am selben Fenster gescheitert. Mittepartei über 30 Sitze 2 von 36, rechts keine Liste über Platz 1 (die großen rechten Listen entstehen über Nähe und Hürde, Likud mit Jüdischem Heim und Tkuma bis 40 Sitze).

Zurückgenommen, weil wirkungslos und der Lauf damit über 20 Minuten lag. Vorschlag (nicht gebaut, Entscheidung offen), für den Auslöser Platz 1 gilt ein weiteres Fenster für das Gespräch (50 statt 25 Punkte) oder gar keines, die Kosten der Inhalte stehen ohnehin in der Summe.

## 52 Geprüft, Rotation (ohne Änderung, Vorschlag)

Rotation im Amt des Ministerpräsidenten 1 bis 3 von 36 Läufen. Im Code (kern/vt/vtest.py, zugestehen) kommt sie nur als Gegenangebot in Frage, also wenn die Summe des Partners zwischen −15 und 0 liegt, als vierte Möglichkeit nach Ressort, Koalitionsgesetz und Gewicht, nur für Karrieristen, Egoisten und Strippenzieher und nur, wenn es ohne den Partner keine Mehrheit gibt. In echt verlangten sie der andere Kandidat (Gantz 2020) und der Königsmacher (Bennett 2021) als Preis für den Eintritt. Vorschlag (nicht gebaut, Entscheidung offen), der andere Kandidat verlangt die Rotation zuerst und nicht zuletzt, und für ihn gilt das Fenster des Gegenangebots wie bei den Listen (wenn es die Lücke schließen kann).

## 53 Ohne Änderung am Doc, Laufzeit des Verlaufstests (nur Code, v105)

Vier Stellen rechnen dasselbe schneller, das Ergebnis bleibt gleich (36 von 36 Läufen in v105 Zeichen für Zeichen wie v104). Anschluss und Fusion brechen ab, sobald die Summe der ersten Seite unter −15 liegt (kern/buendnis.py, pruefen). Die Unsicherheit je Liste wird beim Ereignis Listen einmal je Liste gerechnet statt je Vergleich (kern/vt/block3.py, bchance). Das Wählermodell merkt sich innerhalb eines Aufrufs von setze_listen Kandidaten, Verhältnisse und Geometrie (kern/modell.py, _TEIL). Der Ärger der Wähler eines Partners über eine Koalition wird je Lage einmal gerechnet (kern/vt/vtest.py, _AQ). Laufzeit 36 Läufe v103 21 Minuten, v105 15,5, v107 15,4.

## 54 Gemessen, Wahlen je Zeitraum und ihre Ursachen (ohne Änderung)

Stand v104, 36 Läufe.

| | 2015 bis 2018 | 2019 bis 2022 | 2023 bis 2026 | echt |
| --- | --- | --- | --- | --- |
| Wahlen je Lauf v101 | 1,28 | 2,39 | 3,25 | 1, 5, 1 |
| Wahlen je Lauf v104 | 0,9 | 3,3 | 4,0 | 1, 5, 1 |
| Austritte von Partnern je Lauf v104 | 0,7 | 2,7 | 3,3 | |

Ursachen der vorgezogenen Wahlen in v104 (alle Jahre, 277 Fälle). Auflösungsgesetz 170, keine Regierung nach der Wahl 62, Bestätigung der Regierung gescheitert 30, Auflösung durch den Ministerpräsidenten 8, Partner lässt die Koalition platzen 7. Am häufigsten treten Awoda, Shas und Jüdisches Heim aus. In 4 nachgerechneten Läufen stehen 2023 bis 2026 11 von 29 Regierungsständen ohne eigene Mehrheit da. Nach dem Doc zählt ohne Mehrheit der erwartete Verlust an Sitzen für keinen, der Anreiz zur Neuwahl ist dann beim Likud 100 bis 233, obwohl er Sitze verlieren würde. Die Zerlegung der Austritte steht in Punkt 60.

## 55 Gemessen, Abspaltungen (ohne Änderung)

Der Flügel spaltet sich ab, wenn der Groll einer Gruppe gegen die eigene Partei 80 erreicht. In zwei nachgerechneten Läufen (je 625 Wochen) liegt der höchste Gruppengroll irgendeiner Partei in 9 und 14 Wochen ab 80, in 145 und 223 Wochen ab 50. Der Abgang im Streit um die Richtung verlangt, dass die neue Partei mehr Sitze erwarten lässt als die alte. Im Spiel je Lauf etwa 1,3 bis 2 Gründungen nach einem Austritt, 0,3 Abspaltungen eines Flügels, 0,1 bis 0,2 Abgänge im Streit um die Richtung. Echt 2015 bis 2026 zähle ich 8 Gründungen durch Politiker, die eine bestehende Partei verließen (Zehut 2015 aus dem Likud, Gesher aus Yisrael Beiteinu, Neue Rechte 2018 aus dem Jüdischen Heim, Telem 2019 aus dem Likud, Derech Eretz 2020 aus Telem, Neue Hoffnung 2020 aus dem Likud, Tnufa 2020 aus Yesh Atid, Yashar 2025 aus dem Lager von Gantz). Die Liste ist von Hand gezählt und nicht an Quellen nachgeschlagen (S), zerbrochene gemeinsame Listen und Wechsel einzelner Abgeordneter zählen nicht mit. Das Spiel liegt mit zusammen etwa 2 bis 2,5 je Lauf bei einem Viertel bis einem Drittel davon. Die enge Stelle ist die Schwelle 80 beim Gruppengroll, nicht die Bedingung der Sitze. Vorschlag (nicht gebaut, Entscheidung offen), erst die Quellen des Gruppengrolls gegen die echten Fälle halten (Punkt 60 misst dieselben Größen für die Koalition), dann über die Schwelle reden.

## 56 Verzicht gegen Zusage, der Gebende rechnet mit (Entscheidung offen, v107)

Abschnitt Antreten oder verzichten, Zeile Knesset, und Abschnitt Verhandlungen zwischen Parteien, Zeile Zusage.

Alter Text

Liegt eine Partei klar unter der Hürde und macht ihr ein Partner aus dem eigenen Lager beim Ereignis Listen ein Angebot (Ministeramt, sichere Plätze für ihre Gruppen auf der Liste des Partners bei der nächsten Wahl, ein Gesetz), darf sie verzichten und besteht weiter.

Neuer Text

Liegt eine Partei klar unter der Hürde und macht ihr ein Partner aus dem eigenen Lager beim Ereignis Listen ein Angebot (Ministeramt, sichere Plätze für ihre Gruppen auf der Liste des Partners bei der nächsten Wahl, ein Gesetz), darf sie verzichten und besteht weiter. Der Partner bietet nur an, wenn seine eigene Rechnung über 0 bleibt. Er gewinnt die Wähler, die ohne die verzichtende Partei zu ihm kommen (Probeumfrage ohne sie), er gibt die sicheren Plätze nach der Stärke der verzichtenden Partei und das Ministeramt (20 mal Chance zu regieren mal sein Ämtergewicht), dazu der verdeckte Wert des Paars. Sitze zählen 5 je Sitz mal Inhaltsgewicht, 1,2 Sitze je Prozentpunkt.

Warum. Vorher gab im Code jeder Partner im Lager ohne eigene Rechnung, der Verzicht kostete nichts. Gemessen Ende 2018 geht ohne eine Partei etwa die Hälfte ihrer Wähler zum größten Nachbarn (Hatnua zu Awoda 58 %, Balad zu Hadash 50 %, Tkuma zum Jüdischen Heim 49 %, Otzma zu Tkuma 40 %). Der Gebende bekommt also die halbe Stärke und gibt Plätze für die ganze, er gibt nur noch bei gutem verdecktem Wert.

Gemessen v107 gegen v104. Listen, die allein mit 1 bis 3,25 % scheitern, 0,25 je Wahl (echt etwa 1,2). Stimmen für gescheiterte Listen ab 1 % 0,9 % je Wahl, echt im Mittel etwa 3,4 % (April 2019 7,7, September 2019 1,9, 2020 und 2021 0, 2022 7,3). Kritisch. Meretz steht im April 2019 in 21 von 36 Läufen ohne Sitz da (Grenze 9), davon der größte Teil über Verzicht. Nach der Entscheidung vom 6. Dezember zählt ein Verzicht mit sicheren Plätzen im Test als gemeinsame Liste, die Zahl wird in v109 neu gezählt.

## 57 Geprüft, Meretz hat im Modell keine Heimat (ohne Änderung, Vorschlag des anderen Claude gemessen und nicht übernommen)

Befund nachgeprüft (Start 2015, uebergabe/diag/zentrum_sicherheit.py). Anteil von Meretz an den Stimmen der Gruppe im Säkularen Zentrum, mit und ohne Ausgangswert aller Parteien.

| Gruppe | mit | ohne |
| --- | --- | --- |
| pragmatisch | 22,8 % | 16,1 % |
| prinzipientreu | 14,2 % | 8,4 % |
| kompromisslos | 3,0 % | 1,8 % |

Der Befund stimmt. Nach dem Doc (Abschnitt Gewichte) folgt die Stufe einer Achse aus ihren Punkten, Nebenachse ist eine Achse mit 20 bis 29 Punkten. Eine Nebenachse mit 15 Punkten gibt es dort nicht, der Vorschlag wäre also zugleich eine Änderung dieser Regel. Im Land steht Meretz mit vollem Ausgangswert (0,78) bei 4,14 %, mit halbem bei 2,60, mit einem Viertel bei 2,07, ohne bei 1,67 % (die anderen Parteien behalten ihren). Nach der ersten Wahl ist Meretz also schon unter der Hürde.

Gemessen, was helfen könnte (uebergabe/diag/zentrum_stufe.py, jeweils mit neu geeichter Startwahl, die Startwahl bleibt genau).

| Versuch | Ausgangswert Meretz nach der Eichung | Meretz ohne Ausgangswert | Urteil |
| --- | --- | --- | --- |
| Stand | 0,78 | 1,67 % | |
| Sicherheit im Zentrum Nebenachse, Gewicht 15 (Vorschlag) | 0,76 statt 0,68 im selben Vergleich | 1,45 statt 1,75 % | schlechter. Kompromisslose 12 auf 22 %, Pragmatische 21 auf 15,5 %, die Pragmatischen sind die größere Gruppe und rücken auf +12,5 |
| dasselbe mit Gewicht 20 | nicht neu geeicht | 1,34 % | schlechter, das Gewicht 15 ist nicht die Ursache |
| Schmerzgrenze der Wirtschaft für alle wie bei den Pragmatischen (mein Versuch, v109) | 0,68 | 1,75 % | ändert 3 Paare aus Gruppe und Partei, bringt 0,08 Punkte. Im Verlauf kein Gewinn (Meretz im April 2019 ohne Sitz v107 31, v109 32 von 36 nach gleicher Zählung). Zurückgenommen, bleibt als Testschalter |
| breitere Streuung der Wähler auf der Wirtschaft (0,2 und 0,3 der Spanne statt 0,11) | 0,90 und 0,91 | 1,47 und 1,45 % | schlechter |
| Meretz auf der Wirtschaft −40 oder −25 statt −55 (nur Messung) | 0,66 und 0,60 | 1,78 und 1,89 % | kaum besser |
| Meretz auf Wirtschaft und Sicherheit −40, also am Platz der Arbeitspartei (nur Messung) | 0,45 | 2,35 % | reicht auch nicht |
| Bindung von Meretz im Zentrum 1,0 statt 0,68 (nur Messung) | | 2,33 % | reicht auch nicht |

Ursache in einfachen Worten. Meretz liegt bei jeder Gruppe des Zentrums weiter weg als die Arbeitspartei. Für die Kompromisslosen des Zentrums ist der gewichtete Abstand zu Meretz 132 Tausend Punkte, zur Arbeitspartei 78 Tausend, davon kommen bei Meretz 72 Tausend aus der Wirtschaft (Meretz −55, das Zentrum steht dort in der Mitte seiner Spanne bei +5). Dazu hat die Arbeitspartei die volle Bindung und den bekannteren Kandidaten. Selbst am Platz der Arbeitspartei bliebe Meretz ohne Ausgangswert bei 2,35 %. Keine Achse und keine Stufe gibt Meretz eine eigene Wählergruppe, die Partei lebt 2015 vom Ausgangswert, und der halbiert sich je Wahl.

Entscheidung offen. Mein Vorschlag, die zurückgestellte Idee wieder aufnehmen und den Teil des Ausgangswerts, der bleibt (bei Meretz etwa 0,5 für 3,25 %), in Bindung umwandeln oder den Ausgangswert nicht bis 0 abklingen lassen. An Achsen, Stufen und Schmerzgrenzen liegt es nach dieser Messung nicht.

## 58 Gemessen, Gantz und die Mittepartei über 30 Sitze (ohne Änderung)

| Frage | Ergebnis |
| --- | --- |
| Gründet Gantz | v107 in 11 von 36 Läufen (2018 sechsmal, 2019 zweimal, später dreimal). In 12 nachgerechneten Läufen bis Ende 2019 (Stand v108) kein Mal, in 7 davon wirbt ihn 2018 eine Partei an (Arbeitspartei 3, Yesh Atid 3, Yisrael Beiteinu 1), in 4 bleibt er parteilos, in 1 stirbt er 2015 |
| Warum nicht öfter | gegründet wird nur im letzten Jahr vor einer Wahl, mit Chance 50 % im Jahr (S), höchstens 2 Gründungen je Wahlperiode. Sein Wert der Gründung liegt weit über der Schwelle (Egoist, Probeumfrage 4 bis 7 Sitze), die Bremse ist die Chance je Woche und das Abwerben davor |
| Wie stark | Probeumfrage 3,8 bis 7,0 Sitze, erste Wahl nach der Gründung Mitte 4,7 % (höchstens 8,0). Seine Bekanntheit sinkt ohne Amt von 80 auf 64 bis 75 |
| Mit Yesh Atid | Ende 2018 in einem Lauf nachgerechnet, allein 5,8 Sitze, auf einer Liste mit Yesh Atid 11,3 (im Wahlkampf 10,1), mit Yesh Atid und Kulanu 17,6 (15,1). Die Zionistische Union bleibt bei 19 bis 22, der Likud bei 33 bis 39. Echt Blau-Weiß 35, Arbeitspartei 6 |
| Abstand zu Yesh Atid | Sicherheit 25 (Gantz 30, Yesh Atid 5), Nation 5, Religion 25, Wirtschaft 10, Freiheit 0. Für das Gespräch zählt nur die Religion (Gewicht beider zusammen 6), der Abstand dort ist genau 25, also gerade noch im Fenster. Die beiden reden miteinander |

Die Mittepartei über 30 Sitze scheitert also nicht am Fenster. Sie scheitert daran, dass die Stimmen der Arbeitspartei nicht zu Gantz gehen. Der Bonus für das Amt geht an die größte Liste des Lagers, das bleibt die Zionistische Union, im Wahlkampf verliert die Liste von Gantz sogar (11,3 auf 10,1). Nicht untersucht, warum die Arbeitspartei 2019 bei 19 bis 22 Sitzen bleibt.

## 59 Gemessen, Haredim 2022 und rechtes Lager 2022 (ohne Änderung)

Stand am 1. November 2022 in v109, 36 Läufe, Mittel (uebergabe/diag/rechts_2022.py, haredim_2022.py).

| | Spiel | echt |
| --- | --- | --- |
| Sitze rechts | 58,0 (Mitte 59,5) | 64 |
| Stimmen rechts | 47,6 % | 49,6 % mit dem Jüdischen Heim, 48,4 % über der Hürde |
| Stimmen Haredim | 12,4 % (Mitte 11,7) | 14,1 % |
| Stimmen rechts ohne Haredim | 35,2 % | 35,4 % |
| Stimmen unter der Hürde, alle | 3,1 % | 8,8 % |
| davon rechts | 0,8 % | 1,2 % |

| Was fehlt dem rechten Lager auf 64 | Sitze |
| --- | --- |
| Stimmen unter der Hürde bei den anderen (echt Meretz 3,16 und Balad 2,91 %) | 3,7 |
| Stimmenanteil der Haredim | 2,2 |
| rechte Listen unter der Hürde | 1,1, davon steht Otzma in 13 Läufen ohne Sitz da |
| zusammen | 7,0 (Lücke 6,0) |

Im Endstand v111 dieselbe Rechnung, Sitze rechts Mittel 57,2, Stimmen rechts 46,8 %, Haredim 12,0 %, unter der Hürde 2,6 %. Es fehlen 3,9 Sitze aus den Stimmen unter der Hürde bei den anderen, 2,7 aus dem Anteil der Haredim, 0,6 aus rechten Listen unter der Hürde (Otzma nur noch in 2 Läufen ohne Sitz).

Haredim 2022. Es fehlen im Mittel 3 bis 4 Sitze auf 18. Aus den Stimmen unter der Hürde kommt davon 0,8 (v107, Wahl am nächsten zum November 2022) bis 1,0, der Rest ist der Stimmenanteil. Das rechte Lager ohne Haredim trifft den echten Anteil fast genau. Der größte Einzelposten sind die Stimmen, die in echt links und bei den arabischen Listen verloren gingen, also derselbe Mangel wie bei den knapp Gescheiterten (Punkt 56).

## 60 Eine Anschlagswelle stapelt sich auch in der Sicherheitslage nicht (Entscheidung offen, v110), dazu die Messung der Austritte

Abschnitt Armee, Zwischenfälle und Sicherheitslage, Zeile Sicherheitslage.

Alter Text

Der stärkste Reiz einer Region zählt voll, jeder weitere nur zu einem Viertel, sonst stapelt eine monatliche Welle die Lage bis 100 (S, Entscheidung vom 1. Dezember 2026)

Neuer Text

Der stärkste Reiz einer Region zählt voll, jeder weitere nur zu einem Viertel, sonst stapelt eine monatliche Welle die Lage bis 100 (S, Entscheidung vom 1. Dezember 2026). Die Wochen einer Anschlagswelle derselben Einheit teilen sich einen Reiz, jede weitere Woche frischt ihn auf ihre Stärke auf, statt einen neuen zu setzen, wie beim Anlass (Entscheidung vom 4. Dezember 2026)

Warum, in der Reihenfolge der Messung (uebergabe/diag/austritte.py, austritte_auswertung.py, sicherheit_protest.py, 8 Läufe, Stand v108).

1. Austritte wegen tiefer Zufriedenheit, 38 in 8 Läufen. Mitgeschrieben ist jede Änderung der Zufriedenheit mit ihrer Quelle. Startwert Mitte 79, in der Woche vor dem Austritt 18.

| Quelle | Punkte je Austritt seit Regierungsbeginn | größter Abzug bei |
| --- | --- | --- |
| Protest im Zielmilieu wegen einer Kennzahl (2 je Woche) | −35,8 | 17 von 38 |
| Haushalt mit Defizit über 3 % (20 je Jahr) | −13,8 | 3 |
| Abstimmung gegen die eigene Position | −12,8 | 7 |
| rote Linie | −10,9 | 6 |
| Skandal oder Verfahren beim Partner | −7,4 | 0 |
| Empörung der Zielmilieus | −7,2 | 0 |
| Protest im Zielmilieu wegen eines Beschlusses | −3,7 | 2 |
| Loyalist, Flügel mit Groll 80 | −3,2 | 2 |
| eigenes Gesetz beschlossen | +6,1 | |
| Erholung | +24,3 | |

2. Von 752 Protesten wegen Kennzahlen (94 je Lauf) gehen 640 auf die Sicherheitslage, 93 auf Wohnen, 18 auf Inflation.
3. Die Sicherheitslage steht in einem nachgerechneten Lauf beim Start bei 20 bis 40, Anfang 2016 bei 62 bis 100, ab Mitte 2017 in fast allen Regionen bei 100, der Druck aller Milieus bei 1,0. Im Verlaufstest v109 Mitte der Läufe im April 2019 96,8, 2022 99,9 (Mittel der Regionen). Im Doc ist 100 Krieg.
4. Ursache. Judäa und Samaria steht bei Bedrohung 42 bis 47, damit kommt jede Woche ein Zwischenfall der Stärke 19 (195 Meldungen Anschlagswelle in 285 Wochen). Jeder setzt einen neuen Reiz, der sich in sechs Monaten halbiert. Der stärkste zählt voll, die anderen zu einem Viertel, im Dauerzustand sind das rund 37 mal 19 durch 4, also weit über 100. Die Regel gegen das Stapeln hält eine monatliche Welle auf, eine wöchentliche nicht.

Gemessen v110 gegen v109 (36 Läufe, sonst gleich).

| | v109 | v110 | echt |
| --- | --- | --- | --- |
| Sicherheitslage im Mittel der Regionen, April 2019 und 2022 | 96,8 und 99,9 | 51,8 und 47,7 | |
| Proteste wegen der Sicherheitslage je Lauf | 75,1 | 29,1 | |
| Austritte und Rauswürfe je Lauf | 9,0 | 4,2 | |
| Wahlen 2015 bis 2026, Mitte | 9 | 7 | 7 |
| Wahlen je Lauf 2015 bis 2018, 2019 bis 2022, 2023 bis 2026 | 2,1, 3,1, 4,1 | 1,9, 2,1, 3,3 | 1, 5, 1 |
| Wahlen 2019 bis 2022, Band 10 bis 90 % | 1 bis 5 | 1 bis 4, echt 5 liegt außerhalb | 5 |
| Otzma 2022 ohne Sitz | 9 von 36 | 2 von 36 | |

v111 (dazu die Gegenangebote aus Punkt 61) liegt gleich, Wahlen 2015 bis 2026 Mitte 7, je Zeitraum 2,0, 2,1, 3,1, Austritte und Rauswürfe 5,1 je Lauf, Sicherheitslage 52 und 50. In 8 nachgerechneten Läufen im neuen Stand gibt es noch 14 Austritte wegen tiefer Zufriedenheit (vorher 38), 34 Proteste wegen der Sicherheitslage je Lauf (vorher 80) und 22 von 88 Haushalten mit Defizit über 3 % (vorher 47).

Kritisch. Die Gesamtzahl der Wahlen stimmt jetzt, die Verteilung nicht. 2019 bis 2022 gibt es zu wenige (Mitte 2), 2023 bis 2026 weiter zu viele (3,3 statt 1). Die Häufung 2019 bis 2022 kam vorher zu einem guten Teil aus den Protesten und nicht aus dem Patt um Netanyahu.

Ob es abklingt (Auftrag 8a). Verdruss und Empörung halbieren sich im Code in zwei Jahren, wie im Doc. Sie steigen trotzdem über den ganzen Lauf, weil mehr dazukommt als abklingt (8 Läufe, Stand v108, Mittel der Milieus).

| Jahr | Verdruss | höchster Verdruss eines Milieus | Empörung | Zufriedenheit der Partner | Quartale ohne Mehrheit | höchster Gruppengroll |
| --- | --- | --- | --- | --- | --- | --- |
| 2015 | 0,3 | 1,6 | 6,0 | 73 | 3 von 32 | 10 |
| 2018 | 9,2 | 28,5 | 21,4 | 58 | 8 von 32 | 35 |
| 2021 | 16,8 | 45,5 | 28,9 | 59 | 13 von 32 | 49 |
| 2024 | 19,0 | 43,1 | 42,2 | 47 | 16 von 32 | 56 |
| 2026 | 27,6 | 61,0 | 48,3 | 50 | 15 von 32 | 64 |

Kreislauf. Der Verdruss wirkt im Code nur auf die Beteiligung und dämpft die Empörung, einen Weg vom Verdruss zum Austritt gibt es nicht. In den 8 Läufen hängen die Austritte 2023 bis 2026 nicht an der Zahl der Wahlen davor (Läufe mit 3 bis 8 Wahlen bis 2022 haben danach 3 bis 7 Austritte, ohne Richtung). Ein Kreislauf über den Verdruss ist das nicht. Was über die Jahre wächst, sind Empörung und Gruppengroll, und ab 2021 liegt das Defizit in allen 8 Läufen jedes Jahr über 3 % (47 von 88 Haushalten, kein Überschuss), jeder Partner verliert dann 20 Punkte im Jahr (Doc, Zeile Haushaltsdefizit).

Nicht untersucht. Warum die Bedrohung aus Judäa und Samaria bei 42 bis 47 steht (Doc, pendelt sich bei Aufklärung 70 bei 35 ein). Gelesen im Code, der Rückhalt steigt mit den Reizen der roten Linien bis 1, dann liegt das Gleichgewicht der Basis bei 42. In dem Lauf gab es in 5,5 Jahren 22 Einsätze, 17 mal die rote Linie Einsatz in Gaza.

## 61 Gegenangebote, der Verhandler zahlt nicht mehr als nötig (Entscheidung offen, v111)

Abschnitt Angebote und Antworten, Zeile −15 bis 0.

Alter Text

Gegenangebot. Er verlangt, was ihm am meisten fehlt, zuerst ein Wunschressort, dann das Koalitionsgesetz, dann mehr Gewicht

Neuer Text (mein Gegenvorschlag, im Code)

Gegenangebot. Er verlangt mehr, also ein Wunschressort, das Koalitionsgesetz, mehr Gewicht oder, wenn es ohne ihn keine Mehrheit gibt und sein Chef machtbewusst ist, die Rotation. Der Verhandler gibt von den Forderungen, die er selbst bezahlen kann (er bleibt über 0), die, die den Partner nach dessen öffentlicher Summe auf seine Ja-Grenze bringt und ihn selbst am wenigsten kostet. Reicht keine, gibt er die, die dem Partner am meisten bringt

Neuer Text (wie beauftragt, gemessen in v108, als Schalter KT_GEGEN=wert im Code)

Gegenangebot. Er verlangt von den Forderungen, die der Verhandler bezahlen kann, die, die ihm selbst am meisten bringt

Warum der Gegenvorschlag. Gemessen sind alle drei Fassungen.

| | feste Reihenfolge (v110) | nach dem Wert für den Fragenden (v108) | nicht mehr als nötig (v111) | echt |
| --- | --- | --- | --- | --- |
| Läufe mit Rotation | 2 von 36 | 35 von 36 | 10 von 36 | |
| Rotationen je Regierung | 3 von 223 | 17 von 74 (8 Läufe) | 14 von 228 | 2 von 4 bis 2022 |
| Rotation in der Startregierung 2015 | 0 | 5 von 8 Läufen, für Kulanu mit 10 Sitzen | 3 von 36, für das Jüdische Heim | keine |
| wer bekommt sie | | Kulanu 9 von 17, Jüdisches Heim 3, Likud als Zweiter 3, Yisrael Beiteinu 1, Zionistische Union 1 | Jüdisches Heim 4, Likud als Zweiter hinter der Zionistischen Union 3, Yisrael Beiteinu 4, Kulanu 2, Gantz 1 | Gantz 2020, Bennett 2021 |

Nach dem Wert für den Fragenden ist die Rotation für jeden machtbewussten Chef, ohne den es keine Mehrheit gibt, immer die beste Forderung, und der Ministerpräsident kann sie fast immer bezahlen, weil sein Amt 50 zählt (beim Egoisten 150) und die zweite Hälfte nur 20 (60). So bekam Kahlon 2015 die Rotation. In echt bekam sie nur, wem Ressorts nicht reichten, der andere Kandidat (Gantz 2020) und der Königsmacher aus dem anderen Lager (Bennett 2021). Das trifft die Fassung „nicht mehr als nötig“. v108 lief noch mit der alten Sicherheitslage, die Zahl der Regierungen ist deshalb nicht vergleichbar, der Anteil der Rotationen schon.

## 62 Listentest 2015, Tkumas Wert nach dem Wähleranteil (Entscheidung vom 6. Dezember umgesetzt, der Test ist damit rot)

Nur Code (kern/vt/block3.py, Startwerte des Tests). Die Umfrage vom Dezember 2014 gab dem Jüdischen Heim 18 Sitze. Vorher geteilt 6 zu 2 nach den Sitzen der Liste (13,5 und 4,5). Jetzt geteilt nach dem Wähleranteil aus dem Doc (2,87 zu 2,65), also 9,36 und 8,64 Sitze.

Ergebnis, 300 Läufe. Jüdisches Heim und Tkuma bleiben in 140 Läufen zusammen (128 zu zweit, 12 mit Otzma und Yachad), in 160 geht das Jüdische Heim mit Otzma und Yachad und Tkuma tritt allein an. Der Test verlangt 300 von 300 und ist rot. Die Rettung ist dabei noch nicht eingerechnet, die Frage, ob sie in die Schätzung der Parteien kommt, ist damit beantwortet, nein, solange dieser Test so steht.

Ursache. Mit 8,64 Sitzen (6,9 %) ist Tkuma allein sicher über der Hürde, auf der Liste bekäme sie dasselbe. Nichts hält sie, der verdeckte Wert entscheidet. Mit 4,5 Sitzen (3,6 %) stand sie an der Hürde und brauchte die Liste.

Was dagegen spricht, den Wähleranteil hier zu nehmen. Im Spiel selbst steht Tkuma beim Start allein bei 3,39 % und das Jüdische Heim bei 4,12 % (Umfrage des Spiels, zusammen 7,5 %, echt 6,74 %), dort ist der Wähleranteil schon eingerechnet und Tkuma steht an der Hürde. Die 18 Sitze vom Dezember 2014 waren die Liste auf ihrem Hoch. In echt nahm Tkuma 2 von 8 Plätzen, das passt zu einer Partei an der Hürde und nicht zu einer mit 7 %.

Entscheidung offen. Mein Vorschlag, im Listentest die Stärke nehmen, die das Spiel beim Start selbst ausrechnet (Jüdisches Heim 4,1, Tkuma 3,4 %, mit dem Wähleranteil des Docs), statt der Umfrage vom Dezember 2014 mal Wähleranteil. Dann ist der Wert belegt und Tkuma steht an der Hürde. Bis dahin bleibt der Test rot (Schalter KT_TKUMA_ALT=1 rechnet mit den alten Werten, dann 300 von 300).

## 63 Gemessen, warum es 2019 bis 2022 kein Patt gibt (ohne Änderung)

Stand v111, Wahlabsicht an den echten Wahltagen (uebergabe/diag/patt_2019.py).

| Stichtag | rechts, Mitte (echt) | Kulanu (echt) | Yisrael Beiteinu (echt) | rechts mit Kulanu ab 61 Sitzen |
| --- | --- | --- | --- | --- |
| April 2019 | 57,5 (56) | 9 (4) | 7 (5) | 35 von 36 Läufen |
| September 2019 | 57 (55) | 9 (0) | 7 (8) | 35 von 36 |
| 2020 | 57 (58) | 9 (0) | 7 (7) | 35 von 36 |
| 2021 | 58 (52) | 8 (0) | 7 (7) | 35 von 36 |
| 2022 | 57 (64) | 8 (0) | 7 (6) | 34 von 36 |

Von 54 Regierungen des Likud 2019 bis 2022 sitzt Kulanu in 36, Yisrael Beiteinu in 10, eine Partei von Mitte-links in 22. Von 74 Regierungsbildungen bleiben 8 ohne Ergebnis (echt 2 von 5). Kulanu bleibt im Spiel bis 2022 in allen 36 Läufen eigenständig bei 8 bis 9 Sitzen, in echt fiel die Partei im April 2019 auf 4 Sitze und ging im Likud auf. Mit Kulanu hat das rechte Lager fast immer 61, das Patt um Lieberman entsteht nicht. Der Ausgangswert von Kulanu liegt bei 0, die Partei hält sich also aus dem Modell heraus. Nicht untersucht, was Kulanu in echt die Wähler kostete und im Spiel fehlt.

## 64 Verlaufstest, Verzicht zählt am Stichtag wie eine gemeinsame Liste (nur Test, Entscheidung vom 6. Dezember umgesetzt)

tests/verlauf/lauf.py schreibt je Stichtag, welche Parteien gerade gegen eine Zusage verzichtet haben, tests/verlauf/auswertung.py zählt sie dort nicht als „ohne Sitz“. Ein früherer Verzicht zählt nicht mehr für alle späteren Stichtage als „in einer anderen Partei aufgegangen“, er gilt nur für die eine Wahl. Die Zählung wird dadurch strenger. Meretz im April 2019 ohne Sitz, alte Zählung v107 21 und 10 aufgegangen, neue Zählung v109 30 und 2 mit Verzicht am Stichtag, v111 26.

Dazu neue Messfelder ohne Prüfung. Stimmenanteile je Lager und Stimmen unter der Hürde je Stichtag, Rotationen, Austritte und Rauswürfe, Proteste nach Anlass, Sicherheitslage.

## 65 Flügel je Milieu (von Pascal gewünscht, Ausgestaltung Entscheidung offen, Werte S, v112)

Betroffen sind die Abschnitte Teilgruppen in der Spanne, Gewichte und Schmerzgrenzen, Spannen je Milieu und Bindung.

### 65a Abschnitt Vom Wähler zur Partei, Zeile Teilgruppen in der Spanne

Alter Text

auf den Kernachsen des Milieus liegen die Pragmatischen am gemäßigten Ende der Spanne (näher an der Mitte der Achse), die Kompromisslosen am äußeren Ende, die Prinzipientreuen dazwischen. Auf den Nebenachsen stehen die Kompromisslosen auf der Seite, zu der ihre Kernachsen sie ziehen (Bündelregel), denn harte Linie, Nation, Religion und Ordnung gehören in Israel zusammen. Bei der Wirtschaft, die nicht dazugehört, stehen alle Anteile in der Mitte. Ziehen die Kernachsen in keine oder in verschiedene Richtungen, gilt auf den übrigen Nebenachsen das äußere Ende. Auf den Randachsen gilt für alle die ganze Spanne

Neuer Text

Ein Milieu hat einen oder mehrere Flügel. Jeder Flügel hat einen Anteil am Milieu, je Achse eine Richtung (welches Ende für ihn das harte ist, oder keine, dann stehen alle Anteile in der Mitte) und wahlweise einen Teil der Spanne des Milieus. Die Richtung steht in der Tabelle der Flügel und wird nicht aus dem Abstand zu 0 abgeleitet. Innerhalb jedes Flügels liegen die Pragmatischen bei einem Viertel, die Prinzipientreuen bei der Hälfte, die Kompromisslosen bei drei Vierteln des Wegs vom gemäßigten zum harten Ende seiner Spanne, auch auf Randachsen, wenn der Flügel dort eine Richtung hat. Stufe, Streuung und Schmerzgrenze einer Achse gelten wie bisher für das ganze Milieu. Die Wähler einer Gruppe sind die Mischung ihrer Flügel

### 65b Neue Tabelle Flügel (hinter Spannen je Milieu). Richtung − heißt das untere Ende ist hart, + das obere, 0 Mitte. Teil der Spanne in Bruchteilen von unten

| Milieu | Flügel | Anteil | W | R | S | F | N | Teil der Spanne |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | Friedenslager | 0,5 (S) | − | − | − | − | − | W 0 bis 0,3, R 0 bis 0,6, S 0 bis 0,45, F 0 bis 0,6, N 0 bis 0,35 |
| Säkulares Zentrum | Liberale Mitte | 0,5 | + | − | + | − | 0 | W 0,3 bis 1, S 0,35 bis 1, N 0,3 bis 1 |
| Säkulare Peripherie | einer | 1 | 0 | + | + | 0 | + | |
| Traditionelle | Nationaler Flügel | 0,78 | 0 | + | + | 0 | + | |
| Traditionelle | Sozialer Flügel | 0,22 (Arbeitslose und Rentner im Profil der Lebenslagen, 5 und 17 %) | − | + | + | 0 | + | W 0 bis 0,5, R 0,4 bis 1, S 0 bis 0,7 |
| Nationalreligiöse | Religiöser Zionismus | 0,88 | 0 | + | + | 0 | + | S 0 bis 0,8, N 0 bis 0,8 |
| Nationalreligiöse | Radikale Rechte | 0,12 (S) | 0 | 0 | + | + | + | S 0,8 bis 1, N 0,7 bis 1, F 0,6 bis 1, R 0 bis 0,6 |
| Ultraorthodoxe | einer | 1 | 0 | + | 0 | 0 | 0 | |
| Russischsprachige | einer | 1 | 0 | − | + | 0 | 0 | |
| Arabische Bürger | einer | 1 | 0 | − | − | 0 | − | |
| Drusen | einer | 1 | − | 0 | + | 0 | + | |

Die Richtungen der Milieus mit einem Flügel sind genau die, die der Code bisher geraten hat (Ergebnis Zeichen für Zeichen gleich). Auffällig und nicht geändert, die Kompromisslosen der Peripherie stehen bei der Religion am religiösen Ende (−10), die der Araber am säkularen (−50), beides kam aus der Bündelregel.

### 65c Abschnitt Bindung, neuer Satz hinter „Die Bindung ist das Gedächtnis dafür, wie eine Gruppe bisher gewählt hat“

Die Bindung wird je Milieu und Partei geführt. In einem Milieu mit mehreren Flügeln sammelt sie sich in dem Flügel, dem die Partei am nächsten steht. Jeder Flügel bekommt den Wert des Milieus mal exp(10 mal Nähe der Partei zum Flügel) (S), geteilt durch das mit den Anteilen gewogene Mittel über die Flügel, höchstens die Obergrenze des Anteils. Über das Milieu gemittelt bleibt der Wert gleich

Warum 65c. Gemessen (uebergabe/diag, Zerlegung des Nutzens) entscheidet bei den Kompromisslosen nicht die Nähe, sondern die Bindung. Nähe unterscheidet Parteien um 0,04 bis 0,3, die Bindung um 0,6, und die Streuung der Kompromisslosen verdreifacht beides. Mit zwei Flügeln allein stand Meretz im Friedenslager bei 19, 19, 22 % (pragmatisch, prinzipientreu, kompromisslos), Otzma in einem eigenen radikalen Flügel bei 9, 5, 4 %. Erst wenn die Bindung dem Flügel folgt, dreht es sich, Meretz 22, 31, 41 %, Otzma 13, 24, 29 %.

### Prüfung (ohne Ausgangswert, jede Partei allein, uebergabe/diag/richtung_pruefung.py, als Test tests/test_richtung.py)

| Milieu, Flügel | außen | pragmatisch, prinzipientreu, kompromisslos | | gemäßigt | | |
| --- | --- | --- | --- | --- | --- | --- |
| Zentrum, Friedenslager | Meretz | 22,4, 30,7, 40,9 | gut | Kulanu | 7,2, 0,1, 0 | gut |
| Zentrum, Liberale Mitte | Yesh Atid | 26,3, 75,5, 83,0 | gut | Likud | 5,5, 0, 0 | gut |
| Peripherie | Likud | 33,5, 83,5, 80,5 | gut | Hatnua | 4,5, 0, 0 | gut |
| Traditionelle, national | Jüdisches Heim | 3,6, 0,7, 0,5 | Umkehrung | Hatnua | 3,5, 0, 0 | gut |
| Traditionelle, sozial | Shas | 25,8, 67,4, 83,6 | gut | Hatnua | 4,9, 0, 0 | gut |
| Nationalreligiöse, Religiöser Zionismus | Otzma | 6,2, 2,9, 2,5 | Umkehrung | Kulanu | 11,1, 0,6, 0 | gut |
| Nationalreligiöse, Radikale Rechte | Otzma | 12,6, 24,0, 29,3 | gut | Kulanu | 6,1, 0, 0 | gut |
| Ultraorthodoxe | UTJ | 35,2, 55,0, 64,1 | gut | Likud | 9,1, 0, 0 | gut |
| Russischsprachige | Yisrael Beiteinu | 23,4, 88,4, 100 | gut | Hatnua | 4,0, 0, 0 | gut |
| Araber | Balad | 19,6, 21,8, 44,4 | gut | Ra'am | 26,8, 16,9, 0 | gut |
| Drusen | Yisrael Beiteinu | 7,0, 8,5, 23,6 | gut | Ta'al | 5,3, 0,4, 0 | gut |

Meretz ohne Ausgangswert im Land 3,97 % (echt 3,93), vorher 1,67 %. Die Startwahl 2015 bleibt genau (Tests grün).

Zwei Umkehrungen sind offen, der Test ist deshalb rot. Beide Male steht eine Partei eines anderen Flügels oder Milieus jenseits des harten Endes und bekommt bei den Pragmatischen ein paar Prozent Streustimmen, bei den Kompromisslosen fast keine (Jüdisches Heim bei den Traditionellen, dort hält der Likud 98 % der Kompromisslosen. Otzma im Flügel Religiöser Zionismus, ihr eigener Flügel ist die Radikale Rechte). Ich habe dafür keine Änderung am Modell gefunden, die nicht nur die Prüfung umgeht, und die Prüfung nicht verändert. Zwei Festlegungen in der Prüfung sind von mir und stehen zur Entscheidung, verglichen werden Parteien ab 3 % in einem Anteil des Flügels, und jede Partei tritt allein an (mit den Listen von 2015 fällt Otzma bei den kompromisslosen Nationalreligiösen über die Vorauswahl gegen Yachad ganz heraus).

## 66 Gemessen, Kulanu (ohne Änderung, Vorschlag Entscheidung offen)

Ein Lauf bis April 2019 (uebergabe/diag/kulanu.py), Stand v112.

| Frage | Ergebnis |
| --- | --- |
| Woher kommen die Wähler | Traditionelle 47 % (2019 39 %), Russischsprachige 18 bis 20 %, Säkulare Peripherie 17 %, Säkulares Zentrum 9 bis 12 % |
| Warum bleiben sie | nicht wegen der Bindung (0,15 bis 0,19, Likud 0,97). Kulanu steht den Pragmatischen der Peripherie und der Traditionellen am nächsten (Nähe −0,16 und −0,28, Likud −0,56 und −0,84), und Kahlon zählt in der Peripherie als einer von uns (Kandidat +0,40, Netanyahu +0,13). Der Ausgangswert liegt bei 0, es klingt also nichts ab |
| Verlauf | 7,9 % beim Start, 9 bis 10 % bis April 2019, in und außerhalb der Regierung gleich |
| Lastet das Doc eine Kennzahl dem Ressort an | nein. Druck durch schlechte Kennzahlen wirkt bei den Wählern über die Haltung jeder Partei zu den Gesetzen, die die Kennzahl verbessern (0,1 mal Druck). Die Laune über die Lage geht an die Partei des Regierungschefs, Partner bekommen ein Viertel (Abschnitt Laune bei der Wahl). Dass der Finanzminister für die Wohnpreise haftet, steht nirgends |
| Kommt es im Code an | der Druck Wohnen steigt in dem Lauf von 0,33 auf 0,46, bei Kulanu ändert das nichts (Laune und Themen zusammen +0,07 bis −0,14). Kulanu saß in dem Lauf nur 2016 und 2017 in der Regierung |
| Abweichung Code gegen Doc | das Doc nennt 0,03 je Punkt Laune bei der Partei des Regierungschefs, im Code steht 0,015 (als geeicht vermerkt) |

Der Verdacht stimmt also. Vorschlag (nicht gebaut, Entscheidung offen). Die Laune aus einer Kennzahl geht an die Partei, die das zuständige Ressort führt, wie heute an die Partei des Regierungschefs (voll, der Regierungschef ein Viertel), so wie es das Doc für Klientelparteien in ihren Zielmilieus schon umgekehrt regelt. Dann trägt Kulanu mit dem Finanzressort die Wohnpreise. Das Doc nennt Kulanu 2019 selbst als Eichfall für die Laune.

## 67 Gemessen und zwei Berichtigungen, Gantz (Entscheidung offen, v113)

| Frage | Ergebnis (Stand v112) |
| --- | --- |
| Woraus besteht sein Wert | Probeumfrage 5,7 Sitze. Bei den Pragmatischen 12 bis 15 % (Zentrum 13, Peripherie 15, Traditionelle 12), bei den Prinzipientreuen 3 bis 4 %, bei den Kompromisslosen 0 bis 1 % |
| Warum | eine neue Partei hat Bindung 0, die anderen 0,26 bis 0,88 im Nutzen. Sein Kandidatenwert ist +0,22 bei Pragmatischen, +0,11 bei Prinzipientreuen, +0,06 bei Kompromisslosen. Bekanntheit 74 statt 80 ändert daran fast nichts. Die Nähe ist gut (Peripherie −0,13, Zentrum −0,29) |
| Warum die Wähler der Arbeitspartei nicht kommen | Prinzipientreue und Kompromisslose des Zentrums hängen mit 0,70 und 0,88 an der Arbeitspartei, das wiegt der Kandidat nicht auf. Mit den Flügeln fällt die Arbeitspartei aber von selbst, April 2019 Mitte 15,5 Sitze statt 24 (echt 6) |
| Abwerben und Chance | in 12 Läufen bis Ende 2019 gründet er nie. 8 mal wird er angeworben, 4 mal bleibt er parteilos, obwohl sein Wert der eigenen Partei 130 ist (Schwelle 20) |

Zwei Ursachen gefunden und berichtigt (kern/politiker.py).

1. Abschnitt Gründung durch Parteilose, Bedingung „eine Wählergruppe, in deren Spanne er liegt“. Neuer Text, „in deren Spanne er liegt, mit 10 Punkten Spielraum an jedem Rand (S)“. Warum, Gantz steht bei der Religion mit −40 genau am Rand des Säkularen Zentrums (−100 bis −40). Wandert die Spanne mit der Stimmung um 2 Punkte, gilt er nicht mehr als gründungsfähig, die Abwägung gegen ein Angebot entfällt und Yesh Atid wirbt ihn an.
2. Abschnitt Quereinsteiger, Abkühlung nach der Armee. Neuer Satz, „Die Abkühlung gilt auch, wenn ein anderer gründet und Parteilose aus der Nähe mitnimmt“. Warum, in 2 von 12 Läufen ging Gantz im März 2015 als Mitgründer in eine Partei Barak, drei Jahre vor Ende seiner Abkühlung.

Nicht geändert. Die Chance 50 % im Jahr und die Schwäche bei Prinzipientreuen und Kompromisslosen.

## 68 Erwartete Koalition bei der Wahlentscheidung (Idee von Pascal, Ausgestaltung Entscheidung offen, Werte S, v113)

Abschnitt Teilung pragmatisch bis kompromisslos und Abschnitt Wahlentscheidung, neuer Absatz.

Neuer Text

Erwartete Koalition. Jede Teilgruppe rechnet schon vor der Wahl ein, ob eine Partei mit dem Kandidaten zusammengehen würde, den sie loswerden will. Loswerden will sie den der beiden Kandidaten, zu dessen Partei ihr Verhältnis schlechter ist, bei gleichem Verhältnis keinen. Für jede Partei schätzt sie die Wahrscheinlichkeit, dass sie in eine Regierung dieses Kandidaten geht, aus dem, was öffentlich ist. Das sind die Teile der Koalitionssumme ohne den verdeckten Wert, also Regierungswille aus Parteityp und Typ des Chefs, Lager (plus oder minus 10), Anklage (minus 30), Beziehungswert durch 5 und Groll durch 4, dazu die Geschichte, plus 20, wenn die Partei gerade unter ihm regiert, plus 10, wenn sie es früher tat. Wahrscheinlichkeit gleich 1 durch (1 plus e hoch minus Summe durch 15) (S). Abzug im Nutzen 0,6 mal Wahrscheinlichkeit (S), für Kompromisslose ganz, für Prinzipientreue halb, für Pragmatische nicht. Führt der Kandidat gerade die Regierung, wächst der Abzug mit der Empörung des Milieus bis auf das Doppelte. Gerechnet wird zu den Terminen der öffentlichen Umfragen. Der Abzug gilt schon bei der Startwahl und geht in die Eichung der Ausgangswerte ein

Geschichte bis 2015 (S). Unter dem Likud regierten Zionistische Union (Arbeitspartei 2009, Hatnua 2013), Yesh Atid, Shas, UTJ, Jüdisches Heim, Yisrael Beiteinu. Unter der Arbeitspartei Meretz, Shas, UTJ. Meretz nie unter dem Likud.

Werte beim Start, Wahrscheinlichkeit einer Regierung unter dem Likud. Shas 0,99, UTJ 0,98, Jüdisches Heim 0,95, Yisrael Beiteinu 0,92, Kulanu 0,90, Zionistische Union 0,60, Yesh Atid 0,34, Meretz 0,17, Vereinte Liste 0,09. Unter der Zionistischen Union. Meretz 0,91, Shas 0,89, Yesh Atid 0,84, UTJ 0,82, Kulanu 0,77, Yisrael Beiteinu 0,46, Likud 0,44, Vereinte Liste 0,44, Jüdisches Heim 0,27.

Gemessen im Prüfskript (uebergabe/diag/zentrum_koal.py, ohne Ausgangswert, Listen wie 2015, eine Woche nach dem Start, Friedenslager noch mit Anteil 0,5).

| Flügel | erwartete Koalition | Meretz im Land | Zionistische Union | Meretz pragmatisch, prinzipientreu, kompromisslos | Arbeitspartei |
| --- | --- | --- | --- | --- | --- |
| nein | nein | 2,87 % | 13,4 % | 17,5, 9,9, 2,3 | 18,4, 30,7, 33,0 |
| nein | ja | 3,15 % | 12,5 % | 17,5, 12,3, 3,9 | 18,4, 27,8, 28,5 |
| ja | nein | 5,52 % | 9,6 % | 22,7, 23,1, 29,0 | 18,3, 17,8, 12,3 |
| ja | ja | 6,20 % | 8,8 % | 22,7, 27,0, 37,3 | 18,3, 15,1, 7,4 |

Die erwartete Koalition allein dreht die Richtung nicht um (Meretz 17,5, 12,3, 3,9), die Flügel tun es, beide zusammen verstärken sich. Weil Meretz mit beidem ohne Ausgangswert bei 6,2 % läge (echt 3,9), ist der Anteil des Friedenslagers auf 0,4 gesenkt (Meretz dann 5,3 %, in der festen Prüfung mit einzeln antretenden Parteien 3,4 %). Die feste Prüfung der Richtung hält wie in Punkt 65, mit denselben zwei offenen Umkehrungen.

## 69 Listentest 2015, Tkumas Wert aus der Startumfrage des Spiels (Gegenvorschlag aus 62 gebaut, Entscheidung offen)

Nur Code (kern/vt/block3.py). Jüdisches Heim und Tkuma stehen im Listentest mit der Stärke, die das Spiel beim Start für jede allein ausrechnet (4,05 und 3,33 %, mit dem Wähleranteil des Docs), statt mit der Umfrage vom Dezember 2014 (18 Sitze) mal Wähleranteil. Ergebnis 300 von 300 Läufen mit Jüdischem Heim und Tkuma auf einer Liste, der Test ist grün und unverändert. In allen 300 stehen auch Otzma und Yachad auf dieser Liste (echt traten die beiden getrennt an), das prüft der Test nicht. Die Rettung in der Schätzung der Parteien ist damit nicht neu geprüft.

## 70 Gemessen, arabische Listen und Unruhen (ohne Änderung)

Sechs Läufe (uebergabe/diag/araber.py), Stand v113, und die Stichtage aus v112.

| | Spiel | echt |
| --- | --- | --- |
| Stimmen der arabischen Listen, April 2019 | 10,5 bis 13,7 % | 7,8 % |
| Beteiligung der arabischen Bürger, April 2019 | 56 bis 78 % (Start 64,6) | 49 % |
| Verdruss, April 2019 | 9 bis 46 | das Doc eicht mit rund 51 |
| eine Liste zu viert, April 2019 | 20 von 36 Läufen | zwei Listen |
| Sitze mit einer Liste, mit zwei Listen | 15 und 14 | 10 |

Ursachen. Erstens zerbricht die Vereinte Liste im Spiel meist nicht, damit fehlt der Verdruss aus dem Zerfall (plus 30), die Empörung nach dem Nationalstaatsgesetz hebt die Beteiligung dann über den Stand von 2015 statt darunter. Zweitens bringt jeder Punkt Beteiligung im Spiel 2019 mehr Stimmenanteil als 2015 (10,5 % bei 55,6 % gegen 10,4 % bei 64,6 %), in echt blieb das Verhältnis gleich. Woher das kommt (Zuwachs der Wahlberechtigten oder sinkende Beteiligung der anderen), ist nicht untersucht. 2026 (Mitte 13, Ziel 19) ist nicht untersucht.

Unruhen. In 36 Läufen 97 bei den arabischen Bürgern (in 25 Läufen, 2,7 je Lauf in zwölf Jahren) und 4 bei den Nationalreligiösen. In den sechs nachgerechneten Läufen keine. Die Spannung der arabischen Bürger steigt mit frischem Ärger über die Regierung und mit jedem Anstieg der Bedrohung aus Judäa und Samaria (0,5 je Punkt), die steht dauernd bei 41 bis 45 (Punkt 60). Nicht weiter zerlegt.

## 71 Gemessen, Stürze von Netanyahu (ohne Änderung, Vorschlag Entscheidung offen)

v113, 9 Stürze in 9 von 36 Läufen (Grenze 9, v112 11). uebergabe/diag/netanyahu_sturz.py.

| Merkmal | Fälle |
| --- | --- |
| Der Likud führt beim Sturz die Regierung, Netanyahu ist Ministerpräsident | 7 von 9 |
| Der Likud hat bei der letzten Wahl Stimmen verloren | 7 von 9 |
| Herausforderer | Silvan Shalom 3, Miri Regev 2, Gideon Sa'ar 1, Ruvik Danilovich 1, zwei vom Spiel erzeugte Nachrücker |
| Jahr | 2015 einmal, 2021 bis 2026 achtmal |

Ursache je Fall ist dieselbe Kette. Nach einer Wahl mit Verlusten gilt der Chef als schwach, dann fordert ein Karrierist heraus (Chance 15 % je vier Wochen), und in der Abstimmung der Gruppen zählt nur Zustimmung gegen Zustimmung, der Bonus für gewonnene Sitze fehlt. Dass der Chef gerade Ministerpräsident ist, zählt in der Abstimmung nicht. Vorschlag (nicht gebaut). Ein amtierender Ministerpräsident bekommt in der Abstimmung über den Vorsitz den Bonus wie nach einem Wahlsieg, weil die Partei mit ihm das Amt verlöre.

## 72 Laufzeit des Verlaufstests auf dem heutigen Rechner

Die Flügel verdoppeln die Stützstellen. Gemessen an vier gleichen Läufen kostet das 7 % (176 gegen 164 Sekunden). Der Rechner dieser Sitzung ist seit dem Neustart am Morgen etwa 1,7 mal langsamer als in der Nacht, der Stand v111 braucht hier für vier Läufe 164 Sekunden, hochgerechnet 24,6 Minuten für 36 Läufe statt 14. v112 lief 21,4 Minuten, v113 23,6. Auf dem Rechner der Nacht wären das etwa 15 Minuten. Die Grenze von 20 Minuten ist heute also überschritten, die Ursache liegt zum größten Teil nicht im Code. Zwei Stellen sind schneller gerechnet (gleiches Ergebnis), mehr habe ich nicht herausgeholt.

## 73 Laufzeit des Verlaufstests (Folgeauftrag zu v7, Punkt 1, ohne Änderung an Regeln)

Keine Regel, keine Formel und keine Zahl geändert. Alle 36 Läufe liefern Zeichen für Zeichen dasselbe Ergebnis wie v113 (Vergleich der Ausgabedateien mit cmp, 0 von 36 ungleich).

| Stand | 36 Läufe auf dem langsamen Rechner | Rechenzeit Lauf 3 |
| --- | --- | --- |
| v113 | 23,6 Minuten | 64 Sekunden |
| v114 | 19,1 Minuten | 45 Sekunden |
| v115 | 14,4 Minuten | 37 Sekunden |

Auf dem schnellen Rechner der Nacht (Faktor 1,7) wären 14,4 Minuten etwa 8,5 Minuten (Ü, hochgerechnet, nicht gemessen).

| Wo die Zeit hinging | Was geändert ist |
| --- | --- |
| Nähe jeder Partei zu jeder Stützstelle | je Achse getrennt gerechnet, dann zusammengezählt |
| Streuung je Milieu | in einem Durchgang statt in drei Vorbereitungen |
| Wahlentscheidung | ohne Schleifen über Stützstellen und Parteien, Bindung je Flügel statt je Stützstelle |
| Ausnahme-Wähler (Patronage) | ihr Nutzen ist an jeder Stützstelle gleich, sie werden einmal gerechnet statt 486 mal |
| Vorauswahl | in einem Durchgang, keine Kopien der großen Felder |
| Sitzverteilung | Vorrangliste statt in jeder Runde alle Listen zu vergleichen |
| Kerninteressen, Laune, Lagerwert der Kommunen | je Partei oder Milieu einmal statt je Gruppe |

Befund am Rand. Zwei Läufe gleichzeitig brauchen auf diesem Rechner je 63 statt 42 Sekunden, er hat also weniger als zwei volle Kerne. Messung der Stellen mit uebergabe/diag/stichprobe.py.

## 74 Bindung je Anteil und Flügel, Startbindung neu (Folgeauftrag zu v7, Punkt 2, Entscheidung offen, v116 bis v119)

Ersetzt 65c (Bindung sammelt sich im nächsten Flügel). Die Formel gibt es im Spiel nicht mehr.

### 74a Abschnitt Parteiidentifikation

Alter Text

Die Bindung wird für jede Gruppe aus Milieu und Anteil getrennt geführt (8 mal 4, Boykottierer haben per Definition keine).

Neuer Text

Die Bindung wird für jede Zelle aus Milieu, Flügel und Anteil getrennt geführt (Boykottierer haben per Definition keine). Nach jeder Wahl rückt jede Zelle für sich auf ihr Ziel zu, die in der Zelle stärkste Partei bekommt die Obergrenze, eine mit halb so vielen Stimmen die Hälfte.

### 74b Abschnitt Parteiidentifikation, Startwert

Alter Text

Die Hauptpartei jedes Milieus steht dabei fest auf der Obergrenze, die übrigen Werte bleiben höchstens ein Viertel der Obergrenze neben der Wahlgeschichte (bei den Drusen die Hälfte).

Neuer Text

Geeicht wird wie bisher ein Wert je Milieu und Partei, die Hauptpartei des Milieus mit 1, die übrigen höchstens ein Viertel neben der Wahlgeschichte (bei den Drusen die Hälfte). In einem Milieu mit mehreren Flügeln wird dieser Wert vor dem Spiel einmal auf die Zellen verteilt, weil es je Flügel weder Wahlgeschichte noch Daten gibt. Je Anteil sammelt er sich in dem Flügel, dem die Partei am nächsten steht (Wert des Milieus mal exp(10 mal Nähe) (S), geteilt durch das nach Anteil der Flügel gewogene Mittel, höchstens 1). In jeder Zelle steht danach die Partei mit dem höchsten Wert auf der Obergrenze, das ist die Hauptpartei der Zelle. Mehrere Parteien können in einer Zelle auf der Obergrenze stehen.

Warum. Mit einer Hauptpartei je Milieu hingen die kompromisslosen Linken mit 100 an der Arbeitspartei. Gemessen und verworfen sind drei andere Regeln. Erstens Hauptpartei je Flügel aus der Nähe allein (bei den pragmatischen Traditionellen wäre es Yesh Atid, bei den Drusen Shas). Zweitens die Werte je Flügel frei eichen (Land, 10 Städte und 5 Sektoren bewegen keinen der 9 freien Werte, Fehler 0,1360 vorher und nachher). Drittens genau eine Hauptpartei je Zelle (Meretz fiel bei den pragmatischen Linken auf 0,19 und ohne Ausgangswert auf 3,24 % unter die Hürde).

Startwerte (Zeilen pragmatisch, prinzipientreu, kompromisslos, je Flügel)

| Milieu, Flügel | Partei | pragmatisch | prinzipientreu | kompromisslos |
| --- | --- | --- | --- | --- |
| Zentrum, Friedenslager | Arbeitspartei und Hatnua | 1,00 | 1,00 | 1,00 |
| Zentrum, Friedenslager | Meretz | 1,00 | 1,00 | 1,00 |
| Zentrum, Friedenslager | Yesh Atid | 0,13 | 0,02 | 0,01 |
| Zentrum, Liberale Mitte | Yesh Atid | 1,00 | 1,00 | 1,00 |
| Zentrum, Liberale Mitte | Arbeitspartei und Hatnua | 0,42 | 0,13 | 0,01 |
| Traditionelle, Nationaler Flügel | Likud | 1,00 | 1,00 | 1,00 |
| Traditionelle, Nationaler Flügel | Shas | 0,66 | 0,59 | 0,19 |
| Traditionelle, Sozialer Flügel | Shas | 1,00 | 1,00 | 1,00 |
| Traditionelle, Sozialer Flügel | Likud | 0,15 | 0,04 | 0,05 |
| Nationalreligiöse, Kahanisten | Otzma | 1,00 | 1,00 | 1,00 |
| Nationalreligiöse, Hauptströmung | Otzma | 0,10 | 0,21 | 0,28 |

Alle Werte stehen in daten/exakt_ar2.json (vg_fluegel), gerechnet mit uebergabe/diag/bind_fluegel_eich.py. Die Startwahl 2015 bleibt genau (Einzeltest grün).

Befund, nicht behoben. Die Fortschreibung je Zelle trägt die Sammlung im Flügel wieder ab. Nach der Wahl 2015 steht Meretz im Friedenslager bei 0,83, 0,80, 0,86, im Januar 2019 bei 0,67, 0,63, 0,75, weil die Zionistische Union als Liste in jeder Zelle die stärkste ist und alle Stimmen der Liste bei beiden Partnern zählen. Shas fällt im sozialen Flügel von 1,00 auf 0,62 bis 0,81, der Likud steigt dort von 0,15 auf 0,20 bis 0,40. Meretz fehlt im April 2019 in 18 von 36 Läufen (v113 8, Grenze 9).

## 75 Bindung mit Bedingung (von Pascal gewünscht, Werte S, Folgeauftrag zu v7, Punkt 3)

Abschnitt Pragmatisch, prinzipientreu und kompromisslos, neuer Absatz vor „Die Teilung bestimmt auch die Wahlbeteiligung“

Neuer Text

Die Bindung gilt unter Bedingung. Macht eine Partei ein Zugeständnis auf einer Kernachse eines Milieus (ein Koalitionsgesetz der Partner in die Richtung, die das Milieu ablehnt und die sie selbst nicht wollte) oder tritt sie in eine Regierung des anderen Lagers ein, sinkt die Bindung an sie sofort, bei den Pragmatischen um 5 %, bei den Prinzipientreuen um 25 %, bei den Kompromisslosen um 50 % (S). Regierung des anderen Lagers heißt, die Mehrheit der Sitze der übrigen Partner gehört nicht zum Lager der Partei (Lager wie in der Verhandlung). Tolerierer zählen halb. Die Obergrenzen 50, 80 und 100 bleiben. Gilt für alle Parteien und Milieus.

Warum so. Mit der Abneigung der Wähler als Maß für das andere Lager hätten Shas und UTJ in jeder Regierung des Likud Bindung verloren (Abneigung der Ultraorthodoxen gegen den Likud 1,5 Stufen). Ein Haltungswechsel aus eigenem Antrieb zählt nicht als Zugeständnis. Gemessen in v117, der Likud verlor so in 36 Läufen 259 mal Bindung in einem Milieu, Netanyahu wurde 17 statt 11 mal gestürzt.

Gemessen (v119, 36 Läufe). Die Ausnahme beim Ablegen des Rats (prinzipientreue und kompromisslose Wähler verlieren ein Viertel) trifft jetzt genau diese Gruppen. Arbeitspartei 2020, Gantz 2020 und Yamina 2021 gibt es im Spiel so nicht (keine große Mittepartei, Gantz 4 bis 10 Sitze), der Bruch trifft vor allem 2024 bis 2026 das Jüdische Heim und Tkuma. Die Messung an den drei Vorbildern steht deshalb aus.

## 76 Teilung ähnlicher Parteien je Zelle (Folgeauftrag zu v7, Punkt 4)

Abschnitt Neue und ähnliche Parteien, Zeile Ähnliche Parteien, neuer Satz am Ende

Neuer Text

Gerechnet wird je Zelle aus Milieu, Flügel und Anteil. Wie stark die ähnliche Partei ist, zählt in der Zelle, und frei ist nur der Teil der Wähler, der in der Zelle nicht an die Partei gebunden ist.

Warum. Gemessen (uebergabe/diag/nutzen_zelle.py). Mit dem Wert des Milieus galt Otzma bei den Kahanisten, wo sie Hauptpartei ist, zu 80 % als frei und verlor als kleinste von drei ähnlichen Parteien 0,89 Nutzen bei den Pragmatischen und 0,35 bei den Prinzipientreuen. Otzma lag dort hinter dem Jüdischen Heim.

## 77 Flügel verschieben sich (von Pascal gewünscht, Ausgestaltung Entscheidung offen, Werte S, Folgeauftrag zu v7, Punkt 5)

Abschnitt Wie sich die Anteile verschieben, neuer Absatz am Ende

Neuer Text

Auch die Anteile der Flügel eines Milieus bewegen sich, nach demselben Muster und Tempo. Jede Woche wechselt der Bruchteil 0,4 % je Punkt und Jahr vom verlierenden zum gewinnenden Flügel, die Anteile laufen zur Ruhelage zurück (die Lücke halbiert sich in 4 Jahren), die Ruhelage folgt den Erstwählern mit 2,5 % je Jahr. Die Punkte kommen aus den Stimmungen je Achse, die es schon gibt, also der Stimmung auf Sicherheit nach Anschlägen und Krieg und den Strömungen (etwa Richtung Verhandlungslösung nach einem Friedensprozess). Schlechte Lebenslagen (Wohnen, Inflation, Arbeitslosigkeit, Armut) drücken auf der Achse Wirtschaft Richtung Sozialstaat, 5 Punkte je voller Stufe Druck (S). Ein Flügel gewinnt, wenn er auf der Achse in der Richtung der Stimmung liegt. Punkte eines Flügels = Summe über die Achsen aus Gewicht der Achse im Milieu mal Stimmung mal Lage des Flügels (Mitte seines Teils der Spanne gegen die Mitte der Spanne, −1 bis 1). Kein Flügel ist einzeln eingetragen.

Gemessen (ein Lauf). Kahanisten 0,120 beim Start, 0,128 Anfang 2017, 0,148 Anfang 2019, 0,157 Anfang 2022. Friedenslager 0,400, 0,397, 0,399. Sozialer Flügel 0,220, 0,218, 0,218, er wächst nicht, weil die Stimmung auf Sicherheit den nationalen Flügel stärker zieht als die Lebenslagen den sozialen.

Startanteil der Kahanisten. Otzma allein im Land im Startbild 2015 bei Anteil 0,12 1,76 %, bei 0,15 1,91 %, bei 0,18 2,06 %, bei 0,20 2,17 %. Echt September 2019 1,88 %, das passt zu 0,15. Im Spiel steht der Flügel Anfang 2019 von selbst bei 0,148. Der Startwert 0,12 bleibt.

## 78 Haftung für das Ressort (von Pascal entschieden, Werte S, Folgeauftrag zu v7, Punkt 7)

Abschnitt Laune und Tempo, Tabelle der Auslöser, neue Zeile hinter „Lebenslagen und Kennzahlen“

Neuer Text

| schlechte Kennzahl im Bereich eines Ressorts | 15 mal Druck der Kennzahl im Milieu mal Gewicht der Kennzahl im Milieu | Ergebnis | die Partei, die das zuständige Ressort führt |

Dazu ein Satz unter der Tabelle. Zuständig sind die Ressorts der Gesetze, mit denen sich die Kennzahl verbessern lässt, zu gleichen Teilen je Gesetz (Wohnen zu zwei Dritteln Bau, Verkehr und Infrastruktur, zu einem Drittel Finanzen, Sicherheit je zur Hälfte Verteidigung und Amt des Ministerpräsidenten). Ein Ressort ohne Halter führt der Regierungschef. Bei der Wahl zählt der Ärger mit dem Nutzen je Punkt Laune wie bei der Partei des Regierungschefs. Gilt für alle Ressorts und Parteien.

Gemessen. Kulanu führt im Spiel nach der Wahl 2015 Finanzen und Bau, die Haftung für das Wohnen beträgt 12,5 bis 14 Punkte über alle Milieus, im Nutzen etwa 0,08 im Zentrum und in der Peripherie und 0,04 bei den Traditionellen. Kulanu im April 2019 Mitte 11 Sitze (v118 ohne Haftung 10, echt 4). Der Likud haftet für die Sicherheit mit 14 bis 30 Punkten, mehr als Kulanu für das Wohnen. Likud April 2019 Mitte 27 (v118 30), in v119 sind aber auch die Punkte 5 und 8 und die Änderung bei den Kahanisten neu, der Anteil der Haftung ist nicht einzeln gemessen (Schalter KT_AUS=haftung). Wahlen 2019 bis 2022 Mitte 2 wie vorher. Gegenvorschlag, Entscheidung offen: gehaftet wird nur für die Verschlechterung gegen den Stand beim Amtsantritt, nicht für den Stand selbst. Die Sicherheitslage steht im Spiel dauernd bei etwa 50, der Halter der Verteidigung haftet so immer.

## 79 Bonus für den amtierenden Ministerpräsidenten (von Pascal entschieden, Wert S, Folgeauftrag zu v7, Punkt 8)

Abschnitt Chef, Abstimmung über den Vorsitz, neuer Satz

Neuer Text

Ein amtierender Ministerpräsident bekommt in der Abstimmung über den Vorsitz 15 Punkte Zustimmung in jeder Gruppe (S, so viel wie nach einem Wahlsieg höchstens), weil die Partei mit ihm das Amt verlöre. Gilt für jeden, der das Amt hält.

Gemessen. Netanyahu gestürzt in 1 von 36 Läufen (v118 ohne den Bonus 8, v113 9, echt keinmal).

## 80 Kahanisten und Otzma (Folgeauftrag zum Zwischenbericht v8-1, Vorschlag von Pascal und dem anderen Claude, Entscheidung offen)

### 80a Positionen der Parteien, Achse Religion, Zeile Otzma

Alter Text

| Otzma | +65 | seit der Trennung von Yachad +55, mehr Religion im Staat. Yishais ultraorthodoxe Wähler gehören jetzt zu Yachad (Religion +80) |

Neuer Text

| Otzma | +65 | seit dem 6. Dezember 2026 +80 (S), Staat nach der Halacha, mindestens so hoch wie Tkuma (+75). Von den Ultraorthodoxen trennen sie Nation (Otzma 100, UTJ 50, Shas 55) und Sicherheit, nicht die Religion |

### 80b Tabelle Flügel aus 65b, Zeilen der Nationalreligiösen

Alter Text

| Nationalreligiöse | Religiöser Zionismus | 0,88 | 0 | + | + | 0 | + | S 0 bis 0,8, N 0 bis 0,8 |
| Nationalreligiöse | Radikale Rechte | 0,12 (S) | 0 | 0 | + | + | + | S 0,8 bis 1, N 0,7 bis 1, F 0,6 bis 1, R 0 bis 0,6 |

Neuer Text

| Nationalreligiöse | Hauptströmung | 0,88 | 0 | + | + | 0 | + | S 0 bis 0,8, N 0 bis 0,8 |
| Nationalreligiöse | Kahanisten | 0,12 (S) | 0 | + | + | + | + | S 0,8 bis 1, N 0,7 bis 1, F 0,6 bis 1 |

In 65 bis 73 heißen die Flügel noch Religiöser Zionismus und Radikale Rechte, gemeint sind Hauptströmung und Kahanisten.

Gemessen (Startbild, ohne Ausgangswert, jede Partei allein, Anteil von Otzma in %)

| Gruppe | vorher | nachher |
| --- | --- | --- |
| Traditionelle, nationaler Flügel, pragmatisch | 0,2 | 0,2 |
| Traditionelle, sozialer Flügel, pragmatisch | 0,0 | 0,0 |
| Ultraorthodoxe, pragmatisch | 0,8 | 0,9 |
| Kahanisten pragmatisch, prinzipientreu, kompromisslos | 18,6, 37,7, 62,9 | 17,3, 25,0, 58,0 |
| Kahanisten zusammen, Otzma gegen Jüdisches Heim | 39,0 gegen 28,1 | 31,0 gegen 33,8 |
| Otzma allein im Land mit Ausgangswert | 1,74 | 1,76 |

Kritisch. Otzma gewinnt bei Traditionellen und Ultraorthodoxen nichts zurück, das Problem mit Marzel kommt nicht wieder. Aber bei den Kahanisten liegt Otzma jetzt knapp hinter dem Jüdischen Heim. Mit Religion als harter Achse rückt der Flügel an Tkuma (Religion +75) und das Jüdische Heim (+55), die Prinzipientreuen stehen bei Religion +55, Otzma bei +80. Die Bindung von Tkuma und dem Jüdischen Heim an die prinzipientreuen Kahanisten steigt von 0,76 auf 0,99. Gegenvorschlag geprüft, die Kahanisten in die obere Hälfte der Spanne bei der Religion setzen (Mitte 65, 70, 75), bringt 32,0 gegen 33,5 und ist nicht gebaut.

## 81 Feste Prüfung, zu Hause und wer wählt wen (Folgeauftrag zu v7, Punkte 4 und 11, kein Doc-Text, Prüfskript)

uebergabe/diag/richtung_pruefung.py, als Test tests/test_richtung.py. Der Test ist rot, das ist der Befund.

Zu Hause (Entscheidung von Pascal). Eine Partei ist in jedem ihrer Zielmilieus zu Hause, und zwar in dem Flügel, dem sie am nächsten steht. Für alle gleich gerechnet.

| Prüfung | Ergebnis | Wertung |
| --- | --- | --- |
| Otzma im Flügel Hauptströmung (alte Umkehrung) | entfällt, Otzma ist bei den Kahanisten zu Hause | erledigt |
| Jüdisches Heim bei den Traditionellen, nationaler Flügel | 3,7, 0,8, 0,6 % | bleibt. Ursache ist nicht die Geometrie, das Jüdische Heim hat dort keine Wahlgeschichte und keine Bindung, der Likud steht bei den Kompromisslosen mit 100 bei 98 % |
| Arbeitspartei im Friedenslager als gemäßigte Partei | 31,5, 44,6, 39,8 % | neu. Sie soll bei den Kompromisslosen schwächer sein als bei den Pragmatischen. Ursache ist die Bindung der Liste, Partner bekommen den Wert des stärksten, Hatnua steht bei den kompromisslosen Linken bei 0,98 |
| Friedenslager pragmatisch, Arbeitspartei vorn | Arbeitspartei 31,5, Meretz 24,7, Hatnua 22,9 | passt |
| Friedenslager kompromisslos, Meretz vorn | Meretz 42,9, Arbeitspartei 39,8 | passt knapp |
| Liberale Mitte, Yesh Atid, Kulanu und Hatnua vorn | Yesh Atid 60,1, Arbeitspartei 14,0, Hatnua 8,5, Kulanu 7,1 | Abweichung |
| Nationalreligiöse pragmatisch (ganzes Milieu) | Jüdisches Heim 32,7, Likud 29,6, Tkuma 20,8, Otzma 6,4 | passt |
| Nationalreligiöse prinzipientreu | Jüdisches Heim 46,3, Tkuma 25,4, Likud 22,3, Otzma 5,1 | passt |
| Nationalreligiöse kompromisslos | Jüdisches Heim 46,6, Tkuma 34,4, Likud 9,5, Otzma 9,1 | Abweichung, Abstand Tkuma zum Jüdischen Heim 12 Punkte (Schwelle 10, S), Otzma 0,4 Punkte hinter dem Likud |
| Kahanisten, Otzma vorn | Otzma 31,0, Jüdisches Heim 33,8 | Abweichung seit 80, vorher 39,0 gegen 28,1 |

Die Nationalreligiösen werden für das ganze Milieu gewertet, beide Flügel nach Anteil zusammen. Schwellen (S). Viel Abstand höchstens die Hälfte, mit Abstand höchstens drei Viertel, knapp vor oder gleich höchstens 2 Punkte dahinter, ähnlich höchstens 10 Punkte auseinander, kaum höchstens 10 %.

Ursache der Abweichung in der liberalen Mitte, gemessen (Nutzen bei den Pragmatischen). Die Arbeitspartei bekommt als zweite Bewerberin um das Amt 0,31 (Wahl des Regierungschefs), Hatnua verliert allein angetreten 0,31 durch die Teilung mit der Arbeitspartei, und Kulanu steht bei Religion (−10 gegen −55) und Sicherheit (+30 gegen −14) weiter weg als die Arbeitspartei (Nähe −0,34 gegen −0,18). Das Zentrum ist kein Zielmilieu von Kulanu. Entscheidung offen, ob die Erwartung für diese Zeile so bleibt.

## 82 Gemessen, Likud und Shas, Startwahl, arabische Listen (Folgeauftrag zu v7, Punkte 6, 9, 10, ohne Änderung)

### Likud und Shas bei den Traditionellen am Startbild 2015 (uebergabe/diag/likud_shas.py)

| Ort | Traditionelle | Likud echt | Likud Modell | Shas echt | Shas Modell | Likud durch Shas echt | Modell |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sektor Entwicklungsstädte | 40 % | 38,3 | 40,3 | 14,9 | 6,4 | 2,6 | 6,3 |
| Jerusalem | 23 % | 24,5 | 20,8 | 12,1 | 12,6 | 2,0 | 1,6 |
| Tel Aviv-Jaffa | 22 % | 18,4 | 16,0 | 4,0 | 2,8 | 4,7 | 5,6 |
| Rischon LeZion | 34 % | 30,5 | 25,7 | 3,0 | 4,8 | 10,1 | 5,4 |
| Petach Tikwa | 34 % | 28,5 | 26,3 | 5,7 | 5,8 | 5,0 | 4,5 |
| Netanja | 41 % | 34,0 | 32,8 | 8,0 | 6,3 | 4,3 | 5,2 |
| Haifa | 27 % | 21,0 | 22,7 | 2,3 | 4,0 | 9,3 | 5,7 |
| Aschdod | 34 % | 32,0 | 30,6 | 10,7 | 8,1 | 3,0 | 3,8 |
| Be'er Scheva | 39 % | 38,3 | 35,0 | 6,5 | 6,3 | 5,9 | 5,5 |
| Sektor Ultraorthodoxe | 0 % | 2,3 | 2,7 | 26,6 | 32,4 | | |

In den Städten stimmt das Verhältnis (im Mittel echt 5,5, Modell 4,7, in vier Städten ist Shas im Modell zu stark, in vier zu schwach). Im Sektor Entwicklungsstädte fehlen Shas 8,5 Punkte, im Sektor Ultraorthodoxe hat sie 5,8 zu viel. Nicht berichtigt. Mehr sozialer Flügel im ganzen Land machte die Städte schlechter, die Flügel gelten landesweit. Gegenvorschlag, Anteil des sozialen Flügels je Region (Entscheidung offen).

### Wohin der Likud bis 2019 verliert (uebergabe/diag/likud_weg.py, 6 Läufe, Umfragebild Juni 2015 und Januar 2019, Punkte aller Stimmen)

| Milieu | Likud neu 2015 | 2019 | Likud v111 2015 | 2019 | Shas neu 2015 | 2019 |
| --- | --- | --- | --- | --- | --- | --- |
| Traditionelle | 13,10 | 13,63 | 12,70 | 12,58 | 2,61 | 2,85 |
| Säkulare Peripherie | 3,18 | 4,10 | 2,62 | 2,49 | | |
| Nationalreligiöse | 1,29 | 1,39 | 0,67 | 0,36 | | |
| Russischsprachige | 0,73 | 1,09 | 0,36 | 0,47 | | |
| Summe | 18,64 | 20,58 | 16,71 | 16,24 | 5,88 | 6,44 |

Zwischen den Wahlen verliert der Likud im neuen Stand keine Wähler, er gewinnt 1,9 Punkte (v111 minus 0,5). Bei den Traditionellen bleibt das Verhältnis zu Shas (5,0 und 4,8). Der Abstand zum echten Wert entsteht am Wahltag und im Parteiensystem. In einem zerlegten Lauf sinkt der Zusatz des Likud (Amt, Laune, Haftung) vom Wahltag 2015 zum Wahltag 2019 um 0,15 bis 0,17, seine Chance auf das Amt von 0,47 auf 0,40. Und die Umgebung ist eine andere als echt. In den sechs Läufen hält Kulanu im April 2019 8 bis 15 Sitze (echt 4), die Arbeitspartei mit oder ohne Hatnua 13 bis 23 (echt 6), Gantz tritt in einem Lauf an und holt 5 (echt 35). Der Likud bleibt außerhalb des Bands, April 2019 Mitte 27, echt 35. Ursache nicht behoben.

### Startwahl 2015 (36 Läufe v119)

| Liste | echt | häufigster Wert | Läufe genau | Spanne |
| --- | --- | --- | --- | --- |
| Zionistische Union | 24 | 24 | 14 | 21 bis 29 |
| Likud | 30 | 30 und 31 | 13 und 14 | 27 bis 36 |
| Vereinte Liste | 13 | 14 | 1 | 13 bis 14 |
| Kulanu | 10 | 9 | 5 | 8 bis 10 |
| Meretz | 5 | 4 | 11 | 4 bis 5 |
| Yesh Atid | 11 | 11 | 22 | 9 bis 13 |

Die Zionistische Union liegt in der Mitte bei 24 (in v113 genauso, 16 von 36 Läufen genau), in 4 Läufen bei 22 oder weniger. Ohne Spiel trifft die Startwahl jede Liste genau (Einzeltest). Im Spiel liegen Vereinte Liste (+1), Kulanu (−1) und Meretz (−1) in den meisten Läufen einen Sitz daneben. Woher die Streuung der Zionistischen Union und die drei festen Abweichungen kommen, ist nicht gemessen.

### Arabische Listen (36 Läufe v119)

| | Spiel | echt |
| --- | --- | --- |
| April 2019, eine Liste zu viert | 18 von 36 | nein |
| April 2019, Hadash allein und die anderen drei zusammen | 18 von 36 | nein |
| April 2019, zwei Listen zu zweit | 0 von 36 | ja (Hadash mit Ta'al, Ra'am mit Balad) |
| Sitze April 2019, Mitte | 14 | 10 |
| 2026, eine Liste zu viert | 21 von 36 | |
| Sitze 2026, Mitte | 14 | 19 (Ziel des Verlaufstests) |

Warum die Liste hält. In den 22 Läufen mit einer Wahl zwischen 2016 und April 2019 steht bei der letzten Aufstellung davor in 7 Läufen die Liste zu viert, und alle vier nennen als Grund die Hürde. In 15 Läufen ist sie in Hadash und die drei anderen zerfallen. Die Teilung von 2019 (Ta'al verlangt mehr Plätze und geht, danach Hadash mit Ta'al und Ra'am mit Balad) kommt im Spiel nicht vor, es gibt nie zwei Listen zu zweit. Warum Ta'al nicht zu Hadash geht, ist nicht gemessen. 2026 ist nicht weiter untersucht.

## 83 Stimmen für eine gemeinsame Liste binden nur an den gewählten Partner (von Pascal entschieden, Folgeauftrag zu v8, Punkt 1)

Abschnitt Parteiidentifikation

Alter Text

Wer eine gemeinsame Liste wählt, zählt bei allen Parteien der Liste.

Neuer Text

Wer eine gemeinsame Liste wählt, stärkt nur die Bindung an den Partner, den er auf der Liste nimmt. Das Modell kennt den Anteil je Partner in jeder Zelle.

Der alte Satz steht im Doc sinngemäß bei der Fortschreibung der Bindung nach Wahlen, im Code wörtlich (kern/waehler.py, bindung_nach_wahl). Schalter KT_AUS=liste_alle rechnet wie vorher.

Gemessen. Die Entscheidung hilft Meretz kaum. Bindung im Friedenslager nach der Wahl 2015 0,86, 0,81, 0,86 (vorher 0,83, 0,80, 0,86), Anfang 2019 0,82, 0,78, 0,82 (vorher 0,67, 0,63, 0,75). Meretz ohne Sitz im April 2019 in 20 von 36 Läufen (v119 18, Ziel höchstens 9), 2022 in 6 (v119 15).

Ursache, gemessen (uebergabe/diag/meretz_2019.py). Nicht die Liste drückt das Ziel, sondern die Arbeitspartei allein. Am Wahltag 2015 wählen die kompromisslosen Linken im Spiel zu 65 % die Arbeitspartei und zu 27 % Meretz, die prinzipientreuen 66 zu 24, obwohl Meretz ihnen näher steht (Nähe −0,02 gegen −0,19) und beide dieselbe Bindung haben. Den Unterschied macht der Ausgangswert (Arbeitspartei 0,95, Meretz 0,60), der Bonus für das Amt (0,31 gegen 0,26) und der Abzug an der Hürde (Meretz −0,12), bei den Kompromisslosen mal Streuung 3. Nach der Wahl halbiert sich der Ausgangswert von Meretz auf 0,30. In einem Lauf mit Neuwahl im Oktober 2015 fällt Meretz so von 3,99 auf 2,41 %, die Umfrage beim Ereignis Listen zeigte noch 4,25 %.

Hadash. Die Bindung an Hadash bei den arabischen Bürgern steht nach der Wahl 2015 bei 0,95, 1,00, 0,99, Anfang 2019 bei 0,88, 0,93, 0,92. Ra'am 0,93, 0,83, 0,69, Balad 0,84, 0,82, 0,93, Ta'al 0,84, 0,76, 0,73. Hadash verliert nicht an Ra'am und Ta'al.

## 84 Haftung nur für die Verschlechterung seit Amtsantritt (von Pascal entschieden, ersetzt in 78 den Satz zur Größe)

Alter Text (aus 78)

| schlechte Kennzahl im Bereich eines Ressorts | 15 mal Druck der Kennzahl im Milieu mal Gewicht der Kennzahl im Milieu | Ergebnis | die Partei, die das zuständige Ressort führt |

Neuer Text

| Kennzahl im Bereich eines Ressorts verschlechtert sich | 15 mal (Druck der Kennzahl im Milieu heute minus Druck an dem Tag, an dem die Partei das Ressort übernahm, mindestens 0) mal Gewicht der Kennzahl im Milieu | Ergebnis | die Partei, die das zuständige Ressort führt |

Gemessen (6 Läufe, Januar 2019). Kulanu haftet für das Wohnen mit 0 bis 5,7 Punkten über alle Milieus (vorher 12,5 bis 14), der Likud für die Sicherheit in einem verfolgten Lauf je nach Zeitpunkt mit 11 bis 24. Likud April 2019 Mitte 29,5 (v119 27).

## 85 Ansehen der Minister folgt den Kennzahlen ihres Ressorts (von Pascal entschieden, Wert S, Folgeauftrag zu v8, Punkt 3)

Das Doc hatte die Regel nicht. Dort bewegt nur ein Gesetz das Ansehen des Ministers (plus oder minus 2) und die Regierungsbilanz das des Ministerpräsidenten.

Abschnitt Bekanntheit und Beliebtheit, neue Zeile

Neuer Text

| Minister, Kennzahlen des Ressorts | jeden Monat. Steigt der Druck der Kennzahlen seines Ressorts über den Stand bei seinem Amtsantritt, bekommt er einen Stoß von minus 20 Punkten je voller Stufe Druck (S), sinkt er wieder, die Hälfte davon nach oben, nie über den Stand beim Amtsantritt hinaus. Druck ist das Mittel über die Milieus nach Größe, mit dem Gewicht der Kennzahl im Milieu und dem Anteil des Ressorts an den Gesetzen, die die Kennzahl verbessern. Gilt für alle Minister. Ist der Minister Chef seiner Partei, wirkt es über den Kandidaten auf die Partei |

Gemessen (6 Läufe, Januar 2019). Kahlon hält in 3 von 6 Läufen noch die Finanzen, sein Ansehen steht bei 50 bis 57 (Start 55). Kulanu April 2019 Mitte 10,5 Sitze (v119 11, echt 4). Die Regel greift nicht, weil sich die Kennzahl im Spiel kaum verschlechtert. Die Wohnpreise liegen Anfang 2019 im Mittel der Regionen bei 1,02 bis 1,05 mal dem Stand von 2015, der Druck beginnt bei 0,9 und ist bei 1,2 voll. Die echte Entwicklung der Wohnpreise 2015 bis 2018 habe ich nicht nachgeschlagen.

## 86 Probepartei mit Haltung zu den Kerninteressen (Folgeauftrag zu v8, Punkt 2, Berichtigung, kein neuer Doc-Text)

Das Doc (Haltung neuer Parteien) gibt einer neuen Partei zu jedem Kerninteresse ihrer Zielmilieus die Haltung des Milieus. In der Probeumfrage vor der Gründung stand die Partei bei allen Kerninteressen auf 0. Sie lag damit in ihren Zielmilieus 0,30 Nutzen hinter dem, was sie nach der Gründung hat, und 0,30 bis 0,45 hinter jeder bestehenden Partei. Jetzt gilt die Regel auch in der Probeumfrage (Schalter KT_AUS=probe_ki rechnet wie vorher).

Gemessen (uebergabe/diag/gantz_nutzen.py, Dezember 2018, ein Lauf, vorher und nachher mit etwas anderem Verlauf)

| | vorher | nachher |
| --- | --- | --- |
| Probeumfrage Gantz | 6,2 Sitze | 7,1 Sitze |
| Liberale Mitte prinzipientreu, Anteil Gantz | 7,7 % | 13,6 % |
| Liberale Mitte pragmatisch | 15,4 % | 16,7 % |
| Friedenslager pragmatisch | 11,7 % | 12,5 % |

Nutzen von Gantz gegen die anderen (nach der Berichtigung, Liberale Mitte, pragmatisch und prinzipientreu)

| Partei | Nähe | Bindung | Kerninteressen | Kandidat | Ausgangswert | Zusatz |
| --- | --- | --- | --- | --- | --- | --- |
| Gantz pragmatisch | −0,16 | 0 | 0,30 | 0,22 | 0 | 0 |
| Arbeitspartei pragmatisch | −0,26 | 0,33 | 0,45 | −0,11 | 0,24 | 0,08 |
| Yesh Atid pragmatisch | −0,05 | 0,28 | 0,45 | −0,15 | −0,01 | 0,03 |
| Gantz prinzipientreu | −0,15 | 0 | 0,30 | 0,11 | 0 | 0 |
| Arbeitspartei prinzipientreu | −0,57 | 0,44 | 0,45 | −0,06 | 0,24 | 0,08 |
| Yesh Atid prinzipientreu | −0,17 | 0,57 | 0,45 | −0,08 | −0,01 | 0,03 |

Kulanu im Startbild 2015 zum Vergleich. Kulanu hat ebenfalls keine Bindung und einen Kandidatenwert von 0,08 bis 0,40, steht aber bei den pragmatischen Traditionellen und in der Peripherie ohne nahen Gegner (Nähe −0,29 gegen Likud −0,99). Gantz tritt in ein besetztes Feld, Yesh Atid steht der liberalen Mitte näher und hat dort Bindung.

Warum die Wähler der Arbeitspartei nicht kommen, gemessen.

1. Die pragmatischen kommen zum Teil. Friedenslager pragmatisch Gantz 12,5 %, Arbeitspartei 21,9 %, liberale Mitte pragmatisch Gantz 16,7 %, Arbeitspartei 14,9 % (die Werte der Arbeitspartei aus der Messung vor der Berichtigung).
2. Die prinzipientreuen und kompromisslosen Linken kommen nicht, Gantz steht ihnen fern (Nähe −0,93 und −1,36, Sicherheit +30 gegen −45 und −58 im Friedenslager) und die Arbeitspartei hat dort die volle Bindung (0,70 und 0,88). Das passt zu echt, Arbeitspartei und Meretz hielten 2019 zusammen 10 Sitze, etwa die Größe des Friedenslagers.
3. Der Überschuss der Arbeitspartei kommt aus der liberalen Mitte und den anderen Milieus. Dort ist ihre Bindung seit 2015 gewachsen (liberale Mitte beim Start 0,42 und 0,13, Anfang 2017 0,67 und 0,50), weil die Zionistische Union 2015 dort stark war, und sie bekommt als zweitstärkste Liste den Bonus für das Amt. Solange sie Zweite ist, bleibt sie es. Die Liste mit der Arbeitspartei hält im April 2019 in der Mitte 20 Sitze (echt 6).

Nicht behoben. Die Wurzel ist, dass die 7 Punkte, die der Zionistischen Union 2015 ohne Ausgangswert fehlen (11,5 statt 18,7 %), im Ausgangswert stecken (1,42 je Liste) und von dort in die Bindung wandern, statt als Stimmen für die Herausforderin zu gelten, die zur nächsten Herausforderin wechseln. Der Bonus für das Amt gibt der Zweiten weniger als dem Ersten (2015 Chance 0,25 gegen 0,47, im Nutzen 0,27 gegen 0,50). Vorschlag, Entscheidung offen: der Bonus für das Amt geht in jedem Lager an die stärkste Liste des Lagers, gleich groß für Regierung und Herausforderin, mal Knappheit. Danach Start neu eichen. Das ändert die Eichung des ganzen Starts und ist nicht gebaut.

Gemessen nach den Änderungen dieser Runde (v120 gegen v119)

| | v119 | v120 | echt |
| --- | --- | --- | --- |
| Gantz bei der Wahl April 2019 dabei | 7 von 36 Läufen | 11 von 36 | ja |
| Sitze der Liste mit Gantz (10 %, Mitte, 90 %) | 4, 8, 17 | 6, 11, 14 | 35 |
| größte Liste der Mitte April 2019, Mitte | 19 | 20 | 35 |
| Mittepartei über 30 Sitze 2019 bis 2020 | 1 von 36 | 2 von 36 | ja |
| Likud April 2019, Mitte | 27 | 29,5 | 35 |
| Wahlen 2019 bis 2022, Mitte | 2 (außerhalb) | 3 (im Band 1 bis 5) | 5 |

## 87 Gemessen, sozialer Flügel je Region, Startwahl, Bindung mit Bedingung, Tibi (Folgeauftrag zu v8, Punkte 4 bis 7)

### Sozialer Flügel je Region (Punkt 4, nicht gebaut)

Die Daten des Spiels haben je Region nur Wahlberechtigte, Milieus, Wohnpreise und Sicherheitslage. Lebenslagen gibt es je Milieu, nicht je Region. Als einzige Annäherung habe ich die Wohnpreise 2015 geprüft, sie taugen nicht.

| Stadt | Wohnpreis 2015 | Shas echt durch Shas Modell |
| --- | --- | --- |
| Tel Aviv-Jaffa | 2737 | 1,43 |
| Jerusalem | 1902 | 0,96 |
| Rischon LeZion | 1567 | 0,63 |
| Petach Tikwa | 1470 | 0,98 |
| Netanja | 1457 | 1,27 |
| Aschdod | 1345 | 1,32 |
| Haifa | 1337 | 0,58 |
| Be'er Scheva | 932 | 1,03 |

Die billigste Stadt liegt richtig, die teuerste braucht mehr Shas, Haifa weniger. Ein Flügelanteil nach Wohnpreis verschöbe Be'er Scheva (heute 6,3 gegen echt 6,5 %) und half den Entwicklungsstädten nur zum Teil, dort bräuchte der soziale Flügel etwa 80 % der Traditionellen (Ü), um Shas von 6,4 auf 14,9 % zu bringen. Entscheidung offen. Ich brauche von Pascal oder dem anderen Claude eine Kennzahl der Lebenslagen je Region (Arbeitslose und Rentner je Region wie im Profil der Milieus), dann baue ich es.

### Startwahl 2015 (Punkt 5, Ursache nicht gefunden)

uebergabe/diag/startwahl.py, Stimmen am Wahltag in %, Mittel über 6 Läufe, ohne den Zufall am Wahltag

| Liste | echt | Spiel | Abweichung |
| --- | --- | --- | --- |
| Likud | 23,40 | 23,60 | +0,20 |
| Zionistische Union | 18,67 | 18,86 | +0,19 |
| Vereinte Liste | 10,61 | 10,76 | +0,16 |
| Yesh Atid | 8,82 | 8,47 | −0,35 |
| Kulanu | 7,49 | 7,32 | −0,17 |
| Meretz | 3,93 | 3,79 | −0,14 |
| Yachad | 2,97 | 2,75 | −0,22 |

Die drei großen Listen liegen 0,16 bis 0,20 Punkte über dem Ziel, vier kleinere 0,14 bis 0,35 darunter. Das reicht, damit bei der Vereinten Liste, Kulanu und Meretz je ein Sitz kippt. Die Eichung selbst trifft auf 0,05 Punkte. Die Abweichung entsteht in den zehn Wochen bis zur Wahl. Sie bleibt, wenn ich erwartete Koalition, Haftung, Koalitionsärger, Mobilisierung oder Empörung abschalte. Welcher Teil sie erzeugt, habe ich nicht gefunden. In einem von 7 Läufen schließt sich Meretz vor der Wahl 2015 der Zionistischen Union an (29 Sitze).

### Bindung mit Bedingung an echten Fällen (Punkt 6)

v120, Einträge 2019 bis 2022 in 36 Läufen, je Milieu gezählt. Jüdisches Heim 17, Tkuma 15, Shas 12, Partei Danon 10, Partei Gantz 6, Yesh Atid 5, Otzma 3, UTJ 2. Gantz tritt also in einzelnen Läufen in eine Regierung des anderen Lagers ein und verliert Bindung. Die Arbeitspartei kommt nicht vor. Für eine Messung an Arbeitspartei 2020 und Yamina 2021 reicht das nicht, es gibt im Spiel weiter keine Mittepartei, die die Wahl 2019 bestimmt.

### Wie Tibi die Hürde sieht (Punkt 7, uebergabe/diag/tibi_huerde.py, 6 Läufe, Januar 2019)

| Aufstellung | Anteil im Land im Spiel | Chance zu scheitern im Spiel | echt Anfang 2019 |
| --- | --- | --- | --- |
| Ta'al allein | 1,0 bis 2,0 % | 81 bis 95 % | eine Umfrage nach dem Austritt gab Ta'al 43 % der arabischen Stimmen und 6 Sitze |
| Hadash mit Ta'al | 4,9 bis 7,9 % | 0 bis 15 % | Umfragen 6 bis 7 Sitze, Ergebnis 6 Sitze |
| Ra'am mit Balad | 4,0 bis 5,9 % | 5 bis 32 % | Umfragen um 4 Sitze oder darunter, Ergebnis 4 Sitze |
| Hadash allein | 4,1 bis 6,1 % | 5 bis 30 % | |
| alle vier | 8,8 bis 12,9 % | 0 % | 2015 10,6 % |

Im Spiel ist Ta'al allein chancenlos, echt war Tibi der beliebteste arabische Politiker und ging mit dieser Umfrage in der Hand. Das Spiel gibt Ta'al auf einer Liste den Wähleranteil 1,46 % aus dem Schlüssel von 2013 (Ra'am und Ta'al 3 zu 2), Tibis Werte (Bekanntheit 80, Ansehen 65, Odeh 55 und 60) wiegen das nicht auf. Stark ist im Spiel Hadash allein, deshalb zerfällt die Liste in Hadash und die drei anderen statt in zwei Paare. Quellen: [Middle East Monitor](https://www.middleeastmonitor.com/?p=325865), [Israel Hayom](https://www.israelhayom.com/2019/02/25/israel-hayom-i24news-poll-predicts-62-seats-for-the-right), [Dayan Center](https://dayan.org/content/deck-titanic-arab-politics-israel-and-2019-elections). Nicht geändert. Vorschlag, Entscheidung offen: der Wähleranteil eines Partners auf der Liste folgt auch dem Kandidaten (Bekanntheit und Ansehen des Chefs im Milieu), nicht nur dem letzten getrennten Antritt.

## 88 Feste Prüfung nach den Entscheidungen 6 und 7 (Prüfskript)

| Zeile | neu | Ergebnis |
| --- | --- | --- |
| Liberale Mitte | Yesh Atid vorn, Hatnua vor Meretz und Likud | passt (60,1, Hatnua 8,5, Meretz 4,1, Likud 2,5) |
| Kahanisten | Otzma vorn bei den Kompromisslosen | passt (58,0 gegen 19,7) |

Rot bleiben die Arbeitspartei im Friedenslager (31,5, 44,6, 39,8 %), das Jüdische Heim bei den Traditionellen (3,7, 0,8, 0,6 %) und die kompromisslosen Nationalreligiösen (Jüdisches Heim 46,6, Tkuma 34,4, Likud 9,5, Otzma 9,1). Otzma allein im Land 1,76 % (Hauptmaßstab etwa 1,9 %).

## 89 Nachfolge ohne den Zurückgetretenen (Fehler, Folgeauftrag zu v9, Punkt 1)

Abschnitt Chef, Zeile Nachfolge. Suchen „treten die beiden mit dem höchsten Politikerwert an“, ersetzen durch „treten die beiden mit dem höchsten Politikerwert an, der bisherige Chef ist nicht dabei“. Im Code schloss nachfolge den alten Chef nicht aus, Herzog trat zurück und wurde sein eigener Nachfolger. Messung v123, 38 Rücktritte, in keinem wird der Zurückgetretene sein eigener Nachfolger.

## 90 Feste Prüfung früher Wahlen (Prüfskript, kein Doc-Text)

Neue Zeile in tests/verlauf/auswertung.py, Läufe mit Knessetwahl zwischen 17.03.2015 und 30.06.2018, echt 0, grün bei höchstens einem Viertel der Läufe (S). Die Prüfung 2016 bis 2018 bleibt. Messung, v120 23 von 36, v121 27, v122 24, v123 20 (davon 17 mit zweiter Wahl 2015). Die Prüfung ist rot, Ursache und Vorschlag stehen in der Problemliste v10, Punkt 1.

## 91 Beliebtheit des Chefs folgt den Umfragen (von Pascal vorgegeben, Werte S, Punkt 5)

Abschnitt Beliebtheit, neue Zeile nach „neuer Chef“.

Neuer Text. | Umfragen | an jedem Umfragetermin bekommt der Chef jeder Partei 0,5 je Sitz, um den sich der Umfrageschnitt seiner Liste (Mittel der letzten 3 Termine) seit dem letzten Termin geändert hat, höchstens 3 je Termin (S). Bei gemeinsamen Listen nach dem Anteil der Partei an den Sitzen der Liste. Gilt für alle Chefs. Am Wahltag zählt nur noch die Überraschung gegen die letzten Umfragen, der Vergleich beginnt danach neu |

Vorbild, Herzog fiel mit den Umfragen der Union 2016. Die Beliebtheit steht nicht in den Laufdateien, eine Messung über 36 Läufe fehlt deshalb. Mittelbar gemessen ist die Folge, siehe 92.

## 92 Schwacher Chef auch nach Umfragen (von Pascal vorgegeben, Wert S, Punkt 6)

Abschnitt Gegen den Chef. Neuer Satz nach der Bedingung zur Bilanz. „Schwach ist ein Chef auch, wenn der Umfrageschnitt seiner Liste mindestens ein Viertel unter ihrem letzten Wahlergebnis liegt (S). Die Sperren gelten weiter.“

Vorbild, Vorsitzwahl der Arbeitspartei im Juli 2017. Messung v123, Chefwechsel bei der Arbeitspartei bis April 2019 in 29 von 36 Läufen (v120 0), davon 8 zwischen 2016 und 2018, 15 in den Monaten vor der Wahl 2019, 7 nach einer zweiten Wahl 2015.

## 93 Bonus für das Amt je Lager und nach Anteil (von Pascal freigegeben, Werte S, Punkt 7)

Abschnitt Wählermodell, Absatz zum Bonus für das Amt (zuletzt Doc-Änderung 33).

Neuer Text. Den Bonus bekommen nur Listen der beiden Lager, die den Ministerpräsidenten stellen können. Lager A steht um die stärkste Liste, Lager B um die stärkste Liste, die ihr fern steht (Verhältnis ihrer Wähler zu denen der stärksten Liste unter der Hälfte des Verhältnisses der stärksten zu sich selbst, S) und zu der mindestens eine weitere Liste kein negatives Verhältnis hat. Klientelparteien und Listen mit negativem Verhältnis zu beiden bekommen keinen Bonus. Im Lager teilt sich der Bonus nach Stimmen², geteilt durch die Summe der Quadrate. Zwischen den Lagern gilt die Knappheit 4 mal a mal (1 − a), a ist der Stimmenanteil des Lagers an beiden. Die Stärke ist 1,0 (S) und wirkt je Anteil mit seinem Gewicht für den Kandidaten, bei Kompromisslosen also kaum.

Vorbild, 2015 sammelten sich Wähler des Friedenslagers hinter der Union, Meretz hielt die Kompromisslosen. Messung, Meretz ohne Ausgangswert 3,31 % (über der Hürde), im Friedenslager kompromisslos Meretz 47 % vor der Arbeitspartei 34 %. Der Ausgangswert der Union sinkt nur von 1,43 auf 1,27. Die 7 Punkte der Union wandern also nicht in den Bonus, siehe Punkt 96.

## 94 Erweiterung bei knapper Mehrheit (von Pascal vorgegeben, Werte S, Punkt 3)

Abschnitt Verhandlungen, neuer Absatz nach Nachverhandlung.

Neuer Text. Eine Regierung mit Mehrheit versucht, sich zu verbreitern, wenn sie höchstens 62 Sitze hat oder ein Partner, ohne den die Mehrheit fehlt, unzufrieden ist (Stufe 3 oder schlechter). Es gilt das Verfahren der Nachverhandlung, je Versuch eine Partei, auch aus dem anderen Lager. Der erste Versuch frühestens 26 Wochen nach Amtsantritt, dann alle 26 Wochen (S), nach ernsthaften Gesprächen der nächste nach 2 Wochen mit der nächstbesten Partei. Nicht in den 16 Wochen vor einer Wahl. Die Ressorts der Neuen gehen von den bisherigen Ministern ab, wer eines verliert, zählt es als gebrochene Zusage.

Vorbild Mai 2016. Messung v123, Versuch bis April 2019 in 25 von 36 Läufen, gelungen in 13, fast immer mit Yisrael Beiteinu wie echt.

## 95 Kosten von Gesprächen und Eintritt (von Pascal vorgegeben, Werte S, Punkt 4)

Abschnitt Ärger über Koalitionen, neuer Absatz.

Neuer Text. Maß ist die ganze Regierung mit jedem Partner. Ernsthafte Gespräche über einen Eintritt (die Partei lehnt nicht sofort ab, ihre Summe liegt im Bereich eines Gegenangebots) kosten bei den Wählern die Hälfte (S) des Ärgers, den der Eintritt brächte, und klingen mit Halbwertszeit ein Jahr ab. Beim Eintritt gilt der volle Wert, zusammen nie mehr als der Eintritt. Bei den Gruppen der Partei wächst der Groll gegen Partei und Chef um 15 je Stufe Abneigung über der ersten, für Gespräche die Hälfte, beim Eintritt der Rest. Es zählen Gruppen ab 5 % der Mitglieder (S).

Gegenproben (gerechnet am Start 2015).

| Fall | Groll der Gruppen Mittel | höchster | Nutzen der eigenen Wähler |
| --- | --- | --- | --- |
| Kulanu 2015 | 4 | 7 | −0,20 |
| Jüdisches Heim 2015 | 9 | 17 | −0,26 |
| Shas 2015 | 8 | 16 | −0,19 |
| UTJ 2015 | 16 | 16 | −0,29 |
| Yisrael Beiteinu 2016 | 28 | 28 | −0,40 |
| Zionistische Union, Gespräche 2016 (voller Wert) | 23 | 37 | −0,39 |
| Mitteliste in Likud, Shas, UTJ, Jüdisches Heim (wie Blau Weiß 2020, gerechnet mit Yesh Atid) | 37 | 37 | −0,35 |
| Jüdisches Heim in eine Regierung mit Yesh Atid, Union, Meretz, Yisrael Beiteinu und arabischer Liste (wie Yamina 2021) | 97 | 136 | −0,89 |

Die vier Partner von 2015 und Yamina 2021 passen. Nicht passt, dass Yisrael Beiteinu 2016 mehr kostet als die Union (Abneigung seiner Wähler gegen Shas und UTJ) und dass Blau Weiß 2020 nicht bricht. Das Maß trennt also nicht, was echt den Unterschied machte, nämlich der Eintritt unter dem Kandidaten des anderen Lagers. Das leistet weiter die Bindung mit Bedingung (75). Teil c, die 75 auf dasselbe Maß umzustellen, habe ich nicht gebaut, weil Shas und UTJ dann bei jeder Regierung des Likud Bindung verlören (Ultraorthodoxe gegen Likud 1,5 Stufen).

Fehler dabei behoben. Mit Gruppen jeder Größe verließ UTJ die Regierung 2015 am ersten Tag (Mitglieder aus dem Säkularen Zentrum, unter 1 % der Partei, Groll 80).

## 96 Ausgangswert klingt mit der Zeit ab (von Pascal freigegeben am 6. Dezember 2026, Wert S, Punkt 8)

Abschnitt Wählermodell, Absatz „Was das Modell für 2015 nicht erklärt“.

Suchen „und halbiert sich mit jeder Knessetwahl, Kommunalwahlen rechnen mit dem aktuellen Wert (gleicher Faktor wie beim Erbe der Bindung), danach übernimmt das Modell“

Ersetzen durch „und klingt nach der Startwahl mit der Zeit ab, Halbwertszeit ein Jahr (S), alle Wahlen rechnen mit dem aktuellen Wert, danach übernimmt das Modell“

Warum. Der Ausgangswert der Union ist mit 1,27 der größte (Likud −0,37, Yesh Atid −0,03, Meretz 0,57, UTJ −1,29). Er steht für die Sammlung hinter Herzog und Livni im Wahlkampf 2015. Mit Halbierung je Wahl blieb er bis 2019 voll, die Union stand in den Umfragen 2016 bis 2018 bei 22 statt echt 12 bis 17. Vorbild, die Union fiel ohne Wahl binnen eines Jahres von 24 auf etwa 15 Sitze. Gilt für alle Listen. Im Doc steht nur diese Regel, der Schalter KT_AUS=asc_zeit dient allein dem Vergleich.

Messung, Umfragen je Halbjahr 2016 H1 bis 2018 H2, Mitte der 36 Läufe (10 % bis 90 %).

| Liste | v122 Halbierung je Wahl | v123 Abklingen | echt |
| --- | --- | --- | --- |
| mit Arbeitspartei | 22, 23, 23, 21, 22, 20 | 15,7 (12 bis 22), 15,0, 13,0, 12,1, 12,0, 12,0 (9 bis 17) | 15, 11, 12, 17,5, 12,5, 12 |
| Yesh Atid | 11,5, 11, 11, 11,5, 11, 11 | 13,0 (11 bis 16), 13,5, 13,5, 15,0, 14,0, 14,1 | 19, 24, 26, 21, 21, 18 |
| Likud | 28, 28, 28, 26, 26, 26 | 28, 29, 28, 27,5, 27, 28 | 27, 24, 25, 27, 31, 31 |

Gegenproben. Likud und Kulanu bleiben stabil (Kulanu Ausgangswert 0,02). Meretz ohne Sitz April 2019 in 4 statt 15 Läufen, 2022 in 1 statt 12. Schlechter, Wahlen 2019 bis 2022 Mitte 2 statt 3 (Prüfung rot), Otzma 2026 ohne Sitz in 18 Läufen (vorher 7), rechts 2021 außerhalb.

## 97 Gemessen, die Kette bis April 2019 (Punkt 9, ohne Doc-Text)

| Glied | v120 | v122 | v123 | echt |
| --- | --- | --- | --- | --- |
| Erweiterungsversuch | 0 | 24 | 25 | ja |
| Erweiterung gelungen | 0 | 16 | 13 | ja, Yisrael Beiteinu |
| ernsthafte Gespräche einer Partei | 0 | 4 | 1 | ja, Union |
| Chefwechsel Arbeitspartei | 0 | 8 | 29 | ja, Juli 2017 |
| Arbeitspartei nicht mehr auf der Liste der Union | 0 | 11 | 2 | ja, Januar 2019 |
| stärkste Mitte-Liste bei der ersten Wahl ab 2019 ohne Arbeitspartei | 6 | 8 | 27 | ja |
| Stürze von Parteichefs je Lauf bis April 2019 | 0,28 | 0,31 | 0,19 | etwa 2 |
| Stürze je Lauf bis 2026 | 2,17 | 2,56 | 2,58 | |

## 98 Eintritt nur ohne Anreiz zur Neuwahl (von Pascal freigegeben, Folgeauftrag zu v10, B)

Abschnitt Verhandlungen, Block 1, neuer Absatz nach den Versuchen.

Neuer Text. Wer in eine Regierung eintritt oder sie toleriert, rechnet vorher mit demselben Neuwahlanreiz, mit dem er sie später auflösen würde. Würde die Regierung gleich wieder fallen (61 Sitze wollen das Auflösungsgesetz, oder ein Partner oder Tolerierer, ohne den die Mehrheit fehlt, will Neuwahlen), kommt sie nicht zustande. Die Bildung läuft ohne diese Kombination weiter, bei Minderheitsregierungen ohne die Beteiligten, die sie sprengen würden. Höchstens 6 Wiederholungen (Ü, Rechenzeit).

Abschnitt Neuwahlanreiz. Suchen „ohne Mehrheit für keinen“, ersetzen durch „ohne Mehrheit für keinen, Mehrheit heißt hier die Sitze der Partner und der Tolerierer zusammen“. Vorher verlor in einer tolerierten Minderheitsregierung niemand etwas, jeder Partner wollte sofort Neuwahlen.

Vorbild, im Spiel trat der Likud im vierten Versuch unter der Union ein und verließ die Regierung eine Woche nach Amtsantritt, um Neuwahlen zu erzwingen. Messung v124, zweite Wahl 2015 in 16 von 36 Läufen (v123 17). Die Regel ändert den Weg, nicht das Ergebnis. Aufschlüsselung der 16 Läufe.

| rechter Block ohne Yisrael Beiteinu | Läufe | warum keine Regierung |
| --- | --- | --- |
| 58 bis 60 Sitze | 11 | Mit Yisrael Beiteinu wären es 63 bis 66. Yisrael Beiteinu kann nicht eintreten, sein Groll gegen den Likud liegt zum Start bei 64, ab 60 gilt eine rote Linie. Union mit Likud scheitert am Neuwahlanreiz des Likud |
| 61 bis 64 Sitze | 5 | Kulanu, Jüdisches Heim oder UTJ treten in der Verhandlung nicht ein, sie würden nur tolerieren. Ein Tolerierer verliert bei Neuwahlen nichts und will sie nach der Rechnung immer |

Schalter KT_AUS=eintritt_anreiz.

## 99 Umfragebilanz in der Abstimmung über den Vorsitz (von Pascal freigegeben am 6. Dezember 2026, Wert S, Folgeauftrag zu v10, Punkt 1)

Abschnitt Chef, Abstimmung der Gruppen, nach dem Satz zur Wahlbilanz.

Neuer Text. Ist der Chef nach den Umfragen schwach (Doc-Änderung 92), zieht jeder Sitz, den die Partei im Umfrageschnitt gegen ihr letztes Wahlergebnis verloren hat, 1 Punkt von seiner Zustimmung ab, höchstens 15 (S). Bei gemeinsamen Listen nach dem Anteil der Partei an den Sitzen der Liste.

Warum. Gemessen in Lauf 3. Herzog war ab Juli 2016 schwach, im Juli 2017 trat Ashkenazi an (Karrierist, Favorit) und verlor. In der Abstimmung zählt Politikerwert durch 5 (Herzog 352, Ashkenazi 336), dazu Milieu, Anteil, Groll der Gruppen und die Wahlbilanz, die nur nach oben wirkt. Die Schwäche des Chefs kam in der Abstimmung nicht vor, der Bekannteste gewann immer. Die übrigen Bewerber scheiterten an den Bedingungen ihres Typs (Yachimovich, Überzeugte, Groll gegen die Partei 0 statt 60. Peretz, Volkstribun, nicht 10 beliebter. Huldai, Karrierist, nicht Favorit).

Vorbild Juli 2017, Herzog schied mit 16,7 % in der ersten Runde aus. Gegenprobe Netanyahu, der Likud steht in den Umfragen 2016 bis 2018 in der Mitte bei 27 bis 29,5 Sitzen gegen 30 bei der Wahl, also weit über der Schwelle von einem Viertel, dazu der Bonus des Ministerpräsidenten. Messung v124, Stürze bis April 2019 je Lauf 0,72 (v123 0,19, echt etwa 2), Sturz des Chefs der Arbeitspartei in 10 von 36 Läufen (2016 sechsmal, 2017 dreimal, 2015 einmal), Netanyahu gestürzt in 3 von 36 (v123 2, erlaubt). Schalter KT_AUS=umfrage_bilanz.

## 100 Gemessen, Umfragen aller Listen 2016 bis 2018 und Beliebtheit der Chefs (Folgeauftrag zu v10, A und Punkt 2, ohne Doc-Text)

Mitte der 36 Läufe je Halbjahr 2016 H1 bis 2018 H2 (10 % bis 90 % im ersten und letzten Halbjahr), v124. Echt ist der Median der Umfragen je Halbjahr aus der Umfrageliste (Ü, von einem Hilfswerkzeug gerechnet, nicht nachgezählt, 2018 H2 nur Juli bis Oktober).

| Liste | Ausgangswert | Spiel | echt | Urteil |
| --- | --- | --- | --- | --- |
| Likud | −0,37 | 29,5 (26 bis 32), 28,6, 27,8, 27,4, 27,1, 28,1 (25 bis 30) | 27, 23, 24,5, 26, 30, 33 | Mitte passt, der Anstieg 2018 fehlt |
| Union | 1,27 | 15,7 (13 bis 19), 15,4, 13,8, 13,9, 12,8, 13,3 (9 bis 17) | 15, 10, 11, 18, 12, 12 | passt |
| Yesh Atid | −0,03 | 13,8 (11 bis 15), 13,9, 14,0, 14,4, 14,6, 13,4 (11 bis 17) | 19, 25, 26, 21, 21, 18,5 | 5 bis 12 zu niedrig |
| arabische Listen | 0,76 | 13,9 (12 bis 16), 13,9, 14,1, 13,9, 14,5, 14,4 (13 bis 16) | 13, 13, 13, 11, 12, 12 | 1 bis 3 zu hoch |
| Jüdisches Heim | 0,32 | 10,2 (9 bis 12), 10,4, 10,4, 10,6, 10,8, 11,0 (9 bis 13) | 12, 13, 12,5, 12, 11, 10 | 1 bis 2 zu niedrig |
| Kulanu | 0,02 | 10,3 (8 bis 13), 10,1, 10,2, 10,2, 9,3, 8,7 (7 bis 12) | 7, 6, 7, 7, 7, 6 | 3 zu hoch |
| Yisrael Beiteinu | −0,72 | 7,2 (6 bis 9), 7,7, 7,8, 8,3, 7,8, 7,6 (6 bis 9) | 8, 9, 7, 6, 6, 6 | passt |
| Shas | −0,69 | 8,1 (7 bis 10), 8,4, 9,2, 9,1, 9,2, 9,5 (8 bis 11) | 7, 7, 6,5, 4,5, 5, 4 | steigt statt zu fallen, zuletzt 5 zu hoch |
| UTJ | −1,29 | 6,2 (5 bis 7), 6,3, 6,7, 6,2, 6,7, 6,6 (6 bis 8) | 7, 7, 7, 7, 7, 7 | passt |
| Meretz | 0,57 | 5,0 (2 bis 7), 5,0, 5,2, 5,3, 5,3, 5,6 (0 bis 8) | 6, 6, 6, 5, 7, 5,5 | passt |

Beliebtheit der Chefs (neues Feld beliebtheit_chefs in den Laufdateien), Mitte der Läufe, in denen der Chef von 2015 noch im Amt ist.

| Chef | 2015 H2 | 2016 H1 | 2016 H2 | 2017 H1 | 2017 H2 | 2018 H1 |
| --- | --- | --- | --- | --- | --- | --- |
| Herzog | 45 | 44 | 43 | 43 | 44 | 44 |
| Lapid | 45 | 46 | 46 | 46 | 46 | 46 |
| Netanyahu | 60 | 60 | 60 | 59 | 58 | 57 |

Herzog fällt um 2 Punkte, Lapid steigt um 1. Die Regel 91 wirkt, aber schwach. Der Stoß hängt an der Änderung der Umfragen je Termin, und die Beliebtheit kehrt alle 4 Wochen um 5 % zum Ruhewert zurück. Ein dauerhaft schlechter Stand drückt also nicht dauerhaft.

## 101 Kein Wurf am Wahltag, gemeinsamer Fehler der Institute (von Pascal entschieden, Folgeauftrag zu v11, E, Werte S)

Abschnitt Zufall am Wahltag, ganz ersetzen (Überschrift neu „Umfragefehler statt Zufall am Wahltag“).

Neuer Text.

Keine Wahl hat einen Wurf am Wahltag, auch die Startwahl nicht. Das Ergebnis ist der Stand des Modells am Wahltag. Die Überraschung entsteht, weil die Umfragen ihn falsch messen. Echte Umfragen lagen in den letzten Tagen je Liste meist etwa 1 Sitz neben dem Ergebnis, die Blöcke aber gemeinsam 2 bis 4 Sitze, 2022 bei Netanyahus Lager etwa 3 zu niedrig und im September 2019 etwa 4 zu hoch (Madad, Jewlicious). Ein Fehler je Institut gleicht sich beim Block aus, deshalb gibt es zusätzlich einen gemeinsamen Fehler aller Institute je Wahlperiode.

| Fehler | Größe | Wirkung |
| --- | --- | --- |
| je Institut | Stichprobenfehler mal 1,4, 500 Befragte (wie bisher) | etwa 1 Sitz je Liste |
| gemeinsam, Stimmung der Achse Sicherheit | alle Institute messen die Lage aller Milieus auf der Achse um denselben Betrag verschoben, Streuung 5 Punkte (S), nach jeder Wahl neu gezogen | die Blöcke liegen in den Umfragen 2 bis 4 Sitze neben dem Ergebnis |
| gemeinsam, Beteiligung je Milieu | alle Institute messen die Beteiligung jedes Milieus um denselben Faktor daneben, Streuung 5 % (S), nach jeder Wahl neu | Überraschungen wie die arabische Beteiligung 2026 |

Wähler und Parteien sehen nur die gemessenen Umfragen, auch die eigenen Umfragen der Parteien tragen den gemeinsamen Fehler. Schalter KT_AN=wahltag_wurf stellt die alten Würfe nur zum Vergleich her.

Messung v126 (36 Läufe). Startwahl je Liste, kleinster, mittlerer und größter Wert, in Klammern die Läufe innerhalb 1 Sitz.

| Liste | echt | Spiel |
| --- | --- | --- |
| Likud | 30 | 28, 31, 33 (27) |
| Zionistische Union | 24 | 23, 24, 27 (32) |
| Vereinte Liste | 13 | 13, 14, 14 (36) |
| Yesh Atid | 11 | 9, 11, 12 (35) |
| Kulanu | 10 | 8, 9, 11 (31) |
| Jüdisches Heim | 8 | 8, 8, 9 (36) |
| Shas | 7 | 7, 7, 7 (36) |
| Yisrael Beiteinu | 6 | 6, 6, 7 (36) |
| UTJ | 6 | 6, 6, 6 (36) |
| Meretz | 5 | 0, 4, 5 (35) |

Alle Listen innerhalb 1 Sitz in 24 von 36 Läufen. Der rechte Block hat 60 Sitze in 10 Läufen, 61 in 23, 62 oder 63 in 3. Die Startwahl streut also weiter, jetzt aus Wahlkampf, Ereignissen und der Wirkung der gemessenen Umfragen auf die Wähler (Hürde, Bonus für das Amt). Im Mittel liegt der Likud 1 über und Kulanu 1 unter dem echten Wert, der Ausgangswert war mit den Würfen geeicht und muss neu geeicht werden (nicht gemacht). Außerhalb des Bands liegen in v126 9 Werte (arabisch 2019a, 2021, 2022, 2026, Likud 2019a und 2020, rechts 2021, 2022, 2026), in v124 mit Würfen 8. Neu außerhalb ist rechts 2026, nicht mehr außerhalb nichts.

## 102 Tolerierer und Ämter nach der Neuwahl (von Pascal entschieden, F, erster Teil gebaut, Ü)

Abschnitt Neuwahlanreiz, neuer Satz. „Ein Tolerierer rechnet mit Ämtern nach einer Neuwahl und mit dem Amt des Ministerpräsidenten nur, wenn er dann auch eintreten würde. Solange sich seine erwarteten Sitze um höchstens einen ändern, gilt seine Ablehnung des Eintritts weiter (Ü, die Bildung nach der Neuwahl wird nicht durchgerechnet).“ Schalter KT_AUS=tol_aemter.

Messung v126. Minderheitsregierungen bis 2026, 71 in 19 von 36 Läufen, Dauer in der Mitte 22 Wochen, 13 halten länger als ein Jahr. Das ist zu oft, die Gegenprobe (in Israel selten) ist nicht bestanden. Vor der Regel fiel jede Minderheitsregierung sofort.

Zweiter Teil, Entwurf, nicht gebaut. Zu jeder jährlichen Bestätigung handelt die Regierung mit jedem Tolerierer nach dem Verfahren der Nachverhandlung ein neues Koalitionsgesetz oder eine Zusage für sein Kerninteresse aus. In der Summe des Tolerierers zählt dann nicht ein Gesetz, sondern eines je erwartetem Jahr bis zur regulären Wahl, jedes mit dem Wert des Koalitionsgesetzes mal Chance, dass die Regierung bis dahin hält (S). Lehnt er bei einer Bestätigung ab, stimmt er dagegen. Vorbild Rabin 1993 bis 1995. Entscheidung offen, weil schon der erste Teil Minderheitsregierungen zu häufig macht.

## 103 Regierungsbildung rechnet nur mit Umfragen nach der Wahl (Fehler, Folgeauftrag zu v11, F zweiter Absatz)

Abschnitt Verhandlungen, Regierungswille, Zeile Umfrage. Suchen „Umfrage“ in der Zeile zum Regierungswillen, ergänzen „es zählen nur Umfragen, die nach der letzten Wahl erhoben wurden, sonst entfällt die Zeile“.

Warum. Gemessen in den Läufen 4 und 17 (v125). Kulanu lag in der Verhandlung bei −33 und −25 (Grenze −25) und wollte nur tolerieren. Die Kosten aus Doc-Änderung 95 stehen nicht in dieser Summe. Den Ausschlag gab die Zeile Umfrage, Kulanu verglich seine 9 Sitze mit einer Umfrage von vor der Wahl (14 Sitze) und rechnete mit Gewinn bei einer Neuwahl. Mit Entscheidung E wird dieser Vergleich zum reinen Messfehler. Messung v126, in allen 26 Läufen mit Block ab 61 entsteht die echte Koalition (v125 20 von 26). Schalter KT_AUS=umfrage_alt.

## 104 Stand der Umfragen wirkt über den Ruhewert (von Pascal entschieden, H, ändert 91)

Abschnitt Beliebtheit, Zeile Umfragen aus 91. Ergänzen „Der Stoß geht ganz in den Ruhewert (sonst ein Viertel). Die Summe der Stöße seit der Wahl ist so der Stand gegen das Ergebnis, ein zweiter Stoß daneben entfällt“. Schalter KT_AUS=umfrage_ruhe.

Messung v126, Mitte der Läufe, in denen der Chef von 2015 im Amt ist.

| Chef | 2015 H2 | 2016 H1 | 2016 H2 | 2017 H1 | 2017 H2 | 2018 H1 |
| --- | --- | --- | --- | --- | --- | --- |
| Herzog | 44 | 42 | 41 | 40 | 39 | 39 |
| Lapid | 46 | 46 | 47 | 47 | 47 | 47 |

Herzog fällt um 6, Lapid steigt um 2 (v124 Herzog 2, Lapid 1).

## 105 Inhalt als Unterschied bei Erweiterung und Nachverhandlung (von Pascal entschieden, I)

Abschnitt Nachverhandlung, neuer Satz. „Für eine Partei von außen zählt die Zeile Programm als Unterschied, Regierung mit ihr gegen die Regierung ohne sie.“ Schalter KT_AUS=inhalt_unterschied.

Aufschlüsselung der Summe beim Erweiterungsversuch (vor der Änderung, Läufe 1, 2, 5, 6).

| Partei | Summe | Ärger der Wähler | zweiter Kandidat | Programm | Verhältnis zum Kopf | zu den Partnern | Groll | Rest (Wille, Wünsche, Koalitionsgesetz) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Union | −43 bis −71 | −69 bis −86 | −20 | −2,5 | +7 bis +9 | −6 bis −10 | 0 | +36 bis +56 |
| Yesh Atid | −39 bis −47 | −40 bis −43 | 0 oder −20 | −7 bis −9 | +13 | −2 bis −8 | −11 bis −15 | +13 bis +33 |
| Yisrael Beiteinu | +29 bis +33 | −17 bis −20 | 0 | +5 bis +7 | +18,5 | −11 | −16 | +48 bis +52 |
| Meretz | −57 bis −73 | −17 bis −23 | 0 | −20 bis −25 | −6 bis −9 | −28 bis −44 | 0 | +18 bis +30 |

Antwort auf die Frage, ob eingerechnet ist, dass die Partei als Teil der Mehrheit Politik macht. Ein Koalitionsgesetz für den Neuen ist eingerechnet (im Rest, bei der Union das Mietrecht). Die Zeile Programm zählte den Abstand zu fremden Ressorts auch dann, wenn die Partei draußen bleibt, das ist jetzt behoben. Die Wirkung ist klein, Union +7,6, Yesh Atid +5, Meretz +25, Yisrael Beiteinu −7 (Lauf 1). Den Ausschlag gibt bei der Union der erwartete Ärger der Wähler, 14 bis 17 von 24 Sitzen.

Befund dazu, Entscheidung offen. Die Partei erwartet etwa doppelt so viel Verlust, wie das Wählermodell danach bringt. Gemessen in Lauf 1, März 2016, wahrer Stand 12 Wochen nach einem erzwungenen Eintritt.

| Partei | Erwartung der Partei | im Wählermodell |
| --- | --- | --- |
| Union | −14,4 Sitze | −7 (19 auf 12) |
| Yesh Atid | −8,1 | −5 (13 auf 8, ohne Eintritt 13) |
| Yisrael Beiteinu | −4,0 | −2 (8 auf 6, ohne Eintritt 8) |

Je ein Lauf, 12 Wochen. Ob bei der Regierungsbildung derselbe Fehler in der Zeile Programm steckt, habe ich nicht geprüft.

Messung v126. Ernsthafte Gespräche der Union 2016 bis 2018 in 2 von 36 Läufen (v124 1). Bis 2026 führen Gespräche Union in 6 Läufen, Yisrael Beiteinu 3, UTJ 1, Shas 1, Likud 1. Es wird also nicht zur Gewohnheit, das zweite Glied der Kette entsteht aber weiter kaum.

## 106 Nähe zur Partei in der Abstimmung über den Vorsitz (von Pascal vorgegeben, Punkt 0 b, Wert S)

Abschnitt Chef, Abstimmung der Gruppen. Neuer Satz. „Jede Gruppe zählt dazu die Nähe des Kandidaten, 20 mal (1 − Abstand durch 50), zwischen −20 und +20 (S), dieselben Größen wie die Zeile Nähe beim Beitritt. Abstand ist der Abstand seiner Position zur Position der Partei, je Achse mit dem Gewicht des Milieus der Gruppe.“ Schalter KT_AUS=naehe_vorsitz.

Mit der Mitte des Milieus statt der Position der Partei lag Zandberg bei den Gruppen von Meretz bei 0,9, deshalb die Position der Partei.

| Partei | Kandidat | Wert durch 5 | Nähe | Zustimmung im Mittel der Gruppen |
| --- | --- | --- | --- | --- |
| Arbeitspartei | Herzog | 69 | 17,9 | 103 |
| Arbeitspartei | Yachimovich | 67 | 15,1 | 100 |
| Arbeitspartei | Barak | 69 | 9,4 | 95 |
| Arbeitspartei | Ashkenazi | 69 | 3,5 | 89 |
| Arbeitspartei | Peretz | 66 | 8,8 | 81 |
| Arbeitspartei | Gabbay | 41 | 11,2 | 69 |
| Arbeitspartei | Shalom | 66 | −8,3 | 64 |
| Likud | Netanyahu | 83 | 16,4 | 109 |
| Likud | Sa'ar | 67 | 16,6 | 93 |

Vorbild Arbeitspartei 2017. Gegenprobe Likud 2019 passt (Netanyahu klar vorn). Gabbay hätte gegen Herzog und Peretz keine Chance, weil seine Bekanntheit zum Start bei 35 liegt. Messung v126, neue Chefs der Arbeitspartei bis April 2019, Yachimovich 16, Rosen (erzeugt) 11, Segal (erzeugt) 2, Ashkenazi 1, ein Quereinsteiger 1. Chefs aus einer Partei des anderen Lagers bis 2026, 3 in 36 Läufen (Gabbay von Kulanu zur Arbeitspartei zweimal, Huldai zum Likud einmal), in v125 ebenfalls 3 (darunter Erdan vom Likud zur Arbeitspartei).

Nebenwirkung. Herzog wird nur noch in 1 von 36 Läufen gestürzt (v124 10), weil Ashkenazi der Partei fern steht. Stürze bis April 2019 0,28 je Lauf (v124 0,72).

Zu 0 a, Abwerben, nichts geändert, Entscheidung offen. Die Bedingung „eine Partei, die er auch wählen würde“ steht schon in der Summe beim Beitritt und gilt für beide Richtungen (Schmerzgrenzen des Milieus, Kernachse 80, 60, 40). Shalom ist pragmatisch und liegt auf der Kernachse Sicherheit genau 80 von der Arbeitspartei, die Grenze greift erst über 80. Seine Summe ist 5,2. Herzog käme nach derselben Rechnung mit 16,2 beim Likud unter. Die Grenze für Pragmatische ist also zu weit, nicht die Bedingung fehlt.

## 107 Gemessen, Listenereignis Arbeitspartei und Hatnua, Regierung ohne Likud, Shas (Punkte 1, 2, 3, ohne Doc-Text)

Listenereignis November 2018, Lauf 1 (Chefin der Arbeitspartei Yachimovich).

| Partei | eigene Umfrage | allein | Liste | Anteil nach altem Schlüssel und nach Stimmen | Summe |
| --- | --- | --- | --- | --- | --- |
| Arbeitspartei | 7,0 % | 8,7 Sitze | 12,0 Sitze mal 0,79 gleich 9,5 | 0,79 und 0,75 | +5,4 |
| Hatnua | 2,3 % | 0,4 Sitze, Chance zu scheitern 73 % | 12,0 mal 0,21 gleich 2,5 | 0,21 und 0,25 | +5,7 |

Die Arbeitspartei gewinnt mit der Liste 0,8 Sitze. Der Zerfall kostet in der Rechnung 8 % der Stimmen (Verdruss 30), ohne ihn wären es allein etwa 9,4 Sitze und die Liste brächte nichts. Die Zeile Plätze greift, der alte Schlüssel gibt der Arbeitspartei sogar mehr als ihr Stimmenanteil. Die Spitze liegt bei der Arbeitspartei, eine Zeile für die alte Rotation mit Livni gibt es beim neuen Chef nicht. Den Ausschlag gibt der Verdruss. Nichts geändert, Entscheidung offen (Frage im Bericht).

Regierung ohne Likud. In v123 waren 3 der 5 Läufe Minderheitsregierungen der Union von 2015, die nach 210 bis 266 Tagen in die Neuwahl gingen. B hat sie entfernt, deshalb 3 in v124. In v126 5 von 36, Prüfung grün.

Shas. In den Umfragen des Spiels 8,3 auf 9,6, echt 7 auf 4. Bei der Wahl im April 2019 bekam Shas echt 8 Sitze (aus dem Gedächtnis, nicht nachgeschlagen), die echten Umfragen lagen dann etwa 4 Sitze zu niedrig. Das Spiel zeigt den wahren Stand plus Messfehler, der Wert passt zum Ergebnis, nicht zu den Umfragen. Kein Eingriff.

## 108 Erwarteter Ärger der Wähler gleich der Wirkung (von Pascal entschieden, Folgeauftrag zu v12, J)

Abschnitt Verhandlungen, Zeile „erwarteter Ärger der Wähler“. Ergänzen „Die Stufen der Abneigung sind dieselben wie beim Ärger über Koalitionen im Wählermodell (Identität und Sache), ohne zusätzliche Stufe je Kerninteresse“.

Wo die Verdopplung entstand. Die Erwartung in der Verhandlung zählte zusätzlich eine volle Stufe je Kerninteresse eines Milieus, dem die Haltung des Partners entgegensteht (v338, Lücke 285). Im Wählermodell gibt es diese Stufe nicht. Gerechnet am Start 2015 für den Eintritt in die Regierung von 2015.

| Partei | Stufen in der Erwartung vorher | Stufen in der Wirkung | Erwartung jetzt |
| --- | --- | --- | --- |
| Union | 13,2 | 5,6 | 5,6 |
| Yesh Atid | 11,7 | 5,2 | 5,2 |
| Yisrael Beiteinu | 10,1 | 5,7 | 5,7 |
| Kulanu | 4,9 | 2,9 | 2,9 |
| Jüdisches Heim | 3,8 | 3,7 | 3,7 |

Schalter KT_AUS=aerger_gleich stellt die alte Erwartung her.

Messung v127 (36 Läufe). Ernsthafte Gespräche 2016 bis 2018, Union in 2 Läufen, Yesh Atid 5, Yisrael Beiteinu 2, eine rechte Liste 1. Eintritt der Union in eine Regierung Netanyahus 2016 bis 2018 in 0 Läufen (wie echt), in den Jahren 2022 bis 2026 gibt es 14 Regierungen mit Likud und Union oder Arbeitspartei. Die Union liegt also auch mit der richtigen Erwartung meist unter der Schwelle. Minderheitsregierungen bis 2026, 56 in 17 Läufen (v126 71 in 19), 32 davon entstehen bei der Bildung nach einer Wahl, 15 halten länger als ein Jahr.

## 109 Verdruss beim Bruch einer Liste nur, wenn beide Teile antreten (von Pascal entschieden, K)

Abschnitt Verdruss, Zeile Zerfall einer alten gemeinsamen Liste. Ergänzen „nur wenn danach mindestens zwei Teile der alten Liste antreten. Wer bricht, rechnet mit der Entscheidung des Partners an der Hürde, ab 80 % Chance zu scheitern tritt der nicht allein an (Schwelle wie beim Verzicht)“. Gilt in der Erwartung beim Ereignis Listen und im Wählermodell. Vorbild Vereinte Liste 2019, Gegenprobe Union 2019. Schalter KT_AUS=verdruss_bruch.

Befund. In Lauf 1 lag Hatnua bei 73 % Chance zu scheitern, also unter der Schwelle von 80 %, sie träte nach der Regel an und der Verdruss bliebe. Messung v127, die Arbeitspartei steht vor April 2019 in 7 von 36 Läufen nicht mehr auf der Liste der Union (v126 4).

## 110 Grenzen für den Wechsel von Politikern (von Pascal entschieden, M, Werte S)

Abschnitt Personal, Summe beim Beitritt, Vorauswahl. Neuer Satz. „Für den Wechsel in eine andere Partei gelten für Politiker engere Grenzen als für Wähler, Pragmatische 60 auf Kernachsen und 70 auf Nebenachsen, Prinzipientreue 40 und 50 (S), Kompromisslose nur, wenn die Partei auf diesen Achsen in der Spanne ihres Milieus liegt. Für die eigene Partei und für Wähler bleibt es bei den Schmerzgrenzen.“ Die 10 Punkte mehr auf Nebenachsen sind von mir (wie bei den Schmerzgrenzen), Entscheidung offen. Schalter KT_AUS=grenze_politiker.

Gegenproben am Start 2015.

| Person | Ziel | Abstand auf Kern- und Nebenachsen | Ergebnis |
| --- | --- | --- | --- |
| Shalom (Likud, pragmatisch) | Arbeitspartei | S 80, N 40, R 70 | ausgeschlossen |
| Gabbay (Kulanu, pragmatisch) | Arbeitspartei | R 20, W 40, F 10 | möglich |
| Kahlon (Kulanu, pragmatisch) | Likud | S 35, N 15, R 30 | möglich |
| Herzog | Likud | R 70, W 60, F 90 | ausgeschlossen |
| Huldai | Likud | R 90, F 90 | ausgeschlossen |
| Erdan (prinzipientreu) | Arbeitspartei | S 100 | ausgeschlossen |
| Ya'alon (Likud, prinzipientreu) | Kulanu, Yesh Atid | S 45, S 70 | ausgeschlossen |

Ya'alon zu einer Mittepartei ist mit 40 für Prinzipientreue nicht möglich (gerechnet gegen Kulanu und Yesh Atid, die Partei von Gantz gibt es am Start nicht). Diese Gegenprobe besteht nicht, Frage im Bericht.

Messung, 6 Läufe mit und ohne die Regel, Wechsel benannter Politiker bis 2026 je Lauf.

| | ohne | mit |
| --- | --- | --- |
| alle Wechsel | 47,2 | 43,2 |
| über die Lagergrenze | 10,0 | 5,3 |
| davon ohne Kulanu | 5,5 | 1,2 |

Chefs aus einer Partei des anderen Lagers in v127, 2 in 36 Läufen (Peretz bei Kulanu, Kahlon bei der Arbeitspartei).

## 111 Volkstribun fordert einen schwachen Chef heraus (von Pascal entschieden, N)

Abschnitt Gegen den Chef, Zeile Volkstribun. Ergänzen „ist der Chef schwach (nach Wahl oder Umfragen), reicht es, dass er beliebter ist als der Chef“. Schalter KT_AUS=tribun_schwach.

Messung v127. Der Chef der Arbeitspartei wird bis April 2019 in 0 von 36 Läufen gestürzt, Stürze je Lauf 0,25. Ob Peretz antritt und verliert, steht nicht in den Laufdateien, nicht gemessen.

Weg von Yachimovich (v126, 16 Läufe). In 15 Fällen wird sie am Wahltag Nachfolgerin, nachdem Herzog nach einer Wahlniederlage zurückgetreten ist (Nachfolge, die beiden mit dem höchsten Politikerwert, die Gruppen stimmen ab). Sie fordert also nicht heraus, das passt zur Regel des Überzeugten.

## 112 Eichung des Ausgangswerts auf den Wahltag (Folgeauftrag zu v12, Punkt 1)

Abschnitt Wählermodell, Absatz „Was das Modell für 2015 nicht erklärt“. Ergänzen „Geeicht wird der Stand vom Januar. Was Wahlkampf, Ereignisse und gemessene Umfragen bis zum Wahltag im Mittel verschieben, gleicht ein gemessener Versatz je Liste aus (daten/eich_wahltag.json, zwei Runden mit je 12 Läufen).“ Schalter KT_AUS=eich_wahltag.

| Liste | echt % | Mittel vorher | Mittel nach Runde 1 |
| --- | --- | --- | --- |
| Likud | 23,76 | 23,86 | 23,74 |
| Zionistische Union | 18,96 | 19,28 | 18,57 |
| Yesh Atid | 8,96 | 8,75 | 9,07 |
| Kulanu | 7,61 | 7,53 | 7,65 |
| Meretz | 3,99 | 3,76 | 4,09 |
| Yachad | 3,02 | 2,68 | 2,99 |

Messung v127. Alle Listen innerhalb 1 Sitz in 28 von 36 Läufen (v126 24), Likud in der Mitte 30 (v126 31). Der rechte Block hat 60 Sitze in 16 Läufen, 61 in 18, mehr in 2. Der Mittelwert stimmt jetzt, die Streuung von Lauf zu Lauf bleibt (Likud 28 bis 33), und weil echt genau 61 war, landet etwa die Hälfte der Läufe darunter. Die Prüfung früher Wahlen wird dadurch schlechter, 24 von 36 (v126 15), 12 mit zweiter Wahl 2015.

## 113 Gemessen, Ursache der Parteiwechsel (Rückfrage zu v13, ohne Doc-Text)

Zahl. Benannte Politiker wechseln in v127 28 bis 87 mal je Lauf die Partei, Mitte 45, also knapp 4 im Jahr. Von 1054 Fällen (Person in einem Lauf, alle 36 Läufe zusammen) wechseln 716 einmal, 290 zwei- bis dreimal, 48 viermal oder öfter. 17 % der Wechsel nehmen den vorigen zurück. Häufigstes Paar Likud und Kulanu (355 von 1602).

Weg der Wechsel benannter Politiker (Läufe 3 und 19, uebergabe/diag/parteiwechsel.py).

| Weg | Lauf 3 | Lauf 19 |
| --- | --- | --- |
| abgeworben mit Zusage eines Amts | 24 | 20 |
| wechselt selbst aus Groll | 8 | 18 |
| Anschluss oder Fusion der ganzen Partei | 15 | 2 |
| tritt als Parteiloser bei, nachdem er ausgetreten war | 6 | 5 |
| gründet selbst oder folgt einer Gründung | 5 | 2 |

Die 22 Wechsel von Ben-Gvir in Lauf 19 der Laufdatei sind fast alle Anschlüsse und Trennungen seiner Partei, kein eigener Wechsel (in der Chronik steht einer).

Woher der Groll bei Wechseln und Austritten kommt (Lauf 3, alle Politiker, 77 Fälle, uebergabe/diag/groll_quelle.py, größte Quelle je Fall).

| Quelle | Fälle |
| --- | --- |
| die eigene Partei stimmt in der Knesset gegen seine Position | 24 |
| die eigene Partei ändert ihre Haltung zu einem Gesetz | 22 |
| bei der Vergabe von Ämtern übergangen | 12 |
| Herausforderung des Chefs verloren | 10 |
| Koalition mit einer verhassten Partei | 5 |
| Richtungswechsel der Partei, Einbringen eines Gesetzes | 4 |

Drei Befunde, die ich für Fehler halte (nichts geändert, Fragen im Bericht).

1. Wer eine Herausforderung verliert, bekommt 30 Groll gegen den Chef mal Typ mal Anteil. Bei einem kompromisslosen Volkstribun sind das 60, seine Schwelle für den Wechsel ist 50. Er wechselt in der Woche darauf und kann in der neuen Partei sofort wieder herausfordern. In Lauf 19 fordert Shaffir am 2. März 2015 Herzog heraus, wechselt am 9. März zu Meretz, fordert am 4. Mai Gal-On heraus und wechselt am 11. Mai zu Hatnua. In 4 Läufen folgen auf 46 verlorene Herausforderungen 13 Wechsel oder Austritte binnen 4 Wochen.
2. Herausforderungen fallen auch in den Wahlkampf, 16 von 55 liegen in den 16 Wochen vor einer Knessetwahl (4 Läufe).
3. Abwerben gleich nach der Wahl. Kulanu wirbt Peretz in 26 von 36 Läufen von der Arbeitspartei ab, meist zwei Wochen nach der Wahl 2015. Seine Summe ist bei der Arbeitspartei 27,4 und bei Kulanu 24,2 plus 5 für die Zusage eines Amts, dazu der verdeckte Wert. In den Startdaten steht Peretz Kulanu fast so nah wie der eigenen Partei. Je Lauf werden 32 bis 41 Politiker abgeworben, 15 bis 24 davon aus einer anderen Partei (jede Partei darf einmal im Jahr).

Dazu aus derselben Messung. Von 5 bis 19 Herausforderungen je Lauf gewinnt der Herausforderer 2 bis 3.

## 114 Startgroll Liebermans gegen Netanyahu 58 (von Pascal entschieden, O, Wert S)

Abschnitt Startdaten Personen, Zeile Lieberman. Suchen „Ende der gemeinsamen Liste 2014, 65 statt 40, Lieberman blieb 2015 draußen und trat 2016 bei, als der Groll abgebaut war (Entscheidung vom 4. Dezember 2026)“. Ersetzen durch „Ende der gemeinsamen Liste 2014, 58 statt 40, knapp unter der roten Linie von 60 (S). Ob Yisrael Beiteinu 2015 eintritt, entscheidet seine Summe (Entscheidung vom 6. Dezember 2026, vorher 65)“.

Messung v128. Zweite Wahl 2015 in 0 von 36 Läufen (v127 12). Mit Block ab 61 entsteht in allen 18 Läufen die echte Koalition ohne Yisrael Beiteinu. Mit Block unter 61 tritt Yisrael Beiteinu aber nicht ein (Summe als Partner −33,8 in Lauf 0, Grenze −15), es toleriert (Summe −1,3). In allen 18 Läufen entsteht eine Minderheitsregierung des Likud mit zwei Partnern, toleriert von den übrigen Parteien des Blocks und Yisrael Beiteinu. Die Gegenprobe „mit Block 60 darf er eintreten“ besteht also nicht. Die Gegenproben 2016, 2018 und 2019 habe ich nicht gemessen.

## 115 Wechsel zwischen den Wahlen nach echtem Recht (von Pascal entschieden, R, Wert S)

Abschnitt Personal, neuer Absatz „Bindung an den Sitz“.

Neuer Text. Gebunden ist jeder Politiker, der bei der letzten Knessetwahl Mitglied einer Partei war, die Sitze gewonnen hat, und kein kommunales Amt hat. Wer erst nach der Wahl in eine Partei kam oder parteilos ist, ist frei. Wechselt ein Gebundener allein in eine Partei mit Sitzen, muss er dafür seinen Sitz aufgeben, das kostet in seiner Summe 0,2 je Punkt Bekanntheit (S). Der Weg in eine Partei ohne Sitze (eigene Gründung, neue Partei), die Abspaltung eines Flügels und die gemeinsame Liste bleiben frei. Ein Angebot beim Abwerben rechnet mit denselben Kosten. Quellen im Auftrag (Knessetgesetz 1994, Grundgesetz Knesset). Schalter KT_AUS=sitz_recht.

Vereinfachung (Ü). Den Fall „bleibt allein, bekommt bis zur Wahl kein Amt und darf nicht für eine Partei mit Sitzen antreten“ gibt es nicht als eigenen Zustand. Wer in eine Partei mit Sitzen will, gibt im Modell immer den Sitz auf.

Beispiele am Start. Peretz zu Kulanu 9,2 statt 24,2 (eigene Partei 27,4). Gabbay zur Arbeitspartei 7,5 statt 14,5 (bleibt möglich). Shaffir zu Meretz 24,8 statt 33,8.

Messung v128. Wechsel benannter Politiker je Lauf in der Mitte 24,5 (v127 45), hin und zurück 14 % (17 %). Peretz bleibt bis Juli 2017 in allen 36 Läufen bei der Arbeitspartei (v127 wechselte er in 26 Läufen zu Kulanu). Häufigstes Paar weiter Likud und Kulanu, 209 Wechsel (v127 355).

## 116 Keine Herausforderung nach dem Ereignis Listen, Niederlage allein kein Austritt (U von Pascal entschieden, T Vorschlag von Pascal, gebaut und markiert)

Abschnitt Sperren für Herausforderungen. Neue Zeile. „Zwischen dem Ereignis Listen (16 Wochen vor der Wahl) und der Wahl gibt es keine Herausforderung.“ Schalter KT_AUS=sperre_listen.

Zu T. Der vermutete Fehler besteht nicht. Die Sperre des Verlierers gilt im Code für die Person in jeder Partei. Shaffir verlor in Lauf 19 am 2. März 2015, zwei Wochen vor der Wahl, die Sperre endete mit dieser Wahl. Mit U entfällt der Fall.

Abschnitt Austritt, neuer Satz (Entscheidung offen). „Groll gegen den Chef nach einer verlorenen Herausforderung führt allein nicht zum Austritt, nur zusammen mit Groll gegen die Partei.“ Vorbilder Shaffir, Peretz 2017, Sa'ar. Schalter KT_AUS=niederlage_bleibt.

## 117 Groll der Gruppen gegen Tolerierer (Folgeauftrag zu v13, Punkt 2, Wert S, Entscheidung offen)

Abschnitt Ärger über Koalitionen, Absatz aus 95. Ergänzen „Wer sich tolerieren lässt, bekommt den Groll seiner Gruppen gegen die Tolerierer zur Hälfte.“ Vorher zählten Tolerierer hier nicht. Vorbild März 2020. Schalter KT_AUS=groll_tolerierer.

## 118 Gemessen, Minderheitsregierungen, Wahlen 2019 bis 2022, Herausforderungen, Ya'alon, frühe Wahlen (ohne Doc-Text)

Minderheitsregierungen bei der Bildung (v127, 32 Fälle). 27 führt der Likud, 5 die Union. Tolerierer sind fast nur Parteien des eigenen Blocks, Kulanu 26, Tkuma 17, Otzma 16, UTJ 15, Jüdisches Heim 21, Yachad 14, Shas 17, Yisrael Beiteinu 11. Es ist also nicht der Fall Gantz und Vereinte Liste. In v128 sind es 76 in 27 Läufen, 28 halten über ein Jahr.

Ursache, gemessen in Lauf 0 (v128, uebergabe/diag/tolerieren_summe.py). Shas hat als Tolerierer die Summe 29,9 und als Partner 9,5, das Jüdische Heim 9,2 und 2,1, Yisrael Beiteinu −1,3 und −33,8. Tolerieren ist für jede dieser Parteien besser als Eintreten. In der Summe haben Ressorts keinen eigenen Wert, die Zeile Ressorts misst nur den Abstand zum Sitzanteil (−0,9 bis −3,2), dazu kommen als Partner der volle Ärger und der Abzug für unerfüllte Wünsche. Der Verhandler zieht Tolerierer vor, weil er dann weniger Ressorts abgibt.

Wahlen 2019 bis 2022 (v127). In 20 Läufen gibt es genau eine Wahl. Nur in 1 Lauf steht in diesen Jahren eine Minderheitsregierung, daran liegt es nicht. Der rechte Block ohne Yisrael Beiteinu hat bei der ersten Wahl ab 2019 in der Mitte 67 Sitze (60 bis 76, echt 60), der Likud 33 (35), Kulanu 7 (4). In 29 von 36 Läufen bildet der Likud danach eine Mehrheitsregierung. Es fehlen dem Block die 7 Sitze Abstand zur Mehrheit, die echt die Mitte hatte, Gantz gründet bis 2019 in 10 Läufen, seine Liste mit Yesh Atid kommt auf 17 bis 24 Sitze (echt 35).

Herausforderungen (v128). 13,1 je Lauf, der Herausforderer gewinnt 55 von 471. Bei der Arbeitspartei bis April 2019 fordert Peretz den schwachen Herzog 15 mal heraus und verliert 15 mal, Shaffir 18 mal und verliert 18 mal, Ashkenazi 17 mal und gewinnt 3 mal. Die Regel N löst die Herausforderung aus, die Abstimmung gewinnt der Chef. In der Zustimmung liegt Herzog am Start gerechnet mit 103 vor Peretz mit 81 (Politikerwert durch 5 69 gegen 66, Nähe 17,9 gegen 8,8, dazu Milieu und Anteil), die Umfragebilanz zieht ihm höchstens 15 ab.

Ya'alon (v128). Er bleibt in 35 von 36 Läufen im Likud, in 1 Lauf tritt er 2026 aus. Die Glieder Verlust des Ressorts bei der Erweiterung und Austritt entstehen nicht, nicht weiter untersucht.

Frühe Wahlen trotz echter Koalition (v128, 7 Läufe). In 5 wirft der Likud einen Partner aus der Regierung (Kulanu zweimal, Shas, UTJ, Jüdisches Heim) und löst danach die Knesset auf, in 2 verlässt das Jüdische Heim die Koalition. Warum der Ministerpräsident einen Partner entlässt, den er für die Mehrheit braucht, ist nicht untersucht.

## 119 Minderheit nur als Notfall (von Pascal entschieden, V b, Werte S) und Wert der Ressorts (V a, nicht eingeschaltet)

Abschnitt Minderheitsregierung. Neue Sätze. „Eine Minderheit kostet den Ministerpräsidenten in seiner Summe 5 je Sitz, der zur Mehrheit fehlt (S). Ein Tolerierer trägt die Regierung nur mit einem Ja (Summe ab 0), eine Enthaltung (−15 bis 0) reicht nicht mehr.“ Vorbild Mai 2019. Schalter KT_AUS=ressort_wert stellt beides zurück.

V a, eigener Wert der Ressorts (Gewicht mal 5 mal Ämtergewicht, S) ist gebaut, aber nur mit KT_AN=ressort_wert an (Boden „nie schlechter als kein Amt“ mit KT_AN=boden_amt). Grund, die Gegenprobe Verhandlungstest 2015 wird rot. Mit dem Wert tritt Yisrael Beiteinu 2015 in Versuch 1 oder 2 in die Regierung ein (3 von 3 geprüften Läufen), tests/test_regierung_2015.py und tests/test_spiel_2015.py schlagen fehl, mit und ohne Boden. Der Abzug für unerfüllte Wünsche ist genau das, was Lieberman 2015 draußen hält. Nicht gemessen ist der Vergleich des Ministerpräsidenten mit einer Neuwahl nach dem Neuwahlanreiz, der Teil ist nicht gebaut.

Messung v129 (V b an, V a aus). Minderheitsregierungen bis 2026, 46 in 13 Läufen (v128 76 in 27), 6 halten über ein Jahr (28). Mit Block unter 61 gibt es 2015 in 16 von 18 Läufen keine Regierung und eine zweite Wahl (wie Mai 2019), in 2 entsteht die echte Koalition. Prüfung früher Wahlen 18 von 36.

## 120 Abstimmung über den Vorsitz mit Bekanntheit einfach und Beliebtheit dreifach (von Pascal entschieden, W, Wert S)

Abschnitt Chef, Abstimmung der Gruppen. Suchen „Politikerwert durch 5“, ersetzen durch „Bekanntheit plus 3 mal Beliebtheit, durch 4 (S)“. Schalter KT_AUS=vorsitz_wert.

Gegenproben am Start. Netanyahu 95,3 gegen Sa'ar 85,8 (hält). Herzog 89,2, Yachimovich 92,8, Shaffir 80,8, Gabbay 73,7, Peretz 68,4. Gal-On 92,1 gegen Zandberg 81,1.

Messung v129. Herausforderer gewinnen 107 von 482 Abstimmungen (v128 55 von 471). Herzog wird bis April 2019 in 16 von 36 Läufen gestürzt (Ashkenazi 7, Shaffir 7), Stürze bis April 2019 0,75 je Lauf (v128 0,17).

Gegenprobe rot. Netanyahu wird in 17 von 36 Läufen gestürzt (v128 4, Prüfung rot), alle ab 2020, wenn er nach verlorenen Wahlen schwach ist und seine Beliebtheit auf 31 bis 48 gefallen ist. Sieger sind fast nur erzeugte Personen mit Beliebtheit 51 bis 66 (eine davon siebenmal). Echt hielt er den Likud auch nach 2021.

## 121 Harter Chef gibt sein wichtigstes Ressort ab, um einen Rivalen loszuwerden (Ausnahme aus dem Doc, jetzt gebaut)

Abschnitt Nachverhandlung, die Ausnahme „außer ein harter Chef wird so einen Rivalen los“ war als Vereinfachung ausgelassen. Jetzt gilt sie, hart ist der Egoist, Rivale wie bei der Vergabe. Schalter KT_AUS=rivale_ressort.

Befund zu Ya'alon. Das Glied fehlt früher. Nach der Regierungsbildung 2015 hat Ya'alon im Spiel kein Amt (Lauf 10 geprüft), weil der Egoist Rivalen bei der Vergabe ans Ende schiebt und Ya'alon mit Politikerwert 368 über 80 % von Netanyahu (417) liegt. Echt war er bis Mai 2016 Verteidigungsminister. Er kann sein Ressort also nicht verlieren. Yisrael Beiteinu bekommt bei der Erweiterung das Innenministerium, sein erster Wunsch ist Religionsangelegenheiten, der zweite Verteidigung. In v129 verlässt Ya'alon den Likud in keinem Lauf.

## 122 Vorschlag Startdaten Peretz (Ü, nicht geändert, Entscheidung offen)

Im Spiel steht Peretz bei Sicherheit 0, Nation +50, Religion −30, Wirtschaft −60, Freiheit −20, die Arbeitspartei bei −30, +20, −60, −40, −50, Kulanu bei +30, +50, −10, −15, −20. Quellen beschreiben ihn als Mitglied von Peace Now, klar für die Zweistaatenlösung und in der Sache links, mit sozialen Fragen an erster Stelle (PBS Frontline, Forward 2005, Jerusalem Post 2019). Vorschlag Sicherheit −40, Nation +20, Religion −40, Wirtschaft −60, Freiheit −40 (Ü).

## 123 Gemessen, Gantz und die Mittepartei (Folgeauftrag zu v15, Punkt 1) und Chance der Gründung nach Wert (Vorschlag, Entscheidung offen, Wert S)

Warum Gantz nicht gründet (8 Läufe, uebergabe/diag/gantz.py). In jeder Woche des Jahres vor der Wahl erfüllt er alle Bedingungen, die Abkühlung endet am 16. Februar 2018, er liegt in einer Spanne, der Wert der eigenen Partei liegt bei 180 bis 200 (Schwelle 20), die Chance auf die Hürde bei 0,90 bis 1,00. Es fehlt nur der Entschluss, der mit fester Chance 50 % im Jahr fällt (S). In den Läufen 1 und 7 hätte er 52 Wochen lang gründen können und tat es nicht. In Läufen mit zweiter Wahl 2015 liegt die reguläre Wahl erst im Oktober 2019, das Fenster beginnt dann im Oktober 2018.

Abschnitt Gründung durch Parteilose, Zeile Entschluss. Suchen „50 %“ im Jahr, ersetzen durch „50 % an der Schwelle, steigend bis 100 % ab Wert 100 (S)“. Schalter KT_AUS=gruend_chance. Messung v130, Gantz gründet 2018 in 18 von 36 Läufen (v127 bis 2019 in 10), in 11 nie.

Wie stark seine Liste wird (v130, 18 Läufe). Mit Yesh Atid 15 bis 21 Sitze (echt 35), mit Kulanu 10 bis 13, mit Meretz 7 bis 9, allein ohne Sitz in 2 Läufen. Mittepartei über 30 Sitze in 1 von 36 Läufen. Gantz steht in den Startdaten bei Sicherheit +30, Nation +40, Religion −40, Wirtschaft +10, Freiheit −30, also rechts der Mitte.

Wohin die Wähler der Union gehen (Lauf 10, echte Koalition, keine frühe Wahl, April 2015 gegen Juni 2018, uebergabe/diag/union_fluesse.py).

| Milieu, Flügel, Anteil | Union 2015 | Union 2018 | wer gewinnt |
| --- | --- | --- | --- |
| Säkulares Zentrum, Liberale Mitte, prinzipientreu | 47,0 | 10,3 | Yesh Atid +37,6 |
| Säkulares Zentrum, Liberale Mitte, pragmatisch | 46,3 | 28,6 | Yesh Atid +20,0 |
| Säkulare Peripherie, pragmatisch | 33,9 | 11,6 | Likud +13,0, Kulanu +9,3, Yisrael Beiteinu +6,7 |
| Traditionelle, Sozialer Flügel, pragmatisch | 38,0 | 17,3 | Shas +9,4, Likud +5,7 |
| Russischsprachige, pragmatisch | 29,1 | 9,4 | Yisrael Beiteinu +13,8, Likud +9,4, Kulanu +7,8 |
| Traditionelle, Nationaler Flügel, pragmatisch | 26,6 | 11,0 | Likud +7,6, Shas +6,3 |
| Säkulares Zentrum, Friedenslager, prinzipientreu | 63,8 | 49,8 | Meretz +12,4 |
| Säkulares Zentrum, Friedenslager, kompromisslos | 35,5 | 22,5 | Meretz +13,0 |

Die Wähler der Union kommen im Modell im April 2015 zu 61 % aus dem Säkularen Zentrum, zu 20 % aus den Traditionellen, zu 9 % aus den Russischsprachigen und zu 7 % aus der Säkularen Peripherie. Der Teil aus der Mitte geht zu Yesh Atid, wie echt. Das gute Drittel aus den anderen Milieus geht mit dem Abklingen des Ausgangswerts (96) zurück zu Likud, Kulanu, Shas und Yisrael Beiteinu. Der Ausgangswert hebt eine Liste in allen Milieus gleich, er unterscheidet nicht, wo ihr Überschuss von 2015 saß. So wächst der rechte Block bis 2019 auf 67 Sitze (echt 60), und Yesh Atid bekommt nur den Teil aus der Mitte.

Warum die Stimmen gegen Netanyahu nicht der stärksten Herausforderin folgen. Der Bonus für das Amt teilt sich im Lager nach Stimmen² (93). Yesh Atid mit 14 und die Union mit 12 Sitzen teilen ihn fast gleich (etwa 0,54 und 0,39 bei Meretz 5), es entsteht kein Sog zu einer Liste. Erst eine gemeinsame Liste zieht ihn auf sich, die größte gemessene kommt auf 21 Sitze. Diese Rechnung ist aus der Formel abgeleitet, nicht im Lauf gemessen.

## 124 Ansehen nach Bekanntheit in der Abstimmung über den Vorsitz (von Pascal entschieden, Z a, Wert S, ändert 120)

Abschnitt Chef, Abstimmung der Gruppen. Suchen „Bekanntheit plus 3 mal Beliebtheit, durch 4 (S)“, ersetzen durch „Bekanntheit plus 3 mal Ansehen, durch 4. Ansehen ist 50 plus (Beliebtheit − 50) mal Bekanntheit durch 100 (S), Unbekannte sind weder beliebt noch verhasst“. Schalter KT_AUS=ansehen_bek.

Gegenproben mit Startwerten. Netanyahu 95,2 gegen Sa'ar 84,9. Herzog 89,8, Yachimovich 91,8, Shaffir 78,8, Peretz 75,4 (mit den neuen Startdaten, Nähe 15,0 statt 8,8), Gabbay 73,7. Gal-On 92,1 gegen Zandberg 81,1. Eine erzeugte Person mit Bekanntheit 45 und Beliebtheit 60 an Netanyahus Position kommt auf 77,7, Netanyahu mit Beliebtheit 45 auf 84,1 und mit 35 auf 76,7, als Ministerpräsident je 15 mehr.

Messung v130. Netanyahu gestürzt in 10 von 36 Läufen (v129 17, v128 4), Prüfung weiter rot, Sieger wieder erzeugte Personen. Herausforderer gewinnen 80 von 501. Bei der Arbeitspartei bis April 2019 verliert Peretz 15 von 15 Abstimmungen, Shaffir gewinnt 3 von 19, Ashkenazi 1 von 13, Herzog wird in 5 Läufen gestürzt.

Zu Z b. Die Umfragebilanz (99) und der Stand der Umfragen in der Beliebtheit (104) überschneiden sich, aber wenig, 0,5 je Sitz in der Beliebtheit gegen 1 je Sitz in der Bilanz. Die Bilanz bleibt an. Woher Netanyahus Beliebtheit nach 2020 auf 31 bis 48 fällt, ist nicht aufgeschlüsselt.

## 125 Startdaten Peretz (von Pascal freigegeben, AC, Werte Ü)

Abschnitt Startdaten Personen 2015, Zeile Amir Peretz. Suchen die Werte Sicherheit 0, Nation +50, Religion −30, Wirtschaft −60, Freiheit −20, ersetzen durch Sicherheit −40, Nation +20, Religion −40, Wirtschaft −60, Freiheit −40. Quellenabschnitt ergänzen, PBS Frontline (Who's Who in Israeli Politics, Amir Peretz), Forward 2005 (New Labor Chief Upends Israeli Politics), Jerusalem Post 2019 (Amir Peretz, Labor-Gesher). Geändert in daten/politiker_2015.json.

## 126 Zu AB, was das Doc sagt (ohne Änderung)

Doc, Personal, Zeile Vergabe. „Minister werden wie im Original nie entlassen. Umgebildet wird nur bei einer Nachverhandlung.“ Eine Regel zur Fortführung über eine Regierungsbildung hinweg steht dort nicht. Wer 2015 im Spiel Verteidigungsminister wird, ist nicht gemessen.

## 127 Ausgangswert nur in den Zielmilieus der Partei, Startwahl neu geeicht (von Pascal entschieden, AD, ändert 112)

Abschnitt Wählermodell, Absatz „Was das Modell für 2015 nicht erklärt“.

Suchen „In Milieus ohne eigene Partei wirkt er nicht, dort zählt nur die Person.“

Ersetzen durch „Er wirkt nur in den Zielmilieus der Partei, anderswo zählt nur die Person. Parteien ohne Zielmilieus in den Daten behalten die alte Regel (Milieus mit eigener Partei).“

Warum. Der Ausgangswert hob eine Liste in allen Milieus gleich. Klang er ab (96), verlor die Union auch in der Peripherie und bei den Traditionellen, wo ihr Überschuss von 2015 nicht saß, und die Stimmen gingen nach rechts. Vorbild, der Überschuss der Union 2015 saß im Säkularen Zentrum. Gegenprobe, die Startwahl trifft im Mittel weiter alle Listen (Likud 30, Union 24, Yesh Atid 11, Kulanu 9, alle anderen genau). Schalter KT_AUS=asc_ziel nur zum Vergleich.

Neue Eichung auf den Wahltag (daten/eich_wahltag.json, zwei Runden mit uebergabe/diag/eich_wahltag.py). Versatz je Liste Likud +0,036, Union +0,017, Vereinte Liste −0,022, Yesh Atid +0,090, Kulanu −0,031, Jüdisches Heim +0,010, Shas −0,016, Yisrael Beiteinu −0,034, UTJ +0,005, Meretz +0,033, Yachad +0,056.

Gemessen (v131 und v133, 36 Läufe). Wähler der Union im April 2015 zu 66 % Säkulares Zentrum (vorher 61), 13 % Traditionelle (20), 11 % Säkulare Peripherie (7), 6 % Russischsprachige (9). Umfragen der Union 2016 bis 2018 je Halbjahr 16,1, 14,7, 12,6, 11,8, 12,3, 12,2 (echt 15, 10, 11, 18, 12, 12, Ü). Yesh Atid 12,8 bis 14,3 (echt 19 bis 26), steigt also nicht. Rechter Block ohne Yisrael Beiteinu bei der ersten Wahl ab 2019 Mitte 66 (v130 67, echt 60). Startwahl, alle Listen innerhalb eines Sitzes in 19 von 36 Läufen (v127 28), Block unter 61 in 14 Läufen. Das ist schlechter als vorher und offen.

## 128 Herkunft zählt in der Abstimmung über den Vorsitz halb (von Pascal entschieden, AE, Werte S, ändert 120 und 124)

Abschnitt Personal, Zeile „Ausgang einer Herausforderung“.

Suchen „dazu +20 für dasselbe Milieu und +10 für denselben Anteil wie die Gruppe“

Ersetzen durch „dazu +10 für dasselbe Milieu und +5 für denselben Anteil wie die Gruppe (S)“

Warum. Peretz verlor jede Abstimmung gegen Herzog, weil die Gruppen des Säkularen Zentrums Herzog 30 Punkte Vorsprung aus der Herkunft gaben. Vorbild Peretz 2005 und 2019. Gemessen (v133). Peretz gewinnt gegen Herzog 4 von 16 Abstimmungen (v130 0 von 15). Herzog wird bis April 2019 in 14 von 36 Läufen gestürzt (echt gestürzt 2017). Gegenproben. Netanyahu hält den Likud, 6 von 151 Herausforderungen gewonnen, Prüfung grün. Gabbay tritt in keinem Lauf in der Arbeitspartei an, er steht in den Startdaten bei Kulanu, diese Gegenprobe ist so nicht messbar. Meretz bis 2019 eine Herausforderung in 36 Läufen, verloren, echt trat Gal-On 2018 ohne Abstimmung zurück. Schalter KT_AUS=herkunft_halb.

## 129 Minderheit oder Neuwahl, der Ministerpräsident wägt ab (von Pascal entschieden, V b zweiter Teil)

Abschnitt Verhandlungen, Tabelle Sondierung, Zeile „Minderheit“.

Suchen „Die Tolerierer markieren tolerieren oder nein, gerechnet wie beim Tolerierer“

Ersetzen durch „Die Tolerierer markieren tolerieren oder nein, gerechnet wie beim Tolerierer. Der Kandidat selbst vergleicht die Minderheit mit einer Neuwahl nach seinem Neuwahlanreiz, gerechnet ohne die Deckelung bei 0. Liegt er über 10, bildet er keine Minderheitsregierung“

Warum. Vorbild Mai 2019, Netanyahu ließ die Knesset auflösen, statt mit 60 Sitzen zu regieren. Gemessen (v131 gegen v133). Minderheitsregierungen in 4 statt 13 Läufen, zusammen 228 statt 1030 Wochen. In vier nachgerechneten Bildungen lag der Anreiz des Likud bei 100 bis 121, er zog jedes Mal die Neuwahl vor. Zweite Wahl 2015 in 13 statt 11 Läufen. Schalter KT_AUS=minderheit_neuwahl.

## 130 Rauswurf eines gebrauchten Partners nur bei einer Option, der alle zugestimmt haben (Berichtigung, Wert Ü bleibt)

Abschnitt Rauswurf, Zeile „wann der Computer es tut“. Der Text bleibt („wenn eine Nachverhandlung ohne ihn nach Wert mal Erfolgschance mindestens +10 (S) mehr bringt“). Der Code nahm dafür jede Kombination mit 61 Sitzen aus der letzten Sondierung, auch eine, die niemand wollte. Jetzt zählt nur eine, bei der alle ja gesagt haben. Fall dazu, Lauf 18, die UTJ fiel nach dem Gesetz zur Konversion von 61 auf 21 und flog aus einer Regierung mit 66 Sitzen, die danach 60 hatte. Schalter KT_AUS=rauswurf_option.

Gemessen (v133). 62 Rauswürfe in 24 Läufen (v131 73 in 27). In 14 Fällen (11 Läufe) löst der Likud binnen 26 Wochen danach auf. Sieben Fälle einzeln nachgerechnet (uebergabe/diag/rauswurf.py), fünf mal hatte die Regierung auch ohne den Partner 61 Sitze, keine Auflösung als Folge. Zwei mal brauchte er ihn (54 und 55 Sitze ohne ihn), warf ihn wegen einer Option aus der letzten Sondierung hinaus, die es dann nicht mehr gab, und löste auf. Offen, siehe Vorschlag im Bericht v17 (frische Sondierung vor dem Rauswurf).

## 131 Wert der Ressorts nach dem Wunsch der Partei (Vorschlag statt AA, Entscheidung offen, nur mit KT_AN=ressort_wert,ressort_wunsch, Wert S)

Betrifft Entscheidung V a (119). AA wie entschieden gebaut (KT_AN=unentbehrlich) und gemessen. Bei Block 61 ist jeder Partner unentbehrlich, das Jüdische Heim bekäme sein erstes Wunschressort, nach den Daten die Verteidigung, die Summe des Likud fällt auf −18, am Ergebnis ändert sich nichts. V a allein lässt Yisrael Beiteinu bei Block 61 statt der UTJ eintreten (40 von 40), weil das Innenministerium seine Summe von −20 auf −5 hebt.

Vorschlag. Ein Ressort ist einer Partei so viel wert, wie sie es sich wünscht. Wert gleich 5 mal 3 mal Wunschwert des Ressorts durch den höchsten Wunschwert der Partei mal Ämtergewicht des Chefs (S). Das erste Wunschressort zählt 15 wie eines der großen drei, das Innenministerium für Yisrael Beiteinu 6,6 statt 10.

Gemessen. Verhandlungstest 2015, 100 von 100 die echte Koalition. Block 61, Yisrael Beiteinu bleibt draußen (40 von 40). Block 60, Yisrael Beiteinu tritt ein (40 von 40). Rot bleibt, die Justiz hält dann der Likud und nicht das Jüdische Heim, das mit der Bildung schon zufrieden ist. Verlauf v134 gegen v133. Zweite Wahl 2015 in 3 statt 13 Läufen, dafür Wahl 2016 bis Mitte 2018 in 14 statt 3, zusammen 17 statt 16. Die Regierung mit sechs Parteien hält in keinem von 10 Läufen. Ursache in zwei nachgerechneten Läufen, sie entsteht mit einer Rotation (Likud zuerst, Yisrael Beiteinu ab März 2017), bei der Übergabe stimmt der Likud gegen die Regierung (Anreiz 49). Netanyahu gestürzt 11 statt 6.

## 132 Fortführung der Ämter über eine Regierungsbildung hinweg (Vorschlag zu AB, Entscheidung offen, nur mit KT_AN=fortfuehrung)

Abschnitt Personal, Zeile „Vergabe“. Vorschlag, hinter „Umgebildet wird nur bei einer Nachverhandlung.“ einfügen „Bei einer neuen Regierung behält ein Minister sein Ressort, solange seine Fraktion es hält.“

Gemessen. Ohne die Regel verteilt jede Regierungsbildung alle Ämter neu. In drei Läufen wird 2015 Gideon Sa'ar (2) oder Silvan Shalom (1) Verteidigungsminister, Ya'alon bleibt mit dem höchsten Wert nach Netanyahu (365 bis 374) ohne Amt, weil Netanyahu als Egoist hart vergibt und Rivalen ans Ende schiebt. Mit der Regel behält Ya'alon die Verteidigung, in zwei Läufen bis Ende 2016. Verlauf mit der Regel siehe Bericht v17 (v135).

## 133 Was in der Abstimmung der eigenen Partei nicht zählt (Vorschlag zu Z b, Entscheidung offen, nur mit KT_AN=partei_recht und partei_abnutzung)

Abschnitt Personal, Zeile „Ausgang einer Herausforderung“. Vorschlag, anfügen „Stöße aus Ermittlung, Anklage, Einstellung und Freispruch und die Abnutzung im Amt zählen in dieser Abstimmung nicht.“

Gemessen (uebergabe/diag/beliebtheit_quellen.py, 8 Läufe, Ruhewert von 60 auf den Tiefpunkt 40 bis 50). Abnutzung im Amt −2,5 bis −10,1 (in 6 von 8 Läufen die größte Quelle). Umfragen nach 91 und 104 −1,2 bis −10,1. Ermittlung und Anklage zusammen −1,2 bis −4,7 (in 7 von 8 Läufen). Fehltritte 0 bis −5,2. Wahlergebnis gegen Erwartung −1,8 bis +2,2. Stimmung im Land als Ministerpräsident −2,5 bis +0,8. Der Verlust des Amts hat keinen eigenen Stoß. Vorbild, der Likud bestätigte Netanyahu im Dezember 2019 nach der Anklage mit 72 % gegen Sa'ar.

## 134 Startdaten Gantz geprüft (Vorschlag, Werte Ü, nicht geändert)

Heute Sicherheit +30, Nation +40, Religion −40, Wirtschaft +10, Freiheit −30. Programm von Blau-Weiß im März 2019. Kein einseitiger Rückzug, Siedlungsblöcke, Jordantal, Golan und ganz Jerusalem bleiben, dazu Trennung von den Palästinensern über eine regionale Konferenz, kein Wort zu einem palästinensischen Staat. Das Nationalstaatsgesetz bleibt und wird um ein Grundgesetz zur Gleichheit ergänzt. Öffentlicher Verkehr am Schabbat nach Entscheidung der Gemeinde, Aufhebung des Ladengesetzes, eingetragene Partnerschaften, Wehrpflicht für Jeschiwa-Schüler, der Teil zu Religion und Staat stammt aus dem Programm von Yesh Atid.

Vorschlag. Sicherheit +30 und Nation +40 bleiben (zwischen Lapid +10 und +40 und Ashkenazi +40 und +45, passt zum Programm). Religion von −40 auf −50 (Lapid −65). Wirtschaft und Freiheit bleiben. Quellen Ynet und Jerusalem Post vom März 2019, Israel Hayom vom 5. und 7. März 2019, Jewish Virtual Library.

## 135 Entscheidungen AG, AI, AJ und AK eingeschaltet (von Pascal entschieden am 7. Dezember 2026)

Die Vorschläge 131 (Wert der Ressorts nach dem Wunsch der Partei), 132 (Fortführung der Ämter) und 133 (Ermittlung, Anklage und Abnutzung zählen in der Abstimmung der eigenen Partei nicht) gelten jetzt ohne Schalter, ihr Doc-Text steht dort. 134, Startdaten Personen 2015, Zeile Benny Gantz, suchen „Religion −40“, ersetzen durch „Religion −50“ (Ü), Sicherheit +30 und Nation +40 bleiben. Schalter nur zum Vergleich KT_AUS=ressort_wunsch, fortfuehrung, partei_recht, partei_abnutzung.

## 136 Rotation zählt beim Zweiten mal der Chance auf die Übergabe (von Pascal entschieden, AH, Werte S)

Abschnitt Summe, Zeile „Rotation“.

Suchen „zuerst Ministerpräsident +30, als Zweiter +20, zusammen so viel wie das ganze Amt.“

Ersetzen durch „zuerst Ministerpräsident +30, als Zweiter +20 mal der Chance, dass es zur Übergabe kommt, zusammen höchstens so viel wie das ganze Amt. Die Chance rechnet der Zweite aus dem Neuwahlanreiz des Ersten in der Lage nach dem Wechsel (der Zweite ist Ministerpräsident, der Erste Wechsel-Ministerpräsident mit seinen Ressorts, die halbe Wahlperiode ist um), mit den heutigen Umfragen. Bis Anreiz 0 ist sie 1, ab 20 ist sie 0, dazwischen gerade (S). Auch das Gewicht 4 des Postens Wechsel-Ministerpräsident zählt mal dieser Chance.“

Warum. Bei Block 60 bekam Yisrael Beiteinu mit 6 Sitzen eine Rotation und der Likud sprengte sie bei der Übergabe. Vorbilder Gantz 2020 (nahm an, Netanyahu brach) und Lapid 2022 (bekam sein Jahr). Die gleiche Rechnung steht im Doc schon bei gemeinsamen Listen („als Zweiter +20, mal der Chance zu regieren“). Der Satz zum Posten ist von mir ergänzt, ohne ihn nahm der Kleine die Rotation allein für das Gewicht des Postens (v136, Rotation in der Startregierung in 11 von 36 Läufen bei Chance 0). Gemessen v137, Rotation in der Startregierung 2015 in 4 von 36 Läufen (echt keine), dort lag die Chance bei 0,64, weil das Lager des Likud unter 61 lag. Schalter KT_AUS=rot_chance.

## 137 Vor dem Rauswurf sondiert der Ministerpräsident neu (von Pascal entschieden, AL, ohne Änderung am Doc, der Code wich ab)

Abschnitt Rauswurf, Zeile „wann der Computer es tut“. Der Text bleibt. Der Code nahm die Optionen der letzten Regierungsbildung, jetzt rechnet er eine Nachverhandlung ohne den Partner mit den heutigen Sitzen und Summen (Wert des Ministerpräsidenten mal Erfolgschance) und vergleicht sie mit seiner Summe in der jetzigen Koalition, Schwelle +10 wie im Doc. Die Bedingung Zufriedenheit unter 20 aus dem Übergang entfällt. Gemessen v137, 36 Rauswürfe in 19 Läufen (v133 62 in 24). Schalter KT_AUS=rauswurf_sondierung.

## 138 Verlust im Neuwahlanreiz mit dem Wunschwert der Ressorts (Folge aus AG, gebaut und markiert, Entscheidung offen)

Abschnitt Neuwahlanreiz, Zeile „Verlust“.

Suchen „also ihre Ressorts je Punkt Gewicht +5 mal Ämtergewicht“

Ersetzen durch „also ihre Ressorts je Punkt Gewicht +5 mal Ämtergewicht, dazu für Partner der eigene Wert ihrer Ressorts nach ihrem Wunsch wie in der Verhandlung (131)“

Warum. Seit AG ist einem Partner sein Ressort beim Eintritt bis zu 15 Punkte wert, beim Bruch zählte es weiter nur nach Gewicht. Das Jüdische Heim ist mit AG schon mit der Bildung zufrieden, bekommt die Justiz nicht mehr und hielt dann so wenig, dass eine einzelne gute Umfrage zum Austritt reichte. Gemessen an 12 Läufen mit der echten Koalition bis Juni 2016, Austritt des Jüdischen Heims in 7 von 12, ohne AG in 1, ohne Fortführung in 1, mit dieser Änderung in 0 von 7 nachgerechneten. Vorbild November 2018, Bennett drohte und blieb. Gegenprobe Lieberman November 2018, sein Austritt läuft über die Zufriedenheit und bleibt möglich (in v137 0 Läufe, siehe Bericht). Schalter KT_AUS=verlust_wunsch.

## 139 Keine Gründung nach dem Ereignis Listen (Klarstellung, der Code wich ab, Entscheidung offen für den zweiten Satz)

Abschnitt Gründung durch Parteilose, Zeile „Zeitpunkt“, und Neugründung aus einem Milieu, Zeile „Grenzen“.

Suchen „im letzten Jahr vor einer Wahl oder sofort, wenn eine vorgezogene Neuwahl ansteht“

Ersetzen durch „im letzten Jahr vor einer Wahl bis zum Ereignis Listen oder sofort, wenn eine vorgezogene Neuwahl ansteht, dann von der Auflösung bis zum Ereignis Listen. Der Entschluss verteilt sich auf diese Wochen. Danach stehen die Listen fest, gegründet wird erst wieder nach der Wahl“

Warum. Das Doc sagt, nach dem Ereignis Listen stehen die Listen fest und zum Start ist es vorbei. Der Code ließ Gründungen bis zum Wahltag zu. Im Januar und Februar 2015 gründeten Ehud Barak und erzeugte Quereinsteiger Parteien, die bei der Startwahl antraten (bis 4,8 % und 6 Sitze, Yisrael Beiteinu fiel in einem Lauf unter die Hürde). Das war die größte einzelne Quelle der Streuung der Startwahl. Gemessen (36 Läufe, uebergabe/diag/startwahl_streuung.py), alle Listen innerhalb eines Sitzes in 27 statt 19 Läufen, Streuung der Stimmen der Union 0,70 statt 1,05 Punkte, Yesh Atid 0,41 statt 0,85. Schalter KT_AUS=listen_fest.

## 140 Stimmteilungsabkommen auch für Listen nahe der Hürde (der Code wich ab, ein Satz zur Klarheit)

Abschnitt Wahlsystem, Zeile „Stimmteilungsabkommen“. Hinter „Gilt nur, wenn beide die Hürde allein schaffen.“ einfügen „Das entscheidet sich bei der Zählung. Abschließen kann, wer die Hürde nach den Umfragen eher schafft als nicht.“

Warum. Der Code ließ nur Listen zu, die zu 95 % sicher über der Hürde lagen, also ab etwa 5,9 %. Shas, UTJ, Yisrael Beiteinu und Meretz schlossen 2015 nie ein Abkommen, echt hatten alle vier eines. Gemessen, alle Listen innerhalb eines Sitzes in 30 statt 26 Läufen, Shas mit UTJ jetzt in 36 von 36 Läufen wie echt. Die übrigen Paare folgen dem Beziehungswert und weichen von 2015 ab (Likud mit Kulanu in 26 Läufen und mit dem Jüdischen Heim wie echt in 10, Zionistische Union mit Yesh Atid in 30 und mit Meretz wie echt in 6, Kulanu mit Yisrael Beiteinu wie echt in 8, Vereinte Liste mit Meretz in 29, echt ohne Abkommen). Schalter KT_AUS=abkommen_sicher.

## 141 Eichung auf den Wahltag neu (ändert die Werte aus 127)

daten/eich_wahltag.json, vier Runden mit je 36 Läufen. Versatz je Liste Likud +0,045, Union +0,031, Vereinte Liste −0,600, Yesh Atid +0,034, Kulanu +0,005, Jüdisches Heim +0,013, Shas −0,006, Yisrael Beiteinu −0,046, UTJ +0,005, Meretz +0,068, Yachad +0,080.

Die Vereinte Liste lag am Wahltag im Mittel bei 11,00 statt 10,77 % und bekam in 33 von 36 Läufen 14 statt 13 Sitze, der Sitz fehlte meist Kulanu. Ihr Anteil reagiert kaum auf den Ausgangswert (0,4 Punkte je 1,0), deshalb der große Wert. Ursache ist der Wahlkampf, er hebt den Anteil der arabischen Bürger an allen Stimmen von 11,2 auf 11,6 %. Ein Faktor auf die Beteiligung half nicht, die Eichung des Januarstands gleicht ihn wieder aus (gemessen mit 0,977 und 0,954, zurückgenommen).

| Liste | echt Sitze | kleinster, mittlerer, größter Wert | Läufe genau | Stimmen Mittel | echt |
| --- | --- | --- | --- | --- | --- |
| Likud | 30 | 28, 30, 32 | 20 | 23,38 | 23,40 |
| Zionistische Union | 24 | 22, 24, 26 | 15 | 18,75 | 18,67 |
| Vereinte Liste | 13 | 13, 13, 14 | 31 | 10,60 | 10,61 |
| Yesh Atid | 11 | 9, 11, 12 | 23 | 8,86 | 8,82 |
| Kulanu | 10 | 9, 9, 10 | 11 | 7,46 | 7,49 |
| Jüdisches Heim | 8 | 7, 8, 9 | 28 | 6,71 | 6,74 |
| Shas | 7 | 7, 7, 8 | 33 | 5,71 | 5,73 |
| Yisrael Beiteinu | 6 | 6, 6, 7 | 34 | 5,12 | 5,10 |
| UTJ | 6 | 6, 6, 6 | 36 | 4,96 | 4,99 |
| Meretz | 5 | 4, 5, 5 | 32 | 3,98 | 3,93 |

Alle Listen innerhalb eines Sitzes in 30 von 36 Läufen (v133 19). Block aus Likud, Kulanu, Jüdischem Heim, Shas und UTJ 59 in 2, 60 in 15, 61 in 14, 62 oder 63 in 5 Läufen. Rechnerisch lag der echte Block bei 60,8 Sitzen (48,35 % von den Stimmen über der Hürde), im Spiel im Mittel bei 60,5 mit einer Streuung von 0,8. Die Reststreuung bleibt auch mit fehlerfreien Umfragen und ohne Personalschritt (33 von 36, Likud 0,48 Punkte), sie kommt aus Wahlkampf und Ereignissen der zehn Wochen.

## 142 Gemessen, Lager am Stichtag April 2019 und Umfragen 2016 bis 2018 (v137, ohne Doc-Text)

Sitze am 9. April 2019, als wäre Wahl (36 Läufe, unten, Mitte, oben ohne die äußeren drei).

| Lager | echt | Spiel | Mitte gegen echt |
| --- | --- | --- | --- |
| Mitte und links ohne Meretz (Yesh Atid, Arbeitspartei, Gantz) | 41 | 21, 30,5, 36 | −10,5 |
| Likud | 35 | 25, 30, 33 | −5 |
| Listen rechts vom Likud | 5 | 9, 12, 21 | +7 |
| arabische Listen | 10 | 12, 15, 16 | +5 |
| Kulanu | 4 | 0, 6,5, 9 | +2,5 |
| Yisrael Beiteinu | 5 | 5, 7, 14 | +2 |
| Haredim | 16 | 13, 15, 16 | −1 |
| Meretz | 4 | 0, 4,5, 6 | +0,5 |

Der Stimmenanteil des rechten Lagers stimmt (Spiel 45,7 %, echt 41,9 % mit Sitz und 6,0 % unter der Hürde bei Neuer Rechter und Zehut, Quelle IDI und Times of Israel). Im Spiel scheitert rechts keine Liste (0,0 %), die 7 Sitze bleiben rechts vom Likud. Bei den arabischen Listen fehlen die Spaltung der Vereinten Liste und der Einbruch der Beteiligung von 2019. Gantz steht am Stichtag in 22 Läufen auf einer Liste, allein in 11 Läufen mit 4 bis 7 Sitzen (echt allein 13 bis 15, Wert aus dem Folgeauftrag zu v14), mit Yesh Atid in 7 Läufen mit 11 bis 19 (echt 35).

Umfragen je Halbjahr, Mitte der Läufe, darunter echt (Ü aus Bericht v17).

| Liste | 2016 I | 2016 II | 2017 I | 2017 II | 2018 I | 2018 II |
| --- | --- | --- | --- | --- | --- | --- |
| Likud | 26,3 | 27,1 | 27,3 | 26,6 | 26,8 | 27,6 |
| echt | 27 | 23 | 24,5 | 26 | 30 | 33 |
| Union | 14,9 | 13,5 | 12,3 | 11,6 | 12,0 | 11,5 |
| echt | 15 | 10 | 11 | 18 | 12 | 12 |
| Yesh Atid | 13,4 | 13,1 | 14,8 | 14,4 | 13,7 | 10,5 |
| echt | 19 | 25 | 26 | 21 | 21 | 18,5 |
| arabisch | 14,7 | 14,7 | 14,2 | 14,6 | 14,8 | 14,7 |
| echt | 13 | 13 | 13 | 11 | 12 | 12 |
| Jüdisches Heim | 9,5 | 9,7 | 9,6 | 9,7 | 9,8 | 6,9 |
| echt | 12 | 13 | 12,5 | 12 | 11 | 10 |
| Kulanu | 10,8 | 10,1 | 9,9 | 9,4 | 8,8 | 7,2 |
| echt | 7 | 6 | 7 | 7 | 7 | 6 |
| Yisrael Beiteinu | 7,2 | 7,4 | 7,9 | 7,4 | 7,6 | 6,6 |
| echt | 8 | 9 | 7 | 6 | 6 | 6 |
| Shas | 8,8 | 9,1 | 9,4 | 9,6 | 10,0 | 9,3 |
| echt | 7 | 7 | 6,5 | 4,5 | 5 | 4 |
| Meretz | 5,8 | 5,9 | 5,8 | 5,6 | 5,9 | 4,8 |
| echt | 6 | 6 | 6 | 5 | 7 | 5,5 |

Im ersten Halbjahr 2017 fehlen Yesh Atid 11 Sitze, zu viel haben Likud 3, Kulanu 3, Shas 3, arabische Listen 1 und Yisrael Beiteinu 1. Zu Shas ist die Vergleichsgröße schief, die Umfragen sahen Shas vor der Wahl 2019 bei 4 Sitzen, gewählt wurden 8 (Jerusalem Post, Israel Hayom vom 12. April 2019). Am Ergebnis gemessen liegt Shas im Spiel 1 bis 2 Sitze zu hoch, nicht 5.

## 143 test_richtung, Belege zu den drei Abweichungen (ohne Änderung, Vorschlag an Pascal)

| Zelle | Erwartung im Test | Spiel | Beleg | Vorschlag |
| --- | --- | --- | --- | --- |
| Nationalreligiöse, kompromisslos | Tkuma vor Jüdischem Heim | Jüdisches Heim 48,0, Tkuma 37,7 | IDI zur Wahl 2021, Nationalharedim wählten Religiösen Zionismus zu 42 % und Yamina zu 4 %, die übrigen Nationalreligiösen Yamina 31, Religiösen Zionismus 28, Likud 23 | Erwartung belegt, Fehler im Modell, offen |
| Nationalreligiöse, pragmatisch | Jüdisches Heim vor Likud | Likud 37,0, Jüdisches Heim 29,5 | 2015 wechselten rechte Wähler in den letzten Tagen strategisch zum Likud (FiveThirtyEight, Uvdot-Studie in der Jerusalem Post), in den Siedlungen lag das Jüdische Heim nur noch knapp vor dem Likud (Jerusalem Post), 2021 wählten 23 % aller Nationalreligiösen Likud | Erwartung nicht belegt. Vorschlag, die Zelle verlangt nur, dass beide zusammen vorn liegen und höchstens 15 Punkte auseinander |
| Traditionelle, Nationaler Flügel | Jüdisches Heim wächst zum harten Ende | 3,2, 0,9, 1,2 %, Likud 95 % der Kompromisslosen | JPPI, 47 % der wenig religiösen und 55 % der religiösen Traditionellen wählten Likud. IDI 2021, bei den religiösen Traditionellen Shas 10 % und Religiöser Zionismus 7 % | Erwartung nicht belegt. Vorschlag, das harte Ende dieses Flügels ist der Likud selbst, geprüft wird Likud gegen Kulanu |

## 144 Stimmteilungsabkommen der Startwahl 2015 sind Startdaten (von Pascal entschieden, AP)

Abschnitt Startszenario, Zeile „Listen“.

Suchen „Stimmteilungsabkommen kommen wie immer beim Ereignis 2 Wochen vor der Wahl.“

Ersetzen durch „Die Stimmteilungsabkommen der Startwahl sind Startdaten wie die Listen (Likud mit Jüdischem Heim, Yisrael Beiteinu mit Kulanu, Zionistische Union mit Meretz, Shas mit UTJ, ohne Abkommen bleiben die Vereinte Liste und Yesh Atid). Computerparteien schließen sie beim Ereignis 2 Wochen vor der Wahl genau so ab. Eine Partei des Spielers entscheidet selbst, ihr echtes Paar ist dann frei.“

Abschnitt Startdaten, Zeile „Stimmteilungsabkommen der Startwahl“.

Suchen „nur für den Rechentest, damit die Restsitze stimmen. 2015 Likud mit Jüdischem Heim“

Ersetzen durch „Startdaten, sie gelten im Spiel für die Startwahl (siehe Startszenario, Listen). 2015 Likud mit Jüdischem Heim“

Warum. Nach der Regel schlossen die Parteien 2015 andere Paare als echt (Likud mit Kulanu in 26 von 36 Läufen, Union mit Yesh Atid in 30), das kostete den Block in einem Teil der Läufe den 61. Sitz. Die echten Paare sind belegt wie die Listen. Schalter KT_AUS=abkommen_start.

## 145 test_richtung nach Entscheidung AR (von Pascal entschieden, ohne Doc-Text)

Der Test ist geändert, die Belege aus 143 stehen im Kopf von tests/test_richtung.py. Pragmatische Nationalreligiöse, verlangt wird nur, dass Likud und Jüdisches Heim die beiden stärksten sind. Traditionelle im Nationalen Flügel, das harte Ende ist der Likud, geprüft wird Likud bei den Kompromisslosen stärker als bei den Pragmatischen. Kompromisslose Nationalreligiöse bleibt wie bisher (Tkuma und Jüdisches Heim höchstens 10 Punkte auseinander, beide vor Otzma, Otzma vor Likud).

## 146 Block der Startwahl 60 bis 62, frühe Wahlen getrennt nach Block geprüft (von Pascal entschieden, AQ, Grenze S)

Abschnitt Abschluss, Verlaufstest (feste Prüfungen). Neuer Text. Der rechte Block der Startwahl (Likud, Jüdisches Heim, Shas, UTJ, Kulanu) liegt bei 60 bis 62 Sitzen (echt 60,8 nach Stimmen, 61 Sitze). Die Prüfung früher Wahlen wird getrennt ausgewiesen. In Läufen mit Block ab 61 hat höchstens ein Viertel eine Knessetwahl bis Mitte 2018. In Läufen mit Block 60 entsteht meist eine Regierung, mit Yisrael Beiteinu oder breiter, eine zweite Wahl 2015 gibt es in höchstens einem Drittel dieser Läufe (S).

Warum. Echt lag der Block rechnerisch bei 60,8 Sitzen, die Streuung aus Wahlkampf und Ereignissen der zehn Wochen beträgt im Spiel 0,8 Sitze. Mit 60 wäre Lieberman 2015 unentbehrlich gewesen. Gemessen v138 (mit 144), Block 61 in 20, 62 in 6, 60 in 7, 59 in 2, 63 in 1 von 36 Läufen. Block ab 61, Wahl bis Mitte 2018 in 1 von 27. Block 60, zweite Wahl 2015 in 1 von 7.

## 147 Aussicht auf das Amt auch nach der Eignung des Spitzenkandidaten (von Pascal entschieden, AS und AU, Werte S, ergänzt 93)

Abschnitt Wählermodell, Absatz zum Bonus für das Amt (Fassung aus 93). Hinter „Im Lager teilt sich der Bonus nach Stimmen², geteilt durch die Summe der Quadrate.“ einfügen.

Neuer Text. Die Aussicht einer Liste richtet sich außerdem nach der Eignung ihres Spitzenkandidaten, so wie echte Umfragen fragen, wer für das Amt geeignet ist. Eignung ist Bekanntheit mal (Ansehen minus 50) durch 50 mal der Anteil der Wähler, für die seine Partei in Frage kommt. Ein Ansehen bis 50 gibt keine Eignung. Der Anteil eines Kandidaten an der Eignung seines Lagers ist seine Eignung² durch die Summe der Quadrate im Lager plus 0,1² für die Antwort „keiner von ihnen“ (S). Die Aussicht der Liste ist ihr Anteil nach Sitzen mal (1 minus die Hälfte der Summe aller Eignungsanteile im Lager) plus die Hälfte ihres eigenen Eignungsanteils (S). Ein Parteichef, der Minister unter einem anderen Regierungschef ist, zählt nicht als Bewerber, seine Eignung zählt nicht. Ausnahme ist eine vereinbarte, noch nicht vollzogene Rotation, dann zählt die Eignung des Zweiten mal der Chance, dass die Rotation hält (wie in 136, Vorbild Gantz 2020) (Entscheidung AU vom 7. Dezember 2026).

Warum. Die Aussicht hing nur an den Sitzen der Umfragen, eine neue Partei mit angesehenem Gründer startete klein und blieb klein. Vorbild Gantz 2019. Die Beliebtheit steckt im Nutzen der Wähler schon als Wert des Kandidaten (Gewicht eta). Hier wird sie nicht ein zweites Mal aufgeschlagen, sie verteilt nur den vorhandenen Bonus im Lager anders, die Summe im Lager bleibt 1. Gegenproben. Kahlon 2015, Kulanu 7,64 % statt 7,59 % (echt 7,61). Netanyahu 2015, Likud 23,63 % statt 23,67 % (echt 23,76). Gabbay hat Ansehen 50 und damit keine Eignung. Ohne die Antwort „keiner“ bekam ein Kandidat mit Ansehen 51 die ganze Eignung seines Lagers, die Union verlor 2015 so 2,5 Punkte an Meretz. Ohne den Satz zu den Partnern hatte Kahlon als beliebter Finanzminister 2018 mehr Aussicht auf das Amt als Netanyahu (Eignungsanteil 0,53 bis 0,63). Vorbilder dafür Lapid 2013 bis 2014 und Gantz 2020 bis 2021 als Minister unter Netanyahu, Bennett 2020 in der Opposition. Schalter KT_AUS=amt_ansehen und amt_partner.

Kritisch. Der Hebel ist kleiner als erhofft. Selbst mit 80 % der ganzen Aussicht seines Lagers käme Gantz allein nur auf 9 Sitze (Lauf 1, Mai 2018, uebergabe/diag/as_probe.py, 4,4 ohne, 6,4 bei 40 %, 7,7 bei 60 %). Was ihm gegen Yesh Atid und die Arbeitspartei vor allem fehlt, ist die Bindung, die eine neue Partei nicht hat (in der Liberalen Mitte Yesh Atid 0,36 bis 0,87, Gantz 0, uebergabe/diag/gantz_nutzen.py).

## 148 Streit um die Richtung, ein bekannter Mitstreiter aus dem Milieu genügt, wenn er mitgeht (von Pascal entschieden, AV, ergänzt O3 vom 4. Dezember 2026)

Abschnitt Zielmilieus ändern (Streit um die Richtung), Satz zu O3 „wer zieht, zieht nur zu Milieus, in deren Spannen er selbst liegt“. Dahinter einfügen.

Neuer Text. Es genügt auch, wenn in seiner Partei ein bekannter Mitstreiter aus diesem Milieu ist (Bekanntheit ab 60 wie beim Ziehen selbst), der in dessen Spannen liegt, mit der Toleranz von 10 Punkten wie bei der Gründung durch Parteilose, und der selbst mitginge (nach den Regeln der Abspaltung für seinen Typ, Egoist, Volkstribun und Strippenzieher gehen nicht mit, der Loyalist nach dem Abstand). Ein Name, der in der alten Partei bleibt, öffnet nichts.

Warum. Punkt 4 der Arbeitsliste, rechts scheitert im Spiel keine Liste an der Hürde, weil die Neue Rechte nie entsteht. Bennett (Religion +20) lag außerhalb der Säkularen Peripherie (Religion bis −10) und hatte deshalb in keinem Lauf einen Wunsch, im Streit um die Richtung gab es bis April 2019 in 36 Läufen keinen einzigen Abgang. Echt warb er Ende 2018 zusammen mit Shaked (säkular, in den Startdaten Säkulare Peripherie, Religion −10) um die säkulare Rechte. Die Toleranz braucht es, weil die Spannen der Milieus wandern, Shaked lag ab 2016 um 2 bis 3 Punkte außerhalb. Gegenprobe Marzel (O3), Otzma hat keinen bekannten Traditionellen und bleibt gesperrt. Schalter KT_AUS=richtung_mitstreiter. Messung im Verlauf v140.

## 149 Der Chef geht aus Rechnung im Jahr vor der Wahl (von Pascal entschieden, AX)

Abschnitt Zielmilieus ändern (Streit um die Richtung), Satz „Wer als Egoist am Gegendruck hängen bleibt, bekommt Groll gegen die Partei und geht ab seiner Austrittsschwelle mit seinem Flügel“. Dahinter einfügen.

Neuer Text. Im Jahr vor der Wahl bis zum Stichtag der Listen (dem Fenster, in dem auch Parteilose gründen, bei einer vorgezogenen Neuwahl ab der Auflösung) braucht es die Austrittsschwelle nicht. Hat er den Wunsch, wird er blockiert und verspricht ihm die Probeumfrage mehr Sitze als die alte Partei, geht er. Außerhalb des Fensters bleibt der Weg über den Groll für Abgänge aus Kränkung. Die Abklingrate des Grolls bleibt.

Warum. Der Grund stand schon im Code (er geht aus Rechnung, nicht aus Kränkung), das Tor war aber der Groll. Mit Zuwachs höchstens 6 je 4 Wochen und Abbau 5 (bei Pragmatischen 10) kam Bennett nie an 50. Vorbilder Bennett Dezember 2018 und Sa'ar Dezember 2020, Gegenprobe Ya'alon 2016 (Kränkung, außerhalb des Fensters). Schalter KT_AUS=abgang_wahl.

## 150 Wert eines Ressorts im Zusammenhang der Koalition (von Pascal entschieden, AW, Werte S und Ü)

Abschnitt Ressorts, Wunschressorts (Ressortwert). Neuer Text. Ein Gesetz gibt seinem Ressort nur Wert, wenn die Koalition es durchlassen würde. Ist ein Partner rot oder schwarz, zählt es nicht, ein Ressort bricht kein Veto. Hat ein Partner Bedenken (orange), zählt es voll, dort braucht es das eigene Ressort. Hat kein Partner etwas dagegen, zählt es halb (S), es käme auch über die Verhandlung oder aus einem fremden Ressort (Befund 122). Gemessen wird der Wert eines Ressorts weiter am höchsten Wert der Partei ohne Zusammenhang (Ü), ein gesperrtes Gesetz macht sein Ressort weniger wert und die anderen nicht wertvoller. Ohne Partner gilt der alte Wert. Die festen ersten Wunschressorts (Jüdisches Heim Bildung, UTJ Gesundheit) bleiben.

Warum. Der alte Wert zählte jedes Gesetz voll, als käme es nur über das Ressort. Yisrael Beiteinu wollte so die Religion (21,0) vor Verteidigung (16,8). Mit Likud, Kulanu, Jüdischem Heim, Shas und UTJ sind seine Gesetze zur Religion gesperrt (Zivilehe, Konversion, Schabbat von UTJ), es bleiben Verteidigung 4,5, Finanzen 3,2, Inneres 2,9, Religion 0,6 (uebergabe/diag/ressort_kontext.py). Gegenproben. Verteidigung für Yisrael Beiteinu 2016 stimmt. Bildung für das Jüdische Heim bleibt. Finanzen 2021 stimmt nicht, in einer Koalition ohne Ultraorthodoxe (Yesh Atid, Jüdisches Heim, Union, Meretz) steht für Yisrael Beiteinu die Religion vorn (15,6), Finanzen an vierter Stelle (3,2). Erste Fassung mit dem höchsten Wert im Zusammenhang als Maß, Yisrael Beiteinu trat 2015 in 4 von 6 Läufen statt UTJ ein, deshalb das Maß ohne Zusammenhang. Damit test_spiel_2015 echte Koalition in 15 von 20 Läufen. Schalter KT_AUS=ressort_kontext.

## 151 Der Überfall, Budget der Nachrichtendienste als Betrag, Chance statt Schwelle, Zurückhalten (von Pascal entschieden, AY, Werte S)

Abschnitt Gesetze, Tabelle der Achsen, Zeile „Budget der Nachrichtendienste“.

Suchen „| Budget der Nachrichtendienste | 3,5 Mrd. 0, **7 Mrd. +20**, 14 Mrd. +40 |“

Ersetzen durch „| Budget der Nachrichtendienste | Betrag, Start 7 Mrd. bei +20, Schritte von 10 % wie die anderen Budgets |“

Abschnitt Sicherheit, Aufklärung. Suchen „Er folgt dem Budget der Nachrichtendienste langsam“. Dahinter einfügen „(Ziel 70 mal Wurzel aus Budget durch 7 Mrd., das Budget zählt wie das Verteidigungsbudget ganz und nicht je Einwohner)“.

Abschnitt Ereignisse, 7. Oktober. Neuer Text. Der Überfall kommt, wenn die Bedrohung durch die Hamas mindestens 55 beträgt und die Aufklärung überrascht wird. Die Chance der Überraschung ist (85 minus Aufklärung gegen die Hamas) durch 40, höchstens 1, mindestens 0,1 (S). Wird sie nicht überrascht, ist der Überfall vereitelt und kommt nicht wieder (Freude 10, halbiert in 3 Wochen, wie beim vereitelten großen Anschlag). Reicht nur die Bedrohung noch nicht, wartet die Hamas wie bisher je 6 Monate, höchstens 2 Jahre.

Abschnitt Sicherheit, neuer Absatz Zurückhalten. Was eine Einheit aufbaut (Fähigkeit, die Basis der Bedrohung), ist getrennt von dem, was sie sichtbar tut (Aktivität, also Anschlagswellen, Raketen und eigene Raketenrunden). Wer einen großen Schlag vorbereitet, hält sich zurück. Seine sichtbare Aktivität fällt auf ein Viertel (S), die Aufklärung wirkt gegen ihn nur zu drei Vierteln (S), und ein begrenzter Einsatz Israels trifft seine Fähigkeit nur zu einem Viertel, weil er die kleinen Gruppen trifft, die an seiner Stelle schießen (S). Ein großer Anschlag wird 26 Wochen vorbereitet (S), der Entschluss dazu fällt mit derselben Chance wie bisher. Der Überfall wird 104 Wochen vorbereitet (S). Gilt für alle Einheiten gleich.

Warum. Gemessen v141, mit Standardbudget kam der Überfall in 8 von 12 Läufen, mit dem verdoppelten Budget in 0 von 24, und der Computer verdoppelte es in 24 von 36 Läufen. Echt stieg es von 7,5 Mrd. 2016 auf 8,6 Mrd. geplant für 2018. Die harte Schwelle widersprach dem Doc (Aufklärung ist keine Garantie). Vorbild für das Zurückhalten, die Hamas hielt sich im August 2022 und im Mai 2023 aus den Runden des Islamischen Dschihad heraus, Israel griff nur den Dschihad an und hielt die Hamas für abgeschreckt (Jerusalem Post, Reuters, Al-Monitor, Carnegie, Studies in Conflict and Terrorism, Links im Bericht v20). Gegenprobe Hisbollah 2015 bis 2023, es entsteht kein zusätzlicher Schlag, vorbereitet wird nur, was ohnehin kommt. Erste Fassung (Chance (95 minus Aufklärung) durch 40, gescheiterte Überraschung wird wiederholt), Überfall in 34 von 36 Läufen, davon 17 erst 2024 und 2025 (v142), deshalb die Fassung oben. Schalter KT_AUS=zurueckhalten, okt7_chance.

## 152 Veto der Finanzen bei Budgetgesetzen (von Pascal entschieden, AZ Schritt 1)

Abschnitt Gesetze, Zustimmung eines zweiten Ressorts. Neuer Text. Jeder Schritt eines Budgetgesetzes nach oben, also jeder, der Geld kostet, braucht die Zustimmung des Finanzministers, wenn das Gesetz nicht selbst bei den Finanzen liegt. Kürzungen brauchen sie nicht. Zögert er (orange), kostet das seine Zufriedenheit, rot und schwarz blockieren. Im Ressortwert zählt ein solches Gesetz für die Partei, die mehr Geld will, auch bei den Finanzen.

Warum. Vorbild im Doc, 2016 lehnten Kulanu und das Finanzministerium Liebermans Rentenzuschlag nur für Einwanderer ab. Messung für Yisrael Beiteinu (uebergabe/diag/ressort_kontext.py). Ohne Ultraorthodoxe (Yesh Atid, Jüdisches Heim, Union, Meretz) Religion 15,6, Finanzen 5,1 (vorher 3,2 und vierte Stelle), Verteidigung 4,0. Finanzen liegt damit vor Verteidigung, die Religion bleibt vorn. Mit Likud, Kulanu, Jüdischem Heim, Shas und UTJ Finanzen 6,5, Verteidigung 4,5, Inneres 2,9, Finanzen liegt jetzt vor Verteidigung (für Kulanu sind die Finanzen dort 11,6 wert). Startregierung 2015 in 16 von 20 Läufen die echte (vorher 15). Schalter KT_AUS=finanz_veto.

## 153 Allein antreten nach dem Abgang (von Pascal entschieden, BB, Vereinfachung Ü)

Abschnitt Zielmilieus ändern (Streit um die Richtung), hinter dem Text aus 149 einfügen.

Neuer Text. Der Egoist rechnet seine neue Partei doppelt so stark, nicht nur beim Gehen, sondern auch beim Ereignis Listen der Wahl, für die er gegangen ist. Liegt sie mit dem doppelten Wert über der Sperrklausel, tritt sie allein an. Die übrigen Parteien einer Liste, die er dadurch verlässt, bleiben zusammen (Ü, ohne neue Verhandlung). Ab der Wahl danach gilt das nicht mehr.

Warum. In 5 von 7 Läufen stand Bennetts neue Partei zur selben Wahl wieder mit dem Jüdischen Heim auf einer Liste (v141). Vorbild April 2019, die Neue Rechte trat allein an, Gegenprobe September 2019, da trat Bennett wieder mit dem Jüdischen Heim an. Gemessen v144, die Partei tritt in 7 von 8 Läufen allein an und hat am Stichtag April 2019 4 bis 8 Sitze, bei der Wahl danach steht sie wieder auf gemeinsamen Listen. Schalter KT_AUS=allein_nach_abgang.

## 154 Wahl des Vorsitzes, eine Regel für alle Parteien (von Pascal entschieden, BJ, Werte S und Ü)

Abschnitt Gegen den Chef und Sperren, Zeile Nachfolge. Suchen „treten die beiden mit dem höchsten Politikerwert an, und die Gruppen stimmen nach derselben Regel ab, nur ohne Abzug. Der Verlierer bekommt +15 Groll gegen den Sieger. In einer Personenpartei wird Chef, wer den höchsten Politikerwert hat“. Ersetzen „treten alle aktiven Politiker der Partei an, auch ein Bürgermeister. Jede Gruppe gibt ihren Anteil dem Kandidaten mit der höchsten Zustimmung (Bekanntheit einfach, Ansehen dreifach, Nähe, Milieu und Anteil wie bei der Herausforderung, ohne Abzug, ±5 Zufall). Wer vorn liegt und 40 % erreicht, ist gewählt, sonst gehen die beiden Besten in die Stichwahl (Ü, Satzung der Arbeitspartei). Der Zweite der ersten Runde bekommt +15 Groll gegen den Sieger. In einer Personenpartei wird Chef, wer nach demselben Maß vorn liegt“.

Zeile Ausgang einer Herausforderung, anfügen. Kommt es zur Wahl, treten außer dem Chef und dem Herausforderer alle an, die es nach ihrem Typ auch wollten (dieselben Bedingungen wie für den Herausforderer, ohne den Wurf). Es gilt dieselbe Regel mit 40 % und Stichwahl, der Chef trägt Bilanz, Groll der Gruppen und Bonus des Ministerpräsidenten wie bisher. Jeder Verlierer wartet bis zur nächsten Knessetwahl. (Gebaut und markiert, Entscheidung offen.)

Zeile Partei mit Rat. Suchen „setzt der Rat den mit dem höchsten Politikerwert an die Spitze, und die Nachfolge bestimmt er genauso“. Ersetzen „setzt der Rat den an die Spitze, der nach dem Maß der Mitglieder vorn liegt (Bekanntheit einfach, Ansehen dreifach, Nähe zur Partei, gemittelt über die Gruppen, ohne Zufall), und die Nachfolge bestimmt er genauso. Einen amtierenden Chef tauscht er nur gegen einen, der mehr als 5 Punkte vor ihm liegt (S)“.

Neue Zeile Begrenzung der Amtszeit. Eine Partei kann in ihrer Satzung die Zahl der Wahlperioden in der Knesset begrenzen (zum Start Ra'am, drei, Ü). Eine Wahlperiode zählt ab 2 Jahren (S). Weil es keine einzelnen Abgeordneten gibt, zählt nur, wer die Partei als Chef in die Wahl geführt hat, dazu die Startdaten (Ghnaim, 18. und 19. Knesset). Wer die Grenze mit der laufenden Wahlperiode erreicht, gibt im Jahr vor der Wahl den Vorsitz ab, tritt nicht mehr an und scheidet mit der Wahl aus.

Neue Zeile Bürgermeister als Chef. Ein Bürgermeister, der Chef wird, bleibt Bürgermeister und übernimmt kein Regierungsamt, der alte Chef behält seines (S). Zieht seine Partei bei der nächsten Knessetwahl ein, gibt er das Amt des Bürgermeisters ab, die Partei stellt den Nachfolger, und er kandidiert nie wieder für ein kommunales Amt.

Startdaten. Mansour Abbas Bekanntheit 25 und Beliebtheit 60 (S, vorher 10 und 50), seit 2007 Generalsekretär von Ra'am und seit 2010 Vizechef der südlichen Islamischen Bewegung. In personen2015.json stehen die acht Parteilosen jetzt ohne Partei (vorher Zehut) und die drei von Otzma unter Otzma (vorher Otzma Yehudit). Die falsche Partei wirkte nur an einer Stelle, vtest.py rechnete ohne laufendes Spiel den Groll der Übergangenen von Zehut mit Gantz, Ashkenazi, Barak und den anderen. waehler.py liest nur Chefs, kommunal.py nur Bürgermeister. Weitere Personen in der falschen Partei habe ich nicht gefunden, die Zuordnung der Bürgermeister steht im Doc (Bürgermeister ohne Partei).

Warum. Mit dem Politikerwert gewann fast immer der Bekannteste, Ali Sallam war in 33 von 36 Läufen Chef von Ra'am (v144). Abweichung von der Vorgabe. Eine gesetzliche Frist, bis zu der ein Bürgermeister vor der Kandidatur zurücktreten muss, gibt es nicht. Paragraf 7 des Grundgesetzes nennt Richter, Offiziere und hohe Beamte, keine Bürgermeister. Verboten ist seit Oktober 1996 nur, beide Ämter zugleich zu halten (Vorbild Halevi, Bürgermeister von Eilat bis 2021, dann Abgeordneter). Stichtag ist deshalb der Einzug in die Knesset, nicht das Ereignis Listen. Warum Abbas 2018. Die Satzung begrenzt Abgeordnete auf drei Wahlperioden, Ghnaim saß in der 18. bis 20. Knesset und durfte 2019 nicht mehr antreten, Abbas war Generalsekretär und Vizechef der Bewegung.

Gegenproben mit Startwerten (uebergabe/diag/chefwahl_gegenproben.py, 400 Abstimmungen je Fall). Arbeitspartei 2017 mit Herzog im Amt und schwach, erste Runde Peretz 42, Gabbay 34, Herzog 17, Herzog scheidet aus, Sieger Peretz 52 %, Gabbay 34 % (echt Gabbay 52,2 zu 47,8). 2019 Peretz 38 %, Shmuli 40 %, Shaffir 22 % (echt Peretz). 2021 Michaeli. Likud 2019 Netanyahu 100 % gegen Sa'ar. Der Rat hält Deri (86 gegen 72), Litzman (84 gegen 78) und Ghnaim (73, Abbas 74, unter dem Vorsprung von 5), 2018 Abbas 74 gegen Sallam 73. Gemessen v145 (36 Läufe). Chef von Ra'am im April 2019 Abbas 26, Salah 6, Sallam 2, Ghnaim 2, im Jahr 2021 Abbas 30. Schalter KT_AUS=chefwahl_alle und KT_AUS=amtszeit_grenze.

## 155 Ruhewert Lapid, Messungen zur Mitte (Folgeauftrag zu v21, Punkt 2, Wert S, gebaut und markiert)

Startdaten Personen, Yair Lapid. Neuer Wert. Ruhewert der Beliebtheit 60 neben dem Startwert 45 (wie bei Lieberman 65). Die 45 vom Januar 2015 sind der Tiefpunkt nach 21 Monaten als Finanzminister, in der Opposition erholt er sich.

Warum. Yesh Atid lag in den Umfragen 2016 bis 2018 bei 12 bis 14 Sitzen (echt im Schnitt 21 bis 23). Lapids Ansehen blieb unter 50, er galt nie als geeignet für das Amt des Ministerpräsidenten und bekam keinen Teil der Aussicht seines Lagers. Gemessen v146, Yesh Atid 2016 bis 2018 bei 14 bis 15 Sitzen (v145 12 bis 13), Liste Gantz mit Yesh Atid am Stichtag April 2019 15, 19, 26 in 14 Läufen (v145 14, 17, 19 in 9 Läufen). Die Eichung auf den Wahltag ist nachgezogen (daten/eich_wahltag.json, drei Runden mit 36 Läufen, Yesh Atid 9,09 statt 8,96 %).

Messungen ohne Änderung am Doc (Bericht v22, Punkt 2). Knappheit am Stichtag April 2019 in der Mitte 0,78, Bonus des Likud 5 Sitze (uebergabe/diag/knappheit.py). Startbild ohne Ausgangswert und ohne Bonus, Mitte-links 25,3 % statt 31,9 %, Union 6,2 % (uebergabe/diag/struktur.py). Zwei Versuche liegen hinter Schaltern und gelten nicht. KT_AN=bindung_alter (Bindung von Yesh Atid nach der Regel ein Viertel je Wahl, in der Liberalen Mitte 25 % statt 100 % der Obergrenze) und KT_AMT_BETA (Stärke des Bonus für das Amt).

## 156 Regulärer Wahltermin nach dem Grundgesetz (von Pascal entschieden, BF, Ü)

Abschnitt Wahltermine, Knesset. Suchen „reguläre Wahl nach 4 Jahren“ (im Code als Lücke im Doc geführt). Neuer Text. Die reguläre Knessetwahl ist am dritten Dienstag des Monats Cheschwan des Jahres, in dem die Wahlperiode endet, war das Jahr davor ein jüdisches Schaltjahr, am ersten Dienstag (Grundgesetz, die Knesset, Paragraf 9). Nach einer vorgezogenen Wahl läuft die Wahlperiode bis zum Cheschwan nach vier Jahren (Paragraf 36), gezählt in jüdischen Jahren. Das Spiel rechnet den jüdischen Kalender selbst (kern/kalender.py).

Warum. Die reguläre Wahl lag im Spiel im März 2019, echt wäre sie am 5. November 2019 gewesen. Geprüft an echten Terminen. Wahl 22. Januar 2013 ergibt 7. November 2017, Wahl 17. März 2015 ergibt 5. November 2019, Wahl 1. November 2022 ergibt 27. Oktober 2026, Wahl 10. Februar 2009 ergibt 22. Oktober 2013. Schalter KT_AUS=termin_cheschwan.

## 157 Altlast in den Startdaten (von Pascal entschieden, BG, Chance S)

Abschnitt Skandale, neue Zeile Altlast. Ein Politiker kann aus der Zeit vor dem Start eine Altlast haben, Taten, die noch nicht aufgefallen sind. Sie fällt mit 30 % im Jahr auf (S), dann beginnt eine Ermittlung, die nach den normalen Regeln läuft (1 bis 3 Jahre, zur Hälfte Anklage). Solange die Altlast offen ist, gibt es keine zufällige Ermittlung gegen ihn. Zum Start Netanyahu (Geschenke von Milchan und Packer über Jahre bis 2016, Gespräche mit Mozes 2008 bis 2014, Bezeq und Walla ab Dezember 2012) und Deri (Ermittlung ab 2016, Vergleich 2022).

Warum. Die Ermittlung gegen Netanyahu begann rein zufällig, bis Ende 2017 in höchstens 14 von 36 Läufen (echt Dezember 2016). Kein Ereignis mit Datum, die Taten sind Startdaten, den Verlauf entscheidet das Spiel. Schalter KT_AUS=altlast.

## 158 Ärger über eine zu weiche Antwort (von Pascal entschieden, BH, Wert S)

Abschnitt Militäreinsatz, hinter der Regel zum Eingriff des Ministerpräsidenten einfügen. Neuer Text. Jeder Partner außer der Partei des Ministerpräsidenten vergleicht die beschlossene Antwort mit der, die er selbst gewählt hätte. Wollte er eine härtere, verliert er 5 Punkte Zufriedenheit je Stufe (Zurückhaltung, begrenzt, groß, Kontrolle), wie bei einem widerwillig getragenen Gesetz. Der Abzug von 5 für den Verteidigungsminister, den der Ministerpräsident überstimmt, entfällt in diesem Fall, damit nichts doppelt zählt.

Warum. Partner ärgerten sich über Gesetze, aber nicht über Entscheidungen zu Einsätzen, Lieberman trat in 0 Läufen aus (echt 14. November 2018 wegen der Waffenruhe). Gegenprobe Bennett, er forderte am selben Tag das Verteidigungsressort und zog das Ultimatum am 19. November zurück. Schalter KT_AUS=einsatz_groll.

## 159 Der Überfall kommt aus dem Zustand, kein Datum (von Pascal entschieden, BC und BD, Werte S)

Abschnitt Zwischenfälle und Überfall, ersetzt die Regeln aus 151 zu Termin, Wiederholung und Vorbereitung.

Neuer Text. Eine Einheit kann eine Sollstärke haben (zum Start nur die Hamas, 52, S). Die Hamas rüstet mit 0,065 je Woche auf statt mit 0,12 (S, geeicht). Liegt ihre Fähigkeit darunter, baut sie still auf und hält sich zurück (ein Viertel der sichtbaren Aktivität, die Aufklärung wirkt gegen sie zu drei Vierteln, ein begrenzter Einsatz trifft sie nur zu einem Viertel). Erreicht sie die Sollstärke, bereitet sie zwei Jahre lang einen großen Überfall vor und hält sich weiter zurück. Danach schlägt sie zu, sobald die Bedrohung mindestens 55 beträgt und kein Einsatz gegen sie läuft, geprüft wird jede Woche. Ob sie überrascht, entscheidet die Chance aus 151. Wird der Plan aufgedeckt, verliert sie 30 % ihrer Fähigkeit, liegt wieder unter der Sollstärke und muss neu wachsen. Ein großer Einsatz oder Kontrolle bricht die Vorbereitung ab. Ein begrenzter Einsatz gegen eine Einheit, die sich zurückhält, endet nach einem Viertel des Schadens (bei 93,75 % statt 75 % der Fähigkeit vom Beginn). Was während eines Einsatzes geschieht (die Vergeltung des Ziels), ist nach seinem Ende kein Anlass für den nächsten Einsatz.

Gestrichen. Der feste Termin 7. Oktober 2023 mit Zeitfenster, die Prüfung alle 6 Monate, die Regel, nach der ein aufgedeckter Überfall nie wieder kommt. Die Markierung am Viertel für den begrenzten Einsatz entfällt, die Regel gilt für alle Einheiten.

Warum. Der Überfall kam in 9 von 21 Läufen erst 2024 oder 2025, weil die Hamas im Oktober 2023 zu schwach war. Gemessen (v145), ihre Fähigkeit lag 2019 bis 2024 in der Mitte bei 38 bis 48 und damit unter dem Startwert 45, weil Israel in fast jedem Jahr einen begrenzten Einsatz gegen sie führte (echt zwischen 2014 und 2023 nur Mai 2021). Vorbild für das stille Aufbauen ist das Doc selbst (2015 hielt die Hamas still und rüstete auf), für die Vorbereitung die Dokumente der Hamas, nach dem Mai 2021 begann die Planung, im Dezember 2022 stand der Plan, Übungen jedes Jahr. Schalter KT_AUS=ueberfall_zustand.

## 160 Ausschluss nach Paragraf 7A (von Pascal entschieden, BI, Chancen S)

Abschnitt Ereignis Listen, neue Zeile Ausschluss. Vor jeder Knessetwahl wird der Ausschluss von Listen und Kandidaten beantragt, wenn ein Grund nach Paragraf 7A vorliegt (Hetze zum Rassismus, Ablehnung Israels als jüdischer und demokratischer Staat, Unterstützung bewaffneten Kampfs). Am Ende entscheidet das Höchstgericht. Eine Liste mit einer Partei, deren Position auf der Achse Nation bei −70 oder darunter liegt, schließt der Wahlausschuss aus, das Gericht lässt sie immer wieder zu. Kandidaten sind betroffen, wenn sie kompromisslos sind und bei Nation und Sicherheit ab 95 liegen (Hetze, Ausschluss mit 25 %) oder bei Nation bis −80 (Ablehnung, Ausschluss mit 5 %). Wer ausgeschlossen ist, tritt bei dieser Wahl nicht an, ein Chef gibt den Vorsitz ab und die Partei wählt nach 154.

Warum. Ben-Gvir wurde in 0 bis 7 Läufen Chef von Otzma, echt wurde er es 2019, nachdem das Höchstgericht Ben-Ari und später Marzel und Gopstein ausgeschlossen hatte. Seit 1985 hielten von 15 Ausschlüssen durch den Wahlausschuss nur 3 vor dem Gericht (Israel Democracy Institute), keiner gegen eine Liste seit 1992. Gegenprobe Balad, 2003, 2009, 2019 und 2022 ausgeschlossen und jedes Mal wieder zugelassen, im Spiel tritt die Liste immer an. Das Modell kann Ben-Gvir nicht von Marzel unterscheiden (gleiche Position, gleicher Anteil), die Chance gilt deshalb für alle drei gleich. Schalter KT_AUS=ausschluss_7a.

## 161 Rat nach Flügel, nationaler Flügel der Ultraorthodoxen (von Pascal entschieden, Folgeauftrag zu v19, C 1, Anteil und Lage S)

Abschnitt Milieus, Flügel, Ultraorthodoxe. Neuer Text. Die Ultraorthodoxen haben zwei Flügel. Die Hauptströmung (95 %, S) liegt bei Sicherheit und Nation in den unteren drei Vierteln der Spanne, der nationale Rand (5 %, S) im oberen Viertel, Richtung Sicherheit und Nation. Der nationale Rand wächst mit der Stimmung zur Sicherheit über das Verschieben der Flügel.

Abschnitt Vom Wähler zur Partei, Rat. Suchen „prinzipientreue und kompromisslose Ultraorthodoxe wählen nur Parteien mit Rat“. Ersetzen „die Hauptströmung der Ultraorthodoxen wählt mit allen drei Anteilen nur Parteien mit Rat, der nationale Rand folgt dem Rat nicht. Ob ein Wähler einem Rat folgt, hängt am Flügel, die Anteile regeln nur Schmerzgrenze, Gewicht des Kandidaten und Abbau des Grolls“. Dasselbe gilt für den Wechsel zwischen Räten nur über die Bindung und für die gemeinsame Liste. Im nationalen Rand ist die Bindung an Parteien mit Rat halb so stark (S).

Warum. Entscheidung aus dem Folgeauftrag zu v19, Vorbild der Anteil für Religiösen Zionismus und Otzma unter den Haredim, 2021 4 % und 2022 7 %. Gemessen. Die Startwahl bleibt genau (36 Läufe, alle Listen im Mittel auf 0,15 Punkte). Der nationale Rand wächst bis 2025 von 5 auf 7 bis 10 %. Das Vorbild erreicht der Bau aber nicht, ohne Rat wählen 0,4 bis 0,7 % der Ultraorthodoxen statt 4 bis 7 %. Im nationalen Rand wählen nur die Pragmatischen frei (Likud 37 %, Jüdisches Heim 9 %, Tkuma 6 %, Otzma 4 %), Prinzipientreue und Kompromisslose bleiben bei Shas und UTJ. Zwei Dinge sperren sie. Das Verhältnis zu den Parteien wird je Milieu geführt (Ultraorthodoxe zu Tkuma und Otzma −1 bis −2), und die Schmerzgrenze rechnet mit den Gewichten des Milieus (Wirtschaft 25, Sicherheit 10, Nation 15), an der Wirtschaft scheitern Likud und Otzma. Frage BV im Bericht v22. Schalter KT_AUS=rat_fluegel.

## 162 Gewicht der Ressorts, Amt des Ministerpräsidenten und Wunsch (von Pascal entschieden, BN, Umrechnung S)

Abschnitt Koalition, Erwartung. Suchen „Jeder Partner erwartet seinen Sitzanteil an der Koalition mal das Gesamtgewicht von 20.“ Ersetzen „Jeder Partner erwartet seinen Sitzanteil an der Koalition mal das Gesamtgewicht von 24 (20 für die Ressorts, 4 für das Amt des Ministerpräsidenten). Das Amt zählt beim Kopf der Regierung mit 4 zu dem, was er hält. Der Kopf gibt in der Verhandlung kein Ressort mehr ab, wenn er damit mehr als 1 unter seine Erwartung fiele.“

Abschnitt Wunschressorts. Neuer Satz am Ende. „Im Wunsch zählt auch das Gewicht des Ressorts, je Gewichtspunkt 3 Punkte (S) mal das Gewicht der Ämter beim Typ des Chefs (Karrierist 2, Egoist und Strippenzieher 1,5, Loyalist 1, Überzeugter und Volkstribun 0,5).“

Warum. Vorher bezahlte der Kopf das Amt aus dem Topf der Ressorts, die große Koalition wurde dadurch für die Union zu billig. Im Wunsch gewann ein Ressort mit Gewicht 2 und vielen Gesetzen gegen Verteidigung mit 3. Gemessen am Ergebnis (36 Läufe bis Juli 2018). Startregierung 2015 echte Koalition in 23 Läufen, darin Finanzen 23 mal bei Kulanu, Bildung 23 mal beim Jüdischen Heim, Verteidigung 23 mal beim Likud. Yisrael Beiteinu trat in 2 Läufen über eine Erweiterung ein und bekam beide Male Verteidigung (echt Mai 2016). Der Fall 2021 (Finanzen bei Yisrael Beiteinu) kam in den kurzen Läufen nicht vor. Schalter KT_AUS=kopf_mp, kopf_topf, kopf_grenze, wunsch_gewicht.

## 163 Wer Wahlen zur Knesset ablehnt (von Pascal entschieden, BT)

Abschnitt Startdaten, Personen. Neue Eigenschaft „lehnt Wahlen zur Knesset ab“. Wer sie trägt, tritt keiner Partei bei, lässt sich nicht anwerben und gründet keine Partei. Zum Start trägt sie Raed Salah (Ü).

Warum. Salah wurde in 2 bis 6 Läufen Chef von Ra'am. Er führt den nördlichen Zweig der Islamischen Bewegung, der die Wahlen zur Knesset seit der Spaltung 1996 boykottiert und im November 2015 verboten wurde. Schalter KT_AUS=knesset_nein.

## 164 Ermittlung gegen den Ministerpräsidenten, Abzug bei den Partnern (von Pascal entschieden, BQ, Wert S)

Abschnitt Skandale, Ermittlung. Suchen „die Partner verlieren 10 Zufriedenheit“. Ersetzen „die Partner verlieren 10 Zufriedenheit, bei einer Ermittlung gegen den Ministerpräsidenten 5 (S)“.

Warum. Gegenprobe Februar 2018, die Polizei empfahl die Anklage, Kahlon und Bennett blieben. Gemessen in 36 Läufen bis Juli 2018, 28 davon mit Ermittlung gegen den Ministerpräsidenten. Binnen eines Jahres verlässt ein Partner die Koalition mit Abzug 10 in 3 Läufen, mit 5 in 2, mit 0 in 2. Läufe mit einer Wahl bis Mitte 2018 mit 10 7, mit 5 5, mit 0 5. Der Unterschied liegt im Zufall, alle drei Werte bestehen die Gegenprobe in etwa 9 von 10 Läufen. Gewählt 5, weil er die Regel erhält und nicht schlechter misst als 0. Messgröße KT_ERM_MP.

## 165 Startbindung neu geeicht, Alter der Partei zählt (von Pascal entschieden, BK mit BM, Stärke der Verteilung S)

Abschnitt Parteiidentifikation, Absatz „Von Hand eingetragen wird nichts“. Suchen „Die Hauptpartei jedes Milieus steht dabei fest auf der Obergrenze, die übrigen Werte bleiben höchstens ein Viertel der Obergrenze neben der Wahlgeschichte (bei den Drusen die Hälfte).“ Ersetzen „Die Hauptpartei jedes Milieus steht dabei fest auf der Obergrenze, die übrigen Werte bleiben höchstens ein Viertel der Obergrenze neben der Wahlgeschichte (bei den Drusen die Hälfte). Keine Partei startet über dem Wert, den sie nach der Regel oben seit ihrer Gründung erreichen konnte, 1 minus 0,75 hoch Zahl ihrer Knessetwahlen vor 2015 (Yesh Atid 0,25, Kulanu 0). Geeicht wird am Startbild ohne Ausgangswert, mit dem Bonus für die Wahl des Regierungschefs, der Ausgangswert gleicht erst danach den Rest aus. Auf die Flügel verteilt sich der Wert nach der Nähe, in jeder Zelle steht die Partei mit dem höchsten Wert vor der Altersgrenze auf ihrer Obergrenze.“

Abschnitt Parteiidentifikation, Absatz „Was das Modell für 2015 nicht erklärt“. Suchen „Die Werte 2015 reichen von −0,7 (UTJ) bis +0,9 (Zionistische Union)“. Ersetzen „Die Werte 2015 reichen je Partei von −2,2 (UTJ) bis +1,5 (Arbeitspartei)“.

Warum. Entscheidung BK mit BM. Die alte Eichung ließ den Ausgangswert in jedem Schritt alles ausgleichen, die Bindung musste nichts erklären, und Yesh Atid stand nach einer einzigen Wahl in der Liberalen Mitte auf der vollen Obergrenze. Gemessen am Wahltag 2015 ohne Ausgangswert (4 Läufe). Union 11,2 auf 13,0 % (echt 19,0), Yesh Atid 11,1 auf 8,9 % (echt 9,0), Summe der Abweichungen aller Listen 20,8 auf 16,9 Punkte. Startwahl mit Ausgangswert unverändert genau (alle Listen auf 0,15 Punkte). Nicht erreicht. Mitte-links zusammen bleibt ohne Ausgangswert bei 26,2 % (echt 31,9), der Ausgangswert der Arbeitspartei sinkt nur von 1,64 auf 1,51. Die Bindung allein erklärt die Union nicht. Grenzen. Mit der Hauptpartei des Milieus in jeder Zelle auf der Obergrenze käme die Union auf 15,6 %, dann liegt die Arbeitspartei aber in der Liberalen Mitte vor Yesh Atid und die feste Prüfung der Richtung wird rot. Flacher verteilt als K 7 wird die Prüfung bei den Kahanisten rot (Otzma vorn), deshalb K 8 statt 10. Werkzeug uebergabe/diag/eich_bindung.py, danach uebergabe/diag/eich_wahltag.sh.

## 166 Waffenruhe nach Raketenrunden mittlerer Stärke (von Pascal entschieden, BL, Werte S)

Abschnitt Verteidigung, Tabelle der Optionen nach Stärke des Anlasses. Zeile Zurückhaltung, suchen „+60 | −10 | −60 | −85“, ersetzen „+60 | +55 | −20 | −85“. Zeile begrenzt, suchen „+100 | +40 | −15 | −60“ (im Text darunter „begrenzt +100, +60, +40, −60“), ersetzen „+100 | +100 | +60 | −60“.

Abschnitt Verteidigung, Satz „Geeicht ist das an drei Regierungen des Likud, 2012 begrenzt, 2014 groß und nach dem 7. Oktober Kontrolle.“ Ersetzen „Geeicht ist das an Regierungen des Likud, 2018 und 2019 Waffenruhe nach Raketenrunden (Anlass um 30), 2014 groß und nach dem 7. Oktober Kontrolle. Der Likud hält bis etwa Anlass 34 zurück, wählt bis etwa 49 begrenzt und darüber groß. Der begrenzte Einsatz vom November 2012 liegt darüber. Die Runde selbst zählt 30, dazu kommen 5 je weiterem Zwischenfall ab Stärke 20 in den vier Wochen davor, das waren die Runde vom 22. bis 24. Oktober (80 Raketen an einem Tag) und die Panzerabwehrrakete auf einen Jeep am 10. November mit vier verletzten Soldaten, zusammen Anlass 40.“ (Berichtigt am 7. Dezember 2026, vorher stand hier, 2012 werde nicht mehr getroffen. Quellen israelisches Außenministerium und Terrorism Info Center.)

Warum. Entscheidung BL. Mit den alten Werten beantwortete der Likud jede Runde ab Anlass 20 mit einem begrenzten Einsatz (8 Läufe bis 2023, 21 begrenzte Einsätze gegen die Hamas, keine Waffenruhe), die Hamas erreichte ihre Sollstärke nicht, der Überfall kam in 2 von 8 Läufen. Die meisten Runden liegen bei Anlass 30 bis 39. Der Vorschlag aus Bericht v22 (nur Zurückhaltung bei 30 auf +40) hätte nichts geändert, der Likud (65) liegt dann immer noch näher an begrenzt (60), deshalb vier Werte. Gemessen in denselben 8 Läufen: Likud 11 Waffenruhen, 9 begrenzte Einsätze, 2 große, Überfall in 6 von 8. Yisrael Beiteinu (75) will ab Anlass 31 begrenzt, das Jüdische Heim (80) immer, daraus kommt der Ärger aus 158. Schalter KT_AUS=waffenruhe_mitte.

Verlaufstest. Der Stichtag 2019a ist jetzt die erste Knessetwahl 2019 mit dem gezählten Ergebnis, nicht mehr die Wahlabsicht am 9. April 2019 (Entscheidung im Folgeauftrag zu v22). Ohne Wahl 2019 gilt die Wahlabsicht am Jahresende.

## 167 Sollstärke der Hisbollah, stillhaltende Einheit ohne großen Anschlag (von Pascal entschieden, BS, Wert S)

Abschnitt Verteidigung, Überfall. Suchen „Eine Einheit mit Sollstärke“ (Absatz aus 159). Neuer Satz am Ende. „Auch die Hisbollah hat eine Sollstärke, 70 (S). Eine Einheit mit Sollstärke, die stillhält (Aufbau unter der Sollstärke oder Vorbereitung des Überfalls), beschließt keinen großen Anschlag. Eröffnet die Hisbollah nach einem Überfall der Hamas eine zweite Front, bleibt das wie bisher.“

Warum. Entscheidung BS. Vorbild ist der Plan der Radwan-Einheit zur Eroberung Galiläas, die Tunnel dafür deckte Israel im Dezember 2018 auf (Ynet, INSS, Times of Israel, Websuche vom 7. Dezember 2026). Gegenprobe kein Krieg mit der Hisbollah 2015 bis 2023. Gemessen in 12 Läufen bis 2026. Vorher begann der Likud in 3 Läufen 2017 bis 2019 einen großen Einsatz gegen die Hisbollah, Auslöser war jedes Mal ein großer Anschlag der Hisbollah (Stärke über 50), den es echt nicht gab. Mit Sollstärke 60 kam 2020 in 3 Läufen ein Überfall der Hisbollah, mit 70 und ohne großen Anschlag im Stillhalten in keinem Lauf ein Krieg und kein Überfall. Der Überfall der Hamas kommt im Verlauf v154 in 20 von 36 Läufen, alle bis Ende 2023. Schalter KT_AUS=soll_hisbollah, Messgröße KT_SOLL_H.

## 168 Flügel mit verwandtem Milieu (von Pascal entschieden, BV)

Abschnitt Milieus, Flügel. Neuer Absatz. „Ein Flügel kann ein verwandtes Milieu nennen. Seine Wähler haben dann zu den Parteien das Verhältnis dieses Milieus (Vorauswahl und Abzug bei negativem Verhältnis) und gewichten die Achsen wie dieses. Bindung, Kerninteressen, Kandidat und die Spannen bleiben die des eigenen Milieus. Zum Start nennt nur der nationale Rand der Ultraorthodoxen die Nationalreligiösen.“

Warum. Entscheidung BV. Seit 161 folgt der nationale Rand keinem Rat, wählte aber weiter fast nur Shas und UTJ, weil Tkuma und Otzma für Ultraorthodoxe aus der Vorauswahl fallen (Verhältnis −1). Gemessen in 4 Läufen, Anteil der Ultraorthodoxen, die keine Partei mit Rat wählen: vorher 0,4 bis 0,7 %, jetzt 2015 3,4 bis 4,0 %, 2021 1,2 bis 2,2 % (echt 4 %), 2022 1,3 bis 5,1 % (echt 7 %), fast alles Tkuma und Otzma. Das Vorbild ist damit zur Hälfte erreicht. Die Startwahl bleibt (feste Tests grün). Schalter KT_AUS=fluegel_verwandt.

## 169 Mäßigung vor der Wahl (von Pascal entschieden, BR, Faktor S)

Abschnitt Ereignis Listen, Zeile Ausschluss (aus 160). Neuer Satz. „Mäßigung vor der Wahl ist eine Wahl des Politikers. Wem Stimmen oder Ämter mehr zählen als Inhalte (alle Typen außer dem Überzeugten), der mäßigt vor der Wahl seinen Auftritt, das Risiko des Ausschlusses sinkt auf ein Fünftel (S). Der Überzeugte tut das nicht. Die Position ändert sich dadurch nicht.“

Abschnitt Startdaten, Personen. Baruch Marzel und Benzi Gopstein, suchen „Volkstribun“, ersetzen „Überzeugter“ (Vorschlag, im Bericht v23 als Frage).

Warum. Entscheidung BR, Ben-Gvir bleibt kompromisslos. Geprüft, die Typen trugen den Unterschied nicht, Marzel, Gopstein und Ben-Gvir standen alle als kompromisslose Volkstribune in den Daten, Ben-Ari fehlt. Mit Marzel und Gopstein als Überzeugte liegt das Risiko je Wahl bei 25 % für sie und 5 % für Ben-Gvir. Begründung (S aus belegtem Verhalten): das Höchstgericht schloss am 17. März 2019 Ben-Ari aus und ließ Ben-Gvir zu, am 25. August 2019 schloss es Marzel und Gopstein wegen Hetze zum Rassismus aus und wies den Antrag gegen Ben-Gvir ab (Times of Israel, Jerusalem Post, Israel Hayom). Schalter KT_AUS=maessigung_7a.

## 170 Chance auf das Amt aus der Wahlabsicht ohne Bonus (von Pascal entschieden am 7. Dezember 2026, BX)

Abschnitt Parteiidentifikation, Absatz Wahl des Regierungschefs. Suchen „Die Chance kommt aus dem Schnitt der letzten 3 Umfragen (Entscheidung vom 4. Dezember 2026).“ Ersetzen „Die Chance kommt aus der Wahlabsicht ohne den Bonus, im Schnitt der letzten 3 Messungen (Entscheidung vom 7. Dezember 2026). Die Umfragen, die der Spieler sieht, bleiben unverändert und enthalten im Wahlkampf den Bonus.“

Warum. Die Umfragen im Wahlkampf enthalten das strategische Wählen schon selbst, die Chance daraus schaukelte sich auf. Bei doppelter Stärke des Bonus lag die Union zwischen 19,5 und 24,2 %, die Eichung fand keinen festen Wert. Offen bleibt die Eignung des Spitzenkandidaten. Ein Stoß von 15 Punkten Beliebtheit in den Wochen vor der Startwahl (gute Tat Lapids im Lauf 1, Netanyahus im Lauf 8) verschiebt die Chance um bis zu 0,3 und die Startwahl um 5 bis 8 Sitze, das trifft 2 von 12 Läufen. Schalter KT_AUS=amt_aufrichtig.

## 171 Altlast einer Partei in den Startdaten statt Startbonus (von Pascal entschieden am 7. Dezember 2026, BZ, Werte S)

Abschnitt Parteiidentifikation, Absatz „Was das Modell für 2015 nicht erklärt“. Neuer Satz. „Was vor dem Start geschah und eine Partei bewegte, steht als Altlast in den Startdaten und ist kein Ausgangswert. Sie klingt mit der Zeit ab wie die Wirkung eines Skandals (Halbwertszeit ein Jahr) und halbiert sich nicht zusätzlich mit der Wahl. Zum Start Yisrael Beiteinu (Korruptionsfall vom 24. Dezember 2014, Kirshenbaum und Misezhnikov) und Shas (Abspaltung Yishais mit Yachad am 15. Dezember 2014, Video von Rabbi Ovadia Yosef gegen Deri am 22. Dezember, Rücktritt Deris am 29. Dezember, vom Rat abgelehnt).“

Warum. Entscheidung BZ. Gemessen, ohne Altlast und ohne Bonus Shas 10,4 % und Yisrael Beiteinu 7,7 %, mit beiden Altlasten 5,5 und 5,0 %. Die 7,6 Punkte gehen an Likud (2,7), Kulanu (2,6), Yesh Atid (1,8) und Yachad (0,4), an die Union 0,1. Die Größe der Altlast ist geeicht und nicht aus einer Regel abgeleitet (Shas −0,96, Yisrael Beiteinu −1,14). Über die Beliebtheit des Chefs ließ sie sich nicht abbilden, 30 Punkte Beliebtheit bewegen eine Partei um etwa einen halben Prozentpunkt. Quellen Times of Israel, Reuters, Jerusalem Post. Schalter KT_AUS=startlast.

## 172 Zehut, Zielmilieus und Thema der Partei (von Pascal entschieden, BW, Dauer S)

Abschnitt Parteienlandschaft, Zehut. Zielmilieus, suchen „Nationalreligiöse“, ersetzen „Säkulare Peripherie, Nationalreligiöse“. Neuer Satz im Abschnitt Aktuelle Themen. „Eine Partei kann ein eigenes Thema haben. Im Wahlkampf setzt sie es einmal als aktuelles Thema, für 8 Wochen (S), wenn sie selbst zur Wahl steht. Zum Start hat nur Zehut eines, die Freigabe von Cannabis.“

Warum. Entscheidung BW. Zehut bekam 0,2 bis 0,3 % (echt 2,74 % im April 2019). Die Partei wurde 2019 vor allem von jungen, rechten und überwiegend säkularen Wählern getragen, in den Umfragen 4 bis 8 Sitze, zweitstärkste Partei unter Studenten, ihr Thema war Cannabis (Bloomberg, Jerusalem Post, Wikipedia, Websuche vom 7. Dezember 2026). Wirkung noch nicht gemessen, der erste Verlauf damit ist v157. Schalter KT_AUS=partei_thema.

## 173 Entwurf, Gegenflügel je Milieu (Frage CB, nicht entschieden, hinter Schalter und aus)

Abschnitt Milieus, Flügel. Entwurf eines neuen Absatzes. „Jedes Milieu hat einen kleinen Flügel jenseits der Lagergrenze. Säkulares Zentrum, Falken 22 % (aus der Liberalen Mitte, mit den Gewichten der Säkularen Peripherie). Säkulare Peripherie, Tauben 15 %. Traditionelle, Tauben 15 % (aus dem Nationalen Flügel). Russischsprachige, säkular-liberale Mitte 40 %. Nationalreligiöse, Moderate 7 % (aus der Hauptströmung). (Stand vom späten Abend des 7. Dezember 2026, vorher 15, 12, 10, 35, 10.) Die Lage eines Flügels kann in Punkten der Achse stehen statt als Teil der Spanne, wo er über die Spanne hinausreicht, ist das die ganze Erweiterung.“ Alle Anteile und Lagen S, Lagen in daten/fluegel_gegen.json.

Warum. Auftrag vom 7. Dezember 2026. Mitte-links kann außerhalb des Säkularen Zentrums nur über Bindung gewinnen, das ersetzte der Startbonus. Quellen und erste Messung im Bericht v23, Abschnitt Entwurf Gegenflügel. Nicht übernommen, weil die feste Prüfung der Richtung damit rot wird und Startwahl, Umfragen 2017 und die erste Wahl 2019 noch nicht gemessen sind. Schalter KT_AN=fluegel_gegen.

## 174 Eignung des Spitzenkandidaten, Rampe statt Stufe (von Pascal entschieden am 7. Dezember 2026, Werte S)

Abschnitt Parteiidentifikation, Wahl des Regierungschefs, Eignung (aus 147). Suchen „ihn für fähig hält (Ansehen über 50, 50 ist neutral)“. Ersetzen „ihn für fähig hält. Die Eignung wächst gleichmäßig von Ansehen 40 bis 60 (von 0 auf 0,2), darüber mit Ansehen minus 50 durch 50“.

Warum. Unter 50 zählte die Eignung null. Herzog und Lapid starten bei 45, wer als Einziger im Lager über 50 sprang, bekam die ganze Eignung. Gemessen in 12 Läufen bis zur Startwahl, Wahltag neu geeicht. Die beiden Ausreißer bleiben (Lauf 1 Yesh Atid 18 Sitze, Union 20, Lauf 8 Likud 37), die Union liegt in den übrigen 10 Läufen bei 23 bis 25 Sitzen. Ursache der Ausreißer ist nicht die Eignung. Auch ganz ohne Bonus für das Amt bringt die gute Tat mit plus 15 dem Likud 6 Sitze und Yesh Atid 2, über die Wirkung des Kandidaten selbst. Das Ziel, jeder Lauf auf einen Sitz, ist mit der guten Tat, wie sie ist, nicht erreichbar. Schalter KT_AUS=eignung_rampe.

## 173 Gegenflügel, jetzt entschieden und an (von Pascal entschieden am 8. Dezember 2026, Anteile und Lagen S)

Ersetzt den Entwurf oben. Abschnitt Milieus, Flügel. Neuer Absatz. „Jedes Milieu hat einen kleinen Flügel jenseits der Lagergrenze. Säkulares Zentrum, Falken 22 % (aus der Liberalen Mitte, mit den Gewichten der Säkularen Peripherie). Säkulare Peripherie, Tauben 15 %. Traditionelle, Tauben 15 % (aus dem Nationalen Flügel). Russischsprachige, säkular-liberale Mitte 40 %. Nationalreligiöse, Moderate 7 % (aus der Hauptströmung, an der Prüfung der Richtung geeicht, kein Datenwert). Die Lage eines Flügels kann in Punkten der Achse stehen. Ein Gegenflügel hat keine Hauptpartei, die Bindung dort liegt nicht über der Wahlgeschichte des Milieus plus ein Viertel. Die Bindung der alten Flügel ändert sich nicht.“

Warum. Schritt von der Selbsteinordnung zum Flügel und Messung im Bericht v23. Die feste Prüfung der Richtung hat fünf neue Erwartungen mit Beleg (Falken Likud vorn, Tauben Arbeitspartei vorn, Mitte der Russischsprachigen Yesh Atid vorn, Moderate Likud vorn), alle alten Zellen sind unverändert und grün. Meretz ohne Ausgangswert 3,56 %. Schalter KT_AUS=fluegel_gegen.

## 175 Bindung wächst aus der Wahlabsicht ohne Bonus für das Amt (von Pascal entschieden am 8. Dezember 2026)

Abschnitt Parteiidentifikation, Absatz „Die Bindung ist das Gedächtnis dafür, wie eine Gruppe bisher gewählt hat“. Neuer Satz. „Gezählt wird die Wahlabsicht ohne den Bonus für die Wahl des Regierungschefs. Taktische Stimmen schaffen keine Parteiidentifikation.“

Warum. Nach der Wahl 2015 stieg die Bindung der Arbeitspartei in der Liberalen Mitte von 0,52 auf 0,64 und von 0,21 auf 0,41, Yesh Atid blieb bei 0,25. Die Bindung schrieb fest, was die Union nur über das strategische Wählen bekam. Schalter KT_AUS=bindung_aufrichtig.

## 176 Koordination im Lager (von Pascal entschieden am 8. Dezember 2026, Stärke S)

Abschnitt Parteiidentifikation, Wahl des Regierungschefs. Suchen „Innerhalb eines Lagers ist die Chance Sitze zum Quadrat durch die Summe der Quadrate im Lager“. Ersetzen „Innerhalb eines Lagers ist die Chance Sitze hoch 3 durch die Summe im Lager (S, vorher zum Quadrat). Der Effekt des Herausforderers geht überproportional an die führende Liste des eigenen Lagers, gemessen an der Wahlabsicht ohne Bonus, in beiden Lagern gleich“.

Warum. Zwischen den Wahlen teilte sich der Effekt fast gleich zwischen Yesh Atid und der Union (Juni 2017 Chance 0,51 und 0,42). Startwahl gemessen mit 2, 3 und 4, im Mittel jedes Mal genau, 10 von 12 Läufen eng. Messgröße KT_AMT_KOORD.

## 177 Eine gescheiterte alte Liste entsteht in derselben Verhandlung nicht neu (CG, Entscheidung von Pascal vom 8. Dezember 2026, an)

Abschnitt Verhandlungen zwischen Parteien, Ablauf beim Ereignis Listen, Zeile Angebote. Suchen „sagt es nein, geht es (Ta'al 2019 im Streit um die Plätze, Gabbay mit dem Ende der Zionistischen Union 2019, Ra'am 2021)“. Ersetzen „sagt es nein, geht es (Ta'al 2019 im Streit um die Plätze, Gabbay mit dem Ende der Zionistischen Union 2019, Ra'am 2021). Die alte Liste ist damit für diese Wahl gescheitert und wird in den offenen Runden nicht noch einmal in derselben Zusammensetzung versucht, wie jede abgelehnte neue Liste. Teillisten und Listen mit anderen Partnern bleiben möglich, zur nächsten Wahl ist sie eine neue Liste“.

Warum. Gemessen in v162 (36 Läufe, 143 Ereignisse Listen mit der alten Vereinten Liste). Die alte Liste bricht in 131 Fällen (Ta'al, Hadash oder Balad sagt nein), in 86 davon steht dieselbe Viererliste eine Runde später wieder, jetzt mit Plätzen nach Stärke. Der Bruch aus dem Doc hat so keine Folge, die Vereinte Liste tritt in 32 von 36 Läufen 2019 geschlossen an, der Verdruss über den Zerfall greift nie. Echt fanden die vier 2019 nach dem Auszug von Ta'al bis zum Stichtag nicht mehr zusammen, 2021 (Ra'am) und 2022 (Balad) ebenso. Gegenprobe September 2019, zur nächsten Wahl entsteht die Liste wieder (im Spiel gemessen, Lauf 13). Messung v164 mit Schalter an, erste Wahl 2019 arabische Listen 12 bis 14,5 Sitze statt 13 bis 15 (echt 10), Beteiligung der arabischen Bürger 53 % statt 63,5 % (echt 49,2 %). Der Rest der Lücke ist die Stimmabgabe für andere Parteien (echt gingen im April 2019 28,4 % der Stimmen aus arabischen und drusischen Orten an jüdische Parteien, 2015 16,8 %, Quelle Israel Democracy Institute), im Spiel 4 %. Schalter KT_AUS=alte_liste_einmal stellt den alten Stand her.

## 178 Anklage gegen den Chef des Verhandlers, Abzug 60 statt 30 (CH, Entscheidung von Pascal vom 8. Dezember 2026, Wert S)

Zu Punkt 21. Suchen „zieht jede Partei außerhalb seines Lagers 30 ab, wie bei einem verletzten Kerninteresse“. Ersetzen „zieht jede Partei außerhalb seines Lagers 60 ab (S, vorher 30)“.

Warum. Gemessen v162 mit 30. Der Likud führt 2019 bis 2022 unter Anklage 17 Regierungen, 12 davon mit Parteien der Mitte oder der Linken, 13 von 17 stehen im ersten Versuch. Nachgerechnet in Lauf 8 (November 2019), die Liste Gantz mit Yesh Atid tritt mit Summe plus 30,6 ein, der Abzug von 30 ist kleiner als das, was Ressorts und Beziehungswert bringen. Echt traten Parteien außerhalb des Lagers in einer von vier Regierungsbildungen unter Anklage ein (April und September 2019 niemand, 2020 Gantz und die Arbeitspartei nach der dritten Wahl mit Rotation, 2021 niemand). Gemessen v165 mit 60. Eintritt in 3 von 9 Regierungen, Regierungsbildung ohne Ergebnis 17 mal statt 7 mal, Wahlen 2019 bis 2022 in 5 Läufen 5 oder 6 (vorher in einem Lauf 5), die Prüfung „Wahlen 2019 bis 2022, echt 5“ ist grün. Keine andere Zeile wird rot, alle festen Tests grün. Gegenprobe 2020, die Rotation bleibt der Weg in die Regierung (Zweiter plus 20 mal Chance, beim Egoisten dreifach). Messgröße KT_ANKLAGE (30 stellt den alten Stand her).

## 180 Wahltag auf die Mitte der Läufe geeicht, mit 36 Läufen (Werkzeug und Daten, keine Regel im Doc)

Kein Suchen und Ersetzen im Doc. Geändert sind das Werkzeug uebergabe/diag/eich_wahltag.py (Zusatz „mitte“) und die Werte in daten/eich_wahltag_gegen.json.

Warum. Die Abschlussbedingung verlangt, dass an der Startwahl in 30 von 36 Läufen jede Liste auf einen Sitz stimmt. Gemessen über alle 36 Läufe (v165) waren es 25, nicht 30. Die Eichung lief bisher über 12 Läufe und auf das Mittel. Einzelne Ausreißer (gute Tat im Wahlkampf, Union 18 oder Yesh Atid 20 Sitze) verschieben das Mittel, die übrigen Läufe lagen deshalb daneben (Union Mittel 19,33 %, Mitte 19,53 %, echt 18,96 %, Yesh Atid Mitte 8,47 %, echt 8,96 %, die Union holte in 20 von 36 Läufen 25 oder 26 Sitze). Jetzt drei Runden mit 36 Läufen auf die Mitte der Läufe. Ergebnis 29 von 36 Läufen mit jeder Liste auf einen Sitz (vorher 25), Union Mitte 18,95 %, Yesh Atid 8,87 %. Es bleiben 7 Läufe, zwei mit großem Ausschlag (Yesh Atid 20 und Union 18, Likud 37) und fünf mit genau 2 Sitzen daneben. Alle festen Tests grün. Aufruf: je Runde 36 Läufe mit „lauf“, dann „sammeln DATEI mitte“.

## 179 Beim Ereignis Listen zählt die Wählerschaft der Partei, nicht die der Liste (CI, Entscheidung von Pascal vom 8. Dezember 2026, an)

Abschnitt Lager und Unvereinbarkeiten, Satz „Lager, Ärger der Wähler und Grundwert des Beziehungswerts folgen den Milieus, aus denen die Wähler einer Liste heute kommen“. Anfügen „Beim Ereignis Listen und bei Anschluss und Fusion verhandeln Parteien, dort zählt für jede Partei ihre eigene Wählerschaft, auch wenn sie zuletzt auf einer gemeinsamen Liste stand. Bei der Regierungsbildung bleibt es bei der Liste“.

Warum. Gemessen Lauf 4, Juli 2019. Otzma gilt über die Liste mit Yachad als zu 64 % ultraorthodox (23 % nationalreligiös), der Lagerwert zu Tkuma und zum Jüdischen Heim liegt bei −0,01, also kein Lager und kein Auslöser Hürde. Die Liste Yachad mit Otzma scheitert in v165 an der ersten Wahl 2019 in 12 Läufen mit 2,2 bis 3,2 %. Mit eigener Wählerschaft ist Otzma zu 94 % nationalreligiös (Lagerwert zu Tkuma 1,72), Yachad zu 84 % ultraorthodox. Messung v166 mit Schalter, Otzma ohne Sitz 7, 4 und 3 statt 15, 10 und 12 (Grenze 9), Lauf 4, Otzma steht auf der Liste des Jüdischen Heims mit Tkuma wie echt im April 2019. Nebenwirkung, das rechte Lager verschwendet weniger Stimmen, die Regierungsbildung ohne Ergebnis fällt von 17 auf 8 Fälle und kein Lauf hat mehr 5 Wahlen 2019 bis 2022. Schalter KT_AUS=lager_partei stellt den alten Stand her.

## 181 Dieselbe Anschlagswelle zählt beim Groll über die Antwort einmal (CM, Entscheidung von Pascal vom 8. Dezember 2026, an)

Zu 158. Anfügen „Folgt die nächste Entscheidung gegen dasselbe Ziel innerhalb von vier Wochen, ist es dieselbe Welle, und der Partner verliert nicht noch einmal“.

Warum. Gemessen Lauf 4 (v169). Von Oktober 2015 bis April 2016 entscheidet der Likud neunmal Zurückhaltung nach Angriffen aus Judäa und Samaria (Anlass 22 bis 28, unter der Schwelle 34 aus 166). Jede Entscheidung kostet das Jüdische Heim 4 bis 5 Punkte, es fällt von 60 auf 20 und stimmt im April 2016 gegen die jährliche Bestätigung (53 Stimmen), Neuwahl. In v169 geht das Jüdische Heim in 8 von 27 Läufen mit der echten Koalition als Erster, 6 mal zwischen Mai und August 2016, frühe Wahlen in 10 von 32 Läufen mit Block ab 61 (rot). Echt blieb Bennett in der Welle 2015 und 2016, das war die Gegenprobe zu 158. Beim Anlass stapelt sich eine Welle auch nicht (Entscheidung vom 4. Dezember 2026). Mit Schalter bleibt das Jüdische Heim im Lauf 4 bei 60 bis 70. Vorbild November 2018 bleibt, eine einzelne Waffenruhe kostet weiter 5 je Stufe. Schalter KT_AUS=einsatz_groll_welle stellt den alten Stand her.

## 182 Erweiterung, Wert der breiteren Mehrheit und Koalitionsgesetz des Neuen (CN, Entscheidung von Pascal vom 8. Dezember 2026, Werte S)

Zu 94 (Erweiterung bei knapper Mehrheit). Anfügen „Solange die Koalition höchstens 62 Sitze hat, hat die breitere Mehrheit für den Regierungschef einen eigenen Wert, je Sitz des Neuen 5 (so viel, wie ein fehlender Sitz eine Minderheit kostet), höchstens für 6 Sitze (S). Der Wert zählt nur in seiner Summe bei der Erweiterung.“

Abschnitt Nachverhandlung, Satz zum Angebot. Suchen „Angebot sind Ressorts und ein neues Koalitionsgesetz“. Ersetzen „Angebot sind Ressorts und ein neues Koalitionsgesetz. Der Neue bekommt seine höchste Priorität, die kein alter Partner ablehnen muss. Die alten Partner rechnen ihre Summe mit diesem Gesetz, fällt einer unter −15 oder trifft es sein Kerninteresse, scheidet es aus und die nächste Priorität ist dran, zuletzt kein Gesetz“. Gilt für Nachverhandlung und Erweiterung, weil die Erweiterung das Verfahren der Nachverhandlung nutzt.

Warum. Gemessen v171 (36 Läufe), keine Erweiterung um Yisrael Beiteinu vor der ersten Wahl. Nachgerechnet in Lauf 0 und 5, die Summe des Likud liegt bei −15 bis −27 (Preis des Verteidigungsressorts), Yisrael Beiteinu bei +50 bis +62. Als Gesetz stand der Wehrdienst für Ultraorthodoxe im Angebot, den Shas und UTJ ablehnen müssen (−999), die alten Partner rechneten bisher ohne das Gesetz. Vorbild Mai 2016, Netanyahu gab Lieberman die Verteidigung für 5 Sitze mehr. Schalter KT_AUS=erw_wert und KT_AUS=erw_gesetz, Messgröße KT_ERW_SITZE.

Gemessen v173 (36 Läufe, nur diese Änderung). Yisrael Beiteinu tritt in 28 Läufen ein, immer beim ersten Versuch im September oder Oktober 2015 (echt Mai 2016), mit Verteidigung und dem Gesetz Konversion. Gegenproben. Der Austritt im November 2018 kommt nicht, in 18 Läufen bleibt Yisrael Beiteinu bis zur Wahl, in 9 wirft der Likud die Partei hinaus (2016 bis 2019, Unzufriedenheit Stufe 3), in 1 geht sie selbst. Die vorgezogene Wahl 2019 kommt nicht, die erste Wahl nach 2015 liegt in denselben 31 Läufen wie vorher am regulären Termin im November 2019. Grund in Frage CO.

## 183 Neuheitsbonus für neue Parteien mit bekannter Spitze (neuer Mechanismus, Entscheidung von Pascal vom 8. Dezember 2026, Werte S)

Abschnitt Ausgangswert, Regeln für neue Parteien. Neuer Absatz. „Eine neue Partei mit bekannter Spitze startet mit einem Ausgangswert, dem Neuheitsbonus. Er ist 1,0 mal (Bekanntheit der Spitze minus 40) durch 40, höchstens 1,0 und mindestens 0 (S), mal (Ansehen minus 30) durch 30, höchstens 1 und mindestens 0 (CQ, Entscheidung von Pascal vom 8. Dezember 2026, 11:01 Uhr). Er klingt mit einer eigenen Halbwertszeit ab, drei Monate (CP, als Messung entschieden, bei deutlichem Abfall von Gantz bis zur Wahl sechs Monate, vorher ein Jahr wie jeder Ausgangswert). Er gilt für jede Gründung im Spiel (Abspaltung, Gründung durch einen Parteilosen, Gründung in einer Lücke) und für die Probeumfrage davor.“

Warum. Gemessen (uebergabe/diag/neue_partei_nutzen.py), eine neue Partei um eine bekannte Person trägt im Modell 3,6 %, mit Bekanntheit 99 und Ansehen 90 höchstens 6,5 %. Echt, mit Quelle in uebergabe/quellen_antworten_8_dezember.md. Gantz 12 bis 15 Sitze vor und 19 bis 24 nach der ersten Rede (Januar 2019), Neue Hoffnung 15 bis 21 im Dezember 2020 und 6 an der Wahl im März 2021, Yesh Atid 19 Sitze 2013 und 11 Sitze 2015, Kulanu 10 Sitze 2015 und 4 Sitze 2019. Parteien, die es zum Start schon gibt (Kulanu, Yesh Atid, Zehut), bekommen keinen Bonus, ihr Ausgangswert ist an der Startwahl geeicht. Schalter KT_AUS=neuheit, Messgröße KT_NEU_BONUS.

## 184 Themenpartei, Wähler wegen des Themas (CL, neuer Mechanismus, Entscheidung von Pascal vom 8. Dezember 2026, Wert S)

Zu 172 (Thema der Partei). Suchen „Im Wahlkampf setzt sie es einmal als aktuelles Thema, für 8 Wochen (S), wenn sie selbst zur Wahl steht“. Ersetzen „In den letzten 8 Wochen vor der Wahl (S) setzt sie es als aktuelles Thema, wenn sie selbst zur Wahl steht, und setzt es wieder, wenn ein anderes Thema es verdrängt. Solange das Thema aktuell ist, wählt ein Teil jeder Gruppe, deren Milieu die Haltung der Partei zum Thema teilt und für das die Partei in Frage kommt (Verhältnis der Pragmatischen mindestens 0), die Partei wegen des Themas, ohne Rücksicht auf ihre Lage auf den Achsen, wie die Ausnahmewähler. Der Teil ist 20 % bei den Pragmatischen, die Hälfte bei den Prinzipientreuen, ein Viertel bei den Kompromisslosen (S, geeicht an Zehut 2019). Außerhalb des Wahlkampfs und ohne aktuelles Thema gibt es diese Wähler nicht.“

Warum. Gemessen (uebergabe/diag/zehut_gruppen.py, Lauf 0). Zehut liegt mit eigenem Thema bei 0,30 %. Das Thema gibt jeder Partei mit derselben Haltung denselben Bonus (bei Cannabis fast alle Parteien links der Religiösen), und Zehut fällt mit Wirtschaft +95 und Sicherheit +90 an fast allen Stützstellen aus der Vorauswahl. Vorbilder mit Quelle. Gil 2006 mit 5,9 % und 7 Sitzen, von keiner Umfrage gesehen, 1996 und 2009 ohne Welle 0,5 %. Ale Yarok 1,0 bis 1,3 % (1999 bis 2006). Gegenprobe Zehut April 2019, echt 2,74 % und unter der Hürde, gemessen in Lauf 0 2,81 % und in Lauf 1 1,69 % (dort teilt nur ein Milieu die Haltung). Das Thema überbrückt die Lage, nicht das Verhältnis der Milieus. Ohne die Grenze beim Verhältnis holte Zehut 4,8 % bei den arabischen Bürgern, mit ihr zählen bei Cannabis die Säkulare Peripherie und die Russischsprachigen, die Stimmen kommen also vor allem aus dem rechten Lager. Abweichungen. 1. Das Thema lief vorher vier Wochen vor der Wahl aus (8 Wochen ab Beginn des Wahlkampfs) oder wurde von anderen Themen verdrängt, am Wahltag blieb dann nichts (0,39 %). Deshalb die letzten 8 Wochen und das Wiedersetzen, das ändert das Wort „einmal“ aus 172. 2. Ale Yarok läge mit demselben Teil bei etwa 2,4 %, also doppelt so hoch wie echt, die Partei hatte ihr Thema aber nie in den Nachrichten. Eine Rentnerpartei wie Gil, deren Thema fast alle Milieus teilen, läge über den echten 5,9 %. Schalter KT_AUS=thema_waehler, Messgröße KT_THEMA_ANTEIL.


## 185 Der Regierungschef setzt eine weichere Antwort gegen den Verteidigungsminister durch (CO a, Entscheidung von Pascal vom 8. Dezember 2026)

Abschnitt Militäreinsatz, Entscheidung über die Antwort. Suchen „braucht aber die Zustimmung des Verteidigungsministers (Veto)“. Ersetzen „braucht für eine härtere Antwort die Zustimmung des Verteidigungsministers (Veto). Eine weichere Antwort setzt er auch gegen den Minister durch, dessen Partei verliert dann Zufriedenheit nach der Regel zum Groll über die Antwort (158)“.

Warum. Mit dem Veto in beide Richtungen wurde ein Verteidigungsminister nie überstimmt, der Fall, den 158 als Vorbild nennt (Lieberman, November 2018), konnte nicht vorkommen. Quelle in uebergabe/quellen_antworten_8_dezember.md, das Sicherheitskabinett beschloss am 13. November 2018 die Waffenruhe gegen Lieberman und Bennett, Lieberman trat am 14. November zurück, Bennett blieb. Schalter KT_AUS=mp_weicher. Der Abzug für den überstimmten Minister steht in 190.

## 186 Neuwahl für eine breitere Mehrheit (CO b, Entscheidung von Pascal vom 8. Dezember 2026, Ausnahme zur Entscheidung vom 4. Dezember, Werte S)

Abschnitt Neuwahlanreiz, Satz zum Ministerpräsidenten (Befund 119, „will Neuwahlen nur, wenn er keine Mehrheit mehr hat“). Anfügen „Ausnahme. Hat seine Koalition höchstens 62 Sitze, ist die Erweiterung gescheitert und liegt sein Lager in den Umfragen über den Sitzen der Koalition, zählt für ihn die breitere Mehrheit nach der Wahl, 5 je Sitz, höchstens für 6 Sitze (derselbe Wert wie bei der Erweiterung, 182). Dieser Wert gilt für die nächste Wahlperiode und schrumpft nicht mit der Restzeit, der Verlust schon. Liegt sein Anreiz damit über 10, löst er die Knesset auf“.

Warum. Echt löste die Koalition am 24. Dezember 2018 mit 61 Sitzen einvernehmlich auf, elf Monate vor dem Termin (Quelle wie oben). Im Spiel wählten 31 von 36 Läufen regulär im November 2019, fünf Wahlen 2019 bis 2022 waren so nicht erreichbar. Gegenprobe erstes Jahr mit 61 Sitzen, der Verlust (gemessen 68 bis 89 vor der Restzeit) überwiegt, keine Auflösung. Schalter KT_AUS=neuwahl_breiter.

## 187 Startdaten, Bindung von Hatnua nach ihrem Alter (Entscheidung von Pascal vom 8. Dezember 2026)

Zur Entscheidung vom 4. Dezember (Partner einer Liste von 2015 bekommen in gemeinsamen Zielmilieus die Bindung des stärksten Partners). Anfügen „Ein Partner, der 2015 erst eine Wahl alt war, hat höchstens die Bindung einer Partei dieses Alters, ein Viertel je Wahl. Hatnua (gegründet Ende 2012, eine Wahl 2013) höchstens 0,25“.

Warum. Hatnua stand im Säkularen Zentrum über die Liste auf 0,50 wie die Arbeitspartei und hielt dort 2019 noch 0,38 und 10,8 % der Pragmatischen. Jetzt im Mittel der Zellen 0,17. Die Startwahl bleibt genau (Union 24 Sitze), der Ausgangswert gleicht aus und klingt danach ab. Schalter KT_AUS=partner_alter.

## 188 Arabische Stimmen für jüdische Parteien, Gegenflügel und Abzug nach dem Zerfall (CJ, Entscheidung von Pascal vom 8. Dezember 2026, Werte S)

Teil a, Abschnitt Milieus, Flügel (zu 173). Anfügen „Arabische Bürger, Integrationsorientierte 30 % (Nation −60 bis 0, Sicherheit −90 bis −40, Religion −70 bis +10, sonst die Spanne des Milieus). Verhältnisse und Gewichte wie das Milieu, über die Lagergrenze wählen also nur die Pragmatischen“.

Teil b, Abschnitt Verdruss, Zerfall einer gemeinsamen Liste. Anfügen „Der Zerfall senkt auch den Nutzen jeder Partei der alten Liste bei ihren bisherigen Wählern, 4,0 mal Anteil der alten Liste im Milieu (S), pragmatisch voll, prinzipientreu halb, kompromisslos ein Viertel. Der Abzug klingt ab wie der Verdruss und entfällt für Parteien, die sich neu zu einer gemeinsamen Liste zusammentun“.

Warum. Erst getrennt, Rechnung und Quellen in uebergabe/quellen_antworten_8_dezember.md. Arabische Bürger ohne drusische Orte gaben jüdischen Parteien 2015 9,4 %, im April 2019 20,5 %, im September 2019 11,2 %, im März 2020 6,2 %. Gemessen (uebergabe/diag/arabisch_juedisch.py). Am Start liegt das Spiel schon ohne Flügel bei 10,7 % (Hatnua 3,0, Arbeitspartei 2,4, Meretz 1,6), getragen vom Ausgangswert der Union, bis 2019 fällt der Wert auf 3,3 %. Der Abzug allein wirkt kaum (mit 6,0 nur 6,0 %), weil jüdische Parteien für die meisten arabischen Wähler nach ihrer Lage nicht wählbar sind. Mit dem Flügel bleibt der Start bei 10,9 % (Meretz 3,2), nach einem Zerfall steigt der Wert mit Abzug 4,0 auf 9,9 %, davon Meretz 7,0 % (echt arabische Bürger allein etwa 7,8 %). Abweichungen. 1. Der Flügel ist nicht aus dem Wert 2015 bemessen, denn den trifft das Spiel schon. Seine Größe ist an Meretz im April 2019 gemessen, mit 50 % wandert Balad zu Ta'al (Balad 8 statt 37 % der Pragmatischen). 2. Die echten 20,5 % erreicht das Spiel nicht, es fehlen die Stimmen für Blau-Weiß (echt etwa 4,4 %) und für rechte und religiöse Parteien (etwa 8 %). Schalter KT_AUS=zerfall_nutzen, der Flügel über KT_AUS=fluegel_gegen (alle Gegenflügel), Messgröße KT_ZERFALL_NUTZEN.

## 189 Erweiterung fragt keine Partei, die dieser Regierung schon angehört hat (CU, Entscheidung von Pascal vom 8. Dezember 2026)

Zu 94 und 182 (Erweiterung). Anfügen „Eine Partei, die dieser Regierung angehört hat und gegangen ist oder hinausgeworfen wurde, wird bei der Erweiterung bis zur nächsten Wahl nicht wieder gefragt. Für die Nachverhandlung einer Regierung ohne Mehrheit gilt das nicht“.

Warum. Gemessen v178, Lauf 0. Der Likud wirft Yisrael Beiteinu am 24. Dezember 2018 hinaus (Stufe 3) und nimmt die Partei am 31. Dezember über die Erweiterung wieder auf, am 25. Februar 2019 fliegt sie wieder, am 1. Juli 2019 kommt sie wieder. Lauf 10, Austritt am 29. April 2019, Wiedereintritt am 6. Mai. Die Koalition fällt so nie auf 61 Sitze, die Regel zur Neuwahl für eine breitere Mehrheit (186) greift nicht. Echt kam Lieberman nach dem 14. November 2018 nicht zurück. Schalter KT_AUS=erw_sperre.

Dazu in 186. Ist die Neuwahl schon beschlossen, löst der Ministerpräsident nicht noch einmal auf (die Meldung kam in den zwei Wochen bis zum Ereignis Listen jede Woche).

## 190 Überstimmter Minister im eigenen Ressort (CR, Entscheidung von Pascal vom 8. Dezember 2026)

Abschnitt Militäreinsatz, Entscheidung über die Antwort, hinter dem Satz aus 185. Anfügen „Wird ein Minister in seinem eigenen Ressort gegen sein Veto überstimmt, zählt das für seine Partei wie eine gebrochene Zusage, Zufriedenheit minus 30, zusätzlich zum Groll über die Antwort (158)“.

Warum. Mit 158 allein (5 je Stufe) fiel Yisrael Beiteinu von 60 auf 50 und blieb in der Regierung. Mit minus 30 fällt sie unter die Schwelle, in Lauf 0 Rauswurf am 24. Dezember 2018, Auflösung am 31. Dezember, Wahl am 6. Mai 2019. Vorbild Lieberman, Rücktritt am 14. November 2018 nach der Waffenruhe vom 13. November. Gegenprobe Bennett, der ebenfalls dagegen war, aber nicht Verteidigungsminister, er blieb. Schalter KT_AUS=minister_ueberstimmt.

## 191 Ankündigung der Anklage (CV, Entscheidung von Pascal vom 8. Dezember 2026, Dauer S)

Abschnitt Skandale (Schritt 9d), Tabelle der Stufen. Suchen „zur Hälfte eingestellt, Beliebtheit +5, zur Hälfte Anklage“. Ersetzen „zur Hälfte eingestellt, Beliebtheit +5, zur Hälfte Ankündigung der Anklage“. Neue Zeile vor der Zeile Anklage „Ankündigung der Anklage (Anhörung) | | der Beschuldigte hat das Recht auf eine Anhörung, die Anklage folgt nach 6 bis 12 Monaten (S). Der Abzug von 60 für Parteien außerhalb des Lagers (178) gilt ab hier. Die Folgen der Anklage (Deri-Regel, Beliebtheit, Partner) kommen erst mit der Anklage“.

Warum. Echt kündigte der Generalstaatsanwalt die Anklage gegen Netanyahu am 28. Februar 2019 an, vorbehaltlich einer Anhörung, die endgültige Anklage folgte am 21. November 2019, knapp 9 Monate später. Die Wahlen vom April und September 2019 lagen in dieser Zeit, Blau-Weiß trat keiner Regierung Netanyahu bei. Gemessen vorher (v181). An der ersten Wahl 2019 stand Netanyahu in 15 Läufen unter Anklage, in 8 lief die Ermittlung, in 13 nichts, die Mitte trat in 17 von 24 Läufen sofort ein. Die Wahrscheinlichkeiten bleiben (die Hälfte der Ermittlungen wird eingestellt), die Zeit bis zum Urteil wird um die Ankündigung länger. Gegenproben keine Regierung mit der Mitte nach den ersten Wahlen 2019, Eintritt im Mai 2020 unter Anklage. Quellen in uebergabe/quellen_antworten_8_dezember.md. Schalter KT_AUS=ankuendigung.

## 192 Gründen mit den erwarteten Sitzen am Wahltag (CS, Entscheidung von Pascal vom 8. Dezember 2026, Werte S)

Abschnitt Gründung durch Parteilose, Abwägung, und Abschnitt Abspaltung (149). Anfügen „Die Probeumfrage rechnet mit dem Neuheitsbonus, der am Wahltag noch übrig ist, wenn heute gegründet wird (Halbwertszeit drei Monate, 183). Wer einen Neuheitsbonus hätte und rechnet (jeder Typ außer dem Überzeugten), gründet oder geht deshalb erst in den letzten 2 Wochen (S) vor dem Ereignis Listen, bei einer vorgezogenen Wahl also gleich nach dem Beschluss. Wer aus Kränkung geht (Weg über den Groll), wartet nicht“.

Warum. Mit einer Chance von 100 % gründete Gantz in 17 von 25 Fällen in der ersten Woche des Fensters, ein Jahr vor der Wahl, und hatte am Wahltag vom Bonus nichts mehr. Vorbilder Gantz (Anmeldung der Partei am 27. Dezember 2018), Bennett und Shaked (29. Dezember 2018), drei und fünf Tage nach der Auflösung vom 24. Dezember, und Sa'ar (8. Dezember 2020, zwei Wochen vor der Auflösung vom 22. Dezember). Gegenprobe Lapid, im Spiel ein Überzeugter, gründete Ende April 2012, neun Monate vor der Wahl vom 22. Januar 2013. Die 2 Wochen sind frei gesetzt, ein früherer Tag kostet dann höchstens 10 % des Bonus. Schalter KT_AUS=gruend_wahltag.

## 193 Dauer von der Anklage bis zum Urteil (CW, Entscheidung von Pascal vom 8. Dezember 2026, 16:07 Uhr, an echten Fällen geeicht, Werte S)

Abschnitt Skandale (Schritt 9d), Tabelle der Stufen, Zeile Urteil. Suchen „2 bis 4 Jahre nach der Anklage“. Ersetzen „1 bis 10 Jahre nach der Anklage, kurze Verfahren häufiger (gleich verteilt im Logarithmus, die Hälfte unter 3,2 Jahren)“.

Warum. Aufgeschlüsselt (v183, 36 Läufe, uebergabe/diag/cs_cv_auswertung.py). Netanyahu endete als Chef des Likud in 15 Läufen durch eine Verurteilung, meist 2020 bis 2024, in 6 durch Tod, in 6 durch Sturz, in 9 blieb er bis 2026. Echt gibt es sieben Jahre nach der Anklage kein Urteil. Echte Fälle von der Anklage bis zum Urteil der ersten Instanz. Lieberman etwa 1 Jahr (Ende 2012 bis November 2013), Katsav knapp 2 Jahre (2009 bis 30. Dezember 2010, das Jahr der Anklage aus dem Gedächtnis), Olmert 2 Jahre 3 Monate (Holyland, 5. Januar 2012 bis 31. März 2014) und knapp 3 Jahre (2009 bis 10. Juli 2012), Deri etwa 6 Jahre (1993 bis 1999), Netanyahu über 7 Jahre (21. November 2019, am 25. November 2026 noch kein Urteil). Mit 2 bis 4 Jahren lagen nur zwei der sechs Fälle in der Spanne. Mit der neuen Verteilung liegen 25 % unter 1,8 Jahren, 48 % unter 3, 22 % über 6, 16 % über 7. Gemessen danach (v184). Verurteilung in 6 Läufen, Netanyahu bleibt in 18 bis 2026, die Werte außerhalb des Bands fallen von 10 auf 6 (Likud 2019 und 2022 wieder im Band). Dafür wird er öfter gestürzt, 11 statt 8 Läufe (rot, Grenze 9), weil er länger im Spiel ist. Quellen in uebergabe/quellen_antworten_8_dezember.md. Schalter KT_AUS=urteil_dauer.

## Berichtigung ohne Nummer, Zuordnung der Wählermischung zwischen zwei Spielen (8. Dezember 2026)

Keine Änderung am Doc. Die Zuordnung Partei zu Wählermischung beim Ereignis Listen blieb über das Spielende hinaus stehen, die Mischungen selbst werden für jedes neue Spiel zurückgesetzt. Im zweiten Spiel eines Prozesses stürzte das Ereignis Listen ab, sobald eine neue Partei gleichen Namens vor ihrer ersten Wahl verhandelte (tests/test_groll_quelle.py, Partei Barak, sichtbar geworden, seit neue Parteien erst kurz vor dem Ereignis Listen entstehen). Der Verlaufstest war nicht betroffen (ein Spiel je Prozess).

## 194 In der Abstimmung der eigenen Partei zählt der ganze Stoß aus einem Verfahren nicht (Berichtigung zu 133, 8. Dezember 2026)

Keine Änderung am Text von 133 („Stöße aus Ermittlung, Anklage, Einstellung und Freispruch und die Abnutzung im Amt zählen in dieser Abstimmung nicht“). Der Code zog nur das Viertel des Stoßes ab, das in den Ruhewert geht. Die übrigen drei Viertel zählten weiter, bis sie abgeklungen waren, nach einer Anklage 7,5 Punkte Beliebtheit. Jetzt wird der ganze Stoß verbucht und klingt mit der Rückkehr zum Ruhewert ab.

Warum. Gemessen (uebergabe/diag/netanyahu_beliebtheit.py, Lauf 4). Anklage am 25. April 2022, Beliebtheit 45 auf 35, Sturz am 27. Juni 2022. Von den 11 Stürzen in v184 fallen 8 in die Zeit unter Ankündigung oder Anklage. Vorbild wie in 133, Vorwahl des Likud am 26. Dezember 2019, einen Monat nach der Anklage, Netanyahu 72,5 %. Schalter KT_AUS=partei_recht_stoss.

## Nachtrag zu 183, Halbwertszeit des Neuheitsbonus sechs Monate (Vorgabe von Pascal zu CP vom 8. Dezember 2026, 11:01 Uhr)

In 183 Suchen „Halbwertszeit drei Monate“. Ersetzen „Halbwertszeit sechs Monate“.

Warum. Pascals Vorgabe war, fällt Gantz bis zur Wahl deutlich ab, sechs Monate. Gemessen v184 mit drei Monaten (20 Läufe mit Partei Gantz). Beim Ereignis Listen 9 bis 16 % der Stimmen, roh 13 bis 23 Sitze (Mitte 18), an der Wahl allein 6 bis 19 Sitze (Mitte 11). Yesh Atid erholt sich in derselben Zeit, die Sammlung hinter dem Herausforderer teilt sich auf Gantz, Yesh Atid und die Arbeitspartei. Seit 192 liegen zwischen Gründung und Wahl 17 bis 18 Wochen, vom Bonus bleiben mit drei Monaten 38 %, mit sechs Monaten 62 %. Offen bleibt die Gegenprobe Neue Hoffnung (15 bis 21 Sitze im Dezember 2020, 6 an der Wahl im März 2021), die mit sechs Monaten nicht aus dem Verfall allein kommt. Messgröße KT_NEU_HALB.

## 195 Die Parteien schätzen die Wahl mit der Koordination im Lager (CX, Entscheidung von Pascal vom 8. Dezember 2026, 16:07 Uhr)

Zu 25, Abschnitt Summe eines Bündnisses, Zeile Sitze. Suchen „Jede Liste über der Hürde bekommt 1,18 mal ihre Chance auf das Amt (Stimmen zum Quadrat durch die Summe der Quadrate) mal die Knappheit“. Ersetzen „Jede Liste über der Hürde bekommt 1,18 mal ihre Chance auf das Amt (Stimmen hoch 3 durch die Summe im eigenen Lager, wie bei den Wählern nach 176) mal die Knappheit zwischen den beiden Lagern“.

Warum. 25 lässt die Parteien mit der Regel der Wähler schätzen, 176 hat die Regel der Wähler geändert, die Schätzung der Parteien blieb bei der alten. Gemessen. Vom Ereignis Listen bis zur Wahl verliert Yesh Atid allein neben Gantz im Mittel 3,3 Sitze (v186, 10 Läufe), die alte Schätzung traute Yesh Atid allein mehr Sitze zu als am Ereignis Listen (Lauf 5, 17 statt roh 15,5). In Lauf 17 steigt Lapids Summe für die Liste von minus 13,2 auf minus 9,5, mit den Zugeständnissen entsteht die Liste. Über 36 Läufe (v187 gegen v186) entsteht die Liste in 9 statt 7 Läufen, mit 14 bis 35 Sitzen (Mitte 27). Die Gegenprobe (Liste mit Gantz an der Spitze, etwa 35 Sitze) ist damit noch nicht erfüllt. Die Startwahl bleibt gleich. Schalter KT_AUS=schaetzung_lager.

## 196 Stärke der Beweise einer Altlast (CY, Entscheidung von Pascal vom 8. Dezember 2026, 16:07 Uhr, Werte S)

Zu 157, Abschnitt Skandale, Zeile Altlast. Suchen „dann beginnt eine Ermittlung, die nach den normalen Regeln läuft (1 bis 3 Jahre, zur Hälfte Anklage)“. Ersetzen „dann beginnt eine Ermittlung von 1 bis 3 Jahren. Jede Altlast bringt die Stärke ihrer Beweise mit, die Chance auf Einstellung ist 1 minus diese Stärke statt der allgemeinen Hälfte (S). Netanyahu 0,8, Deri 0,5. Danach läuft das Verfahren nach den normalen Regeln“.

Warum. Gemessen v186. An der ersten Wahl 2019 stand Netanyahu in 7 von 27 Läufen unter Ankündigung oder Anklage, in 9 war die Ermittlung eingestellt. Ohne Anklage trat die Mitte in 15 von 20 Läufen in seine Regierung ein. Echt wurden drei frühere Vertraute Kronzeugen (Harow, Filber im Februar 2018, Hefetz 2018), die Polizei empfahl die Anklage in allen drei Fällen, alle drei wurden angeklagt. Bei Deri fielen die schweren Vorwürfe weg, es blieb der Vergleich wegen Steuervergehen (Januar 2022), deshalb 0,5 wie bisher. Gegenprobe ohne Altlast Lieberman. Der Generalstaatsanwalt stellte den großen Fall am 13. Dezember 2012 nach zwölf Jahren mangels Beweisen ein und klagte nur im kleinen Fall (Botschafter) an. Für gewöhnliche Ermittlungen bleibt die Hälfte. Gemessen als Variante mit Einstellung zu einem Fünftel für beide Altlasten (v188). Ankündigung oder Anklage an der ersten Wahl 2019 in 15 von 32 Läufen, Regierung ohne Likud in 14 statt 10 Läufen, Werte außerhalb des Bands 8 statt 11 (rechter Block 2022 im Band). Mehr Wahlen 2019 bis 2022 bringt es nicht (höchstens 4), unter Anklage hat rechts in 7 Läufen eine eigene Mehrheit, in 5 führt die Mitte eine Regierung mit dem Likud als Partner. Quellen in uebergabe/quellen_antworten_8_dezember.md. Schalter KT_AUS=altlast_beweise.

## 197 Startdaten, Baraks Haltung zur Sicherheit (CZ, Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr, Wert S)

Startdaten der Politiker, Ehud Barak. Sicherheit von +10 auf −20. Keine Änderung am Text des Docs.

Warum. Gemessen v189. Baraks Partei steht in 10 Läufen irgendwann auf einer Liste mit Yisrael Beiteinu (30 Listen), mit Gantz oder Yesh Atid 13, mit Meretz 9. Ursache (Läufe 9 und 30, uebergabe/diag/liste_teile.py). Mit Sicherheit +10 liegt Barak im Gegenflügel der Russischsprachigen (säkular-liberale Mitte, Sicherheit 0 bis 40) und bekommt sie nach der Regel für Personenparteien als zweites Zielmilieu. Seine neue Partei gilt damit zur Hälfte als russischsprachig, das ergibt mit Yisrael Beiteinu ein gemeinsames Lager (Lagerwert 0,51 bis 0,56), und die Not an der Hürde überspringt das Gespräch (Sicherheit 10 gegen 75, Freiheit −40 gegen 60 werden nicht geprüft). Echt gründete Barak im Juni 2019 die Partei Demokratisches Israel und ging am 25. Juli 2019 mit Meretz und Stav Shaffir zur Demokratischen Union zusammen (Globes, Times of Israel, Jewish Virtual Library), links von Blau-Weiß. −20 liegt zwischen Lapid (+10) und Herzog (−30). Offen. Mit −30 gründete Barak im einen gemessenen Lauf gar nicht mehr, weil ihm ohne das zweite Milieu die Hürde zu hoch ist. Die Wirkung von −20 über 36 Läufe steht im nächsten Stand.

## 198 Lager für den Bonus des Amts nach der politischen Lage (Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr, Schwelle S)

Zu 93, Abschnitt Wahl des Regierungschefs. Suchen „Lager B um die stärkste Liste, die ihr fern steht (Verhältnis der Wählermischungen zur stärksten Liste unter der Hälfte ihres Verhältnisses zu sich selbst, S). Jede andere Liste gehört zu dem der beiden, dem ihre Wähler näher stehen, wenn das Verhältnis dorthin nicht negativ ist“. Ersetzen „Lager B um die stärkste Liste, deren Positionen der stärksten fern stehen (Abstand der Positionen ab 0,2, S). Jede andere Liste gehört zu dem der beiden Führenden, dem ihre Positionen näher stehen. Lager sind politisch, nicht soziologisch. Der Abstand ist derselbe wie in der Verhandlung (je Achse der quadrierte Abstand, gewichtet mit den Achsgewichten beider Parteien), gemessen an der Partei an der Spitze der Liste“. Der Rest bleibt. Listen, deren Wähler zu beiden Führenden ein negatives Verhältnis haben, gehören zu keinem Lager, Klientelparteien auch nicht, und führen kann nur eine Liste, zu der wenigstens eine andere kein negatives Verhältnis hat.

Warum. Seit den Gegenflügeln sind die Wählerschaften gemischter. Gemessen (Lauf 26, Oktober 2019, uebergabe/diag/lager_mix.py). Die Union hat zu 38 % traditionelle Wähler, ihr Verhältnis zur Mischung des Likud ist 0,83, zu der von Gantz 0,68, sie stand im Lager des Likud, die Knappheit fiel auf 0,5 bis 0,75. Zum Start 2015 stand Yesh Atid nach der alten Regel im Lager des Likud (Knappheit 0,57). Abstände der Positionen zum Start. Zum Likud Union 0,61, Yesh Atid 0,31, Kulanu 0,16, Jüdisches Heim 0,03, Yisrael Beiteinu 0,16, Meretz 1,12. Zur Arbeitspartei Yesh Atid 0,13, Kulanu 0,17, Meretz 0,08. Gantz zum Likud 0,24, zur Arbeitspartei 0,14, zu Yesh Atid 0,02. Gegenproben erfüllt. 2015 Union, Yesh Atid und Meretz im Lager B, Kulanu, Jüdisches Heim und Yisrael Beiteinu im Lager A, Knappheit zum Start 0,92. Zwei Grenzfälle. Kulanu liegt 2015 nur knapp näher am Likud (0,16 gegen 0,17), und neben Gantz (0,05) oder Yesh Atid (0,11) als Führendem des anderen Lagers fällt Kulanu ins Lager B, echt stand Kahlon 2019 bei Netanyahu. Die Schwelle 0,2 trennt Gantz (0,24) von Kulanu und Yisrael Beiteinu (0,16) nur knapp. Die Startwahl verschiebt sich (Likud 23 statt 30 Sitze ohne neue Eichung), der Wahltag wurde neu geeicht (6 Runden, 28 von 36 Läufen treffen jede Liste auf einen Sitz, vorher 29). Schalter KT_AUS=lager_politisch.

## 199 Rückhalt in der eigenen Partei (DA, Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr, Werte S)

Abschnitt Personal, Zeile „Ausgang einer Herausforderung“, zu 133. Anfügen „In der Abstimmung der eigenen Partei zählt statt der Beliebtheit der Rückhalt in der eigenen Partei, ein eigener Wert. Er startet aus den Startdaten (Netanyahu 80), sonst gleich der Beliebtheit, und bewegt sich mit allem, was die Beliebtheit bewegt (Wahlergebnis gegen die Umfragen, Fehltritte, gute Taten), nicht mit Verfahren und Abnutzung und nicht damit, dass das andere Lager regiert. Gegen einen Chef mit hohem Rückhalt (ab 70, S) zählt die Herkunft eines Herausforderers nicht“.

Warum. Gemessen (6 Läufe, 20 Wahlen des Vorsitzes, uebergabe/diag/vorsitzwahl_teile.py). Netanyahus Wert in der Abstimmung lag bei 53 bis 67, ein Herausforderer mit landesweit 54 bis 59 stand fast gleichauf. Er stürzte mit 95 zu 87 (48 zu 52, die traditionellen Gruppen gingen über die Herkunft an den Herausforderer), 88 zu 85, 81 zu 81 und 74 zu 84. Startwert. Umfragen unter Mitgliedern des Likud Ende November 2019 81, 82 und 89 % für Netanyahu gegen Sa'ar (eine mit 53 zu 40), Vorwahl am 26. Dezember 2019 72,5 zu 27,5 %. Gegenproben Netanyahu Dezember 2019, unangefochten 2021 bis 2022, Herzog 2017 als Amtsinhaber in der ersten Runde ausgeschieden (sein Rückhalt ist seine Beliebtheit, 45). Umsetzung. Der Rückhalt ist die Beliebtheit ohne Verfahren und Abnutzung (133, 194) plus der Abstand aus den Startdaten, er braucht keine eigene Buchführung. Schalter KT_AUS=rueckhalt.

## 200 Die Not an der Hürde lockert die Prüfung der Inhalte, schaltet sie nicht ab (Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr, Fenster S)

Abschnitt Auslöser, Zeile Hürde. Suchen „nur die Not an der Hürde überspringt das Gespräch“. Ersetzen „in der Not an der Hürde gilt für das Gespräch das doppelte Fenster (50 statt 25 je Kernachse, S), abgeschaltet wird die Prüfung nicht. Gemeinsame Listen in Not entstehen nur innerhalb eines Lagers“.

Warum. Barak stand in 10 Läufen auf einer Liste mit Yisrael Beiteinu (197). Vorbilder für Listen in Not innerhalb eines Lagers Yamina und die Demokratische Union 2019. Gegenprobe keine Liste von Barak mit Yisrael Beiteinu. Schalter KT_AUS=not_inhalt.

Umsetzung des Lagers. Dieselbe Einteilung wie in 198, übertragen auf die Parteien beim Ereignis Listen. Führend sind die stärkste Partei und die stärkste, deren Positionen ihr fern stehen (Abstand ab 0,2), jede Partei steht bei dem der beiden, dem ihre Positionen näher sind. Das Lager nach der Wählermischung gilt daneben weiter. Gemessen. Lauf 0, Januar 2018, Barak und Danon (Sicherheit −20 gegen 80) hatten vorher beide den Auslöser Hürde, jetzt keinen, Barak mit Meretz bleibt möglich. Über 36 Läufe (v192) bleiben 14 Listen von Barak mit Yisrael Beiteinu in 5 Läufen, sie entstehen über den Auslöser Nähe. Die Gegenprobe ist damit noch nicht erfüllt, Vorschlag DB (auch die Nähe verlangt dasselbe politische Lager, hinter Schalter, aus, KT_AN=naehe_lager).

## 201 Ermittlung gegen einen Politiker der Koalition, Partner verlieren 5 statt 10 (gemessen, ohne Wirkung, zurückgenommen, keine Änderung am Doc)

Abschnitt Skandale (Schritt 9d), Tabelle der Stufen, Zeile Ermittlung. Suchen „Koalitionszufriedenheit der Partner −10“. Ersetzen „Koalitionszufriedenheit der Partner −5 (S, vorher −10)“. Die Zeile Anklage bleibt bei −10.

Warum. Frühe Wahlen bis Mitte 2018 in 10 von 28 Läufen mit Block ab 61 (v193, rot). In 7 von 13 Läufen beginnt es damit, dass der Likud UTJ oder Shas hinauswirft. Gemessen an Lauf 12 (uebergabe/diag/partner_zufriedenheit.py). Nach dem Gesetz Konversion (Januar 2016, minus 15) folgen drei Ermittlungen in sieben Monaten (Bennett, Netanyahu, Elkin), Shas und UTJ fallen von 73 auf 34, im August 2016 fliegt UTJ, im Oktober löst der Likud mit 61 Sitzen auf. Die Zahl der Ermittlungen passt zum Doc (1,2 bis 2,1 im Jahr über 36 Läufe). Echt blieb die Koalition bei den Ermittlungen gegen Deri (ab 2016) und gegen den Koalitionsvorsitzenden Bitan (öffentlich am 3. Dezember 2017, er gab nur den Vorsitz der Koalition ab) zusammen, Quelle Times of Israel, Jerusalem Post. Für den Ministerpräsidenten gilt 5 schon seit 164. Messgröße KT_ERM_PARTNER.

## Vorschlag DE, die Schätzung der Parteien zieht den schon enthaltenen Bonus ab (Entscheidung offen, hinter Schalter, aus, KT_AN=schaetzung_altbonus)

Zu 25 und 195. Vorschlag, anfügen „Die Stärken beim Ereignis Listen enthalten den halben Bonus für das Amt schon, verteilt nach den Chancen, mit denen die Wähler gerade rechnen (aus den letzten Umfragen). Die Schätzung zieht diesen halben Bonus je Partei ab und rechnet den vollen nach den Chancen dazu, die sich aus den Stärken beim Ereignis Listen ergeben. Sind alte und neue Chancen gleich, ändert sich nichts“.

Warum. Gantz gründet ein bis zwei Wochen vor dem Ereignis Listen (192). Die Wähler rechnen dann noch mit den Umfragen von vorher, in denen Yesh Atid das Lager führt (Chance 0,8, Gantz 0,1). Die Stärke von Yesh Atid enthält diesen alten Bonus, die Schätzung rechnete ihn weiter. Gemessen (Läufe 4 und 20). Yesh Atid allein geschätzt 12 bis 13 Sitze, an der Wahl verliert Yesh Atid neben Gantz im Mittel 3,9 Sitze (v191). Lapids Summe für die Liste minus 7,7 und minus 9,9. Variante v194 gegen v193. Die gemeinsame Liste entsteht am ersten Ereignis Listen in 9 statt 3 von 17 Läufen, an der Wahl in 9 Läufen (8 mit Gantz vorn) statt 4 (2), mit 22 bis 30 Sitzen. Mittepartei über 30 bleibt bei 2 Läufen, Likud und Bänder unverändert.

Nachtrag zu 201 (8. Dezember 2026, 19:25 Uhr). Gemessen v195 gegen v193. Frühe Wahlen bis Mitte 2018 in 12 statt 10 von 28 Läufen, keine Besserung. Der Wert steht wieder auf 10 (Messgröße KT_ERM_PARTNER bleibt). An acht Läufen einzeln nachgemessen (Verlauf der Zufriedenheit des ersten Partners, der geht oder fliegt). Es gibt keine einzelne Ursache. Es summieren sich Ermittlungen (je minus 10), Ärger der eigenen Basis (minus 5 je Stufe und Woche, in Reihen von sechs bis sieben Wochen oder als Sprung von minus 16 bei einem Protest der Ultraorthodoxen), Gesetze (Konversion minus 15) und die Anklage gegen den Ministerpräsidenten (minus 10 bis 12). Ein Partner fällt so in anderthalb Jahren von 75 bis 95 auf unter 35.

## Vorschlag DB, Auslöser Nähe nur im selben politischen Lager (entschieden am 8. Dezember 2026, 19:56 Uhr, aufgegangen in 204)

Abschnitt Auslöser, Zeile Nähe. Vorschlag, anfügen „Beide Parteien stehen politisch im selben Lager (Einteilung wie in 198 und 200)“.

Warum. Die Liste von Barak mit Yisrael Beiteinu entsteht nach 200 noch über die Nähe (v193, 13 Listen in 6 Läufen). Die Nähe verlangt ein Lager nach der Wählermischung (Säkulares Zentrum und Russischsprachige haben Verhältnis 0), Beziehungswert ab 60 (69) und das Gespräch, und das prüft nur Achsen mit Gewicht zusammen ab 5, bei den beiden nur Religion. Gemessen v196 (zusammen mit DE). Keine Liste von Barak mit Yisrael Beiteinu mehr, Barak mit Meretz 15 Listen, mit Gantz oder Yesh Atid 18. Likud und Kulanu auf einer Liste in 7 von 154 Wahlen ab 2016 (vorher 12 von 155, echt eine von fünf).

## Messung zur Stärke der Sammlung (Frage DD, keine Änderung am Doc)

Die feste Prüfung der Richtungen (tests/test_richtung.py) über Stärke und Gewichte abgetastet, Messgrößen KT_AMT_BETA, KT_AMT_PRINZ, KT_AMT_KOMPR. Grün bei 1,0 mit 0,5 und 0,25 (Standard, Meretz ohne Ausgangswert 3,76 %) und bei 1,25 mit 0,25 und 0,1 (4,01 %). Rot bei 1,25 mit 0,5 und 0,25 (Umkehrung bei prinzipientreuen Nationalreligiösen), ab 1,3 mit jedem Gewicht (Kahanisten wählen gemäßigt vor Tkuma), bei 1,5 und 2 mit den Standardgewichten zusätzlich Meretz (3,09 und 2,49 %). Variante v192 mit Stärke 2 und Standardgewichten im Bericht v23.

## 202 Protest wegen der Sicherheitslage nur bei Milieus, die Sicherheit stark gewichten (DG, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, Werte S)

Abschnitt Proteste wegen Kennzahlen (Schritt 9b), Gewichte der Milieus, Kennzahl Sicherheit. Suchen „Sicherheit alle Milieus 0,5“ (im Code KZ_GEWICHT). Ersetzen „Sicherheit nach dem Gewicht der Achse Sicherheit im Milieu, für alle Milieus dieselbe Regel. Kernachse (Gewicht ab 30) 0,5, Nebenachse (ab 20) 0,25, Randachse 0. Das sind Säkulare Peripherie, Traditionelle, Nationalreligiöse und Russischsprachige 0,5, arabische Bürger und Drusen 0,25, Säkulares Zentrum und Ultraorthodoxe 0“.

Warum. Frühe Wahlen bis Mitte 2018 in 10 von 28 Läufen (rot), meist flogen oder gingen UTJ und Shas. Gemessen in 8 Läufen 2015 bis 2018 (uebergabe/diag/proteste_sicherheit.py), 15 Proteste der Ultraorthodoxen wegen der Sicherheitslage, je Protest verlieren ihre Parteien bis zu 16 Punkte Zufriedenheit. Echt galten die Proteste der Ultraorthodoxen 2017 und 2018 dem Wehrdienst, wegen der Sicherheitslage protestierten Anwohner im Süden. Erste Fassung von 20:00 Uhr (nur Ultraorthodoxe 0, gemessen v198, frühe Wahlen 7 von 28) nach der Entscheidung von 20:46 Uhr ersetzt, keine Ausnahme für ein Milieu, sondern die Regel über das Achsgewicht. Geprüft, die übrigen Kennzahlen (Wohnen, Inflation, Arbeitslosigkeit, Armut) stehen schon nur bei Milieus, die Wirtschaft mindestens als Nebenachse gewichten (Nationalreligiöse mit Gewicht 10 kommen dort nicht vor), nur die Sicherheit galt für alle gleich. Dieselbe Tabelle gilt bei der Haftung für das Ressort. Schalter KT_AUS=kz_achse (alle 0,5). Code kern/land.py (KZ_GEWICHT).

## 203 Wer mit einem der beiden Führenden regiert, gehört zu dessen Lager (Zusatz zu 198, Entscheidung von Pascal vom 8. Dezember 2026, 19:56 Uhr)

Zu 198. Anfügen „Eine Partei, die mit genau einem der beiden Führenden regiert, gehört zu dessen Lager, unabhängig von ihren Positionen. Regiert sie mit beiden oder mit keinem, entscheiden die Positionen“.

Warum. Kulanu liegt nach den Positionen fast in der Mitte (Abstand zum Likud 0,16, zur Arbeitspartei 0,17, zu Gantz 0,05) und fiel neben Gantz ins andere Lager, echt stand Kahlon 2019 bei Netanyahu. Gegenproben Kulanu 2019 im Lager Netanyahus (regiert seit 2015 mit dem Likud), die Arbeitspartei 2020 in der Regierung mit Netanyahu und Gantz (regiert mit beiden, es entscheiden die Positionen, Lager von Gantz). Gilt gleich für die Einteilung beim Ereignis Listen (200, 204). Schalter KT_AUS=lager_regierung.

## 204 Beim Ereignis Listen ist das Lager politisch (DB, Entscheidung von Pascal vom 8. Dezember 2026, 19:56 Uhr)

Abschnitt Verhandlungen zwischen Parteien, überall, wo beim Ereignis Listen vom Lager die Rede ist (Auslöser Hürde, Nähe und Platz 1, Zeile Lager der Summe mit plus und minus 10, Empfehlung für den Kandidaten, Schätzung der Wahl). Suchen „im eigenen Lager (Verhältnis der Wählerschaften mindestens 0)“. Ersetzen „im eigenen Lager (politisch wie in 198, dieselben beiden Führenden, Abstand der Positionen, Zusatz 203)“. Anfügen „Parteien, deren Wähler beide Führenden ablehnen, gehören zu keinem Lager, untereinander gilt für sie weiter das Verhältnis der Wählerschaften“.

Warum. Auftrag, alle Stellen aufzulisten, an denen ein Lager aus der Wählermischung bestimmt wird, und dort das politische Lager zu nehmen. Die Liste mit Einteilung steht im Bericht v23 (Stand 20:30 Uhr). Gebaut ist der Teil Ereignis Listen (kern/listenereignis.py, kern/vt/block3.py), die Stellen in der Regierungsbildung und im Kommunalen sind aufgelistet und noch nicht umgestellt. Die Wählermischung bleibt im Beziehungswert, bei den Wählern, die den Partner nicht mögen, und beim Groll der eigenen Gruppen. Gegenprobe keine Liste von Barak mit Yisrael Beiteinu (v196 mit der Vorstufe, 0 Läufe). Schalter KT_AUS=lager_listen.

## 205 Ein Herausforderer tritt nur mit echter Chance an (Entscheidung von Pascal vom 8. Dezember 2026, 19:56 Uhr, Schwelle S)

Abschnitt Personal, Gegen den Chef. Anfügen „Wer den Chef herausfordern will, rechnet die Abstimmung vorher durch, mit denselben Größen wie die Wahl des Vorsitzes. Er tritt nur an, wenn er mindestens 40 % der Mitglieder erwartet (S). Gilt in allen Parteien mit einer Wahl des Vorsitzes, nicht in Personenparteien und Parteien mit Rat, dort gibt es keine Abstimmung“.

Warum. Gemessen v191. Netanyahu wurde in 36 Läufen 148 mal herausgefordert und hielt 147 mal, 26 Herausforderungen fielen in die Jahre 2021 und 2022 (echt keine). Gegenproben Netanyahu 2021 bis 2022 ohne Herausforderung, Herzog 2017 herausgefordert und abgewählt. Schalter KT_AUS=herausf_chance.


## 206 Wer die beiden Lager führt (DH, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, Schwelle S)

Zu 198. Suchen „Das zweite Lager führt die stärkste Liste, deren Positionen der stärksten fern stehen (Abstand ab 0,2)“. Ersetzen „Ein Lager führt die Partei des amtierenden Ministerpräsidenten, das andere die stärkste Partei außerhalb seiner Koalition. Nur wo das nicht entscheidet (kein amtierender Ministerpräsident im Feld oder keine Partei außerhalb der Koalition), führt die stärkste Partei das eine Lager und die stärkste, deren Positionen ihr fern stehen (Abstand ab 0,1, S), das andere. Klientelparteien führen kein Lager“. Gilt bei den Wählern (Bonus des Amts), beim Ereignis Listen und in der Regierungsbildung.

Warum. Gemessen v198 (Läufe 0, 27, 35, uebergabe/diag/pol_abstaende.py). Lag Gantz beim Ereignis Listen vorn, stand der Likud bei Abstand 0,16 bis 0,19 (seine Haltung zur Religion wandert bis 2019 von 20 auf 0) und galt nicht als fern, das zweite Lager führte dann das Jüdische Heim oder die Partei Bennett. Nach den Positionen ist Gantz dem Likud so nah wie Kulanu (0,16), was die beiden trennt, ist, dass Kulanu mit Netanyahu regiert. Gegenproben 2015 Likud gegen Union (erfüllt, Start), 2019 Likud gegen Gantz, 2021 Likud gegen Lapid. Schalter KT_AUS=lager_zweiter (alte Regel mit 0,2). Code kern/waehler.py (amt_setzen), kern/vt/block3.py (pol_lager), kern/vt/vtest.py (lager_pol).

## 207 Auch in der Regierungsbildung ist das Lager politisch (Auftrag von Pascal vom 8. Dezember 2026, 19:56 Uhr, Punkt 2)

Abschnitt Lager und Unvereinbarkeiten. Suchen „Zwei Fraktionen stehen im selben Lager, wenn das Verhältnis ihrer Wählerschaften mindestens 0 ist“. Ersetzen „Zwei Fraktionen stehen im selben Lager, wenn sie beim selben Führenden stehen (198, 203, 206). Jede Fraktion steht bei dem der beiden Führenden, dem ihre Positionen näher sind, wer mit genau einem der beiden regiert, bei diesem. Fraktionen, deren Wähler beide Führenden ablehnen, gehören zu keinem Lager, untereinander gilt für sie das Verhältnis der Wählerschaften. Gibt es keinen zweiten Führenden, gilt das Verhältnis der Wählerschaften wie bisher. Die Lager werden nach jeder Wahl, jeder öffentlichen Umfrage und bei jeder neuen Fraktion neu bestimmt“. Das Verhältnis der Wählerschaften bleibt im Beziehungswert und beim Ärger der Wähler über einen Partner.

Warum. Auftrag, alle Stellen umzustellen, an denen es um das Lager geht (Liste mit Einteilung im Bericht v23, Stand 20:45 Uhr). Betroffen sind der Regierungswille (plus 10 im Lager des Verhandlers, sonst minus 10), die Empfehlung an den Präsidenten, der Anreiz zur Neuwahl (Lager des Ministerpräsidenten in den Umfragen), der Ärger der Wähler beim Eintritt in eine Regierung des anderen Lagers, die Chance zu regieren im Lager eines Kandidaten und der Groll nach einem Gesetz. Gegenprobe Start 2015. Likud, Kulanu, Jüdisches Heim, Shas, Yisrael Beiteinu und UTJ im einen Lager, Union, Yesh Atid und Meretz im anderen, Vereinte Liste in keinem, erste Regierung wie echt (Likud, Kulanu, Jüdisches Heim, Shas, UTJ). Feste Tests grün. Schalter KT_AUS=lager_regbildung. Code kern/vt/vtest.py (lager_pol, lager_neu), Aufrufe in kern/regierung.py, kern/listenereignis.py, kern/spiel.py. Die Städte (kern/kommunal.py) folgen als eigener Schritt.

## 208 Beim Ereignis Listen rechnen die Parteien mit dem heutigen Feld (DE, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr)

Zu 195 (CX). Anfügen „Die Parteien rechnen dabei mit dem Feld von heute, einschließlich neuer Parteien. Führt inzwischen eine andere Partei das Lager als in den letzten Umfragen, zieht die Schätzung den Bonus ab, den die Wähler noch nach den alten Umfragen verteilen, und rechnet ihn nach den neuen Chancen dazu“.

Warum. Gemessen v193 und v194. Gantz gründet ein bis zwei Wochen vor dem Ereignis Listen, die Wähler rechnen dann noch mit Umfragen, in denen Yesh Atid das Lager führt (Chance 0,6 bis 0,9). Lapid sah sich allein bei 12 bis 13 Sitzen und lehnte ab. Mit der Regel entstand die Liste in 9 bis 11 statt 4 Läufen. Schalter KT_AUS=schaetzung_altbonus (vorher KT_AN). Code kern/vt/block3.py (_strategisch_lager).

## 209 Gegenflügel der Russischsprachigen 20 % statt 40 % (DI, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, Wert Ü aus Wahldaten)

Zu 173. Suchen „Russischsprachige, säkular-liberale Mitte 40 %“. Ersetzen „Russischsprachige, säkular-liberale Mitte 20 %“.

Warum. Die 40 % kamen aus der Selbsteinordnung (30 % Mitte, 10 % links). Mitte heißt in Israel aber auch Kulanu und weiche Likudwähler. Aus Wahldaten (Ze'ev Hanin nach Times of Israel, Juli 2019, Link in uebergabe/quellen_antworten_8_dezember.md). Im April 2019 gingen von den Stimmen der Einwanderer aus der früheren Sowjetunion 40,2 % an Yisrael Beiteinu, 26,7 % an den Likud (etwa 4 Sitze), 15,1 % an Blau-Weiß (2,5 Sitze) und 5,8 % an Kulanu. 2015 42 % an Yisrael Beiteinu und 29 % an den Likud. Blau-Weiß mit 15 % plus Arbeitspartei und Meretz ergibt rund 20 %. Gemessen v198 (Lauf 0). Im Spiel wählten die Russischsprachigen nach der Gründung zu 40 % Gantz, Yisrael Beiteinu fiel mit einer Partei von Gantz auf 2,7 % (ohne 4,2 %, echt 4,0 %). Die Bindung je Zelle bleibt, wie sie ist (eine neue Eichung aller 23 freien Werte ändert den Fehler um 3 % und verschiebt Werte in anderen Milieus), der Wahltag ist in 6 Runden neu geeicht, die Startwahl trifft im Mittel jede Liste auf 0,1 Punkte. Feste Tests grün. Gegenproben Yisrael Beiteinu über der Hürde, Gantz bekommt keine 40 % der Russischsprachigen (Messung v199). Offen bleibt der Likud bei den Russischsprachigen (im Spiel 2015 15 %, echt 29 %), das gehört zu Punkt 2 der Antworten von 20:46 Uhr.

## 210 Auch in den Städten ist das Lager politisch (Auftrag von Pascal vom 8. Dezember 2026, 19:56 und 20:46 Uhr)

Abschnitt Kommunales (Stadtrat, gemeinsame Listen in der Stadt, Unterstützung eines Bürgermeisterkandidaten). Suchen „gleiches Lager (Verhältnis der Wählerschaften mindestens 0)“. Ersetzen „gleiches Lager wie im Land (207). Hat eine der beiden Parteien keine Fraktion im Land (örtliche Liste), gilt das Verhältnis der Wählerschaften wie bisher“.

Warum. Letzter Teil des Auftrags, alle Stellen umzustellen, an denen es um das Lager geht. Betroffen sind der Regierungswille im Stadtrat (plus 10 im Lager des Verhandlers, sonst minus 10), die gemeinsame Liste in der Stadt (Beziehungswert ab 20 und gleiches Lager, mit Fraktion ab 60) und die Hilfe von Parteien ohne Chance für den Bürgermeisterkandidaten ihres Lagers. Der Beziehungswert selbst rechnet weiter mit dem Verhältnis der Wählerschaften. Feste Tests grün. Schalter KT_AUS=lager_stadt. Code kern/kommunal.py (lager_gleich).

## Messung zu Punkt 2 der Antworten von 20:46 Uhr, Grundwert des Likud gegen echte Wahldaten (keine Änderung am Doc)

Quellen. Amtliche Ergebnisse je Ort 2015 und April 2019 (Zentrale Wahlkommission, Dateien je Ort, Zuordnung der Stimmzettel an den Landesergebnissen geprüft, uebergabe/diag/echt), Umfragen 2016 bis 2019 (Wikipedia, Opinion polling for the April 2019 Israeli legislative election), Stimmen der Russischsprachigen (Hanin nach Times of Israel). Links in uebergabe/quellen_antworten_8_dezember.md.

Ergebnis. Echt gewann der Likud von 2015 bis April 2019 3,1 Punkte (23,4 auf 26,5 %), in den Entwicklungsstädten 6,2 (37,8 auf 44,0 %), in Be'er Scheva 5,3. Kulanu verlor überall die Hälfte (7,5 auf 3,5 %). Die nationalreligiöse Familie hielt ihren Stimmenanteil (9,7 %), 6 Punkte davon blieben unter der Hürde (Neue Rechte 3,22 %, Zehut 2,74 %). Shas plus 0,3, Yisrael Beiteinu minus 1,1. Im Spiel (v198, 24 Läufe ohne Wahl bis Ende 2018) stehen im zweiten Halbjahr 2018 in den Umfragen Likud 22,7 Sitze (echt 32), Shas 10,2 (echt 4), Kulanu 10,0 (echt 6), Vereinte Liste 14,7 (echt 12), alle anderen auf 1 bis 2 Sitze genau. Dem Likud fehlen also rund 9 Sitze, sie stehen bei Shas (plus 6) und Kulanu (plus 4). Ursache gemessen (uebergabe/diag/eich_bindung.py, Zeile heute Wahlabsicht). Ohne Ausgangswert gibt das Modell Shas 10,1 % (echte Wahlabsicht 2015 6,1) und Kulanu 10,6 % (7,2). Der Abzug, mit dem beide 2015 ihr Ergebnis treffen (Shas minus 1,14, Kulanu minus 1,02), klingt seit der Entscheidung zum Ausgangswert in einem Jahr ab, danach stehen beide dort, wo das Modell sie sieht. Vorschlag dazu ist Frage DJ.

## Frage DJ (abgelehnt von Pascal am 8. Dezember 2026, 22:39 Uhr, die Variante bleibt aus, KT_AN=rest_wahl, und kann entfernt werden)

Zu 171 (Altlast) und zum Abklingen des Ausgangswerts. Vorschlag für neuen Text. „Der Ausgangswert einer Partei klingt nur dann mit der Zeit ab, wenn er für die Stimmung im Wahlkampf 2015 steht. Zwei Fälle sind das nicht. Erstens eine Altlast, deren Ursache im Spiel weiterlebt. Die Abspaltung Yishais lebt als Yachad weiter und hält seine Wähler, der Abzug von Shas klingt deshalb nicht mit der Zeit ab, er halbiert sich mit jeder Knessetwahl (Regel aus v337). Zweitens eine Partei, die zum Start jünger als ein Jahr ist (Kulanu, gegründet am 27. November 2014, Yachad am 15. Dezember 2014). Sie trägt wie jede neue Partei den Rest ihres Neuheitsbonus (Bekanntheit und Ansehen des Gründers, Halbwertszeit sechs Monate), der Abzug dahinter steht für das, was das Modell an ihr nicht erklärt, und halbiert sich nur mit jeder Wahl.“

Warum. Messung oben. Gegenproben aus echten Umfragen. Kulanu fiel 2016 von 10 auf 6 bis 7 Sitze und holte im April 2019 3,5 %, das Doc nennt den Absturz von Kulanu als erwartete Richtung (Abschluss). Shas stand 2016 bis 2018 bei 4 bis 6 Sitzen und holte im April 2019 6,0 % (2015 5,7 %). Rechnung für Kulanu. Neuheitsbonus von Kahlon (Bekanntheit 80, Ansehen 55) 0,83, am Wahltag 2015 noch 0,55, nach einem Jahr 0,14, damit etwa 5 % statt 7,5 %. Yisrael Beiteinu (Skandal vom Dezember 2014) bleibt bei der Regel aus 171, echt erholte sich die Partei 2016 in den Umfragen auf 9 Sitze. Nicht im Standard, weil der Vorschlag zwei Entscheidungen ändert. Messung als Variante v201.

## 211 Ra'am hat keinen Rat mehr (Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr, nach dem Nachtrag von 23:13 Uhr zurückgestellt, mit der Entscheidung DM im Auftrag an den Nachfolger IM STANDARD, Messschalter KT_AN=raam_rat stellt den alten Stand her)

Abschnitt Rat (Tabelle Rat, Wähler, Partei mit Rat).
Zeile Rat. Suchen „Als Ausnahme hat auch Raam einen Rat, den Schura-Rat der Islamischen Bewegung. Im Editor lässt sich der Rat für jede Partei setzen“. Ersetzen „Im Editor lässt sich der Rat für jede Partei setzen“.
Zeile Wähler. Suchen „Pragmatische frei. Der Rat von Raam wirkt nicht auf Wähler. Ohne diese Regel“. Ersetzen „Pragmatische frei. Ohne diese Regel“.
Der Satz zum Schura-Rat aus dem Folgeauftrag zu v19 fällt weg. Entscheidung DM, 211 und 212 kommen zusammen, weil 212 allein Ra'am die Liste mit Balad verbieten würde. Ra'am bleibt Klientelpartei, die Begrenzung der Amtszeit aus der Satzung (154) bleibt.

Warum. Die Ausnahme passte nicht zum Doc. Ein neuer Rat entsteht nur bei einer ultraorthodoxen Protestpartei, eine islamische Partei könnte im Spiel nie einen bekommen. Folgen, alle Stellen geprüft (kern/politiker.py rat, kern/modell.py RAT, kern/reset.py). Ra'am wählt den Chef wie alle Parteien (AJ), Herausforderungen sind möglich, Politiker aus anderen Parteien können aufgenommen und angeworben werden, der Groll der Gruppen zählt voll, bei Anschluss und Fusion gilt die Regel der Parteien ohne Rat. Auf Wähler wirkte der Rat von Ra'am schon vorher nicht. Gegenproben Abbas wird 2018 Chef (über die Begrenzung der Amtszeit), Ra'am 2021 und 2022 knapp über der Hürde. Messschalter KT_AN=raam_rat stellt den alten Stand her.

## 212 Eine Partei mit Rat geht gemeinsame Listen nur mit Rat oder Rabbiner ein (Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr, nach dem Nachtrag von 23:13 Uhr zurückgestellt, mit der Entscheidung DM im Auftrag an den Nachfolger IM STANDARD, Messschalter KT_AUS=rat_liste)

Abschnitt Rat, Zeile Partei mit Rat. Anfügen „Eine Partei mit Rat geht eine gemeinsame Liste nur mit einer anderen Partei mit Rat oder mit einer ultraorthodoxen Partei mit Rabbiner ein. Der Rat setzt Chef und Liste ein und teilt das nicht mit einer Partei ohne Rat. Das gilt für neue Listen und für die Fortsetzung alter Listen“.

Warum. Gemessen v199 und v200, UTJ stand in 3 bis 9 von rund 160 Wahlen auf einer Liste mit dem Jüdischen Heim, dem Likud, Tkuma oder Kulanu. Gegenproben UTJ nie mit dem Jüdischen Heim oder dem Likud, Shas mit UTJ möglich. Nach 213 allein (v203) stand UTJ noch in 6 von 36 Läufen auf einer Liste mit Parteien ohne Rat, deshalb DM. Schalter KT_AUS=rat_liste. Code kern/vt/block3.py (rat_konflikt, in konflikt und summe), kern/listenereignis.py (einstellen setzt die Parteien mit Rat und mit geistiger Führung).

## 213 Die Parteien rechnen die Stimmen einer gemeinsamen Liste mit dem Wählermodell (Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr, Punkt 1 c, mit der Entscheidung DM IM STANDARD unabhängig vom Ergebnis der Messung, als Gleichlauf wie CX und DE, Messschalter KT_AUS=liste_modell)

Zu 195 (CX) und 208 (DE). Anfügen „Auch die Stimmen einer gemeinsamen Liste schätzen die Parteien so, wie die Wähler die Liste danach prüfen. Sie rechnen die Liste im Wählermodell durch (alle anderen Parteien allein) und nehmen das Verhältnis zur Summe der Partner getrennt. Wie sich ein Verlust auf die Partner verteilt, folgt Abneigung und Ausschluss wie bisher, der Verdruss kommt dazu“.

Warum. Auftrag zu prüfen, ob die Parteien damit rechnen, dass ihre Wähler die ganze Liste prüfen. Gemessen (uebergabe/diag/liste_vorauswahl.py, Läufe 3 und 6, 36 Listen). Die Vorauswahl gegen jede Partei der Liste rechneten sie schon mit (UTJ mit Jüdischem Heim Schätzung 0,53 bis 0,59 der getrennten Stimmen, Modell 0,63 bis 0,65, UTJ mit Likud 0,74 bis 0,77 gegen 0,76 bis 0,78). Die Stimmen gewöhnlicher Listen schätzten sie aber zu hoch. Likud mit Kulanu 1,01 bis 1,02 gegen 0,81 bis 0,87, Yesh Atid mit Kulanu 0,95 gegen 0,74 bis 0,87, Arbeitspartei mit Hatnua 0,95 gegen 0,84 bis 0,92, Gantz mit Yesh Atid 1,03 gegen 0,94 bis 0,96, Shas mit Yachad 1,01 gegen 0,72 bis 0,88. Im Wählermodell verliert eine Liste gegenüber zwei getrennten Parteien meist 5 bis 20 %, die Parteien rechneten mit etwa 0. Nach der Änderung liegt die Schätzung in 49 Listen auf höchstens 0,1 am Modell. Rechenzeit je Ereignis Listen 0,4 bis 0,6 Sekunden (etwa 19 verschiedene Listen zu je 0,02 Sekunden). Schalter KT_AUS=liste_modell. Code kern/vt/block3.py (listenstimmen, MODELL_FAKTOR), kern/listenereignis.py (_modell_faktor).

## 214 Achsgewichte der Russischsprachigen (DK, Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr, Werte S, einzeln gemessen in v208, IM STANDARD seit Bericht v24, Messschalter KT_AUS=russ_gewichte, Eichung des Wahltags für 214 und 215 zusammen in daten/eich_wahltag_gegen.json)

Abschnitt Milieus, Gewichte der Achsen. Suchen „Russischsprachige Wirtschaft 20, Religion 30, Sicherheit 30, Freiheit 5, Nation 15“. Ersetzen „Russischsprachige Wirtschaft 20, Religion 15, Sicherheit 40, Freiheit 5, Nation 20“. Sicherheit bleibt Kernachse, Nation wird Nebenachse, Religion Randachse. Zivilehe, Konversion und Rentenzuschlag bleiben Kerninteressen des Milieus.

Warum. Gemessen v199 und v200, die Russischsprachigen wählen im Spiel zu 11 bis 15 % den Likud und zu rund 40 % Mitte-links. Echt (Hanin nach Times of Israel) 2015 42 % Yisrael Beiteinu und 29 % Likud, im April 2019 40,2 %, 26,7 % und 15,1 % Blau-Weiß. Ursache, Religion war Kernachse mit Gewicht 30, der Likud liegt dort außerhalb der Spanne des Milieus und fiel bei vielen aus der Vorauswahl. Probe am Starttag, mit den neuen Gewichten Likud 26 %, Yisrael Beiteinu 25 %, Yesh Atid 20 %, Kulanu 15 %. Mit Religion 20 ändert sich fast nichts (Likud 15 %), die Schwelle liegt bei der Nebenachse. Gegenproben Likud bei den Russischsprachigen etwa 27 %, Blau-Weiß etwa 15 %, Yisrael Beiteinu im September 2019 bei etwa 8 Sitzen über das aktuelle Thema (säkular gegen die Ultraorthodoxen). Daten daten/daten_2015.json (gewichte) und daten/spannen.json (Stufen der Achsen). Schalter KT_AUS=russ_gewichte (alte Werte). Einzelmessung v208, Werte außerhalb des Bands 14 auf 12, Likud an der ersten Wahl 2019 23,1 auf 24, Russischsprachige 2019 Liste Gantz 15,4 % (ok), Likud 14,3 % (verfehlt, Zehut holt 10,7 %).

## 215 Bindung der Traditionellen an Likud und Shas (Folgeauftrag von Pascal vom 8. Dezember 2026, 22:39 Uhr, Punkt 3, Werte Ü, einzeln gemessen in v209, IM STANDARD seit Bericht v24, Messschalter KT_AUS=trad_bindung)
- Abschnitt, Wählermodell, Bindung je Milieu und Flügel (Datei daten/vg_fluegel_gegen.json, die Werte stehen als Schalter in kern/waehler.py).
- Suchen, Traditionelle, Likud je Flügel (National, Sozial, Tauben) `[[1.0, 0.23, 0.933], [1.0, 0.086, 0.0], [1.0, 0.104, 0.0]]`, Shas `[[0.574, 1.0, 0.75], [0.523, 1.0, 0.011], [0.223, 1.0, 0.0]]`.
- Ersetzen, Likud `[[1.0, 1.0, 0.933], [1.0, 1.0, 0.0], [1.0, 1.0, 0.0]]`, Shas `[[0.287, 0.5, 0.75], [0.262, 0.5, 0.011], [0.112, 0.5, 0.0]]`. Der Likud ist bei den Traditionellen in jedem Flügel die Hauptpartei, Shas hat im Sozialen Flügel den Wert der Wahlgeschichte (0,5) und im Nationalen Flügel die Hälfte.
- Warum, ohne Ausgangswert gibt das Modell Shas im Land 10,1 % (echt 2015 bis 2022 zwischen 6 und 8). 68 % der Stimmen von Shas kommen aus den Traditionellen, im Sozialen Flügel (22 % des Milieus) holt Shas 60 % und der Likud 12 %, weil Shas dort als Hauptpartei auf der Obergrenze stand. Anker, JPPI 47 bis 55 % der Traditionellen wählten Likud, IDI 2021 Shas 10 % bei den religiösen Traditionellen, Orte ohne große ultraorthodoxe Gemeinde Shas 6 bis 12 % (Dimona 12,4 und 7,9, Kiryat Shmona 7,1 und 5,5, Afula 6,0, Ashkelon 6,6, amtliche Ergebnisse 2015 und April 2019).
- Messung (uebergabe/diag/shas_bindung_probe.py, Grundwert ohne Ausgangswert), Standard Likud 19,0, Shas 10,1, Kulanu 10,5, Traditionelle wählen Likud 39 %, Shas 25 %. Mit 215 Likud 20,9, Shas 7,8, Kulanu 10,7, Traditionelle Likud 46 %, Shas 16 %. Kulanu bewegt sich dadurch nicht, sein Grundwert braucht einen eigenen Hebel (uebergabe/diag/grundwert_zerlegung.py, nur die Bindung wirkt, Kerninteressen, Kandidat und Wichtigkeit Sicherheit nicht).
- Einzelmessung v209, Werte außerhalb des Bands 14 auf 11, Likud an der ersten Wahl 2019 23,1 auf 28,5 (im Band), Umfragen 2018 Shas 10,2 auf 8,3 Sitze, Traditionelle 2019 Likud 49,6 %, Shas 9,3 %. Die Altlast von Shas wirkt nur um die Startwahl (Halbwertszeit ein Jahr), der Versatz der Eichung für Shas ist mit 215 nur +0,04.

## Nachtrag von Pascal vom 8. Dezember 2026, 23:13 Uhr (Entscheidungen, noch nicht gebaut)
- Reihenfolge bei Rat und Listen, zuerst nur 213. Ra'am behält vorerst den Rat. 211 und 212 nur, wenn nach 213 noch Listen von UTJ oder Shas mit Parteien ohne Rat entstehen, und dann vorher als Frage.
- DL ja. Der Abzug der Partnerzufriedenheit bei Verfahren gilt einmal je Fall und erst bei der Anklage, für jeden Politiker der Koalition einschließlich des Ministerpräsidenten. Der frühere Wert 5 bei Ermittlung gegen den Ministerpräsidenten (BQ) entfällt. Einzeln gegen den Standard messen, an der Zahl der Partner auf Stufe 3 bis Mitte 2018. Bekommt beim Bau die nächste freie Nummer (216) mit Suchen und Ersetzen der Doc-Stelle zu BQ.
- Patt. Die Weigerung von Parteien außerhalb des Lagers, unter einem Ministerpräsidenten mit angekündigter oder erhobener Anklage zu regieren, ist eine rote Linie und nicht mit Ressorts oder Zugeständnissen abzukaufen, nur eine Notlage hebt sie auf. Gegenproben keine Regierung mit Blau-Weiß nach April und September 2019, Eintritt im Mai 2020 in der Corona-Notlage. Erst messen, dann als Frage mit Vorschlag.

## 216 Abzug bei den Partnern einmal je Fall und erst bei der Anklage (DL, Entscheidung von Pascal vom 8. Dezember 2026, 23:13 Uhr, ersetzt 164 und 201, Messschalter KT_AUS=anklage_einmal)

Abschnitt Skandale, Tabelle Ermittlung. Zeile Ermittlung, Suchen „Meldung, Beliebtheit −5, Koalitionszufriedenheit der Partner −10. Etwa 1 bis 2 im Jahr“. Ersetzen „Meldung, Beliebtheit −5. Etwa 1 bis 2 im Jahr“.
Zeile Anklage, Suchen „Beliebtheit −10, Partner wieder −10“. Ersetzen „Beliebtheit −10. Die Partner verlieren 10 Koalitionszufriedenheit, einmal je Fall und erst hier, bei jedem Politiker einer Partei der Koalition einschließlich des Ministerpräsidenten“.
Der Zusatz aus 164 (bei einer Ermittlung gegen den Ministerpräsidenten 5) entfällt.

Warum. Echt blieb die Koalition 2015 bei den Ermittlungen gegen Deri (ab 2016), gegen den Koalitionsvorsitzenden Bitan (Dezember 2017) und gegen Netanyahu (ab Dezember 2016) zusammen, auch nach der Empfehlung der Polizei im Februar 2018. Im Spiel kosteten Verfahren bis Mitte 2018 je Lauf 116 Punkte Zufriedenheit in 13 Fällen (v200). Messung im Bericht v24. Code kern/personen.py (ermittlung, anklage).

## 218 (vorher Vorschlag DN) Rote Linie unter einem angeklagten Verhandler, Notlage hebt sie auf (Entscheidung von Pascal im Folgeauftrag zu v24, ja mit dieser Definition der Notlage, IM STANDARD, Messschalter KT_AUS=rote_linie_anklage)

Zu Punkt 21 und 178. Suchen „zieht jede Partei außerhalb seines Lagers 60 ab (S, vorher 30)“. Ersetzen „regiert keine Partei außerhalb seines Lagers mit ihm. Parteien außerhalb seines Lagers regieren nicht unter einem Verhandler mit angekündigter oder erhobener Anklage. Das ist eine rote Linie, Ressorts und Zugeständnisse ändern daran nichts (die Summe ist −999 wie bei einer fehlenden Bedingung). Nur in einer Notlage gilt statt der roten Linie der Abzug von 60. Notlage heißt, der Anlass für die Einheitsregierung im Krieg besteht (Anlass ab 50 in den letzten 4 Wochen oder eine Einheitsregierung im Amt) oder die Weltwirtschaft steckt in einer Krise (Wert der Weltwirtschaft höchstens −2, S, nach dem Ereignis Weltwirtschaft Krise also etwa ein Jahr). Die öffentliche Schätzung, ob eine Partei unter ihm regiert, ist dann 0“.

Neu im Doc ist der Begriff Notlage. Bisher gibt es nur die Einheitsregierung im Krieg (ab Anlass 50) und das Ereignis Corona als Weltwirtschaft Krise (ab Februar 2020, fest). Es gibt keinen eigenen Zustand Notlage. Vorbild Blau-Weiß nach April und September 2019 (keine Regierung unter Netanyahu), Gegenprobe Eintritt im Mai 2020 in der Corona-Notlage. Code kern/vt/vtest.py (rote_linie_anklage, notlage, in summe), kern/milieus.py (koalition_wahrscheinlich). Messung im Bericht v24.

## 220 (vorher Vorschlag DQ) Ein Protest kostet die Partner höchstens 10 Punkte (Entscheidung von Pascal im Folgeauftrag zu v24, ja, nach Punkt A, IM STANDARD, Messschalter KT_AUS=protest_deckel, Wert S). Er soll nur noch verhindern, dass Partner ohne Ende Zufriedenheit verlieren und austreten

Abschnitt Proteste, Partner mit dem Milieu als Zielmilieu. Suchen „werden unzufriedener, 2 je Woche“. Ersetzen „werden unzufriedener, 2 je Woche, je Protest höchstens 10 (S)“.

Warum. Gemessen mit zufriedenheit_quellen.py über 36 Läufe bis Mitte 2018 (Standard v211). Proteste sind die größte Quelle von Abzügen bei den Partnern (86 Punkte je Lauf), vor den Kennzahlen (53). Partner auf Stufe 3 oder schlechter 30 in 17 Läufen, vorgezogene Wahl bis Mitte 2018 in 11 von 29 Läufen (rot). Dieselbe Überlegung wie bei 216, ein Anlass kostet einmal und nicht Woche für Woche, solange er dauert. Code kern/land.py (proteste).

## Vorschlag DO, Eigenständigkeit auf einer Liste mit einem viel größeren Partner (von Pascal im Folgeauftrag zu v24 nicht angenommen, bleibt hinter Schalter aus, KT_AN=liste_eigen). Berichtigung, der Likud trat nach 2015 zweimal gemeinsam an, im September 2019 mit Kulanu und 2021 mit Gesher (Orly Levy auf Platz 26 der Liste des Likud, Wikipedia Gesher (2019 political party)), also in 2 von 5 Wahlen. Die Häufigkeit im Standard (32 Listen in 132 Wahlen) ist damit kein Problem. Falsch sind die Partner, echt kleine Parteien der Mitte an der Hürde, im Spiel vor allem Yisrael Beiteinu, Jüdisches Heim, Yachad und Tkuma (Problemliste, niedrige Stufe)

Abschnitt Block 3, Summe der gemeinsamen Liste. Neuer Satz. „Auf einer Liste mit einem mindestens doppelt so großen Partner zahlt der kleinere Partner die Hälfte seines Werts der Eigenständigkeit (S), weil nach einer solchen Liste meist das Aufgehen im Großen folgt (Likud Beiteinu 2013, Kulanu 2019). Bei Anschluss und Fusion zählt sie wie bisher ganz“.

Warum. Gemessen (uebergabe/diag/likud_liste_teile.py, Lauf 16, Juli 2019), Yisrael Beiteinu gewinnt mit dem Likud +25, weil die Hürde droht, die Eigenständigkeit kostet bei Listen nichts. Echt lehnte Kahlon im Februar 2019 an der Hürde eine Liste mit dem Likud ab. Code kern/vt/block3.py (summe), kern/listenereignis.py (einstellen).

## 217 Auflösung durch den Ministerpräsidenten nach der Entscheidung vom 4. Dezember (Folgeauftrag zu v24, Punkt A, Behebung eines Fehlers, im Standard, Messschalter KT_AUS=aufloesung_a)

Der Code widersprach der Entscheidung vom 4. Dezember 2026. Unzufriedene Partner auf Stufe 3 halbierten für den Ministerpräsidenten den Verlust und hoben die halbe Chance auf, er löste bei wackelnder Mehrheit selbst auf, und die Ausnahme 186 galt schon nach einer gescheiterten Erweiterung mit 61 Sitzen (2015 ab Ende 2015), dort ohne Deckel. So entstanden Anreize von 151 und 155 bei einer Schwelle von 10 (Bericht v24, Läufe 13 und 18).

Abschnitt Neuwahlanreiz. Zeile wackelnde Mehrheit, Suchen „zählt der Verlust für den Kopf nur halb (S), weil die Regierung dann wahrscheinlich ohnehin nicht bis zum Ende hält“. Ersetzen „zählt der Verlust für die Partner wie bisher, für den Kopf nicht anders als sonst, für ihn zählen unzufriedene Partner gar nicht (Entscheidung vom 4. Dezember 2026, durchgesetzt im Folgeauftrag zu v24)“.
Zeile Schwelle, Suchen „außer seine Mehrheit wackelt ohnehin“. Ersetzen „außer seine Regierung hat keine Mehrheit mehr“.
Zeile Kopf, Suchen „Bei wackelnder Mehrheit löst er auch selbst auf, mit Zustimmung des Präsidenten“. Ersetzen „Ohne Mehrheit (nach 12 Wochen erfolgloser Suche) und in der Ausnahme 186 löst er auch selbst auf, mit Zustimmung des Präsidenten“.
Wege zur vorgezogenen Neuwahl, Zeile Auflösung durch den Ministerpräsidenten, Suchen „bei wackelnder Mehrheit (siehe Neuwahlanreiz)“. Ersetzen „ohne Mehrheit oder in der Ausnahme 186 (siehe Neuwahlanreiz)“.
Zu 186 anfügen „Die Ausnahme gilt nur, wenn in dieser Legislatur ein Partner von sich aus gegangen ist (Austritt auf Stufe 4, Austritt, um Neuwahlen zu erzwingen, oder Bruch bei der Bestätigung, kein Rauswurf). Der Wert der breiteren Mehrheit kommt zum gedeckelten Anreiz hinzu, er ersetzt den Deckel nicht“.

Ein Rauswurf, nach dem die Mehrheit fehlt, geht danach nur noch über die Nachverhandlung mit mindestens +10, weil der Anreiz des Ministerpräsidenten mit Mehrheit höchstens 0 ist und „Neuwahl gewollt“ damit nicht mehr greift (von selbst, kein eigener Code). Code kern/koalition.py (neuwahlanreiz, _austritt_frei, Austritte, Auflösung).

## 219 Hauptflügel der Peripherie und der Traditionellen beginnen bei der Sicherheit dort, wo die Tauben enden (Folgeauftrag zu v24, Punkt D, unkritischer Vorschlag, eingeschaltet, Entscheidung offen, Messschalter KT_AUS=fluegel_s, Werte S)

Abschnitt Milieus, Flügel. Säkulare Peripherie, Flügel „einziger“, neu Bereich Sicherheit 20 bis 80 (vorher die ganze Spanne 0 bis 80). Traditionelle, Nationaler Flügel, neu Bereich Sicherheit 20 bis 90 (vorher −20 bis 90). Die Tauben beider Milieus (Bereich −30 bis 20) bleiben.

Warum. Zerlegt mit uebergabe/diag/naehe_achsen.py. Für die pragmatische Peripherie lag der Likud 0,68 fern, davon 0,38 über die Sicherheit und 0,24 über Religion und Staat, Kulanu nur 0,16. Die Pragmatischen des Hauptflügels lagen auf der Sicherheit bei 20 (Peripherie) und 7,5 (Traditionelle), also bei den Tauben, die es als eigenen Flügel schon gibt. Echt ist die Peripherie Hochburg des Likud und des rechten Lagers (Entwicklungsstädte 2015 Likud 37,8 %, rechts mit Shas und Yisrael Beiteinu etwa zwei Drittel, amtliche Ergebnisse je Ort). Mit dem Bereich steigt der Likud in den Entwicklungsstädten im Grundwert von 34,6 auf 37,2 %, Kulanu fällt von 14,3 auf 12,9 %. Eichung des Wahltags neu. Code kern/modell.py (FLUEGEL_S). Die übrigen 0,24 über Religion und Staat hängen an der Position des Likud (20 gegen die Spanne der Peripherie −60 bis −10), das ist eine Frage (DR).

## Vorschlag DT, koalitionsgerichtetes Wählen (Folgeauftrag zu v24, Punkt F, neuer Mechanismus, Entscheidung offen, gebaut hinter Schalter, Standard aus, an mit KT_AN=koalitionswahl, Werte S)

Abschnitt Wählermodell, nach „Erwartete Koalition“. Anfügen „Koalitionsgerichtetes Wählen. Jede Gruppe will den Kandidaten für das Amt, zu dessen Partei ihr Verhältnis besser ist. Für jede Partei aus dessen Lager schätzt sie mit derselben öffentlichen Schätzung wie bei der erwarteten Koalition, ob die Partei in seine Regierung geht. Fehlt die Aussicht, sinkt der Nutzen der Partei um 0,3 mal (1 minus Aussicht) mal Knappheit des Rennens um das Amt, bei Pragmatischen ganz, bei Prinzipientreuen halb, bei Kompromisslosen nicht. Wohin die Wähler gehen, folgt ihrem eigenen Nutzen. Parteien außerhalb des Lagers des Kandidaten bleiben unberührt.“

Quellen. Bargsted und Kedar 2009 (American Journal of Political Science 53, 307 bis 323, Wahl 2006), Wähler verlassen ihre Partei, wenn sie sie nicht in der erwarteten Koalition sehen, und wählen das kleinere Übel unter den möglichen Partnern. Nachgewiesen für Arbeitspartei und Likud, für Meretz, Shas, Yisrael Beiteinu und Mafdal nicht. Harsgor, Itzkovitch-Malka und Tuttnauer 2023 (European Political Science Review 15, 96 bis 115, Panel 2019 bis 2020), wer der zuletzt gewählten Partei 0 bis 2 von 10 für den Eintritt in die Koalition gibt, wechselt mit 47 bis 58 %, bei 10 von 10 mit etwa 13 %, ein offenes Rennen um das Amt verstärkt das. Im selben Panel wechselten zwischen April und September 2019 28,5 % der Befragten und zwischen September 2019 und März 2020 18,1 %.

Abgrenzung. Die Sammlung (Bonus für das Amt) zieht Wähler zu den Bewerbern um das Amt, gleich ob ihre Partei regieren würde. Die Hürde (Rettung) wirkt nur auf Parteien, die zu scheitern drohen. Der Neuheitsbonus hängt an der Gründung. Die erwartete Koalition (koalitionserwartung) straft Parteien, die mit dem ungewollten Kandidaten regieren würden. Dieser Mechanismus straft das Gegenstück, Parteien des eigenen Lagers ohne Aussicht auf die Regierung des gewollten Kandidaten. Code kern/milieus.py (koalitionswahl), Stärke KT_KOAL_WAHL.

## 221 Themenwähler nur aus der Vorauswahl (Folgeauftrag 2 zu v24, Punkt 1, Entscheidung von Pascal, ändert CL, IM STANDARD, Messschalter KT_AUS=thema_vorauswahl)

Abschnitt Themen, Themenpartei (CL). Suchen „ohne Rücksicht auf Lage und Vorauswahl“. Ersetzen „aber nur dort, wo die Partei für den Wähler ohnehin in Frage kommt (dieselbe Vorauswahl wie bei der übrigen Wahl). Ein Thema bringt niemanden dazu, eine Partei zu wählen, deren übriges Profil er ablehnt, es entscheidet nur zwischen Parteien, die in Frage kommen“. Die Grenze über das Verhältnis zu den Zielmilieus bleibt. Gilt für jede Themenpartei.

Warum. Nach der alten Regel wählten in den letzten 8 Wochen 20 % der Pragmatischen, 10 % der Prinzipientreuen und 5 % der Kompromisslosen jedes Milieus mit derselben Haltung zum Cannabis Zehut, im Standard v211 etwa 14,8 % der Russischsprachigen und 13,8 % der Säkularen Peripherie. Echt (amtlich April 2019) lag Zehut fast überall gleich niedrig, Land 2,74 %, Nazareth Illit 3,8, Karmiel 3,2, Tel Aviv 2,0, Ariel 7,4. Code kern/modell.py (_THEMA_VA).

## 222 Zehut bei Religion und Staat −40 wie im Doc (Folgeauftrag 2 und 3 zu v24, Abgleich der Daten an das Doc, ohne Wirkung im Spiel)

Kein neuer Doc-Text zur Position, die Tabelle Positionen auf der Achse Religion und Staat hat schon −40. daten/daten_2015.json stand seit dem ersten Stand bei 0 und steht jetzt bei −40. Gemessen, im Spiel hatte Zehut schon −40. Zehut kommt erst nach der Startwahl ins Wählermodell (kern/spiel.py, _zehut, Lücke 82) und bekommt dort die Position aus den Daten der Verhandlung (daten/daten.json, POS, R −40). Probe Lauf 0 nach der Startwahl, Zehut im Wählermodell R −40 mit und ohne die Änderung, also bis aufs Bit gleich. Die 0 in daten_2015.json war totes Datum. Berichtigt wird der veraltete Satz beim Gesetz Cannabis. Suchen „Zehut ist rechtslibertär und bei Religion und Staat neutral“. Ersetzen „Zehut ist rechtslibertär und bei Religion und Staat säkular (−40)“.

## 223 Fans des Programms von Zehut, Flügel Nationalliberale (Folgeauftrag 2 zu v24, Punkt 3, unkritisch, gemessen v223, bricht die feste Prüfung test_richtung, deshalb AUS, an mit KT_AN=zehut_fluegel, Werte S)

Abschnitt Milieus, Flügel. Anfügen „Nationalliberale. In den Milieus Säkulares Zentrum, Säkulare Peripherie, Traditionelle und Russischsprachige je 2 %, bei den Nationalreligiösen 6 % (die übrigen Flügel geben anteilig ab). Lage in Punkten der Achse, Wirtschaft 60 bis 100, Religion −60 bis −20, Sicherheit 70 bis 100, Freiheit −70 bis −30, Nation 70 bis 100, Richtung wirtschaftsliberal, säkular, rechts, liberal, national. Fans des Programms von Zehut (ethnisch begründeter Nationalismus, wirtschaftsliberal, weniger Macht für das Rabbinat), die Zehut wegen des Programms wählen und die das Cannabis nicht stört.“

Warum. Entscheidung von Pascal zu CL (Folgeauftrag 2 zu v24), das Modell soll die Fangruppen abbilden, das Thema kommt nur obendrauf. Größe aus den amtlichen Ergebnissen April 2019 (uebergabe/diag/echt/zehut_orte.py, 744 jüdische Orte ab 300 Stimmen, Regression nach Stimmen gewogen). Zehut je Wähler etwa 2,4 % bei den übrigen Juden, etwa 10 % bei Wählern der nationalreligiösen Listen, 0,7 % bei den Haredim. Nach Orten gestaffelt 2,3 % (unter 5 % nationalreligiöse Listen), 3,5 % (5 bis 15), 4,6 % (15 bis 30), 6,0 % (ab 30). Nach dem Anteil von Yisrael Beiteinu nur 2,8 bis 3,2 %. Die Flügel sind etwas kleiner als die Raten, weil das Thema und die übrigen Wähler den Rest bringen. Neue Eichung des Wahltags, weil die Flügel schon 2015 wählen (dann Likud, Jüdisches Heim, Yisrael Beiteinu). Code kern/waehler.py (ZEHUT_FL), als letzter Flügel angehängt, Bindung nach 173.

## 219 Nachtrag, gemessen und wieder aus

Gemessen v219 gegen v218. Kulanu 2019a Mitte 8 Sitze (v218 7, echt 4), frühe Wahlen bis Mitte 2018 bei Block ab 61 13 von 29 (v218 8), nicht im Band 12 (v218 8). Die Eichung gleicht die Änderung am Grundwert 2015 aus, der Ausgangswert klingt ab, Kulanu steht danach wieder bei etwa 10 %. 219 ist aus, an mit KT_AN=fluegel_s. Kein Doc-Text.

## 224 (vorher Frage DU) Der Verhandler gibt nur zu, was ihn nicht unter seine beste andere Option bringt (Entscheidung von Pascal im Folgeauftrag zu v25, ja, IM STANDARD, Messschalter KT_AUS=gegen_alternative)

Abschnitt Koalitionsverhandlung, nach der Tabelle Summe und Antwort. Anfügen „Der Computer als Verhandler gibt ein Gegenangebot nur zu, wenn seine eigene Summe danach nicht unter der seiner besten anderen Option liegt, bei der in der Sondierung alle ja gesagt haben (nachgeben, ablehnen oder andere Option). Vorher reichte eine Summe ab 0.“

Warum. Gemessen v217, in 12 von 36 Läufen ist die Startregierung 2015 Likud, Kulanu, Jüdisches Heim, Shas und Yisrael Beiteinu mit Rotation, Lieberman ab März 2017 Ministerpräsident. In der Sondierung (Lauf 0) brachte dem Likud die Option mit UTJ 1,9 und die mit Yisrael Beiteinu 9,0, alle sagten ja. In der Verhandlung gab der Likud Yisrael Beiteinu die Rotation (für den Egoisten minus 60), weil seine Summe danach noch über 0 lag. Nach dem Wechsel stimmt der Likud als Partner mit Neuwahlanreiz 30 gegen die Bestätigung, 7 der 8 frühen Wahlen in v217. Code kern/vt/vtest.py (zugestehen, _alt_wert).

## Frage DX, Fans des Chefs von Zehut als Bindung im Flügel Nationalliberale (Folgeauftrag 2 zu v24, Punkt 4, Vorschlag, Standard aus, an mit KT_AN=zehut_fans, Stärke KT_ZEHUT_FANS, Wert S)

Abschnitt Wählermodell, Bindung je Milieu und Flügel. Anfügen „Zehut, Flügel Nationalliberale in allen Milieus, in denen es ihn gibt, Bindung 1,0 (Fans von Feiglin), übrige Flügel 0.“

Warum. Feiglin geht mit Bekanntheit 55 und Ansehen 35 in die Wahl, sein Beitrag ist in jedem Milieu negativ (Pragmatische −0,06 bis −0,28 Nutzen), auch bei den Nationalreligiösen, weil der Bonus für einen Kandidaten aus dem eigenen Milieu (zeta) auf 0 steht. Seine Fans verschwinden im Mittel des Ansehens. Vorbild, Feiglin holte 2012 in der Vorwahl um den Vorsitz des Likud etwa ein Viertel. Gemessen, Probe Ende 2015 (Lauf 5) Zehut 0,95 auf 1,42 % mit Bindung 1,0. Am Wahltag (kurze Läufe bis Ende 2019) bleibt davon wenig, weil Zehut unter der Hürde steht und Sammlung und Hürde die Fans zum Likud zurückholen. Code kern/spiel.py (_zehut).

## 223 Nachtrag, gemessen und wieder aus

Gemessen v223 gegen v222. Zehut an der ersten Wahl 1,90 % (v222 1,95), die Flügel wählen am Wahltag überwiegend Likud und Jüdisches Heim. Die feste Prüfung test_richtung wird rot. Sie nimmt bei den Traditionellen den letzten Flügel als äußeren Flügel und findet dort das Jüdische Heim nicht vorn, dazu verschiebt sich bei den prinzipientreuen Nationalreligiösen die Reihenfolge (Jüdisches Heim 40,1, Likud 27,8, Tkuma 23,4). Feste Prüfungen werden nicht gelockert, 223 ist aus. Mit 223 aus gilt wieder die Eichung des Wahltags für 214 und 215 (uebergabe/daten/eich/eich_wahltag_fuer_214_215_v1.json). Feste Tests am Standard ohne 223 alle grün.

## Entscheidungen von Pascal im Folgeauftrag zu v25 (9. Dezember 2026)

- DU ja, in den Standard (Doc „der Computer nimmt die beste nach Wert“). Die wenigen Rotationen danach sind ein Folgefehler, zerlegen.
- DS nicht als neues Kerninteresse. Die Regel Gegnerschaft im Abschnitt Prioritäten gilt im Spiel (225).
- DR nein, Likud bleibt bei Religion und Staat bei +20. Stattdessen die Spanne der Säkularen Peripherie (−60 bis −10) an Umfragen prüfen.
- DZ ja, in den Standard.
- DY, Anteil der Themenwähler 0,10, ohne DX.
- DX in dieser Form nicht. Fans des Chefs über Bekanntheit und Beliebtheit (REL_MIL zum eigenen Milieu, zeta) prüfen.
- DT bleibt aus, Problemliste. Der Effekt bei Bargsted und Kedar ist nur als je nach Partei verschieden belegt.
- Doc-Tabellen der Positionen, Otzma nach dem Text berichtigen, Yachad nachtragen.

## 225 Gegnerschaft gilt im Spiel (DS, Entscheidung von Pascal im Folgeauftrag zu v25, Abgleich Code an Doc, IM STANDARD, Messschalter KT_AUS=gegnerschaft)

Kein neuer Doc-Text, die Regel steht im Abschnitt Prioritäten („So kommt bei Yesh Atid und Yisrael Beiteinu der Wehrdienst nach vorn“). Im Code wirkte sie nur mit dem Zusatz --gegner in der Kommandozeile, die Prioritäten der Startfraktionen und die Aufrufe aus kern/gesetze.py liefen ohne ihn. Code kern/vt/abgeleitet.py (_GEGNER_AN). Mit 225 stehen bei Yisrael Beiteinu und Yesh Atid der Wehrdienst der Ultraorthodoxen an erster Stelle, bei Likud und Jüdischem Heim der Zivildienst für arabische Bürger an zweiter.

## 228 Doc-Tabellen der Positionen nach dem Text berichtigt, Yachad nachgetragen (Entscheidung von Pascal im Folgeauftrag zu v25, Punkt 8, nur Doc, Code unverändert)

Abschnitt Positionen auf der Achse Religion und Staat. Suchen „| Otzma | +65 | seit der Trennung von Yachad +55, mehr Religion im Staat. Yishais ultraorthodoxe Wähler gehören jetzt zu Yachad (Religion +80) |“. Ersetzen „| Otzma | +80 | Staat nach der Halacha, mindestens so hoch wie Tkuma (+75). Von den Ultraorthodoxen trennen sie Nation (Otzma 100, UTJ 50, Shas 55) und Sicherheit, nicht die Religion (seit 6. Dezember 2026, vorher +65, siehe 80a) |“. Dazu nach der Zeile Tkuma einfügen „| Yachad | +80 | Klientelpartei der Ultraorthodoxen und Traditionellen um Yishai, Haltungen wie Shas |“.

Abschnitt Positionen auf der Achse Wirtschaft. Suchen „| Otzma | −20 | seit der Trennung von Yachad +10, Yishais soziales Profil gehört jetzt zu Yachad (Wirtschaft −40) |“. Ersetzen „| Otzma | +10 | seit der Trennung von Yachad, Yishais soziales Profil gehört jetzt zu Yachad (Wirtschaft −40), vorher −20 |“. Dazu an passender Stelle einfügen „| Yachad | −40 | soziales Profil Yishais wie Shas |“.

Abschnitte Positionen auf den Achsen Sicherheit, Nation und Freiheit und Ordnung. Je eine Zeile Yachad einfügen, „| Yachad | +80 |“ (Sicherheit), „| Yachad | +75 |“ (Nation), „| Yachad | +55 |“ (Freiheit und Ordnung), Begründung jeweils „wie in der Liste der Parteien (gemeinsame Liste mit Otzma 2015, Werte S)“.

Warum. Abgleich mit uebergabe/diag/positionen_abgleich.py (Bericht v25). Die Spalte Wert bei Otzma war veraltet, der Text daneben und die Daten (daten/daten_2015.json, daten/daten.json) stehen auf den neuen Werten. Yachad fehlte in den Tabellen, die Werte stehen in der Liste der Parteien des Docs und in den Daten.

## 229 Anteil der Themenwähler 0,10 (DY, Entscheidung von Pascal im Folgeauftrag zu v25, IM STANDARD, Wert S)

Abschnitt Themen, Themenpartei (CL). Suchen „20 % der Pragmatischen, 10 % der Prinzipientreuen und 5 % der Kompromisslosen“. Ersetzen „10 % der Pragmatischen, 5 % der Prinzipientreuen und 2,5 % der Kompromisslosen“. Warum, lieber 1 % richtig verteilt als 2,7 % falsch verteilt (Entscheidung). Kurze Läufe zeigten mit 0,10 Zehut bei etwa 1,1 % im Land und 5 % bei den Russischsprachigen und in der Peripherie. Code kern/themen.py (THEMA_ANTEIL, KT_THEMA_ANTEIL für Messungen).

## 230 Regieren polarisiert, Beliebtheit des Regierungschefs je Milieu (Folgeauftrag 2 zu v25, Punkt 2, Entscheidung von Pascal, Werte S, Messschalter KT_AUS=beliebtheit_milieu, Einzelmessung folgt)

Abschnitt Beliebtheit, Anlässe. Suchen „der Milieus im Schnitt (nach Größe gewichtet)“. Ersetzen „jedes Milieus für sich, die Beliebtheit des Ministerpräsidenten in diesem Milieu steigt um 1, wenn die Laune des Milieus mit der Regierung seit dem letzten Vergleich um 2 gestiegen ist, und sinkt um 1, wenn sie um 2 gefallen ist“. Zeile Abnutzung, ersetzen durch „je Milieu, in dem gegen das Milieu regiert wird (Laune unter 0), je volles Jahr im Amt −1 im Ruhewert dieses Milieus, höchstens 10. Wo die Regierung liefert, was das Milieu will, gibt es keine Abnutzung. Ohne Amt kehrt sie um 1 je Jahr zurück“. Anfügen „Die Beliebtheit je Milieu ist der Landeswert plus 10 mal Verhältnis zum Milieu des Kandidaten plus dieser Versatz. Für den Versatz gelten dieselben Regeln wie für den Landeswert (ein Viertel jedes Stoßes in den Ruhewert, Rückkehr 5 % je 4 Wochen).“

Warum. Entscheidung von Pascal, Regieren wird weder belohnt noch bestraft, es polarisiert. Vorher verschoben Regierungsbilanz und Abnutzung den Landeswert, Netanyahu sank auch bei den Traditionellen, wenn sich das Säkulare Zentrum ärgerte, und verlor bis 2025 überall 10 Punkte. Keine Sonderregel für den Likud. Code kern/beliebtheit.py (stoss_milieu, _laune_milieu), kern/modell.py (BEL_OFF).

## Frage EB, Abzug −10 bei einer Koalition mit einem verhassten Partner nur in den Milieus, die ihn hassen (Folgeauftrag 2 zu v25, Punkt 2, gebaut hinter Schalter, Standard aus, an mit KT_AN=verhasst_milieu, Auslöser wie bisher, Code kern/beliebtheit.py koalition_verhasst)

Heute (kern/beliebtheit.py, koalition_verhasst) verliert der Chef 10 Punkte im Landeswert, wenn eines seiner Zielmilieus ein Zielmilieu des Partners mit −2 sieht. Vorschlag, derselbe Grundsatz wie 230, der Abzug gilt nur in den Milieus, die den Partner mit −2 sehen (über den Versatz je Milieu), in den übrigen nicht. Vorbild Bennett 2021, er verlor bei den Nationalreligiösen und Traditionellen wegen Ra'am, nicht im Säkularen Zentrum.

## Frage EC, Bruch der Bindung nach dem Lager der Wähler (Folgeauftrag 2 zu v25, Punkt 1, Vorschlag, Standard aus, an mit KT_AN=bruch_waehlerlager)

Zu 207. Suchen „der Ärger der Wähler beim Eintritt in eine Regierung des anderen Lagers“ in der Liste der Stellen, die das politische Lager nutzen, und dort streichen. Anfügen „Für den Bruch der Bindung beim Eintritt in eine Regierung des anderen Lagers zählt das Lager der Wählerschaften (Verhältnis mindestens 0), weil die Bindung eine Sache der Wähler ist.“ Warum, gemessen v229 gegen v235, mit 207 bricht die Bindung des Likud je 36 Läufe 61 mal, ohne 207 3 mal, der Likud hat 2022 und 2026 6 bis 7 Sitze weniger. Code kern/milieus.py (bruch_regierung, _BRUCH_WL).

## Frage ED, Themenhoheit bei Sicherheit über den Bonus für das Amt (Folgeauftrag 2 zu v25, Punkt 3, Vorschlag, ändert den Satz „Eine eigene Kompetenz für Sicherheit gibt es weiterhin nicht“, Standard aus, an mit KT_AN=themenhoheit, Werte S)

Abschnitt Sicherheit. Suchen „Eine eigene Kompetenz für Sicherheit gibt es weiterhin nicht“. Ersetzen „Eine eigene Kompetenz je Partei gibt es nicht. Je größer die Bedrohung und je stärker ein Milieu Sicherheit gewichtet, desto mehr zählt dort die Frage, wer das Land führen soll. Der Bonus für das Amt wächst je Gruppe um 1,0 mal Bedrohung mal Gewicht der Sicherheit durch 30, Bedrohung ist die Sicherheitslage über dem Stand 2015, auf 0 bis 1 gestreckt.“ Quellen Petrocik 1996 (American Journal of Political Science, Themenhoheit), Berrebi und Klor 2008 (American Political Science Review, Terror stärkt den rechten Block), Getmansky und Zeitzoff 2014 (American Political Science Review, Raketenreichweite und rechte Stimmen). Code kern/waehler.py (THEMENHOHEIT, _th_faktor).

## 226 Verdruss im Wert einer gemeinsamen Liste (DZ, Entscheidung von Pascal im Folgeauftrag zu v25, ja, Abgleich Code an Doc, Messschalter KT_AUS=dz_verdruss)

Kein neuer Text. Das Doc verlangt es schon, Abschnitt Summe eines Bündnisses, Zeile Sitze, „zuzüglich der Wirkung auf den Verdruss (siehe Verdruss)“. Der Code rechnete die Sitze einer gemeinsamen Liste ohne sie. Jetzt rechnet kern/listenereignis.py (_verdruss_delta, _beteiligung_wie) für jede geprüfte Aufstellung den Verdruss nach den Zeilen Zerfall (plus 30 mal Anteil der alten Liste im Milieu) und Vereinigung (minus 15 mal gemeinsamer Anteil) aus dem Abschnitt Verdruss, daraus die Beteiligung je Milieu, und danach die Stimmen. Der echte Verdruss entsteht weiter erst beim Ereignis Listen.

## 227 Kandidat im eigenen Milieu, Verhältnis +2 (DX a, Folgeauftrag zu v25, Behebung eines Versehens, gemessen v241 und v243, kippt die Prüfung des Blocks der Startwahl, deshalb AUS, an mit KT_AN=rel_eigen und der Eichung uebergabe/daten/eich/eich_wahltag_fuer_227_v1.json, Frage)

Abschnitt Verhältnisse der Milieus, Tabelle. Anfügen unter der Tabelle „Zum eigenen Milieu gilt überall +2.“ Warum, die Regel Kandidatenorientierung rechnet plus 10 mal Verhältnis zum Milieu des Kandidaten, die Tabelle lässt das eigene Feld leer, der Code las dort 0 (daten/daten.json, REL). Die Verhandlung rechnet das eigene Milieu schon mit 2 (kern/waehler.py). Mit 0 hatte ein Kandidat zu Hause keinen Vorteil gegenüber einem Milieu mit Verhältnis 0. Code kern/modell.py (_rel_kand).

## Frage EA, Wert für „Einer von uns“ (DX b, Folgeauftrag zu v25, Standard bleibt der Wert der Eichung, Messung mit KT_ZETA)

Das Doc (Kandidatenorientierung) nennt +0,4. In daten/final_v2.json steht zeta 0 aus dem frühen Rechentest, ohne Begründung in doc_aenderungen. Die Regel wirkt damit im Spiel nicht. Messung mit 0,4 und eigener Eichung folgt, Ergebnis im Bericht v26.

## 231 Aufbau der Hamas 0,05 je Woche (Folgeauftrag zu v25, neue Eichung eines geeichten Werts, unkritisch, gemessen v246, kippt die Prüfung der Startwahl, deshalb AUS, Messwert KT_HAMAS_A=0.05, Frage)

Abschnitt Zwischenfälle und Überfall (Text aus 159). Suchen „Die Hamas rüstet mit 0,065 je Woche auf statt mit 0,12 (S, geeicht)“. Ersetzen „Die Hamas rüstet mit 0,05 je Woche auf statt mit 0,12 (S, geeicht)“. Warum, der Wert war so geeicht, dass die Hamas die Sollstärke um 2021 erreicht und der Überfall um 2023 kommt. Mit dem heutigen Stand (v238) erreichte sie die Sollstärke 2019 und 2020, der Überfall kam in 27 von 29 Fällen 2021 und 2022. Proben mit je 16 Läufen bis Mitte 2024, mit 0,055 Sollstärke meist 2020 und Überfall 2022 und 2023, mit 0,045 Sollstärke 2021 bis 2022 und Überfall erst ab 2023. Echt begann die Planung nach dem Mai 2021, Überfall Oktober 2023. Rohdaten der Proben in uebergabe/daten/hamas_probe.

## Entscheidungen von Pascal im Folgeauftrag zu v26 (9. Dezember 2026, 21:53 Uhr)

EC ja (Bindungsbruch nach dem Lager der Wähler, Verhandlung behält das politische Lager). 231 ja (Hamas 0,05, zusammen mit EC). Rand nein, die Prüfung der Wahlabsicht bleibt eine Woche nach der Startwahl, feste Prüfungen werden nicht verschoben, umgemessen oder gelockert. 227 ja, im Paket mit EC und 231 zu messen, kippt der Block der Startwahl, über die Eichung lösen, sonst aus. EA, zeta bleibt 0, das Doc bekommt 0. EB ja, in den Standard. ED nein, in die Problemliste.

## 232 (vorher Frage EC) Bruch der Bindung nach dem Lager der Wähler (Entscheidung von Pascal im Folgeauftrag zu v26, IM STANDARD, Messschalter KT_AUS=bruch_waehlerlager)

Text wie unter Frage EC. Code kern/milieus.py (bruch_regierung, _BRUCH_WL).

## 233 (vorher Frage EB) Abzug für eine Koalition mit einem verhassten Partner nur in den Milieus, die ihn hassen (Entscheidung von Pascal im Folgeauftrag zu v26, IM STANDARD, Messschalter KT_AUS=verhasst_milieu)

Abschnitt Beliebtheit, Zeile zur Koalition mit einer verhassten Partei. Anfügen „Der Abzug von 10 gilt nur in den Milieus, die ein Zielmilieu des Partners mit −2 sehen, als Versatz der Beliebtheit je Milieu wie beim Regieren (230). Der Auslöser bleibt, ein Zielmilieu des Chefs sieht ein Zielmilieu des Partners mit −2.“ Code kern/beliebtheit.py (koalition_verhasst).

## 234 (vorher Frage EA) „Einer von uns“ 0 statt +0,4 (Entscheidung von Pascal im Folgeauftrag zu v26, Doc an die Eichung)

Abschnitt Wahlentscheidung, Zeile Kandidatenorientierung. Suchen „„Einer von uns“ (+0,4) gilt voll“. Ersetzen „„Einer von uns“ (0, geeicht, Wert der Eichung in daten/final_v2.json) gilt voll“. Warum, die Eichung ist der Maßstab. Gemessen mit 0,4 und eigener Eichung (v242), Feiglin gewinnt nichts, zwei Kennzahlen mehr außerhalb des Bands. Code unverändert (zeta 0), KT_ZETA bleibt als Messwert.

## 231 Nachtrag (Entscheidung von Pascal im Folgeauftrag zu v26, ja, IM STANDARD 0,05, Messwert KT_HAMAS_A)

Text wie unter 231. Eichung des Wahltags bleibt die von 214 und 215.

## 227 Nachtrag (Entscheidung von Pascal im Folgeauftrag zu v26, ja im Paket, gemessen v249, bleibt AUS, Problemliste)

Im Paket mit 231, 232 und 233 und eigener Eichung (drei Runden, uebergabe/daten/eich/eich_wahltag_fuer_paket_v27_v1.json) kippt der Block der Startwahl wieder (63 in 3 Läufen) und die feste Prüfung test_richtung wird rot (kompromisslose Nationalreligiöse, Jüdisches Heim 46 vor Tkuma 34, Bennett bekommt im eigenen Milieu +20). Die Prüfung rechnet ohne Ausgangswert, die Eichung löst das nicht. Nach der Entscheidung bleibt 227 aus (an mit KT_AN=rel_eigen). Kein Doc-Text.

## Frage ED Nachtrag (Entscheidung von Pascal im Folgeauftrag zu v26, nein, bleibt aus, Problemliste)

## Frage EE, Haftung für das eigene Versprechen (Folgeauftrag zu v26, Punkt 2 c, neuer Mechanismus, Standard aus, an mit KT_AN=versprechen_haftung, Stärke KT_VERS_PUNKTE, Wert S)

Abschnitt Laune und Tempo, Tabelle der Auslöser, neue Zeile hinter „schlechte Kennzahl im Bereich eines Ressorts“. „schlechte Kennzahl, die eine Regierungspartei zu ihrem Versprechen gemacht hat (eines ihrer Prioritätsgesetze verbessert sie) | Stärke mal Verschlechterung des Drucks seit dem Eintritt in die Regierung mal Gewicht der Kennzahl im Milieu | Ergebnis | diese Partei, wie der Halter des ganzen Ressorts“. Warum, Kulanu verliert im Spiel für die Wohnkosten praktisch nichts (Haftung etwa 0,1 Punkte, weil Kulanu Bau nie hält und nur ein Drittel über Finanzen trägt), echt scheiterte Kahlon an seinem Hauptversprechen und Kulanu fiel von 7,5 auf 3,5 %. Code kern/milieus.py (versprechen_haftung).

## 235 Abgang aus Rechnung bei der letzten Prüfung vor dem Ereignis Listen (Folgeauftrag zu v26, Punkt 3, Behebung eines Fehlers, IM STANDARD, Schalter KT_AUS=richtung_letzte)

Kein neuer Text. Das Doc (192) sagt, wer einen Neuheitsbonus hätte und aus Rechnung geht, geht in den letzten 2 Wochen vor dem Ereignis Listen. Der Streit um die Richtung wird aber nur alle 4 Wochen geprüft (Abschnitt Abspaltung). Fiel eine Prüfung knapp vor die 2 Wochen, kam die nächste erst nach dem Ereignis Listen, und der Abgang fand nie statt. Gemessen Lauf 3, Prüfungen am 1. Juli 2019 (2,1 Wochen vor dem Ereignis Listen) und danach erst nach dem Stichtag, Bennett blieb im Jüdischen Heim. Im Verlaufstest v252 gab es die Partei Bennett an der ersten Wahl 2019 nur in 2 von 36 Läufen, das Doc nennt die Abspaltung der Neuen Rechten als erwartete Richtung (Abschluss). Jetzt geht er bei der letzten Prüfung vor dem Ereignis Listen, also höchstens 4 Wochen vorher. Code kern/parteien.py (richtung).

## Frage EE Nachtrag (Entscheidung von Pascal im Folgeauftrag zu v27, nein, bleibt aus, Problemliste)

Begründung von Pascal. Die Haftung für das Ressort rechnet mit 15, EE sollte wie der Halter des ganzen Ressorts wirken, rechnete aber mit 400. Das ist ein Drehknopf bis zum Treffer an Kulanu, keine gleiche Regel. Dazu verfehlt EE das Ziel, die Wähler von Kulanu gehen zum Likud, echt verlor Kulanu 2019 vor allem an Blau-Weiß.

## 227 Nachtrag 2 (Folgeauftrag zu v27, Schritt 3, bleibt AUS)

Die Begründung „Versehen“ war falsch. Das Doc hat für das eigene Milieu die Regel „Einer von uns“ (Kandidatenorientierung, gilt voll im Heimatmilieu), die Tabelle der Verhältnisse lässt das eigene Feld deshalb leer, und mit 234 steht „Einer von uns“ nach der Eichung auf 0. 227 würde den Aufschlag im eigenen Milieu über das Verhältnis wieder einführen. Warum Bennett mehr davon hat als Ariel, die Formel rechnet (Ansehen minus 50) mal Bekanntheit, Bennett hat 90, Ariel 55. Werte gegen Quellen geprüft (Jerusalem Post 2016). Kein Text im Doc, 227 bleibt aus.

## Frage EH, Platz 1 hat einen eigenen Wert für den Chef einer gemeinsamen Liste (Folgeauftrag zu v27, Schritt 2, neuer Mechanismus, Standard aus, an mit KT_AN=platz1_wert, Wert S)

Abschnitt Summe eines Bündnisses, Zeile Spitze. Anfügen „Wer die Liste führt, rechnet dazu den Zuwachs seiner Chance, mit der Liste die größte zu werden, gegen allein, mal 20 mal Ämtergewicht, beim Egoisten dreifach. Beim Gegenangebot um die Spitze wechselt dieser Wert mit.“ Warum, die Liste Gantz mit Yesh Atid scheitert, weil für Gantz nur die Chance zu regieren zählt und die ist für Mitte-links ohne die arabischen Parteien 0. Das Doc nennt Blau-Weiß 2019 als Liste, die die größte werden wollte (Ereignis Listen, gemeinsame Liste mit Fraktion). Code kern/vt/block3.py (summe, Gegenangebot).

## Entscheidungen von Pascal im Folgeauftrag zu v28 (10. Dezember 2026, 03:05 Uhr)

1 Keine Grenze für die Zahl der Parteien, beide Regeln fallen weg (236). 2 Frühere Spitzenleute behalten ihren Höchstwert der Bekanntheit, dazu Quellenprüfung für den Generalstabschef (237). 3 EF, EG und EH bleiben aus, EF ist mit 236 erledigt, 227 bleibt aus.

## 236 Keine Grenze für die Zahl der Parteien (Entscheidung von Pascal im Folgeauftrag zu v28, IM STANDARD, Messschalter KT_AN=partei_grenze)

Abschnitt Dynamisches Parteiensystem. Suchen „- Höchstens 20 Parteien gleichzeitig und pro Legislatur höchstens 1 bis 2 Neugründungen.“ Ersetzen „- Keine feste Grenze für die Zahl der Parteien und der Neugründungen. Schwache Parteien lösen sich über die Auflösung beim Ereignis Listen auf (klar unter der Hürde mit einer Chance zu scheitern ab 80 % und ohne Liste, Anschluss, Fusion oder Verzicht gegen Zusage). Entstehen zu viele Parteien, wird an den Bedingungen für Gründungen geeicht.“ Dazu in Lücke 104 und überall, wo „ab 20 Parteien“ steht (Austritt einzeln statt als Gruppe), die Bedingung streichen. Warum, Sonderregel. Gemessen (Bericht v28), die Grenze verhinderte in 14 von 36 Läufen die Gründung von Gantz vor der ersten Wahl 2019. Code kern/politiker.py (zu_viele_parteien, gruendungen, gruendung_luecke).

## 237 Frühere Spitzenleute behalten ihre Bekanntheit (Entscheidung von Pascal im Folgeauftrag zu v28, IM STANDARD, Messschalter KT_AUS=spitzen_bek)

Abschnitt Bekanntheit und Beliebtheit, hinter „Ein früherer Ministerpräsident mit 99 bleibt so bei mindestens 79, ein früherer Minister mit 80 bei mindestens 64.“ anfügen „Ausnahme sind frühere Inhaber der höchsten Ämter, Ministerpräsident, Präsident, Generalstabschef und die Ressorts Verteidigung, Finanzen und Äußeres. Sie behalten ihren Höchstwert.“ Abschnitt Quereinsteiger, Zeile Generalstabschef, Spalte Bekanntheit, „70 bis 80“ ersetzen durch „85 bis 95 (Ü)“. Zum Start bekommen frühere Generalstabschefs mindestens 90 (Ü). Quellen. Im November 2015 wählten in einer Umfrage von Kanal 2 im Zweikampf 44 % Gantz und 32 % Netanyahu (Jerusalem Post, 21. November 2015). Im Peace Index Ende 2018 nannten 39 % der jüdischen Israelis Gantz als Wunsch für das Amt (IDI). Wer im Zweikampf mit dem Ministerpräsidenten vorn liegt, ist fast allen bekannt, 80 war zu niedrig. In den Daten markiert (Feld spitzenamt) Netanyahu, Ya'alon, Silvan Shalom, Steinitz, Peretz, Lapid, Lieberman, Livni, Ashkenazi, Gantz, Barak, Rivlin, Peres, im Spiel kommt jeder dazu, der eines dieser Ämter bekommt. Code kern/politiker.py (Bekanntheit je Woche, Start), kern/personen.py (BEK Generalstab), daten/politiker_2015.json.

## Berichtigung ohne Nummer zu 192 (10. Dezember 2026)

In 192 suchen „(Halbwertszeit drei Monate, 183)“, ersetzen „(Halbwertszeit sechs Monate, 183 mit Nachtrag)“. Im Code (kern/politiker.py, Kommentar zu 192) „höchstens 10 % des Bonus“ ersetzt durch „höchstens 5 %“, mit sechs Monaten kosten zwei Wochen 0,5 hoch (2 durch 26), also 5 %.

## Berichtigung ohne Nummer, Division durch 0 bei der Summe einer Liste (10. Dezember 2026)

Kein Doc-Text. Im Code (kern/vt/block3.py, summe) teilte der Anteil einer Partei an ihrer Liste durch die Stimmen aller Partner. In v263 (Lauf 9) hatten alle Partner im Wählermodell 0 Stimmen, der Lauf brach ab. Jetzt zählt in diesem Fall jeder Partner gleich (1 durch Zahl der Partner).

## 238 Mitgründer nur, wer nicht selbst gründen kann (Berichtigung, Widerspruch zwischen Doc und Code, IM STANDARD, Schalter KT_AUS=mitgruender_wert)

Abschnitt Gründung durch Parteilose, Zeile Bedingung, hinter „allein oder als Gruppe zusammen“ anfügen „Ein Egoist oder Volkstribun, der selbst gründen kann, geht nicht als Mitgründer mit, er wägt wie bei einem Angebot ab“. Warum. Die Abwägung gilt nach dem Doc für jede Neugründung, und beim Eintritt ohne Angebot hält der Code das schon so (ein Egoist oder Volkstribun, der gründen kann, tritt ohne Angebot nirgends ein). Bei der Gründung als Gruppe (Lücke 38) gingen dagegen alle Parteilosen aus denselben Milieus in der Nähe ohne Abwägung mit. Gemessen v264, Lauf 1 (Einzellauf mit KT_DBG_GRUEND), Barak gründet am 20. Mai 2019 und nimmt Gantz mit, der eine Woche später selbst hätte gründen dürfen (Wert der eigenen Partei 200). Echt gründeten Barak (Demokratisches Israel) und Gantz (Hosen L'Yisrael) 2019 getrennt. Code kern/politiker.py (gruendungen, Mitgründer).

## Entscheidungen von Pascal im Folgeauftrag zu v29 (10. Dezember 2026, 11:17 Uhr)

1 Abwägung bei Gründungen nach dem Doc (239, Widerspruch zwischen Doc und Code). 2 Ereignis Listen 7 Wochen vor der Wahl, Gründung mit Neuheitsbonus bis 8 Wochen davor (240). 3 EI aus, EK in die Problemliste.

## 239 Abwägung bei Gründungen nach dem Doc (Entscheidung von Pascal im Folgeauftrag zu v29, Punkt 1, IM STANDARD nach Messung, Schalter KT_AUS=gruend_abwaegung und KT_AUS=austritt_fenster)

Kein neuer Doc-Text für den Wert, der Code folgt jetzt der Zeile Abwägung (Abschnitt Gründung durch Parteilose). Ergänzungen im Doc, Zeile Abwägung, hinter „mal der Chance, über die Hürde zu kommen“ anfügen „Die Aussicht als Chef rechnet mit den Sitzen, die er am Wahltag erwartet (aus derselben Probeumfrage wie die Hürde), an 61 mal dem Gesamtgewicht von 20 mal der Chance zu regieren, der Chef nimmt ein Amt. Die Chance zu regieren einer neuen Partei ist die der nächsten Partei mit Sitzen, höchstens 0,5 (Ü). Das beste Angebot ist die Summe beim Beitritt mit der Zusage, die ihm die Partei beim Anwerben gäbe, nur von Parteien, die ihn nehmen würden. Ohne Angebot vergleicht er mit 0.“ Zeile Zeitpunkt, anfügen „Austreten, um zu gründen, kann ein Mitglied nur in diesem Fenster. Vorher geht er nur zu einer anderen Partei oder ab dem Groll ohne Alternative (siehe Austritt).“ Code kern/politiker.py (gruend_wert, erwartete_sitze, _chance_reg_neu, bestes_angebot, gegenwert, kann_gruenden, gruendungen, austritte).

## 240 Ereignis Listen 7 Wochen vor der Wahl, Gründung bis 8 Wochen davor (Entscheidung von Pascal im Folgeauftrag zu v29, Punkt 2, IM STANDARD nach Messung, Schalter KT_AUS=listen_7)

Abschnitt Ablauf vor jeder Wahl, Tabelle. Zeile „16 Wochen vor der Wahl | Ereignis Listen …“ ersetzen durch zwei Zeilen in dieser Reihenfolge. „14 Wochen vorher | Stichtag, der Wahlkampf beginnt …“ (Text bleibt, anfügen „Der Wahlkampf beginnt mit den Listen, die gerade gelten. Ändern sie sich danach (Ereignis Listen, Gründung, Auflösung), bekommt jede neue Liste ihre Ausgabengrenze aus den Sitzen ihrer Parteien am Stichtag, eine Partei ohne Sitze am Stichtag zählt als neue Liste. Was ihre Parteien seit dem Stichtag ausgegeben haben, geht davon ab, der Wahlkampfwert der alten Listen geht anteilig mit. Den Vorschuss gibt es nur am Stichtag für Parteien mit Sitzen“). „7 Wochen vor der Wahl | Ereignis Listen …“ (Text wie bisher, anfügen „Echt ist die Frist für die Listen 47 Tage vor der Wahl, im April 2019 am 21. Februar“). Zeile vorgezogene Knessetwahl, „also das Ereignis Listen nach 2 Wochen und der Stichtag nach 4 Wochen“ ersetzen durch „also der Stichtag nach 4 Wochen und das Ereignis Listen nach 11 Wochen“. Unter der Tabelle anfügen „Zum Start ist das Ereignis Listen der Wahl 2015 vorbei (echt Frist am 29. Januar 2015), bis zur Wahl 2015 wird nicht gegründet, geworben oder herausgefordert.“

In 192 „bis 2 Wochen vor dem Ereignis Listen“ ersetzen durch „bis 8 Wochen vor dem Ereignis Listen, etwa 15 Wochen vor der Wahl, wie Gantz (27. Dezember 2018), Bennett (29. Dezember 2018) und Sa'ar (8. Dezember 2020)“.

Mitgezogen. Was am Ereignis Listen hängt, bleibt dort (Auflösung schwacher Parteien, Abrechnung des Verdrusses, Liste und Spitze fest, keine Herausforderung danach, Anwerben in den 26 Wochen davor, Gründungsfenster bis dahin). Erweiterung der Regierung und neue Gesetze enden jetzt am Stichtag (14 Wochen) statt am Ereignis Listen (vorher 16 Wochen). Grund, sonst liefe die Gesetzgebung 9 Wochen länger in den Wahlkampf, und der Stichtag ist echt der Beginn des Wahlkampfs. Die Hochrechnung beim Ereignis Listen rechnet keinen Rest des Bonus für das Amt mehr hoch (AMT_REST 0 statt 0,5), weil die Umfrage im Wahlkampf den Bonus schon voll zeigt. Kommunal bleibt das Ereignis Listen bei 16 Wochen, die Entscheidung gilt für die Knesset (Frage EM). Code kern/politiker.py (LISTEN_WOCHEN, STICHTAG_WOCHEN, GRUEND_SPAET, listen_fest, Herausforderung, Anwerben), kern/spiel.py, kern/wahlkampf.py (listen_abgleichen), kern/koalition.py, kern/vt/block3.py (AMT_REST).

## Sammelentscheidung vom 10. Dezember 2026 (Folgeauftrag 2 zu v29, Punkt 2, Pascal)

Nach der Prüfung Doc gegen Code v1 (uebergabe/Pruefung Doc gegen Code v1.md, Stand 7587381) gilt alles mit Urteil 3, was an diesem Tag im Standard läuft, als entschieden. Die offenen Überschriften der folgenden Einträge lauten damit „entschieden (Sammelentscheidung vom 10. Dezember 2026)“, Werte und Regeln bleiben wie im Standard.

| Zeile der Prüfung | Eintrag in doc_aenderungen | Inhalt |
| --- | --- | --- |
| 7 | 41, 50 | fremd ist auch, wer der andere Kandidat ist oder ihm nach Beziehungswert näher steht (Regierungswille, Abzug bei Anklage) |
| 9 | 65, 74 | Flügel je Milieu, Bindung je Anteil und Flügel (Zelle) |
| 11 | 67 Punkt 1 | 10 Punkte Spielraum an den Rändern der Spanne bei der Gründung durch Parteilose |
| 12 | ohne Eintrag (Befund 98) | Innere Spannung nur aus frischem Ärger der letzten 3 Monate, bei arabischen Bürgern der Anstieg der Bedrohung (0,5 je Punkt). Doc-Text, Abschnitt Innere Spannung, „Bei arabischen Bürgern kommt die Bedrohung aus Judäa und Samaria minus 35 dazu“ ersetzen durch „Es zählt der Ärger der letzten 3 Monate. Bei arabischen Bürgern kommt der Anstieg der Bedrohung aus Judäa und Samaria dazu, 0,5 je Punkt (S)“ |
| 13 | 60 | eine Anschlagswelle stapelt sich auch in der Sicherheitslage nicht |
| 14 | 45 | Stimmen für eine gescheiterte Liste bauen keine Bindung auf |
| 15 | 35 | Messfehler der Wirksamkeit 1,6 statt 1 Punkt |
| 16 | 31 | Bewegung je Partei aus ihren öffentlichen Umfragen |
| 17 | 61 | Gegenangebote nur so hoch wie nötig |
| 18 | 56 | beim Verzicht gegen Zusage rechnet der Gebende mit |
| 19 | 138 | Verlust im Neuwahlanreiz mit dem Wunschwert der Ressorts |
| 20 | 117 | Groll der Gruppen gegen Tolerierer |
| 21 | 77 | Flügel verschieben sich |
| 22 | 34 | Austritt, wer gründen kann, wägt die Alternative gegen die eigene Partei ab (seit 239 gegen den Wert der eigenen Partei nach dem Doc) |
| 23 | 155 | Ruhewert Lapid 60. Steht jetzt in den Startdaten (daten/politiker_2015.json, Feld ruhe, ebenso Lieberman 65), im Code nur noch der Messwert KT_LAPID. Doc-Text, Startdaten Personen 2015, Spalte Ruhewert, Lapid 60, Lieberman 65 |
| 25 | ohne Eintrag (Lücke 124) | Rauswurf jede Woche geprüft, die Chance je 4 Wochen umgerechnet |
| 26 | ohne Eintrag | Neugründung aus einem Milieu, Typ Personen nur ab Bekanntheit 60, sonst Protest (S) |
| 28 | 116 Punkt T | Groll gegen den Chef nach einer verlorenen Herausforderung führt allein nicht zum Austritt |
| 29 | 139 zweiter Satz | der Entschluss zur Gründung verteilt sich auf die Wochen bis zum Ereignis Listen |
| 30 | ohne Eintrag | Werte aus dem Verhandlungstest, 5 % je Stufe Abneigung (ALPHA), Konsensgesetze ab 75 % der Sitze, Groll der Übergangenen im Test |
| 32 | 75, 232 | Tolerierer brechen mit halber Stärke, ihre Sitze zählen in der Mehrheit der übrigen Partner voll |

Ausgenommen und eigens behandelt (Folgeauftrag 2 zu v29, Punkt 3). Zeile 27 (Tkuma, 62 gilt), Zeile 8 (68, wird zerlegt), Zeile 6 (43, Rettung an der Hürde, wird gemessen), Zeile 5 (33, Bonus für das Amt zwischen den Wahlen), Zeile 31 (169, Typ von Marzel und Gopstein), Zeilen 3 und 4 (Schwelle der Bekanntheit, Chance der Gründung nach Wert, Eintrag 39 und 123, entschieden in 239 d).

## 243 Gedachte Listen verändern das Wählermodell nicht (Berichtigung ohne Doc-Text, IM STANDARD nach Messung, Schalter KT_AUS=teilung_rein)

Kein Doc-Text. Die Teilung ähnlicher Parteien (Doc Neue und ähnliche Parteien) rechnet mit den Anteilen der letzten Rechnung des Wählermodells. Rechnungen mit gedachten Listen (Wert einer gemeinsamen Liste beim Ereignis Listen und bei Bündnissen, Stärke der Parteien mit getrennten Listen) überschrieben diesen Stand, die nächste echte Umfrage rechnete dann mit den Anteilen einer Liste, die es nicht gab (Probe Lauf 2, September 2016, bis 0,2 Punkte). Damit hing der Verlauf davon ab, wie viele Listen gedacht wurden. Jetzt bleibt nach jeder gedachten Rechnung der Stand der letzten echten. Geprüft, Lauf 3 mit und ohne Vorprüfung der Bündnisse genau gleich. Code kern/listenereignis.py (_modell_faktor, partei_anteile).

## 241 Übergangen nur bei der Bildung einer Regierung oder beim Verlust des Amts (Berichtigung, Widerspruch zwischen Doc und Code, IM STANDARD, Schalter KT_AUS=uebergangen_neu)

Kein neuer Doc-Text, der Code folgt jetzt Abschnitt Übergangen, Zeile Vergabe („Minister werden nie entlassen. Umgebildet wird nur bei einer Nachverhandlung, und wer dabei sein Amt verliert, obwohl er nach Rang noch Anspruch hätte, ist übergangen“). Vorher bekam bei jeder Vergabe (Erweiterung, Nachverhandlung, Austritt eines Partners, Rotation) jeder ohne Amt mit Anspruch erneut +30, der Groll summierte sich (Lauf 1, Erweiterung Oktober 2015, Regev und Danon Groll 100 und Austritt). Code kern/politiker.py (aemter, Parameter neu), kern/spiel.py.

## 242 Urteil 2 aus der Prüfung Doc gegen Code v1 (Folgeauftrag 2 zu v29, Punkt 1, Widerspruch zwischen Doc und Code, IM STANDARD)

a (Zeile 1). Die Verhandlungsregeln aus dem Doc gelten in jeder Verhandlung. Die Wochenschritte der Koalition (Nachverhandlung, Erweiterung, Rauswurf, Misstrauen, Neuwahlanreiz) und die Prüfung, ob jemand eine neue Regierung gleich sprengen würde, laufen mit derselben Kommandozeile wie die Regierungsbildung (REGELN). Kein Doc-Text. Code kern/koalition.py (_mit_regeln an woche und wuerde_sprengen). Schalter KT_AUS=regeln_immer.

b (Zeile 2). Chance zu regieren nach dem Doc (Summe beim Beitritt, Zeile Chance zu regieren). Doc-Text dort anfügen „Erste Wahl eines Kandidaten sind die Parteien, die nach der öffentlichen Schätzung (wie bei der erwarteten Koalition, 68) eher in seine Regierung gehen als nicht (Ü). Messfehler und Bewegung bis zur Wahl wie bei der Hürde. Im Neuwahlanreiz rechnet jede Partei mit ihren eigenen erwarteten Sitzen, die Chance auf das Amt mit derselben Rechnung für ihre eigene erste Wahl. Nach einer Wahl, solange keine Regierung steht, zählen die Sitze aus dem Ergebnis (Ü statt der echten Empfehlungen).“ Gilt beim Anwerben, beim Beitritt, bei Gründungen (Aussicht als Chef aus 239, eine neue Partei rechnet wie die nächste Partei mit Sitzen) und im Neuwahlanreiz. Code kern/politiker.py (chance_regieren, chance_kandidat, sitze_fraktionen, _chance_reg, _chance_reg_neu), kern/koalition.py (neuwahlanreiz). Schalter KT_AUS=chance_umfrage.

c (Zeile 10). Neue Fraktionen bekommen Bedingungen, Wünsche und Prioritäten mit denselben Regeln wie die Fraktionen zum Start, also zwei Bedingungen. Kein Doc-Text. Code kern/regierung.py (neue_fraktion, mit_regeln), kern/listenereignis.py (_fraktion_fuer). Schalter KT_AUS=bed_zwei.

d (Zeile 24). Lücke für Neugründungen aus einem Milieu nach dem Doc, je Milieu und Anteil die Wähler mit ihrer Beteiligung gegen alle Wähler in Sitzen, nahe Gruppen je Milieu und Anteil über die Schmerzgrenzen (Mitte der einen Gruppe in den Schmerzgrenzen der anderen, Kern- und Nebenachsen nach Anteil, beide Richtungen). Der Boykott war schon draußen (keine Gruppe im Wählermodell). Kein Doc-Text. Code kern/politiker.py (luecke, nahe_gruppen, _in_schmerz, gruendung_luecke). Schalter KT_AUS=luecke_doc.

Tkuma (Folgeauftrag 2 zu v29, Punkt 3a). Startwerte für die Listenbildung 2015 nach 62 (entschieden am 6. Dezember 2026, Umfrage Dezember 2014 mal Wähleranteil) sind gebaut (KT_TKUMA_62=1), aber nicht im Standard. Mit 62 wird die feste Prüfung test_listen_2015 rot (v282, Tkuma in 60 von 300 Fällen ohne das Jüdische Heim). Eine Eichung, die das behebt, ohne die Prüfung zu lockern, gibt es nicht (geprüft der Listenschlüssel von 2013 als Angebot der alten Liste, danach 138 von 300 ohne Tkuma). Frage EQ im Bericht v30. Code kern/vt/block3.py.

## 244 Wer Wahlen zur Knesset ablehnt, gründet auch über die Abwägung keine Partei (Berichtigung, Widerspruch zwischen Doc und Code, IM STANDARD, gemessen v291, feste Tests grün, Schalter KT_AUS=knesset_nein wie bei 163)

Kein neuer Doc-Text, der Code folgt 163 („tritt keiner Partei bei, lässt sich nicht anwerben und gründet keine Partei“). Die Sperre stand nur in kann_gruenden und parteilos_gruendbar, nicht in der Schleife der Gründung durch Parteilose, nicht in der Gründung für eine Lücke (Kandidaten ab Bekanntheit 40) und nicht bei den Mitgründern. Vor 239 blieb Raed Salah trotzdem draußen, weil sein Wert unter dem alten Bezugswert lag. Mit der Abwägung nach dem Doc (Nähe 20 mal Inhaltsgewicht des Überzeugten) gründete er in 32 von 36 Läufen die Partei Salah (v287), mit Schwelle 60 nie (v288, Bekanntheit 55). Code kern/politiker.py (gruendungen, Gründung für eine Lücke, Mitgründer).

## 245 Die Messung im Verlaufstest verändert das Spiel nicht (Berichtigung ohne Doc-Text, nur Test, IM STANDARD, Schalter KT_AUS=mess_rein)

Kein Doc-Text. Die Rechnung für die Kennzahlen an jeder Wahl (tests/verlauf/lauf.py) rief das Wählermodell auf und ließ den Stand der letzten Rechnung (M.R, TEILUNG_F) verändert zurück, wie bei 243. Der Lauf im Test war deshalb ab der ersten Wahl ein anderer als das Spiel ohne Test (Lauf 6 ab 4. Mai 2015). Jetzt wird der Stand danach zurückgesetzt. Lauf 6 ist bis August 2019 gleich dem Spiel ohne Test. Gemessen v295, Standard v296 mit dem Umbau für die Laufzeit (gleiches Ergebnis, Reihenfolge der Läufe, Schlüssel im Speicher für den Ärger, KT_AUS=aerger_griff), 1183 s, feste Tests grün.

Vorschlag ES (Bericht v30, Entscheidung offen, nicht im Standard). a KT_AN=minister_rest, leere Plätze bis zur Erwartung mit Ministern ohne Spiel-Ressort. b KT_AN=platz_fortf, behaltene Ressorts zählen gegen die Erwartung. Code kern/politiker.py (aemter).

## 246 Entscheidungen zum Bericht v30 (Folgeauftrag zu v30, von Pascal entschieden, 11. Dezember 2026)

EJ. Gründung durch Parteilose ab Bekanntheit 60, wie im Doc (Bedingung „Bekanntheit ab 60“). Die Schwelle ist nur die Bedingung, bekannt genug zu sein. Gebremst wird über die Abwägung. Code kern/politiker.py GRUEND_BEK 60, Messwert KT_GRUEND_BEK.

ES b. Abschnitt Übergangen, Zeile Anspruch. Neuer Satz am Ende. „Wer sein Ressort nach der Fortführung behält, sitzt auf einem der erwarteten Plätze und ist nicht übergangen. Der Rang der übrigen zählt ab dem ersten freien Platz.“ Warum. Die Erwartung zählte die behaltenen Ressorts doppelt, Regev war 2015 nach jeder Regierungsbildung übergangen (Groll 60). Code kern/politiker.py (aemter), Schalter KT_AUS=platz_fortf. EJ und ES b gelten zusammen, auch wenn die Prüfung Regierung ohne Likud dann NEIN zeigt (v300). Die fehlenden Regierungen ohne Likud gehören zur Baustelle Patt.

EM. Startdaten, Personen. Orly Levy, Bekanntheit 55 durch 65 ersetzen (Ü, ihre Partei ohne Namen lag 2018 in Umfragen bei 5 bis 8 Sitzen). Ob Überzeugte gründen dürfen, wenn ihr Anliegen in keiner Partei Platz hat, steht als Regelfrage in der Problemliste.

EN. Startdaten, Personen. Baruch Marzel und Benzi Gopstein bleiben Überzeugte wie in den Daten, im Konzept suchen „Volkstribun, kompromisslos, nachtragend“ in ihren beiden Zeilen (Abschnitt Startdaten und Yachad und Otzma Yehudit), ersetzen „Überzeugter, kompromisslos, nachtragend“ (169 entschieden). daten/personen2015.json führte sie noch als Volkstribune und ist angeglichen.

EO. Die Rettung an der Hürde bleibt im Standard. Die feste Prüfung test_richtung darf sie voraussetzen, sie prüft das ganze Modell.

EP (33). Abschnitt Wahl des Regierungschefs. Suchen „zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl“, ersetzen „zwischen den Wahlen gilt der Bonus für das Amt zur Hälfte (S)“. Warum. Mit 0 lag der Likud in den Umfragen 2016 bis 2018 bei 24 Sitzen, mit 0,5 bei 27 bis 28, echt 25,7. Mit 0,25 traf er den echten Wert, dafür stieg die Zahl der Neugründungen von 340 auf 378, und der Likud fiel ab 2021 aus dem Band (v289). Wähler, die zwischen den Wahlen nach der Regierung gefragt werden, denken teilweise schon an die Wahl des Regierungschefs.

68. Die erwartete Koalition bei der Wahlentscheidung bleibt, DT bleibt aus.

EQ (Tkuma). Die Startdaten kennen die gemeinsame Fraktion von Jüdischem Heim und Tkuma seit 2013 (Fraktion JH mit beiden Parteien, Listen 2013 in kern/listen.py LISTEN_2013). Mit 62 bleibt test_listen_2015 rot (geprüft 11. Dezember 2026). Deshalb bleibt 69. Der Wert 62 (Umfrage Dezember 2014 mal Wähleranteil, entschieden am 6. Dezember 2026) ist überholt. Begründung. Mit 62 tritt Tkuma in 60 von 300 Listenbildungen 2015 ohne das Jüdische Heim an, echt traten beide wie seit 2013 gemeinsam an.

## 247 Ereignis Listen kommunal an der echten Frist (ER, von Pascal entschieden, IM STANDARD, Schalter KT_AUS=listen_kommunal_frist)

Abschnitt Ablauf vor jeder Wahl, Kommunalwahl. Suchen „16 Wochen“ beim Ereignis Listen kommunal, ersetzen „34 Tage“. Warum. Die Listen für die Kommunalwahl am 31. Oktober 2023 waren am 27. und 28. September 2023 einzureichen (Wikipedia, 2024 Israeli municipal elections). Code kern/kommunal.py (LISTEN_FRIST_K).

## 248 Gründungen, abnehmender Ertrag der Spitze und Aufstiegsaussicht (Folgeauftrag zu v30, Punkt A, von Pascal entschieden, Formen S, IM STANDARD nach Messung v307, feste Tests grün, Schalter KT_AUS=aufstieg)

Abschnitt Gründung durch Parteilose, Abwägung. Neuer Satz nach der Spitze. „Der Wert der Spitze wächst wie die Aussicht als Chef mit den erwarteten Ämtern der neuen Partei (erwartete Sitze am Wahltag aus der Probeumfrage an 61 mal 10 Ressorts mal Chance zu regieren), voll ab einem erwarteten Ressort (S). Chef einer Partei, die realistisch mitregiert, hat den vollen Wert, Chef einer kleinen Partei ohne Aussicht aufs Regieren weniger.“

Abschnitt Summe beim Beitritt, Zeile Aussicht. Ersetzen „was er dort nach seinem Rang erwarten kann“ durch „was er dort nach seinem Rang erwarten kann, abgestuft. Liegt sein Rang innerhalb der erwarteten Ämter, zählt das Amt voll, sonst erwartete Ämter durch (Rang plus 1) (S), weil er bei der nächsten Wahl oder einer Umbildung nachrücken kann.“ Neue Zeile Aufstieg. „Chance, später Chef dieser Partei zu werden, mal dem Wert der Spitze dieser Partei (wie oben). Die Chance ist 1 durch (1 plus Zahl der Mitglieder mit höherem Politikerwert), mal (Abgang des Chefs plus (1 minus Abgang) mal Sieg gegen ihn). Abgang ab 65 Jahren je Jahr 1/30, höchstens 0,5. Sieg aus dem erwarteten Anteil der Mitglieder wie bei der Herausforderung, 0 bei 30 %, 1 bei 70 %. Eine verlorene Wahl gegen diesen Chef viertelt die Chance. In einer Personenpartei, einer Partei mit Rat und in einer Partei, der er erst beitreten würde, zählt nur der Abgang (alle S).“

Gilt gleich für Gründung, Austritt und Abspaltung (c). Abschnitt Austritt, neuer Satz. „Mit Alternative geht er nur zu einer Partei, deren Summe beim Beitritt höher ist als der Wert seiner jetzigen Partei mit Aufstiegsaussicht (für die jetzige Partei gilt die Schwelle Groll ab 30 nicht, der Groll zählt durch 4). Der Austritt ohne Alternative ab dem Groll bleibt (Abgang aus Kränkung, AX).“ Abschnitt Streit um die Richtung, neuer Satz. „Wer im Streit um die Richtung geht, vergleicht zusätzlich Spitze und Aussicht als Chef der neuen Partei mit seiner jetzigen Partei, als Chef mit deren Spitze und Aussicht, sonst mit ihrem Wert samt Aufstiegsaussicht. Mehr Sitze allein reichen nicht, wenn er schon in einer Partei ist, die realistisch mitregiert.“ Die Gründung vergleicht mit dem besten Angebot und der jetzigen Partei samt Aufstiegsaussicht. Die Abspaltung eines Flügels ohne Streit um die Richtung entscheidet der Flügel (Groll der Gruppen), dort ändert sich nichts. Code kern/politiker.py (gruend_wert, _summe_beitritt, wert_jetzige, spitze_wert, chef_chance, gegenwert, austritte), kern/parteien.py (Streit um die Richtung).

## 249 Die Startwahl wird im Verlaufstest am gezählten Ergebnis gemessen (Berichtigung der Messung, nur Test, IM STANDARD, Schalter KT_AUS=wahl2015_gezaehlt)

Kein Doc-Text. Der Verlaufstest verglich für 2015 die Wahlabsicht eine Woche nach der Wahl, neu gerechnet mit dem Bonus für das Amt im Zustand nach der Wahl (Likud Mitte 27, rechter Block 49). Das gezählte Ergebnis der Startwahl lag im Mittel bei Likud 30,1 (echt 30), rechter Block 51,7 (51), arabische Listen 13,0 (13), Ultraorthodoxe 13,1 (13), jede Liste im Mittel innerhalb eines Sitzes (v296). Jetzt zählt das gezählte Ergebnis wie im April 2019, die Wahlabsicht steht daneben als wahlabsicht. Die Abweichung kam mit 245 von 28 auf 27, davor war sie seit v159 bei 28 (Wahlabsicht), das gezählte Ergebnis lag die ganze Zeit bei 30.

## 250 Gedachte Rechnungen lassen die Teilung ähnlicher Parteien stehen (Berichtigung ohne Doc-Text, wie 243 und 245, IM STANDARD, gemessen v304 ohne Wirkung, Schalter KT_AUS=teilung_rein2)

Kein Doc-Text. Die Probeumfrage (Hürdenchance und erwartete Sitze einer möglichen Gründung, kern/waehler.py probeumfrage) und die Wahlabsicht ohne den Bonus für das Amt (kern/spiel.py umfrage, 170) setzten den Stand der letzten Rechnung des Wählermodells (M.R) zurück, die Teilung ähnlicher Parteien (TEILUNG_F) aber nicht. Die nächste echte Umfrage rechnete mit der Teilung der gedachten Rechnung. Gefunden, weil eine Ausgabe zur Fehlersuche, die eine Probeumfrage zog, den Lauf veränderte. Die Ausgaben zur Fehlersuche (KT_DBG_GRUEND) laufen jetzt ohne Wirkung auf den Lauf (Zufall, Probeumfragen und Modell werden danach zurückgesetzt, Lauf 1 bis 2018 mit und ohne Ausgabe gleich). Gemessen v304, alle 36 Läufe gleich v302, die Teilung wird vor ihrer nächsten Verwendung neu gerechnet. Die Berichtigung bleibt, damit keine gedachte Rechnung Stand hinterlässt. Was den Lauf mit Ausgabe veränderte, war der Zufall der Probeumfrage (Messfehler der eigenen Umfrage aus dem Zufall des Spiels).

## 251 Die Wahl des Vorsitzes vergibt die Stimmen der Gruppen in Anteilen (EU, von Pascal entschieden im Folgeauftrag zu v31, Breite S, IM STANDARD nach Messung v314, Schalter KT_AUS=vorsitz_anteile)

Abschnitt Chef, Zeile Ausgang einer Herausforderung. Ersetzen „Jede Gruppe gibt ihren Anteil dem Kandidaten mit der höheren Zustimmung“ durch „Jede Gruppe teilt ihren Anteil auf die Kandidaten auf wie die Wähler, je Kandidat e hoch (Zustimmung durch 60) im Verhältnis zur Summe über alle Kandidaten (Breite 60, S). Die ±5 Zufall gelten je Gruppe und Kandidat vor der Teilung“. Abschnitt Personal, Gegen den Chef, Zusatz aus 205. „Der erwartete Anteil ist derselbe Anteil am erwarteten Abstand der Zustimmung, ohne Zufall“. Geeicht an Sa'ar gegen Netanyahu im Dezember 2019 (echt 27,5 % der Stimmen der Mitglieder). Im Spiel liegt der Abstand der Zustimmung je Gruppe dort bei −49 bis −70, Mittel etwa −60, das ergibt etwa 27 %. Netanyahu gewinnt. Code kern/politiker.py (vorsitzwahl, aussicht, VORSITZ_T, Messwert KT_VORSITZ_T). Gemessen v312 (allein) und v314 (mit 252). Herausforderungen in allen Parteien 152 auf 341 in 36 Läufen, gewonnen 116 auf 127, im Likud 12 auf 60, gewonnen 4 auf 9, Regierung ohne Likud 3 auf 8 von 36. Mit Anteilen liegt die Schwelle von 205 (40 % erwartet) bei einem Abstand der Zustimmung von etwa 24 Punkten statt etwa einem Punkt, deshalb treten mehr an. Frage EX im Bericht v32.

## 252 Überzeugte gründen nur, wenn ihr Anliegen in keiner Partei mit Sitzen Vorrang hat (Regelfrage 42, von Pascal entschieden im Folgeauftrag zu v31, Formen S, IM STANDARD nach Messung v314, Schalter KT_AUS=ueberz_vorrang)

Abschnitt Gründung, Zeile Abwägung, und Tabelle der Typen, Spalte Gründung. Ersetzen „Überzeugte gründen nur, wenn ihre Kernachse sonst niemand vertritt“ und „×1, aber nur, wenn seine Kernachse sonst niemand vertritt“ durch „Überzeugte gründen nur, wenn ihr Anliegen in keiner Partei mit Sitzen Vorrang hat“. Neuer Satz. „Das Anliegen ist die Achse, auf der er am weitesten von der Mitte der Spanne seines Milieus abweicht (S). Eine Partei mit Sitzen hat es vorn, wenn diese Achse ihre Kernachse ist oder eines ihrer Gesetze mit Vorrang darauf liegt, sie dort auf seiner Seite der Mitte steht und er ihr beitreten würde (Summe beim Beitritt nicht gesperrt)“. Code kern/politiker.py (anliegen, anliegen_vertreten, gruendungen). Levy hat damit das Anliegen W (Lebenshaltungskosten), Ya'alon F (Anstand). Gemessen v313 (allein) und v314 (mit 251). Neue Parteien 224 (v313, nur 252) gegen 225 (v307), 209 (v314) gegen 189 (v312, nur 251). 252 ändert die Zahl kaum, weil Überzeugte selten gründen. Die Gegenproben Levy 2018 bis 2019 und Ya'alon 2019 lassen sich nicht prüfen, weil beide im Spiel 2016 ihre Partei nicht verlassen (Problemliste 48).

## 255 Ämtergewicht nach der Tabelle Was die Typen tun (Berichtigung, Widerspruch zwischen Doc und Code, IM STANDARD v320, feste Tests grün, Schalter KT_AUS=aemter_doc)

Kein neuer Doc-Text, der Code folgt der Tabelle Was die Typen tun. kern/politiker.py rechnete den Wert der Spitze bei Gründung, Wechsel und Abspaltung (248 a) und die Abwägung zwischen Koalition und Bündnis (kern/listenereignis.py) mit einer eigenen Tabelle (Karrierist, Egoist und Strippenzieher 1,5, alle anderen 1) und beim Egoisten 1,5 mal 3. Das Doc gibt Karrierist 2, Egoist 1,5 (Ministerpräsident und Parteivorsitz 3), Strippenzieher 1,5, Loyalist 1, Überzeugter und Volkstribun 0,5. Jetzt gilt überall diese Tabelle, die Spitze des Egoisten zählt 3. Block 3 rechnete schon so, die neue Formel aus Punkt A (253) übernimmt sie. Code kern/politiker.py (AMT_TYP, ag_amt, ag_spitze), kern/listenereignis.py, kern/vt/block3.py (spitze_w).

## 253 Spitze einer gemeinsamen Liste mit dem Wert aus 248 a (Folgeauftrag zu v31, Punkt A, von Pascal entschieden, IM STANDARD v321, feste Tests grün, Schalter KT_AUS=spitze_aemter)

Abschnitt Ereignis Listen, Tabelle der Summe, Zeile Spitze. Ersetzen „wer die Spitze abgibt, verliert 20 mal seine Chance, allein über die Hürde zu kommen (S), beim Egoisten dreifach“ durch „wer die Spitze abgibt, verliert ihren Wert wie bei Gründung, Wechsel und Abspaltung, 20 mal Ämtergewicht seines Typs (beim Egoisten 3 für den Parteivorsitz) mal min(1, erwartete Ämter), mal seine Chance, allein über die Hürde zu kommen. Erwartete Ämter sind die Sitze, die er allein erwartet, an 61 mal 10 Ressorts mal seine Chance zu regieren. Wer die Spitze bekommt, gewinnt nach derselben Rechnung“. Die Rotationen bleiben wie im Doc. Code kern/vt/block3.py (spitze_w, summe, Teilliste, Gegenangebot), kern/listenereignis.py (Chance zu regieren je Partei, CHANCE_REG). Gegenproben (Listenbildung 2015, 200 Würfe) Vereinte Liste und Jüdisches Heim mit Tkuma 200 von 200, Tkuma bekommt die Spitze nicht mehr (vorher 48 Würfe, echt führte Bennett), Zionistische Union 200 von 200, die Rotation mit Livni entsteht weder mit noch ohne 253 (Problemliste 49). Verlaufstest v321 gegen v320. Liste Gantz mit Yesh Atid an der ersten gemeinsamen Wahl 25 statt 29, Rotation der Spitze an Yesh Atid 4 statt 5, eine arabische Liste an Wahl 3 in 8 statt 11 Läufen, nicht im Band 12 statt 11.

## 256 Rückfallposition einer alten Liste mit demselben Maß wie die Liste (Berichtigung, Widerspruch zwischen Doc und Code, IM STANDARD ab v325, Schalter KT_TEIL_MASS=alt, Variante voll mit KT_TEIL_MASS=voll)

Kein neuer Doc-Text. Das Doc (Ereignis Listen, Zeile Angebote) lässt jedes Mitglied die alte Liste „mit derselben Summe wie eine neue Liste“ prüfen, gegen allein antreten zählen Inhalte, Beziehungswert und Lager nur als Kosten. Nach 42 ist die Rückfallposition die beste Teilliste. Der Code rechnete die Teilliste mit der vollen Summe, die alte Liste nur nach Kosten, die Teilliste bekam so Lager +10, Beziehungswert und Inhalte als Plus (Spur Lauf 0, Hadash alte Liste 30,9, Teilliste nach Kosten 19,8, voll 54,2). Jetzt beides nach Kosten. Gemessen v322 (Kosten) und v323 (voll), beide fast gleich. Die Vereinte Liste bricht danach fast nie mehr (vorher an der zweiten Wahl in 34 von 36 Läufen), die echten Gründe für die Brüche fehlen (Problemliste 51). Code kern/vt/block3.py (ereignis, Teilliste, TEIL_MASS).

## 254 Haltung aus dem Abstimmungsverhalten (Folgeauftrag zu v31, Punkt C, von Pascal entschieden, Dauer S, IM STANDARD ab v325, Schalter KT_AUS=ki_stimme)

Abschnitt Vom Wähler zur Partei, Zeile Kerninteressen, neuer Satz. „Wer für ein Gesetz stimmt, das ein Kerninteresse eines Milieus berührt, hat danach in den Augen dieses Milieus die Haltung dafür, wer dagegen stimmt, die Haltung dagegen. Enthaltung zählt nicht. Das gilt für alle Parteien und alle Kerninteressen. Das Abstimmungsverhalten zählt anfangs ganz und klingt mit einer Halbwertszeit von 2 Jahren zur Haltung aus der Position zurück (wie das Gedächtnis, S)“. Vorbild Kulanu und das Nationalstaatsgesetz 2018 bei den Drusen. Code kern/spiel.py (KI_STIMMEN, _ki_haltung), kern/koalition.py (beim Beschluss). Gemessen v317 (ohne Wirkung, Enthaltung zählte dort noch als dagegen, berichtigt) und v324. Das Nationalstaatsgesetz kommt im Spiel selten zur Abstimmung, weil es keine Priorität des Likud ist (Problemliste 50), die Gegenprobe Drusen kann deshalb kaum greifen.

## 257 Umbau für die Laufzeit mit gleichem Ergebnis (Bericht v32, Schritt 8, kein Doc-Text, IM STANDARD v327)

Kein Doc-Text. Gemerkt werden die Notlage (Stichtag einmal gerechnet, je Datum und Stand der Anlässe), die Chance eines Kandidaten auf die erste Wahl (je Woche, Sitzen und Regierung, wie schon die Chance zu regieren) und der Wunsch einer Partei zu einem Gesetz (nach Stand und Positionen auf den Achsen, Stufen, Kerninteresse, fester Wunschstufe). Im Wählermodell wird das Feld der besten Partei je Liste nur noch angelegt, wenn es gelesen wird. Die Reihenfolge der Läufe im Verlaufstest kommt aus den Rechenzeiten von v326 (längste zuerst). v326 und v327 sind in allen 36 Läufen gleich v325. Dauer v327 1177 s ohne fremde Last, feste Tests grün. Zum Vergleich der alte Standard v307 heute auf dieser Maschine 1316 s (damals 1085 s, gleiche Ergebnisse in 36 von 36 Läufen), die Maschine ist also etwa ein Fünftel langsamer als zur Zeit von v307. Code kern/vt/vtest.py (notlage), kern/land.py (einheit_pruefen), kern/politiker.py (chance_kandidat), kern/vt/abgeleitet.py (wunsch), kern/modell.py (_gleichgewicht), tests/verlauf/dauern.json.

## 258 Kein eigener Faktor für Verdruss in Block 3 (FA, von Pascal entschieden im Folgeauftrag zu v32, IM STANDARD v329, Schalter KT_AUS=verdruss_einfach)

Kein neuer Doc-Text. Das Wählermodell enthält den Verdruss bei Vereinigung und Zerfall schon (226), Block 3 rechnet beim Ereignis Listen mit dem Wählermodell. Der zusätzliche Faktor in Block 3 (Vereinigung −15, Zerfall +30, als Faktor auf die Stimmen) entfällt, sonst zählt der Verdruss doppelt. Gemessen v328 (auf v327), nicht im Band 10 statt 11. Code kern/vt/block3.py (_vf, listenstimmen).

## 259 Bekanntheit von Sa'ar beim Start 80 (EX, von Pascal entschieden, Datenfrage)

Abschnitt Startdaten, Zeile Gideon Sa'ar, Bekanntheit 75 durch 80. Quelle ist die Regel des Docs (übrige Minister wachsen bis 80, wer über der Grenze seines Postens liegt, verliert 2 im Jahr) mit seiner Laufbahn, Innenminister bis November 2014. Daten daten/politiker_2015.json, daten/personen2015.json.

## 260 Fehlbestand an Wohnungen beim Start (FB, Eichung eines vorhandenen Werts, unkritisch, markiert, IM STANDARD v329, Messwert KT_BESTAND0)

Abschnitt Lage im Land, Wohnpreise. Ersetzen „Der Bestand beim Start ist Einwohner durch 3,3 (S)“ durch „Der Bestand beim Start ist Einwohner durch 3,3 mal 0,96 (S). 2015 fehlten Wohnungen, Schätzungen von 30.000 bis 40.000 (Bank of Israel, Braude) bis über 100.000 (Galant, Itzchaky 2016), 100.000 sind gut 4 % des Bestands“. Ohne Fehlbestand stiegen die Preise im Spiel 2015 bis 2019 um knapp 3 %, echt um etwa 14 % (Index der Wohnungspreise, Statistikamt). Der private Bau, den das Doc für die Eichung vorsieht, kann die Preise nur senken. Mit 0,96 steigen sie bis 2017 um knapp 9 % und flachen 2018 ab. Code kern/land.py (BESTAND0, regionen_neu).

## 261 Auslöser für Listen über Sitze (Folgeauftrag zu v32, Punkt C, von Pascal entschieden, Wert S, IM STANDARD v331, Schalter KT_AUS=ausl_sitze)

Abschnitt Verhandlungen zwischen Parteien (Block 3), Tabelle der Auslöser, neue Zeile vor Nähe. „Sitze | die Partei erwartet auf der gemeinsamen Liste laut Wählermodell (mit Verdruss) mindestens einen halben Sitz mehr als allein (S), nach ihrem Anteil an den Stimmen der Liste. Gilt auch für Klientelparteien. Wie die Nähe erst, wenn die Parteien miteinander reden“. Die Hürde bleibt als eigener Auslöser, weil sie das Gespräch auch bei weiterem Abstand erlaubt. Ohne sie zerfällt die Vereinte Liste schon 2015 in Ra'am mit Ta'al und Balad mit Hadash (Prüfung mit KT_AN=ausl_ohne_huerde, 100 Würfe). Gemessen v331 (auf v329), Listen mit Sitzen je Wahl unverändert (Mitte 10), nicht im Band 8 statt 9, erste Liste Gantz mit Yesh Atid in 31 statt 27 Läufen. Code kern/vt/block3.py (ausloeser, sitz_gewinn).

## 262 Anspruch nach Rang, nicht nach Vergabe (Berichtigung, Widerspruch zwischen Doc und Code, Bericht v33 Punkt E b, Messung v339, Schalter KT_AUS=anspruch_rang)

Doc unverändert, der Code folgt jetzt dem Doc (Abschnitt Übergangen, Zeilen Rang, Anspruch, Vergabe, Groll). Der Anspruch ergibt sich aus dem Rang nach Politikerwert, der Führungsstil ändert nur die Reihenfolge der Vergabe. Wen ein harter Chef als Rivalen ans Ende schiebt, der landet hinter seinem Anspruch und ist übergangen. Der Code hatte den Platz nach der Vergabe als Anspruch genommen, ein Rivale war dadurch nie übergangen (Ya'alon 2016, Lauf 0, Platz 8 nach der Vergabe, Groll 0).

## 263 Überzeugter fordert nur heraus, wenn er es nach der Regel kann (Berichtigung, Widerspruch zwischen Doc und Code, Bericht v33 Punkt E b, Messung v339, Schalter KT_AUS=ueberz_heraus)

Doc unverändert, der Code folgt jetzt dem Doc (Abschnitt Gegen den Chef, Zeile Überzeugter). Er fordert heraus statt auszutreten, wenn sein Groll gegen die eigene Partei mindestens 60 ist. Der Code sperrte den Austritt schon, wenn Groll gegen Partei und Chef zusammen 60 erreichten. Lag der Groll vor allem beim Chef, kam weder eine Herausforderung noch ein Austritt.

## 264 Otzma bei Religion +55 (Nachtrag 3, EK a, Widerspruch zwischen Doc und Daten, Messung v342 gegen v343, Schalter KT_AUS=otzma_r)

Doc unverändert, die Daten folgen jetzt dem Doc (Tabelle Religion und Staat, „Otzma +65, seit der Trennung von Yachad +55“, Yishais ultraorthodoxe Wähler gehören zu Yachad mit +80). daten/daten.json (POS) und daten/daten_2015.json (positionen) hatten +80.

## 265 Gantz bei Religion −40 (Nachtrag 3, FG, Widerspruch zwischen Doc und Daten, Schalter KT_AUS=gantz_r)

Doc unverändert, die Daten folgen jetzt dem Doc (Personentabelle, Gantz +30 / +40 / −40 / +10 / −30). daten/politiker_2015.json hatte −50. Berichtigung zu Bericht v33 Punkt D, −50 lag nicht außerhalb der Spanne der Peripherie (−60 bis −10), Gantz fehlt dort die Peripherie als Zielmilieu wegen Nation (+40 gegen +50 bis +100) und Freiheit (−30 gegen −20 bis +60).

## 266 Dritter Flügel der arabischen Bürger, Islamisch-Konservative (Nachtrag 3, FK, von Pascal entschieden, Anteil und Lagen S, Schalter KT_AUS=arab_konservativ, Messwert KT_ARAB_KONS)

Abschnitt Milieus, Flügel (zu 65, 173 und 188). Anfügen „Arabische Bürger, Islamisch-Konservative 30 % (S). Religion oberes Ende der Spanne (Teil 0,6 bis 1,0, also +10 bis +50, Richtung religiös), Freiheit und Ordnung Richtung Ordnung, Sicherheit, Nation und Wirtschaft in der Mitte der Spanne. Der Anteil kommt aus der Hauptströmung, die damit 40 % hat, die Integrationsorientierten bleiben bei 30 %. Die Hauptströmung behält bei Religion den übrigen Teil der Spanne (Teil 0 bis 0,6, also −50 bis +10), ihre Pragmatischen liegen damit bei +10 statt am Rand. Bindung wie bei 173 der kleinste Wert der vorhandenen Flügel, die Ausgangswerte der Partner der Vereinten Liste eicht der Start auf ihren Wähleranteil 2015, die Startwahl bleibt genau“.

Warum. Ra'am (Religion +50) hatte keine eigenen Wähler, nur den Rand der Spanne. Quellen, IDI 2015, Muslime in Israel 3 % sehr religiös, 32 % religiös, 47 % traditionell, 17 % nicht religiös (nach Wikipedia, Islam in Israel), Muslime etwa 83 % der arabischen Bürger, also religiöse Muslime etwa 29 % der arabischen Bürger. CBS Sozialerhebung, Muslime 11 % sehr religiös und 57 % religiös (Hayadan), deutlich breiter gefasst, deshalb IDI als Anker. Ra'am erhielt 2021 und 2022 rund 38 % der Stimmen arabischer Parteien, ein Teil davon über Familien und Beduinen (Klientel), deshalb nicht mehr als 30 %. Warum aus der Hauptströmung, die Integrationsorientierten sind an den arabischen Stimmen für jüdische Parteien geeicht (188), religiöse Wähler stimmten bis 2019 mit der Hauptströmung für die gemeinsame Liste. Gemessen am Start ohne Versatz der Partner (alle gleich), Ra'am 14,9 auf 19,8 % der vier, Ta'al 38,0 auf 36,4 %. Ohne den Teil der Hauptströmung brach die feste Prüfung test_richtung (Ta'al als gemäßigte Partei der Hauptströmung, Pragmatische 33,0 gegen Kompromisslose 34,0), mit ihm grün (31,7 gegen 30,7).

## 267 Namen neuer Politiker eindeutig (Berichtigung, Problemliste 58, Schalter KT_AUS=namen_eindeutig)

Doc unverändert. Zwei Quereinsteiger, die am selben Tag aus demselben Milieu kamen, hießen gleich. Groll gegen Personen, Zusagen und Sperren laufen im Code über den Namen und konnten sich vermischen. Ein angehängter Zähler macht den Namen eindeutig, ohne Zufallszug.

## 268 Groll aus Zugeständnissen an Partner halb (Nachtrag 1 Punkt 2 zum Folgeauftrag zu v32, Eichung in vorhandenem Mechanismus, Wert S, Messwert KT_PARTNER_GROLL)

Abschnitt Austritt, Zeile Groll. Anfügen „Trägt die eigene Partei eine Entscheidung mit, die ein Partner verlangt oder eingebracht hat (Koalitionsgesetz eines Partners, Gesetz eines Partners), zählt der Groll gegen die eigene Partei halb (S). Bei eigenen Gesetzen und eigenem Einbringen bleibt er voll“.

Warum. In v335 kamen 57 % des Grolls gegen den Likud bei denen, die gingen, aus solchen Zugeständnissen (Koalitionsgesetz 33 %, Partnergesetze 24 %), aus eigenen Gesetzen 6 %. Gemessen gegen v335. Mit 0,5 (v337) gehen Regev und Danon in je 9 statt 12 und 13 Läufen, Sa'ar in 16 statt 20, Startleute des Likud je Lauf 5,31 statt 6,75. Mit 0,25 (v338) bleibt auch Sa'ar meist (8 Läufe), die Gegenprobe Sa'ar 2020 verlangt seinen Abgang. Regierung ohne Likud fällt in beiden auf 2 und 3 von 36.

## 269 Radikale Flügel der Traditionellen, der Peripherie und der Drusen (Nachtrag 4, Punkt A, von Pascal entschieden, Anteile und Lagen S, Schalter KT_AUS=radikal_fluegel, Messwerte KT_RAD_TRAD, KT_RAD_PERI)

Abschnitt Milieus, Flügel (zu 65, 173, 188, 266). Anfügen „Radikale Flügel stehen am Rand der Spanne ihres Milieus in der Richtung, in der dieses Milieu radikal wird. Traditionelle, Radikale Rechte 4 % aus dem Nationalen Flügel (Wert von 2021, mit 8 % kam Otzma zu früh, v350), Sicherheit +84 bis +100, Nation oberes Drittel, Freiheit Richtung Ordnung, Religion Mitte der Spanne (traditionell, nicht theokratisch). Säkulare Peripherie, Säkulare Radikale Rechte 1,5 %, gleiche Lage. Drusen, Gegenflügel Arabisch-Nationale 12 % (Sicherheit −70 bis −10, Nation −60 bis −10, Freiheit −40 bis 0, Wirtschaft Sozialstaat). Alle drei liegen wie die Gegenflügel aus 173 in Punkten der Achse und dürfen über die Spanne hinausreichen“.

Quellen. IDI, 2021 wählten 4 % der Traditionellen die Liste Religiöser Zionismus mit Otzma, 2022 14 %. Nur 5 % der Wähler von Religiöser Zionismus 2021 nannten sich säkular, Otzma wählten vor allem junge Männer aus der Peripherie, auch säkulare Soldaten (Jewish Insider). Bei den Drusen bekam die Vereinte Liste im April 2019 11,4 %, im September 2019 nach dem Nationalstaatsgesetz 21,1 % (IDI).

Abweichung vom Auftrag (Frage FO). Der Auftrag sagt, die Spanne wird erweitert, wenn sie nicht bis zur radikalen Partei reicht. Mit Sicherheit bis +100 bei den Traditionellen und der Peripherie kam Yachad in der Startwahl auf 3,6 % (echt 2,97 %) und war mit Ausgangswert −10,8 nicht zu eichen, weil mit der Spanne auch die Lage der Kandidaten („einer von uns“, Doc Kandidat) wandert. Deshalb liegen die Flügel in Punkten jenseits der Spanne wie bei 173, die Spanne bleibt. Die erweiterte Spanne steht hinter KT_AN=radikal_spanne.

## 270 Eine Regel für das Wachsen aller Flügel (Nachtrag 4, Punkt A c, Schalter KT_AUS=fluegel_bereich_fluss)

Zum Verschieben der Flügel mit den Stimmungen (Folgeauftrag zu v7, Punkt 5). Anfügen „Die Lage eines Flügels gegen die Mitte der Spanne zählt auch für Flügel in Punkten der Achse (173, 266, 269), Mitte ihres Bereichs gegen die Mitte der Spanne, auf −1 bis 1 begrenzt“. Vorher hatten diese Flügel die Lage 0 und wuchsen und schrumpften nie, auch nicht die Tauben oder die Falken. So wächst jeder radikale Flügel mit der Stimmung in seiner Richtung, ohne Regel je Milieu.

## 271 Kleine Ministerien und ihre Gesetze (Nachtrag 4, Punkt B, von Pascal entschieden, Paket hinter KT_AN=kleine_ministerien, Werte S wo ohne Quelle, Entwurf bis zur Messung)

Abschnitt Ressorts. Sechs neue Ressorts mit Gewicht 0,5 (S), zusammen 16 Ressorts und Summe der Gewichte 23.

| Ressort | Gewicht | Gesetze | Vorbild 2015 |
| --- | --- | --- | --- |
| Kultur und Sport | 0,5 | Kultur- und Sportbudget, Verteilung der Kulturförderung | Regev |
| Wissenschaft und Technologie | 0,5 | Wissenschaftsbudget | Akunis |
| Tourismus | 0,5 | Tourismusbudget | Levin |
| Landwirtschaft | 0,5 | Landwirtschaftsbudget | Ariel |
| Aliyah und Integration | 0,5 | Eingliederungshilfe für Einwanderer (vorher Inneres) | Landver |
| Energie | 0,5 | Gasrahmen (vorher Bau, Verkehr und Infrastruktur) | Steinitz |

Gewicht. Eine Expertenbefragung zur Bedeutung der Ressorts gibt es für Israel nicht (Druckman und Warwick 2005 decken Westeuropa ab), deshalb eine eigene Stufe 0,5 (S) für alle kleinen.

Erwartung. Überall, wo das Doc „Sitzanteil mal 10 Ressorts“ sagt, gilt jetzt der Sitzanteil an der Koalition mal die Summe der Gewichte (Gamson mit gewichteten Ressorts, Warwick und Druckman 2006). Ein Partner bekommt im Standardangebot so viele Ressorts, wie er in der Reihenfolge seiner Wunschressorts braucht, um diesen Anspruch zu decken (S, bis auf 0,25), bei der Erweiterung ebenso. Die Plätze für Übergangen sind der Sitzanteil an der Koalition mal 16 Posten.

Rangfolge. Nach der Regel im Doc aus den Gesetzen. Kein kleines Ministerium steht vor einem großen Wunschressort, Ausnahme Aliyah und Integration für Yisrael Beiteinu, dort gleich hinter den zwei ersten Wünschen (S, von Pascal genannt).

Budgets, Haushalt 2015 in Mrd. Schekel. Landwirtschaft 1,65 (CBS, ordentlicher Haushalt 2015, 1.649 Mio.), Tourismus 0,36 (CBS, 2016 363,8 Mio.), Wissenschaft 0,4 (S), Kultur und Sport 1,0 (S, Regev erhielt für 2015 und 2016 zusätzlich 309 Mio. für Kultur und 127 Mio. für Sport, Globes). Achse Wirtschaft, Betrag, Start 35 wie die übrigen Budgets für Leistungen (S).

Wirkungen (S, Hebelregel). Landwirtschaft, Wachstum leicht ↑ (0,1 je Verdopplung), Inflation leicht ↓ (halbe Hebelregel, Schock −0,125 je Verdopplung), gegen Subventionen abgegrenzt (die stehen unter Finanzen und wirken auf Arbeitslosigkeit). Tourismus, Wachstum leicht ↑, mal Faktor der Sicherheitslage (voll bis Lage 30, nichts ab 80, linear). Wissenschaft, neuer Bestand Forschung (Start 60, Ziel 60 mal Wurzel aus Budget gegen 2015, wie Straßen und Bahn), der Bestand hebt das Wachstum um 0,25 je Verdopplung gegen 60. Kultur und Sport, Spannung aller Milieus −2 je Verdopplung, Obergrenze der Zufriedenheit +0,5 je Verdopplung.

Verteilung der Kulturförderung. Stufen 1 (ganz Peripherie) bis 5 (ganz Zentrum), Start 4 (2015 ging der Großteil an die großen Häuser im Zentrum, Regev zeigte im Finanzausschuss die Karte der Verteilung 2015, Israel National News). Seiten, Säkulares Zentrum für Zentrum voll, Säkulare Peripherie für Peripherie voll, Traditionelle für Peripherie halb. Wert eines Milieus bei Stufe s, Abstand d zu 3, begünstigt +d, sonst −1,5 d² (Verlustaversion, Kahneman und Tversky, Faktor S). Ein Beschluss bringt jedem Milieu Freude oder Ärger in Höhe des Unterschieds der Werte, mal Kulturbudget gegen 2015. Wunschstufe einer Partei ist die Stufe mit der größten Summe ihrer Zielmilieus nach deren Größe. Ergebnis 2015, Likud, Kulanu, Shas und Jüdisches Heim 1, Awoda 4, Yesh Atid, Meretz und Hatnua 5.

## 272 Angeklagter Egoist nicht als Juniorpartner (Frage FT, von Pascal am 12. Dezember 2026 entschieden, Standard, Messschalter KT_AUS=anklage_junior, Werte S)

Abschnitt Skandale (Schritt 9d), Tabelle der Stufen, Zeile Anklage. Anfügen „Ein Chef vom Typ Egoist unter angekündigter oder erhobener Anklage tritt nicht als Juniorpartner in eine Regierung ein, außer er bekommt in einer Rotation die erste Hälfte. Als Minister müsste er nach der Deri-Regel gehen, ohne das Amt des Ministerpräsidenten hätte er also kein Amt“.

Warum. Im Spiel trat der Likud mit dem angeklagten Netanyahu als Chef in 8 von 19 Läufen nach der ersten Wahl ab 2019 als Juniorpartner unter Gantz ein (7 von 10 Ressorts, Summe des Likud 98 bis 159 über der Grenze −15, Spur Lauf 11, uebergabe/diag/einheit_spur.py). Echt trat der Likud keiner Regierung Gantz bei, die Einheitsregierung im Mai 2020 begann mit Netanyahu. Gemessen v362 gegen v356, ohne Regierung nach der ersten Wahl unter Anklage 13 statt 4 Läufe, 4 Wahlen 2019 bis 2021 in 8 statt 2 Läufen, Band gleich (11), Dauer 1182 s.

## 273 Gesetz gegen Überläufer (ZURÜCKGENOMMEN am 12. Dezember 2026, Nachtrag 1 zum Folgeauftrag zu Bericht v33. Die Regel gibt es schon als 115, „Wechsel zwischen den Wahlen nach echtem Recht“, 115 gilt. Der Text unten gilt nicht)

Abschnitt Politiker, Wechsel und Abwerben. Anfügen „Gesetz gegen Überläufer (seit 1991, Grundgesetz Knesset 6A, Grundgesetz Regierung 6). Wer allein eine Fraktion mit Sitzen verlässt, nicht mit einem Drittel der Fraktion, kann in dieser Legislatur nicht Minister werden und bei der nächsten Wahl nicht auf der Liste einer Partei antreten, die in der Knesset sitzt. Im Spiel genähert, weil es keine einzelnen Abgeordneten kennt. Ein Mitglied einer Partei mit Sitzen wird nicht von einer anderen Partei mit Sitzen abgeworben und wechselt nicht zu ihr, es bleibt, tritt aus oder gründet eine eigene Partei. Abspaltungen mit Fraktion sind nicht berührt“.

Warum. Ohne die Regel warben andere Parteien Likud-Leute mit einem sofortigen Amt ab, 2015 schon 43 mal in 36 Läufen, echt nie.

## 274 Verlust des eigenen Ressorts in einer Nachverhandlung (Frage FI, von Pascal am 12. Dezember 2026 entschieden, Standard, Messschalter KT_AUS=amt_entzug)

Abschnitt Groll, Tabelle der Anlässe. Anfügen „Wer in einer Nachverhandlung sein Ressort verliert, bekommt Groll wie bei einer gebrochenen Zusage, +60 gegen den Chef, ohne Faktor des Typs“.

Warum. Ya'alon 2016 konnte nach den Werten im Doc nicht gehen (15 statt 60), obwohl das Doc ihn als Beispiel nennt (Messung v340).

## 275 Unruhen wirken wie ein mittlerer Anschlag (Frage FM, von Pascal am 12. Dezember 2026 entschieden, Standard, Messschalter KT_AUS=unruhen_anschlag, Werte S)

Abschnitt Sicherheitslage, Unruhen. Anfügen „Unruhen zwischen arabischen und jüdischen Milieus wirken auf die Stimmung wie ein mittlerer Anschlag, Sicherheit +15 Richtung harte Linie, Ordnung +5, Wichtigkeit Sicherheit +0,2, ohne Anlass für einen Einsatz, danach 4 Wochen Sperre“.

Warum. Mai 2021 verschob die Rechte. Gemessen v345 ohne Wirkung auf Otzma allein, die Regel bleibt als Teil des Anlasses.

## 276 Nationalstaatsgesetz auch Kerninteresse der arabischen Bürger (Frage FD, von Pascal am 12. Dezember 2026 entschieden, Daten, Messschalter KT_AUS=ki_nation_arab)

Tab Daten, Kerninteressen der Milieus, Zeile Nationalstaatsgesetz. Statt „Drusen, dagegen“ jetzt „Drusen und Arabische Bürger, dagegen“. Gilt für Prioritäten, Gegnerschaft und Haltungen der Parteien. Das Wählermodell behält vorerst seine Kerninteressen (ein zweiter Schritt mit neuer Eichung des Startbilds).

Warum. Das Doc nennt den Generalstreik und die Demonstrationen der arabischen Bürger 2018 und bei Balad die Priorität „Nationalstaatsgesetz verhindern“. Gemessen v330, beschlossen in 22 statt 11 Läufen.

## 277 Partner einer gemeinsamen Liste binden wie ihr stärkster Partner (Frage FU, von Pascal am 12. Dezember 2026 entschieden, Standard, Messschalter KT_AUS=liste_gleich)

Abschnitt Parteiidentifikation, Fortschreibung nach der Wahl. Die Entscheidung vom 6. Dezember 2026 (Stimmen für eine gemeinsame Liste stärken nur den gewählten Partner) bekommt einen Zusatz „Partner einer gemeinsamen Liste bekommen nach jeder Wahl das Ziel ihres stärksten Partners in der Zelle, wie die Startbindung („dieselbe Bindung wie der stärkste von ihnen“). Das Maß der übrigen Parteien bleibt die stärkste Partei, nicht die Liste“.

Warum. Sonst bleibt jeder Partner auf seinem Startanteil, Ta'al (1,46 %) wuchs trotz Tibi nicht. v363, Ta'al 2019 32 statt 23 % der vier.

## 278 Prüffall Verteilung 2015 berichtigt (Frage FC, von Pascal am 12. Dezember 2026 entschieden, nur Doc)

Abschnitt Verhandlungen, Block 2, Verteilung der Ressorts, Satz zum Prüffall 2015. Statt „wählt der Likud Verteidigung, Außen und Inneres, Kulanu danach Bau“ jetzt „wählt der Likud Verteidigung, Bau und Außen, Kulanu danach Inneres“. Die Regel (Wunschressorts aus den Gesetzen) gilt, der Likud will Bau wegen der Siedlungsgesetze und des Wohnungsbaus vor Inneres. Kein eigenes Ressort Wohnen. Für die Haftung von Kulanu reicht Finanzen mit dem Fehlbestand aus 260.

## 279 Radikale Flügel in Punkten jenseits der Spanne (Frage FO, von Pascal am 12. Dezember 2026 entschieden)

Zu 269. Die Abweichung vom Auftrag ist bestätigt, radikale Flügel liegen in Punkten jenseits der Spanne wie bei 173, die Spanne bleibt.

## 280 Gesamtgewicht und Zahl der Ressorts aus den Ressorts (Folgeauftrag zu Bericht v33, Punkt D, Berichtigung, ohne kleine Ministerien gleiches Ergebnis)

Abschnitt Personal, Aussicht, und Abschnitt Neuwahl, Gewinn durch die Neuwahl. Statt „Sitzanteil an 61 mal das Gesamtgewicht von 20“ jetzt „Sitzanteil an 61 mal das Gesamtgewicht der Ressorts (20, mit den kleinen Ministerien 23)“. Wo der Code die Aussicht als Zahl der Ämter für den Vergleich mit dem Rang braucht, rechnet er mit der Zahl der Ressorts (10, mit den kleinen Ministerien 16), wie bisher mit 10 (Gesamtgewicht durch 2 im Schnitt).

Warum. Code und Doc nahmen an sieben Stellen feste 20 bzw. 10 (block3 Spitze und Kandidat, koalition Neuwahl, parteien Aufstieg, politiker Aussicht dreimal und Übergangen). Mit den kleinen Ministerien passten sie nicht mehr zur Verteilung (Topf 23 plus Amt 4). Jetzt an einer Stelle (abgeleitet ges_gewicht, n_ressorts). Ohne kleine Ministerien geprüft, Lauf 5 bis 2018 gleicher Verlauf. Die Ratsposten in den Städten (Vize-Posten mit Gewicht 20) sind davon nicht berührt.

## 281 Kommunalwahlen in zwei Modi, Realistisch (Standard) und Arcade (Folgeauftrag zu Bericht v33, Punkt C, von Pascal entschieden, Schalter KT_KOMMUNAL=arcade)

Abschnitt Kommunalwahlen und Regionen, Tabelle, Zeile Termin. Neuer Text „Zwei Modi, Auswahl beim Spielstart. Realistisch (Standard, Grundlage aller Messungen), alle 10 Großstädte wählen am selben Tag wie echt, alle 5 Jahre im Oktober, erste Wahl im Spiel am 30. Oktober 2018, die letzte vor dem Start war am 22. Oktober 2013. Arcade, gestaffelt nach Bezirk, Großstädte und Restregion eines Bezirks zusammen (siehe Wahltermine der Bezirke, nur Arcade). Kommunalwahlen werden nie vorgezogen. Verschoben werden sie nur über das Gesetz Wahlen verschieben, wie die Knessetwahl.“ Die vorhandene Option „verteilt nach Bezirk oder an einem Tag“ (Arbeitsliste) geht in den beiden Modi auf.

Gleicher Abschnitt, Zeilen Koalition und Posten in Stadtregierungen. Was über Restregionen gesagt wird (stärkste Partei führt, Vorsitz des Regionalrats), gilt nur im Modus Arcade, so kennzeichnen.

Abschnitt Landesaufbau. Der Satz „17 Regionen decken das ganze Land ab …“ bleibt. Neu dahinter „Die 17 Regionen gelten in beiden Modi für Wähler, Kennzahlen, Wahlkampf, Sicherheitslage und Wohnpreise. Gewählt wird im Modus Realistisch nur in den 10 Großstädten, Regionalräte gibt es dort nicht.“ Tabelle Regionstyp, Zeile Restregion, Spalte Rat „zusammengefasster Regionalrat (nur Arcade, Spielvereinfachung, gibt es so in Israel nicht), im Modus Realistisch kein Rat, keine Wahl, keine Koalitionsrunde“. Satz „Die Regionen wählen gestaffelt nach Bezirk …“ wird „Im Modus Arcade wählen die Regionen gestaffelt nach Bezirk, Großstädte und Restregion eines Bezirks zusammen, im Modus Realistisch die Großstädte an einem Tag (siehe Kommunalwahlen).“

Ratsgrößen, Tabelle. Die drei Zeilen der Restregionen (Gusch Dan und übrige, Judäa und Samaria, Jerusalemer Berge) mit „nur Arcade“ kennzeichnen.

Wahltermine der Bezirke. Überschrift wird „Wahltermine der Bezirke (nur Arcade)“. Davor neu „Im Modus Realistisch wählen alle Großstädte am 30. Oktober 2018, dann alle 5 Jahre im Oktober. Echt wurde die Wahl vom Oktober 2023 wegen des Krieges auf den 27. Februar 2024 verschoben, im Spiel nur, wenn das Gesetz Wahlen verschieben beschlossen wird (siehe 282)“.

Startsitze der Regionalräte. Überschrift wird „Startsitze der Regionalräte (nur Arcade)“.

Startkoalitionen nach den Kommunalwahlen 2013. Die Zeilen der Restregionen und die Spalte „Vorsitz“ mit „nur Arcade“ kennzeichnen. Im Modus Realistisch gibt es die fiktiven Vorsitzenden der Regionalräte nicht.

Regionales Personal. „Vorsitz des Regionalrats“ mit „(nur Arcade)“ kennzeichnen, Bürgermeister, Vize und unterlegener Spitzenkandidat wirken in beiden Modi in den Städten.

Tab Bildschirme, Bildschirm zum Spielstart. Neue Zeile „Kommunalwahlen, Auswahl Realistisch (Standard, die Großstädte wählen an einem Tag wie echt) oder Arcade (zusätzlich Regionalräte in den Restregionen und gestaffelte Termine nach Bezirk)“.

Warum. Entscheidung von Pascal, der zusammengefasste Regionalrat ist eine Spielvereinfachung, die es in Israel nicht gibt. Feste Tests und Verlaufstest laufen im Modus Realistisch. Gegenproben Startbild 2015 genau, Band nicht schlechter, Regionales Personal und Bürgermeister wirken weiter in den Städten. Gemessen siehe Bericht v34.

## 282 Das Gesetz Wahlen verschieben verschiebt auch Kommunalwahlen (Folgeauftrag zu Bericht v33, Punkt C a, Dauer S wie bei der Knesset)

Abschnitt Gesetze, Amt des Ministerpräsidenten, Gesetz Wahlen verschieben, Spalte Herkunft oder Wirkung. Anfügen „Wird es beschlossen, rücken die nächste Knessetwahl und jede Kommunalwahl, die im nächsten Jahr ansteht, um ein Jahr nach hinten (S).“

Warum. Pascal will die Verschiebung von 2023 aus den vorhandenen Regeln, nicht als Datum. Die vorhandene Regel (Lücke 122) verschob nur die Knessetwahl. Ob das Gesetz im Spiel je beschlossen wird, stand nicht in den Ergebnissen des Verlaufstests, die Messgröße ist jetzt ergänzt (Bericht v34).

## 283 Kosten der Aufgabe des Sitzes geeicht, 0,8 statt 0,2 je Punkt Bekanntheit (Nachtrag 1 zu Folgeauftrag zu Bericht v33, Regel 115, Wert S)

Abschnitt Wechsel zwischen den Wahlen (115). Suchen „das kostet in seiner Summe 0,2 je Punkt Bekanntheit (S)“. Ersetzen „das kostet in seiner Summe 0,8 je Punkt Bekanntheit (S)“.

Warum. Spur (Lauf 17, 30. März 2015, erste Woche nach der Wahl mit Abwerben). Kara (Karrierist, Bekanntheit 40) rechnet im Likud 33,9, mit dem Angebot im Jüdischen Heim 42,1, die Aufgabe des Sitzes kostet ihn 8. Elkin (Bekanntheit 50) 41,7 gegen 44,9 bei Yisrael Beiteinu, Kosten 10. Die Regel 115 greift, der Wert war zu klein. Echt wechselte zwischen 2015 und 2019 keine bekannte Person aus dem Likud in eine andere Partei mit Sitzen. Eichung bis April 2019 (36 Läufe je Wert, Startwerte 0 bis 35, Skript uebergabe/diag/abwerben.py, Daten uebergabe/daten/verlauf_sitz_k02 bis k12).

| Wert | Abwerben gesamt | davon Bekanntheit ab 40 | aus dem Likud, Bekanntheit ab 40 | Gabbay geworben (Ziel) |
| --- | --- | --- | --- | --- |
| 0,2 | 215 | 125 | 48 (Elkin 20, Erdan 10, Shalom 8, Kara 4) | 11 (meist Awoda) |
| 0,5 | 161 | 54 | 14 (Kara 7, Elkin 3) | 17 (meist Awoda) |
| 0,8 | 123 | 43 | 4 (Galant 3 nach seinem Wechsel in den Likud, Elkin 1) | 14 (meist Awoda) |
| 1,2 | 70 | 28 | 1 | 6 (Yesh Atid) |

0,8 bringt die bekannten Abwerbungen aus dem Likud auf 4 in 36 Läufen, Gabbay kann wie echt zur Arbeitspartei. Mit 1,2 geht auch Gabbay nicht mehr zur Arbeitspartei. Die Regierung 2015 ist bei allen Werten gleich. Code kern/politiker.py (SITZ_AUFGABE), Messschalter KT_SITZ_AUFGABE=0.2 für den alten Stand.

## 284 Bindung nach 115 bleibt nach dem Austritt (Berichtigung, Nachtrag 1 zu Folgeauftrag zu Bericht v33, Schalter KT_AUS=sitz_austritt)

Kein neuer Doc-Text. Der Code folgt jetzt dem Doc zu 115. Gebunden ist, wer bei der letzten Knessetwahl Mitglied einer Partei mit Sitzen war. Der Code band nur, solange die Person noch in dieser Partei war. Wer austrat und später als Parteiloser einer anderen Partei mit Sitzen beitrat, zahlte keine Kosten.

Warum. Gegenprobe v372 (Startwerte 100 bis 135). Ya'alon geht in 9 von 36 Läufen 2017 bis 2019 über Austritt zu Kulanu, echt gab er den Sitz auf und gründete später. Die Rückkehr in die eigene Partei bleibt frei, ebenso Gründung, Partei ohne Sitze, Abspaltung eines Flügels und gemeinsame Liste. Code kern/politiker.py (gebunden, SITZ_AUSTRITT). Gemessen ab v374.

## 285 Auch die stärkste Partei einer alten Liste verlangt Plätze nach ihrer Umfrage (FAA, Folgeauftrag zu Bericht v34, Entscheidung 1, Berichtigung nach dem Doc, Schalter KT_AUS=kopf_fordert)

Kein neuer Doc-Text. Das Doc (Ablauf beim Ereignis Listen, Runde 1, „Jedes Mitglied prüft sie … Wer nach seiner eigenen Umfrage mindestens einen Sitz mehr verdient … verlangt die fehlenden Plätze“) nimmt niemanden aus. Der Code fragte die stärkste Partei der Liste nicht. Geber wie bei allen anderen, nie die fordernde Partei selbst.

Warum. Spur Bericht v34 (Läufe 0 und 2, November 2019), Ta'al hat 33 bis 38 % der Stimmen der Liste, der alte Schlüssel gibt 15 %. Gemessen v385, Band unverändert, die Liste hält, Ta'al bekommt 3 bis 4 Plätze. Code kern/vt/block3.py (KOPF_FORDERT).

## 286 Beitritt einer Partei ohne Ergebnis auf der Kernachse eines Überzeugten (FJ, Folgeauftrag zu Bericht v34, Entscheidung 2, stärkere Fassung, Schalter KT_AUS=anliegen_beitritt)

Abschnitt Politiker, Groll gegen die eigene Partei, neue Zeile nach „Entscheidung gegen die Kernachse“. „Beitritt ohne Anliegen | Tritt die Partei einer Regierung bei (Bildung oder Erweiterung) und kommt im Abkommen auf der Kernachse eines Überzeugten in ihr nichts für ihn heraus (kein Koalitionsgesetz der Partei auf dieser Achse, kein Ressort der Partei, dessen Hauptachse sie ist), zählt das für ihn wie eine Entscheidung gegen seine Kernachse, 30 mal Typ mal Anteil (S). Kernachse ist hier sein Anliegen (die Achse mit der größten Abweichung von der Mitte seines Milieus). Vorbild Orly Levy 2016 beim Eintritt von Yisrael Beiteinu“.

Warum. Entscheidung 13 zu v33 in der schwachen Fassung (Zugeständnis an Partner, bei Levy 5,6 Punkte) zeigte keine Wirkung (v378, v379). Jetzt bei Levy (Überzeugter 1,5, pragmatisch 0,5) 22,5. Code kern/politiker.py (beitritt_anliegen), die schwache Fassung über KT_AN=anliegen_schwach.

## 287 Milieu-Verhältnisse wirken beim Volkstribun auch auf sein Ansehen als Kandidat anderthalbfach (FV, Folgeauftrag zu Bericht v34, Entscheidung 4, Berichtigung nach dem Doc, Schalter KT_AUS=tribun_kand)

Kein neuer Doc-Text. Das Doc sagt beim Volkstribun „Milieu-Verhältnisse wirken bei ihm anderthalbfach“. Der Code wandte das nur auf die Verhältnisse seiner Partei an, nicht auf sein Ansehen als Kandidat je Milieu (bel_rel). Gemessen v376 mit Bühne, ohne messbare Wirkung auf Otzma. Code kern/waehler.py (chefs_setzen, TRIBUNE), kern/modell.py.

## 288 Krieg verschiebt die Kommunalwahl (FY, Folgeauftrag zu Bericht v34, Entscheidung 8, Werte S, Schalter KT_AUS=krieg_kommunal)

Abschnitt Kommunalwahlen und Regionen, Tabelle, Zeile Termin. Anfügen „Beginnt ein Krieg (Überfall oder großer Einsatz, Umfang groß oder Kontrolle), verschiebt die Regierung die Kommunalwahl, die in den nächsten 6 Monaten ansteht, um 4 Monate (S). Vorbild Oktober 2023, verschoben auf den 27. Februar 2024 mit breiter Mehrheit. Je Termin einmal.“

Warum. Pascal (Entscheidung 8). Für die Knessetwahl gibt es keinen Auslöser, der das Gesetz Wahlen verschieben einbringt (geprüft, kern/koalition.py kennt nur die Wirkung beim Beschluss, eingebracht wird es nur über die Prioritäten). Deshalb der Vorschlag aus Bericht v34. Gemessen ab v389 (Messgröße verschoben im Verlaufstest). Code kern/kommunal.py (krieg_verschieben), Aufruf je Woche in kern/spiel.py nach dem Land.

## 289 Yariv Levin und Tzipi Hotovely prinzipientreu (FF, Folgeauftrag zu Bericht v34, Entscheidung 3, Startdaten)

Abschnitt Startdaten der Politiker, Likud. Levin „Loyalist, kompromisslos“ wird „Loyalist, prinzipientreu“, Hotovely „Überzeugte, kompromisslos“ wird „Überzeugte, prinzipientreu“.

Warum. Kein Beleg für einen Austritt oder eine Abstimmung gegen die Partei (Frage FF aus Bericht v33). Daten daten/politiker_2015.json und daten/personen2015.json.

## 290 Bei der Verteilung nimmt jeder Partner zuerst sein erstes Wunschressort (Folgeauftrag zu Bericht v34, Entscheidung 6, Regel von Pascal für alle, gilt nur mit den kleinen Ministerien, Schalter KT_AUS=erster_wunsch)

Abschnitt Verteilung der Ressorts nach Gewicht (Paket kleine Ministerien). Vor „Reihum wählt die Partei mit dem größten offenen Anspruch“ einfügen „Zuerst nimmt jeder Partner (nicht der Regierungsbildner), nach offenem Anspruch, nur sein erstes Wunschressort, wenn es frei ist, keine Bedingung eines anderen Partners ist und sein Gewicht in seinem offenen Anspruch liegt. Vorbild 2015, jeder Partner bekam sein Kernressort, der Likud den Rest.“

Warum. Entscheidung 6 nach Bericht v34 (FS, B). Code kern/vt/vtest.py (_verteilen_gew). Gemessen v391 (mit B und FX).

## 291 Keine rote Linie ab Beziehungswert −60 zwischen Partnern (R1, Folgeauftrag zu Bericht v34, Berichtigung nach dem Doc, Schalter KT_AN=bw_linie für den alten Stand)

Kein neuer Doc-Text. Das Doc kennt rote Linien zwischen Partnern nur ab Groll 60 (Abschnitte Summe der Partner und Vertrauen). Ein Beziehungswert unter 0 kostet dort Wert durch 5. Der Code machte seit af0a66d einen Beziehungswert unter −60 zur roten Linie und schloss damit die Koalition von 2021 aus (Ra'am zu Likud −63, Jüdischem Heim −81, Tkuma −88, Yisrael Beiteinu −100). Die Kosten bleiben (Beziehungswert durch 5, Ärger der Wähler, Grenze nach Anteil des Chefs). Keine neue Schwelle, keine Ausnahme je Partei. Code kern/vt/vtest.py (rote_linie). Gemessen ab v392. Andere Stellen mit −60 (Listen in kern/vt/block3.py summe, Ratskoalitionen in kern/kommunal.py) gehören nicht zur Regierungsbildung und bleiben, Frage im Bericht v35.

## 292 Lieberman 2026, Vorbild in der Zeile Partner und Tolerierer berichtigt (R6, Folgeauftrag zu Bericht v34)

Abschnitt Verhandlungen, Tabelle, Zeile Partner und Tolerierer. Suchen „Vorbild ist Lieberman, der 2021 mit Ra'am koalierte und 2026 schon die Stützung von außen durch Ra'am oder die Gemeinsame Liste ablehnte“. Ersetzen „Vorbild ist Lieberman, der 2021 mit Ra'am koalierte, nach der Wahl 2026 zuerst eine Minderheitsregierung mit Stütze der arabischen Parteien ablehnte und Ende November 2026 dann selbst für eine Regierung unter Eisenkot warb, die sich auf UTJ und Ra'am stützt (Times of Israel, 27. November 2026)“.

Warum. Quelle geprüft. Times of Israel, Shalom Yerushalmi, 27. November 2026, „In spectacular flip-flop, Liberman has become the architect of a minority government“. Liberman hatte vor der Wahl versucht, Ra'am von der Wahl auszuschließen, und warb danach dafür, sich auf Ra'am zu stützen (Ra'am stimmt zu oder enthält sich). Vorher lehnte er eine Minderheitsregierung mit Stütze der arabischen Parteien ab (Ynet, Jerusalem Post, Beiträge auf X). Die Seite der Times of Israel nennt in einer Randspalte die Vereidigung am 10. Dezember 2026 mit 58 zu 50 Stimmen, das ist nicht Teil des Artikels und hier nicht übernommen.

## 293 Pragmatische Wähler belohnen die Chance zu regieren (R3, Folgeauftrag zu Bericht v34, Regel von Pascal, Lücke im Doc, Stärke S, Standard aus bis Frage FAJ, an mit KT_AN=reg_chance, Stärke zum Messen KT_REG_BETA)

Abschnitt Pragmatisch, prinzipientreu und kompromisslos, nach der ersten Tabelle neuer Absatz. „Belohnt Regierungsbeteiligung heißt auch vor der Wahl. Pragmatische Wähler bekommen für jede Partei, die für sie in Frage kommt, einen Bonus im Nutzen von 0,2 mal der Chance der Partei, nach der Wahl zu regieren oder eine Regierung zu tolerieren (S). Die Chance kommt aus der Sondierung der Regierungsbildung mit den Sitzen der Umfrage (Markierungen ohne verdeckten Wert, mit Minderheitsoptionen, wenn ein Kandidat keine Mehrheit hat). Je Kandidat zählen die Optionen, bei denen alle ja sagen, Gewicht des Kandidaten Sitze zum Quadrat durch die Summe der Quadrate, Chance der Partei ist der Anteil dieser Optionen, in denen sie Partner oder Tolerierer ist. Prinzipientreue und Kompromisslose bekommen keinen Bonus. Im Wahlkampf voll, dazwischen halb wie der Bonus für das Amt. Gerechnet im Wahlkampf alle 4 Wochen und vor der Wahl, sonst alle 26 Wochen (Ü). Bis zur Startwahl 2015 gilt die Chance zum Start, mit der die Startwahl geeicht ist. Quelle Bargsted und Kedar, Coalition-Targeted Duvergerian Voting, AJPS 53 (2), 2009, 307 bis 323 (Israel 2006).“

Warum. Pascal (R3). Das Doc versprach „belohnt Regierungsbeteiligung“, gebaut waren nur der Blick zurück (Ergebnisse 1,5-fach) und die Wirksamkeit an der Hürde. Code kern/waehler.py (reg_matrix, REG_CHANCE), kern/regierung.py (chance_regieren, chance_parteien), kern/spiel.py (umfrage), kern/wahlkampf.py (kalibrieren). Stärke 0,2, weil die feste Prüfung test_richtung bei 0,25 und mehr eine Umkehrung zeigt (Kahanisten, Tkuma pragmatisch 19,6 gegen kompromisslos 19,6, bei 0,5 18,0). Messung v394 mit 0,5 (feste Prüfung rot), v397 mit 0,2. Stand der Entscheidung über den Standard im Bericht v35.

## 294 Chance zu regieren beim Ereignis Listen für Parteien außerhalb beider Lager (R5, Folgeauftrag zu Bericht v34, Entscheidung 10, Vorschlag, Standard aus, KT_AN=chance_liste)

Kein Doc-Text, solange Vorschlag. Bei der alten Liste rechnet jede Partei außerhalb beider Lager die Chance zu regieren aus der Sondierung, auf der Liste gegen allein (Probe-Fraktion), mal ihren Sitzen durch 61 mal Gesamtgewicht mal 5 mal Ämtergewicht. Für die Umfrage mit getrennten Listen beim Ereignis Listen bekommt sie ihre Chance allein für die pragmatischen Wähler (293), unter der Bedingung, dass sie die Hürde schafft (Annahme, Frage im Bericht v35). Code kern/regierung.py (chance_probe), kern/vt/block3.py, kern/listenereignis.py. Messung v396.

## 295 Koalitionsgesetz des Neuen scheidet aus, wenn es ein Kerninteresse eines alten Partners trifft (Berichtigung nach dem Doc zu 182, Bericht v35, Schalter KT_AUS=erw_ki)

Kein neuer Doc-Text. 182 sagt „fällt einer unter −15 oder trifft es sein Kerninteresse, scheidet es aus“. Der Code prüfte nur die Summe, das Kerninteresse wirkte allein über die Summe der Klientelparteien (−999). Jetzt scheidet das Gesetz auch aus, wenn der Neue es bewegen will und ein alter Partner, für dessen Zielmilieus es ein Kerninteresse ist, nicht in dieselbe Richtung will. Feste Tests grün. Lauf 13 (v392) mit dem Vorschlag FAH (KT_AN=ki_einstaat), die Vereinte Liste bekommt statt des gemeinsamen Staats das Mietrecht, kommt aber trotzdem in die Regierung (ihre Summe +4,4, Likud −13,2 über der Grenze −15). Code kern/koalition.py (nachverhandlung).

## 296 Gemeinsamer Staat mit gleicher Staatsbürgerschaft als Kerninteresse (dagegen) der rechten Milieus (FAH, Folgeauftrag zu Bericht v35, Entscheidung 2, Schalter KT_AUS=ki_einstaat)

Abschnitt Kerninteressen, Tabelle, neue Zeile. „Gemeinsamer Staat mit gleicher Staatsbürgerschaft | Nationalreligiöse, Traditionelle, Säkulare Peripherie, Russischsprachige | dagegen“.

Warum. Pascal (FAH). Lauf 13 (v392), die Vereinte Liste bekam das Gesetz als Koalitionsgesetz und der Likud nahm es hin, weil es für kein Milieu ein Kerninteresse war. Quelle IDI 2021 (Jerusalem Post, „With only 40 percent support, Israelis still think 2 states best option“), 71,1 % der jüdischen Israelis halten einen Staat mit gleichen Bürgern für unannehmbar, 14,1 % für annehmbar. Mit 295 scheidet das Gesetz für Partner aus, deren Zielmilieus es betrifft. Feste Tests grün. Code kern/vt/abgeleitet.py (KI_MIL).

## 297 Ärger über eine gemeinsame Liste als Partner, das Mitglied mit dem meisten Ärger zählt (FAE b, Folgeauftrag zu Bericht v35, Standard seit Bericht v36, Schalter KT_AUS=liste_max)

Abschnitt Milieus, Tabelle Wofür, Zeile Ärger über Koalitionen, Satz ergänzt. Suchen „Je Stufe Abneigung geht ein Anteil von 5 % des Milieus (S).“ Ersetzen „Je Stufe Abneigung geht ein Anteil von 5 % des Milieus (S). Ist der Partner eine gemeinsame Liste, zählt je Milieu das Mitglied, das den meisten Ärger bringt, mit den Wählern und der Position dieser Partei, denn die Wähler sehen eine Liste als Ganzes (siehe Vorauswahl).“

Warum. Pascal (FAE b). Der Code nahm die Wählermischung der ganzen Liste und die Position des Hauptmitglieds (bei der Vereinten Liste Hadash). Gilt in der Vorschau der Verhandlung (vtest.aerger_sitze, damit auch in Nachverhandlung, Alternativregierung und Tolerierung, alle rechnen mit summe) und in der Wirkung im Wählermodell (milieus._stufen_gegen). Die Wählermischung jeder Partei kommt aus der letzten Umfrage (spiel._lager_neu, Schlüssel „M:Partei“). Zum Messen der Eichung (FAE a) zusätzlich KT_AERGER_F, Faktor auf Vorschau (ALPHA) und Wirkung (AERGER_STUFE) zugleich, Standard 1. Gemessen v404 (297), v405 (mal 1,5), v406 (mal 2) gegen v402. Der Faktor bleibt 1, weil Bennett 2021 damit schon im Bereich der echten Verluste liegt und mit 1,5 Yisrael Beiteinu Ra'am auch als Tolerierer ablehnt (Lauf 2, Februar 2021). Gantz 2020 lässt sich über den Ärger über Partner nicht erreichen (Frage FAM 1).

## 298 Wert eines Ressorts in der Verteilung aus dem vermiedenen Groll (FAG, Folgeauftrag zu Bericht v35, Entscheidung 3, Messschalter KT_AN=klein_groll, nur mit kleine_ministerien)

Abschnitt Verteilung der übrigen Ressorts, kein Text, solange Messung. Ein Ressort ist einer Partei in der Verteilung zusätzlich so viel wert wie der Groll, den es bei ihrem besten Kandidaten ohne Amt vermeidet, gerechnet wie Übergangen (30 ohne Amt mal Typ und Anteil, für den Verhandler durch 4, beim Loyalisten doppelt, Anspruch nach Rang gegen die Erwartung der Partei). Der Wert gilt in beiden Regeln der gewichteten Verteilung, Wert über 0 und FX (relativ). Code kern/vt/vtest.py (_leute, groll_vermieden, _rwert, _verteilen_gew).

## 299 Netz im Negev, ein Teil der Beduinen wählt nach dem örtlichen Netz (FAK, Folgeauftrag zu Bericht v35, Entscheidung 4, Standard seit Bericht v36, Schalter KT_AUS=netz_negev, Anteil 0,7 geeicht, KT_NETZ)

Abschnitt Ausnahmen, nach dem ersten Satz neu. „Bei den Beduinen im Negev wählt ein Anteil von 70 % der arabischen Bürger der Restregion Süd nach dem örtlichen Netz (geeicht). Wer ein Netz hat, steht in den Parteidaten wie der Rat der Ultraorthodoxen, 2015 Ra'am über den südlichen Zweig der Islamischen Bewegung. Auf einer gemeinsamen Liste gehen die Stimmen an die Liste, allein an die Partei. Tritt sie nicht an, wählt der Anteil wie alle.“

Warum. Pascal (FAK). Quellen, Dayan Center, Religion and Politics in the Negev (Juni 2026), Kraft der Islamischen Bewegung über Dienste und Gemeinderäte auf Grundlage der Stammesstruktur. Dayan Center zur Wahl 2021, in der beduinischen Peripherie im Süden 82,1 % für Ra'am. IDI und Dayan Center zur Wahl 2022, der Negev brachte Ra'am wie 2021 etwa anderthalb Sitze. Eichung (uebergabe/diag/netz_eichung.py, Lauf 2, Februar 2021), Ra'am allein 2,23 % ohne Netz, 3,10 % mit 0,7 (Zuwachs etwa 0,9 Punkte, die Stimmen der arabischen Bürger der Restregion Süd sind im Spiel etwa 1,6 % aller Stimmen, Ra'am kommt dort so auf etwa 1,25 % aller Stimmen, gleich anderthalb Sitzen). Der Rest bis 3,79 % fehlt außerhalb des Negev. Gemessen v409 gegen v402, Startwahl im Band, feste Tests grün (12), Ra'am tritt in 2 von 36 Läufen ab der zweiten Wahl allein an (4 bis 6 Sitze, Hadash, Ta'al und Balad 7 bis 10), sonst nichts verändert (11 außerhalb des Bands wie v402). Code kern/modell.py (NETZ, _netz_liste, region, _land_neu).

## 300 Ein Gesetz empört nur, wenn es den Stand vom Milieu weg bewegt (Schritt 7, Folgeauftrag zu Bericht v35, Berichtigung nach dem Doc, Standard seit Bericht v37 nach Entscheidung FAM 4, Schalter KT_AUS=empoerung_richtung)

Kein neuer Doc-Text, der Abschnitt Gegenreaktion sagt „verhasstes Gesetz beschlossen“ mit dem Beispiel Öffnung der Abriegelung von Gaza für die rechten Milieus. Der Code prüfte nur, ob der neue Stand jenseits der Schmerzgrenze liegt, auch wenn das Gesetz den Stand auf das Milieu zu bewegte. Lauf 0, Juli 2015, Gelder der Autonomiebehörde von überweisen auf Abzug der Zahlungen an Häftlinge (101 dafür), Empörung +15 bei Säkularem Zentrum, Traditionellen, Nationalreligiösen und Russischsprachigen. Code kern/themen.py (empoerung_beschluss), kern/koalition.py (Aufruf mit dem Stand vorher).

## 301 Keine Linie bei Beziehungswert −60 auch beim Ereignis Listen und in Ratskoalitionen (FAD, Folgeauftrag zu Bericht v35, Entscheidung 8, Berichtigung nach dem Doc wie 291, Schalter KT_AN=bw60_alt)

Kein neuer Doc-Text. Das Doc kennt die Linie nicht (wie bei 291). Gemessen v410 (ohne die Linie in kern/vt/block3.py und kern/kommunal.py) gegen v402. Das Ergebnis ist in allen 36 Läufen gleich (gleiche gemeinsame Listen bei allen 296 Ereignissen Listen, 11 außerhalb des Bands, keine Ratskoalition mit einem Paar unter −60), die Linie griff also nie. Deshalb weg. Die Messung der Ratskoalitionen (rat_bw60 im Verlaufstest) bleibt.

## 302 Angekündigte Linien, Vorbild nur noch Bennett 2021 (FAM 1, Folgeauftrag zu Bericht v36, Entscheidung 3 von Pascal vom 13. Dezember 2026)

Abschnitt Verhandlungen, Absatz nach den angekündigten Linien (Zeile 5021 in Konzept v338). Suchen „und über den Ärger der Wähler über Partner, der Gantz 2020 und Bennett 2021 getroffen hat.“ Ersetzen „und über den Ärger der Wähler über Partner, der Bennett 2021 getroffen hat.“

Warum. Pascal (FAM 1). Gantz 2020 lässt sich über den Ärger über Partner nicht erreichen (Vorschau 17 % Verlust, echt 47 %, Bericht v36 Schritt 2), echt war es der Bruch seines Versprechens. Kein Code. Der Faktor auf den Ärger bleibt 1, die Wirkung mal 1,7 (KT_AERGER_WIRK, v420) kommt nicht.

## 303 Kosten der Minderheit halb für Sitze, die ein Tolerierer deckt (FAM 6, Folgeauftrag zu Bericht v36, Entscheidung 1 von Pascal vom 13. Dezember 2026, Änderung am Doc, Schalter KT_AUS=minderheit_halb)

Abschnitt Verhandlungen, Minderheitsregierung, neue Zeile nach Tolerierer. „Kosten der Minderheit | der Regierungsbildner zahlt in seiner Summe 5 je Sitz, der der Koalition zur Mehrheit fehlt (Entscheidung V). Sitze, die ein Tolerierer der Option deckt, zählen halb, wie Tolerierer überall halb zählen. Ganz entfallen sie nicht, weil der Tolerierer danach frei abstimmt (Bennett 2022). (13. Dezember 2026)“

Warum. Pascal (FAM 6). Code kern/vt/vtest.py (summe, MINDERHEIT_HALB). Gedeckt sind höchstens die fehlenden Sitze, gezählt die Sitze der Tolerierer der Option.

## 304 Minderheit vergleicht in der Nachverhandlung mit dem Weiterregieren (FAN 1, Folgeauftrag zu Bericht v37, Entscheidung 1 von Pascal vom 13. Dezember 2026, Änderung am Doc, Schalter KT_AUS=nv_vergleich)

Abschnitt Verhandlungen, Minderheitsregierung, Zeile Computer. Suchen „bildet sie nur, wenn er keine übrige Mehrheitsoption hat, bei der Regierungsbildung wie in der Nachverhandlung.“ Ersetzen „bildet sie nur, wenn er keine übrige Mehrheitsoption hat, bei der Regierungsbildung wie in der Nachverhandlung. Regiert er schon als Minderheit mit Tolerierer, nimmt er in der Nachverhandlung eine Mehrheit nur, wenn sie für ihn besser ist als die Minderheit mit Tolerierer (seine Summe mit den Kosten der Minderheit, gedeckte Sitze halb). (13. Dezember 2026)“

Warum. Pascal (FAN 1). Vorher nahm der Regierungschef jede Mehrheit mit einer Summe über 0, so holte eine vom Likud tolerierte Regierung mit Yisrael Beiteinu die Vereinte Liste herein (v418 Lauf 1, v422 Lauf 16). Gemessen v424 und v425 (Bericht v37), keine arabische Liste mit Likud, JH, Bennett oder YB in 72 Läufen. Code kern/koalition.py (nachverhandlung, NV_VERGLEICH).

## 305 Belohnt Regierungsbeteiligung, Doc an den Code angeglichen (FAN 2, Folgeauftrag zu Bericht v37, Entscheidung 2 von Pascal vom 13. Dezember 2026)

Abschnitt Pragmatisch, prinzipientreu und kompromisslos, erste Tabelle, Zeile Pragmatisch. Suchen „| Pragmatisch | belohnt Regierungsbeteiligung und Ergebnisse, nimmt Zugeständnisse hin |“ Ersetzen „| Pragmatisch | belohnt Regierungsbeteiligung im Nachhinein über die Ergebnisse, nimmt Zugeständnisse hin |“

Nach der Tabelle neuer Absatz. „Eine Belohnung schon vor der Wahl für die Chance zu regieren (Bonus 0,2 mal Chance aus der Sondierung, nur im Wahlkampf gerechnet) ist als Regel wählbar (KT_AN=reg_chance) und im Standard aus. Grund, sie kostet etwa 32 s je Lauf (Dauer etwa 2200 bis 2400 s), bringt Regierungen des Likud mit der Vereinten Liste über die Nachverhandlung zurück und drückt die Rotation unter ihren Bereich (Messungen v427 bis v430). Quelle der Regel Bargsted und Kedar, Coalition-Targeted Duvergerian Voting, AJPS 53 (2), 2009.“

Warum. Pascal (FAN 2). Doc und Code stimmen damit überein. Der Vorschlagstext aus 293 entfällt.

## 306 Gescheiterte Optionen zählen nicht mehr als andere Option, tote Optionen verbrauchen keinen Versuch (Folgeauftrag zu Bericht v37, Punkt 3 c, Berichtigung nach dem Doc, Schalter KT_AUS=alt_gescheitert und KT_AUS=tol_frisch)

Kein neuer Doc-Text. a) 224 sagt, der Verhandler gibt nur zu, was ihn nicht unter seine beste andere Option bringt (nachgeben, ablehnen oder andere Option). Der Code nahm dafür auch Optionen, die in derselben Regierungsbildung schon gescheitert waren. Jetzt zählen nur die übrigen Optionen (Doc Auswahl, „wählt eine der übrigen Optionen“). b) Lücke 266 (eine gescheiterte Kombination mit unverändertem Angebot fällt heraus, der Computer weicht auf die nächste aus, statt den Versuch zu verbrauchen) galt nur für die Bildung mit Mehrheit, nicht für die Bildung mit Tolerierern. Dort verbrauchte jede schon versuchte oder chancenlose Option einen Versuch, die Minderheiten kamen erst dazu, wenn alle Mehrheitsoptionen gescheitert waren, und die drei Versuche des Kandidaten reichten dafür nicht. Gefunden in v417 Lauf 17 (Block 60), dort kommt die Minderheit Likud, Kulanu, JH, Shas, UTJ mit Tolerierer Yisrael Beiteinu jetzt in den dritten Versuch. Code kern/vt/vtest.py (_alt_wert, _GESCH, formation_tol, TOL_FRISCH). Zur Diagnose KT_DBG_FORM=1 (Ausgabe der Antworten je Versuch, ändert nichts).

## 307 Bis zur sechsten Umfrage seit der Wahl wartet jede Partei auch beim Neuwahlanreiz (Folgeauftrag zu Bericht v37, Punkt 3 c, Berichtigung nach dem Doc, Schalter KT_AUS=anreiz_warten)

Kein neuer Doc-Text. Abschnitt Neuwahlanreiz, Zeile Wissen (doc_aenderungen 35) „Gibt es noch keine sechs Umfragen seit der Wahl, rechnet sie mit ihren jetzigen Sitzen und wartet so von selbst.“ Mit den jetzigen Sitzen allein wartete nur, wer nichts außer Sitzen gewinnen kann. Der Kandidat des anderen Lagers rechnet daneben mit seiner Chance auf das Amt (+50) und den erwarteten Ämtern, beides hängt nicht an der Veränderung der Sitze. Bis zur sechsten Umfrage seit der Wahl ist der Anreiz bei der wöchentlichen Entscheidung jetzt höchstens 0, wie es die Zeile sagt. Die Rechnungen vorab, ob jemand eine neue Regierung gleich wieder sprengen würde (Entscheidung B) und ob der Erste die Rotation hält, rechnen weiter mit dem Anreiz nach dem Warten, wie er später gilt. In der ersten Fassung galt das Warten auch dort, Entscheidung B griff dann nach Wahlen nicht mehr, die Wahlen je Lauf fielen von 7,22 auf 6,06 und keine Regierung nach der Wahl von 116 auf 75 Fälle (v432 gegen v436, Startwerte 100). Diese Fassung ist verworfen.

Warum. In den Läufen mit der Regierung Likud, ZU, Kulanu verließ die Zionistische Union die Koalition am Tag ihres Amtsantritts (13. April 2015), um Neuwahlen zu erzwingen, danach zweite Wahl im August 2015 (v431 Lauf 12, v432 Läufe 1, 17, 34, v433 Lauf 12, v434 Läufe 1, 17, 34). Probe nachgespielt bis Juni 2016 (7 Läufe mit dieser Regierung), keine zweite Wahl, die Union bleibt. Code kern/koalition.py (neuwahlanreiz, ANREIZ_WARTEN, warten=True nur in der wöchentlichen Rechnung). Messung v439 und v440 (Bericht v38), die erste Fassung v435 und v436.

## Frage FAP (Vorschlag, Standard aus, KT_AN=kandidat_junior). Der andere Kandidat geht nicht ohne Rotation als Juniorpartner

Abschnitt Verhandlungen, Summe der Partner, neue Zeile nach Regierungswille. „Anderer Kandidat | wer selbst der andere Kandidat ist, geht ohne Rotation nur mit −20 als Juniorpartner (S). Vorbild Herzog 2015, Gespräche über die Einheit erst 2016. Gegenprobe Gantz 2020, mit Rotation zählt der Abzug nicht.“

Warum. In 4 von 36 Läufen (v433) bildet der Likud bei 61 bis 63 Sitzen mit der Zionistischen Union und Kulanu statt mit Kulanu, JH, Shas und UTJ. Der Likud bewertet die Union höher (Lauf 14, 118,2 gegen 114,5, weniger Partner, mehr Ressorts), die Union sagt ja (Summe 12,7, der Abzug als anderer Kandidat ist nur −10 im Regierungswillen). Das ist die Rechnung nach dem Doc, kein Fehler. Die alte Regel des Verhandlungstests (--kandidat, nie im Doc) zieht 20 ab. Probe nur ohne Rotation, nachgespielt bis Juli 2015, Lauf 14 und 15 bilden Likud, Kulanu, JH, Shas, UTJ, Lauf 21 und 31 weiter mit der Union (Summe der Union in Lauf 31 mit Abzug noch 8,4). Code kern/vt/vtest.py (summe, KANDIDAT_JUNIOR). Messung v441 und v442 (Bericht v38).

## 308 Ein aufgedeckter Partner zählt in der Erfolgschance erst ab seiner Ja-Grenze (FAO 1, Entscheidung von Pascal, Nachtrag 1 zu Folgeauftrag zu v37, Punkt 1, im Standard seit 14. Dezember 2026, Schalter KT_AUS=aufgedeckt_ja)

Abschnitt Verhandlungen, Ablauf Regierungsbildung, Schritt 5. Alt „Jeder Partner liegt dort mindestens bei −15, mit dem aufgedeckten Wert, wo es ihn schon gibt.“ Neu „Jeder Partner ohne aufgedeckten Wert liegt dort mindestens bei −15. Ein Partner mit aufgedecktem Wert zählt nur, wenn er mit ihm ja sagt (ab 0, der Strippenzieher ab 5). (14. Dezember 2026)“

Warum. Bericht v38, Schritt 2. Der Likud versuchte 2015 dreimal Optionen mit Yisrael Beiteinu, obwohl Lieberman jedes Mal nein sagte, die Option Likud, Kulanu, JH, Shas, UTJ kam nie dran (v422 Lauf 26). Großlauf 1 mit diesem Schalter (300 Läufe), keine Regierung aus der Wahl 2015 bei Block ab 61 in 0 Läufen. Code kern/vt/vtest.py (AUFG_JA).

## 309 Anschluss und Fusion, Gespräch nach der Regel der Not an der Hürde (Folgeauftrag zu Bericht v38, Punkt 2 c, Berichtigung nach dem Doc, Schalter KT_AUS=anschluss_gespraech)

Abschnitt Verhandlungen zwischen Parteien, Tabelle Auslöser, Zeile Bedeutungsverlust. Anfügen „Weil der Bedeutungsverlust die Not an der Hürde verlangt, gilt für das Gespräch die Regel der Zeile Hürde, das doppelte Fenster je Kernachse (50), und auf einer Achse, die für beide Kernachse ist, braucht es bei mehr als 50 Abstand ein Bindeglied, das es beim Anschluss nicht gibt. Ohne Gespräch kein Angebot.“

Warum. Der Code prüfte das Gespräch nur beim Ereignis Listen (block3.ausloeser), Anschluss und Fusion liefen ohne. Zerlegt an v439 Lauf 29 (Yisrael Beiteinu schließt sich im Oktober 2020 Tkuma an, YB bei 0,7 %, Religion 145 auseinander, für beide Kernachse) und v440 Lauf 12 (YB zum Jüdischen Heim im Dezember 2019, Religion 120 auseinander, Summe −14,7, über das Gegenangebot ja), dazu v440 Lauf 25 (Likud bei 1,8 % zu Yesh Atid im Oktober 2026, Sicherheit 61 auseinander). Mit der Regel fällt das Gespräch in allen drei weg, YB zum Likud und Kulanu zum Likud bleiben möglich (Abstand höchstens 50 auf den gemeinsamen Kernachsen). Das Lager (Zeile Hürde, „Gemeinsame Listen in Not entstehen nur innerhalb eines Lagers“) übernehme ich nicht, es steht dort nur für Listen, und beide Lagerbegriffe des Spiels hielten in den zerlegten Fällen den Likud und Yesh Atid oder die Partei Gantz im selben Lager, es hätte keinen Fall verhindert. Gemessen v443 und v444 (72 Läufe), kein Anschluss des Likud außerhalb des rechten Lagers, keiner von YB an eine religiöse Partei, Kulanu zum Likud 14-mal. Code kern/buendnis.py (pruefen, GESPRAECH_NOT).

## 310 Erweiterung vergleicht mit dem Weiterregieren (Folgeauftrag zu Bericht v38, Punkt 3 b, Berichtigung, die Prüfung aus 304 fehlte, Schalter KT_AUS=erw_vergleich)

Zu 94 und 182 (Erweiterung). Anfügen „Die Alternative der Erweiterung ist das Weiterregieren mit der jetzigen Koalition. Der Regierungschef vergleicht die breitere Regierung mit seiner Summe in der jetzigen, dazu kommt der Wert der breiteren Mehrheit. Das gilt auch, wenn er ein Gegenangebot annimmt.“

Warum. Die Erweiterung nutzt das Verfahren der Nachverhandlung, dort vergleicht seit 304 eine Minderheit mit dem Weiterregieren. Bei der Erweiterung zählte jede Summe über 0, also der Vergleich mit der Neuwahl. Gemessen Lauf 1, Oktober 2015, der Likud bewertete die Erweiterung um die Vereinte Liste mit 36,2, um die Zionistische Union mit 40,3, um Meretz mit 94,3, das Weiterregieren aber mit 116,8. Mit 310 liegen sie bei −80,6, −76,5 und −22,6, Yisrael Beiteinu bei +13,5 (mit dem Wert der breiteren Mehrheit), Eintritt April 2016 (echt Mai 2016). Gemessen v443 und v444, keine arabische Liste mit Likud, JH, Bennett oder YB. Code kern/koalition.py (nachverhandlung, ERW_VERGLEICH).

## 311 FAO 1 auch bei den Optionen mit Tolerierern (Berichtigung zu 308)

Kein neuer Doc-Text, 308 gilt in der ganzen Regierungsbildung. Der Code prüfte die Ja-Grenze für aufgedeckte Partner nur bei den Mehrheitsoptionen (vtest.formation), bei den Optionen mit Tolerierern (formation_tol) galt weiter −15. Code kern/vt/vtest.py (formation_tol, Schalter wie 308).

## 312 Nachverhandlung und Erweiterung rechnen jedes Mitglied einer gemeinsamen Fraktion (Folgeauftrag zu Bericht v40, Punkt 6 b, Berichtigung, Schalter KT_AUS=nv_mitglieder)

Kein neuer Doc-Text. Doc Verhandlungen zwischen Parteien, Trennung, Zeile mit Fraktion, „wenn ein Mitglied in eine Koalition will, die der Partner blockiert“, also kann jedes Mitglied einer gemeinsamen Fraktion eine Koalition blockieren. Die Sondierung rechnete das schon (vtest.sondierung mit --mitglieder, vtest.mark_ok bei Minderheiten), Nachverhandlung und Erweiterung rechneten nur mit dem Kopf der Liste. Jetzt rechnet dort jedes weitere Mitglied mit seinen eigenen Daten (vtest.als_mitglied). Ein alter Partner, bei dem ein Mitglied unter −15 liegt, verhindert die Option wie der Kopf selbst, ein neuer Partner kommt nur, wenn jedes Mitglied ja sagt (Ja-Grenze seines Chefs).

Warum. Großlauf 2, in allen drei Fällen mit der Vereinten Liste (385 Erweiterung um die Vereinte Liste mit Kulanu und YB in einer Liste, 536 und 572 mit Kulanu und YB bzw. Kulanu und Likud) saß YB oder der Likud nur als Mitglied einer Liste mit dem Kopf Kulanu in der Regierung. Code kern/koalition.py (nachverhandlung, NV_MITGLIEDER, _mitgl_summen).

## 313 Wehrdienst für Ultraorthodoxe bei der Lebenslage Soldaten und Reservisten (Nachtrag 2 zu Folgeauftrag zu Bericht v40, Punkt 1 a, Berichtigung nach dem Doc, Schalter KT_AUS=ll_wehrdienst)

Kein neuer Doc-Text. Doc Tabelle der Gesetze, Zeile Wehrdienst für Ultraorthodoxe, Lebenslage Soldaten und Reservisten. Im Code (kern/land.py LL_GESETZE) reagierten die Soldaten und Reservisten nur auf Verteidigungsbudget, Ausgleich für Reservisten und Wehrdienstdauer. Jetzt macht jede Stufe Richtung Freistellung sie unzufriedener (0,02 je Stufe und Woche wie bei jedem Stufengesetz), Richtung Pflicht zufriedener. Die Zufriedenheit wirkt über die Laune (Teil Ergebnis, nach dem Anteil der Lebenslage im Milieu, Säkulare Peripherie 12 %, Russischsprachige 6 %) auf die Regierung, und über die Haltung der Gruppen (themen.haltung_milieu, Anteil a der Lebenslage) auf die Themen.

Warum. Nachtrag 2, Punkt 1 a. Gemessen in v459 bis v462 (Bericht v41).

## 314 Antiklerikaler Flügel der Säkularen Peripherie (Nachtrag 3 zu Folgeauftrag zu Bericht v40, Punkt 2, von Pascal entschieden am 14. Dezember 2026, Anteil und Lage S, Schalter KT_AN=sek_antiklerikal, nach der Messung Standard)

Ersetzt FAW 2 und die breitere Spanne. Abschnitt Milieus, Flügel, Absatz zu den Flügeln jenseits der Spanne (173, 269). Neuer Satz. „Säkulare Peripherie, Antiklerikale Rechte 7 % aus dem Hauptflügel, säkular, rechts und gegen die Macht der Ultraorthodoxen. Lage bei Religion −80 bis −60 (Lieberman −70 und Lapid −65 liegen dort), auf den übrigen Achsen wie das Milieu, Richtung rechts bei Sicherheit und Nation. Die Bindung ist die des Hauptflügels, weil die Wähler aus ihm kommen und kein Gegenflügel jenseits der Lagergrenze sind.“ Ein Chef liegt im Milieu, wenn er auf den Achsen mit Bereich im Bereich eines Flügels und auf den übrigen in der Spanne liegt (parteien._passt).

Anteil. Quellen geben nur den Rahmen. IDI Wahlstudie 1/2019, bei den säkularen Juden 25 % rechts und 20 % Mitte-rechts. Rafi Smith (bei Hiddush 2019), die säkulare Rechte ist 10 bis 15 % aller Stimmen, viele davon Russischsprachige. IDI, 79 % der Säkularen sind für den Wehrdienst der Ultraorthodoxen. Der Flügel ist nur der Teil, dem Religion so wichtig ist, dass er bei −60 und darunter liegt, dafür gibt es keine Zahl. Deshalb an der Startwahl 2015 geeicht (S), YB in der Peripherie 17 % (Auftrag). 15 % ergaben 18,7 %, 10 % 17,6 %, 7 % 16,9 % (Standard ohne Flügel 15,7 %). Messwert KT_SEK_ANTI.

Säkulares Zentrum und Russischsprachige brauchen ihn nicht, ihre Spannen bei Religion (−100 bis −40 und −90 bis −25) decken −70 und −65 schon.

Gegenproben Startwahl siehe Bericht v41 (Sitze 2015 unverändert, der Ausgangswert eicht auf die Sitze, Block 62). Likud in der Peripherie 2015 29,6 statt 31,2 % (Frage FAY im Bericht v41), Shas hat dort keine Stimmen im Modell. Code kern/waehler.py (SEK_ANTIKLERIKAL), kern/parteien.py (_passt).

## 315 In der Personenpartei bestimmt der Chef die Richtung (Nachtrag 3 zu Folgeauftrag zu Bericht v40, Punkt 1, von Pascal entschieden am 14. Dezember 2026, Schalter KT_AN=personen_chef, nach der Messung Standard)

Ersetzt FAW 1. Abschnitt Richtung der Partei (Zielmilieus) und Programmwechsel. Neuer Absatz. „In einer Personenpartei setzt der Chef die Zielmilieus und die Richtung. Die Mitglieder sind wegen der Person da, einen Machtkampf gibt es dort nicht. Er entscheidet nach seinem Typ wie bei seinem eigenen Wunsch (Egoist und Volkstribun ziehen zum Milieu mit den meisten erreichbaren Wählern, die übrigen zum eigenen Milieu). Abspaltung und Groll der Gruppen bleiben, wie sie sind.“ Erst nach der Startwahl (S, Frage FBA im Bericht v41), sonst verschiebt der Wechsel im Januar 2015 die geeichte Startwahl.

Code. kern/parteien.py richtung, bei einer Personenpartei mit Schalter kein Konto aus Druck und Gegendruck, der Wunsch des Chefs gilt sofort (mit den Sperren und dem Groll der Gruppen beim Aufgeben eines Milieus wie im Machtkampf). programmwechsel, der Druck der Mitglieder auf das Programm entfällt bei Personenparteien. Wo sonst noch der Machtkampf der Mitglieder die Richtung bestimmt, geprüft (Bericht v41, Abschnitt 8).

## 316 Verhindern wird belohnt wie Durchsetzen (Nachtrag 3 zu Folgeauftrag zu Bericht v40, Punkt 3, von Pascal entschieden am 14. Dezember 2026, Stärken S, Schalter KT_AN=verhindern, nach der Messung Standard)

Abschnitt Wählermodell, nach Drohung. Neuer Absatz. „Verhindern. Senkt eine Partei die Drohung gegen ein Milieu oder eine Lebenslage, wird ihr das angerechnet wie ein durchgesetztes Gesetz, das den Wunsch erfüllt. Maß ist die Drohung (Schärfe mal Macht), gezählt wird nur, was sonst durchgekommen wäre. Die Gutschrift geht als Laune nur an die verhindernde Partei, so groß wie die Freude des Milieus über einen Beschluss plus das Viertel für die einbringende Partei (9,4 bei einem ganzen Kerninteresse, S). Bei einer Lebenslage zählt ihr Anteil im Milieu. Je Milieu zählt die größte Senkung über seine Gesetze, nicht die Summe, denn wer eine Regierung verhindert, verhindert nicht jedes Gesetz, das eine ihrer Parteien will (eine Regierung beschließt etwa 6 im Jahr). Die Drohung gilt hier für jedes Gesetz an einem Kerninteresse oder einer Lebenslage des Milieus, nicht nur für aktuelle Themen, weil das Verhindern selbst der Anlass ist.“

„Wann es zählt. Regierung ablehnen, wenn keine Regierung zustande kommt und die Option des größten Kandidaten nur an dieser Partei scheiterte (Mittelwert über diese Optionen), oder wenn sie die gebildete Regierung wegen der Neuwahl ablehnt. Koalition verlassen und Neuwahl auslösen, wenn die übrigen danach keine Mehrheit haben. Gegen eine Vorlage stimmen, wenn das eigene Nein den Ausschlag gab. Im Kabinett blockieren, wenn die Vorlage sonst eine Mehrheit hätte, einmal je Vorlage und Regierung.“

„Sichtbarkeit. Regierung ablehnen, Koalition verlassen und Neuwahl auslösen sind immer sichtbar. Blockieren in Abstimmung und Kabinett nur, wenn die Partei es öffentlich macht, das kostet Groll 5 bei den Chefs der blockierten Parteien (S). Volkstribun immer öffentlich, Strippenzieher nie, die übrigen wägen ab, Gewinn bei den eigenen Zielmilieus gegen Groll mal 0,2 je blockierte Partei (S), ohne Schwelle. Die Gegenwirkung bleibt, der Ärger der Wähler über das Verweigern läuft weiter wie bisher.“

Lebenslagen. Die Drohung im Doc gilt nur für Kerninteressen (Gegenreaktion, Zeile Drohung). Die Erweiterung auf die Lebenslagen ist Teil der Entscheidung (Punkt 3 b) und gilt hier nur für die Gutschrift beim Verhindern, die Empörung aus der Drohung bleibt bei den Kerninteressen (Frage FAZ im Bericht v41). Damit zählt Wehrdienst für Ultraorthodoxe bei den Soldaten und Reservisten (313).

Abweichung vom Doc, Kabinett. Doc Eingriff in ein fremdes Ressort, Zeile ohne Zustimmung, „es zählt nicht als blockiertes Gesetz“. Die Entscheidung nennt das Kabinett ausdrücklich, deshalb zählt die Blockade dort jetzt beim Verhindern (nur für die Gutschrift, Zufriedenheit unverändert). Verhandlungsfenster, Nachverhandlung und Erweiterung als Blockade einzelner Vorlagen sind nicht gebaut, dort gibt es keine Vorlage, die sonst durchkäme (die Ablehnung einer Regierung zählt oben).

Code kern/verhindern.py, Aufrufe in kern/spiel.py (nach der Regierungsbildung), kern/koalition.py (Austritt, Austritt für Neuwahlen, Auflösungsgesetz, Abstimmung, Kabinett).

## 317 Bildschirme zu 314 bis 316 (Nachtrag 3 zu Folgeauftrag zu Bericht v40, Punkt 5, von Pascal entschieden, nichts gebaut, Punkt für die UI-Liste)

Tab Bildschirme.

Abstimmung, Kabinett, Verhandlungsfenster, Nachverhandlung, Erweiterung. Nach einem blockierten Vorhaben neuer Knopf „Öffentlich machen“ mit Vorschau „Gewinn bei Milieu X etwa +Y, Groll bei Partei Z +5“.

Nachrichten und Zeitung. Neue Meldung „Partei A verhindert B gegen C (Schutz für Milieus)“, bei Computerparteien nach ihrem Typ (Volkstribun immer, Strippenzieher nie, die übrigen nach der Abwägung), Regierung ablehnen, Koalition verlassen und Neuwahl auslösen immer.

Milieus. Flügel der Säkularen Peripherie mit der neuen Zeile „Antiklerikale Rechte, 7 %“.

Parteizentrale. Bei einer Personenpartei Hinweis „In einer Personenpartei setzt der Chef die Zielmilieus“, beim Spieler als Chef ohne Machtkampf der Mitglieder.

## 318 316 im Standard, 314 und 315 nicht (Nachtrag 3 zu Folgeauftrag zu Bericht v40, „gemessen, danach geht es in den Standard, wenn Band und feste Tests halten“, 15. Dezember 2026)

Kein neuer Doc-Text, Eintrag 316 gilt jetzt ohne Schalter, Messschalter KT_AUS=verhindern. 314 bleibt hinter KT_AN=sek_antiklerikal, das Band hält nicht (Standard mit 314 und 316 10 und 11, mit 316 allein 8 und 8 wie der alte Standard, v479, v480 gegen v482, v483, Frage FBD im Bericht v41). 315 bleibt hinter KT_AN=personen_chef, das Band hält nicht. Mit 315 verliert der Likud 2019a im Mittel 3 Sitze (v474 22,4 gegen v464 25,4, 2022 18,6 gegen 22,0), weil neue Personenparteien wie Partei Bennett (in 34 von 36 Läufen Traditionelle) und Partei Gantz (32 von 36 Russischsprachige) sofort Milieus des Likud nehmen. Der neue Standard mit 315 lag mit Startwerten 100 bei 12 gegen 8 (v476 gegen v460). Frage FBC im Bericht v41. Messungen im Bericht v41, Abschnitt 9. Band mit FAV und FAT, Startwerte 0, 9 wie ohne die drei (v464 gegen v473), Standard 8 gegen 9 (v459 gegen v470), Startwahl im Anspruch. Berichtigungen aus der Messung, Verhindern zählt je Milieu die größte Senkung (316), der Chef entscheidet erst nach der Startwahl (315), und nur der antiklerikale Flügel öffnet einem Chef ein Milieu, die Gegenflügel jenseits der Lagergrenze nicht (314, parteien._passt).

## 319 Lieberman ist Volkstribun (Folgeauftrag zu Bericht v41, Punkt 1, FAV, von Pascal entschieden am 15. Dezember 2026, Standard)

Abschnitt Personen 2015, Tabelle, Zeile Avigdor Lieberman. Statt „Strippenzieher, prinzipientreu, nachtragend“ jetzt „Volkstribun, prinzipientreu, nachtragend“, angeglichen an die Tabelle der Typen unter Zwei Ebenen (Vorbild „Lieberman 2018“). Startdaten daten.json (CHEFS), personen2015.json, politiker_2015.json. Der Schalter lieberman_volkstribun ist aus dem Code entfernt.

## 320 Bedeutungsverlust ab 20 % (FAT, von Pascal entschieden am 15. Dezember 2026, Standard)

Abschnitt Bündnisse, Auslöser Bedeutungsverlust. Statt „ab 10 % Chance zu scheitern“ jetzt „ab 20 % Chance zu scheitern“ (mit der Unsicherheit aus zwei Teilen vom 5. Dezember 2026 liegt dieselbe Umfrage bei etwa 20 %, die 10 % aus Befund 115 galten für die alte Streuung). Messschalter KT_AUS=not_20. FAU (Bewegung nach der Bindung) bleibt aus, Schalter KT_AN=not_bindung.

## 321 Beim Anschluss zählt die eigene Kernachse (FAR, von Pascal entschieden am 15. Dezember 2026, Standard)

Abschnitt Bündnisse, Gespräch über Anschluss und Fusion. Neuer Satz. „Wer sich anschließt, gibt sein Profil auf, bei der Fusion beide. Für das Gespräch zählt deshalb jede eigene Kernachse dessen, der sein Profil aufgibt (bei der Fusion beider), mit dem Fenster der Not (50 Punkte), auch wenn sie dem anderen weniger wichtig ist.“ Messschalter KT_AUS=anschluss_eigenkern.

## 322 Anschluss kostet den Chef der kleineren Partei die Spitze (FAS, von Pascal entschieden am 15. Dezember 2026, Standard)

Abschnitt Bündnisse, Anschluss, Abwägung. Neuer Satz. „Der Chef der kleineren Partei verliert die Spitze, ihr Wert wie bei der Gründung (−20 mal Ämtergewicht, beim Egoisten dreifach). Die Zusage des Ministeramts bleibt.“ Messschalter KT_AUS=spitze_preis.

## 323 In der Personenpartei entscheidet der Chef über das Konto (315 mit FBC und FBA, von Pascal entschieden am 15. Dezember 2026, Standard)

Ersetzt den Text aus 315. Abschnitt Richtung der Partei (Zielmilieus). „In einer Personenpartei setzt der Chef die Richtung. Gegendruck der Mitglieder gibt es dort nicht. Er entscheidet nach seinem Typ wie bei seinem eigenen Wunsch, aber über das Konto wie bisher, mit dem Druck für sein Milieu allein (Mitglieder aus dem Milieu und sein Zug, ohne Gegendruck, also doppelt wie bei klarer Mehrheit). Nur sein Wunsch zählt. Erst nach der Startwahl. Abspaltung und Groll der Gruppen bleiben, wie sie sind.“ programmwechsel, der Druck der Mitglieder auf das Programm entfällt bei Personenparteien (wie 315). Messschalter KT_AUS=personen_chef.

Dauer. Im Bericht v41 stand bei FBC „ein Wechsel dauert etwa ein Jahr“. Das war nicht gerechnet. Der Zug eines Politikers ist 0,2 mal Bekanntheit durch 100 (Lieberman 0,19), dazu der Anteil der Mitglieder aus dem Milieu, ohne Gegendruck doppelt. Die gemessene Dauer steht im Bericht v42.

## 324 Antiklerikaler Flügel mit 4 % (314 mit FBD und FAY, von Pascal entschieden am 15. Dezember 2026, Standard)

314 gilt ohne Schalter, Anteil 4 % statt 7 % (Startwahl 2015, YB in der Peripherie 16,5 %, Likud dort 30,3 statt 31,2 %, die Sitze bleiben). Messschalter KT_AUS=sek_antiklerikal, Anteil KT_SEK_ANTI.

## 325 FAX, FAZ und FAW (von Pascal entschieden am 15. Dezember 2026)

FAX nein, Schalter prio_gegen bleibt aus (mit FAV und Verhindern lehnt YB Regierungen mit Shas und UTJ ab 2020 schon ab). FAZ nein, die Drohung gegen Lebenslagen zählt nur für die Gutschrift beim Verhindern, Empörung bleibt bei den Kerninteressen. FAW ist erledigt, die Schalter personen_not und richtung_toleranz sind aus dem Code entfernt.

## 326 Verhindern neu gefasst (Folgeauftrag zu Bericht v41, Punkt 2, ersetzt FBB, von Pascal entschieden am 15. Dezember 2026, Standard)

Ersetzt in 316 den Absatz „Wann es zählt“. Neuer Text. „Zum Verhindern gehört, aktiv etwas zu tun. Wer nur da ist und in der Opposition sitzt, hat nichts verhindert. Gutschrift nur, wenn alle drei Bedingungen erfüllt sind. a, es wurde wirklich versucht (eine Option, die in der Bildung tatsächlich verhandelt wurde, ein eingebrachtes Gesetz, ein Vorhaben im Kabinett, eine bestehende Regierung). b, die Partei hat aktiv gehandelt (Nein in der Verhandlung, auf die sie angesprochen wurde, Stimme in der Abstimmung, Blockade im Kabinett, Austritt, Auslösen einer Neuwahl). c, ihr Handeln war entscheidend (alle anderen Angesprochenen sagten ja, ohne ihre Stimme hätte die Vorlage die Mehrheit, nach dem Austritt haben die übrigen keine Mehrheit, sie blockierte allein).“

Umsetzung. Bildung, nur die Versuche der Bildung (vtest.VERSUCHE, formation und formation_tol) mit genau einer Partei, die nicht ja sagte, dazu die gebildete Regierung, die genau eine Partei wegen der Neuwahl ablehnte. Gezählt gegen das Ergebnis der Bildung. Kabinett, ein blockiertes Vorhaben zählt nur, wenn es die einzige Blockade war, es sonst eine Mehrheit hätte und es vor dem lag, was die Partei dann einbrachte (sonst wäre es nicht gekommen). Abstimmung und Austritt wie in 316, sie erfüllen a bis c schon. Tolerierung oder Unterstützung einer anderen Regierung ist nicht eigens gebaut, ihr Nein zur versuchten Option zählt schon beim Versuch (Ü).

Bildschirme (ersetzt in 317 den Knopf). „Öffentlich machen“ erscheint nur, wenn a bis c erfüllt sind, sonst kein Knopf und keine Meldung.

## 327 Tabelle „Anteil des Chefs“ gilt für die Entscheidung des Chefs, Russischsprachige und Säkulare Peripherie +1 (Folgeauftrag zu Bericht v42, Punkt 1, FBE, von Pascal entschieden am 15. Dezember 2026, Standard)

Berichtigung einer Abweichung. Doc Parteitypen, Personenparteien, Tabelle „Anteil des Chefs“ (pragmatisch ab 0, prinzipientreu nur +1 und +2, kompromisslos nur +2). Der Code prüfte beim Wunsch eines Chefs (parteien.richtung) nur Verhältnis ab 0. Jetzt gilt die Tabelle für den Chef einer Personenpartei (323). Code kern/parteien.py richtung.

Abschnitt Lager und Unvereinbarkeiten, Tabelle Verhältnisse 2015. Zeile Säkulare Peripherie, Spalte Russischspr. von 0 auf +1, Zeile Russischsprachige, Spalte Peripherie von 0 auf +1 (beide säkular, bei der Sicherheit rechts, gegen die Macht der Ultraorthodoxen). Daten daten.json REL und kern/modell.py (_VM, Verhältnis im Wählermodell).

Abschnitt Parteitypen, Satz nach der Tabelle „Anteil des Chefs“. Statt „Bei Yisrael Beiteinu ergibt das mit Lieberman als Prinzipientreuem einen klaren Fokus auf die Russischsprachigen, dazu höchstens die Drusen (+1).“ jetzt „Bei Yisrael Beiteinu ergibt das mit Lieberman als Prinzipientreuem einen klaren Fokus auf die Russischsprachigen, dazu höchstens die Säkulare Peripherie und die Drusen (beide +1).“

Wo das Verhältnis sonst wirkt (Folgen im Bericht v43). Wähler, Ansehen eines Kandidaten im Milieu (10 mal Verhältnis zum Milieu des Kandidaten, Lieberman bei der Peripherie, Kandidaten aus der Peripherie bei den Russischsprachigen) und Vorauswahl (nur negative Werte, hier ohne Wirkung). Ärger über Koalitionen (Identität aus dem Verhältnis zu den Milieus der Wähler des Partners). Beziehungswert und Lagerwert der Parteien in Verhandlungen und Listen (block3). Gruppen und Abspaltung (nahe Gruppen ab +1, Flügel bei der Abspaltung). Machtkampf (Gegendruck, Mitglieder aus einem Zielmilieu mit +1 halten nur ein Viertel dagegen statt der Hälfte). Typ Brücke (eine Partei mit genau diesen beiden Zielmilieus ist keine Brückenpartei mehr). Kommunalwahlen.

## 328 Vorbild Lieberman bei Partner und Tolerierer (Nachtrag 1 zu Folgeauftrag zu Bericht v42, Punkt 4 a, 15. Dezember 2026)

Abschnitt Minderheitsregierung, Zeile Partner und Tolerierer. Statt „Vorbild ist Lieberman, der 2021 mit Ra'am koalierte und 2026 schon die Stützung von außen durch Ra'am oder die Gemeinsame Liste ablehnte“ jetzt „Vorbild ist Lieberman, der 2021 mit Ra'am koalierte, im Wahlkampf 2026 die Stützung von außen durch Ra'am oder die Gemeinsame Liste noch ablehnte und seit dem 10. Dezember 2026 in der Regierung Eisenkot sitzt, die Ra'am mit Ja trägt und bei der sich die Vereinte Liste enthält“. Keine Änderung an der Regel.

## 329 Enthaltung trägt eine Minderheit (FAO 2 neu, von Pascal entschieden am 15. Dezember 2026, Standard)

Nimmt in 119 (V b) den Satz „Ein Tolerierer trägt die Regierung nur mit einem Ja (Summe ab 0), eine Enthaltung (−15 bis 0) reicht nicht mehr“ zurück. Es gilt wieder Doc v338, Minderheitsregierung, „Regierung steht, wenn sie mehr Ja- als Nein-Stimmen hat“, der Tolerierer von −15 bis 0 enthält sich. Vorbild die Wahl Eisenkots am 10. Dezember 2026 (58 zu 50, Vereinte Liste enthielt sich mit 11). Der Abzug für die Minderheit beim Ministerpräsidenten (5 je fehlendem Sitz) aus 119 bleibt. Messschalter KT_AUS=enthaltung_traegt.

## 330 Gesperrte gründen nicht und führen keine Abspaltung als Chef (Folgeauftrag zu Bericht v43, Punkt 2, Berichtigung einer Abweichung)

Doc Sperre, Zeile darf nicht, „Chef der Partei und damit Spitzenkandidat“. Der Code ließ einen Gesperrten trotzdem gründen (Austritt um zu gründen, Gründung durch Parteilose) und im Streit um die Richtung als Chef der neuen Partei gehen. Fälle v487 Lauf 0 und 34, Netanyahu nach der Verurteilung (7 Jahre gesperrt) tritt eine Woche später aus dem Likud aus und gründet. Jetzt kann ein Gesperrter nicht gründen und keine Abspaltung anführen. Er darf Mitglied bleiben und wechseln. Code kern/politiker.py (gesperrt_heute, kann_gruenden, gruendungen), kern/parteien.py (richtung). Messschalter KT_AUS=sperre_gruenden.

## 331 Groll der Politiker, wenn der Chef eine verhandelte Regierung ablehnt (FBG eingeschränkt, von Pascal entschieden am 15. Dezember 2026, Schalter KT_AN=nein_groll, Standard nach der Messung offen)

Abschnitt Groll, neue Zeile. „Lehnt der Chef eine Option ab, die wirklich verhandelt wurde und an seinem Nein scheiterte (Bedingungen wie beim Verhindern), grollen die Politiker der eigenen Partei mit Ämtergewicht über 1 (Karrieristen 2, Egoisten und Strippenzieher 1,5) ihrer Partei, 15 mal Ämtergewicht (S). Austritt und Wechsel laufen über die vorhandenen Schwellen nach Typ. Kein Groll der Gruppen, keine Wirkung auf die Wähler.“ Vorbild die sechs Abgeordneten Bennetts im Dezember 2026. Pascal schrieb „Ämtergewicht ab 1 (Karrieristen, Strippenzieher, Egoisten)“, Loyalisten haben genau 1, gebaut ist über 1, damit es die drei genannten Typen sind (Frage im Bericht v44). Code kern/verhindern.py (_nein_groll).

## 332 Verhasste Partei nach der Vorauswahl der Prinzipientreuen (v44, Punkt 4, Berichtigung einer Abweichung, im Standard, Messschalter KT_AUS=verhasst_prinz)

Doc Gegenreaktion, „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt. Beides steht schon in den Daten“. Doc Vom Wähler zur Partei, Vorauswahl, „Pragmatische schließen Parteien verhasster Milieus aus, Prinzipientreue und Kompromisslose wählen nur im eigenen Lager“. Der Code nahm für die Gegenreaktion die Grenze der Pragmatischen (ein Zielmilieu mit −2). Für das Säkulare Zentrum gab es so keine verhasste Partei, es sieht kein Milieu mit −2. Mit dem Schalter gilt die Vorauswahl der Prinzipientreuen aus den Daten (Verhältnis zur Partei, Mittel über ihre Zielmilieus, unter −0,01). Die Stärke nach dem Abstand zur Spanne (ab 100 steigend bis 30 bei 140) bleibt. Beispiele mit Stärke über 0, Säkulares Zentrum gegen UTJ (135, Stärke 26), Yachad (15), Tkuma (11), Shas (8), Otzma (4), Ultraorthodoxe gegen Yesh Atid und Hatnua (26), Meretz (30), Yisrael Beiteinu (30), Nationalreligiöse gegen Meretz (15). Code kern/themen.py (_verhasst). Kein neuer Doc-Text, der Code folgt jetzt dem Doc. Kurzmessung je 12 Läufe (k501 ohne, k502 mit), Säkulares Zentrum über 50 in 0 und 23 von 288 Halbjahren (nur 2023 bis 2026), Ultraorthodoxe 38 und 124, Band 16 und 11 außerhalb, rechter Block 2022 Mitte 52,5 und 58 (echt 64). Abschlussmessung im Bericht v44.

## 333 Ab 20 Sitzen geht der Chef nicht, gezählt nach der eigenen Fraktion (v44, Punkt 2, Berichtigung einer Abweichung, Messschalter KT_AUS=chef_sitze_fraktion)

Doc Richtung der Partei, „Auch ein Chef kann so gehen, außer in einer Personenpartei und ab 20 Sitzen (S)“. Der Code zählte die Sitze unter dem Namen der Wahlliste. Die Sitze stehen aber nach Fraktionen. Bei einer gemeinsamen Liste ohne gemeinsame Fraktion oder nach einer Trennung fand er 0 Sitze, und der Chef konnte auch ab 20 Sitzen gehen. Fall v495 Lauf 6, Likud mit Yachad und Tkuma 36 Sitze, Umfrage Likud 30, Netanyahu geht im Juni 2024 im Streit um die Richtung. Jetzt zählen die Sitze seiner Fraktion. Kein neuer Doc-Text.

## 334 Zustimmung der Mitglieder im Streit um die Richtung (Nachtrag 1 und 2 zu Folgeauftrag zu Bericht v43, Schalter KT_AN=richtung_zustimmung, Standard offen)

Abschnitt Richtung der Partei, Zeile Wachsen, nach „Wer als Flügelführer oder Chef am Gegendruck hängen bleibt …“ einfügen, falls Pascal es in den Standard nimmt. „Hat der Chef einen Wunsch, stimmen die Gruppen der Mitglieder wie bei einer Herausforderung ab, ohne den Zufall, gegen den stärksten Politiker der Gegenseite (aus den bisherigen Zielmilieus oder mit einem anderen Wunsch). Liegt der Anteil der Mitglieder hinter ihm mal Treue durch 100 über der Hälfte, setzt sich seine Richtung durch, ohne Gegendruck, ohne Groll daraus und ohne Abgang. Sonst gilt der Machtkampf. In der Personenpartei bleibt es bei 315. Erst nach der Startwahl.“ Vorbild Netanyahu, Gegenbild Sharon 2005. Code kern/parteien.py (_chef_mehrheit). Ohne chef_treue zählt der Anteil allein.

## 335 Treue zum Chef (Nachtrag 1 und 2 zu Folgeauftrag zu Bericht v43, Schalter KT_AN=chef_treue, Werte S, Standard offen)

Abschnitt Chef, neuer Absatz, falls Pascal es in den Standard nimmt. „Jede Partei hat eine Treue zum Chef von 0 bis 100, die Personenpartei immer 100. Treue ist die Ausnahme, der Normalfall ist 30 (S). Nach jeder Knessetwahl rückt sie ein Viertel des Abstands auf ein Ziel zu. Ziel 30 plus 2,5 je Sitz über dem Stand bei Amtsantritt des Chefs (Mittel aus Sitzen und Umfrage, höchstens +45, darunter −2,5 je Sitz bis −20), +15, wenn die Partei heute den Ministerpräsidenten stellt und bei Amtsantritt nicht, +5 für die Regierung ebenso (S). Ein neuer Chef fängt bei 30 an. Start 2015 Likud 85 (Bezug 12 Sitze 2006), alle übrigen 30. Die Treue gewichtet die Mehrheit im Streit um die Richtung und gibt dem Chef bei Herausforderung und Wahl des Vorsitzes (Treue − 30) durch 3,5 Punkte Zustimmung bei allen Gruppen (S). Parteien mit Rat haben keine Herausforderung, dort wirkt sie nicht.“ Code kern/treue.py. Ersetzt die Fassung aus Nachtrag 1 (Normalfall 50, Bonus für Regierung und Opposition je Wahl, Variante Treue ab 70, von Pascal verworfen).

## 331, 334 und 335 jetzt im Standard (Folgeauftrag zu Bericht v44, FBK und FBL, von Pascal entschieden am 15. Dezember 2026)

331 (Groll der Politiker beim Nein des Chefs, wie gebaut, Ämtergewicht über 1, ohne Loyalisten), 334 (Zustimmung der Mitglieder im Streit um die Richtung) und 335 (Treue zum Chef, Fassung Nachtrag 2) gelten im Standard. Die Doc-Texte aus 331, 334 und 335 werden eingefügt. Messschalter KT_AUS=nein_groll, KT_AUS=richtung_zustimmung, KT_AUS=chef_treue.

## FBJ Anspruch an die Startwahl über beide Startwert-Sätze (von Pascal entschieden am 15. Dezember 2026, Werkzeug, keine Regel im Doc)

Der Block der Startwahl wird über 72 Läufe geprüft (Startwerte 0 und 100 zusammen), 10 % und 90 % der Läufe im Bereich 60 bis 62. 327 und die Eichung bleiben. Werkzeug uebergabe/diag/startwahl72.py.

## 336 Austritt aus Groll nur mit Aussicht anderswo (FBM, von Pascal entschieden am 15. Dezember 2026, Standard, Messschalter KT_AUS=austritt_aussicht)

Abschnitt Austritt und Wechsel, Zeile Austritt aus Groll, ersetzen durch „Aus Groll tritt ein Politiker nur aus, wenn er anderswo mehr erwartet, ein Amt, eine Kandidatur oder die Spitze, nach derselben Rechnung wie beim Wechsel (Wert der anderen Partei samt Aufstieg gegen die jetzige, oder die eigene Gründung). Ohne Alternative geht er nur mit der Aussicht, selbst zu gründen. Ein Gesperrter kann nirgends Chef, Kandidat oder Minister werden, also bleibt er. Sein Groll bleibt nach seinem Typ, nach der Sperre ist er wieder voll da und kann den Chef herausfordern (Vorbild Deri 2013).“ Vorher ging er ab der zweiten Schwelle auch ohne Aussicht (Abgang aus Kränkung, AX). Code kern/politiker.py austritte.

## 337 Treue bei Rückkehr eines Chefs (Folgeauftrag zu v44, 1 e, Standard, Messschalter KT_AUS=treue_rueckkehr)

Abschnitt Chef, Treue, anfügen „Kehrt ein früherer Chef zurück, gilt seine alte Bilanz weiter (Wert und Stand bei Amtsantritt), er fängt nicht neu bei 30 an.“ Fall v515 Lauf 21. Code kern/treue.py.

## 338 Keine Zufallsereignisse vor der Startwahl (Folgeauftrag zu v44, Punkt 5, Berichtigung, Standard, Messschalter KT_AUS=start_ruhig)

Doc Startbild und Marktlücken, „die Startwahl bleibt genau“, Doc Ausgangswert, „geeicht mit dem Wahlkampf …, weil auch das echte Ergebnis 2015 einen Wahlkampf enthält“. Das echte Ergebnis enthält die echten Ereignisse von Januar bis März 2015 schon. Zufallsereignisse in diesen Wochen (Fehltritt, gute Tat, Ermittlung aus der Altlast, PR-Aktion, Großspende, Quereinsteiger, Weltwirtschaft, Friedensinitiative) kamen oben drauf und streuten die Startwahl (v497 Lauf 32, Ermittlung gegen Netanyahu im Februar 2015, Likud 26 gegen ZU 30). Jetzt beginnen sie nach der Startwahl. Historische Ereignisse mit Datum, Wahlkampf und Präsidentenwahl laufen weiter. Abschnitt Ereignisse, Häufigkeiten der Zufallsereignisse, anfügen „Zufallsereignisse beginnen nach der Startwahl, die Wochen davor sind im echten Ergebnis 2015 enthalten.“ Startwahl ohne sie (36 Läufe je Startwert-Satz) jede Liste auf einen Sitz in 31 und 30 von 36 Läufen (vorher 25 und 25), Block 60 bis 63. Code kern/personen.py (vor_startwahl, woche), kern/ereignisse.py (zufall).

## 339 Treue dämpft den Groll der Gruppen beim Haltungswechsel (Folgeauftrag zu v44, Punkt 3, Schalter KT_AN=treue_programm, gemessen, Standard offen)

Abschnitt Haltung ändern, Zeile Groll der Gruppen. Anfügen „Gruppen der Mitglieder, die hinter dem Chef stehen (Zustimmung wie im Streit um die Richtung, gegen den stärksten Politiker der Partei, dessen Position die neue Haltung ablehnt), grollen mal (1 − Treue durch 100), die übrigen voll. Politiker betrifft das nicht, für sie gilt ihr Typ (Groll gegen die neue Haltung nach Abstand ihrer Position, Abweichung 36).“ Code kern/parteien.py (_treue_daempf).

## 340 Prüfpunkt Absurdes, Likud geht in einer anderen Partei auf (Folgeauftrag zu v44, Punkt 4, Werkzeug)

Neuer Prüfpunkt, Grenze 0, Anschluss, Fusion als kleinere Partei oder Auflösung des Likud. Code tests/verlauf/auswertung.py.

## 341 Neuheitsbonus bei einer Abspaltung halb (Folgeauftrag zu v44, Punkt 2, Vorschlag hinter Schalter KT_AN=neuheit_abspaltung, S 0,5, Standard offen)

Abschnitt Ausgangswert, Regeln für neue Parteien (183), anfügen „Bei einer Abspaltung gilt der Neuheitsbonus halb (S). Sie erbt die Hälfte der Bindung ihrer Gruppen, und ihr Gesicht kennen die Wähler aus der alten Partei.“ Warum. Doc-Prüfpunkt Bennett und Shaked Ende 2018, neue Partei an der Hürde etwa 3 % (echt April 2019 3,22 %). Im Spiel 7 bis 10 % an der ersten Wahl nach der Abspaltung, davon 3 bis 5 Punkte Neuheitsbonus (likud_kanal.py). Code kern/politiker.py (_spaltung), kern/parteien.py (Probeumfrage im Streit um die Richtung).

## 342 Wahl des Regierungschefs, Knappheit zwischen den Kandidaten der Lager (Nachtrag 1 zu Folgeauftrag zu v44, Punkt 1, Entscheidung Pascal, Berichtigung, Standard, Messschalter KT_AUS=amt_knapp_kandidat)

Abschnitt Wählermodell, Wahl des Regierungschefs. Suchen „Eine Chance auf das Amt hat jede Liste der letzten öffentlichen Umfrage, und zwar Sitze zum Quadrat durch die Summe der Quadrate aller Listen (Ü).“, ersetzen durch „Eine Chance auf das Amt hat jede Liste der letzten öffentlichen Umfrage im eigenen Lager, und zwar Sitze hoch 3 durch die Summe dieser Werte der Listen im Lager (176, Koordination im Lager), zur Hälfte nach der Eignung des Spitzenkandidaten im Lager (147). Die Größe des anderen Lagers zählt dafür nicht.“ Suchen „Knappheit ist 4 mal a mal (1 minus a), a ist der Anteil der Ersten an den Quadraten der Sitze der beiden Stärksten“, ersetzen durch „Knappheit ist 4 mal a mal (1 minus a), a ist der Anteil des Kandidaten des einen Lagers an den Quadraten der Sitze der beiden Kandidaten, der stärksten Liste je Lager“. Der Code rechnete die Chance schon im Lager (198, 203, 206), die Knappheit aber zwischen den Lagern als Summe. Code kern/waehler.py amt_setzen.

## 343 Neuheitsbonus nach dem Gesicht (Nachtrag 1 zu Folgeauftrag zu v44, Punkt 2, Vorschlag hinter Schalter KT_AN=neuheit_gesicht, S 0,5, Standard offen)

Abschnitt Ausgangswert, Regeln für neue Parteien (183), anfügen „Neuheit gehört zu einem neuen Gesicht. Wer vor der Gründung schon in einer Partei war (Abspaltung, früheres Mitglied), bekommt den Neuheitsbonus halb (S), ein Neuling in der Politik ganz.“ Prüfung im Doc (Nachtrag 1, Punkt 2). 183 bindet den Bonus an die Bekanntheit und das Ansehen der Spitze, je bekannter, desto mehr, und gilt ausdrücklich auch für Abspaltungen. Ein neues Gesicht kennt das Doc nicht. Vorbilder Gantz 2019 (neu, 19 bis 24 Sitze in Umfragen), Bennett und Shaked 2018 (Minister, Neue Rechte 3,22 %), Sa'ar 2020 (15 bis 21 in Umfragen, 6 an der Wahl). Ersetzt 341, falls Pascal es nimmt. Code kern/politiker.py (neu_gesicht), kern/parteien.py.

## 344 Startwerte des Ansehens 2015 aus der Eignung (Nachtrag 2 zu Folgeauftrag zu v44, Punkt 1, Entscheidung von Pascal vom 16. Dezember 2026, Standard, Messschalter KT_AUS=ansehen_eignung)

Abschnitt Startbild, Satz „Die Werte hier sind noch nach Sympathie gesetzt und werden im Verlaufstest neu gesetzt“, ersetzen durch „Die Startwerte der Beliebtheit (Ansehen) der Spitzenkandidaten mit Umfragewert kommen aus der Eignung. Umfrage „am besten geeignet als Ministerpräsident“ (IDI, Januar 2015, jüdische Befragte) Netanyahu 34,4 %, Herzog 17,7 %, Bennett 10,5 %, Livni 6,3 %, Lieberman 5,3 %, Kahlon 4,2 %, Lapid 2,6 %, Rest 19 % (andere, keiner, weiß nicht). Der Rest entspricht der festen Eignung der Antwort „keiner“ (0,1). Rückgerechnet über die Eignung (147, Bekanntheit mal Rampe des Ansehens mal Anteil der Wähler, für die die Partei in Frage kommt, geteilt nach dem Quadrat) ergeben sich Netanyahu 57, Herzog 57, Bennett 55, Sa'ar 56 (Kanal 10, Januar 2015, im Verhältnis zu Netanyahu), Lieberman 51, Livni 50, Kahlon 47, Lapid 46. Ruhewerte aus den Startdaten bleiben (Lapid 60, Lieberman 65). Politiker ohne Umfragewert behalten ihre Werte (S).“

Warum. Doc Bekanntheit und Beliebtheit, die Beliebtheit steht für das Ansehen (fähig, liefert), Sympathie zählt nicht, gemessen bei den Wählern, für die die Partei in Frage kommt. Die alten Werte (Netanyahu 60, Bennett 60, Kahlon 55, Herzog 45, Lapid 45) gaben Kahlon im Lager des Likud ein Drittel der Eignung Netanyahus (echt ein Achtel). Keine neue Regel, 147 bleibt. Der Ausgangswert wird beim Laden wie bisher auf die Stimmen 2015 geeicht. Code kern/modell.py (ANSEHEN_EIGNUNG, Kandidaten 2015), kern/politiker.py (neu), kern/waehler.py (Chefs aus der Personentabelle). Quellen IDI Presseerklärung 12774 (Januar 2015), Times of Israel „In poll, Herzog only 1% behind Netanyahu as preferred PM“ (Kanal 10, Januar 2015), zur Prüfung 2017 Jerusalem Post 500284 (Maariv, Netanyahu 26 %, Lapid 14 %, Gabbay 12 %, Bennett und Kahlon je 8 %, keiner 19 %).

## 345 Lager bei einer großen Koalition (Nachtrag 2 zu Folgeauftrag zu v44, Punkt 2, Entscheidung von Pascal vom 16. Dezember 2026, Fassung nach den Gegenproben, Standard, Messschalter KT_AUS=lager_grosse_koalition, Wortlaut KT_AN=lager_gk_abstand)

Zu 206. Anfügen „Sitzen beide Führenden der letzten Knessetwahl in der Koalition (große Koalition, Likud mit Gantz 2020), führt der Führende des anderen Lagers dieses Lager weiter, auch in der Koalition des Ministerpräsidenten. Die übrigen ordnen sich nach 203 und den Positionen zu, wer mit beiden Führenden regiert, nach den Positionen. In allen anderen Fällen gilt 206 wie bisher. Gilt bei den Wählern, beim Ereignis Listen und in der Regierungsbildung.“

Warum. Entscheidung von Pascal, in der Einheitsregierung 2020 sind die Wähler von Gantz nicht ins rechte Lager gewechselt. Der Wortlaut der Entscheidung (Partner mit Abstand der Positionen ab 0,1 führt) trifft schon 2015 Kulanu (Abstand zum Likud 0,16, Yisrael Beiteinu 0,16, Shas 0,23), dann führte Kulanu von 2015 an das andere Lager (Gegenprobe gk_probe.py). Nach den Positionen steht Gantz dem Likud so nah wie Kulanu (206), was sie trennt, ist, dass Gantz bei der Wahl das andere Lager führte. Gegenproben (uebergabe/diag/gk_probe.py) 2015 unverändert, große Koalition Likud mit der Union, Union führt das andere Lager, Yesh Atid und Meretz stehen dort, die Partner aus der Wahl im Lager des Likud bleiben. Kulanu 2019 bleibt bei Netanyahu (203). Code kern/waehler.py (amt_setzen, FUEHR_WAHL am Wahltag in kern/spiel.py), kern/vt/block3.py (pol_lager), kern/vt/vtest.py (lager_pol).

## 346 Ein Fall je Person (Nachtrag 2 zu Folgeauftrag zu v44, Punkt 1 b, Vorschlag hinter Schalter KT_AN=ein_fall, gemessen v552 ohne Wirkung, nicht im Standard)

Abschnitt Verfahren, Zeile Ermittlung, anfügen „Läuft gegen den Politiker schon ein Verfahren, wird eine neue Ermittlung Teil desselben Falls, ohne neuen Stoß auf die Beliebtheit.“ Warum. Die Stöße entsprechen dem Doc (Ermittlung −5, Anklage −10), aber jeder Fall kostet neu. Netanyahu hat bis 2022 in 15 von 72 Läufen zwei oder drei Ermittlungen (v530, v531), Lauf 0 im neuen Stand −30. Echt gab es vier Akten und eine Anklage (November 2019). Code kern/personen.py (woche).

## 339 in den Standard (FBT, Entscheidung von Pascal vom 16. Dezember 2026)

Treue beim Programmwechsel gilt ab Bericht v46 im Standard, Messschalter KT_AUS=treue_programm.

## 347 Eigenständigkeit nach der besten Wahl (FBP, Entscheidung von Pascal vom 16. Dezember 2026, Standard, Messschalter KT_AUS=eigen_beste)

Abschnitt Gründung, Wert der Eigenständigkeit, ergänzen „plus 1 je Sitz der Partei bei ihrer besten Knessetwahl der letzten 10 Jahre (S), Bezug sind die Wahlen im Spiel ab der Startwahl 2015, alles mal dem Typ des Chefs“. Warum. Absicherung, damit eine frühere Großpartei nicht in einer anderen aufgeht, der Absturz selbst wird in Punkt 1 des Folgeauftrags zu v45 gelöst. Code kern/buendnis.py (eigenstaendigkeit, beste_wahl), Datum je Wahl in kern/spiel.py (sitze_hist_datum).

## 348 Verfahren polarisieren (FBR, Entscheidung von Pascal vom 16. Dezember 2026, hinter Schalter KT_AN=verfahren_polar)

Abschnitt Wahl des Regierungschefs, Eignung (147), anfügen „Der Stoß aus einem Verfahren gegen einen Chef (Ermittlung, Anklage, Einstellung, Freispruch, mit seinem Rest im Ruhewert) zählt in der Eignung nur halb, das Ansehen wird bei den Wählern seiner Partei gemessen, und die tragen einen Stoß aus einem Verfahren gegen ihren Chef nur zur Hälfte mit.“ Code kern/waehler.py (EIGN_RECHT aus ruhe_recht und stoss_recht, 133 und 194).

## 349 Bindung wandert bei einer Abspaltung nur in den Gruppen des Flügels (Folgeauftrag zu v45, Punkt 1 c, Berichtigung nach dem Doc, Standard, Messschalter KT_AUS=bindung_gruppen)

Doc Parteiidentifikation, Abspaltung, „in den Gruppen des Flügels wandert sofort die Hälfte der Bindung an die Mutterpartei zur neuen Partei“. Gruppen sind Milieu und Anteil (Doc, die Bindung wird für jede Gruppe aus Milieu und Anteil getrennt geführt). Der Code nahm die Hälfte der Bindung im ganzen Milieu, über alle Anteile. In v530 Lauf 13 halbierte so eine Abspaltung mit 4 Sitzen im Juni 2023 die Bindung aller Traditionellen an den Likud (0,74 auf 0,37). Jetzt wandert die Hälfte nur in den Zeilen der Anteile, die zum Flügel gehören, über die Bindung je Anteil und Flügel (fl_werte, fl_setzen). Code kern/waehler.py (neue_partei, Parameter gruppen), kern/politiker.py (neue_partei_anlegen).

## 350 Neue Parteien ziehen Enttäuschte, nicht alle (Nachtrag 1 zum Folgeauftrag zu v45, Entscheidung von Pascal vom 16. Dezember 2026, als Vorschlag hinter Schalter KT_AN=neuheit_unmut, Werte S)

Abschnitt Neuheitsbonus (183) ergänzen „Mit dem Schalter wirkt der Bonus einer neuen Partei nicht auf alle Wähler gleich, sondern je Gruppe als Sog. Die Höhe bleibt wie bisher (Bekanntheit und Ansehen des Gründers als Glaubwürdigkeit). Je Gruppe wirkt er mal min(1, Unzufriedenheit durch 0,5) mal (1 minus Bindung). Unzufriedenheit ist der negative Teil der Laune bei der Wahl je Gruppe und Partei (Koalitionsärger, Gespräche, Haftung fürs Ressort, erwartete Koalition, Themen, Freude und Ärger), gewichtet mit dem Anteil, den die Gruppe der Partei heute gibt. Bindung ist die laufende Bilanz je Anteil und Flügel, ebenso gewichtet. Der Faktor wird am Tag der Gründung festgehalten. Die Hälfte des Sogs ist früher Hype und klingt mit einer Halbwertszeit von 6 Wochen ab, die andere Hälfte wie jeder Ausgangswert (ein Jahr). Ob die Wähler bleiben, regeln Laune und Bindung. Gilt für jede neue Partei, auch Abspaltungen und den Spieler, Parteien zum Start bekommen nichts.“

Warum. Pascal, neue Parteien ziehen Wähler, die mit allen unzufrieden sind, und halten sie nur, wenn geliefert wird (Yesh Atid 2013 19 und 2015 11, Kulanu 2015 10 und 2019 4, Kadima 2009 28 und 2013 2, Blau-Weiß 2021 8, New Hope Dezember 2020 15 bis 21 und März 2021 6, IDI „Flash in the Pan“, Sikk „Neuheit als Projekt“). Die Unzufriedenheit steht im Modell schon als Laune bei der Wahl (ZUSATZ), nichts Neues erfunden. Werte S, Halbwertszeit des Hype-Teils nach New Hope (in 13 Wochen von 15 bis 21 auf 6 Sitze). Hinweis, die heutige Halbwertszeit des Neuheitsbonus ist sechs Monate (NEU_HALB 0,5 Jahre, Entscheidung CP vom 8. Dezember), nicht drei. Code kern/waehler.py (unmut_faktor, neu_sog_matrix, NEU_SOG, in neue_partei, Abklingen in ausgangswert_zeit), kern/politiker.py (neue_partei_anlegen).

Nachtrag zu 350 (Fehler im Code, behoben). Wurde eine Partei ohne neues Gleichgewicht eingefügt (Zehut 2019), passten die Anteile je Partei nicht mehr zur Zahl der Parteien, der Faktor fiel dann auf 1 für alle Gruppen (voller Bonus wie ohne Schalter). Betraf die Partei Gantz in rund der Hälfte der Läufe und einzelne Gründungen danach. Jetzt zählen Parteien ohne Anteil mit null. Die Messung v572 ist davon betroffen, gültig sind v580 und v581.

Zweiter Nachtrag zu 350 (Fehler im Code, behoben). Nach dem Einfügen einer Partei setzt setze_listen die Laune (ZUSATZ) bis zur nächsten Woche auf leer. Eine zweite Gründung in derselben Woche (Partei Gantz nach Partei Bennett) bekam damit den Faktor 0. Jetzt zählt bis dahin die Laune vor der ersten Gründung. Auch v580 ist davon betroffen, gültig sind v582 und v583.

## 351 147 entfällt, die Aussicht im Lager richtet sich nur nach den Sitzen (Nachtrag 2 zum Folgeauftrag zu v45, Entscheidung von Pascal vom 16. Dezember 2026, Standard)

Abschnitt Wählermodell, Wahl des Regierungschefs, Absatz zum Bonus für das Amt. Den mit 147 eingefügten Text streichen („Die Aussicht einer Liste richtet sich außerdem nach der Eignung ihres Spitzenkandidaten …“ bis zum Ende des Absatzes zu Partnern und Rotation). Es gilt wieder allein „Im Lager teilt sich der Bonus nach Sitzen hoch 3, geteilt durch die Summe im Lager“ (176). Knappheit (342) und das Lager bei großer Koalition (345) bleiben. Mit 147 entfallen die Rampe der Eignung (174), die feste Eignung der Antwort „keiner“, der Satz zu Partnern der Regierung (AU) und 348 (Verfahren polarisieren), das nur in der Eignung ansetzte.

Abschnitt Startbild, Eintrag 344. Die Startwerte des Ansehens bleiben. In der Herleitung „Rückgerechnet über die Eignung (147, …)“ ersetzen durch „Rückgerechnet über die Formel der Eignung (Bekanntheit mal Rampe des Ansehens mal Anteil der Wähler, für die die Partei in Frage kommt, geteilt nach dem Quadrat, mit 0,1 für keiner). Die Formel dient nur dieser Herleitung, auf die Chance auf das Amt wirkt sie nicht.“

Warum. Pascal, das Ansehen wirkt schon in der Wahlentscheidung (Wert des Kandidaten, Gewicht eta). Wer so ungeeignet gilt, dass er deshalb nicht gewählt wird, verliert dort die Sitze. Für alle anderen bestimmt allein die Chance, wer das Amt bekommt. 147 verteilte den Bonus im Lager nach dem Ansehen um, ein zweiter Kanal für dasselbe Ansehen. Der Zweck von 147 (Gantz 2019) ist über den Neuheitsbonus (183) gelöst, schon 147 stellte fest, dass Gantz vor allem die Bindung fehlte. Messung v590 und v591 (Wahltag ohne 147 neu geeicht, daten/eich_wahltag_gegen.json, 8 Runden), gegen den Standard v570 und v571. Likud an den Wahlen 2019 bis 2022 im Mittel 2 bis 3 Sitze höher, Band 8 und 11 statt 12 und 13, Startwahl Likud 23,79 % und Kulanu 7,58 % (echt 23,76 und 7,61), Partei Gantz 2019 unverändert. Der Absturz des Likud bleibt (42 statt 43 von 72), die Flachheit des Sogs ist also nicht seine Ursache. Neu sind zwei Läufe, in denen Netanyahu nach verlorener Herausforderung den Likud verlässt (Prüfpunkt Grenze 0).

Code. kern/waehler.py (_eignung, _eign_ansehen, AMT_ANSEHEN, AMT_KEINER, AMT_PARTNER, AMT_EIGNUNG, EIGN_RECHT und VERFAHREN_POLAR entfernt, amt_setzen ohne Eignung), kern/koalition.py (amt_partner entfernt, rotation_chance bleibt, sie dient der Sondierung), kern/spiel.py und kern/wahlkampf.py (Aufrufe entfernt). Die Formel der Eignung bleibt nur als Herleitung in kern/modell.py (Kommentar zu 344), gerechnet wird sie nirgends mehr. Die Schalter KT_AUS=amt_ansehen, amt_partner, eignung_rampe und KT_AN=verfahren_polar gibt es nicht mehr. Dazu der neu geeichte Versatz am Wahltag (daten/eich_wahltag_gegen.json). Lauf 0 des neuen Standards gleicht v590 Lauf 0 bis auf die Rechenzeit genau.

## 352 Gewicht der Bindung mal Faktor (FBY, Folgeauftrag zu v46, Pascal 16. Dezember 2026, Wert S, hinter Schalter)

Berichtigung zu Bericht v46. Im Spiel steht das Gewicht der Bindung im Nutzen auf 0,9 (Eichung daten/final_v2.json), nicht auf 1,5. 1,5 steht nur im Rechentest (modell.STANDARD). Die Bindung bewegt den Nutzen damit höchstens um 0,45 (Pragmatische, Obergrenze 50), 0,72 (Prinzipientreue, 80) und 0,9 (Kompromisslose, 100), nicht um 0,75. Pascals Entscheidung „verdoppeln“ heißt hier 0,9 auf 1,8 (Faktor 2), die Messpunkte 2,0 und 4,0 von 1,5 aus heißen Faktor 1,33 und 2,67.

Code. kern/waehler.py BIND_FAKTOR aus KT_BIND_FAKTOR (Standard 1), P["delta"] mal Faktor. Zu jedem Faktor gehören eigene Daten mit Zusatz _bf<Faktor> im Namen (daten/vg_fluegel_gegen_bf2.json aus uebergabe/diag/eich_bindung.py beta_fest schreiben, daten/eich_wahltag_gegen_bf2.json aus uebergabe/diag/eich_wahltag.py), waehler.daten_datei wählt sie. Ohne Schalter ändert sich nichts.

## 353 Parteien, die zur Startwahl neu waren, als neue Parteien der Wahl 2015 (FBV, Folgeauftrag zu v46, Pascal 16. Dezember 2026, hinter Schalter)

Kulanu (gegründet November 2014, am Wahltag 110 Tage alt) und Yachad (Dezember 2014, 92 Tage) waren zur Startwahl selbst neue Parteien. Der Teil ihres Ausgangswerts, der Neuheitsbonus ist (Bonus des Chefs nach Bekanntheit und Ansehen, abgeklungen auf das Alter am Wahltag), klingt ab der Startwahl mit der Halbwertszeit des Neuheitsbonus ab (sechs Monate), der Rest wie jeder Ausgangswert (ein Jahr). Die Startwahl bleibt gleich, die Wirkung beginnt erst danach. Gilt für beide Parteien, nicht nur für Kulanu, weil beide die Bedingung erfüllen. Anders als rest_wahl (Frage DJ) bleibt der Rest nicht stehen.

Code. kern/waehler.py START_NEU (KT_AN=start_neu), nutzt NEU_START und CHEF_BEIM_START. Gemessen im Lauf 0 nach der Startwahl Kulanu 0,35 als Neuheitsbonus (Ausgangswert gesamt −0,28), Yachad 0,22 (−3,39). Klein gegen die Lage im Raum, Kulanu hält sich vor allem über seine Position.

Nachtrag zu 352. Bei den Ultraorthodoxen im Flügel, der dem Rat folgt (161), wirkt nur die Bindung zwischen den Parteien mit Rat, der Ausgangswert nicht. Mit doppeltem Gewicht wuchs dort der Abstand UTJ zu Shas mit, UTJ lag zur Startwahl bei 6,3 statt 5,07 % und die Eichung des Wahltags konnte das nicht ausgleichen (Block 62 bis 63, keine Startwahl mit jeder Liste auf einen Sitz). Jetzt stärkt der Faktor die Bindung an den Block der Räte gegen andere Parteien, die Unterschiede zwischen den Räten bleiben so groß wie mit dem alten Gewicht (kern/modell.py, Mittel plus Abstand durch Faktor). Ohne Schalter gleich. Die erste Messung v600 lief ohne diesen Nachtrag und zählt nur als Auskunft, gültig v608 und v609.

## 354 Die Treue gehört der Person (FCA, Nachtrag 2 zu Folgeauftrag zu v46, Entscheidung von Pascal vom 17. Dezember 2026, Werte S, Standard, Messschalter KT_AUS=treue_person)

Abschnitt Chef, Treue (Nachtrag 1 und 2 zu Folgeauftrag zu v43, 335, 337). Anfügen als Tabelle.

| Fall | Regel |
| --- | --- |
| Chef verliert den Vorsitz, ohne dass die Partei gegen ihn entschieden hat (Sperre nach Urteil, Rücktritt, Krankheit) | er nimmt seine Treue als Person mit |
| solange er nicht Chef ist | sie rückt nach jeder Knessetwahl ein Viertel auf 30 zu, baut sich also langsam ab |
| er fordert den Nachfolger heraus oder kandidiert bei der Wahl des Vorsitzes | er bekommt den Bonus aus seiner Treue wie als Chef, (Treue minus 30) durch 3,5 bei allen Gruppen |
| er verliert eine Herausforderung oder die Wahl des Vorsitzes | die Partei hat gegen ihn entschieden, seine Treue ist weg |
| er gewinnt | 337 wie bisher, er führt seine Treue als Chef weiter |
| Nachfolger | fängt wie bisher bei 30 an |

Warum. Pascal, ein verurteilter und begnadigter Netanyahu hätte jeden Nachfolger klar geschlagen, die Mitglieder hängen an ihm, nicht am Vorsitz. Vorher hing die Treue am Amt, 337 regelte nur die Rückkehr ins Amt, nicht den Weg dorthin (Lücke im Doc). In v591 Lauf 12 und 17 verlor Netanyahu nach Urteil und Begnadigung knapp gegen Regev (49 zu 51) und Ya'alon (50 zu 50) und trat aus. Gilt für alle Parteien mit Herausforderung. Ein Chef, der eine Herausforderung verliert, behält keine Treue (die Partei hat entschieden), auch nicht für eine spätere Rückkehr.

Code. kern/treue.py (PERSON, z_person, verloren, Abklingen in nach_wahl, beim Wechsel des Chefs wird der Eintrag eines abgewählten Chefs nicht aufbewahrt), kern/politiker.py (Zuschlag des früheren Chefs in abstimmung bei einer Herausforderung, aussicht und vorsitzwahl, wer die Wahl des Vorsitzes verliert, verliert seine Treue, Spur KT_SPUR_VORSITZ zeigt treue_person).

## 356 Der Kern der Mitglieder wird nie aufgegeben (Vorschlag, Frage FCE, Bericht v47, Schalter KT_AN=kern_mitglieder, Werte S, nicht im Standard)

Abschnitt Zielmilieus, Wachsen. Suchen „Ein Zielmilieu, in dem die Partei die stärkste Liste ist, wird nie aufgegeben“. Ersetzen „Ein Zielmilieu, in dem die Partei die stärkste Liste ist, und das Zielmilieu mit den meisten Mitgliedern der Partei (ihr Kern) werden nie aufgegeben“. Der Rest bleibt.

Warum. Das Doc nennt als Vorbild, dass der Likud unter keinem Chef seine Kernwähler aufgab. Nach dem Wortlaut schützt nur die stärkste Liste im Milieu. In v630 Lauf 27 lag der Likud an der Wahl im März 2025 bei den Traditionellen hinter dem Lager JH, damit war sein größtes Milieu tauschbar und als einziges tauschbares auch das „schwächste der übrigen“. Netanyahu wollte die Säkulare Peripherie und hatte die Mehrheit der Mitglieder (334, ohne Gegendruck), der Likud gab im August 2025 die Traditionellen auf und fiel im Oktober 2025 auf 10 Sitze (Traditionelle 7,2 auf 0,7 Punkte). Mit dem Schalter bleibt der Likud in diesem Lauf bei 21 und 20 Sitzen. Gilt für alle Parteien.

Code. kern/parteien.py (KERN_MITGLIEDER, _kern, in beiden Listen der tauschbaren Zielmilieus, Druck der Mitglieder und richtung).

## 357 Fester Anker nur für die Partei, die 2013 vorn lag (Vorschlag, Frage FCC, Bericht v47, Schalter KT_AN=anker_2013, nicht im Standard)

Abschnitt Parteiidentifikation, Startbindung. Suchen die Stelle, nach der die Hauptpartei eines Milieus zum Start auf der Obergrenze steht. Ergänzen „Das gilt nur, wenn sie an der letzten Wahl vor dem Start (2013) im Milieu die stärkste Liste war. Sonst hat das Milieu keinen festen Anker, ihr Wert wird wie die übrigen aus der Wahlgeschichte geeicht. Die Altersregel bleibt.“

Warum. Die Arbeitspartei war im Säkularen Zentrum vor 2015 nicht durchgehend vorn (Tel Aviv 2006 Kadima 27,9 %, Awoda 19,8 %, 2009 Kadima 34 %, Awoda 15 %, 2013 Yesh Atid 20,7 %), Hadash bei den Arabischen Bürgern ebenso nicht (Ra'am-Ta'al 2006, 2009 und 2013 landesweit vorn). Mit dem festen Anker hält die Arbeitspartei ihre Wähler im Säkularen Zentrum mit voller Bindung, Blau-Weiß bleibt klein (Nachtrag 2, Punkt 2). Likud, Jüdisches Heim, UTJ und Yisrael Beiteinu bleiben Anker. Die strengere Fassung („durchgehend vorn“) ist verworfen, sie nähme auch dem Likud den Anker bei den Traditionellen (2006).

Code. kern/waehler.py (ANKER ohne Säkulares Zentrum und Arabische Bürger mit dem Schalter), Eichung mit eich_bindung.py und eich_wahltag.py im eigenen Stand (s496).

## 358 Gewicht der Bindung mal 2,67 im Standard (Folgeauftrag zu v47, Pascal 17. Dezember 2026, Wert S)

Abschnitt Parteiidentifikation, Gewicht der Bindung im Nutzen. Suchen die Stelle zum Gewicht der Bindung (δ). Ersetzen durch „Gewicht der Bindung 0,9 mal 2,67 (rund 2,4). Die Bindung bewegt den Nutzen damit höchstens um 1,2 (Pragmatische, Obergrenze 50), 1,92 (Prinzipientreue, 80) und 2,4 (Kompromisslose, 100). Startbindung je Zelle und Versatz am Wahltag sind dafür eigens geeicht.“

Warum. Bericht v47 (Faktor 1,33, 2 und 2,67 gemessen, 2,67 bringt den Likud in den Zielrahmen).

Code. kern/waehler.py BIND_STANDARD 2,67, BIND_FAKTOR ohne Schalter 2,67, kern/modell.py ebenso (Aufteilung zwischen den Räten wie in 352). Daten daten/vg_fluegel_gegen.json und daten/eich_wahltag_gegen.json sind die geeichten Dateien des Kandidaten aus v47 (uebergabe/diag/kandidat_v47), die alten Daten zum Faktor 1 liegen als daten/vg_fluegel_gegen_bf1.json und daten/eich_wahltag_gegen_bf1.json. Andere Faktoren nur zum Messen mit KT_BIND_FAKTOR (Daten mit Zusatz _bf<Faktor>). Die Eichwerkzeuge (eich_bindung.py, eich_wahltag.py) schreiben beim Standard in die Dateien ohne Zusatz.

## 359 Bonus für das Amt bei Prinzipientreuen und Kompromisslosen je 0,25 (Frage FCD, Pascal 17. Dezember 2026, Wert S)

Abschnitt Kandidatenorientierung, Bonus für das Amt. Suchen die Stelle, nach der der Bonus für das Amt je Anteil gewichtet wird wie die Kandidaten (Pragmatische 1, Prinzipientreue 0,5, Kompromisslose 0,25). Ersetzen „Pragmatische 1, Prinzipientreue und Kompromisslose je 0,25. Die Gewichte der Kandidaten selbst bleiben 1, 0,5 und 0,25.“

Warum. Bericht v47 (FCD). Mit dem höheren Gewicht der Bindung kam Meretz ohne Ausgangswert nicht über die Hürde (test_richtung), mit 0,25 sind es 3,62 %.

Code. kern/waehler.py AMT_PRINZ_STD und AMT_KOMPR_STD 0,25, _AMT_CW immer gesetzt. KT_AMT_PRINZ und KT_AMT_KOMPR nur zum Messen.

## 360 Kern der Mitglieder nie aufgeben im Standard (Frage FCE, Pascal 17. Dezember 2026)

356 gilt ab jetzt im Standard, Wortlaut wie in 356. Code kern/parteien.py KERN_MITGLIEDER ohne Schalter an, zum Messen aus mit KT_AUS=kern_mitglieder.

Gleichheit. Lauf 0 des neuen Standards ohne Schalter ist bis auf die Rechenzeit gleich v634 Lauf 0 (Kandidat aus v47 mit Schaltern). test_richtung (Meretz 3,62 %) und test_land grün.

## 361 Lagerbindung (Vorschlag, Folgeauftrag zu v47 Punkt 2, Normfrage von Pascal zum Test freigegeben, Schalter KT_AN=lagerbindung, KT_LAGER_ANTEIL, Wert S, nicht im Standard)

Abschnitt Parteiidentifikation. Suchen „Zwei Parteien können in derselben Gruppe also beide hoch liegen, und so ergibt sich die Lagerbindung von selbst.“ Ersetzen „Im Nutzen zählt die Bindung zu einem Drittel an die Partei selbst und zu zwei Dritteln an die Partei desselben Lagers, an der die Gruppe am stärksten hängt (Lageranteil 2/3, S). Lager wie bei der Wahl des Regierungschefs, zum jeweiligen Zeitpunkt. Für die Partei mit der höchsten Bindung im Lager ändert sich nichts, jede andere Partei des Lagers, auch eine neue, bekommt den Lageranteil sofort, eine Partei eines anderen Lagers nichts. Wer das Lager wechselt, muss gegen die volle Bindung an. Die laufende Bilanz bleibt je Partei (ein Viertel auf das Ziel nach jeder Wahl). Eine gemeinsame Liste zählt mit ihrer besten Partei.“

Warum. Das Doc sagt im Ablauf, die Bindung gelte vor allem dem Lager und wer wechsle, wechsle zuerst zu einer anderen Partei seines Lagers. Im Code hat jede Partei eine eigene Bindung, eine neue Partei startet bei 0, für einen Wähler der Arbeitspartei war Gantz so fremd wie der Likud (Bericht v47, 5e).

Code. kern/modell.py LAGERBINDUNG, LAGER_ANTEIL, LAGER_P, lager_mix (im Nutzen je Flügel nach der Obergrenze, ebenso in der Aufteilung zwischen den Räten), kern/waehler.py _lager_p_setzen in amt_setzen (Lager je Partei aus den Lagern der Listen, ohne zwei Lager kein Lageranteil). Startbindung und Versatz am Wahltag je Stufe eigens geeicht (Daten in uebergabe/diag/lagerbindung_v48).

## 362 Lager auch über die Koalitionssperre (Folgeauftrag zu v48 Punkt 1, Entscheidung Pascal vom 17. Dezember 2026, Werte S, Schalter KT_AN=lager_sperre)

Abschnitt Wahl des Regierungschefs, Zusatz zu 198 und 203 (und 206, 207). Suchen „Eine Partei, die mit genau einem der beiden Führenden regiert, gehört zu dessen Lager“. Ergänzen danach „Wer eine Koalitionssperre gegen den Chef genau eines der beiden Führenden hat (Groll seines Chefs ab 60, siehe Groll gegen Personen, Koalition), gehört zum anderen Lager, egal wo seine Positionen liegen. Wer Sperren gegen beide hat, gehört zu keinem Lager (Vorbild Joint List). Sonst entscheiden die Positionen. Vorbilder Sa'ar 2021, Gantz 2019 (nicht unter einem angeklagten Netanyahu), Lieberman ab 2019. Klientelparteien und Listen, deren Wähler beide Führenden ablehnen, gehören weiter zu keinem Lager, wer die Lager führt, bleibt 206.“ Gilt beim Bonus für das Amt, beim Ereignis Listen und in der Regierungsbildung.

Warum. Bericht v48, 2f. Nach den Positionen stand Gantz in 16 von 97 Wahlen 2019 bis 2022 im Lager des Likud, ein Lager kann auch eine Zwangsehe gegen einen Chef sein (Pascal).

Code. kern/waehler.py LAGER_SPERRE, koal_sperre (Groll aus D["GROLL"], jede Woche aus dem Spiel), in amt_setzen nach 203. kern/vt/block3.py pol_lager und kern/vt/vtest.py lager_pol ebenso nach 203. Bei einer Liste zählt der Chef der Partei an der Spitze (wie bei den Positionen in 198).

Gemessen (Bericht v49, 1b und 1d). Allein v662/v663, Gantz seltener im Lager des Likud (20 statt 31 von gut 170 Wahlen), Blau-Weiß unverändert, Likud 3 statt 1 Absturz. Mit 364 v666/v667, Likud 0 Abstürze, Gantz 10 von 168 im Lager des Likud, Blau-Weiß 17 statt 20, Band 14/12 statt 11/11. Bleibt hinter dem Schalter (Frage FCJ).

## 363 Die stärkste Partei einer alten Liste verlangt zuerst Plätze, bevor sie geht (Folgeauftrag zu v48 Punkt 2 b, Berichtigung nach dem Doc und 285, Messschalter KT_AUS=kopf_nein_alt)

Kein neuer Doc-Text. Das Doc (Ablauf beim Ereignis Listen, Runde 1) und 285 lassen jedes Mitglied der alten Liste, auch die stärkste Partei, die fehlenden Plätze verlangen, nein heißt erst, wenn das Gegenangebot die Lücke nicht schließt. Der Code ließ die stärkste Partei sofort gehen, sobald ihre Summe mit dem alten Schlüssel unter 0 lag.

Warum. Spur v660 (KT_SPUR_LISTE). Von 21 Ereignissen Listen 2019 bis 2022 ohne gemeinsame Liste von Gantz und Yesh Atid zerbrach in 12 die alte Liste, davon in 8 durch Yesh Atid, das in den Umfragen vor Gantz lag und mit dem alten Schlüssel weniger Plätze bekam als allein (v660 Lauf 7, Februar 2021, Sitze −24,4, Summe −7,2). Danach war die Liste in dieser Verhandlung verbraucht (177).

Code. kern/vt/block3.py KOPF_ERST, die frühe Absage der stärksten Partei nur noch mit KT_AUS=kopf_nein_alt oder ohne alten Schlüssel.

Gemessen (Bericht v49, 2b, v664/v665). Gemeinsame Liste Gantz und Yesh Atid 99 statt 91 von gut 170 Wahlen, Blau-Weiß 18 statt 20, Likud im Rahmen, Startwahl und Absurdes gleich. Standard ab Commit 773b230.

## 364 Liberale Chefs zählen gegen einen Angeklagten als außerhalb seines Lagers (Vorschlag zu Frage FCH, Folgeauftrag zu v48 Punkt 1 c, Schalter KT_AN=anklage_liberal, Grenze S KT_LIBERAL_GRENZE −25, nicht im Standard)

Zu Punkt 21 und 178 (Anklage gegen den Chef des Verhandlers) und zu 362. Ergänzen „Ein Chef, der auf der Achse Freiheit und Ordnung klar liberal steht (−25 oder weniger, S), zählt gegen einen angeklagten Chef (ab der Ankündigung der Anklage bis zum Urteil oder Vergleich) als außerhalb seines Lagers. Er bekommt den Abzug in der Regierungsbildung und hat bei der Wahl des Regierungschefs eine Koalitionssperre gegen ihn. Vorbild Gantz und Lapid 2019 bis 2021.“

Warum. Spur v660, Gantz hat an keiner der 71 Wahlen 2019 bis 2022 Groll gegen Netanyahu (nicht einmal 30), steht aber in 16 nach den Positionen im Lager des Likud. Die Quellen des Grolls im Doc treffen seine Absage nicht, sie war eine Haltung, keine Kränkung.

Code. kern/personen.py ANKLAGE_LIBERAL, angeklagt_name, liberal_gegen. kern/waehler.py koal_sperre, kern/vt/block3.py pol_lager, kern/vt/vtest.py _gs und der Abzug 178.

Gemessen zusammen mit 362 und 363 (Bericht v49, 1d, v666/v667), siehe 362. Bleibt hinter dem Schalter (Frage FCH).

## 365 Lageranteil nur für die führende Liste (Vorschlag, Frage FCI, Folgeauftrag zu v48 Punkt 4, Schalter KT_AN=lagerbindung,lager_fuehrend, KT_LAGER_ANTEIL, Werte S, nicht im Standard)

Zu 361 (Lagerbindung, nicht im Standard). Ergänzen „Den Lageranteil bekommt nur die Liste, die ein Lager führt (die Liste des Kandidaten für das Amt, 206). Alle anderen Parteien behalten nur ihre eigene Bindung.“

Warum. Bericht v48, 2f. Mit dem Lageranteil für alle Parteien erbten Kulanu und andere kleine Parteien die Bindung des Likud, das rechte Lager zerfiel, und Gantz teilte den Gewinn mit Yesh Atid. Bericht v49, 3c. Die Bindung hält im Säkularen Zentrum 10 bis 13 Punkte bei Union und Meretz, der Bonus für das Amt bringt Blau-Weiß nur 0,5 bis 0,8 Punkte im Land. Echt sammelten 2019 beide Lager auf ihre führende Liste (Arbeitspartei 24 auf 6, Kulanu 10 auf 4). Das Doc nennt dafür die Koordination im Lager (176).

Code. kern/modell.py LAGER_FUEHREND, LAGER_F, in lager_mix nur für die Parteien der führenden Listen. kern/waehler.py _lager_p_setzen setzt LAGER_F aus den Listen, deren Kopf ein Lager führt (AMT_FUEHR).

Gemessen (Bericht v49, 4b). Anteil 2/3 (v668/v669), Blau-Weiß 22 statt 20, gemeinsame Liste 70 statt 53 %, aber Likud 4 statt 1 Absturz, zweite Wahl 2015 in 4 von 8 Läufen mit Block 60, test_richtung rot. Anteil 1 (v670/v671), Blau-Weiß 17, Likud über dem Band, test_richtung doppelt rot. Nicht Standard, Vorschlag zu FCI ist nein.

## 366 Erweiterung, nach den Prioritäten die Kerninteressen der Zielmilieus als Koalitionsgesetz (Frage FCL, von Pascal am 18. Dezember 2026 entschieden, Berichtigung gegen die Prüfliste im Doc, Standard, Messschalter KT_AUS=erw_rang)

Abschnitt Erweiterung der Regierung, Entscheidung CN. Suchen „zuletzt kein Gesetz“. Ersetzen durch „danach die Kerninteressen seiner Zielmilieus, zu denen er eine Haltung hat, nach dem Gewicht des Gesetzes, zuletzt kein Gesetz“.

Warum. Spur Lauf 3 (erw_probe.py, s516). Die Erweiterung um Yisrael Beiteinu scheitert 2015 bis 2017 bei jedem Versuch, die Summe von Yisrael Beiteinu liegt bei −26 bis −31 (Groll Liebermans gegen Netanyahu −13,9, UTJ in der Koalition −9,4, Beziehung zu Netanyahu +19). Alle drei Prioritäten (Wehrdienst, Konversion, Zivilehe) treffen ein Kerninteresse von Shas oder UTJ, also gibt es kein Koalitionsgesetz. Die Prüfliste im Doc (Prioritäten der Parteien) erwartet bei Yisrael Beiteinu den Rentenzuschlag für Einwanderer, echt war er im Mai 2016 Teil der Abmachung. Ohne Eintritt verliert Ya'alon die Verteidigung nie, tritt nicht aus und gründet keine Partei (Problemliste 48). Mit 366 tritt Yisrael Beiteinu im September 2015 ein (Summe +69 mit dem Rentenzuschlag), Ya'alon verliert die Verteidigung.

Code. kern/koalition.py ERW_RANG in nachverhandlung (Entscheidung CN).

## 367 Neue Parteien übernehmen die Haltung zu Kerninteressen, bei denen fast alle Parteien gleich stehen (Frage FCM, von Pascal am 18. Dezember 2026 entschieden, Anteil S 3/4, Standard, Messschalter KT_AUS=ki_konsens)

Abschnitt Haltung neuer Parteien. Neuer Schritt zwischen 2 und 3. „Haben mindestens drei Viertel aller übrigen Parteien dieselbe Haltung zu dem Kerninteresse, übernimmt sie diese“.

Warum. Probe am Wahltag (telem_probe.py, s516, Läufe 0 und 3). Die Partei Gantz hat zu Wohnungsbau und Zuweisungen an die Städte (Kerninteressen von Peripherie und Traditionellen) die Haltung o, weil die Wirtschaft ihre Randachse ist (Schritt 3), fast alle anderen Parteien stehen auf +. Das Doc sagt zu beiden „fast alle sind dafür, solche Kerninteressen trennen kaum zwischen den Parteien“. Mit + bekäme Blau-Weiß bei den Traditionellen 1,5 und in der Säkularen Peripherie 2 Punkte mehr, im Land etwa 0,5.

Code. kern/parteien.py KI_KONSENS, _konsens, in haltung_neu vor der Randachse.

## Messung zu 366 und 367 (Bericht v50, 5b)

366 gemessen v674/v675. Lieberman tritt 2015 bis 2018 in 54 von 72 Läufen ein, Ya'alon tritt bis 2018 in 2 aus, Partei Ya'alon an der ersten Wahl ab 2019 in 1. Blau-Weiß 18, in einem Lauf verlässt Netanyahu 2025 den Likud. Bleibt hinter dem Schalter.

367 gemessen v676/v677. Blau-Weiß bei Traditionellen 5,7 (Standard 4,7), Peripherie 7,5 (5,5), an den Wahlen 19 (18), Likud im Rahmen, Startwahl, Band und Absurdes wie im Standard. Bleibt hinter dem Schalter bis zur Entscheidung FCM.

## 368 Zerlegung v675 Lauf 28, Netanyahu wechselt Januar 2025 zu Kulanu (Folgeauftrag zu v50, FCL, kein neuer Doc-Text, Frage FCO)

Spur (Lauf mit PYTHONHASHSEED=0 nachgerechnet, gleiches Ergebnis). Am 4. Januar 2021 wird Netanyahu verurteilt (7 Jahre Sperre), Regev wird Chef des Likud (Nachfolge in sperre, Doc Sperre). Am selben Tag begnadigt ihn der Präsident (20 %, Doc Begnadigung), die Sperre endet, den Vorsitz behält Regev. Seine Treue als Person (354) sinkt nach der Wahl 2021 auf 62. Im Juni 2023 fordert er Regev heraus und verliert 44,9 zu 55,1, damit ist seine Treue weg (354). Mit Groll 86 bis 96 gegen den Likud wechselt er am 30. Dezember 2024 zu Kulanu (austritte, Alternative Kulanu, nicht gesperrt). Jeder Schritt folgt dem Doc, kein Fehler im Code. Es ist eine Regelfrage (FCO). 366 kommt nach Entscheidung FCL trotzdem in den Standard.

## 369 Faktor der Bindung je Anteil (Werkzeug der Eichung, Folgeauftrag zu v50 Punkt 1 c, KT_BIND_ANT, ohne Wirkung im Standard)

Kein neuer Doc-Text. kern/modell.py BIND_ANT und bind_ant, der Faktor eines Anteils (pragmatisch, prinzipientreu, kompromisslos) ersetzt im Nutzen den Faktor 2,67 (358). Geeicht und gemessen mit Startbindung und Versatz am Wahltag je Satz (Bericht v51, 1c und 1d). Satz A (2,67 / 1,0 / 2,67, s520, v678/v679) und Satz B (1,5 / 1,5 / 4,0, s521, v680/v681) holen die Traditionellen in die Nähe der Quellen (Likud 49 bis 51 %), werfen aber den Likud aus dem Zielrahmen (Mitte unter 29, Abstürze 16 und 4 von 72). Nicht Standard, der Faktor bleibt 2,67 für alle.

## 370 Bonus für das Amt nur für die Führenden der Lager (Frage FCP und FCQ, von Pascal am 18. Dezember 2026 entschieden, Standard, Messschalter KT_AUS=amt_fuehrende)

Abschnitt Wahlentscheidung, Wahl des Regierungschefs, zu 176 und 206. Ersetzen „Jede Partei, die für eine Gruppe in Frage kommt (Vorauswahl, Verhältnis zum Milieu mindestens 0), bekommt dort 1,18 mal ihre Chance mal die Knappheit des Rennens“ durch „Den Bonus bekommen nur die beiden Führenden der Lager (206), jeder dort, wo er in Frage kommt (Vorauswahl, Verhältnis zum Milieu mindestens 0), 1,18 mal die Knappheit des Rennens. Andere Listen eines Lagers bekommen keinen Bonus, ihre Wähler wissen, dass sie den Ministerpräsidenten nicht stellen“.

Warum. Bericht v51, 2a. Gantz bekommt als Führender seines Lagers 40 bis 72 % der Chance Netanyahus, die Arbeitspartei im selben Lager 24 bis 47 %, ihre Wähler bleiben. Echt wechselten die Wähler der Arbeitspartei 2019 zum Herausforderer (INES, Union 2015 zu 50 % Blau-Weiß, 28 % Arbeitspartei). Gemessen v682/v683 (Versatz am Wahltag neu geeicht, s522), Likud 34, Blau-Weiß 21 statt 18, Arbeitspartei 11 statt 16, zwei größte 55 statt 50.

Code. kern/waehler.py AMT_NUR_FUEHR in amt_setzen.

## Messung zu 370 gegen den neuen Standard und Zerlegung der zweiten Wahl 2015 (Folgeauftrag zu v51, Entscheidung FCP, Frage FCQ)

Kein neuer Doc-Text. Die Messung v682/v683 lief schon auf dem neuen Standard, Arbeitskopie s522 enthält 366 und 367 (ERW_RANG und KI_KONSENS dort an). Vergleich daher gegen v686/v687 (Standard mit 366 und 367).

| Punkt | Standard v686/v687 | 370 v682/v683 |
|---|---|---|
| Likud Mitte 2019a/2019b/2020/2021/2022, Startwert 0 | 33/31/31/32/30,5 | 34/31/32/33/32 |
| Likud Mitte, Startwert 100 | 34/31/31/31,5/31 | 35/32/33/33,5/32,5 |
| Likud unter 12 | 1 von 72 (2026) | 1 von 72 (2024, Lauf 30 mit 12 Wahlen, im Standard derselbe Lauf mit 9 Wahlen und Likud 14) |
| zwei größte 2019a/2019b/2020 | 51,5/47/47 | 55/47,5/51 |
| nicht im Band | 13/13 | 12/12 |
| Startwahl Block 60 | 6 von 72 | 9 von 72 |
| zweite Wahl 2015 | 0 | 3 (alle mit Block 60) und 1 mit Block 59, Startwert 0 2 von 4 Läufen mit Block 60, NEIN (Grenze ein Drittel) |

Zerlegung v682 Lauf 21 mit Spur (KT_DBG_FORM). Ergebnis 2015 Likud 30, ZU 24, rechter Block 60, Yachad scheitert mit 2,92 %. Ohne Yisrael Beiteinu hat der rechte Block 60 Sitze, mit ihm sagt mindestens ein Partner nein (Chance 0). Bleibt die Einheitsregierung Likud, ZU, Kulanu. Die ZU sagt nein, Summe 0,7 und verdeckter Wert −2,3, zusammen −1,6 unter der Ja-Grenze 0, in allen drei Runden, zugestehen bringt nichts. Neuwahl am 12. Oktober 2015, danach Likud, Kulanu, Shas, UTJ, JH, Bennett. In den Läufen mit Block 60 im Standard sagt die ZU knapp ja (Likud, ZU, Kulanu, Versuch 1). Jeder Schritt folgt dem Doc, kein Fehler im Code. 370 bringt mehr knappe Startwahlen mit 60 Sitzen, und dort entscheidet ein knappes Nein der ZU. Frage FCQ, 370 bleibt hinter dem Schalter.

## 371 Rückkehr in den Vorsitz bei Begnadigung (Frage FCO, von Pascal am 18. Dezember 2026 entschieden, Standard nach Messung, Messschalter KT_AUS=gnade_rueckkehr)

Abschnitt Justiz, Begnadigung, ergänzen „Hat ein Chef den Vorsitz nur durch die Sperre nach einem Urteil verloren, kehrt er bei einer Begnadigung sofort in den Vorsitz zurück. Er bringt seine Treue als Person mit (354, 337). Der Nachfolger bekommt gegen ihn Groll wie bei einer gebrochenen Zusage (+60 mal Faktor des Typs und des Anteils). Läuft die Sperre ohne Begnadigung aus, gilt das nicht, dann muss er wie bisher herausfordern. Gilt für alle Parteien“.

Warum. Bericht v51 und 368, Netanyahu wird am selben Tag verurteilt und begnadigt, den Vorsitz behält Regev, Netanyahu verliert später die Herausforderung und wechselt zu Kulanu.

Code. kern/personen.py, sperre merkt sich bei Grund Verurteilung die Partei des Chefs (vorsitz_sperre), begnadigung ruft _gnade_rueckkehr. Dort wird der amtierende Chef abgelöst (Groll wie oben), der Begnadigte wird Chef, chef_wechsel übernimmt Amt und Folgen. Die Treue kommt über den Eintrag des früheren Chefs (treue_alt, 337) zurück, weil er nicht abgewählt wurde.

Messung v690/v691 (s526, Standard mit 371) gegen v686/v687. In 7 von 36 Läufen (Startwert 0) weicht der Verlauf ab, alle erst ab einer Begnadigung nach Urteil, etwa Lauf 28 (Ben-Gvir am 15. Dezember 2025 verurteilt und begnadigt, bleibt Chef von Otzma, im Standard folgt Marzel) und Lauf 29 (Bennett im März 2025). Zielrahmen gleich, Likud 33/31/31/32/30,5 und 34/31/31/32/30,5, Likud unter 12 1 von 72 (2026, wie Standard), zwei größte 51,5/47/47, nicht im Band 13/13, Startwahl unverändert, Netanyahu verliert und geht nie. Bleibt im Standard.

## Messung Start der Partei Gantz (Folgeauftrag zu v51, Punkt 1, kein neuer Doc-Text)

Werkzeuge gantz_start.py (je Lauf Gründung, Umfragen allein, gemeinsame Liste, erste Wahl), gantz_umfeld.py, gantz_probe.py (Zerlegung 5 Wochen nach der Gründung, Sitze ohne Messfehler und Hürde mit einzelnen Teilen ab- oder umgeschaltet). Ergebnis Standard v690/v691. Gründung 3,2 Monate vor der Wahl, Liste nach 1,8 Monaten (echt 3,4 und 1,8). Gantz allein in den Umfragen Mitte 9 bis 10, Spitze 13 (echt 12 bis 15, nach der ersten Rede 19 bis 24). Liste mit Yesh Atid in den ersten 5 Wochen 18 (echt 35 bis 36). Zerlegung (24 Läufe), Gantz 9,8, ohne Neuheitsbonus 5,5, mit Bonus mal 2,67 16,9, ohne Bonus für das Amt 9,3, ohne Teilung 11,1. Liste mit Yesh Atid 15,7 gegen 9,8 und 7,2 getrennt. Bekanntheit 90 und Ansehen 68 bei der Gründung passen zu den Quellen (Gantz nach der ersten Rede gleichauf mit Netanyahu als geeigneter Ministerpräsident). Keine Datenkorrektur, kein Fehler im Code.

## 372 Neuheitsbonus 1,6 statt 1,0 (Vorschlag, Frage FCR, Messgröße KT_NEU_BONUS=1.6, nicht im Standard)

Abschnitt Neuheitsbonus (183). Ersetzen „Voll ab Bekanntheit 80“ mit Höchstwert 1,0 durch Höchstwert 1,6 (S). Gilt für alle neuen Parteien.

Warum. Der Bonus wurde gegen die Bindung vor 358 geeicht. Seit die Bindung mal 2,67 zählt, verlieren neue Parteien gegen die alten. 355 (Bonus mal 2,67, FCB) auf neuem Standard v692/v693 bringt Gantz allein auf 20 bis 21 und Blau-Weiß auf 24, aber Likud unter 12 in 13 von 72 Läufen (Sa'ar, Bennett und andere neue Parteien ziehen mit). Mit 370 v694/v695 3 von 72 und Netanyahu gründet einmal neu. Der Zwischenwert 1,6 (v696/v697) bringt Gantz allein auf 14 bis 15 (echt 12 bis 15 nach der Gründung), Blau-Weiß 22, Likud 33/31/30/31/30 und 33/31/31/31/30, Likud unter 12 2 von 72 (Standard 1, beide 2026), Absurdes ok, Netanyahu nie. Mit 370 (v698/v699) Blau-Weiß 23, zwei größte 56,5, aber Likud unter 12 3 von 72 und zweite Wahl 2015 NEIN.

Code. keiner, kern/waehler.py NEU_BONUS liest KT_NEU_BONUS.

## 370 in den Standard (Folgeauftrag zu v52, Entscheidung FCQ)

Kein neuer Doc-Text über 370 hinaus. kern/waehler.py AMT_NUR_FUEHR an, ausschalten nur zum Messen mit KT_AUS=amt_fuehrende. Versatz am Wahltag aus der Eichung für 370 (s522, daten/eich_wahltag_gegen.json), gemessen v682/v683 (Bericht v51 und v52).

## Bonus für das Amt 2,0 und 2,67, Startwahl kippt (Folgeauftrag zu v52, Punkt 1, Messung, kein neuer Doc-Text)

Eichung je Variante (eich_bf.sh, Startbindung und Ausgangswerte, 8 Runden Versatz am Wahltag). Mit Bonus 2,67 (s527) und 2,0 (s530) findet die Eichung keinen festen Punkt. Von Runde zu Runde kippt die Startwahl zwischen zwei Bildern, in allen 36 Läufen einer Runde gleich. Bild 1 Likud 28 bis 31, ZU 25 bis 26, Kulanu 1 bis 3, Meretz 0,5 bis 1,2 %. Bild 2 Kulanu 20 bis 26, ZU 5 bis 9, Likud 10 bis 21 %. Ursache (Spur amt2015b, Lauf 0). Die Führenden der Lager werden aus der Wahlabsicht ohne den Bonus bestimmt (170), das zweite Lager führt die stärkste Liste außerhalb der Koalition (206). Ohne Bonus liegen dort ZU und Kulanu fast gleich (Bonus 1,0 mit 370 ZU 17, Kulanu 13 Sitze, Bonus 1,6 15 zu 15, ohne 370 20 zu 12), echt standen in den Umfragen Anfang 2015 ZU bei 22 bis 24 und Kulanu bei 8 bis 10. Mit großem Bonus braucht Kulanu für 7,6 % viel Versatz, überholt die ZU in der Wahlabsicht ohne Bonus, führt das zweite Lager und zieht den Bonus an sich. Mit Bonus 1,6 (s531) kommt die Eichung nahe an 2015 (Likud 23,85, Kulanu 6,84, Meretz 4,14 %), kippt aber in Runde 4 einmal.

## 373 Bewerber zum Start gelten bis zur Startwahl (Vorschlag, Frage FCS, Schalter KT_AN=amt_start_fest, nicht im Standard)

Abschnitt Wahlentscheidung, Wahl des Regierungschefs. Ergänzen „Bis zur Startwahl 2015 gelten die Führenden der Lager, die Chancen und die Knappheit zum Start (aus dem echten Ergebnis 2015, mit dem geeicht ist), wie bei der Chance zu regieren (293)“.

Warum. Siehe oben. Mit dem Schalter kippt die Startwahl bei Bonus 2,0 nicht mehr (Probe Lauf 0, Kulanu mit Versatz +0,3 bleibt bei 7,1 %, ohne Schalter 21,6 %). Nach der Startwahl gilt alles wie bisher, ein Herausforderer kann also aufsteigen.

Code. kern/spiel.py AMT_START_FEST, in umfrage vor amt_setzen.

## Paket Bonus für das Amt und Neuheitsbonus (Folgeauftrag zu v52, Punkt 1 bis 3, Messung)

Alle mit 370 und 373 (Schalter KT_AN=amt_start_fest), je eigene Eichung (eich_bf.sh, dazu 4 gedämpfte Runden eich_plus.sh, Kulanu über 15 % in 0 von 36). P1 Bonus 2,67, Neuheit 1,0 (s534, v712/v713). P2 2,67 und 1,6 (s535, v714/v715). P3 2,67 und 2,67 (s536, v716/v717). Ergebnisse im Bericht v53. Kurz, zwei größte an der 1. Wahl ab 2019 64 / 65 / 67 (echt 70, Standard 55), Blau-Weiß (Gantz mit Yesh Atid) 27 / 29 / 30, Likud 2019a 37 bis 41 (echt 35, über dem Band), Likud unter 12 2 / 1 / 4 von 72. test_richtung rot ab Bonus 1,2 (Abtastung richtung_scan.sh, Meretz ohne Ausgangswert 1,0 3,46 %, 1,2 3,18 %, 1,6 2,66 %, 2,0 2,19 %, 2,67 1,55 %). Die Startbindung kann Meretz nicht halten, sie steht im Säkularen Zentrum schon an der Obergrenze (Probe mit Strafterm Meretz mit Bonus 4,5 %, Meretz mit Bonus bleibt 2,6 %).

## 374 Bonus für das Amt ab der Startwahl 2,67 (Vorschlag, Frage FCT, Messgröße KT_AMT_BETA_NACH, nicht im Standard)

Abschnitt Wahlentscheidung, Wahl des Regierungschefs, Stärke des Bonus. Ergänzen „Bis zur Startwahl gilt die Stärke 1,0, mit der Start, Startbindung und feste Prüfungen geeicht sind. Ab der Startwahl gilt derselbe Maßstab wie für die Bindung, 2,67 (S)“.

Warum. Mit 2,67 schon zum Start kippt die Startwahl (ohne 373) und test_richtung wird rot (Meretz ohne Ausgangswert 1,55 %). Ab der Startwahl wirkt der Bonus im Verhältnis zur Bindung wie vor 358.

Code. kern/spiel.py AMT_BETA_NACH, nach dem Zählen der ersten Wahl. kern/waehler.py AMT_BETA_START, jedes Spiel beginnt mit dem Wert des Starts.

## 375 Stärke des Bonus für das Amt nach der Abstimmung über den Amtsinhaber (Vorschlag, Frage FCU, Folgeauftrag zu v53 Punkt 1, Schalter KT_AN=amt_abstimmung, Werte S KT_AMT_REF_UNTEN 0,2, KT_AMT_REF_OBEN 0,6, KT_AMT_REF_MAX 2,67, nicht im Standard)

Abschnitt Wahlentscheidung, Wahl des Regierungschefs, Stärke des Bonus. Ergänzen „Die Stärke des Bonus hängt davon ab, wie sehr die Wahl eine Abstimmung über den amtierenden Ministerpräsidenten ist. Maß ist der Anteil der Sitze in der Wahlabsicht ohne Bonus, den die übrigen jüdischen Listen halten, deren Spitze eine Koalitionssperre gegen ihn hat (Groll ab 60, 362). Die Liste des Ministerpräsidenten und die arabischen Listen zählen nicht mit. Bis 20 % gilt 1,0, ab 60 % 2,67, dazwischen gerade (S)“.

Warum. Entscheidung Pascal zu FCT. 2015 waren fast alle Parteien für eine Koalition mit Netanyahu offen, 2019 bis 2020 war die Wahl eine Abstimmung über ihn. Bezugsgröße echt (Sitze der Wahl, ohne Likud und arabische Listen), 2015 Meretz 5 von 77 (6 %), April 2019 Blau-Weiß, Arbeitspartei und Meretz 45 von 75 (60 %), September 2019 mit Yisrael Beiteinu 52 von 75 (69 %), 2020 47 von 69 (68 %). Die arabischen Listen zählen nicht, weil sie mit keinem jüdischen Ministerpräsidenten regieren, ihre Haltung zählt sonst schon 2015 als Abstimmung. Klientelparteien zählen wie jede jüdische Liste, sie sperren nicht und senken den Anteil, wie echt.

Code. kern/waehler.py amt_abstimmung, am Anfang von amt_setzen (jede Umfrage und die Eichung zum Start). AMT_REF_STAND und s.amt_ref_wahl (je Knessetwahl) nur zur Messung.

## 376 Flügel Mitte (Nachtrag 1 zu Folgeauftrag zu v53, Entscheidung Pascal, Datenkorrektur nach 65 und 74, Werte S mit Quelle, Schalter KT_AN=fluegel_mitte, Standard nach Messung)

Tabelle 65b ergänzen (Flügel je Milieu, angehängt als letzter Flügel).

| Milieu | Flügel | Anteil | Richtung | Teil der Spanne | Herkunft des Anteils |
| --- | --- | --- | --- | --- | --- |
| Traditionelle | Mitte | 0,14 | wie Nationaler Flügel, Sicherheit 0 | Sicherheit 0,2 bis 0,5 (+2 bis +35) | Nationaler Flügel 0,59 auf 0,52, Tauben 0,15 auf 0,08 |
| Säkulare Peripherie | Mitte | 0,15 | wie Hauptflügel, Sicherheit 0 | Sicherheit 0 bis 0,5 (0 bis +40) | Hauptflügel 0,795 auf 0,645 |

Quellen. IDI Wahlumfrage 1/2019 (Hermann und Anabi, Januar 2019, Tabelle 2, Juden), Selbsteinstufung links, Mitte-links, Mitte, Mitte-rechts, rechts. Ultraorthodoxe 2, 4, 2, 29, 60. Religiöse 0, 0, 11, 6, 81,5. Religiöse Traditionelle 0, 5, 8,5, 14, 71. Nicht religiöse Traditionelle 3, 7, 17, 23, 46. Säkulare 13, 10, 26, 20, 25. Größen der Gruppen (CBS 2018, Juden) nicht religiöse Traditionelle etwa 21, religiöse Traditionelle etwa 12 %.

Zuordnung. Traditionelle aus beiden Gruppen der Traditionellen nach ihrer Größe (links 2, Mitte-links 6, Mitte 14, Mitte-rechts 20, rechts 55 %). Säkulares Zentrum, Säkulare Peripherie und Russischsprachige zusammen aus den Säkularen, nach ihrer Größe im Modell (19,4, 8,2, 13,0 %). Nationalreligiöse aus den Religiösen. Ultraorthodoxe aus den Ultraorthodoxen. Russischsprachige zusätzlich Times of Israel (Februar 2015, Einwanderer seit 1989) rechts 31, Mitte-rechts 31 %, Khanin (2017) über 60 % gemäßigt rechts und 15 bis 20 % weiter rechts, kaum links.

Abgleich je Milieu (Flügel nach Lage auf der Sicherheit).

| Milieu | Flügel im Modell (links und Mitte-links, Mitte, rechts und Mitte-rechts) | Quelle | Folge |
| --- | --- | --- | --- |
| Traditionelle | Tauben 0,15, keine Mitte, rechts 0,85 | 8, 14, 75 % (Rest ohne Angabe) | Flügel Mitte 0,14, Tauben 0,08 |
| Säkulare zusammen | Friedenslager und Tauben 22, Liberale Mitte und Säkular-liberale Mitte 25, rechts 53 % | 23, 26, 45 % (ohne Angabe 6) | zusammen passt es bis auf 5 Punkte rechts. Nur die Säkulare Peripherie hat keine Mitte, sie bekommt 0,15, dann Mitte 28, rechts 50 % |
| Russischsprachige | Säkular-liberale Mitte 0,2, rechts 0,8 | rechts und Mitte-rechts 62 bis 80 % | passt, nichts angelegt |
| Nationalreligiöse | Moderate 0,07 (Sicherheit +15 bis +55), rechts 0,93 | Mitte 11, rechts und Mitte-rechts 87,5 % | Mitte abgebildet (Moderate), 4 Punkte kleiner, nichts angelegt |
| Ultraorthodoxe | Hauptströmung Sicherheit 0 (Mitte der Spanne), Nationaler Rand 0,05 | Mitte 2, rechts und Mitte-rechts 89 % | keine Mitte in der Quelle, nichts angelegt. Die Hauptströmung steht auf Sicherheit in der Mitte der Spanne (+40), die Wähler folgen dem Rat, Lage zählt dort wenig |
| Arabische Bürger, Drusen | | keine Quelle auf derselben Skala gefunden (IDI 1/2019 Araber nur gesamt) | nichts angelegt |

Lage. Wie der Flügel, aus dem er kommt, nur auf der Sicherheit in der Mitte (Richtung 0). Traditionelle +2 bis +35, Mitte +18,5, Säkulare Peripherie 0 bis +40, Mitte +20, zwischen Yesh Atid (+5), Kulanu (+30) und Likud (+65). Ein Flügel, der kleiner wird, behält seine Richtung.

Bindung. Die neuen Zellen eicht die Startbindung wie jede Zelle (eich_bindung.py, Verteilung nach Nähe, Hauptpartei je Zelle). 215 (Likud Hauptpartei in jedem Flügel der Traditionellen) gilt für die alten Flügel, im Flügel Mitte bleibt der Wert der Eichung. Werkzeug, die Eichung behandelt den Flügel Mitte nicht als Gegenflügel (173), die Regel bleibt beim Flügel davor wie bisher.

Andere Teile des Modells. Die Flügel der Wähler wirken im Wählermodell (Stützstellen, Bindung je Zelle, Teilung), beim Verschieben der Flügel mit den Stimmungen (milieus.fluegel_verschieben, der Flügel Mitte liegt auf der Sicherheit unter der Mitte der Spanne und verliert bei einer Stimmung nach rechts an die rechten Flügel) und in der Prüfung der Richtung (test_richtung). Gruppen der Mitglieder und Flügel in Parteien (Abspaltung, Anführer) laufen über Milieu und Anteil, nicht über die Flügel der Wähler, sie bleiben unberührt. Lebenslagen wirken je Milieu und Anteil, unberührt. UI, der Milieubildschirm zeigt die Flügel je Milieu, er bekommt den Flügel Mitte als weitere Zeile (UI-Eintrag).

Code. kern/waehler.py FLUEGEL_MITTE, MITTE_DEF, Spalte Mitte bei 215. uebergabe/diag/eich_bindung.py Gegenflügel ohne Mitte.

## 377 Gewicht der Positionen (Vorschlag, Folgeauftrag zu v53 Punkt 2 c, Messgröße KT_POS_FAKTOR, Wert S, von Pascal zum Messen freigegeben, nicht im Standard)

Abschnitt Wählermodell, Nutzen. Ergänzen „Das Gewicht der Positionen (beta) zählt mal 2,67 (S), wie die Bindung seit 358“. Gemessen mit 2,67 und 1,6. Code kern/waehler.py POS_FAKTOR.

## 378 Flügel nach Quellen in beide Richtungen (Nachtrag 2 zu Folgeauftrag zu v53, Entscheidung Pascal, Datenkorrektur nach 65 und 74, Werte S mit Quelle, Schalter KT_AN=fluegel_quellen, ersetzt 376, Standard nur zusammen mit dem Gewicht der Positionen, wenn der Zielrahmen hält)

Quellen wie 376 (IDI 1/2019, Tabelle 2). Dazu Russischsprachige (Times of Israel, Februar 2015, rechts 31, Mitte-rechts 31 %, Khanin 2017 über 60 % gemäßigt rechts und 15 bis 20 % weiter rechts), Tel Aviv April 2019 Blau-Weiß 45,8, Likud 19,2, Meretz 9,0, Zehut 2,0 % (Times of Israel), Tel Aviv 2015 Union 34,3, Likud 18,3, Meretz 13,0, Yesh Atid 11 % (Ynet).

Verteilung der Säkularen auf die drei Milieus (Größen im Modell Säkulares Zentrum 19,4, Säkulare Peripherie 8,2, Russischsprachige 13,0 % der Wähler). Säkulare zusammen (IDI, auf 100 gerechnet) links und Mitte-links 24,4, Mitte 27,7, Mitte-rechts und rechts 47,9 %, in Punkten der 40,6 links 9,9, Mitte 11,2, rechts 19,4. Russischsprachige rechts 80 % (Khanin, ToI 62 % ohne die Unentschiedenen), Mitte 20 %, das sind 10,4 und 2,6 Punkte. Bleiben für Zentrum und Peripherie links 9,9, Mitte 8,6, rechts 9,0. Die rechte Seite im Säkularen Zentrum nach Tel Aviv (rechte Listen 2019 zusammen etwa ein Viertel, Likud 18 bis 19 % in beiden Wahlen) 0,25, also 4,9 Punkte, der Rest der rechten Seite (4,1) liegt in der Peripherie (0,51 der Peripherie). Die Tauben der Peripherie (0,15) bleiben links, die Mitte der Peripherie ist der Rest (0,34). Das Säkulare Zentrum bekommt dann links 0,45 und Mitte 0,30.

Flügel je Milieu (alle Flügel, Anteile zusammen 1).

| Milieu | Flügel | Anteil vorher | Anteil | Richtung Sicherheit | Teil der Spanne oder Bereich Sicherheit | Gruppe der Quelle |
| --- | --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | Friedenslager | 0,40 | 0,45 | − | 0 bis 0,45 (−70 bis −20) | Säkulare links und Mitte-links |
| Säkulares Zentrum | Liberale Mitte | 0,38 | 0,30 | + | 0,35 bis 1,0 (−31 bis +40) | Säkulare Mitte |
| Säkulares Zentrum | Falken | 0,22 | 0,25 | + | Bereich +35 bis +70 | Säkulare Mitte-rechts und rechts, eigener Flügel statt Gegenflügel |
| Säkulare Peripherie | Hauptflügel (einziger) | 0,795 | 0,455 | + | ganze Spanne (0 bis +80) | Säkulare Mitte-rechts und rechts |
| Säkulare Peripherie | Säkulare Radikale Rechte | 0,015 | 0,015 | + | Bereich +84 bis +100 | Säkulare rechts (radikal) |
| Säkulare Peripherie | Antiklerikale Rechte | 0,04 | 0,04 | + | ganze Spanne, Religion −80 bis −60 | Säkulare rechts (antiklerikal) |
| Säkulare Peripherie | Tauben | 0,15 | 0,15 | − | Bereich −30 bis +20 | Säkulare links und Mitte-links |
| Säkulare Peripherie | Mitte | neu | 0,34 | 0 | 0 bis 0,5 (0 bis +40) | Säkulare Mitte |
| Russischsprachige | Hauptflügel (einziger) | 0,80 | 0,80 | + | ganze Spanne (+5 bis +100) | Russischsprachige rechts und Mitte-rechts |
| Russischsprachige | Säkular-liberale Mitte | 0,20 | 0,20 | − | Bereich 0 bis +40 | Russischsprachige Mitte und links |
| Traditionelle | Nationaler Flügel | 0,59 | 0,52 | + | ganze Spanne (−20 bis +90) | Traditionelle rechts und Mitte-rechts |
| Traditionelle | Sozialer Flügel | 0,22 | 0,22 | + | 0 bis 0,7 | Traditionelle rechts und Mitte-rechts (Wirtschaft sozial) |
| Traditionelle | Radikale Rechte | 0,04 | 0,04 | + | Bereich +84 bis +100 | Traditionelle rechts (radikal) |
| Traditionelle | Tauben | 0,15 | 0,08 | − | Bereich −30 bis +20 | Traditionelle links und Mitte-links |
| Traditionelle | Mitte | neu | 0,14 | 0 | 0,2 bis 0,5 (+2 bis +35) | Traditionelle Mitte |
| Nationalreligiöse | Hauptströmung | 0,81 | 0,77 | + | 0 bis 0,8 | Religiöse rechts und Mitte-rechts |
| Nationalreligiöse | Kahanisten | 0,12 | 0,12 | + | 0,8 bis 1,0 | Religiöse rechts (radikal) |
| Nationalreligiöse | Moderate | 0,07 | 0,11 | − | Bereich +15 bis +55 | Religiöse Mitte |
| Ultraorthodoxe | Hauptströmung (folgt dem Rat) | 0,95 | 0,95 | 0 | 0 bis 0,75 (+10 bis +70) | Ultraorthodoxe, alle Stufen (Mitte 2, links 6 %, kein eigener Flügel) |
| Ultraorthodoxe | Nationaler Rand | 0,05 | 0,05 | + | 0,75 bis 1,0 | Ultraorthodoxe rechts (Zuwachs Religiöser Zionismus) |
| Arabische Bürger, Drusen | unverändert | | | | | keine Quelle auf derselben Skala |

Ultraorthodoxe. Die Spanne auf der Sicherheit (+10 bis +90) liegt ganz rechts der Mitte der Parteien (Yesh Atid +5), die Hauptströmung steht mit +40 zwischen Kulanu und Likud, Mitte-rechts. Links und Mitte zusammen 8 % haben keinen eigenen Flügel, ihre Wähler folgen dem Rat, kein neuer Flügel.

Bindung. Neue und geänderte Zellen aus der Eichung wie jede Zelle. Die Falken zählen in der Eichung nicht mehr als Gegenflügel (173), sie bekommen eine Hauptpartei je Zelle nach Nähe, in der Probe der Likud (1,0 in allen drei Zellen), wie Tel Aviv 2015 und 2019 (Likud 18 und 19 %) erwarten lässt. test_richtung grün (Probe mit Positionen mal 2,67 und Paket, Falken Likud 79 %, Meretz ohne Ausgangswert 3,89 %).

Code. kern/waehler.py FLUEGEL_QUELLEN, QUELLEN_SETZEN, Mitte der Peripherie 0,34. uebergabe/diag/eich_bindung.py Falken ohne Gegenflügelregel.

## 379 Religion der Partei Gantz gegen Quellen geprüft (Folgeauftrag zu v54, Punkt 2, FCV, keine Änderung)

Geprüft wird Religion −40 (Startdaten Personen 2015, Benny Gantz, seit 265). Quellen. Programm von Blau-Weiß 2019 (Times of Israel, JPost, Israel Hayom), Verkehr am Schabbat in säkularen Gemeinden nach Entscheidung der Gemeinde, Lebenspartnerschaft auch für gleichgeschlechtliche Paare statt Zivilehe, Wehrpflicht und Kernlehrplan für Ultraorthodoxe, Reform der Kaschrut. Laut Stern (Yesh Atid in Blau-Weiß) Lebenspartnerschaft, keine Zivilehe. Wähler von Blau-Weiß im Januar 2020 zu 69,5 % säkular und zu 23 % traditionell nicht religiös (Israeli Voice Index des IDI, ausgewertet von Hiddush). 96 % der Wähler von Blau-Weiß wollten eine Regierung ohne die ultraorthodoxen Parteien (Hiddush, November 2019).

Einordnung auf der Skala im Doc. Awoda −60 und Yesh Atid −65 haben die Zivilehe im Programm, Kulanu −10 hält den Status quo, Likud +20 erhält ihn. Blau-Weiß ändert den Status quo in drei Punkten, ohne Zivilehe und ohne Trennung von Religion und Staat, also zwischen Kulanu und Yesh Atid. −40 liegt dort, 134 hatte mit denselben Quellen −50 vorgeschlagen. Keine Quelle spricht für einen religiöseren Wert.

Gegenprobe im Modell (Stand H, 378 mit Paket und Positionen mal 2,67, v734 und v735, erste Wahl ab 2019). Von den Sitzen der Liste Gantz kommen etwa 19 % aus den Traditionellen (4,8 von gut 25 Sitzen aus den vier gemessenen Milieus), echt etwa 23 % traditionell nicht religiös. Die Zusammensetzung trifft, zu klein ist Blau-Weiß insgesamt (23 statt 35 Sitze). Dass die Kompromisslosen der Traditionellen Gantz aus der Vorauswahl werfen, folgt aus ihrer Lage (+27 und mehr gegen −40) und passt zu den 7,5 % der Wähler von Blau-Weiß, die sich religiöser als traditionell nicht religiös einstufen.

Ergebnis. Keine Änderung, kein Schalter.

## 380 Neuheitsbonus endet über dem Anker (Vorschlag zu Frage FCW, Folgeauftrag zu v54 Punkt 4, Schalter KT_AN=neu_deckel, Grenze S KT_NEU_DECKEL 0,20, nicht im Standard)

Abschnitt Neuheitsbonus. Anfügen „Liegt eine neue Partei, die allein auf ihrer Liste steht, in der Umfrage über 20 % (oberer Rand des Ankers aus dem Stand), endet ihr Neuheitsbonus auf einmal. Was sie danach hält, sind Bindung, Positionen und Spitze.“

Warum. Abstürze des Likud mit dem Paket (375 mit 364, Neuheitsbonus 2,67, v722 und v723). Alle 5 Läufe mit Likud unter 12 Sitzen liegen 2024 bis 2026, nach Sperre oder Abgang von Netanyahu und einem Chefwechsel. In 4 davon wächst eine erfundene neue Partei (Gründer aus dem Spiel) mit vollem Bonus von etwa 17 % beim Start auf 22 bis 28 Sitze und nimmt 55 bis 66 % der Traditionellen, in den Umfragen bis 47 Sitze (Lauf 20, Partei 109, Ausgangswert 2,6 beim Start). Erfundene Listen ab 15 Sitzen an Wahlen ab 2019, mit Paket 9 von 348, ohne Paket 0 von 398. Gantz allein liegt mit dem Paket in 50 von 67 Läufen irgendwann über 24 Sitzen (Mitte etwa 29), Anker im Doc 19 bis 24 nach der ersten Rede. Echtes Vorbild für einen tiefen Fall des Likud nach einer neuen Partei ist 2006 (Kadima, Likud 12).

Code. kern/spiel.py NEU_DECKEL nach ausgangswert_zeit, Spur neu_deckel_log. tests/verlauf/lauf.py schreibt sie mit.

## 381 Alter der Parteien zur Startwahl nach der Regel im Doc für alle neuen Parteien seit 2012 (Folgeauftrag zu v54, Punkt 1 a, Daten mit Quelle, Schalter KT_AN=neu2015_doc, nicht im Standard)

Kein neuer Doc-Text. Die Regel im Abschnitt Parteiidentifikation (1 minus 0,75 hoch Zahl der Knessetwahlen vor 2015) gilt für jede Partei, in den Daten standen nur Yesh Atid (1) und Kulanu (0). Nachgetragen Yachad 0 (gegründet 15. Dezember 2014, Times of Israel, IDI), Hatnua 1 (27. November 2012, IDI, Wikipedia, Wahl 2013), Otzma 1 (als Otzma LeYisrael 13. November 2012, JPost, Jewish Virtual Library, Wahl 2013). Deckel also Yachad 0, Hatnua und Otzma 0,25 statt 1,0. Gemessen vorher Yachad bei den Traditionellen bis 0,38, Hatnua im Säkularen Zentrum 0,25 (trifft schon), Otzma bei den Nationalreligiösen 1,0.

Neue Parteien der Wahl 2015 (Folgeauftrag zu v54, Punkt 1 a). Nur Kulanu und Yachad, beide stehen schon in 353. Zionistische Union (Dezember 2014) und Vereinte Liste (Januar 2015) waren neue Listen alter Parteien, Bindung und Neuheitsbonus hängen an Parteien, für sie ändert sich nichts.

Offen (Frage FCX im Bericht v55). Wörtlich genommen gilt die Regel auch für alte Parteien mit fünf bis neun Wahlen vor 2015 (Yisrael Beiteinu 0,76, Meretz 0,87, Shas 0,92). Der Code behandelt sie als voll.

Code. kern/waehler.py WAHLEN_VOR_2015, wirkt über uebergabe/diag/eich_bindung.py (alter) in der Eichung.

Nachtrag zu 380 (Nachtrag 1 zu Folgeauftrag zu v54, Pascal 19. Dezember 2026). FCW nein, keine neue Schwelle. Der Schalter bleibt aus und wird nicht gemessen. Stattdessen wird der Wert des Neuheitsbonus an den Ankern geeicht (Start der Partei Gantz 12 bis 15 Sitze, nach der ersten Rede 19 bis 24, erfundene Parteien 10 bis 20 % aus dem Stand).

## 382 Gewicht der Positionen je Achse (Nachtrag 1 zu Folgeauftrag zu v54, Punkt 1 b, Entscheidung Pascal, Werte S, Schalter KT_POS_ACHSEN, im Gesamtlauf S=2.67)

Abschnitt Wählermodell, Nutzen aus den Positionen. Anfügen „Das Gewicht jeder Achse ist Gewicht des Milieus mal Wichtigkeit der Achse mal Faktor der Achse. Der Faktor ist bei Sicherheit 2,67 (S), auf den übrigen Achsen 1. Er wirkt nur auf den Nutzen, nicht auf die Vorauswahl (Schmerzgrenze).“

Warum. Die Selbsteinstufung links bis rechts, nach der die Flügel gebaut sind (378), misst in Israel vor allem Sicherheit. Das Gewicht der Positionen war nötig, damit die Mitte bei Sicherheit nicht am Likud klebt (377), auf allen Achsen zog es aber Wähler über Wirtschaft und Religion vom Likud weg (Bericht v54, Likud 22 bis 26). Nation nicht, weil die Zerlegung dort fast nichts zeigt (Likud gegen die Flügel der Traditionellen und die Mitte der Peripherie −0,03 bis −0,04).

Zerlegung je Achse (uebergabe/diag/naehe_achsen55.py, Positionen mal 2,67 auf allen Achsen, Woche vor der ersten Wahl ab 2019, Läufe 0 und 1). Traditionelle Sozialer Flügel, Likud −2,2 bis −2,5, davon Sicherheit −1,2 bis −1,6, Wirtschaft −0,8 bis −0,9, Shas −1,0 bis −1,1. Nationaler Flügel, Likud −1,1 bis −1,3 (Sicherheit −0,8 bis −1,0), Kulanu −0,9. Mitte der Peripherie, Likud −1,4 bis −1,8 (Sicherheit −0,8 bis −1,2), Blau-Weiß −0,5. Den größten Teil trägt die Sicherheit, siehe 383.

Code. kern/modell.py POS_ACHSE (Gewicht der Achse in _geometrie und im Schlüssel des Zwischenspeichers). 377 (KT_POS_FAKTOR) bleibt als Messgröße.

## 383 Rechte Flügel liegen bei Sicherheit oberhalb der Mitte (Vorschlag zu Frage FCY, Datenkorrektur nach der Regel aus Nachtrag 2 zu v53, Schalter KT_AN=fluegel_lage_s, nur mit 378, nicht im Standard)

Abschnitt Milieus, Flügel, Tabelle aus 378. Spalte Lage Sicherheit. Suchen „| Traditionelle | Nationaler Flügel | 0,59 | 0,52 | + | ganze Spanne (−20 bis +90) |“, ersetzen „| Traditionelle | Nationaler Flügel | 0,59 | 0,52 | + | 0,5 bis 0,95 (+35 bis +84) |“. Sozialer Flügel „0 bis 0,7“ durch „0,5 bis 0,95 (+35 bis +84)“. Säkulare Peripherie Hauptflügel (einziger) und Antiklerikale Rechte „ganze Spanne“ durch „0,5 bis 1,0 (+40 bis +80)“. Russischsprachige Hauptflügel „ganze Spanne (+5 bis +100)“ durch „0,37 bis 1,0 (+40 bis +100)“.

Warum. Jeder Teil der Selbsteinstufung gehört genau einem Flügel (Nachtrag 2 zu v53). Die rechten Flügel stehen für rechts und Mitte-rechts, lagen aber bei Sicherheit über die ganze Spanne, ihre Pragmatischen damit links der eigenen Mitte (Traditionelle Nationaler Flügel +7,5, Sozialer Flügel −1, Mitte +2 bis +35). Anteile, Richtung und die übrigen Achsen bleiben. Bindung aus der Eichung wie jede Zelle.

Code. kern/waehler.py LAGE_S_RECHTS.

## 384 Die Mitte hat keine Richtung (Vorschlag zu Frage FCZ, Schalter KT_AN=mitte_ohne_richtung, nur mit 376 oder 378, nicht im Standard)

Abschnitt Milieus, Flügel, Mitte (376, 378). Suchen „Lage, wie der Flügel, aus dem er kommt, nur bei Sicherheit in der Mitte (Richtung 0“, ersetzen „Lage, wie der Flügel, aus dem er kommt, ohne Richtung auf allen Achsen (Richtung 0, die Kompromisslosen stehen so mittig wie die Pragmatischen, nur fester“. Gilt für die Mitte der Traditionellen und der Säkularen Peripherie.

Warum. Mit Sicherheit allein mal 2,67 (382, v750/v751, eigene Eichung s554) ist test_richtung rot, Mitte der Traditionellen, gemäßigte Partei Kulanu gewinnt zu den Kompromisslosen hin (12 / 57 / 68 %). Die geerbte Richtung bei Religion und Nation trennt die Mitte kaum noch, Sicherheit liegt für alle Lagen in der Mitte bei Kulanu. Ohne Richtung prüft der Test die Mitte nicht mehr. Das ändert, welche Zelle geprüft wird, deshalb nur nach Entscheidung von Pascal.

Code. kern/waehler.py im Block FLUEGEL_MITTE.

Nachtrag zu 381. Otzma getrennt hinter KT_AN=neu2015_otzma (Frage FDA). Mit Otzma auf 0,25 (Eichung s556 mit 382, 384, 353) kippen die Kahanisten in test_richtung zu Tkuma (Otzma prag 8, prinzipientreu 1, kompromisslos 2 %, Tkuma 34 / 48 / 57 %), auch „Nationalreligiöse kompromisslos“ unter wer wählt wen. Der feste Test geht vor, bis Pascal entscheidet. KT_AN=neu2015_doc setzt nur Yachad 0 und Hatnua 1.

## 385 Neuheitsbonus an den Ankern geeicht, 2,3 statt 2,67 im Paket (Nachtrag 1 zu Folgeauftrag zu v54, Punkt 2, Wert S, Messgröße KT_NEU_BONUS, Standard bleibt 1,0)

Kein neuer Doc-Text, der Wert steht als S im Abschnitt Neuheitsbonus und gilt mit dem Paket. Gemessen auf dem Stand des Gesamtlaufs ohne 383 (s556, eigene Eichung, je 36 Läufe, 2,67 aus 382 allein).

| Wert | Gantz erste Umfrage allein (Anker 12 bis 15) | Gantz Höchstwert allein im ersten halben Jahr (Anker 19 bis 24) | erfundene neue Parteien erste Umfrage, 90 % (Anker bis 24) | Likud 2019a bis 2022 | Likud unter 12 |
| --- | --- | --- | --- | --- | --- |
| 1,0 (Standard v682/v683) | 7 | 11 | 5 | 34 / 31 / 32 / 33 / 32 | 1 |
| 1,6 (v754) | 10 | 13 | 5 | 32 / 29,5 / 28,5 / 30 / 30 | 1 |
| 2,0 (v755) | 11,5 | 27 | 8 | 32 / 29 / 27 / 27 / 27 | 0 |
| 2,3 (v756) | 13 | 24 | 10 | 29 / 28 / 27 / 28 / 26 | 2 |
| 2,67 (v750) | 15,5 | 25 | 11 | 27 / 26 / 25,4 / 26,8 / 26,3 | 3 |

Gewählt 2,3, der einzige Wert, bei dem beide Anker der Partei Gantz in der Mitte getroffen werden. Erfundene Parteien starten bei jedem Wert im Anker. Die Eichung der Startwahl hängt nicht am Wert, zur Startwahl wird keine Partei neu gegründet (die Wirkung von 353 beginnt erst danach).

Entscheidungen Pascal zu Bericht v55 (19. Dezember 2026). FCX ja, Doc-Text zu 381 siehe unten. FCY (383) nein, vorerst, bleibt hinter dem Schalter. FCZ (384) ja, in den Gesamtlauf und mit ihm in den Standard, ein Flügel Mitte hat kein hartes Ende, test_richtung prüft bei ihm keine Reihenfolge. FDA ja, Otzma voll, Yachad 0, Hatnua 1 (KT_AN=neu2015_otzma bleibt aus). FDB nicht jetzt, test_richtung unverändert.

Zu 381 (FCX, FDA). Abschnitt Parteiidentifikation, Regel zur Bindung zum Start. Nach „1 − 0,75 hoch n, n = Zahl ihrer Knessetwahlen vor 2015“ anfügen „Gilt für Parteien mit höchstens zwei Knessetwahlen vor 2015, ältere starten voll. Gezählt wird die Wahlgeschichte der Strömung, wenn eine Partei sie unter neuem Namen fortsetzt und die alte Partei nicht daneben besteht (Otzma nach Kach und Eretz Yisrael Shelanu, voll). Spaltet sich eine Person von einer weiter bestehenden Partei ab, zählt die neue Partei neu (Yachad 0, Hatnua 1).“

## 386 Sperre liberaler Chefs gegen den Ministerpräsidenten schon ab der Ermittlung (Folgeauftrag zu v55, Punkt 1 c, Ergänzung zu 364, Schalter KT_AN=sperre_ermittlung, nur mit 364)

Zu 364. Nach „(ab der Ankündigung der Anklage bis zum Urteil oder Vergleich)“ anfügen „, gegen den amtierenden Ministerpräsidenten schon ab einer Ermittlung. Das gilt für die Koalitionssperre und das Lager, der Abzug in der Regierungsbildung (178) bleibt bei der Ankündigung.“

Warum. Echt schlossen Gabbay, Lapid und Gantz Netanyahu im Januar 2019 aus, vor der Ankündigung der Anklage (28. Februar 2019), wegen der laufenden Ermittlungen und der Empfehlungen der Polizei 2018. Die Verfahren gegen Netanyahu stehen im Doc nicht als Ereignis mit Datum, sie laufen über die Altlast (157, 196) und die Regeln der Skandale, der Code rechnet das so. Gemessen G1 (v756/v760, 71 Läufe). An der ersten Wahl ab 2019 stand Netanyahu in 33 Läufen unter Anklage, in 9 unter Ankündigung, in 13 lief die Ermittlung, in 14 war sie eingestellt, in 2 gab es keine. Sperren aus 364 gab es nur bei Ankündigung und Anklage, in den 13 Läufen mit Ermittlung allein höchstens Yisrael Beiteinu über Groll (Anteil bis 0,10, Bonus 1,0). Mit Bonus ab 2,0 an dieser Wahl (27 Läufe) zwei größte 62, Liste Gantz 30, Likud 35, mit Bonus 1,0 (38 Läufe) 50, 15,5, 30.

Code. kern/personen.py SPERRE_ERMITTLUNG, ermittelt_mp, in liberal_gegen.

## 387 Ärger der Wähler außerhalb der Zielmilieus zählt halb (Vorschlag zu Frage FDC, Folgeauftrag zu v55, Punkt 2, Schalter KT_AN=aerger_ziel, Wert S KT_AERGER_FREMD 0,5, nicht im Standard)

Abschnitt Regierungsbildung, Ärger der Wähler (Identität und Sache). Anfügen „Eine Partei rechnet den Ärger ihrer Wähler aus den eigenen Zielmilieus voll, den Ärger ihrer übrigen Wähler zur Hälfte (S). Sie verhandelt für ihre Kernwähler.“

Warum. test_spiel_2015 rot im Gesamtlauf (Problemliste 171). Je Stand mit eigener Eichung, 20 Läufe, echte Koalition Likud, Kulanu, Jüdisches Heim, Shas, UTJ: Standard 17, Paket 17, Mitte 17, Mitte mit Positionen 2,67 11, H 9, A1 7, G1 7. Innerhalb von G1 ändern 353, Neuheitsbonus 1,0 statt 2,3, Paket aus und Positionen aus nichts oder wenig (7, 7, 7, 8). Zerlegung Lauf 1 (uebergabe/diag/bildung55_dump.py, bildung55_teile.py). Zwischen Standard und G1 unterscheidet sich in der Bildung nur der Wählermix je Liste (abgeleitet.WZ). Likud 2015 hat in G1 17,8 % Wähler aus dem Säkularen Zentrum statt 7,4 % (die Falken wählen ihn, 378). Sein Ärger in der echten Koalition steigt von −24,8 auf −29,6, davon Säkulares Zentrum Identität −2,0 → −4,8 und Sache −3,0 → −7,2. Sein Wert für die echte Koalition in der Sondierung fällt von 131,7 auf 126,9, Likud mit ZU und Kulanu bleibt bei 125 bis 127, der Vorsprung schrumpft von 6,4 auf 0,4.

Gemessen. G1 mit 387, 16 von 20 (mit 0 statt 0,5 ebenfalls 16). Standard mit 387, 17 von 20 wie ohne.

Code. kern/vt/vtest.py AERGER_ZIEL, AERGER_FREMD in aerger_sitze.

Gemessen zu 386 (Folgeauftrag zu v55, Punkt 1 d). G1 mit 386, eigene Eichung s558, v761/v762, test_richtung grün. Bonus an der 1. bis 5. Wahl ab 2019 Mitte 1,97 / 1,84 / 2,02 / 1,67 / 1,32 (G1 überall 1,0), Anteil der Sperren 0,43 an der ersten Wahl (G1 0,10). Likud 30 / 29,5 / 29 / 29 / 29, unter 12 1, zwei größte an der ersten Wahl ab 2019 56,5 (G1 52), Blau-Weiß 22 (G1 21). Mit 387 dazu (G3, v763/v764) Blau-Weiß 28, zwei größte 58, Likud 28 / 27,1 / 27 / 28,9 / 28,9. Bleibt hinter dem Schalter bis zur Entscheidung.

Gemessen zu 387 (Frage FDC). G3 (G1 mit 386 und 387, Eichung aus s558, 387 wirkt nicht auf die Startwahl), test_spiel_2015 16 von 20, in den vollen Läufen echte erste Regierung 2015 52 von 72 (G1 17 von 71). Regierung ohne Likud nach 2015 in 9 und 4 von 36 (G1 3 und 3).

Entscheidungen Pascal zu Bericht v56 (19. Dezember 2026). 386 ja, gehört zum Gesamtlauf. FDC (387) ja, gilt für alle. FDD ja, messen, Gewicht der Prinzipientreuen beim Bonus für das Amt 0,5 (wie vor 359), Kompromisslose bleiben 0,25, test_richtung ohne Ausnahme grün.

## 388 Lagerwert mit den Kernwählern wie der Ärger (Vorschlag zu Frage FDE, Folgeauftrag zu v56, Punkt 2, Schalter KT_AN=lager_ziel, Wert wie 387, nicht im Standard)

Abschnitt Regierungsbildung, Lager nach Milieus (Lagerwert, Beziehungswert). Anfügen „Der Lagerwert rechnet wie der Ärger der Wähler (387) mit den Kernwählern, je Partei die Wähler aus ihren Zielmilieus voll, die übrigen zur Hälfte.“

Warum. Wahlen vor Mitte 2018 bei Block ab 61 (fruehwahl.py, beide Hälften zusammen). Standard 11 von 62, Paket 8 von 62, Mitte 9 von 62, Mitte mit Paket 6 von 62, H 24 von 66, A1 30 von 66, G1 25 von 65, G1 mit 386 27 von 66, G3 31 von 66. Der Sprung kommt mit 378 und dem Gewicht der Positionen (H). Erster Schritt in G3 meist „UTJ verlässt die Koalition, um Neuwahlen zu erzwingen“ (19 von 31, oft schon im September 2015), im Standard meist Austritt Yisrael Beiteinu (8 von 11). Spur Lauf 6 (uebergabe/diag/anreiz_probe.py, /tmp/utj_probe.py). Im August 2015 hat UTJ in G3 kein Lager (Lager mit Likud, Shas, Jüdischem Heim, Kulanu falsch, im Standard wahr), Regierungswille 10 statt 30, Neuwahlanreiz +7,9 statt −32,8. Der Lagerwert UTJ zu Likud liegt im Standard knapp über 0 und kippt in G3 unter 0, weil der Likud mit den Falken mehr Wähler aus dem Säkularen Zentrum hat (17,8 statt 7,4 %, Verhältnis Säkulares Zentrum zu Ultraorthodoxen −1). Ohne Lager zählt UTJ als größte Partei seines eigenen Lagers und rechnet mit der Chance auf das Amt.

Gemessen. G3 mit 388, Lauf 6, UTJ wieder im Lager, Neuwahlanreiz −32,8. test_spiel_2015 G3 mit 388 18 von 20 (ohne 16), Standard mit 388 siehe Bericht v57.

Code. kern/vt/abgeleitet.py LAGER_ZIEL, _kern_mix in lagerwert.

Gemessen zu FDD (Folgeauftrag zu v56, Punkt 1). G3 mit Prinzipientreuen 0,5 beim Bonus für das Amt (KT_AMT_PRINZ=0.5), eigene Eichung s560, v765/v766. test_richtung rot, Meretz ohne Ausgangswert 3,06 % (Grenze 3,25). Likud 32,5 / 32,5 / 29 / 31 / 29,2, zwei größte an der ersten Wahl ab 2019 63, Blau-Weiß 26, Absurdes NEIN in beiden Hälften. Bleibt bei 0,25 (359), der feste Test geht vor.

Gemessen zu 388 (Frage FDE). G4 (G3 mit 388, Eichung aus s559, 388 wirkt nicht auf die Startwahl), v767/v768, test_richtung grün (Meretz 3,56 %). Wahl vor Mitte 2018 bei Block ab 61 in 7 von 66 (G3 31), Yisrael Beiteinu bis Ende 2016 in der Regierung in 62 von 66 (G3 39), erste Regierung 2015 echt 65 von 72, test_spiel_2015 18 von 20. Blau-Weiß 30, zwei größte an der ersten Wahl ab 2019 64,5, Likud 30 / 28,5 / 25,4 / 25 / 26.

Entscheidungen Pascal zu Bericht v57 (19. Dezember 2026). FDD nein, test_richtung geht vor, Prinzipientreue bleiben 0,25. FDE (388) ja, Lagerwert einer Partei mit ihren Kernwählern wie der Ärger aus FDC, gilt für alle, in den Gesamtlauf und mit ihm in den Standard. FDF ja, Messreihe aus 385 auf G4 wiederholen (1,6, 2,0, 2,3, je 36 Läufe, Eichung aus G4), Wert nach beiden Ankern der Partei Gantz.

## 389 Neuheitsbonus auf G4 neu geeicht, 2,0 statt 2,3 (Frage FDF, Folgeauftrag zu v57, Punkt 1, Wert S, Messgröße KT_NEU_BONUS, Standard bis zur Übernahme 1,0)

Kein neuer Doc-Text, der Wert steht als S im Abschnitt Neuheitsbonus und gilt mit dem Paket. Ersetzt den Wert aus 385. Gemessen auf G4 (Gesamtlauf aus v57 mit 388, Eichung s561, je 36 Läufe).

| Wert | Gantz erste Umfrage allein (Anker 12 bis 15) | im Anker | Gantz Höchstwert allein im ersten halben Jahr (Anker 19 bis 24) | über 24 | Likud 2019a bis 2022 | Likud unter 12 |
| --- | --- | --- | --- | --- | --- | --- |
| 1,6 (v769) | 10 | 10 von 35 | 30 | 25 von 35 | 31,8 / 28,5 / 28,5 / 30,5 / 28 | 2 |
| 2,0 (v770) | 13 | 13 von 33 | 34 | 28 von 33 | 29,4 / 27,1 / 25,9 / 25,6 / 26,3 | 1 |
| 2,3 (v767) | 16 | 15 von 36 | 36,5 | 30 von 36 | 30 / 28,5 / 25,4 / 25 / 26 | 3 |

Gewählt 2,0, nur dort liegt die erste Umfrage in der Mitte des Ankers. Den Höchstwert trifft kein Wert. Er entsteht nicht durch den Neuheitsbonus, sondern durch den Bonus für das Amt, sobald die Partei Gantz im Wahlkampf allein das zweite Lager führt (386, Bonus 2,4 bis 2,67). Erfundene neue Parteien bleiben im Anker (erste Umfrage 90 % bei 8).

## 390 Auslöser Rettung (Vorschlag zu Frage FDG, Folgeauftrag zu v57, Punkt 6, Schalter KT_AN=ausl_rettung, Werte S, nicht im Standard)

Abschnitt Ereignis Listen, Auslöser. Neue Zeile „Rettung. Eine Partei hat einen eigenen Grund für die gemeinsame Liste, wenn die andere Liste allein wahrscheinlich an der Hürde scheitert (Chance über 50 %, S), mindestens 1 % der Stimmen hat (S) und im eigenen Lager steht. Die Inhalte prüft sie wie bei der Hürde mit dem doppelten Fenster und demselben politischen Lager. Platz 1 rettet nicht. Ob die Liste kommt, entscheidet wie immer die Summe.“

Warum. Otzma ohne Sitz an der ersten Wahl ab 2019 in G5 19 und 16 von 36 (Grenze 9). Zerlegung (otzma58.py, Spur KT_DBG_LISTE=Otzma). In 20 von 72 Läufen tritt die alte Liste Otzma mit Yachad wieder an (erstes Angebot nach Doc, besser als allein) und scheitert mit 2,8 bis 3,2 %. Die Liste mit Jüdischem Heim und Tkuma bekommt kein Angebot, weil das Jüdische Heim selbst keinen Auslöser hat (sicher über der Hürde, mit Otzma kein Gespräch im einfachen Fenster). Jede Partei braucht nach v337 einen eigenen Grund. Echt entstand die Liste 2019 auf Drängen Netanyahus, damit die Stimmen des Lagers nicht verfallen, Yachad zog im März 2019 zugunsten von UTJ zurück (Wikipedia, Union of Right-Wing Parties und Yachad).

Gemessen. G5 mit 390 (s562, Eichung aus G4, die Startwahl 2015 bleibt gleich), v772, 36 Läufe, gegen v770. Otzma ohne Sitz 17 statt 19 von 36. Liste Otzma mit Yachad unter der Hürde 12 (v770 11), Otzma verzichtet oder aufgelöst 2 (v770 5). Spur Lauf 9, das Jüdische Heim bietet Yachad und Otzma an (alle Werte positiv), nimmt aber das bessere Angebot der Partei Bennett, danach hat Bennett mit Otzma keinen Grund. Likud 30,5 / 27,6 / 27,1 / 25,9 / 27,0 (v770 29,4 / 27,1 / 25,9 / 25,6 / 26,3), Haredim unverändert 13 / 13 / 13 / 14 / 14,5, Absurdes ok. Wirkung klein.

Code. kern/vt/block3.py RETTUNG, _rettung, _au.

## 391 Flügel mit verwandtem Milieu übernimmt dessen Kerninteressen (Vorschlag zu Frage FDH, Folgeauftrag zu v57, Punkt 3, Schalter KT_AN=fluegel_ki, Änderung zu 168, nicht im Standard)

Abschnitt Milieus, Flügel, Absatz aus 168. Suchen „Bindung, Kerninteressen, Kandidat und die Spannen bleiben die des eigenen Milieus.“ Ersetzen „Er übernimmt auch dessen Kerninteressen. Bindung, Kandidat und die Spannen bleiben die des eigenen Milieus.“

Warum. Likud im Säkularen Zentrum an der ersten Wahl ab 2019 G5 4,9 % (Tel Aviv 2019 19 %). Die Falken (22 % des Milieus, verwandtes Milieu Säkulare Peripherie seit 168) wählen 2015 zu 72 bis 75 % Likud, an der ersten Wahl ab 2019 zu 9 bis 53 % (fluegel_probe58.py, 6 Läufe G5), der Rest geht an Blau-Weiß. Zerlegung. Kerninteressen des Säkularen Zentrums, Likud −2, Partei Gantz und Yesh Atid +3, mal gamma 0,15 ergibt 0,75 Nutzen für Blau-Weiß. Das wiegt mehr als der Vorsprung des Likud bei den Positionen (Likud −0,29, Gantz −0,46). Ohne Bindung wählen die Falken fast keinen Likud. Die Bindung der Falken an den Likud sinkt dazu 1,0 → 0,78 (392). Kerninteressen der Peripherie, Likud +2, Partei Gantz +2. Die Falken sind nach Doc das Milieu, das in der Sache wie die Peripherie denkt, nur die Kerninteressen kamen aus dem eigenen Milieu.

Gemessen. G5 mit 391, eigene Eichung s563 (die Startwahl ändert sich), v773, 36 Läufe, gegen v770. Likud 31 / 30 / 30 / 30,5 / 30 (v770 29,4 / 27,1 / 25,9 / 25,6 / 26,3), Likud im Säkularen Zentrum 11,4 % an der ersten Wahl ab 2019 (fluss58.py, 2015 21,2, 1. Wahl 14,7, 3. Wahl 21,5), Blau-Weiß 24 mit Yesh Atid, 26 ohne (v770 29), zwei größte 61 / 56,5 / 49 (v770 60 / 53 / 51), Gantz erste Umfrage allein 11 (Anker 12 bis 15), Höchstwert 27. Haredim 13,5 / 13 / 14 / 14,5 / 15,5, nicht im Band 8. Otzma ohne Sitz 19. Absurdes ok. test_richtung grün (Meretz 3,6 %). Wirkt auch auf den nationalen Rand der Ultraorthodoxen (Kerninteressen der Nationalreligiösen).

Code. kern/modell.py _VERWANDT_KI in _rest.

## 392 Bilanz der Bindung gegen die Startwahl (Vorschlag zu Frage FDI, Folgeauftrag zu v57, Punkt 2, Schalter KT_AN=bindung_start_ziel, nicht im Standard)

Abschnitt Wähler, Parteiidentifikation (laufende Bilanz). Anfügen „Die Bilanz misst die Wahl gegen die Startwahl. An der ersten Wahl des Spiels wird je Gruppe und Flügel das Verhältnis von Startbindung zu Ziel gemerkt, an jeder späteren Wahl wird das Ziel damit gewichtet (höchstens die Obergrenze). Wählt eine Gruppe wie 2015, bleibt ihre Bindung, wie sie ist.“

Warum. Likud fällt von Wahl zu Wahl (Problemliste 175, G5 nach Reihenfolge 33 / 31 / 28 / 27). Zerlegung. Bei den Traditionellen 52 → 47 % von der 1. zur 3. Wahl ab 2019 (Gegenproben nutzen_cf.py auf G4, 10 und 6 Läufe), davon Bonus für das Amt 10 → 4 Punkte, Bindung 26 → 15 Punkte, Kandidat 4 → 1. Spur der Bindung (bindung58.py, 3 Läufe, G5), Likud im Sozialen Flügel der Traditionellen 1,0 → 0,82 → 0,69, im Nationalen 1,0 → 0,89, Falken im Säkularen Zentrum 1,0 → 0,78, Yisrael Beiteinu bei den Russischsprachigen 1,0 → 0,85, Shas im Sozialen Flügel 0,50 → 0,56. Die Startbindung kommt aus der Eichung, das Ziel der Bilanz aus den Stimmen ohne Bonus für das Amt (175) geteilt durch die stärkste Partei der Zelle. Für den Likud liegt das Ziel fast überall unter der Startbindung, deshalb sinkt er auch dann, wenn die Gruppe wie 2015 wählt. Kein Fehler gegen das Doc, beide Regeln stehen so drin. Wohin die Stimmen gehen (likud_verlauf.py, 72 Läufe G5), Traditionelle an Haredim (+4) und rechte Listen (+4,5), Peripherie und Russischsprachige an Yisrael Beiteinu (+5,5 und +5). Anklage gegen Netanyahu 2021 bis 2022 27 gegen 32 Sitze, 2019 bis 2020 kein Unterschied, Abspaltungen und Treue ohne klare Wirkung.

Gemessen. G5 mit 392 (s564, Eichung aus G4, die Startwahl bleibt gleich), v774/v775, 72 Läufe. Likud 35 / 32 / 32,5 / 33,5 / 32,2 und 33,5 / 32 / 31 / 32 / 30,5 (G5 29,4 / 27,1 / 25,9 / 25,6 / 26,3 und 30 / 28,4 / 26,8 / 27,5 / 27). Likud unter 12 in 3 Läufen (2024 bis 2026, G5 1). Zwei größte an der 1. / 2. / 3. Wahl ab 2019 66 / 61 / 55 (G5 60 / 53 / 51). Blau-Weiß 28 (G5 29). Otzma ohne Sitz 2019a 14 und 14 (G5 19 und 16). Haredim 12 bis 13 (G5 13 bis 14). Frühe Wahl bei Block ab 61 14 von 66 (G5 10). Absurdes ok / ok. Feste Tests 12 von 12 grün, test_spiel_2015 18 von 20, test_richtung Meretz 3,56 %.

Code. kern/waehler.py BIND_START_ZIEL, _ZIEL0 in bindung_nach_wahl, kern/reset.py.

Gemessen zu G6 (Folgeauftrag zu v57, Gesamtlauf und beste Fassung). G5 mit 391 und 392, Eichung aus s563 (392 wirkt nicht auf die Startwahl), s565, v776/v777, 72 Läufe. Likud 36,5 / 33 / 33,5 / 34 / 33 und 35 / 33 / 33 / 33 / 31,8, unter 12 1, zwei größte an der 1. / 2. / 3. Wahl ab 2019 65,5 / 57 / 53, Blau-Weiß 31, Traditionelle Likud 56,5 / Blau-Weiß 21,8, Säkulares Zentrum Likud 10,9, Haredim 12 bis 13,5, Otzma ohne Sitz 16 und 17, frühe Wahl bei Block ab 61 10 von 66, Absurdes ok / ok, Gantz erste Umfrage allein 12, Höchstwert 32. Gesamtlauf G5 (Neuheitsbonus 2,0) Likud 29,4 / 27,1 / 25,9 / 25,6 / 26,3 und 30 / 28,4 / 26,8 / 27,5 / 27, Blau-Weiß 29, feste Tests 12 von 12 grün. Feste Tests G6 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %). Standard unverändert bis zur Entscheidung über FDH und FDI.

Entscheidungen Pascal zu Bericht v58 (19. Dezember 2026). FDH (391) ja, ein Flügel mit verwandtem Milieu nimmt auch dessen Kerninteressen (Änderung an 168), in den Standard mit G6. FDI (392) ja, die Bilanz der Bindung misst die Wahl gegen die Startwahl, in den Standard mit G6. FDG (390) nein, bleibt hinter dem Schalter. FDJ, Gantz allein über dem Anker bleibt bekannte Lücke, im Gesamtlauf wird gezählt, wie oft die gemeinsame Liste mit Yesh Atid trotzdem zustande kommt. FDK, Russischsprachige nach dem Großlauf, Haredim jetzt zusammen mit Yachad und Otzma.

## 393 Liste klar unter der Hürde (Entscheidung Pascal, Nachtrag 2 zu Folgeauftrag zu v58, Ergänzung zu Antreten oder verzichten, Schalter KT_AN=liste_huerde, Wert S 0,8)

Abschnitt Antreten oder verzichten, Zeile Knesset. Anfügen „Was für eine Partei gilt, die allein klar unter der Hürde liegt, gilt genauso für die Mitglieder einer Liste, die klar unter der Hürde liegt (Chance zu scheitern ab 80 %, S, gemessen an der Liste). Eine Liste ist ein Ausweg gegen die Bedeutungslosigkeit, reicht nicht einmal sie, ist das erst recht ein Grund, es sein zu lassen. Geprüft wird nach jeder Runde des Ereignis Listen, für alte und neue Listen. Jedes Mitglied wägt dann ab wie eine Partei allein, in dieser Reihenfolge. Erstens verlässt es die Liste und nimmt in den übrigen Runden ein anderes Angebot an oder macht selbst eins (Vorbild Otzma 2019 auf der Liste mit Jüdischem Heim und Tkuma). Zweitens Verzicht gegen Zusage, wenn ein Partner aus dem Lager etwas bietet (Vorbild Yachad März 2019 für UTJ, Zehut September 2019). Drittens, wenn nichts davon geht, Auflösung (Vorbild Hatnua Februar 2019, Telem 2021). Fällt ein Mitglied weg, wird die Chance der übrigen neu gerechnet und für sie gilt dasselbe. Unter 80 % tritt die Liste an und riskiert das Scheitern (Vorbild Otzma September 2019, Neue Rechte April 2019 allein).“

Warum. Befund Yachad (Folgeauftrag zu v58, Punkt 1). Der Verzicht wurde nur für Parteien geprüft, die nach den Runden allein dastehen. Yachad saß auf der alten Liste mit Otzma (Chance zu scheitern 70 bis 87 %) und trat deshalb immer an, an der ersten Wahl ab 2019 scheiterte die Liste in G6 in 21 von 72 Läufen. Entscheidung Pascal im Nachtrag 2.

Code. kern/vt/block3.py LISTE_HUERDE nach jeder Runde in ereignis. Die Liste wird aufgelöst, alle Mitglieder stehen in den übrigen Runden frei, dieselbe Liste wird nicht noch einmal versucht. Ein Mitglied allein hat nie mehr Stimmen als die Liste, deshalb liegt nach dem Austritt jedes Mitglied allein klar unter der Hürde, nach der letzten Runde greift für sie der Verzicht gegen Zusage oder die Auflösung wie für jede Partei allein (kern/buendnis.py). HUERDE_LOG und huerde_liste_log nur zur Messung.

## 394 Verzicht als zweites Angebot neben der alten Liste (Vorschlag zu Frage FDL, Folgeauftrag zu v58, Punkt 1, Schalter KT_AN=verzicht_angebot, Werte S 0,5 und 0,8, nicht im Standard)

Abschnitt Antreten oder verzichten. Anfügen „Ein Mitglied einer alten Liste, die wahrscheinlich scheitert (Chance zu scheitern ab 50 %, S), und das allein klar unter der Hürde liegt (ab 80 %), wägt die alte Liste und den besten Verzicht gegen Zusage wie zwei Angebote ab. Ist der Verzicht mehr wert, verlässt es die Liste.“

Warum. Erster Vorschlag zu Yachad vor der Entscheidung 393. 393 deckt den Kern ab (Liste ab 80 %), dieser Vorschlag greift schon ab 50 % und nur bei alten Listen. Gemessen G6 mit 394 (s567, v778, 36 Läufe). Otzma ohne Sitz 2019a 11 statt 16, Liste Otzma mit Yachad unter der Hürde an der ersten Wahl ab 2019 0 statt 11, Haredim 13 / 12,5 / 13 / 13 / 13,5 (G6 12 bis 13,5), Likud 37 / 34 / 34 / 34 / 34,5, unter 12 0, Blau-Weiß 28, Absurdes ok.

Code. kern/vt/block3.py VERZICHT_ANGEBOT, VERZICHT_LOG.

## 395 Partei mit Rat ohne Zug durch den Bonus für das Amt (Vorschlag zu Frage FDM, Folgeauftrag zu v58, Punkt 1 c, Schalter KT_AN=rat_bonus, nicht im Standard)

Abschnitt Wahlentscheidung, Wahl des Regierungschefs. Anfügen „Wer eine Partei mit Rat wählt (oder mit einem Politiker mit eigenem Rabbiner), folgt dem Rat und wählt nicht strategisch. Die Partei mit Rat bekommt in jeder Gruppe, in der sie in Frage kommt, denselben Bonus wie der stärkste Bewerber dort.“

Warum. Haredim an der ersten Wahl ab 2019 in G6 12 bis 13 (Band 16 bis 18), auch in den Läufen ohne Yachad (Yachad aufgelöst 13, auf der Liste von Shas oder UTJ 13). Zerlegung (nutzen_cf.py auf G6, 6 Läufe). Traditionelle an der ersten Wahl ab 2019 Haredim 5,3 %, ohne Bonus für das Amt 13,0 %, Likud 59 und 45,6 %. 2015 Haredim bei den Traditionellen 10,4 %. Der Bonus ist seit 375 und 386 an der ersten Wahl ab 2019 etwa 2,4-mal so stark wie 2015 und zieht die Wähler von Shas zum Likud. Echt wuchsen Shas und UTJ 2019 (7 und 6 auf 8 und 8). Yachad zieht 15 % der Hauptströmung der Ultraorthodoxen über den Rabbiner (ohne Rabbiner 0 %).

Gemessen. G6 mit 393 und 395, eigene Eichung s568 (die Startwahl ändert sich), v783, 36 Läufe. Haredim 15,5 / 15 / 16 / 17 / 17 (G6 12 bis 13,5), alle im Band, nicht im Band 7 (G6 11). Traditionelle Likud 49, Haredim 15,1, Blau-Weiß 16,4. Likud 30,5 / 27,5 / 29 / 30 / 30 (G6 36,5 / 33 / 33,5 / 34 / 33), unter 12 in 3 Läufen, Blau-Weiß 26, zwei größte 59 / 57 / 53, rechter Block 2021 59 (NEIN), Otzma ohne Sitz 12, Absurdes ok, test_richtung grün. Die Haredim kommen in das Band, der Likud verliert dafür 3 bis 6 Sitze.

Code. kern/waehler.py RAT_BONUS in amt_matrix.

Gemessen zu 393 (Nachtrag 2 zu v58, b). G6 mit 393 = G7 (s569, Eichung aus s563, 393 wirkt nicht auf die Startwahl), v781/v782, 72 Läufe. Likud 36,5 / 33,5 / 33 / 34 / 34 und 35 / 33 / 33 / 33 / 33, unter 12 2, Blau-Weiß 31, zwei größte 65 / 56 / 52,5, Haredim 12 / 12 / 13 / 13 / 13 (G6 12 bis 13,5), rechter Block 58 / 55,5 / 56 / 58 / 58, Otzma ohne Sitz 2019a 16 und 15 (G6 16 und 17), Absurdes ok / ok. Aufgelöst nach 393 an der ersten Wahl ab 2019 vor allem Otzma mit Yachad (9 von 72), in 14 Läufen liegt diese Liste bei 70 bis 79 % und tritt an. Listen in der Knesset 9 / 9 / 10 / 9,5 / 10 (echt 11 / 9 / 8 / 13 / 10). Feste Tests 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,6 %).

Gemessen zu 394 mit 393 (G7 mit 394, s569, v784, 36 Läufe). Otzma ohne Sitz 2019a 12 (G7 16), die Liste Otzma mit Yachad scheitert an der ersten Wahl ab 2019 in keinem Lauf (G7 14 von 72), Likud 37 / 34 / 34 / 33,5 / 34, unter 12 1, Blau-Weiß 29, zwei größte 65,5 / 59,5 / 54, Haredim 13 / 12,5 / 13 / 13 / 13, Absurdes ok.

## 396 Wähler einer Partei mit Rat ohne Bonus für das Amt, je Wähler (Vorschlag zu Frage FDM, Variante zu 395 ohne Überschuss, Schalter KT_AN=rat_treu, nicht im Standard)

Abschnitt Wahlentscheidung, Wahl des Regierungschefs. Anfügen „Wer ohne den Bonus eine Partei mit Rat wählen würde (Shas, UTJ, Yachad mit Rabbiner), folgt dem Rat, für ihn gilt der Bonus nicht. Die Partei mit Rat bekommt keinen eigenen Bonus.“

Warum. 395 brachte die Haredim ins Band, gab der Partei mit Rat aber den Bonus auch für Wähler, die sie ohne Bonus nicht wählen würden (Traditionelle zu Haredim 15,1 % gegen 10,4 % im Jahr 2015), der Likud fiel auf 27,5 bis 30.

Gemessen. G7 mit 396, eigene Eichung s570 (die Startwahl ändert sich), v785, 36 Läufe. Traditionelle zu Haredim 2015 / 1. / 3. Wahl ab 2019 10,2 / 9,3 / 10,5 % (G7 an der 1. Wahl 4,8), Likud dort 51,5. Haredim an den Tagen 13 / 13 / 13 / 13,5 / 14, nach Reihenfolge der Wahlen 13,5 / 14 / 14,5 / 15 / 15,5 (G7 13 an allen). Likud 34 / 31 / 32 / 31,5 / 31,8, unter 12 1, Blau-Weiß 29, zwei größte 64 / 60 / 54,5, Otzma ohne Sitz 21, Absurdes ok, test_richtung grün (Meretz 3,57 %). Der Abfluss von Shas bei den Traditionellen ist weg, Likud und Blau-Weiß bleiben im Rahmen. Bis zum Band fehlen noch 2 bis 3 Sitze auf der Seite der Ultraorthodoxen (UTJ 6 statt 8, 17 % der Ultraorthodoxen wählen Yachad oder rechte Listen).

Code. kern/waehler.py RAT_TREU (amt_rat), kern/modell.py in _gleichgewicht je Stützstelle, amt_rat wird wie zusatz je Gruppe geteilt.

Entscheidungen Pascal zu Bericht v59 (19. Dezember 2026). 393 bleibt im Gesamtlauf. FDM 396 ja, gilt für alle Parteien mit Rat oder geistiger Führung, 395 nein, bleibt hinter dem Schalter. FDL, Idee ja, Fassung anders, 394 mit der Grenze 50 % für alte Listen nein (Schwelle als Sonderregel), statt dessen 397 (Verzicht gegen Zusage als normales Angebot in jeder Runde).

## 397 Verzicht gegen Zusage als normales Angebot in jeder Runde (Entscheidung Pascal, Folgeauftrag zu v59, Punkt 1, Ergänzung zu Antreten oder verzichten, Schalter KT_AN=verzicht_runde, Wert S 0,8, ersetzt 394)

Abschnitt Antreten oder verzichten, Zeile Knesset. Anfügen „Für jede Partei, die allein klar unter der Hürde liegt (Chance zu scheitern allein ab 80 %, S), ist der Verzicht gegen Zusage in jeder Runde des Ereignis Listen ein normales Angebot neben den Listenangeboten, auch wenn sie schon auf einer alten oder neuen Liste steht. Sie vergleicht ihn nach Wert mal Erfolgschance wie jedes andere Angebot, das Risiko einer Liste steckt in deren Erfolgschance, eine eigene Grenze für alte Listen gibt es nicht. Partner aus dem Lager können ihr dafür in jeder Runde ein Angebot machen (Ministeramt, sichere Plätze, Gesetz). Vorbilder Yachad März 2019 für UTJ, Zehut September 2019.“

Code. kern/vt/block3.py VERZICHT_RUNDE, verzicht_wert, _verzicht_runde am Anfang jeder Runde und nach der letzten. Wert des Verzichts wie in kern/buendnis.py (Ministeramt 20 mal Chance zu regieren, sichere Plätze 10, gegen 20 mal die eigene Chance an der Hürde), Erfolgschance die Chance, dass der Partner mit dem verdeckten Wert zusagt (sein Zuwachs an Wählern, wenn die Partei fehlt, gegen ihre Plätze und das Amt, wie in buendnis). Der Zuwachs kommt aus dem Wählermodell (kern/listenereignis.py ZUWACHS_FN, je Ereignis gemerkt). Ein Mitglied einer Liste vergleicht mit der Summe der Liste (darin steckt ihr Risiko an der Hürde), eine Partei allein nimmt ein Listenangebot nur an, wenn es mehr wert ist als der Verzicht. Wer eine Liste für den Verzicht verlässt, steht allein, nach der letzten Runde entscheidet der Verzicht beim Ereignis Listen (Zusage des Partners) wie bisher, sonst Auflösung oder Antreten. 394 bleibt hinter seinem Schalter (Entscheidung FDL nein).

## 398 Yesh Atid als Fortsetzung von Shinui (Folgeauftrag zu v59, Punkt 3, Nachtrag 1 zu v58 v2, Daten mit Quelle nach FDA, Schalter KT_AN=ya_shinui)

Kein neuer Doc-Text. Regel im Abschnitt Parteiidentifikation (1 minus 0,75 hoch Zahl der Knessetwahlen vor 2015), Yesh Atid zählt wie Otzma nach FDA mit seiner Vorgängerpartei. Shinui trat 1999 (6 Sitze), 2003 (15 Sitze) und 2006 (0,1 %, gescheitert) an, danach nicht mehr (IDI, Shinui; Wikipedia, Shinui). Mit Yesh Atid 2013 vier Wahlen, Deckel 0,68 statt 0,25. Startbindung an 2015 geeicht (s572).

Gemessen. G7 mit 396, 397 und 398, eigene Eichung s572, v788, 36 Läufe, gegen G7 mit 396 und 397 (v786). Startwahl ok (Block 60 bis 62, jede Liste auf einen Sitz in 36 von 36), test_richtung grün. Yesh Atid in den Umfragen vor der Gründung der Partei Gantz 10, kurz vor dem Ereignis Listen 9 Sitze (v786 11,5 und 11). Gantz erste Umfrage allein 11 (Anker 12 bis 15), Höchstwert allein im ersten halben Jahr 26 (v786 und G7 31, Anker 19 bis 24). Liste Gantz mit Yesh Atid an der Wahl 26 von 36 (72 %, G7 69 %), Sitze 30, ohne Yesh Atid 23. Blau-Weiß 30. Likud 34,5 / 32 / 32,5 / 32,5 / 33, unter 12 1. Zwei größte 64 / 53 / 51,5. Haredim 13 / 13 / 14 / 14 / 14. Absurdes ok. Hält den Zielrahmen, kommt in G8.

Code. kern/waehler.py WAHLEN_VOR_2015.

## 399 Partei mit eigenem Rabbiner bindet sich bei Listen wie eine Partei mit Rat (Vorschlag zu Frage FDN, Folgeauftrag zu v59, Punkt 2, Schalter KT_AN=rabbiner_liste, Ergänzung zu 212, nicht im Standard)

Abschnitt Religiöse Parteien, Partei mit Rat, Listen (212). Anfügen „Das gilt auch für eine Partei, deren Politiker einen eigenen Rabbiner hat. Sie geht eine Liste nur mit einer Partei mit Rat oder mit Rabbiner ein.“

Warum. Mit 396 und 397 wählt die Hauptströmung der Ultraorthodoxen zu 94 bis 96 % Shas und UTJ, außer wenn Yachad auf einer Liste mit Kulanu, dem Jüdischen Heim oder Otzma steht. Dann nimmt Yachad über seinen Rabbiner 15 % der Ultraorthodoxen auf diese Liste mit (yachad_probe.py, G7 mit 396 und 397). An der ersten Wahl ab 2019 stand Yachad so in G8 in 23 von 72 Läufen auf einer Liste ohne Rat. Echt lehnte Rabbi Mazuz im Februar 2019 die Liste mit Jüdischem Heim und Tkuma ab (Wikipedia Yachad), Yachad zog zurück und warb für UTJ.

Gemessen. G7 mit 396, 397 und 399 (s573, Eichung aus s570, die Startwahl bleibt gleich), v789, 36 Läufe. Yachad an der ersten Wahl ab 2019 auf einer Liste mit Shas oder UTJ 16, Auflösung 12, tritt an und scheitert 5, nie mit einer Partei ohne Rat. Haredim an den Tagen 14 / 14 / 15 / 14 / 15, nach Reihenfolge 14,5 / 14 / 15 / 15 / 15, Stimmen der Haredim 2019a 11,7 % (G7 10,4 %, G8 10,8 bis 11,0 %). Likud 35 / 31 / 31 / 31 / 31, unter 12 1, Blau-Weiß 26, zwei größte 63 / 60 / 57, Otzma ohne Sitz 16, Absurdes ok.

Code. kern/vt/block3.py RABBINER_LISTE in rat_konflikt.

Gemessen zu G8 (Folgeauftrag zu v59, Punkt 4). G7 mit 396, 397 und 398, eigene Eichung s572, v788/v790, 72 Läufe. Likud 34,5 / 32 / 32,5 / 32,5 / 33 und 33,5 / 31,8 / 31,5 / 33 / 31, unter 12 3, Blau-Weiß 27 (Liste mit Yesh Atid), zwei größte 61 / 55 / 53, Haredim an den Tagen 13 / 12 bis 13 / 13 / 13 / 13,5 bis 14, nach Reihenfolge 14 / 14 / 14 / 15 / 14, Traditionelle Likud 54,5, Blau-Weiß 18,4, Haredim 6,8, Otzma ohne Sitz 2019a 17 und 18, Gantz erste Umfrage allein 11, Höchstwert 27,5, Liste Gantz mit Yesh Atid 52 von 70, frühe Wahl bei Block ab 61 14 von 64, Startwahl ok, Absurdes ok / ok. Feste Tests 12 von 12 grün (test_spiel_2015 15 von 20, Meretz 3,6 %). Hält Blau-Weiß (ab 30) und Haredim (16 bis 18) nicht, nichts in den Standard. Zum Vergleich G7 mit 396 und 397 ohne 398 (v786/v787) Blau-Weiß 28, Haredim nach Reihenfolge 14, Otzma ohne Sitz 21 und 15.

## Entscheidungen Pascal zu Bericht v60 (20. Dezember 2026)

- FDN (399) ja. Eine Partei mit eigenem Rabbiner bindet sich bei Listen wie eine Partei mit Rat, in G9 und mit ihm in den Standard.
- Die Haredim werden künftig an den Stimmen gemessen (2019a etwa 11,8 %, 2019b und 2020 nach Quelle), nicht an den Sitzen. Die Sitze hängen an den verfallenen Stimmen.
- FDO ja, Blau-Weiß in G9 zerlegen, zuerst die Läufe ohne gemeinsame Liste.
- Zehut gilt als Abspaltung vom Likud für den Flügel Nationalliberale (Anwendung der vorhandenen Regel, siehe 400).

## 400 Zehut als Abspaltung vom Likud für den Flügel Nationalliberale (Entscheidung Pascal, Folgeauftrag zu v60, Punkt 2, Ergänzung zu 223, Schalter KT_AN=zehut_abspaltung, nur mit KT_AN=zehut_fluegel)

Abschnitt Parteien zum Start, Zehut, und Abschnitt Parteiidentifikation neuer Parteien. Anfügen „Zehut gilt zum Start als Abspaltung vom Likud für den Flügel Nationalliberale. In den Gruppen dieses Flügels wandert nach der Startwahl die Hälfte der Bindung an den Likud zu Zehut, der Likud behält die andere Hälfte (Regel Abspaltung). 2015 tritt Zehut nicht an, der Flügel wählt Likud, ab der Startwahl hängt er halb an Zehut. In allen übrigen Gruppen hat Zehut die Bindung 0.“

Warum. Der Flügel (223) wird an 2015 geeicht, Zehut trat 2015 nicht an, die volle Bindung ging an Likud und Jüdisches Heim. Echt hingen diese Wähler an Feiglin, nicht am Likud. Feiglin führte im Likud seine Gruppe Manhigut Yehudit, holte 2012 bei der Wahl um den Vorsitz 23 %, trat Anfang Januar 2015 nach der Vorwahl (Platz 36) aus und gründete Zehut (Wikipedia Moshe Feiglin, Manhigut Yehudit, Zehut, Jewish Journal 6. Januar 2015). Zehut holte im April 2019 2,73 % und scheiterte, Umfragen im März 2019 sahen bis zu 7 Sitze (Times of Israel). Code kern/spiel.py (_zehut, ZEHUT_ABSP_LOG).

Nachtrag zu 400, test_richtung und Eichung. Mit 223 und 400 geeicht (s574) wurde test_richtung rot, bei den kompromisslosen Nationalreligiösen Likud 11,2 vor Otzma 8,8 (erlaubt Likud höchstens 10 und hinter Otzma). Ursache war nicht Zehut, der Test läuft vor der Gründung. Die Eichung der Startbindung (uebergabe/diag/eich_bindung.py) nahm den letzten Flügel als Gegenflügel (173, ohne Hauptpartei). 223 hängt die Nationalliberalen hinten an, dadurch galten sie als Gegenflügel, und die Moderaten der Nationalreligiösen bekamen den Likud als Hauptpartei auf der Obergrenze (Bindung 1,0 statt 0,03, Wahl Likud 83 statt 35 %). Berichtigung wie beim Flügel Mitte (376), die Nationalliberalen sind kein Gegenflügel, der Gegenflügel bleibt der Flügel davor. Ohne 223 ändert sich nichts. Danach test_richtung grün (Nationalreligiöse kompromisslos Tkuma 34,0, Jüdisches Heim 42,1, Otzma 9,3, Likud 6,4), Eichung s578. Der Vorschlag FDQ (Lage des Flügels bei den Nationalreligiösen in der Religion 30 bis 50, Schalter KT_AN=zehut_fl_nr) ist damit nicht nötig, er allein machte den Test nicht grün (Likud 13,3), und bleibt aus.

## 401 Vorschlag zu Frage FDP, Bonus für das Amt mal Vorsprung im eigenen Lager (Folgeauftrag zu v60, Punkt 1 b, Schalter KT_AN=amt_vorsprung, nicht im Standard, Hochzahl wie 176)

Abschnitt Wahl des Regierungschefs, zu 370. Anfügen „Der Führende eines Lagers bekommt den Bonus mal seinem Vorsprung vor der zweitstärksten Liste desselben Lagers, (k1 hoch 3 minus k2 hoch 3) durch (k1 hoch 3 plus k2 hoch 3), k sind die Sitze nach dem Schnitt der letzten drei Umfragen. Bei Gleichstand ist offen, wer das Lager führt, der Bonus ist 0 und wächst mit dem Vorsprung.“

Warum. Mit 370 bekommt der Führende eines Lagers den ganzen Bonus, die übrigen Listen des Lagers nichts. Überholt eine Liste die bisher führende ihres Lagers, springt der Bonus von der einen zur anderen. Im Doc steht dagegen „Tauschen zwei Bewerber den Platz, springt nichts“. Gemessen (uebergabe/diag/gy_woche60.py, Lauf 12 auf G8), Gantz überholt in der Woche zum 26. August 2019 die Arbeitspartei und springt von 7,2 auf 24,1 %, ohne den Bonus 12,6 und 14,3 %. Yesh Atid fällt dabei von 2,5 auf 1,8 %. In 11 der 18 Läufe ohne Liste Gantz mit Yesh Atid lag Gantz beim Ereignis Listen allein schon vor dem Likud und hatte keinen Grund für die Liste. Echt lag Gantz vor der Liste bei 18 bis 24 Sitzen, Yesh Atid bei 9 bis 14, der Likud vorn (Wikipedia, Umfragen zur Wahl April 2019). Code kern/waehler.py (AMT_VORSPRUNG in amt_setzen).

## 402 Aufgelöste Parteien und Parteien mit Verzicht stehen nicht zur Wahl (Berichtigung nach dem Doc, Folgeauftrag zu v60, Punkt 3, Schalter KT_AN=aus_ueberall, in G9)

Kein neuer Doc-Text. Das Doc sagt (Parteiidentifikation neuer Parteien) „Löst sich eine Partei auf, fällt ihre Bindung weg. Ihre Wähler suchen über Position, Kandidat und Vorauswahl eine neue Partei“, und wer verzichtet, tritt bei dieser Wahl nicht an. Im Code bekam die Partei nur einen Abzug im Ausgangswert (AUS, −50), und der wirkt nur in ihren Zielmilieus. Anderswo, und über die Themenwähler im Wahlkampf (CL, 221) überall, wählten sie weiter. Gemessen auf G8 (v788/v790), alle 65 Auflösungen von Zehut vor einer Wahl, Zehut an der Wahl danach im Mittel 0,77 %, Hatnua nach dem Verzicht 0,19 %, Kulanu 0,46 %. Diese Stimmen verfielen. Probe Lauf 0 auf G8, Zehut löst sich am 16. September 2019 auf und holt am 4. November 0,75 %, mit 402 nach einer Woche 0,03 %. Berichtigung, eine aufgelöste Partei (dauerhaft) und eine Partei mit Verzicht (bis nach dieser Wahl) bekommt den Abzug in jedem Milieu und keine Themenwähler, auch in der Rechnung, was der Verzicht dem Partner bringt. Die Startwahl ist nicht berührt. Code kern/waehler.py (AUS_UEBERALL, AUS_PARTEIEN in setze), kern/buendnis.py (_ruhen, verzicht_oder_aufloesung, nach_wahl), kern/themen.py (partei_thema), kern/listenereignis.py, kern/reset.py.

Gemessen zu 401 (FDP), beide Fassungen auf G9 (36 Läufe). Erste Fassung (amt_vorsprung, Bonus mal Vorsprung immer, eigene Eichung s579, v794). Likud 30 / 30,5 / 26 / 32 / 30, unter 12 6, Blau-Weiß 23, zwei größte 52,5 / 49,5 / 50, Gantz erste Umfrage 12, Höchstwert allein 18,5 (über 24 in 5 von 36), Absurdes ok. Sie schwächt auch Likud und Blau-Weiß fern vom Wechsel der Führung, deshalb nein. Zweite Fassung (amt_vorsprung2, der Bonus wächst von 0 bei Gleichstand bis voll, sobald der Führende ein Viertel mehr Sitze hat als die zweite Liste seines Lagers, Wert S, Startwahl nicht berührt, Eichung s578, v796). Likud 33,5 / 33,5 / 31 / 33 / 32, unter 12 4, Blau-Weiß 26, zwei größte 58 / 58 / 53, Gantz erste Umfrage 12, Höchstwert allein 21 (über 24 in 13 von 35), Gantz allein vor dem Likud in 6 der 11 Läufe ohne Liste (G9 17 von 20), Haredim 11,7 / 11,7 / 11,3 %, Absurdes ok. Code kern/waehler.py (AMT_VORSPRUNG2).

Gemessen zu FDR (Flügel Nationalliberale ohne Hauptpartei, Schalter KT_AN=nl_ohne_haupt in uebergabe/diag/eich_bindung.py, Eichung s580, test_richtung grün). Probe nach der Startwahl (Lauf 0), Zehut 0,58 % statt 0,77, der Flügel wählt in der Peripherie zu 67 %, bei den Traditionellen zu 60 % Yisrael Beiteinu. Kein Gewinn, Läufe nach 8 von 36 abgebrochen, bleibt aus. Zerlegung des Flügels nach der Startwahl auf G9 (uebergabe/diag/zehut_teile60.py, Lauf 0), Yisrael Beiteinu führt in Peripherie, bei Traditionellen und Russischsprachigen auch ohne Kandidaten, ohne Bindung (49 bis 59 % in Peripherie und bei Traditionellen), ohne Bonus für das Amt, ohne Kerninteressen, ohne Verhältnis der Milieus und mit allen drei Milieus als Zielmilieus von Zehut. Die Ursache ist offen (Problemliste 186).

Gemessen zu G9 (G8 mit 399, 400 mit Berichtigung der Eichung, 402, s578, v792/v793, 72 Läufe). Likud 34 / 31 / 31 / 34 / 31,5 und 33 / 30 / 30 / 31 / 29,7, unter 12 1, Blau-Weiß 26, zwei größte 61 / 55 / 52, Haredim (Stimmen) an der 1. bis 5. Wahl ab 2019 11,6 / 11,6 / 11,6 / 11,3 / 11,0 % (echt 11,8 / 13,5 / 13,7 / 12,8 / 14,1), Sitze 14, Traditionelle Likud 53,8, Blau-Weiß 17,8, Säkulares Zentrum Likud 11,2, Otzma ohne Sitz 2019a 15 und 14, Gantz erste Umfrage 11, Höchstwert allein 27, Liste Gantz mit Yesh Atid 48 von 68, Zehut an der ersten Wahl ab 2019 Auflösung 57, Verzicht 5, angetreten 10, Startwahl ok, Absurdes 1 von 72 (Netanyahu verlässt den Likud, Lauf 29 der ersten Hälfte, Oktober 2024), Regierung ohne Likud 5 von 72. Feste Tests 12 von 12 grün (test_spiel_2015 16 von 20, Meretz 3,52 %). Hält Blau-Weiß (ab 30) und die Haredim an der 2. und 3. Wahl nicht, nichts in den Standard.

## Entscheidungen Pascal zu Bericht v61 (20. Dezember 2026)

- 402 ja, Berichtigung nach Doc, in G10 und mit ihm in den Standard.
- 400 mit der Berichtigung der Eichung bleibt in G10.
- FDP (401) zweite Fassung ja. Der Bonus für das Amt wächst mit dem Vorsprung im Lager, von 0 bei Gleichstand bis voll bei einem Viertel mehr Sitzen als die zweite Liste des Lagers (S). Erste Fassung nein.
- FDQ und FDR nein, bleiben aus.
- FDS, eine Runde vor dem Großlauf für Yesh Atid und den Flügel Nationalliberale. Die Haredim an der 2. und 3. Wahl nach dem Großlauf.

401 Doc-Text (zweite Fassung, ersetzt den Vorschlag oben). Abschnitt Wahl des Regierungschefs, zu 370. Anfügen „Der Führende eines Lagers bekommt den Bonus erst voll, wenn er ein Viertel mehr Sitze hat als die zweitstärkste Liste seines Lagers (Schnitt der letzten drei Umfragen). Darunter wächst er gleichmäßig von 0 bei Gleichstand bis zum vollen Bonus (S). So springt nichts, wenn zwei Listen im Lager den Platz tauschen.“ Code kern/waehler.py (AMT_VORSPRUNG2, Schalter KT_AN=amt_vorsprung2).

## 403 Startbindung des Flügels Nationalliberale (Berichtigung nach 223 und Entscheidung Pascal zu v60, Folgeauftrag zu v61, Punkt 2, Schalter KT_AN=nl_likud in uebergabe/diag/eich_bindung.py, Entscheidung Pascal im Nachtrag 1, ja)

Kein neuer Doc-Text, 223 sagt „die Bindung bekommt nach 173 den kleinsten Wert der vorhandenen Flügel“, und nach der Entscheidung zu v60 wählt der Flügel 2015 Likud. Die Eichung der Startbindung verteilte die Bindung stattdessen nach der Nähe auf die Parteien von 2015, und die nächste Partei wurde Hauptpartei der Zelle, in der Säkularen Peripherie und bei den Russischsprachigen Yisrael Beiteinu mit 1,0. 400 gab Zehut die Hälfte der Bindung an den Likud, die Bindung des Flügels hing aber an Yisrael Beiteinu. Berichtigung, im Flügel ist der Likud Hauptpartei auf der Obergrenze, jede andere Partei bekommt den kleinsten Wert der übrigen Flügel. Gemessen (uebergabe/diag/nl62.py, Lauf 0, nach der Startwahl), Bindung von Yisrael Beiteinu im Flügel Peripherie 100 auf 0, Russischsprachige 100 auf 0 bis 1, Zehut und Likud je 50. Zehut nach der Startwahl 0,90 % (vorher 0,77). test_richtung grün (Nationalreligiöse kompromisslos Tkuma 34,9, Jüdisches Heim 43,2, Otzma 9,3, Likud 4,2). Entscheidung Pascal, dass die Pragmatischen im Flügel Likud wählen, ist realistisch, der Flügel ist dann zu klein (Nachtrag 1, siehe 404).

Gemessen zu G10 (G9 mit 401 zweite Fassung und 403, s582, v797/v800, 72 Läufe). Likud 33 / 31 / 29,5 / 31,5 / 31 und 31,5 / 31 / 30 / 31 / 31, unter 12 4, Blau-Weiß 30, zwei größte 56,5 / 55 / 51,5, Haredim (Stimmen) an der 1. bis 3. Wahl ab 2019 11,6 / 11,7 / 11,6 %, Traditionelle Likud 53,7, Blau-Weiß 16,9, Säkulares Zentrum Likud 13,0, Otzma ohne Sitz 2019a 11 und 16, Gantz erste Umfrage 11, Höchstwert allein 24,5, Liste Gantz mit Yesh Atid 42 von 68, Yesh Atid in den Umfragen 2016 bis 2018 je Halbjahr 15,4 / 17,4 / 18,3 / 18,6 / 18,7 / 17,7 Sitze (G9 10 bis 11), Zionistische Union 14,1 bis 10,6, Zehut an der ersten Wahl ab 2019 Auflösung 54, angetreten 16, Startwahl ok, Absurdes ok / ok, Regierung ohne Likud 7 von 72.

## Standard G10, Stand für den Großlauf (Folgeauftrag zu Bericht v61 v2, Punkt 3 b, 20. Dezember 2026)

G10 hält den Zielrahmen (Likud 33 / 31 / 29,5 / 31,5 / 31 und 31,5 / 31 / 30 / 31 / 31, Blau-Weiß 30, Haredim an der ersten Wahl ab 2019 11,6 % bei echt 11,8, 12 von 12 feste Tests grün, Absurdes ok). Damit gilt im Standard, mit den Doc-Texten der jeweiligen Einträge: 375 mit 364 und 386, 353, 378, 381, 382, 384, 385 mit dem Neuheitsbonus 2,0, 387, 388, 391, 392, 393, 396, 397, 398, 399, 400 mit 223 und der Berichtigung der Eichung (Nachtrag zu 400), 401 zweite Fassung, 402, 403, dazu der Maßstab der Achsen Sicherheit 2,67. Code kern/__init__.py (STANDARD_AN, STANDARD_WERTE, einzeln abschaltbar mit KT_OHNE, ganz mit KT_STANDARD=alt), Eichung daten/vg_fluegel_gegen.json und daten/eich_wahltag_gegen.json aus s582. Prüfung, Gesamtlauf der festen Tests auf einer sauberen Kopie ohne Schalter 12 von 12 grün (test_spiel_2015 17 von 20, Meretz 3,56 %), ein Verlauf (Lauf 0) gleich dem Lauf aus G10.

## 404 Größe des Flügels Nationalliberale nach der Rechnung (Nachtrag 1 zu Folgeauftrag zu v61, Vorschlag, Frage FDU, Schalter KT_ZEHUT_FL_GROESSE, nicht im Standard)

Rechnung. Größe = (Rate von Zehut aus 223 minus Zehut aus den übrigen Flügeln im Spiel) geteilt durch den Teil des Flügels, der im Spiel Zehut wählt. Raten aus den amtlichen Ergebnissen April 2019 (uebergabe/diag/echt/zehut_orte.py, 744 Orte), übrige Juden 2,42 %, Wähler nationalreligiöser Listen 9,98 % (Haredim 0,69 %, Wähler von Yisrael Beiteinu 7,76 %, nicht verwendet). Gemessen mit uebergabe/diag/zehut_rate62.py in der Woche vor dem Ereignis Listen der ersten Wahl ab 2019 (das Thema wirkt schon, Zehut ist noch nicht aufgelöst), Mitte der Läufe 0, 3, 5, 7 (Durchgang 1) und 0, 5, 7 (Durchgang 2, in Lauf 3 ist Zehut vorher weg). Der Flügel wächst im Spiel bis 2019 von selbst (Peripherie von 2 auf etwa 8 %), deshalb wird die nötige Größe 2019 mit diesem Wachstum auf den Start zurückgerechnet.

| Milieu | Rate | übrige Flügel | Teil des Flügels für Zehut | nötige Größe 2019 | Größe 2019 im Spiel / am Start | neue Startgröße |
| --- | --- | --- | --- | --- | --- | --- |
| Durchgang 1 (G10, s582) | | | | | | |
| Säkulare Peripherie | 2,42 | 0,05 | 0,25 | 9,3 % | 7,9 / 2 % | 2,3 % |
| Traditionelle | 2,42 | 0,05 | 0,064 | 37 % | 7,3 / 2 % | 10,2 % |
| Russischsprachige | 2,42 | 0,05 | 0,23 | 10,3 % | 6,2 / 2 % | 3,3 % |
| Nationalreligiöse | 9,98 | 0,19 | 0,43 | 22,8 % | 7,7 / 6 % | 17,8 % |
| Durchgang 2 (s583) | | | | | | |
| Säkulare Peripherie | 2,42 | 0,07 | 0,32 | 7,3 % | 8,3 / 2,3 % | 2,0 % |
| Traditionelle | 2,42 | 0,05 | 0,135 | 17,6 % | 14,9 / 10,2 % | 12,0 % |
| Russischsprachige | 2,42 | 0,07 | 0,27 | 8,8 % | 7,4 / 3,3 % | 3,9 % |
| Nationalreligiöse | 9,98 | 0,16 | 0,49 | 19,9 % | 16,9 / 17,8 % | 21,0 % |

Säkulares Zentrum bleibt bei 2 %, dort wählt der Flügel im Spiel fast nie Zehut (Teil 0,2 bis 2 %), die Rechnung hat keine Lösung. Durchgang 1 (s583), test_richtung grün, Zehut beim Ereignis Listen 1,6 bis 2,5 % im Land. Durchgang 2 (s584), test_richtung rot, Nationalreligiöse prinzipientreu Likud 32,9 vor Tkuma 28,0 (verlangt Tkuma mindestens Likud minus 2), weil die größere Gruppe des Flügels 2015 nach 403 Likud wählt. Feste Prüfung nicht gelockert. Anteilige Abgabe der übrigen Flügel wie in 223 (Durchgang 1), Traditionelle Tauben 0,077 auf 0,065 (Quelle 0,08), Kahanisten 0,107 auf 0,085 (Startwert 0,12 an Otzma geeicht), Russischsprachige säkular-liberale Mitte 0,196 auf 0,193 (Quelle 0,20), Mitte und Falken unverändert. Code kern/waehler.py (KT_ZEHUT_FL_GROESSE).

Gemessen zu 404 (je 36 Läufe, mit 403, eigene Eichung). Durchgang 1 (s583, v802), test_richtung grün. Likud 34 / 33 / 32 / 32 / 32, unter 12 6, Blau-Weiß 25 (G10 30), Traditionelle Blau-Weiß 8,6 (G10 16,9), Zehut an der ersten Wahl ab 2019 angetreten in 20 von 36 (Auflösung 16), Stimmen Mitte 4,4 % wo angetreten, Sitz in 9, Absurdes ok. Durchgang 2 (s584, v801), test_richtung rot. Likud 33,5 / 32 / 28,5 / 30,5 / 29, Blau-Weiß 29, Zehut angetreten in 27 (Auflösung 9), Stimmen Mitte 3,9 %, Sitz in 19, Otzma ohne Sitz 19 und 19. Beide verschlechtern Blau-Weiß, Zehut wird stärker als echt (2,73 %, gescheitert). 404 bleibt aus, Frage FDU.

Gemessen zu Frage FDT (Bonus für das Amt zwischen den Wahlen 0 nach dem alten Doc-Text, Eintrag 33 offen, KT_AMT_ZWISCHEN=0 auf G10, v798, 36 Läufe). Likud in den Umfragen 2016 bis 2018 je Halbjahr 24,8 bis 26,7 Sitze (G10 28,2 bis 30,6, echt im Mittel 25,7), an den Wahlen 33,5 / 29 / 30,5 / 31 / 31, Blau-Weiß 31, zwei größte 61,5 / 58,5 / 57, Yesh Atid 2016 bis 2018 14,6 bis 15,8, Gantz erste Umfrage 13, Höchstwert allein 29, Regierung ohne Likud 7 von 36, Absurdes ok.

Gemessen, Neuheitsbonus in allen Milieus (EI, KT_AN=neuheit_breit auf G10, v799, 36 Läufe). Gantz erste Umfrage 33, Höchstwert allein 50, Likud 23,9 / 18,2 / 24,1 / 28 / 28,9, Regierung ohne Likud 12 von 36. Bestätigt EI aus.

## Entscheidungen Pascal zu Bericht v62 (Folgeauftrag Opus zu Bericht v62 v2, 20. Dezember 2026)

| Frage | Entscheidung |
| --- | --- |
| Stand für den Großlauf | ja, G10 bleibt Standard |
| FDT | Bonus für das Amt zwischen den Wahlen 0 nach dem Doc, erst in der Runde nach dem Großlauf, zusammen mit 170 und 196 |
| FDU | Flügel Nationalliberale bleibt wie im Standard (223, 400, 403), 404 bleibt aus. Zehut nicht über die Regel zum Antreten (393 bleibt), sondern prüfen, ob das Thema der Partei (Cannabis) bis zum Ereignis Listen wirken kann |

## 405 Auswertung mit Zielrahmen je Wert und je Lauf (Folgeauftrag zu v62 v2, Punkt 1, nur Auswertung, keine Regel)

tests/verlauf/zielrahmen.py, am Ende von tests/verlauf/auswertung.py aufgerufen, einzeln mit python tests/verlauf/zielrahmen.py ORDNER. Gibt die Werte der Zieltabelle der Berichte aus (Likud an den Tagen und nach Reihenfolge, unter 12, zwei größte, Blau-Weiß, Haredim als Stimmen, Traditionelle, Gantz, Yesh Atid je Halbjahr, Zehut, Otzma, Absurdes, Startwahl, Regierung ohne Likud, Liste Gantz mit Yesh Atid), je Wert den Anteil der Läufe außerhalb des Rahmens und je Lauf eine Zeile mit der Zahl der Werte außerhalb. Die Rechnung folgt den Werkzeugen, mit denen die Zieltabelle bisher gemessen wurde. Probe auf den 72 Läufen von G10 (v797, v800), alle Werte gleich Bericht v62 (Likud je Satz 33 / 31 / 29,5 / 31,5 / 31 und 31,5 / 31 / 30 / 31 / 31, unter 12 4, zwei größte 56,5 / 55 / 51,5, Blau-Weiß 30, Haredim 11,64 / 11,72 / 11,61, Traditionelle 53,7 / 16,9, Gantz 11 / 24,5, Zehut Auflösung 54, Sitz 6, scheitert 10, Otzma 11 und 16, Regierung ohne Likud 7, Liste Gantz mit Yesh Atid 42 von 68).

Berichtigung der Messung Otzma ohne Sitz. Das Feld verzicht am Stichtag 2019a ist leer, wenn der Stichtag nach der Wahl liegt (lauf.py nimmt es nach nach_wahl, das den Verzicht zurücksetzt). Ein Verzicht gegen Zusage zählt nach auswertung.py wie eine gemeinsame Liste, wurde so aber als ohne Sitz gezählt. Neue Zeile daneben mit dem Verzicht aus schicksal (nach der Wahl davor bis zum Stichtag). G10 alt 27, berichtigt 18 von 72. Großlauf 3 128, berichtigt 83 von 300. Die alte Zeile bleibt zum Vergleich.

## Großlauf 3 ausgewertet (Folgeauftrag zu v62 v2, Punkt 2, Bericht v63)

300 Läufe auf fable 3ca92ba, Pascals Rechner (Windows, Python 3.14.6). Die Läufe 0 bis 35 und 100 bis 135 sind nicht gleich G10 (gleich 1 von 36 und 2 von 36). Gleicher Stand, ein Lauf hier mit Python 3.14.6 (Linux) ist gleich G10, also liegt der Unterschied am Rechner, nicht am Stand. Die Läufe gehen an zufälligen Tagen auseinander (erste Umfrage April 2015 bis Ende 2026). Statistisch gleich (Teil 72 gegen G10 in der Zieltabelle von Bericht v63). Ausreißer aus dem Großlauf lassen sich hier deshalb nicht nachrechnen. Ergebnisse, Zuordnung zu den Ursachen und Wege in Bericht v63.

Befunde Großlauf 3 ohne neue Regel (Bericht v63, 2b und 2c). Eichung der Startbindung (eich_bindung.py, s582 im Standard), drei Startwerte liegen außerhalb ihrer Grenzen (Yesh Atid Zentrum 0,25 bei 0,35 bis 0,68, Meretz Zentrum 0,73 bei 0,90 bis 0,95, Yachad Traditionelle 0,13 bei 0), die Rechnung setzt sie vor dem Start auf die Grenze, gibt den Startfehler aber vor dem Setzen aus und hört nach 6 Schritten auf, Fehler 0,30 auf 0,72 (U3, Problemliste 213). Gesperrte Politiker werden Chef (11 Fälle in 9 Läufen ohne Begnadigung, Herausforderung, Flügelanführer mit Abspaltung, Gründung, Shas), gegen Doc Skandale, Sperre (Problemliste 207). Probe 386 (sperre_probe63.py, Lauf 27 hier), liberal_gegen ist für Gantz gegen den ermittelten Netanyahu wahr, die Regierungsbildung zieht nach 178 erst ab der Ankündigung ab, Gantz geht in die Regierung (Problemliste 209, Frage FDW). Probe Yachad (yachad_probe63.py, Lauf 1 hier, 16.09.2019), Eigenständigkeit 23 gegen Kosten 15, tritt klar unter der Hürde allein an (Problemliste 210).

Nachlauf der 300 Startwerte von Großlauf 3 hier (3ca92ba, Linux, /tmp/erg_l300, Werkzeug lokal300.py). Im Mittel gleich Großlauf 3 (Likud 32 / 30 / 30 / 31 / 31, unter 12 22, zwei größte 59 / 55 / 51, Blau-Weiß 30, Haredim 11,52 / 11,70 / 11,57, Gantz 10 / 26, Otzma berichtigt 78). Absurdes 1 Lauf (271). Dort und in 265 nimmt die Knesset den gemeinsamen Staat mit gleicher Staatsbürgerschaft an (Lauf 271, Chronik, eingebracht 29.01.2024 von Sa'ar, Jüdischem Heim, Yisrael Beiteinu, angenommen 26.02.2024 mit 74 zu 0, Likud, Shas, Otzma+Tkuma brechen ihr Kerninteresse), Ende 2024 werden 2,7 Mio. Palästinenser Bürger, arabische Listen 27 bis 38 Sitze. Ursache im Code noch offen (Problemliste 216, Bericht v63 v2).

## Entscheidungen Pascal zu Bericht v63 (Folgeauftrag Opus zu Bericht v63 v1, 21. Dezember 2026)

| Frage | Entscheidung |
| --- | --- |
| FDV | nein zur neuen Regel. Die Zielmilieus kommen nach dem Doc aus dem Chef (ziele_aus_chef), stattdessen die Position von Gantz gegen Quellen prüfen (Folgeauftrag Punkt 3) |
| FDW | Abzug in der Regierungsbildung (178, 60) für liberale Chefs (364) gegen den amtierenden Ministerpräsidenten schon ab der Ermittlung, wie die Sperre aus 386. Ändert die Entscheidung zu 386 (der Abzug blieb bei der Ankündigung). Keine feste Sperre, der Abzug bleibt brechbar |
| FDT | Bonus für das Amt zwischen den Wahlen 0 nach dem Doc |
| ohne Sitz an Stichtagen ohne Wahl | nur an Jahren mit Wahl zählen |
| Liste nach dem Strich | entscheidet Pascal nach G11 |

## 406 Gesperrte werden auf keinem Weg Chef (Berichtigung nach Doc Sperre und 330, Folgeauftrag zu v63, Punkt 1 a, Messschalter KT_AUS=sperre_chef_alle)

Kein neuer Doc-Text. Doc Skandale, Sperre, „darf nicht ... Chef der Partei und damit Spitzenkandidat“, 330 „also auch keine gründen und keine Abspaltung als Chef anführen“. Der Code prüfte die Sperre bei Nachfolge, Herausforderung, Rat, Gründung einer Personenpartei und Streit um die Richtung, aber nicht beim Anführer eines Flügels (fluegel_anfuehrer und _spaltung, Weg von Netanyahu in Lauf 81 von Großlauf 3), beim Gründer einer Protestpartei, bei der Fusion (der Chef der kleineren Partei konnte gewählt werden) und wenn ein Loyalist die Spitze anbietet.

Code. kern/politiker.py SPERRE_CHEF_ALLE in fluegel_anfuehrer, _spaltung, Gründung der Protestpartei, spitze_anbieten, kern/buendnis.py bei der Fusion. Messung tests/verlauf/lauf.py chef_gesperrt (jeder aktive Chef mit laufender Sperre, je Person und Partei einmal), neuer Prüfpunkt Absurdes „gesperrter Politiker als Chef“ in auswertung.py. Begnadigte zählen nicht (die Begnadigung hebt die Sperre auf). Großlauf 3 hat das Feld noch nicht. Im Nachlauf der 300 Startwerte hier gab es zwei Chefs nach einem Urteil, beide am selben Tag begnadigt (Lauf 64 Bennett, Lauf 106 Katz), keinen Fall mit Sperre.

Dazu neue Prüfpunkte Absurdes (Folgeauftrag zu v63, Punkt 1 b und d), gemeinsamer Staat angenommen (Feld gemeinsamer_staat in lauf.py), arabische Listen zusammen über 20 Sitze, Knessetwahl ohne Liste mit dem Likud (Großlauf 3 Lauf 220).

## 407 Gemeinsamer Staat, Richtung des Kerninteresses (Berichtigung nach Doc Kerninteressen, Folgeauftrag zu v63, Punkt 1 b, Messschalter KT_AUS=einstaat_richtung)

Kein neuer Doc-Text. Doc Kerninteressen, gemeinsamer Staat ja −100, nein +20, 296 macht ihn zum Kerninteresse (dagegen) der Nationalreligiösen, Traditionellen, Säkularen Peripherie und Russischsprachigen. 296 setzte die Richtung in Doc-Vorzeichen (−1, dagegen). Beim Gesetz steht „ja“ auf dem kleineren Index (Optionen ja, nein, Start nein), wie bei den sechs Gesetzen, deren Vorzeichen beim Laden umgedreht werden (Wehrdienst, Zivilehe, Verkehr am Schabbat, Aufsicht über die Medien, Nationalstaatsgesetz, Zivildienst). Der gemeinsame Staat stand nicht in dieser Liste, der Code las −1 als Richtung zu „ja“. Die rechten Milieus wollten damit das Gesetz, Parteien schwenkten auf ihre Haltung um (angezeigt als „dagegen“) und brachten es ein.

Spur (Lauf 271 hier, staat_probe64.py). 26.02.2024 eingebracht von der Liste Sa'ar, Jüdisches Heim, Yisrael Beiteinu mit Richtung −1 (Option ja), ohne Druck. Haltung Yisrael Beiteinu −1, Likud, Shas, Jüdisches Heim, UTJ 0, also kein Nein. Angenommen 74 zu 0, Ende 2024 werden 2,7 Mio. Palästinenser Bürger, arabische Listen 33 bis 38 Sitze.

Code. kern/vt/abgeleitet.py, der gemeinsame Staat kommt in KI_UMGEDREHT. Gegenprobe Lauf 271 bis Ende 2025, die Parteien schwenken weiter auf „dagegen“, niemand bringt das Gesetz ein, kein gemeinsamer Staat.

## 408 Abzug in der Regierungsbildung für liberale Chefs schon ab der Ermittlung (FDW, Entscheidung Pascal zu v63, Schalter KT_AN=abzug_ermittlung)

Zu 364 und 386. Suchen „der Abzug in der Regierungsbildung (178) bleibt bei der Ankündigung“. Ersetzen „auch der Abzug in der Regierungsbildung (178, 60 Punkte) gilt für einen liberalen Chef schon ab der Ermittlung gegen den amtierenden Ministerpräsidenten. Eine feste Sperre gibt es nicht, der Abzug bleibt brechbar (Vorbild Gantz 2020 unter Anklage).“

Warum. Großlauf 3 (Bericht v63, 2c c), Gantz geht nach der ersten Wahl ab 2019 in 79 von 300 Läufen sofort unter Netanyahu in eine Regierung, meist während nur ermittelt wird. Echt schlossen Gantz und Lapid Netanyahu im Januar 2019 aus.

Code. kern/vt/vtest.py _ABZUG_ERM, in summe der Abzug ANKLAGE_ABZUG, wenn liberal_gegen wahr ist (Ermittlung gegen den Ministerpräsidenten nach 386) und noch keine Anklage vorliegt. Mit Anklage wie bisher.

## 409 Eichung der Startbindung, Start in den Grenzen und Rechnung bis der Fehler nicht mehr fällt (Folgeauftrag zu v63, Punkt 2, Berichtigung des Werkzeugs)

uebergabe/diag/eich_bindung.py. Vorher wurden Startwerte außerhalb der Grenzen vor der Rechnung auf die Grenze gesetzt, ausgegeben wurde aber der Fehler vor dem Setzen, und die Rechnung hörte nach wenigen Schritten auf (s582, Fehler 0,30 auf 0,72). Jetzt wird der Fehler am Start in den Grenzen ausgegeben, gerechnet wird in Runden (je bis 200 Schritte), solange der Fehler fällt, und das Bessere von Start und Ergebnis bleibt.

Grenzen gegen das Doc geprüft. Die Regel im Werkzeug ist höchstens ein Viertel neben der Wahlgeschichte, gedeckelt durch das Alter der Partei (Doc, Bindung wächst ein Viertel je Wahl). Yesh Atid im Zentrum 0,35 bis 0,68 folgt aus der Wahlgeschichte 0,6 nach 398 (Fortsetzung von Shinui) und dem Alter. Yachad bei den Traditionellen 0 bis 0 folgt aus dem Alter (keine Wahl vor 2015). Meretz im Zentrum 0,90 bis 0,95 ist eine Untergrenze des Werkzeugs seit v23 (Wahlgeschichte plus 0,2, damit Meretz ohne Ausgangswert über der Hürde bleibt, test_richtung), sie liegt im Viertel neben der Wahlgeschichte. Alle drei passen zur Regel, falsch waren nur die alten Startwerte aus der Zeit vor 398 und 173.

Neu geeicht (s602, Standard mit 406 bis 408). Startfehler vor den Grenzen 0,455, in den Grenzen 0,720, nach 4 Runden (47 Schritte) 0,317.

Nachtrag zu 406. Gemessen auf 72 Läufen (s601, v810/v811) blieben 7 Läufe mit gesperrtem Chef. 3 davon waren der Ausschluss nach §7a (Sperre nur bis kurz nach der Wahl, kein Urteil, Ben-Gvir, Zoabi), die Messung zählt jetzt nur Sperren über ein Jahr. 4 waren Eli Yishai bei Yachad, die Nachfolge fand niemanden und ließ den Gesperrten Chef bleiben. Jetzt liefert der Bedarf einen Chef aus seinem Milieu (Ü wie beim Anführer einer Abspaltung ohne Anführer). Gegenprobe Lauf 28 hier, nach dem Urteil vom 9. November 2020 wird ein Quereinsteiger Chef von Yachad.

Gemessen zu 409 (neue Eichung s602 mit 406 bis 407, 72 Läufe v812/v813, gegen 406/407 mit alter Eichung v810/v811). Startwahl ok (Block 60 bis 62 in 72 von 72, jede Liste auf einen Sitz 71 von 72), test_richtung grün (Meretz 3,55 %). Likud nach Reihenfolge 34 / 34,5 / 34 (alt 33 / 32,5 / 33), an den Tagen 31,8 / 31,5 / 31 / 32 / 32. Gantz erste Umfrage 12 (alt 11), Höchstwert 20 (alt 26), beide im Anker. Aber Yesh Atid in den Umfragen 2016 bis 2018 nur noch 10,6 bis 11,5 Sitze (alt 17 bis 18,6, echt 16 bis 29), Blau-Weiß 24 (alt 31), Traditionelle Blau-Weiß 14,6.

Ursache (asc_ya64.py, Lauf 0). Mit der alten Eichung lag die Bindung von Yesh Atid zu hoch (geeicht mit Bonus 16,4 % statt 9,0), der Ausgangswert glich das am Start aus (−0,45). Der Ausgangswert klingt mit einem Jahr Halbwertszeit ab (ausgangswert_zeit), Yesh Atid stieg so von 9,0 % (März 2015) auf 15,6 % (Juli 2018), ohne Ereignis. Mit der neuen Eichung erklärt die Bindung Yesh Atid am Start selbst (Ausgangswert +0,35), Yesh Atid bleibt bei 9,5 bis 10,4 %. Der Anstieg von Yesh Atid in G10 kam also aus dem Fehler der Eichung, nicht aus dem Spiel. Ebenso Shas, Bindung bei den Traditionellen alt 0,65, neu 0,25.

Bindung je Halbjahr (bindung_halbjahr64.py, bindung_zerl64.py, Lauf 0 auf s602). Die Bindung sinkt weiter von selbst, Likud bei den Traditionellen 0,84 (2015) auf 0,78 (2019) und 0,76 (2022), alt 0,75 und 0,73. Zerlegt bis Ende 2022, Jahresschritt der Bevölkerung −0,059 (Erstwähler bringen die halbe Bindung mit, Doc Erstwähler, Abweichung 71), um die Wahlen −0,018 (Bilanz, 392). Likud bei den Russischsprachigen −0,068 nur um die Wahlen, Arbeitspartei im Zentrum −0,037 und −0,028.

Gemessen zu Punkt 3 (Gantz, Frage EG, Schalter KT_AN=ziele_toleranz, 72 Läufe v814/v815 auf der neuen Eichung s602). Mit der Toleranz von 10 nimmt die Partei Gantz Peripherie und Russischsprachige als Zielmilieus dazu. Gantz erste Umfrage 17 (Anker 12 bis 15, 76 % außerhalb), Höchstwert im ersten halben Jahr 35 (Anker 19 bis 24, 85 % außerhalb). Ohne die Toleranz (v812/v813) 12 und 20, beide im Anker. Blau-Weiß bleibt mit und ohne Toleranz unter 30 (19 und 24), weil Yesh Atid schwach ist (siehe Messung 409), nicht weil Gantz schwach ist. Die Toleranz bleibt deshalb aus, keine Quelle verlangt sie und der Anker spricht gegen sie. Gantz Lage nach den Quellen (Nation 40, Sicherheit 30) bleibt.

Absurdes in v814/v815, Lauf 110 (2023-03-13) Regierung Likud+Kulanu+Shas+UTJ+Ra'am+Hadash, Hadash als Mitglied einer gemeinsamen Liste mit Ra'am (Punkt 1 e, Probe hadash_probe64.py). Lauf 127 (2024-07-22) Likud ohne Sitz, angetreten mit 0,67 %, nach Abspaltung der Partei Regev (Oktober 2023, Regev mit 50 % der Traditionellen, Likud 2023 noch 5 Sitze, Ermittlung gegen Netanyahu ab Januar 2024). Der Prüfpunkt zeigt jetzt, ob der Likud angetreten ist.

Gemessen zu Punkt 4 (FDT und FDW, KT_AN=abzug_ermittlung KT_AMT_ZWISCHEN=0 auf s602, 72 Läufe v816/v817, gegen v812/v813 ohne beide). Likud 34 / 33 / 31,5 / 33 / 33 (ohne 31,8 / 31,5 / 31 / 32 / 32), nach Reihenfolge 34 / 34 / 32, unter 12 4 (ohne 5). Gantz 13 / 19 (Anker 12 bis 15 und 19 bis 24). Blau-Weiß 27 (ohne 24), Liste Gantz mit Yesh Atid 54 von 71 (ohne 48 von 67). Yesh Atid 2016 bis 2018 12 bis 13 Sitze (ohne 11), FDT nimmt dem Likud den Bonus für das Amt zwischen den Wahlen, Yesh Atid gewinnt einen Sitz. Wahlen 2019 bis 2022 je Lauf {1: 34, 2: 18, 3: 6, 4: 4, 5: 3, 6: 7} (ohne {1: 31, 2: 24, 3: 10, 4: 1, 5: 4, 6: 2}). Regierung nach der ersten Wahl ab 2019 bei laufender Ermittlung, 9 von 20 mit Gantz oder Yesh Atid, 7 ohne, 4 keine Regierung (ohne FDW 12 von 15 mit Gantz oder Yesh Atid). Eintritt unter Anklage nach mehreren Wahlen bleibt möglich (Anklage 27 Läufe, davon 6 mit Gantz oder Yesh Atid, im Mittel 2,4 Wahlen). Regierung ohne Likud 7. Absurdes 13 Läufe, davon gesperrter Chef 11 (s602 ohne den Nachtrag zu 406), arabische Liste als Partner 1 (Lauf 107), Likud ohne Sitz 1 (Lauf 31, 2024, angetreten mit 1,9 %).

Zu Punkt 1 e (hadash_probe64.py, Lauf 110 aus v815). Die Regel 312 greift, Hadash rechnet als Mitglied der Liste mit Ra'am in der Sondierung mit eigenen Daten. 2021 unter Odeh (Überzeugter) lag Hadash in der Option Likud, Kulanu, Shas, UTJ, Ra'am+Hadash bei −117 und blockierte. Im Juli 2022 stürzte ein Politiker aus dem Bedarf Odeh, Typ Karrierist, prinzipientreu. 2023 lag Hadash in derselben Option bei −14,0 (Grenze −15) und trat ein. Mit demselben Chef als Überzeugter −109,8. Ursache ist der Typ, der Karrierist zählt Inhalte mal 0,5 und Ämter mal 2 (Doc Was die Typen tun), Beziehungswert zum Likud −94 und kein Groll. Nach dem Doc zulässig, als Prüfpunkt Absurdes nicht. Frage FDY.

## 410 Bonus für das Amt zwischen den Wahlen 0 (FDT, Entscheidung Pascal zu v63, Messgröße KT_AMT_ZWISCHEN=0) und ohne Sitz nur in Jahren mit Wahl

Kein neuer Doc-Text, der alte Doc-Text (Eintrag 33) gilt, zwischen den Wahlen gibt es keinen Bonus für das Amt. Im Code die Messgröße KT_AMT_ZWISCHEN, für G11 auf 0. Wird mit G11 Standard (STANDARD_WERTE), wenn G11 hält.

Zweiter Teil der Entscheidung (Auswertung). Ohne Sitz an Stichtagen ohne Wahl zählt nur in Jahren mit Wahl. Neue Zeile in tests/verlauf/auswertung.py („nur Jahre mit Wahl“) für die Stichtage 2022 und 2026, am Ergebnis der letzten Wahl im Jahr, nur Läufe mit einer Wahl in diesem Jahr, Verzicht vor der Wahl und Aufgehen davor als Liste, gemeinsame Listen (Vereinte Liste, Zionistische Union) mit ihren Mitgliedern. Grenze ein Viertel dieser Läufe. Die alten Zeilen bleiben zum Vergleich.

## 411 G11 wird Standard (Folgeauftrag zu v63, Punkt 5 c, beste Fassung, Rahmen nicht ganz gehalten)

G11 ist G10 mit 406 (mit Nachtrag), 407, 408 (FDW, abzug_ermittlung in STANDARD_AN), 409 (neue Eichung, daten/vg_fluegel_gegen.json und daten/eich_wahltag_gegen.json aus s602) und 410 (FDT, KT_AMT_ZWISCHEN 0 in STANDARD_WERTE). Punkt 3 ohne Änderung (keine Quelle). Alle Teile sind Entscheidungen von Pascal oder Berichtigungen nach dem Doc, deshalb Standard, obwohl der Rahmen nicht ganz hält. Kein Commit „Stand für den Strich“.

Gemessen (300 Läufe, Startwerte 0 bis 299, s610, ein Rechenfaden je Lauf). Likud an den Tagen 34 / 33 / 31 / 33 / 32, nach Reihenfolge 34,5 / 35 / 32, unter 12 19 (6 %). Zwei größte 60 / 55 / 52. Blau-Weiß 26 (Rahmen ab 30, 59 % der Läufe darunter), Liste Gantz mit Yesh Atid 218 von 291. Gantz 13 / 20 (Anker). Yesh Atid 2016 bis 2018 11,9 bis 13. Haredim (Stimmen) 11,51 / 11,50 / 11,44. Traditionelle Likud 54,2, Blau-Weiß 15,6. Otzma ohne Sitz 2019a berichtigt 102 (34 %). Startwahl Block 60 bis 62 in 299, jede Liste auf einen Sitz 296. Regierung ohne Likud 28. Wahlen 2019 bis 2022 Mitte 1 (eine in 129, zwei in 93). Absurdes 2 Läufe (Lauf 107 arabische Liste beim Likud 2025, Lauf 31 Likud scheitert 2024 mit 1,9 % nach Abspaltung Sa'ar), gesperrter Chef, gemeinsamer Staat, arabische Listen über 20 je 0.

Quellen zu Punkt 3 (Gantz, keine Änderung der Lage). Gantz versprach im Wahlkampf 2019, das Nationalstaatsgesetz um Gleichheit zu ergänzen (https://www.jpost.com/israel-news/politics-and-diplomacy/gantz-vows-to-fix-nation-state-law-577287, https://www.timesofisrael.com/gantz-courts-druze-vote-pledges-equality-for-minority/). Programm von Blau-Weiß, Siedlungsblöcke, Jordantal als Sicherheitsgrenze, ungeteiltes Jerusalem, kein einseitiger Abzug, Trennung über eine regionale Konferenz, jüdische Identität mit Freiheit des Lebensstils (https://www.timesofisrael.com/blue-and-white-releases-its-political-platform-no-second-disengagement/, https://www.ynetnews.com/opinions-analysis/article/5473879, https://www.jewishvirtuallibrary.org/blue-and-white-kahol-lavan-party, https://www.israelhayom.com/2019/03/07/blue-and-whites-reveals-murky-platform-based-on-separation-from-palestinians). Daraus Nation 40 (für Gleichheit im Gesetz, Lage wie Yesh Atid in der Richtung) und Sicherheit 30 (Positionen der Mitte rechts) wie bisher.

Gemessen zu FDX (Schalter KT_AN=huerde_aufloesen, alter Satz, auf G11, 72 Läufe gegen G11 auf denselben Startwerten). Yachad tritt 2016 bis 2026 allein an 15 statt 66. Haredim (Stimmen) 11,80 / 11,73 / 11,79 statt 11,48 / 11,47 / 11,49. Zehut an der ersten Wahl nach 2015 scheitert nie mehr (Auflösung 61, Sitz 7, Verzicht 4). Likud unter 12 in 11 statt 4 Läufen, Regierung ohne Likud 13 statt 7, Blau-Weiß 25 statt 27, Absurdes gleich. Bleibt hinter dem Schalter bis zur Entscheidung FDX.

Feste Tests auf dem Standard-Commit 5ed4839, ein Gesamtlauf am Ende, 12 von 12 grün.

## Entscheidungen Pascal zu Bericht v64 (Folgeauftrag zu v64 v1, 21. Dezember 2026)

| Frage | Entscheidung |
| --- | --- |
| G11 als Standard | ja |
| FDY | bekannte Abweichung (Karrierist an der Spitze von Hadash, nach dem Doc zulässig, 1 von 300), Prüfpunkt bleibt |
| FDZ | Ziel für Blau-Weiß bleibt ab 30, noch keine bekannte Abweichung, erst Zerlegung (Punkt 1) |
| FEA | keine bekannte Abweichung, Likud mit 1,9 % nach einer Abspaltung ist absurd, erst Zerlegung (Punkt 3) |
| Wahlen 2019 bis 2022 | keine bekannte Abweichung, erst Zerlegung (Punkt 2) |
| FDX | Pascal neigt zum alten Satz, erst Messung auf 300 (Punkt 4) |

## 412 Ruhewert der Spitzenkandidaten 2015 aus der Personentabelle (Messung zu Punkt 1 d, Frage FEB, Schalter KT_AN=ruhe_startdaten, nicht im Standard)

Doc 344 „Ruhewerte aus den Startdaten bleiben (Lapid 60, Lieberman 65)“, Doc Bekanntheit und Beliebtheit, Ruhewert „für echte Politiker aus den Startdaten“. Im Code setzt 344 die Beliebtheit aus der Eignung, wer keinen eigenen Ruhewert in den Daten hat, bekommt diesen Startwert auch als Ruhewert (Herzog 57 statt 45, Netanyahu 57 statt 60, Bennett 55 statt 60, Kahlon 47 statt 55, Livni 50 statt 45). Mit dem Schalter bleibt der Wert der Personentabelle der Ruhewert, der Startwert aus der Eignung klingt dorthin ab. Ob das Doc das so meint, ist offen (344 nennt die Werte der Personentabelle nach Sympathie gesetzt), deshalb Frage FEB. Code kern/politiker.py (RUHE_STARTDATEN in neu).

Zerlegung zu Punkt 1 (uebergabe/diag/ya_nutzen65.py, Lauf 0, je Halbjahr 2015 bis 2018). Yesh Atid hat seine Wähler im Flügel Liberale Mitte des Säkularen Zentrums (Anteil dort 56 bis 98 %), im Friedenslager (44 % des Milieus) nur 8 bis 10 %, die Arbeitspartei dort 26 bis 44 %. Teile im Friedenslager (pragmatisch), Bindung Arbeitspartei 1,20, Yesh Atid 0,12, Nähe −0,04 gegen −0,50 bis −0,66, Kandidat Herzog +0,13 bis +0,07, Lapid −0,02 bis +0,21, Ausgangswert beider gleich (0,35 auf 0,03). Lapid steigt von 46 auf 60 (Ruhewert 60 aus den Daten, passt zu den Quellen, Lapid ab 2016 vor Herzog als geeigneter Ministerpräsident). Herzog bleibt bei 54 bis 55 (Startwert 57, Ruhewert 57), Quellen 2016 bis 2017 Herzog 4 bis 6 % als geeigneter Ministerpräsident, hinter Lapid 15 bis 19 %. Mit ruhe_startdaten fällt Herzog bis 2017 auf 44 bis 46 (passt zu den Quellen), Yesh Atid bleibt in Lauf 0 bei 10 % im Land. Der Unterschied der Kandidaten wiegt höchstens 0,2 im Nutzen, die Bindung des Friedenslagers an die Arbeitspartei 1,2 bis 1,9. Die Probe ruft die Wahlabsicht zusätzlich auf, der Lauf weicht ab 2016 leicht vom Standard ab (Trend gleich).

Zu 1 c. Das Spiel kennt keine Verhandlung über den Eintritt der Zionistischen Union 2016, die Erweiterung (Vorbild Mai 2016) fragte in G11 2015 bis 2018 Yisrael Beiteinu (210 Eintritte), Yesh Atid, Meretz, Awoda und Kulanu. In 86 von 300 Läufen sitzt die Zionistische Union schon nach der Startwahl 2015 mit dem Likud in der Regierung (Likud, ZU, YB 47, Likud, ZU, Kulanu 34, echt nie). Die Gegenreaktion (Chef −10 bei einer Koalition mit einer Partei, die für eigene Zielmilieus verhasst ist) greift dort nicht, weil das Säkulare Zentrum zu den Zielmilieus des Likud (Peripherie, Traditionelle) Verhältnis 0 hat, nicht −2. Herzog liegt 2016 mit Einheitsregierung bei 54,8, ohne bei 54,5, Yesh Atid 2016 bis 2017 mit 11,9 Sitzen, ohne 13,1.

Zerlegung zu Punkt 2 (werkzeug gl3/erste_reg65.py, G11). Erste Regierung ab 2019 mit Yisrael Beiteinu und Shas oder UTJ nur in 3 von 300 Läufen (Doc, Religion ist für beide Kernachse, „der Bruch 2019 am Wehrdienst ergibt sich damit von selbst“). Rechter Block ohne YB an der ersten Wahl ab 2019 ab 61 in 128, 60 in 18, unter 60 in 154. Ab 61 bildet sich meist gleich eine rechte Regierung (Likud, Haredim, rechts 54, Likud und Haredim 14), keine Regierung 18. Unter 60 keine Regierung 77, sonst Einheitsregierungen mit Gantz oder Yesh Atid (zusammen 59), je nach Stand des Verfahrens gegen Netanyahu (Bericht v64, 5b). Echt 60, verfallene Stimmen rechts 2019a rund 6 % (Neue Rechte 3,22 %, Zehut 2,74 %), im Spiel 1,2 % (Problemliste 188).

Zerlegung zu Punkt 3 (uebergabe/diag/nutzen65.py, Lauf 31 mit Spur der Listen, ohne zusätzlichen Aufruf, gleich dem Standard). Netanyahu bleibt Chef, Anklage seit Juni 2020. Sa'ar gründet im Juli 2023 (Bekanntheit 87, Ansehen 64). An der Wahl Oktober 2023 und Mai 2024 führt Sa'ar das zweite Lager (Koalitionssperre gegen Netanyahu, 362, 206). Teile in Traditionellen und Peripherie (pragmatisch, Mai 2024), Sa'ar Bonus für das Amt +2,13 (prinzipientreu und kompromisslos +0,53), Neuheitsbonus +1,11 (Oktober) und +0,50 (Mai), Bindung 0,1 bis 0,5. Likud Bindung 1,1 bis 2,3 bleibt, Bonus für das Amt 0 (Chance auf das Amt 0, alle anderen sperren gegen den Angeklagten), Laune −1,3 bis −2,3. Likud bei den Traditionellen 2024 5,2 %, Sa'ar 60,8 %. Die Bindung bei der Gründung geht nicht mit (Sa'ar 0, Doc neue Partei), 354 greift nicht (Netanyahu bleibt Chef). Jeder Schritt folgt dem Doc. In den 16 Läufen mit Likud unter 12 führt der Likud an der Wahl meist selbst ein Lager (12), Netanyahu ist in 10 angeklagt oder angekündigt. Frage FEA.

Zu Punkt 5 (Otzma). Mit der neuen Eichung bindet der Likud die Nationalreligiösen stärker (0,41 auf 0,58), Otzma kaum (0,37 auf 0,42). An der ersten Wahl ab 2019 Otzma mit Sitz auf einer Liste 158 statt 184 (Nachlauf Großlauf 3), allein unter der Hürde ohne Eintrag in gescheitert 43 statt 21. Kein Fehler, Folge der berichtigten Eichung (409). Vorschlag bekannte Abweichung (178).

Gemessen zu 412 (ruhe_startdaten auf G11, s620, 72 Läufe, gegen G11 auf denselben Startwerten). Herzog im Juli 2017 Mitte 44 statt 54,5 (Quellen 4 bis 6 % Eignung, hinter Lapid). Yesh Atid 2016 bis 2018 unverändert 11,7 bis 13,2 Sitze. Blau-Weiß 26 statt 27, Traditionelle Blau-Weiß 15,3 statt 13,7, Gantz 13 / 21 statt 13 / 19, Likud 33 / 31 / 30 / 32 / 32 statt 34 / 33 / 31,5 / 33 / 33, Likud unter 12 4 wie G11, Absurdes 0 (G11 auf diesen Läufen 2). Der Ruhewert bringt Herzog an die Quellen, Yesh Atid und Blau-Weiß nicht. Bleibt hinter dem Schalter (FEB).

## Nachtrag 1 zu Folgeauftrag zu v64, Gespräche der Zionistischen Union 2016 (Punkt 1 c, a)

Quellen (von Pascal). Jerusalem Post, 63 % der Wähler der Union gegen den Eintritt (https://www.jpost.com/israel-news/poll-zionist-union-voters-oppose-joining-coalition-450892). Jewish Journal, 18. Mai 2016, Herzog friert die Gespräche ein (https://jewishjournal.com/israel/185575). Times of Israel, Union 8 bis 10, Yesh Atid 21 bis 22 im Sommer 2016 (https://www.timesofisrael.com/zionist-union-implodes-yesh-atid-soars-in-latest-polls).

Im Doc steht die Regel schon. 95 (Kosten von Gesprächen und Eintritt, von Pascal vorgegeben, Werte S), ernsthafte Gespräche über einen Eintritt kosten bei den Wählern die Hälfte des Ärgers, den der Eintritt brächte, Halbwertszeit ein Jahr, bei den Gruppen der Partei Groll, auch wenn die Gespräche scheitern. Gegenprobe damals, Union Gespräche 2016 voller Wert −0,39 im Nutzen der eigenen Wähler. Code kern/milieus.py (gespraech, gespraech_aerger), Auslöser kern/koalition.py (nachverhandlung, ernst).

Gemessen G11 (72 Läufe, 0 bis 35 und 100 bis 135). Erweiterungsversuche 2015 bis 2018 294 in 67 Läufen. Gelungen 52 (Yisrael Beiteinu 50, Awoda nach Ende der Union 1, Yachad 1). Gescheitert mit Meldung 8 (Awoda 3, Yesh Atid 2, Meretz 2, YB 1), ernsthafte Gespräche nie mit der Union. Die übrigen 234 Versuche enden ohne Gespräch, keine Option kommt durch die Vorprüfung. Die Union sitzt in 20 Läufen schon nach der Startwahl mit dem Likud in der Regierung, 2016 bis 2018 tritt sie nie ein. G11 über 300 Läufe, ernsthafte Gespräche 2015 bis 2018 5 (Yesh Atid 3, YB 2), Union 0. In älteren Ständen (v126, v127) gab es Gespräche der Union in 2 von 36 Läufen.

Warum nie (erw_zu_probe65.py, Läufe 0 und 1, nur mitgeschrieben). September 2015 (Koalition 61). Die Option mit der Union besteht die Vorprüfung (Union +8 mit dem Gesetz Mietrecht, Likud +76,5), der Likud wählt aber die bessere Option mit Yisrael Beiteinu und verhandelt je Versuch nur mit einer Partei (Doc 94, „je Versuch eine Partei“). YB tritt ein, die Koalition hat danach 67 Sitze, weitere Versuche erst bei 61 oder 62. Ab 2017 (wieder 61) fällt die Option mit der Union in der Vorprüfung, weil Tkuma als Mitglied der Fraktion JH bei −16 bis −18 liegt (Grenze −15, 312). Die Köpfe der alten Partner rechnen mit dem Koalitionsgesetz, die weiteren Mitglieder ohne. Schalter KT_AN=nv_mitglieder_gesetz (beide mit dem Angebot), in Lauf 0 ohne Wirkung (Tkuma mit Gesetz ebenfalls −18). Code kern/koalition.py (NV_MITGL_GESETZ).

Gemessen zu FDX (Punkt 4, alter Satz, KT_AN=huerde_aufloesen, 300 Läufe auf G11, gegen G11 auf denselben Startwerten). Haredim (Stimmen) 11,72 / 11,75 / 11,81 statt 11,51 / 11,50 / 11,44. Likud unter 12 in 35 statt 19 Läufen, Regierung ohne Likud 49 statt 28, Absurdes 3 statt 2 (dazu Likud geht 2025 in einer anderen Partei auf, Lauf 265, und Likud mit 0,04 %). Wahlen 2019 bis 2022, eine Wahl in 138 statt 129. Ursache, der alte Satz trifft nicht nur Yachad. Auflösungen in 194 Läufen gegen G11, Hatnua 84 statt 21, Otzma 100 statt 31, Partei Bennett 70 statt 27, Meretz 40 statt 1, Yesh Atid 12 statt 0, Jüdisches Heim 12 statt 1, Tkuma 12 statt 0, Yisrael Beiteinu 8 statt 0. Gründungen ab 2019 je Lauf 3,31 statt 2,96, Austritte aus dem Likud 5,53 statt 5,28. Die zusätzlichen Abstürze des Likud kommen spät (2023 bis 2026) mit anderen Chefs. Der alte Satz kommt nicht in G12, Frage FDX.

Vorschlag zu FDX, Schalter KT_AN=huerde_aufloesen_ohne_sitz (der alte Satz nur für Parteien ohne Sitz in der laufenden Knesset, wer Abgeordnete hat, wägt nach 47 ab). 72 Läufe gegen G11. Haredim 11,80 / 11,71 / 11,75, Likud unter 12 4 wie G11, Regierung ohne Likud 4 statt 6, Likud 34 / 33 / 32 / 32 / 31,75, Gantz 13 / 17,5. Auflösungen Zehut 66, Yachad 47, Otzma 30, Meretz 9 und Yesh Atid 6 (jeweils erst nach einem Scheitern ohne Sitz). Messung über 300 läuft.

## Entscheidung Pascal, Nachtrag 2 zu Folgeauftrag zu v64 (21. Dezember 2026)

Großläufe über 300 und mehr laufen auf Pascals Rechner, hier nur Messungen auf 72 Läufen (0 bis 35, 100 bis 135) und einzelne Läufe zum Zerlegen. Die Messung des Gegenvorschlags zu FDX über 300 Läufe wurde abgebrochen und nicht ausgewertet. G12 ist G11 mit dem Gegenvorschlag zu FDX als Standard.

## 413 Der alte Satz zur Auflösung nur für Parteien ohne Sitz in der Knesset (FDX, Gegenvorschlag, Standard G12 nach Nachtrag 2 zu v64, Messschalter KT_OHNE=huerde_aufloesen_ohne_sitz)

Abschnitt Ebenen der Listen, Zeile Knesset, zu 47. Ergänzen „Eine Partei ohne Sitz in der laufenden Knesset, die nach den Runden klar unter der Hürde allein dasteht, löst sich auf, statt anzutreten. Wer Abgeordnete hat, wägt nach 47 ab (Chance über die Hürde, Eigenständigkeit, Kosten).“

Warum. Pascals Begründung bei Yachad (reicht es nicht einmal mit einer Liste, lässt man es besser) gilt für Parteien ohne eigene Abgeordnete. Der alte Satz für alle (300 Läufe) löste auch Meretz, Yesh Atid, Jüdisches Heim und Yisrael Beiteinu auf und brachte Likud unter 12 in 35 statt 19 Läufen. Echt traten Meretz und das Jüdische Heim 2022 klar unter der Hürde an. Gemessen 72 Läufe gegen G11, Haredim (Stimmen) 11,80 / 11,71 / 11,75 statt 11,48 / 11,47 / 11,49, Likud unter 12 4 wie G11, Regierung ohne Likud 4 statt 6.

Code. kern/buendnis.py (verzicht_oder_aufloesung), kern/__init__.py (STANDARD_AN).

Geprüft zu 413 (Nachtrag 2 zu v64, b und c). Der Standard auf Commit e90e83d ohne Schalter rechnet auf 72 Läufen (0 bis 35, 100 bis 135) gleich wie G11 mit KT_AN=huerde_aufloesen_ohne_sitz (Wahlergebnisse, Regierungen, Umfragen je Halbjahr, Schicksal der Parteien, 72 von 72 gleich). Feste Tests auf e90e83d, ein Gesamtlauf, 12 von 12 grün.

Gemessen zu 343 (Neuheitsbonus halb für Politiker, die schon in einer Partei waren, Schalter KT_AN=neuheit_gesicht, Frage FEA, nicht im Standard), 72 Läufe auf G11 gegen G11 auf denselben Startwerten. Lauf 31, Sa'ar gründet nicht, Likud 31 und 32 statt 0 (1,9 %). Absurdes 1 (nur FDY) statt 2. Likud unter 12 6 statt 4, Regierung ohne Likud 8 statt 6, Gantz erste Umfrage 13 wie G11, Höchstwert allein 16,5 statt 19 (Anker 19 bis 24), Blau-Weiß 24,5 statt 27, Likud an den Tagen 34,5 / 34 / 32 / 34 / 33.

Zum Zustand G12 auf 72 Läufen (e90e83d). Likud 34 / 33 / 32 / 32 / 31,8, Likud unter 12 4, Blau-Weiß 25, Haredim (Stimmen) 11,80 / 11,71 / 11,75, Gantz 13 / 17,5, Zehut Auflösung 61, Otzma ohne Sitz 2019a 36 (berichtigt 28), Absurdes 2 (FDY Lauf 107, Likud 2,15 % Lauf 31), Wahlen 2019 bis 2022 eine Wahl in 37 von 72, rechter Block ohne YB an der ersten Wahl ab 2019 Mitte 61, ab 61 in 38 von 72.

## Entscheidungen Pascal zu v65 (Folgeauftrag Opus zu Bericht v65 v2, 24. Dezember 2026)

Letzte Runde der Eichung, nur noch Fehler gegen das Doc und Daten mit Quelle, keine neuen Regeln. 412 (Herzog Ruhewert 45, ruhe_startdaten) wird Standard in G13. FEB keine neue Regel, erst die Prüfung der verhassten Partei, danach bekannte Abweichung. FED wird nicht gebaut. FEC nur die Prüfung der verfallenen Stimmen rechts, sonst bekannte Abweichung. FEA, 343 nur, wenn erklärt ist, warum Gantz schwächer wird, und der Anker hält, sonst bekannte Abweichung. Was nach dem letzten Großlauf nicht im Rahmen liegt, steht in uebergabe/bekannte_abweichungen.md.

Zerlegung zu Punkt 1 c (uebergabe/diag/union2015_66.py, G12, 300 Läufe). Die Union sitzt nach der Startwahl in 82 Läufen mit dem Likud in der Regierung, in 214 kommt die echte Koalition. Das hängt allein an den Sitzen. Kulanu 10, Jüdisches Heim 8, Union 24 wie echt gibt immer die rechte Regierung (125 von 125). Hat der Block 60 oder bringen Likud, Union und Yisrael Beiteinu genau 61, gewinnt die Union knapp (144,9 gegen 137,1 im Nutzen des Likud). Summe der Union +9,6 und +2,3 (Programm −15,4 und −4,6, Ärger der Wähler −5,1 und −3,9, Lager −10, dazu die Ressorts, Grenze −25). Alle Abzüge aus dem Doc sind drin. Das Doc verlangt die echte Koalition 2015 in der Mehrheit der Läufe (73 %). Kein Fehler gegen das Doc.

Zerlegung zu Punkt 2 (uebergabe/diag/neue_rechte66.py, G12, 300 Läufe). Bennett gründet in 276 Läufen, 182 davon 2019, meist im Juli und August vor der Wahl im November, drei bis vier Monate vorher wie echt. An der ersten Wahl ab 2019 gibt es seine Partei in 258 Läufen. Allein unter der Hürde 80 (Mitte 2,7 %, echt 3,22), allein mit Sitz 29, gemeinsame Liste 92, Auflösung 37, Verzicht 6, Anschluss 7. Zehut löst sich in 254 auf, scheitert allein in 16 (Mitte 0,9 %). Verfallen rechts im Schnitt 1,1 %, ab 3 % in 38 Läufen. 413 gilt für Bennett, weil er nach der Regel für Abspaltungen keinen Sitz mitnimmt (Flügel unter einem Drittel). Die Abwägungen folgen dem Doc (47 und 413). Kein Fehler, bekannte Abweichung. Die Stimmen fehlen, weil Zehut in den Umfragen bei 1 bis 2 % liegt (echt vor der Wahl über der Hürde) und sich deshalb auflöst.

Zerlegung zu Punkt 3, Gantz mit 343 (uebergabe/diag/gantz343_66.py, 72 Läufe, G11 ohne und mit 343). In 64 von 72 Läufen war Gantz vor der Gründung in keiner Partei, dort ändert 343 nichts (erste Umfrage 13 und 13, Höchstwert vor dem Ereignis Listen 16,5 und 17). In 8 Läufen holt ihn eine Partei mit der Zusage eines Amts, meist Kulanu im November oder Dezember 2018, er geht wieder und gründet in 6 davon selbst. Dort halbiert 343 den Bonus (erste Umfrage 16 auf 7, Höchstwert 29 auf 9). Daher kommt das Minus im Mittel. 343 rechnet, was es sagt, kein Fehler. Über 300 Läufe G12 war Gantz in 18 vorher in einer Partei. 343 bleibt aus, der Anker 19 bis 24 hält damit auf 72 Läufen nicht (16,5), und Likud unter 12 wird nicht besser (6 statt 4).

Zerlegung zu Punkt 3, Likud unter 12 in G12 (uebergabe/diag/likud12_66.py, 300 Läufe, G11 gegen G12 auf denselben Startwerten, nur Wahlen). 16 gegen 21 Läufe, in beiden 7, nur in G11 9, nur in G12 14, das liegt in der Streuung. Bis Ende 2022 in beiden gleich 4 Läufe, der ganze Unterschied liegt nach 2023. In 19 von 21 Läufen ist vorher der Vorsitz gewechselt oder jemand aus dem Likud hat eine eigene Partei gegründet (Sa'ar, Regev, Barkat), das Muster aus 215. 413 löst in diesen Läufen dieselben Parteien auf wie in den übrigen (Zehut, Yachad, Otzma), kein Weg von 413 zum Einbruch gefunden. Bekannte Abweichung (FEA).

## 412 im Standard (G13, Entscheidung zu v65, Messschalter KT_OHNE=ruhe_startdaten)

Der Ruhewert der Beliebtheit kommt aus der Personentabelle, auch wenn der Startwert aus der Eignung kommt (344). Gemessen auf G12 (72 Läufe, 0 bis 35 und 100 bis 135). Herzog fällt von 54,8 (erstes Halbjahr 2015) auf 44,8 (erstes Halbjahr 2017) statt auf 54,3. Netanyahu steht 2016 bis 2022 rund 3 Punkte höher (58 statt 54 bis 55), sein Wert in der Tabelle liegt über der Eignung. Likud 33 / 31 / 30 / 33 / 33, unter 12 3 statt 4, Blau-Weiß 25, Gantz 13 / 21, Absurdes 1.

## 414 Verhasste Partei nach der Schmerzgrenze der Prinzipientreuen (Folgeauftrag zu v65, Punkt 1 a, Berichtigung einer Abweichung, Standard G13, Messschalter KT_OHNE=verhasst_grenze)

Doc Gegenreaktion, „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt“, dazu die Zeile Schmerzgrenze im Wählermodell („ab dem eine Partei gar nicht mehr in Frage kommt“). Der Code nahm an drei Stellen etwas anderes. Die Gegenreaktion der Wähler nutzte nur das Verhältnis der Milieus (332), der Abzug beim Chef (−10) und der Groll der Politiker (+30) ein Zielmilieu mit −2.

Anfügen beim Abschnitt Gegenreaktion „Verhasst ist eine Partei für den Teil der Prinzipientreuen eines Milieus, bei dem sie jenseits der Schmerzgrenze liegt oder zum fremden Lager gehört. Trifft das nur einen Teil, wirkt es nur zu diesem Anteil.“ Dieser Satz gilt für die Empörung der Wähler und für die Beliebtheit der Chefs, für den Groll der Politiker gilt 415. Bei der Beliebtheit, Zeile Koalition mit einer verhassten Partei, der Abzug von 10 gilt je Milieu mal diesem Anteil, einmal je Regierung mit dem höchsten Anteil. Das ersetzt den Auslöser aus 233 (Zielmilieu mit −2), der Rest von 233 (nur in den Milieus, die ihn hassen) bleibt.

Der Groll der Politiker bleibt beim alten Auslöser (Zielmilieu mit −2), entschieden mit FEE, Doc-Text und Grund in 415. Mit der Schmerzgrenze auch dort (KT_AN=verhasst_groll, 72 Läufe) tritt Nir Barkat in 49 Läufen schon im März 2015 aus dem Likud aus, Ze'ev Elkin in 12, die Austritte aus dem Likud steigen von 371 auf 798, Likud unter 12 von 3 auf 5. Der Grund, für einen säkularen Prinzipientreuen liegen Jüdisches Heim, Tkuma, Shas und UTJ alle jenseits der Schmerzgrenze, jede normale rechte Regierung gäbe ihm +30 gegen die Partei und +45 gegen Netanyahu.

Gemessen (Wähler und Beliebtheit, 72 Läufe, gegen G12 mit 412 auf denselben Startwerten). Union 15,2 / 14,7 / 14,2 / 14,2 / 14,0 / 13,8 Sitze (2016 bis 2018 je Halbjahr) statt 15,2 / 14,6 / 14,2 / 14,1 / 13,8 / 13,9, Yesh Atid unverändert 12,8 bis 13,1 und Ende 2018 11,7, Herzog unverändert. Blau-Weiß 26 statt 25, Likud 33 / 31 / 31,5 / 34 / 33,5, unter 12 3 wie vorher, Regierung ohne Likud 6 wie vorher, Absurdes 0 statt 1. Netanyahu verliert gleich nach der Regierungsbildung 7 bis 10 Punkte in den Milieus, weil jedes einen Partner findet, der nicht in Frage kommt, nach einem Jahr sind 3 bis 5 davon übrig, am Landeswert ändert sich nichts. Für die Union bringt die Berichtigung nichts. Der Likud kommt für die Prinzipientreuen des Friedenslagers und der Liberalen Mitte nicht in Frage (drei Viertel der Prinzipientreuen im Säkularen Zentrum), die Empörung bleibt aber 0, weil sie erst ab Abstand 100 beginnt und der Likud bei 60 liegt. Damit ist Yesh Atid 2016 bis 2018 bekannte Abweichung (FEB).

Code. kern/themen.py (verhasst_teil, empoerung_regierung, verhasst_boden), kern/beliebtheit.py (koalition_verhasst), kern/politiker.py (koalition_groll, VERHASST_GROLL), kern/__init__.py (STANDARD_AN).

Ärger über Koalitionen und Gespräche (95) und der Unmut über die alte Regierung haben im Doc eigene Formeln und fragen nicht nach einer verhassten Partei, dort keine Abweichung.

Geprüft zu G13. Der Standard auf Commit a28ad97 ohne Schalter rechnet auf 72 Läufen (0 bis 35, 100 bis 135) gleich wie G12 mit KT_AN=ruhe_startdaten,verhasst_grenze (Wahlergebnisse, Regierungen, Umfragen je Halbjahr, Schicksal der Parteien). Feste Tests auf a28ad97, ein Gesamtlauf, 12 von 12 grün.

## Entscheidungen Pascal zum Zwischenbericht v66 (Folgeauftrag Opus zu Zwischenbericht v66 v1, 24. Dezember 2026)

FEE Vorschlag ja, wie in G13 (415). 414 ja, wie in G13. Bekannte Abweichungen sind Yesh Atid 2016 bis 2018 und Blau-Weiß (FEB), die Union 2015 mit dem Likud in der Regierung, die verfallenen Stimmen rechts (FEC) und Likud unter 12. 343 bleibt aus, ebenfalls bekannte Abweichung (FEA). Das Standing als Gegengewicht beim Austritt kommt nicht jetzt, es steht in uebergabe/nach_veroeffentlichung.md.

## 415 Groll der Politiker über eine verhasste Partei in der Koalition, eigener Auslöser (FEE, Entscheidung von Pascal vom 24. Dezember 2026, Standard G13, kein neuer Code)

Abschnitt Gegenreaktion, Satz „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt.“ Danach anfügen „Das gilt für die Empörung der Wähler und für die Beliebtheit der Chefs. Für den Groll eines Politikers zählt eine Partei erst als verhasst, wenn sein Milieu und eines ihrer Zielmilieus sich mit −2 gegenüberstehen.“

Abschnitt Groll, Zeile „Koalition mit einer Partei, die für sein Milieu verhasst ist (siehe Gegenreaktion)“. Suchen „(siehe Gegenreaktion)“, ersetzen „(sein Milieu und eines ihrer Zielmilieus stehen sich mit −2 gegenüber, siehe Gegenreaktion)“. Werte unverändert (+30 gegen die Partei, +30 gegen den Chef). Die Zeile zur Beliebtheit des Chefs (−10) bleibt bei der Fassung aus 414.

Warum (Pascal). Für einen Wähler ist eine andere Partei zu wählen nur ein Kreuz an anderer Stelle. Ein Politiker, der die Partei wechselt, gibt sein Standing auf und fängt von vorne an, das ist eine viel höhere persönliche Hürde. Die Messung dazu steht in 414 (Barkat verlässt den Likud sonst im März 2015 in 49 von 72 Läufen).

Code. kern/politiker.py (koalition_groll), schon in a28ad97. Der Schalter KT_AN=verhasst_groll bleibt nur zum Messen.

## Eichung abgeschlossen, Strich auf G13 (Entscheidung von Pascal vom 24. Dezember 2026, nach dem Großlauf G13)

Die Eichung ist erstmal abgeschlossen. Die Parteien im Spiel sind ohnehin fiktiv, jetzt wird das Spiel fertig gebaut, Verbesserungen kommen später. Auch neue absurde Fälle sind kein Blocker mehr, sie stehen in uebergabe/bekannte_abweichungen.md. Spielstand des Strichs ist fable 9f9f2ee (Spielcode wie a28ad97, G13).

Auswertung, kein Eingriff ins Spiel. zielrahmen.py zählte beim Aufruf einzeln Absurdes immer 0, weil nur auswertung.py die Läufe übergab. Jetzt nimmt es denselben Abschnitt der Prüfpunkte aus auswertung.py. G13 1 Lauf (40), G12 0, G11 2.

## 416 Fiktive Namen für Yachad und Baruch Marzel (Entscheidung von Pascal vom 24. Dezember 2026)

Abschnitt Fiktive Namen der Startparteien, Tabelle. Zeile „Otzma mit Yachad | Magen Yehudi | Jüdischer Schild“ ersetzen durch zwei Zeilen „Otzma | Magen Yehudi | Jüdischer Schild“ und „Yachad | Nachalat Avot | Erbe der Väter“. Tabelle Liste 2015, neue Zeile „Yachad mit Otzma | Magen Yehudi | Name von Otzma“.

Fiktive Namen der Politiker, neue Zeile „Baruch Marzel | Binyamin Maor“.

Warum. Yachad und Otzma sind zwei Parteien (Entscheidung vom 4. Dezember 2026), hatten aber nur einen Namen, und Marzel fehlte in der Liste.

## 417 Kein Ultimatum, das Misstrauensvotum hängt an Stufe 3 (Entscheidung von Pascal vom 24. Dezember 2026)

Der Satz unter Stufen „Ein Ultimatum mit Forderung und Frist gibt es nicht“ gilt. Drei Stellen widersprachen ihm.

Angebote und Antworten, Zeile Alternativregierung, suchen „oder ein Partner im Ultimatum steht“, ersetzen „oder ein Partner auf Stufe 3 (Blockade) steht“. Tab Bildschirme, Zeile Neuwahl und Vertrauen, dieselbe Ersetzung. Tab Bildschirme, Zeile Kabinett, suchen „mit Stufe und Ultimaten“, ersetzen „mit Stufe“. Mehrere Spieler, Zeile Spieler als Koalitionspartner, suchen „und kein automatisches Ultimatum“, streichen.

Code noch zu prüfen, ob die Alternativregierung bei Stufe 3 möglich ist.

## 418 Bildschirme nach den Entwürfen (Entscheidungen von Pascal vom 24. Dezember 2026)

Tab Bildschirme. Hauptansicht, anfügen „Tabelle der öffentlichen Umfrage mit den jetzigen Sitzen jeder Liste, auch vor der ersten Wahl die der 19. Knesset, und ihren Positionen auf den fünf Achsen“. Parlament, den Satz „Beim Start im Januar 2015 bis zur Wahl keine Sitzverteilung, nur der Wahltermin“ streichen. Ereignis Listen, „16 Wochen vor jeder Wahl, Knesset und kommunal“ ersetzen durch „7 Wochen vor jeder Knessetwahl, 34 Tage vor Kommunalwahlen“ (siehe 240 und 247). Hauptmenü und Optionen, anfügen „Sprache Deutsch oder Englisch“, alle Texte liegen dafür in einer Sprachdatei. Gründungsfenster, anfügen „mit Erklärung der drei Stufen der Achsen und der Zielmilieus je Parteityp“. Karte, anfügen „aus israelischer Sicht, Golan sowie Judäa und Samaria gehören ohne besondere Linie dazu“. Grundfarben Weiß und Blau, keine erklärenden Unterzeilen.

Die Entwürfe aller Bildschirme liegen auf main unter uebergabe/bildschirme.

## 419 Anzeigetexte, USA ohne Namen, Porträts (Entscheidungen von Pascal vom 24. Dezember 2026)

Tab Bildschirme, Grundsätze, anfügen „Die Oberfläche nutzt verständliche Anzeigetexte statt der kurzen Namen aus Doc und Code, etwa „Städte dürfen eigene Busse einsetzen“ statt „Gemeinden mit eigenen Linien“ und „Übertritt zum Judentum“ statt „Konversion“. Regeln und Namen im Code bleiben gleich.“ Die Liste steht auf main in uebergabe/bildschirme/generator/texte.json.

Tab Bildschirme, Zeile Ressorts, „mit der Regierung in Washington (Partei, Ende der Amtszeit, nächste Wahl)“, anfügen „nur die Partei, nie der Name eines Präsidenten“.

Tab Bildschirme, anfügen „Politiker stehen in Tabellen und Karten mit kleinem Porträt.“

## 420 Chroniken reichen bis zur Staatsgründung 1948 (Entscheidung von Pascal vom 24. Dezember 2026)

Abschnitt Chroniken, letzter Absatz, anfügen „Zum Start sind die Chroniken seit 1948 vorbefüllt, nach echtem Vorbild mit erfundenen Namen. Enthalten sind alle Regierungen mit Koalition, Dauer und Ende, alle Wahlen seit 1949 mit Sitzen und Beteiligung, alle Präsidenten und Ministerpräsidenten und die Geschichte der Startparteien.“ Daten in daten/chronik_vor_2015.json, dort stehen auch die Namen der früheren Parteien und Politiker mit echtem Gegenstück. Die kleinen arabischen Listen bis 1977 sind zusammengefasst. Das Spiel liest die Datei noch nicht, sie wirkt auf keine Rechnung.

## 421 Porträts und Aussehen des eigenen Chefs (Entscheidung von Pascal vom 24. Dezember 2026)

Tab Bildschirme, Gründungsfenster, anfügen „Aussehen des Chefs einstellbar, Geschlecht, Hautfarbe, Frisur, Haarfarbe, Bart, Brille, Kopfbedeckung und Kleidung, dazu ein Knopf Zufällig“. Neuer Bildschirm Aussehen einstellen, auch aus dem Editor erreichbar.

Porträts der Politiker entstehen aus denselben Teilen, je Politiker immer gleich. Ultraorthodoxe Männer tragen Hut, langen Bart, Schläfenlocken und schwarzen Anzug, nationalreligiöse Männer eine gehäkelte Kippa. Alter und Parteifarbe zählen mit. Das Aussehen hat keine Wirkung im Spiel.

## 422 Kopfbedeckung bei Politikerinnen (Hinweis von Pascal vom 24. Dezember 2026, ergänzt 421)

Tab Bildschirme, Porträts, anfügen „Nationalreligiöse Politikerinnen tragen je nach Anteil ein hinten gebundenes Tuch (kompromisslos), ein Haarband (prinzipientreu) oder nichts (pragmatisch), arabische Politikerinnen der Partei Shura einen Hidschab. Ultraorthodoxe Politikerinnen gibt es nicht (siehe Namen und Frauenanteil). Beim eigenen Chef ist alles frei wählbar.“ Zuordnung nach Anteil Ü, das Spiel kennt keinen Familienstand.

## 423 Parteizentrale zeigt die Auslastung statt der Rechnung (Hinweis von Pascal vom 24. Dezember 2026)

Abschnitt Gebäude, Für alle Gebäude, Zeile Anzeige, Text ersetzen durch „das Gebäudefenster zeigt bei der Parteizentrale die Auslastung in Prozent (Größe durch Kapazität der Stufe), in einem Satz die Folge für die Werbung und die Auslastung nach Ausbau und nach Abstufen. Die Größe rechnet weiter mit den Anhängern der letzten eigenen Umfrage und den Mitgliedern, ihre Bestandteile werden nicht angezeigt. Der Computer rechnet genauso mit seiner letzten Umfrage“. Tab Bildschirme, Zeile Gebäude, „Größe der Partei aus den Anhängern … Obergrenze der Mitglieder“ entsprechend kürzen. Die Obergrenze der Mitglieder steht im Bildschirm Mitglieder.

Regel und Werte bleiben gleich. Beispiel im Entwurf, Größe 525.000 bei Stufe 4 bis 500.000 ist 105 %, Werbung mal Wurzel aus 500 durch 525, also etwa 2 % schwächer. Stufe 5 ergibt 53 %, Stufe 3 191 %.

## 424 Letzte Bildschirme (24. Dezember 2026)

Tab Bildschirme. Neue Zeilen. „Lage des Landes | Wachstum, Arbeitslosigkeit, Inflation, Defizit, Staatsschulden, Leitzins mit Verlauf seit Spielstart, Ausgaben, Einnahmen, Bonität, Bedrohung je Einheit als Farbe, Anteile der Milieus, je Region Wohnpreis und Sicherheitslage als Farbe.“ „Kalender | alle festen Termine nach Jahren mit Verweis auf den Bildschirm, dazu die eigenen Bauten und Umfragen mit Ende. Filter nach Art.“ „Wahlkampf einer gemeinsamen Liste | wie Wahlkampf, dazu je Buchung der Anteil jeder Partei, die Konten der Partner und wer plant.“ „Wahlkampf in den Städten | ab 14 Wochen vor der Kommunalwahl, Stadt statt Region, Preis nach Anteil der Wahlberechtigten.“ Parteizentrale, anfügen „Hat die Partei einen Rat, steht dort, was er bestimmt, und der Knopf Rat ablegen.“ Milieus, anfügen „die Flügel mit ihrem Anteil.“
Jede Partei bekommt ein eigenes, einfaches Logo in ihrer Farbe, jedes Ressort ein Zeichen. Alle sind selbst gezeichnet und keinem echten Logo nachgemacht (uebergabe/bildschirme/generator/logos.py auf main).

## 425 Monatsgeld nur für Sitze in der Knesset (Entscheidung von Pascal vom 25. Dezember 2026)

Tabelle Parteienfinanzierung, Zeile Wahlkampfgeld nach der Wahl, suchen „genauso, Monatsgeld pro Sitz, auch für Stadträte“, ersetzen „genauso, Monatsgeld pro Sitz in der Knesset. Sitze in Stadträten bringen kein Monatsgeld, nur das Wahlkampfgeld nach der Kommunalwahl“.

Zeile laufende Ausgaben, suchen „1,6 mal das Monatsgeld des Jahres aus Knesset und Stadträten“, ersetzen „1,6 mal das Monatsgeld des Jahres“.

Code in kern/finanzen.py, alt mit KT_AN=ratsgeld nur zum Vergleichen.

## 426 Misstrauensvotum des Computers (Entscheidung von Pascal vom 25. Dezember 2026)

Kein neuer Doc-Text, der Code folgt jetzt der Zeile Alternativregierung mit 417. Zwei Fehler. Der Computer durfte es nur ohne Mehrheit der Regierung versuchen, jetzt auch, wenn ein Partner auf Stufe 3 steht. Und der Ministerpräsident verhandelte bei jedem Versuch der Opposition mit, meist zuerst. Fand er eine Koalition, galt der Versuch als gescheitert, ohne dass der Oppositionsführer verhandelt hatte. Jetzt verhandelt der Oppositionsführer allein, wie beim Spieler. Das gilt auch bei Regierungen ohne Mehrheit.

Dazu gilt die Regel aus 98 (wer die Regierung gleich wieder sprengen würde, weil er Neuwahlen will, tritt nicht ein) jetzt auch beim Misstrauensvotum, für Computer und Spieler. Ohne sie holte die Opposition in einem Testlauf dieselbe Partei, die gerade für Neuwahlen gegangen war, und das Land hatte 2025 vier Ministerpräsidenten in acht Wochen.

Code in kern/koalition.py, Test tests/test_sturz.py, aus mit KT_AUS=misstrauen_stufe3 und KT_AUS=nur_opposition.

## 427 Spielstart und Gründung (Wünsche von Pascal vom 25. Dezember 2026)

Tab Bildschirme, Bildschirm zum Spielstart, anfügen „Jede Partei zeigt ihre Einordnung (links, Mitte links, Mitte, Mitte rechts, rechts nach der Achse Sicherheit, dazu säkular oder religiös, wenn sie dort bei höchstens −40 oder mindestens 40 steht) und ihre Zielmilieus. Für die gewählte Partei stehen alle 5 Achsen daneben.“ Die Grenzen (±15, 40 und −50) sind nur Anzeige (S).

Bildschirm Gründung, anfügen „Name würfeln und Auf Hebräisch, der Übersetzer arbeitet mit einem Wörterbuch ohne Internet. Fehlt ein Wort, sagt er welches.“

421 ergänzen, Politiker tragen normale Kleidung statt der Parteifarbe.

## 428 Brückenpartei (Entscheidung von Pascal vom 25. Dezember 2026)

Tabelle Parteitypen, Zeile Brücke, suchen „bis 4 mit Verhältnis 0 zueinander“, ersetzen „bis 4, kein Paar ist verfeindet und mindestens ein Paar steht bei 0“.

Abschnitt Parteitypen, Zeile Brücke, suchen „liegen ihre Zielmilieus bei 0 zueinander“, ersetzen „ergeben ihre Zielmilieus eine Brücke (kein Paar verfeindet, mindestens ein Paar bei 0)“. Reihenfolge beim Neubestimmen, Stufe 3, suchen „Zielmilieus stehen bei 0 zueinander“, ersetzen „kein Paar der Zielmilieus ist verfeindet, mindestens ein Paar steht bei 0“. Eigene Partei des Spielers, Zeile Typ, suchen „Brücke bis 4, die bei 0 zueinander stehen“, ersetzen „Brücke bis 4, kein Paar verfeindet und mindestens eins bei 0“.

Gilt für Spieler, Computer und Editor gleich. Grund, vorher waren gerade die Milieus verboten, die zwei andere verbinden, und mehr als 3 gingen nie. Code kern/parteien.py (bruecke), alt mit KT_AUS=bruecke_neu, Test tests/test_bruecke.py.

## 429 Milieus an den Achsen im Bildschirm Gründung (Wunsch von Pascal vom 25. Dezember 2026)

Bildschirm Gründung, anfügen „Unter jeder Achse steht für jedes gewählte Milieu seine Spanne, ob die eigene Position darin liegt, und ob die Achse für das Milieu Kern-, Neben- oder Randachse ist.“

## 430 Name und Aussehen der eigenen Figur (Wunsch von Pascal vom 25. Dezember 2026)

Bildschirm Gründung, anfügen „Der Name der Chefin oder des Chefs lässt sich würfeln, er passt zu Milieu und Geschlecht und kommt aus denselben Listen wie die neuen Politiker im Spiel.“

Bildschirm Aussehen, anfügen „Krawatte (ohne oder eine von neun Farben) und Farbe der Kopfbedeckung sind einstellbar. Der Hut mit Schläfenlocken bleibt schwarz.“

Vorschlag, noch nicht bestätigt, für ultraorthodoxe Frauen gelten die Vornamen der Traditionellen, weil die Liste der Ultraorthodoxen keine Frauennamen hat. Code oberflaeche/namen.py (person_wuerfeln), Test tests/test_oberflaeche_namen.py.

## 431 Listen sortieren und Profil öffnen (Wunsch von Pascal vom 25. Dezember 2026)

Alle Bildschirme, anfügen „Jede Liste lässt sich über ihre Spaltenköpfe sortieren. Lange Listen haben dazu Auswahlfelder, etwa Partei und Typ beim Anwerben. Ein Politiker öffnet sich über Name, Bild oder Zeile, vom Profil führt ein Knopf zurück zur vorigen Seite.“

## 432 Wahlkampf bis zur Wahl buchen, Wochenplan (Wunsch von Pascal vom 25. Dezember 2026)

Bildschirm Wahlkampf, anfügen „Die Dauer reicht bis zum Wahltag. Flyer, Plakate und Großveranstaltungen gehen für eine Region oder das ganze Land, Internet für ein Milieu oder alle. Bei Großveranstaltungen wählt man die Zahl je Region. Ein Wochenplan zeigt je Aktion, in welcher Woche sie gelaufen ist, läuft, geplant oder ausgefallen ist, dazu die Kosten je Woche. In der Liste der Städte steht der Wahltag jeder Stadt.“ Das Konzept sah Ziel und Dauer schon so vor, das Fenster bot nur 4 Wochen landesweit an. Kalender, bei Wahlen je Bezirk stehen die Städte dabei.

## 433 Umfragen zeigen ihr Ergebnis (Fehler, gemeldet von Pascal am 25. Dezember 2026)

Bildschirm Umfragen, anfügen „Das Ergebnis steht sofort neben der Bestellung, mit dem Unterschied zur letzten gleichen Umfrage. Alle eigenen Umfragen stehen in einer Liste und lassen sich wieder öffnen.“ Vorher blieb die Umfrage zu einem Gesetz leer, eine Wahlabsicht für eine Region ließ den Bildschirm abstürzen, und die Werte einer Umfrage im Detail fehlten. Der Messfehler steht jetzt wie im Abschnitt Umfragen (bei 1.000 Befragten ±4 statt ±2).

## 434 Gruppen der Partei vor dem ersten Wochenwechsel (Fehler, gemeldet von Pascal am 25. Dezember 2026)

Kein Text im Doc. Bis zum ersten Wochenwechsel rechnete die Parteizentrale einer neuen Partei mit den Zielmilieus statt mit den 100 Gründern. Die Ausgabengrenze im Wahlkampf wurde mit jeder Buchung kleiner angezeigt. Beides behoben, die Rechnung ohne Spieler ist gleich geblieben.

## 435 Bildschirm Parteien (Wunsch von Pascal vom 25. Dezember 2026)

Neuer Menüpunkt unter Knesset und Regierung, Text „Alle Parteien mit Chef, Einordnung, Typ, Zielmilieus, Sitzen, Umfrage, Seite und Verhältnis zur eigenen Partei. Ein Klick auf eine Partei zeigt ihre Seite, dort stehen zusätzlich die Gesetze, die ihr am wichtigsten sind, mit dem gewünschten Stand, und ihr Verhältnis zu den anderen Parteien. Auch in anderen Listen führt der Name einer Partei dorthin.“

## 436 Mitglieder ohne Rundungsfehler (Fehler, gemeldet von Pascal am 25. Dezember 2026)

Kein Text im Doc. Mitglieder nach Milieu und Anteil ergeben zusammen immer genau die Zeile und die Gesamtzahl, die Anteile der Gruppen in der Parteizentrale immer 100 %.

## 437 Wahlabend (Fehler und Wunsch von Pascal vom 25. Dezember 2026)

Bildschirm Wahlabend, Text „Ergebnis je Liste mit Gewinn und Verlust, Wahlbeteiligung je Gruppe, neue Sitzverteilung“, anfügen „Er kommt gleich nach der Zählung und vor der ersten Verhandlung. Zuerst zeigen drei Institute um 22 Uhr ihre Prognosen, dann läuft die Auszählung in neun Schritten bis zum Morgen, am Ende stehen die eigenen Sitze, die Lager mit der Marke von 61 Sitzen und die Listen, die an der Sperrklausel gescheitert sind. Prognosen und Zwischenstände sind nur Anzeige. Jeder Teil lässt sich überspringen.“ Vorher kam die erste Verhandlungsfrage dazwischen, das Ergebnis erschien erst nach der Regierungsbildung, auch in der Statistik. Stimmenanteile stehen jetzt überall als Anteil an allen gültigen Stimmen.

## 438 Gleicher Parteiname im nächsten Spiel (Fehler, gefunden am 25. Dezember 2026)

Kein Text im Doc. Der Name der eigenen Partei galt nach einem Spiel als vergeben, bis das Programm neu gestartet wurde. Behoben.

## 439 Vorschuss 2015 (Fehler, gefunden am 25. Dezember 2026)

Kein neuer Text, der Code folgt jetzt der Zeile Startkonto 2015 („Den Vorschuss gibt es für diese erste Wahl nicht, das Startgeld ersetzt ihn“). Er wurde trotzdem ausgezahlt, zusammen 113 Millionen Schekel. Jetzt wird er nur vom Wahlkampfgeld abgezogen wie bei jeder Wahl. Alt mit KT_AUS=start_vorschuss.

## 440 Internetwerbung und Unterhalt (Entscheidung von Pascal vom 25. Dezember 2026, Zahlen S)

Tabelle Werbearten, Zeile Internet, suchen „2,8 Millionen Schekel mal Anteil des Milieus an den Wahlberechtigten, von etwa 35.000 bei den Drusen bis 740.000 bei den Traditionellen“, ersetzen „500.000 Schekel mal Anteil des Milieus an den Wahlberechtigten, von etwa 6.000 bei den Drusen bis 130.000 bei den Traditionellen“. Vorbild, Netanyahu gab in der letzten Woche vor der Wahl im September 2019 rund 500.000 Schekel für Facebook aus (Jerusalem Post).

Tabelle Parteizentrale, Unterhalt je Woche, Stufe 2 bis 6, suchen „46.000“, „76.000“, „129.000“, „247.000“, „430.000“, ersetzen „61.000“, „101.000“, „172.000“, „329.000“, „573.000“. Zeile Kosten, suchen „etwa 60 % der laufenden Einnahmen“, ersetzen „etwa 80 % der laufenden Einnahmen“. Zeile Computer, suchen „mehr als 80 % seiner laufenden Einnahmen“, ersetzen „mehr als 95 % seiner laufenden Einnahmen“. Grund, was in vier Jahren übrig bleibt, soll ungefähr die nächste Wahl bezahlen.

Gemessen, alle Parteien zusammen. Ende 2018 vorher 513 bis 546 Millionen, jetzt 205 bis 336. Ende 2022 vorher 135 bis 764, jetzt 248 bis 343. Die Startwahl bleibt auf den Sitz gleich, weil der Computer das gesparte Geld in Großveranstaltungen steckt. Großlauf steht aus.

## 441 Schwierigkeit bei der Gründung (Entscheidung von Pascal vom 25. Dezember 2026)

Eigene Partei des Spielers, Zeile Chef, suchen „niedrig 30, mittel 50 oder hoch 70 (S). Die Beliebtheit wird wie bei Quereinsteigern zwischen 45 und 65 gewürfelt“, ersetzen „niedrig 35, mittel 45 oder hoch 55 (S). Die Beliebtheit ist immer 50“. Bildschirm Gründungsfenster, suchen „(30, 50 oder 70)“, ersetzen „(35, 45 oder 55)“. Gemessen an drei Parteien, schwer 0 Sitze, mittel 0 bis 6, leicht 4 bis 8, jeweils mit wenig Werbung. Bei 65 kam eine Partei mit den Traditionellen als Zielmilieu auf 15 Sitze, und der Likud fiel auf 18. Eine Klientelpartei nur für Russischsprachige kommt gegen Yisrael Beiteinu auf keiner Stufe über die Sperrklausel.

## 442 Tutorial (Wunsch von Pascal vom 25. Dezember 2026)

Bildschirm Spielstart, anfügen „Tutorial an oder aus“. Optionen ebenso. Rahmen, anfügen „Das Tutorial führt in 25 Schritten durch alle Bildschirme und erklärt Ereignisse, wenn sie zum ersten Mal auftauchen, etwa gemeinsame Listen, Stimmteilungsabkommen, Sondierung und Koalitionsverhandlungen. Das Fragezeichen oben zeigt die Erklärung zum offenen Bildschirm jederzeit.“ Texte in oberflaeche/web/tutorial.js, deutsch und englisch.

## 443 Neue Partner bei unbesetzten Ressorts (Fehler, gefunden am 25. Dezember 2026)

Kein Text im Doc. Waren nach dem Austritt eines Partners Ressorts unbesetzt, brach die Vorschau beim Erweitern der Koalition ab. Behoben.

## 444 Mehr über die Parteien beim Übernehmen (Pascal, 25. Dezember 2026)

Bildschirm Spielstart, bei „Partei übernehmen“ anfügen „Jede Partei zeigt ihre Sitze in der 19. Knesset, ob sie in der Übergangsregierung oder in der Opposition ist, ihre Minister, den Ministerpräsidenten oder Oppositionsführer und mit wem sie eine gemeinsame Liste hat“. Bildschirm Parteien, anfügen „Listenpartner“, die Seite einer Partei zeigt ihre Ämter und Listenpartner. Zeigt die Umfrage nur die gemeinsame Liste, steht das dabei.

## 445 Milieus nach Regionen (Pascal, 25. Dezember 2026)

Bildschirm Karte, anfügen „Jede Region zeigt die Anteile der Milieus, und die Karte lässt sich nach dem Anteil eines Milieus färben“. Bildschirm Milieus, anfügen „Tabelle, in welchen Regionen das Milieu lebt, mit Anteil an der Region und Zahl der Wahlberechtigten“.

## 446 Gemeinsame Listen deutlich zeigen (Pascal, 25. Dezember 2026)

Rahmen, anfügen „Steht irgendwo eine gemeinsame Liste (Umfragen, Wahlabend, Karte, Archiv, Stimmteilung), trägt sie das Zeichen Liste und dahinter ihre Parteien“. Bildschirm Parteien, anfügen „oben eine Tabelle der gemeinsamen Listen mit Name, Parteien und Umfrage“.

## 447 Parteinamen überall anklickbar (Pascal, 25. Dezember 2026)

Rahmen, anfügen „Jeder Parteiname lässt sich anklicken, auch mitten im Text. In Verhandlungen und Ereignissen öffnet sich die Partei in einem Fenster darüber, damit Eingaben erhalten bleiben“.

## 448 Zielmilieus der Personenpartei im Gründungsfenster (Fehler, Pascal, 25. Dezember 2026)

Kein Text im Doc. Das Fenster zeigte nach einer eigenen, ungenauen Rechnung andere Zielmilieus als der Kern sie setzt, die Drusen nie. Jetzt gilt dieselbe Regel (Doc Personenpartei).

## 449 Partei des Bürgermeisters auf der Karte (Pascal, 25. Dezember 2026)

Bildschirm Karte, anfügen „Die Partei des Bürgermeisters steht bei der Region und in der Tabelle der Regionen direkt bei seinem Namen“. Vorher stand neben ihm nur die stärkste Liste der Region.

## 450 Gegenangebot als Paket (Pascal, 25. Dezember 2026)

Ablauf der Regierungsbildung, Zeile Partner, ersetzen „Beim Gegenangebot wählt er, was er verlangt, also Wunschressort, Koalitionsgesetz oder mehr Gewicht“ durch „Beim Gegenangebot stellt er ein Paket zusammen, beliebig viele Ressorts, Koalitionsgesetz und Rotation. Der Verhandler nimmt es ganz oder gar nicht. Nach einem Nein liegt das vorige Angebot noch einmal vor ihm“.
Pokern, Zeile Entscheidung des Computers, anfügen „Beim Paket eines Spielers gibt er nach, solange ihm diese Koalition mal der Chance, dass die übrigen mitmachen, mehr wert ist als seine beste ohne den Spieler mal deren Chance“. Zwischen Computerparteien bleibt es bei Entscheidung 224.
Fehler behoben. Pokerte in derselben Runde ein anderer Partner, ging das Gegenangebot des Spielers verloren. Bei Koalitionen mit Tolerierern scheiterte der Versuch sofort, wenn es abgelehnt wurde. Der Groll fürs Pokern gilt jetzt auch für den Spieler (stand schon im Doc).

## 451 Zielmilieus selbst wählen und wechseln (Entscheidung von Pascal, 25. Dezember 2026)

Eigene Partei des Spielers, Zeile Typ, ersetzen „bei Personen folgen sie aus dem Chef (siehe Parteitypen)“ durch „bei Personen gehört das Milieu des Chefs immer dazu, bis zu drei weitere wählt der Spieler aus denen, die nicht verfeindet sind. Vorgeschlagen werden die, die aus dem Chef folgen (siehe Parteitypen)“.
Parteitypen, neue Zeile „Wechsel durch den Spieler | in der Parteizentrale, jederzeit. Obergrenze nach dem Typ, verfeindete Milieus gehen nicht zusammen, bei der Personenpartei bleibt das Milieu des Chefs. Wer wegfällt, bekommt 15 Groll, und jedes gewechselte Milieu ist 8 Jahre gesperrt, beides wie beim Druck der Mitglieder“.
Wechselt der Chef einer Personenpartei, folgen die Zielmilieus wie bisher aus dem neuen, der Spieler bekommt jetzt eine Meldung.

## 452 Einordnung der Parteien (Meldung von Pascal, 25. Dezember 2026)

Tab Bildschirme, Bildschirm zum Spielstart, ersetzen „Jede Partei zeigt ihre Einordnung (links, Mitte links, Mitte, Mitte rechts, rechts nach der Achse Sicherheit, dazu säkular oder religiös, wenn sie dort bei höchstens −40 oder mindestens 40 steht)“ durch „Jede Partei zeigt ihre Einordnung, der Schnitt aus Sicherheit, Nation und Freiheit (Mitte bis 15, Mitte links und Mitte rechts bis 30, links und rechts bis 75, darüber weit links und weit rechts). Dazu säkular unter −10 und religiös über 40 auf der Achse Religion, das sind die Enden der Spanne der Traditionellen“.
Reine Anzeige, die Rechnung nutzt diese Wörter nicht. Vorher stand Shas (Sicherheit +40) genau auf der Grenze zu rechts und UTJ (+30) darunter. Die Positionen sind unverändert.

## 453 Änderungsrunde nach dem Probespiel (Pascal, 25. und 26. Dezember 2026)

Wahlkampf buchen. Werbeart, Region, Milieu, Dauer und Zahl der Veranstaltungen bleiben nach dem Buchen stehen, für die Partei, die gemeinsame Liste und die Städte. Gibt es die Dauer nicht mehr, gilt die längste.
Bildschirm Milieus. Flügel, Spannen und Wichtigkeit der Achsen zeigt nur noch die eigene Umfrage im Detail, mit Datum und Messfehler. Offen bleiben Größe, Regionen, Kennzahlen, Verhältnisse und Kerninteressen. Tabelle Umfragen, Zeile Milieu im Detail, ergänzen „Anteile der Flügel“ und bei „wichtigste Themen“ ergänzen „nur die aktuellen Themen, die beim Milieu Kerninteresse, Kernachse oder Nebenachse sind, mit der Richtung, die es will“. Die Zufriedenheit der Lebenslagen heißt „im ganzen Land“.
Thema der Partei. Auswahl nach Ressort, mit eigener Haltung, Kerninteressen, eigener Umfrage zum Gesetz und dem Tag, ab dem es wirkt. Ein Gesetz, bei dem die Partei neutral ist, kann kein Thema werden.
Koalitionsgesetz. Der Verhandler kann für seine Partei jedes Gesetz nehmen, zu dem sie eine Haltung hat, wie beim Gegenangebot. Neutrale stehen grau dabei, Themen aus dem Wahlkampf oben.
Sondierung, Anzeige. Oben lässt sich jede Partei insgesamt mit ja, nein oder je nach Koalition markieren, nein geht vor. In Sondierung und Verhandlung steht je Partner, wie viele Sitze ohne ihn fehlen.
Politiker und Anwerben. Spalten Milieu und Heimat, Filter nach Partei, Milieu, Heimat, Typ und Amt.
Sondierung, neue Regel (Entscheidung von Pascal). Sagt genau ein Partner nein, prüft der Verhandler einen Tausch. Der Partner bekommt sein wichtigstes Ressort, der bisherige Inhaber dafür das, was ihm vom Partner am wichtigsten ist. Das wichtigste Ressort des Verhandlers und Bedingungen anderer bleiben. Sagen danach alle ja, gilt die Koalition als möglich, und das Standardangebot nennt beide Ressorts. Schalter KT_AUS=ressort_tausch. Anlass, der Likud holte Kulanu zu Awoda, Hatnua und der Spielerpartei dazu, obwohl 63 Sitze ohne sie reichten. Gemessen, Regierung 2015 in 11 von 11 Paaren gleich, der ganze Verlauf in 9 von 11 gleich, abdruck 60 gleich. In Pascals Spielstand verhandelt der Likud jetzt zuerst zu dritt. Mit den gespeicherten verdeckten Werten scheitert das knapp an der ZU (0,7 und −1,1), danach kommt Kulanu dazu. Mit neu gezogenen verdeckten Werten regieren in 8 von 12 Fällen die drei allein. Der große Verlaufstest steht aus.
Arcade. Eine Kandidatur lässt sich auch in den Restregionen versprechen, und der Spieler wählt dort seinen Kandidaten. Bekommt die Partei den Vorsitz des Regionalrats, geht er an den, der die Liste angeführt hat, sonst an den Stärksten vor Ort. Der amtierende Vorsitz tritt wieder an, wenn der Spieler niemand anderen wählt.

## 454 Gemeinsame Liste bei der Gründung (Pascal, 26. Dezember 2026)

Eigene Partei des Spielers. Die Partei gilt als Ende November 2014 gegründet. Vor der ersten Woche kann sie sich einer Liste anschließen oder mit einer Partei eine neue bilden, mit oder ohne gemeinsame Fraktion. Es gelten die Summen des Ereignisses Listen ohne verdeckten Wert und ohne Zugeständnisse, jede Partei der Liste muss ja sagen. Der Schlüssel folgt der Stärke beim Abschluss, beide Seiten bekommen +10 im Gedächtnis. Den Wahlkampf der Liste plant wie immer der Spieler. Ohne Antwort tritt die Partei allein an.

## 455 Wer den heutigen Stand will, stimmt gegen Änderungen (Fund von Pascal, 26. Dezember 2026)

Kein neuer Doc-Text, Berichtigung nach Farben der Partner („Für jede Stufe, die das Gesetz von ihrer Wunschstufe wegführt“) und Schritt 7 („eine Partei stimmt für einen Schritt in Richtung ihrer Wunschstufe“). Der Code behandelte eine Partei, deren Wunschstufe der heutige Stand ist, wie eine, der das Gesetz egal ist. Partner stimmten dann zu, die Opposition enthielt sich. Betroffen waren 33 von 40 Gesetzen mit Stufen. Egal bleibt ein Gesetz bei Haltung o aus der Tabelle der Kerninteressen, bei Beträgen und auf Randachsen. Wer ein Kerninteresse gewonnen hat, stimmt gegen die Rücknahme. Bei zwei Achsen zählen die, auf denen der Schritt von der Position wegführt. Gilt für Abstimmung, Vorschau, Zustimmung der Ressorts und Wert der Ressorts. Schalter KT_AUS=stand_halten, damit ist der Verlauf Zeichen für Zeichen der alte.
Gemessen, 9 Paare über 8 Jahre. Regierung 2015 in allen gleich verteilt, beschlossene Gesetze 44,2 zu 42,2, Regierungen je Lauf 5,6 zu 6,9, Wahlen 3,4 zu 4,0. Der große Verlaufstest steht aus. tests/abdruck.json ist neu geschrieben, weil die Rechnung sich gewollt ändert.
Gesetzesfenster. Grund „will, dass es bleibt“ und „schlechtes Verhältnis zur Regierung“. Ausland und Sicherheit zeigt jede rote Linie, auch gemeinsamer Staat, Friedensverhandlungen und Atomabkommen, bei Hamas, Hisbollah, Iran und Judäa und Samaria als Bedrohung. Jedes Gesetz hat oben ein, zwei Sätze Erklärung und was dafür und dagegen heißt (oberflaeche/gesetz_text.py).

## 456 Name der gemeinsamen Liste (Pascal, 26. Dezember 2026)

Gemeinsame Listen, neue Zeile „Liste eines Spielers | bildet ein Spieler eine neue Liste, nennt er sie selbst, der Name nach den Regeln oben steht als Vorschlag da. Tritt er einer Liste bei, die schon einen Namen hat, behält sie ihn“. Vergebene Namen gehen nicht. Der Wahlkampf der Liste aus 454 läuft ab der ersten Woche.

## 457 Bildschirm Regierungsbildung (26. Dezember 2026)

Kein Doc-Text. Der Bildschirm zeigte „alle ja“ nach dem Beziehungswert zum Regierungsbildner statt nach der Sondierung. Jetzt stehen dort die echten Markierungen, dazu die voraussichtlichen Empfehlungen mit Partei. Scheitert die Bildung, steht dort der Termin der Neuwahl.

## 458 Sitze der Liste aus 454 bei der ersten Regierungsbildung (Fehler aus v10)

Die Zählung nach der ersten Wahl kannte die neue Liste nicht, ihre Sitze fehlten bei der Bildung (Spielstand HaDerech, 19 Sitze, 101 von 120). In diesem Stand gibt es auch mit allen Sitzen in 10 von 10 Wiederholungen Neuwahlen, die rechte Koalition mit 65 Sitzen scheitert am Wehrdienst für Ultraorthodoxe (Yisrael Beiteinu gegen Shas und UTJ, wie im Doc zum Prüffall 2015), die Union und Yesh Atid (Groll 67 gegen Netanyahu) sagen in der Sondierung nein. Jetzt wie nach dem Ereignis Listen. Fester Test test_startliste_sitze, alle möglichen Listen geben 120.

## 459 Kerninteressen nach dem Laden (Fehler, 26. Dezember 2026)

Kein Doc-Text. Das Wählermodell bekam die Haltung der Parteien zu den Kerninteressen erst beim Start eines neuen Spiels. Wer das Programm öffnete und einen Spielstand lud, rechnete mit der Tabelle von 2015, neue Parteien mit 0. Jetzt steht die Verbindung ab dem Start des Programms. Ein Vergleich aller Modulwerte nach dem Laden mit und ohne vorheriges neues Spiel zeigt sonst keinen Unterschied, der in die Rechnung geht. Fester Test test_kerninteressen_nach_laden.

## 460 Partei für ein unvertretenes Milieu (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text, Berichtigung nach Kandidaten aus dem Milieu („Gründet sich eine Partei für das Milieu, fällt die Regel von selbst weg“) und Neugründung aus einem unvertretenen Milieu. Der Bonus der Listen mit drusischen Kandidaten fiel erst nach der ersten Wahl weg, jetzt sofort. Die schnelle Bindung in den ersten zwei Wahlen bekommt auch die Partei eines Spielers. Schließt sich ein Spieler einer Liste an, behält sie ihren Kandidaten aus dem Milieu auch unter dem neuen Namen. Gilt in geladenen Spielständen ab der nächsten Woche.
Gemessen am Spielstand HaShaar, bei den Drusen 10 % am 19. Januar, danach 29, 35 und Anfang März 36 %, vor Awoda mit 23 %. Spiele ohne Spieler bleiben gleich (abdruck 60 und 260).

## 461 Regierungsbildung über Wochen (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text, Umsetzung nach Ablauf der Regierungsbildung („Versuche nacheinander, alle 2 Wochen einer“). Mit einem Spieler laufen in der Wahlwoche Sondierung, Empfehlungen und Auftrag, danach alle 2 Wochen ein Versuch, höchstens sechs. Jeder gescheiterte Versuch steht in den Nachrichten, mit der Koalition und wer nein gesagt hat. Fragen kommen in der Woche ihres Versuchs. Verdeckte Werte und versuchte Angebote bleiben über die Wochen, die Bewertung rechnet mit dem Stand der Woche. Dazwischen führt die alte Regierung die Geschäfte.
Ergänzung (Vorschlag). Findet der Beauftragte niemanden mehr, gibt er den Auftrag zurück, und der nächste Kandidat bekommt ihn. Ein Spieler als Verhandler hat seine Versuche einmal, danach gehen nur noch Minderheiten. Die Termine (Amtsantritt, Neuwahl) sind dieselben wie bisher. Gemessen an zwei Spielständen mit je 40 Wiederholungen, dieselbe Verteilung wie vorher (29 Regierungen zu 11 Neuwahlen, und 40 Neuwahlen). Ohne Spieler unverändert. Der Stand liegt in s.koalsuche. Fester Test test_bildung_ueber_wochen.

## 462 Mehrere Partner je Runde beim Ereignis Listen (Pascal, 26. Dezember 2026)

Ablauf beim Ereignis Listen, Ergänzung „Sagt ein Partner dem Spieler zu, kann er in derselben Runde weitere einladen. Gefragt wird dann nach der ganzen Liste, auch die neuen Mitglieder stimmen mit ab“. Platzt der erste Partner in der Runde, gelten auch die späteren Zusagen nicht. Parteien, die nie auf eine Liste gehen, stehen grau mit dem Grund da.

## 463 Mehrere Wochen am Stück (Pascal, 26. Dezember 2026)

Kein Doc-Text. Knopf „Mehrere Wochen“ mit 4, 12, 26 oder 52 Wochen, nur bei einem Spieler. Hält an bei jeder neuen Frage, bei Wahlen, beim Beginn eines Wahlkampfs und bei jedem Schritt der Regierungsbildung, dazu von Hand.

## 464 Kommunale Bündnisse mit bis zu drei Parteien (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text. Die Rechnung ließ für Spieler schon drei Parteien zu, der Bildschirm nur eine zweite. Die beiden Partner müssen jetzt auch zueinander passen, wie bei den Computerparteien.

## 465 Meldung zum Beginn des Wahlkampfs (Pascal, 26. Dezember 2026)

Kein Doc-Text. Nachricht und eigenes Fenster zum Beginn des Wahlkampfs für die Knesset und in den Städten, dazu ein Hinweis auf der Übersicht, solange der Wahlkampf in den Städten läuft. „regulär“ im Kopf fällt bei vorgezogenen Wahlen weg.

## 466 Angebot einer Ratskoalition (Pascal, 26. Dezember 2026)

Kein Doc-Text. Fraktionen aus mehreren Parteien hießen „?“. Das Fenster zeigt jetzt, worum es geht, die Sitze je Partei, die nötige Mehrheit und was ohne den Spieler fehlt. Rat und Karte zählen in der Ratskoalition jetzt auch die Sitze gemeinsamer Fraktionen mit (Karmel im Spielstand vom 7. März 2016, 16 statt 13). In den Regionen steht der Vorsitz im Regionalrat statt des Vize-Bürgermeisters, und die Karte zeigt die Ratskoalition. Geprüft Galiläa und Golan im selben Stand, Hadash 7, Ra'am 4, Balad 3 und Ta'al 2 sind 16 von 31 und damit die Mehrheit.

## 467 Kommunalwahlkampf auf gemeinsamer Liste, anklickbare Zeilen (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text. Wer zum Beginn des Wahlkampfs unter 1 % lag und keinen Sitz im Rat hatte, bekam keine Ausgabengrenze. Ein Spieler konnte dort trotzdem antreten, auch auf einer gemeinsamen Liste, durfte dann aber nicht werben. Jetzt hat er in jeder Stadt die Grenze einer neuen Liste. Läuft der Wahlkampf in einem Spielstand schon, kommt sie in der nächsten Woche dazu. Die Seite Städte zeigt Kandidatur, Liste mit Partnern, Grenze und Rest. Die Aussicht zählt die Sitze der Partner mit. „Listen zu den Kommunalwahlen“ zeigt außerhalb der Frage nur noch den Stand.
Führt eine Zeile an genau einen Ort, reicht ein Klick irgendwo in die Zeile. Die Kommunalwahl zeigt zuerst einen Ort der letzten Wahl statt immer Tel Aviv. Ohne Spieler unverändert (abdruck 60).

## 468 Bonus der führenden Parteien steigt im Wahlkampf (Pascal, 26. Dezember 2026)

Ersetzt „im Wahlkampf voll, zwischen den Wahlen nicht“. Der Bonus der Parteien mit den stärksten Bewerbern um das Amt des Ministerpräsidenten sprang mit dem ersten Tag des Wahlkampfs auf den vollen Wert (Spielstand vom 24. Dezember 2018, Likud von 26 auf 38 in einer Woche). Jetzt steigt er über die 14 Wochen gleichmäßig vom Wert zwischen den Wahlen auf den vollen Wert am Wahltag. Der Wert zwischen den Wahlen ist im Spiel 0. Am Wahltag gilt derselbe Bonus wie vorher. Der Wahlkampf 2015 bleibt voll wie bei der Eichung. Messschalter KT_AUS=bonus_rampe.
Gemessen mit 18 Startwerten bis Januar 2023, noch mit Rampe auch 2015. Damit kam 2015 in 7 statt 1 von 18 Läufen Likud mit der Zionistischen Union, deshalb gilt sie erst ab der nächsten Wahl. Umfragen des Likud vor dem Wahlkampf, in dessen ersten vier Wochen und kurz vor der Wahl 26,4, 31,5 und 33,2 vorher, 26,0, 26,2 und 34,4 mit Rampe. Wahlergebnis im Mittel 35,3 statt 32,5 Sitze, bei 18 Läufen kann das Zufall sein (469 allein liegt auch bei 34,4). Wahlen je Lauf 3,2 statt 3,6.

## 469 Herausforderung in Personenparteien (Pascal, 26. Dezember 2026)

Ändert Herausforderung des Vorsitzenden. In einer Personenpartei und in einer Partei mit Rat fordert niemand den Vorsitzenden heraus, die Partei ist seine. Wer führen will, gründet selbst, nach den Regeln der Neugründung im letzten Jahr vor der Wahl, sonst bleibt er ohne Forderung und ohne Groll daraus. Messschalter KT_AUS=person_ruhig.
Gemessen mit denselben 18 Startwerten. Austritte je Lauf 2,3 statt 8,4, Gründungen 1,7 statt 1,8, zwei gründeten, um selbst zu führen. Wahlen je Lauf 3,4 statt 3,6, die Regierung 2015 ist gleich.

## 470 Grund einer Herausforderung (Pascal, 26. Dezember 2026)

Kein Doc-Text. Die Nachricht nennt den Grund, aus dem der Herausforderer antritt.

## 471 Wer nach einem Angriff entschieden hat (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text. Eine Nachricht statt zwei. Setzt sich der Ministerpräsident gegen den Verteidigungsminister durch, steht er in der Nachricht. Nach Raketen aus Gaza oder dem Libanon heißt es „lässt es bei einer Waffenruhe“ statt „setzt auf Zurückhaltung“.

## 472 Kleinere Parteien gemeinsamer Fraktionen in der Regierungsbildung (Pascal, 26. Dezember 2026)

Ergänzt Regierungsbildung. Sagt eine gemeinsame Fraktion zu, prüft jede übrige Partei darin die Koalition nach denselben Werten für sich. Liegt sie unter der Schwelle für ein Nein (minus 15), nennt sie einen Preis, das Koalitionsgesetz oder ein Ressort, höchstens zwei Zugeständnisse. Der Verhandler zahlt, wenn er und die anderen Partner damit noch über ihrer Schwelle bleiben. Sonst kündigt die Partei die Fraktion und geht in die Opposition. Reicht es ohne sie nicht für 61 Sitze, scheitert der Versuch an ihr. Verhandelt ein Spieler, bekommt er den Preis als Frage. Führt ein Spieler eine Partei in der Fraktion, wird er wie bisher selbst gefragt. Erweiterung und Nachverhandlung sind unverändert.
Anlass war der Spielstand vom 24. Dezember 2018, Likud mit der Liste von Gantz und Lapid. Dort lässt sich Yesh Atid in allen Wiederholungen mit einem Gesetz und einem Ressort bezahlen. Messschalter KT_AUS=mitglied_preis. Fester Test test_mitglied_preis_als_verhandler.
Gemessen mit denselben 18 Startwerten. Sechsmal wurde bezahlt, dreimal kündigte eine Partei. Wahlen je Lauf 3,4 statt 3,6, Regierung 2015 gleich.

## 473 Sitze der Parteien hinter gemeinsamen Listen (Pascal, 26. Dezember 2026)

Kein Doc-Text. Umfragen und Wahlergebnis zeigen bei gemeinsamen Listen die Sitze je Partei, gerundet auf die Summe der Liste, und ob sie eine gemeinsame Fraktion bilden. Fester Test test_sitze_teilen.

## 474 Eigenes Fenster für Listen, Sondierung (Pascal, 26. Dezember 2026)

Kein Doc-Text. Ein Klick auf eine gemeinsame Liste öffnet ein Fenster mit ihren Parteien, Vorsitzenden, Sitzen und Umfragen, von dort geht es zur Partei. Die Sondierung zeigt die Parteien hinter jeder Fraktion und zuerst die Koalitionen, bei denen kein anderer nein sagt, dazu ob es ohne den Spieler reicht.

## 475 Offene Entscheidungen als Fenster (Pascal, 26. Dezember 2026)

Kein Doc-Text. Neue Fragen kommen nach der Woche als Fenster, ohne Antwort noch einmal, bevor die Frist endet. Bei Abstimmungen und Zustimmungen steht die Haltung der eigenen Partei mit Grund, die Stimme ohne Antwort und die erwartete Mehrheit.

## 476 Farben neuer Listen und Parteien (Pascal, 26. Dezember 2026)

Kein Doc-Text. Jede neue Liste oder Partei bekommt eine eigene Farbe, möglichst weit weg von den Farben, die gerade zu sehen sind. Sie bleibt im Spielstand.

## 477 Kopfzeile (Pascal, 26. Dezember 2026)

Kein Doc-Text. Lange Parteinamen werden gekürzt statt vom Knopf verdeckt.

Nachtrag zu 472. Verlässt eine Partei die Fraktion noch in der Wahlwoche, zeigten Chronik und Wahlergebnis die Sitze nach dem Austritt, es fehlten ihre Sitze zu den 120. Das Ergebnis der Wahl wird jetzt getrennt gemerkt (s.sitze_wahl).

## 478 Buchung im Wahlkampf der Städte (Fehler, 26. Dezember 2026)

Kein Doc-Text. Die Stadtauswahl der Kampagnenagentur überschrieb beim Buchen einer Aktion die gewählte Stadt, im Spielstand vom 10. April 2017 landeten Buchungen für die Jerusalemer Berge in Jerusalem. Ein Formular zählt jetzt nur seine eigenen Felder. Fester Test test_oberflaeche_stadtwerbung.

## 479 Sondierung höchstens einmal je Woche (Fehler, 26. Dezember 2026)

Kein neuer Doc-Text. Ein Spieler wurde in derselben Woche immer wieder nach denselben Koalitionen gefragt, weil die Rechnung zwischen Koalitionen mit Mehrheit und mit Tolerierung wechselt und die anderen Parteien dort verschieden antworten (Spielstand vom 18. November 2019, 11 Sondierungen in einer Woche, eine davon mit 475 Koalitionen). Jetzt gilt seine Antwort weiter. Nach der ersten Sondierung kommt höchstens eine je Woche, und nur für Koalitionen, zu denen alle anderen neu ja sagen und er noch nicht. Neue Koalitionen ohne eigene Antwort folgen aus seinen bisherigen, ja, wenn er mit jeder Partei darin schon in einer anderen regieren wollte. Verbindlich ist erst das Angebot. Fester Test test_sondierung_einmal, verschärft.

## 480 Sitze der Listenpartner in Umfragen (Fehler, 26. Dezember 2026)

Kein neuer Doc-Text. Umfragen teilten die Sitze einer gemeinsamen Liste nach den Sitzen der letzten Wahl, eine neue Partei stand deshalb fast auf 0 (Partei Gantz 1 Sitz in der Umfrage, 21 bei der Wahl). Jetzt gilt derselbe Listenschlüssel wie am Wahltag (listenereignis.sitze_in_liste), auch für Kosten gemeinsamer Listen und den Kreditrahmen. Fester Test test_sitze_der_listenpartner.

## 481 Fragezeichen bei unpassenden Partnern (Fehler, 26. Dezember 2026)

Kein Doc-Text. Bindet nicht der Rat, sondern ein Rabbiner die Partei, fehlte ihr Name. Fester Test test_unpassend_mit_namen.

## 482 PR-Aktionen der eigenen Partei (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text, die Regel stand schon da (PR-Aktionen unter Bekanntheit 60 nur in der Monatsbilanz, außer bei der eigenen Partei). Die Nachricht nennt die Bekanntheit vorher und nachher und ob auf dem Posten mehr geht. Fester Test test_pr_aktion_gemeldet.

## 483 Aus zwei Bietern und einem Partner wird eine Liste (Berichtigung, 26. Dezember 2026)

Ergänzt Ablauf beim Ereignis Listen, Zeile Versteigerung. Eine Liste zu dritt entsteht nur, wenn jede Partei zu jeder anderen passt. Vorher zählte nur die Summe, so kamen Yesh Atid und Zehut über die Partei von Gantz auf eine Liste (Spielstand vom 4. November 2019). Fester Test test_versteigerung_alle_passen.

## 484 Gemeinsame Listen bei Kommunalwahlen (Pascal, 26. Dezember 2026)

Ersetzt in „Gemeinsame Listen kommunal“ die Regel vom 1. Dezember 2026 (unter dem Anderthalbfachen der Hürde, Beziehungswert ab 20, höchstens 3 Parteien) und 464. Vor Ort läuft dieselbe Verhandlung wie vor einer Knessetwahl, für Computer und Spieler, ohne Grenze für die Zahl der Parteien. Drei Runden, Angebot, Ja, Nein oder Gegenangebot, dieselben Auslöser und Summen, mit oder ohne Fraktion. Anders sind nur vier Dinge.

- Hürde ist die des Rats, gerechnet wird mit der Umfrage vor Ort.
- Statt um den Ministerpräsidenten geht es um den Bürgermeister, in den Restregionen um den Vorsitz des Regionalrats. Ihn stellt die Partei an der Spitze der Liste, die Partner unterstützen ihn.
- Zugesagt wird statt eines Ministeramts der Vizeposten, Rotationen gibt es nicht.
- Ein Platz zählt nach der Größe des Rats.

Erstes Angebot sind die gemeinsamen Listen der letzten Wahl im Ort, dann die gemeinsamen Listen im Land. Wer allein keine Aussicht hat, verhandelt zuerst und verzichtet nur, wenn keine Liste zustande kommt. Wer kandidiert, steht seit der Frist für die Listen fest. Bricht der Bürgermeister die Zusage, gilt der Groll wie bei jeder gebrochenen Zusage, aber nur vor Ort.

Gemessen mit denselben 14 Startwerten über 230 Wochen, 224 Kommunalwahlen je Seite, vorher und nachher. Gemeinsame Listen haben 36 % der Sitze statt 3 %, meist zu zweit (434 von 627), höchstens zu viert. Je Rat 8,1 statt 9,4 Listen. Die Anteile der Parteien an allen Sitzen ändern sich um höchstens 1,2 Punkte (Shas 9,6 statt 10,8 %, Likud 22,5 statt 23,1 %), Bürgermeister fast gleich (Likud 6,4 statt 6,7 je Lauf, Yesh Atid 0,7 statt 0,3). Keine Ratskoalition in 41 statt 30 Fällen.

Fester Test test_kommunal_listen_verhandlung, test_vizeposten_zugesagt, test_oberflaeche_kommunallisten.

## 485 Nachbessern bei einer Versteigerung (26. Dezember 2026)

Kein neuer Doc-Text, die Regel stand schon da (Ablauf beim Ereignis Listen, Zeile Spieler) und fehlte im Code. Bis zu dreimal, kommunal genauso. Fester Test test_versteigerung_nachbessern.

## 486 Wer überboten hat (Pascal, 26. Dezember 2026)

Kein Doc-Text. Das Fenster der nächsten Runde und nach der letzten eine Nachricht nennen, wer den Partner bekommen hat und welche Liste daraus wurde.

## 487 Bürgermeisterkandidat oder Unterstützung (Pascal, 26. Dezember 2026)

Ergänzt Bürgermeisterwahl. Nach den Listen wird der Spieler gefragt. Ab 10 % in der Umfrage vor Ort stellt er einen eigenen Kandidaten oder unterstützt einen anderen, darunter kann er jemanden unterstützen oder niemanden. Für die Unterstützung kann er den Vizeposten verlangen. Der andere gibt ihn, wenn die Beziehung nicht negativ ist und der Zuwachs an Chance auf das Amt mal 50 mindestens so viel wert ist wie die Zusage (10 mal die Chance), dieselben Werte wie in der Verhandlung. Die Zusage gilt nur, wenn die Partei in den Rat kommt.

## 488 Kleinere Parteien gemeinsamer Fraktionen bei Erweiterung und Nachverhandlung (Pascal, 26. Dezember 2026)

Ergänzt 472, das jetzt auch hier gilt. Unter minus 15 nennt die Partei einen Preis, höchstens zwei Zugeständnisse, sonst geht sie allein in die Opposition, oder der Versuch scheitert, wenn es ohne sie nicht reicht. Führt der Spieler die Regierung, bekommt er den Preis als Frage. Ersetzt den Satz „Erweiterung und Nachverhandlung sind unverändert“ in 472 und 312 für neue Fraktionen. Fester Test test_mitglieder_bei_erweiterung.

## 489 Wahlkampf wird beim Buchen bezahlt (Pascal, 26. Dezember 2026)

Ersetzt für Spieler die wöchentliche Zahlung. Aktionen, Großveranstaltungen und Agentur kosten beim Buchen den ganzen Preis, Partner gemeinsamer Listen zahlen ihren Anteil gleich mit. Fehlt Geld, ist der Knopf gesperrt und nennt den Betrag. Einen Kredit nimmt das Spiel dafür nicht mehr von allein auf. Computerparteien planen weiter Woche für Woche, laufende Buchungen aus älteren Spielständen zahlen wöchentlich weiter. Fester Test test_wahlkampf_beim_buchen_bezahlt.

## 490 Nachricht je Ort zu den Listen (Pascal, 26. Dezember 2026)

Kein Doc-Text. Nach der Verhandlung steht je Ort in den Nachrichten und in der Tabelle der Städte, mit wem die Partei antritt, wer nicht dabei ist und warum, und ob danach eine Fraktion entsteht.

## 491 Eigenes Ergebnis nach Kommunalwahlen (Pascal, 26. Dezember 2026)

Kein Doc-Text. Tabelle oben auf der Seite Kommunalwahlen, die nach der Wahl von selbst aufgeht, und eine Nachricht je Ort. Stimmen, nötiger Anteil für einen Sitz, Sitze, vorher, Bürgermeister, bei gemeinsamen Listen Partner und Form, bei Verlusten, wer zugelegt hat.

## 492 Eigene Fraktion in der Sondierung (Pascal, 26. Dezember 2026)

Kein Doc-Text. Die Sondierung zeigt oben die eigene Fraktion mit ihren Parteien und Sitzen und den Anteil der eigenen Partei.

## 493 Fraktion für Listen ohne Fraktion zum Start (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text. Kommt die Liste aus Yachad und Otzma bei der Wahl 2015 in die Knesset, hatte sie keine Fraktion. Ihre Sitze fehlten in der Regierungsbildung und bei Abstimmungen (Spielstand vom 28. Dezember 2015, 116 von 120), und der Spieler wurde nie gefragt. Sie bekommt jetzt eine Fraktion wie jede andere Liste, in alten Spielständen beim Laden.

## 494 Fenster zu offenen Entscheidungen (Pascal, 26. Dezember 2026)

Berichtigung zu 475. Die Nummern der Fragen beginnen in jedem Spiel neu, die Oberfläche merkte sich die gezeigten aber über das Laden hinaus. Nach einem neuen oder geladenen Spiel blieb das Fenster deshalb aus. Dazu kommt es auch nach einer Woche, die eine andere Frage unterbrochen hat, und bei Abstimmungen noch einmal in der Woche davor.

## 495 Mindestalter für Haft in der Anzeige (Pascal, 26. Dezember 2026)

Kein neuer Doc-Text. Ein Schritt nach oben heißt ein niedrigeres Alter. Die Anzeige schrieb dort erhöhen statt senken, die Rechnung war richtig.

## 496 Anwerben ohne Angebot (Pascal, 26. Dezember 2026)

Kein Doc-Text. Die Meldung nannte immer die Zusage eines Amts, auch wenn keine gegeben wurde.

## 497 Stimme in einer gemeinsamen Fraktion

Kein neuer Doc-Text (Lücke 155). Ein Spieler, der seine Fraktion nicht führt, stimmt für seine Sitze selbst. Er wird jetzt auch gefragt, und in der Opposition zählt seine Antwort.

## 498 Lebenslauf der Politiker (Pascal, 26. Dezember 2026)

Kein Doc-Text. Nachwuchs aus derselben Woche und demselben Milieu hatte Einträge der anderen im Lebenslauf. Ministerämter, das Amt des Ministerpräsidenten und Bürgermeisterämter fehlten ganz, Ermittlungen standen als Platzhalter da. Jeder hat jetzt nur eigene Stationen, die Ämter stehen drin.

## 499 Drusen und Parteien, die gegen ihre Anliegen stehen (Pascal, 26. Dezember 2026)

Keine Sonderregel für Drusen. Ein Politiker geht nicht zu einer Partei, die gegen alle seine Anliegen steht.

## 500 Nahe Partner ohne Not (Pascal, 26. Dezember 2026)

Wer sicher reinkommt (Chance, an der Hürde zu scheitern, höchstens 0,2), nimmt nur Partner, die bei jedem Kernthema beider Seiten höchstens 25 Punkte entfernt sind. An der Hürde gilt wie bisher. Sicher ist eine Liste, wenn eine ihrer Parteien es auch allein wäre. In einer Versteigerung zu dritt braucht jede sichere Partei einen eigenen Grund. Keine Ausnahme für Maoz und Artzeinu.

## 501 Fraktion verlassen heißt Liste verlassen (Pascal, 26. Dezember 2026)

Listen mit Fraktion bleiben zusammen. Wer die Fraktion verlässt, ist auch von der Liste, möglich bis 14 Wochen vor der Wahl, danach steht die Liste. Listen ohne Fraktion enden mit der Wahl und gelten dann nicht als zerfallen.

## 502 Alte Listen zu Wahlkampfbeginn (Pascal, 26. Dezember 2026)

Computerparteien prüfen 14 Wochen vor der Wahl, ob sich die alte Liste noch lohnt.

## 503 Liste steht beim Ereignis Listen (Pascal, 26. Dezember 2026)

7 Wochen vor der Wahl kommen nur noch Partner dazu.

## 504 Fraktion auflösen (Pascal, 26. Dezember 2026)

Wer die Fraktion führt, kann sie samt Liste auflösen.

## 505 Parteien mit Rat in einer Fraktion (Pascal, 26. Dezember 2026)

Parteien mit Rat oder Rabbiner gehen weiter nur untereinander auf Listen. Mit einem Partner aus der eigenen Fraktion dürfen sie weitermachen und mit ihm zu Dritten gehen, sie suchen solche Listen nicht selbst.

## 506 Spieler fragen, ob er mitgeht (Pascal, 26. Dezember 2026)

Einigt sich ein Fraktionspartner mit Dritten, wird der Spieler gefragt.

## 507 Allein antreten vor der Verhandlung (Pascal, 26. Dezember 2026)

Wer nach einem Parteiverlassen allein antreten will, entscheidet das vor der Verhandlung. Die vereinbarte Listenform bleibt.

## 508 Anfrage des Spielers prüft die Inhalte (Pascal, 26. Dezember 2026)

Fragt ein Spieler eine wackelnde Partei, prüft sie die Inhalte wie bei Computerparteien.

## 509 Groll aus Abstimmungen (Pascal, 26. Dezember 2026)

Er sperrt keine Koalition mehr, nur persönlicher Streit.

## 510 Reparatur alter Spielstände (Pascal, 26. Dezember 2026)

Die Reparatur aus 493 nimmt die Listen der letzten Wahl.

## 511 Gründe in der eigenen Sondierung (Pascal, 26. Dezember 2026)

Führt die eigene Fraktion die Verhandlung, steht bei jedem Nein der Grund.

## 512 Zweiter Auftrag (Pascal, 26. Dezember 2026)

Nach dem ersten Auftrag bekommt ihn, wer die meisten Empfehlungen hat.

## 513 Groll wegen der Empfehlung (Pascal, 26. Dezember 2026)

Nur einmal je Regierungsbildung.

## 514 Anderer Kandidat in der Regierung (Pascal, 26. Dezember 2026)

Eine Regierung mit einem weiteren Kandidaten für das Amt wird nur gewählt, wenn sie mehr als 10 % besser bewertet ist. Wert gesetzt von Claude (S), Schalter KT_AUS=ohne_rivale.

## 515 Vorsitzende (Pascal, 26. Dezember 2026)

Je Partei steht, wer von wann bis wann Vorsitzender war.

## 516 Volles Kommunalergebnis (Pascal, 26. Dezember 2026)

Je Stadt alle Kandidaten in beiden Wahlgängen und alle Listen mit Anteil, Sitzen und Veränderung. Alte Spielstände ab der nächsten Kommunalwahl.

## 517 Warnung vor dem Bruch (Pascal, 26. Dezember 2026)

Vor Allein antreten und Fraktion verlassen stehen die verärgerten Milieus, die eigene Umfrage allein und die Hürde. Nicht bei Listen ohne Fraktion.

## 518 Zweites neues Spiel (Pascal, 26. Dezember 2026)

Kein Doc-Text. Im Spiel starten zwei neue Spiele gleich, die Abweichung entstand nur im Test tests/test_oberflaeche_abdruck.py, der speichern.frisch() nicht aufrief, und im Vergleichsskript tests/abdruck.py, dem derselbe Aufruf fehlte.

## 519 Zielmilieu nur mit mehr Mitgliedern (Pascal, 26. Dezember 2026)

Ein Zielmilieu wird nur getauscht, wenn das neue mehr Mitglieder der Partei hat als das ersetzte, auch wenn der Chef es will. Schalter KT_AUS=ziel_mitglieder.

## 520 Abspaltung bei den Ultraorthodoxen (Pascal, 26. Dezember 2026)

Gehen mehrheitlich Prinzipientreue und Kompromisslose, bekommt die neue Partei einen eigenen Rat und die halbe Bindung, sonst nur den Rabbiner und ein Fünftel. Schalter KT_AUS=rat_mit.

## 521 Feste Parteifarben (Pascal, 26. Dezember 2026)

Jede Partei hat eine feste Farbe, neue nach ihrem ersten Zielmilieu. Eine gemeinsame Liste trägt die Farbe ihrer stärksten Partei, Jamia ihr eigenes Grün.

## 522 Enthaltungen (Pascal, 26. Dezember 2026)

Abstimmungsergebnisse nennen auch die Enthaltungen.

## 523 Fenster zur Regierung (Pascal, 26. Dezember 2026)

Sturz, Wechsel, neue Regierung und Neuwahl kommen nach der Woche als Fenster.

## 524 Hinweis zur Beliebtheit (Pascal, 26. Dezember 2026)

Auf der Seite des Politikers steht, dass 50 neutral ist.
