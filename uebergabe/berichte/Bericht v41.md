# Bericht v41 (14. Dezember 2026, Folgeauftrag zu Bericht v40, nach Großlauf 2, wird nach jedem Schritt fortgeschrieben)

**Stand für den Großlauf.** folgt nach der Abschlussmessung.

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v40, Yisrael Beiteinu und der Rest des Absurden. Kein Band, keine neuen Mechanismen außer Berichtigungen und Vorschlägen hinter Schaltern |
| Werkzeuge | wie Bericht v40. Neu, lauf.py schreibt milieu_stimmen (Stimmen je Milieu bei jeder Wahl), kern/buendnis.py gibt mit KT_DBG_NOT=Partei je Prüfung Umfrage, BEWEG_P, Unsicherheit und Chance zu scheitern aus (nur Ausgabe), Werkzeug yb_zerlegung.py |
| Fälle | Großlauf 2 lässt sich hier nicht nachrechnen (Windows gegen Linux, Problemliste 90). Zerlegt habe ich gleichartige Fälle aus v443 und v444 (Standard d0e656e), die hier genau nachrechenbar sind |
| Nächste Nummer | doc_aenderungen 312, Fragen ab FAR, Problemliste ab 92 |

## Abschnitt 1, YB geht in anderen Parteien auf

### Zerlegung (KT_DBG_ANSCHL, KT_DBG_NOT, KT_DBG_LISTE, a Summe von YB, b Summe des anderen, ja ab 0, Gegenangebot von −15 bis 0)

| Fall | Umfrage YB, Chance zu scheitern | a, b | Eigenständigkeit | verdeckt | Abstand (W, R, S, F, N) | Gespräch | Weg |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v443 Lauf 0, zum Likud, 18. November 2019 | 2,61 %, 73 % | 17,7 und 3,0 | 36,2 | 0,8 | −5, −80, 10, 24, 5 | ja, Religion zählt nicht (Gewichte 3 und 1, zusammen 4) | YB sagt ohne Gegenangebot ja, die Sitze tragen die Summe (26,6 von 14,3 nach allen Kosten) |
| v443 Lauf 29, zum Likud, 18. November 2019 | 4,17 %, 20 % | −4,5 und 25,5 | 43,0 | 6,3 | −5, −71, 10, 24, 15 | ja, wie oben | Gegenangebot, der Likud gibt nach, YB kommt über 0 |
| v444 Lauf 17, zum Likud, 15. November 2021 | 4,12 %, 27 % | 8,4 und 35,6 | 45,4 | −1,0 | −5, −74, 10, 27, 5 | ja, wie oben | ja ohne Gegenangebot. Die Unsicherheit ist 1,43 statt etwa 1,1, weil BEWEG_P 1,12 ist (siehe Abschnitt 4) |
| v443 Lauf 16, zu Kulanu, 29. Juni 2020 | 1,21 %, 93 % | −2,5 und 62,8 | 35,1 | 0,7 | 30, −60, 30, 69, 25 | ja, Religion zählt nicht (3 und 1) | Gegenangebot |

Groll Lieberman gegen Netanyahu beim Start 58 (daten.json), die rote Linie liegt bei 60. Beziehungswert, Groll und Lager zusammen kosten YB in Lauf 0 −10,5, in Lauf 29 und 17 sind sie zusammen positiv (+9,5).

Doc. Die Bedingung „beide Gewichte zusammen mindestens 5“ steht im Doc in der Zeile Nähe für das Gespräch über eine gemeinsame Liste, „auf einer Achse, die für beide Kernachse ist“ für das Bindeglied. Mit 309 gilt beides für Anschluss und Fusion, so wie es dort steht. Für die Partei, die ihr Profil aufgibt, sagt das Doc nichts Eigenes. Keine Abweichung, deshalb Frage FAR mit Vorschlag.

| Nr | Vorschlag | Schalter |
| --- | --- | --- |
| FAR | Wer sich anschließt, gibt sein Profil auf, bei der Fusion beide. Für das Gespräch zählt dann jede eigene Kernachse (Gewicht 3) mit dem Fenster der Not (50), auch wenn sie dem anderen weniger wichtig ist. YB zum Likud (Religion 71 bis 80) und zu Kulanu (60) fallen weg, Kulanu zum Likud bleibt (Kernachse Wirtschaft, 45 auseinander). Gemeinsame Listen bleiben wie sie sind | KT_AN=anschluss_eigenkern |

## Abschnitt 2, Lieberman als Chef

Verlust des Vorsitzes. Er zählt nirgends. Die Eigenständigkeit (47) zählt Name, Bindung der Wähler, Mitglieder und spätere Chancen der Partei, die Zusage des Ministeramts (+20 mal Chance zu regieren plus 10, mal Ämtergewicht) ist ein Gewinn für den Chef. Das Doc sagt beim Anschluss „Chef bleibt der der größeren Partei“ und gibt dem Chef der kleineren eine Zusage. Bei der Gründung bewertet das Doc die Spitze ausdrücklich („die Spitze mit +20 mal Ämtergewicht, beim Egoisten dreifach“), beim Anschluss fehlt das Gegenstück. Keine Abweichung im engen Sinn, deshalb Frage FAS.

| Nr | Vorschlag | Schalter |
| --- | --- | --- |
| FAS | Beim Anschluss verliert der Chef der kleineren Partei die Spitze, −20 mal Ämtergewicht, beim Egoisten dreifach, wie der Wert der Spitze bei der Gründung. Die Zusage bleibt. Bei der Fusion wählen die Gruppen den Chef, dort kein Abzug | KT_AN=spitze_preis |
| FAV | Lieberman als Volkstribun statt Strippenzieher (Doc Zwei Ebenen, Tabelle der Typen, Vorbild „Lieberman 2018“, gegen die Startdaten Personen 2015). Gilt für alle Tabellen der Chefs | KT_AN=lieberman_volkstribun |

Folgen des Typs im Code. Eigenständigkeit mal 1,5 statt 1 (EIGEN_TYP). Als Volkstribun zieht er die Partei zu dem Milieu, in dem jemand mit seiner Position die meisten Wähler fände (kern/parteien.py richtung), als Strippenzieher zieht er nur zum eigenen Milieu, das schon Ziel ist. Probe Lauf 0 (Startwerte 0) bis Juni 2019 mit FAV. Lieberman zieht bis April 2015 zur Säkularen Peripherie (Druck 0,45 gegen 0,44, das Konto wächst so kaum), danach nicht mehr. Er selbst liegt mit Religion −70 außerhalb der Spanne der Säkularen Peripherie beim Start (−60 bis −10, Gewicht 20), und wer zieht, zieht nur zu Milieus, in deren Spannen er liegt (Doc O3, 4. Dezember 2026), außer ein bekannter Mitstreiter aus dem Milieu öffnet den Weg (148). Warum der Wunsch ab Mai 2015 wegfällt, habe ich noch nicht zerlegt. Mobilisierung und Zugkraft folgen den Werten des Volkstribuns.

## Abschnitt 3, warum YB überhaupt an die Hürde kommt

### Zerlegung des Verlusts (v445, Standard d0e656e, 36 Läufe, Werkzeug yb_milieu.py, Stimmen je Milieu aus milieu_stimmen, Anteil von YB auch in gemeinsamen Listen, Mitte der Läufe, Punkte der Stimmen gegen 2015)

| Wahl | YB gesamt | Schrumpfung der Russischsprachigen | Anteil bei den Russischsprachigen | Säkulare Peripherie | übrige Milieus |
| --- | --- | --- | --- | --- | --- |
| 2015 | 4,95 % (Russischsprachige 29 % von 10,4 % der Stimmen, Säkulare Peripherie 17 % von 7,1 %) | | | | |
| 2019b (29 Läufe) | 4,21 % | −0,19 | +0,09 | −0,41 (Anteil 10 %) | −0,14 |
| 2020 (18) | 4,16 % | −0,24 | +0,35 | −0,67 (7,7 %) | −0,40 |
| 2021 (25) | 4,20 % | −0,30 | −0,15 | −0,90 (4,3 %) | −0,50 |

Die Schrumpfung des Milieus kostet bis 2021 etwa 0,2 bis 0,3 Punkte, das ist gewollt. Der Anteil bei den Russischsprachigen bleibt stabil (29 bis 33 %). Den größeren Teil kostet die Säkulare Peripherie, 0,4 bis 0,9 Punkte, dazu die übrigen Milieus. Echt lief es 2019 umgekehrt. In Lauf 0, September 2019, hat der Likud in der Säkularen Peripherie 43,6 %, YB 4,8 %. Orly Levy (Säkulare Peripherie) wechselt in 7 von 36 Läufen im November 2019 von YB zum Likud.

### Gibt es die Entscheidung, trifft die KI sie

Die Entscheidung gibt es (kern/parteien.py richtung, neues Zielmilieu, Wahlkampf und Positionen folgen den Zielmilieus). YB trifft sie nicht. In Großlauf 2 nimmt YB die Säkulare Peripherie in 1 von 280 Läufen als Ziel auf. Gründe nach dem Code und dem Doc.

| Grund | Beleg |
| --- | --- |
| Das Doc selbst legt YB fest | Doc Parteitypen, Personenparteien, „Bei Yisrael Beiteinu ergibt das mit Lieberman als Prinzipientreuem einen klaren Fokus auf die Russischsprachigen, dazu höchstens die Drusen (+1)“. Prinzipientreu heißt nur befreundete Milieus (+1, +2), die Säkulare Peripherie steht zu den Russischsprachigen bei 0 |
| Lieberman liegt außerhalb der Spanne | Religion −70, die Säkulare Peripherie reicht von −60 bis −10 (Gewicht 20). Wer zieht, zieht nur zu Milieus, in deren Spannen er liegt (O3) |
| Als Strippenzieher zieht er gar nicht | richtung lässt nur Egoisten und Volkstribune ab Bekanntheit 60 zu fremden Milieus ziehen |
| Als Volkstribun reicht es knapp nicht | Probe mit FAV, Lauf 0. Bis April 2015 zieht er zur Säkularen Peripherie, über Orly Levy als Mitstreiterin (148), Druck 0,45 gegen 0,44, das Konto wächst kaum. Ab Mai 2015 fällt das erreichbare Potenzial auf 1,96 bis 2,0 Sitze, die Grenze ist 2 Sitze (POT_SITZE), der Wunsch fällt weg |
| Der Streit um den Wehrdienst wirkt nicht bei den Säkularen | Wehrdienst für Ultraorthodoxe ist im Spiel Kerninteresse nur der Ultraorthodoxen (dagegen), nicht der Säkularen Peripherie. YB ist dafür, die Wähler der Säkularen Peripherie belohnen das nicht über ein Kerninteresse. Ärger über Koalitionen mit den Haredim gibt es (Säkulare Peripherie zu Ultraorthodoxen −1), er trifft YB aber genauso, wenn YB mit ihnen regiert |

Abweichung vom Doc? Das Doc verlangt die Entscheidung („Diese Entscheidung soll das Spiel verlangen“) und schreibt zugleich die Regel vor, nach der die KI von YB sie nicht treffen kann. Das ist ein Widerspruch im Doc, keine Abweichung des Codes. Deshalb Frage FAW (siehe Fragen).

## Abschnitt 4, wann sich eine Partei bedroht fühlt

| Befund | Zahl |
| --- | --- |
| Unsicherheit der Partei | Messfehler der eigenen Umfrage (1000 Befragte, 1,4 mal Stichprobenfehler) 0,87 bei 4 %, dazu BEWEG_P. BEWEG_P von YB in den zerlegten Fällen 0,36 bis 0,77, also deutlich unter 1,3. Die Unsicherheit liegt damit meist bei 1,04 bis 1,12, die Grenze von 10 % bei etwa 4,65 % |
| BEWEG_P verstärkt den Abstieg | v444 Lauf 17, November 2021. YB fiel in den 2 Jahren von 5,15 auf 4,12 %, die Streuung der eigenen Umfragen enthält diesen Trend, BEWEG_P 1,12, Unsicherheit 1,43, Chance zu scheitern 27 % statt 18 % bei BEWEG_P 0,6 |
| Was das Doc meint | Befund 115, „Chance ab 10 % (S, etwa unter 4,3 %)“, damals mit SD 0,8. Gemeint war also etwa 4,3 % Umfrage |

Chance zu scheitern nach Umfrage (Hürde 3,25 %)

| Umfrage | BEWEGUNG 1,3 | BEWEG_P 0,6 | BEWEG_P 1,12 | FAU, Bindung 0,85 | nur Messfehler |
| --- | --- | --- | --- | --- | --- |
| 3,5 % | 44 % | 40 % | 43 % | 38 % | 38 % |
| 4,0 % | 32 % | 24 % | 30 % | 19 % | 19 % |
| 4,3 % | 25 % | 17 % | 23 % | 12 % | 12 % |
| 4,5 % | 22 % | 13 % | 19 % | 9 % | 9 % |
| 5,0 % | 14 % | 6 % | 12 % | 4 % | 3 % |

| Nr | Vorschlag | Wirkung | Schalter |
| --- | --- | --- | --- |
| FAT | Bedeutungsverlust erst ab 20 % Chance zu scheitern, wie der Auslöser Hürde beim Ereignis Listen | Grenze bei BEWEG_P 0,6 etwa 4,2 % statt 4,65 %, also das, was Befund 115 meinte. Kulanu 2019 (3,5 %) und Awoda mit Meretz an der Hürde bleiben in der Not | KT_AN=not_20 |
| FAU | Bewegung bis zur Wahl mal (1 minus stärkste Bindung eines Milieus an die Partei), der Messfehler bleibt | wirkt nur auf BEWEG_P, das bei YB ohnehin klein ist, also schwach (4,3 % von 17 auf 12 %). Den Trend in BEWEG_P (Lauf 17) dämpft es bei fester Bindung | KT_AN=not_bindung |

Kritik am zweiten Weg. Die Unsicherheit besteht zum größten Teil aus dem Messfehler der eigenen Umfrage (0,87 bei 4 %), nicht aus der Bewegung. Weniger Bewegung allein verschiebt die Grenze wenig. Wirksamer ist der erste Weg. Mit beiden zusammen liegt YB bei 4,0 % noch knapp in der Not (19 bis 24 %), wie echt im April 2019 (4,0 %), echt suchte Lieberman trotzdem keinen Anschluss. Den Rest müssen FAR oder FAS leisten.

## Abschnitt 5, YB verliert die Säkulare Peripherie

Zerlegt in Abschnitt 3. Der Verlust in der Säkularen Peripherie ist der größte Posten (0,4 bis 0,9 Punkte), die Wähler gehen vor allem zum Likud (Lauf 0, September 2019, 43,6 %). Ein Streit wie im Mai 2019 (Lieberman verweigert die Regierung mit den Haredim wegen des Wehrdienstes) kommt im Spiel als Ablauf nicht vor, und belohnt würde er bei den Säkularen nicht, weil der Wehrdienst dort kein Kerninteresse ist (siehe Abschnitt 3). Dass YB aus eigener Kraft über der Hürde bleibt, geht über die vorhandene Mechanik nur über ein Zielmilieu in der Säkularen Peripherie (Frage FAW). Über das Kerninteresse geht es nicht ohne neuen Mechanismus, ein Kerninteresse hat im Spiel je Gesetz nur eine Richtung für alle Milieus (Wehrdienst für Ultraorthodoxe, Ultraorthodoxe dagegen), die Säkularen dafür ginge nur mit einem zweiten Eintrag. Zur Wirkung eines Zielmilieus, das Verhältnis der Wähler zu einer Partei ist das Mittel über ihre Zielmilieus (kern/modell.py verhaeltnis). Mit der Säkularen Peripherie als zweitem Ziel steigt es dort von 0 auf 1, bei den Russischsprachigen sinkt es von 2 auf 1. Das ist die Falle aus dem Doc, ob es sich lohnt, zeigt die Messung.

## Abschnitt 6, Vereinte Liste über gemeinsame Listen

| Prüfung | Ergebnis |
| --- | --- |
| Liste als Ganzes (297) | greift, wenn der Partner eine Liste ist. Hier ist die entscheidende Partei selbst eine Liste (Kulanu mit YB oder dem Likud), deren Summe mit den Daten des Kopfs Kulanu gerechnet wird |
| Mitglieder in Sondierung und Minderheit | gerechnet (vtest.sondierung mit --mitglieder, vtest.mark_ok, jedes Mitglied mit seinen eigenen Daten) |
| Mitglieder in Nachverhandlung und Erweiterung | fehlte, nur der Kopf der Liste rechnete. Berichtigt in 312, nach dem Doc (Trennung, „ein Mitglied … blockiert“). Damit greifen dort FAN 1 (304), 310 und der Ärger auch für YB oder den Likud als Mitglied |
| Prüfer und 572 | zählt zu Recht. Ra'am+Hadash+Balad enthält Hadash und Balad, das ist nicht Ra'am allein. Der Prüfer zählt jede Liste mit Hadash, Balad, Ta'al oder der Vereinten Liste, Ra'am allein nicht. Der Likud als Mitglied von Kulanu+Likud zählt als Likud |
| Ra'am allein | Weg unverändert, als Auskunft in der Auswertung |

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag | Schalter, Messung |
| --- | --- | --- | --- | --- |
| FAR | Zählt beim Anschluss die eigene Kernachse dessen, der sich anschließt? | YB gibt beim Anschluss an den Likud sein Profil auf (Religion −70 gegen +20), das Gespräch prüft die Religion aber nicht, weil sie dem Likud wenig wichtig ist | ja, Gespräch nur, wenn jede eigene Kernachse höchstens 50 auseinander liegt | KT_AN=anschluss_eigenkern, v449 |
| FAS | Kostet der Anschluss den Chef der kleineren Partei die Spitze? | Lieberman wäre nur noch Minister unter Netanyahu. Bei der Gründung zählt die Spitze (+20 mal Ämtergewicht), beim Anschluss fehlt das Gegenstück | ja, −20 mal Ämtergewicht, beim Egoisten dreifach | KT_AN=spitze_preis, v450 |
| FAV | Ist Lieberman Volkstribun statt Strippenzieher? | Startdaten Strippenzieher, die Tabelle der Typen nennt „Lieberman 2018“ als Vorbild des Volkstribuns. Folgen, Eigenständigkeit 1,5, er zieht die Partei zu neuen Milieus, will lieber das Gesetz als ein Ressort | nach der Messung | KT_AN=lieberman_volkstribun, v451 |
| FAT | Not erst ab 20 % Chance zu scheitern? | Befund 115 meinte etwa 4,3 %, mit der Unsicherheit aus zwei Teilen liegen 10 % heute bei etwa 4,65 % | ja | KT_AN=not_20, v452 |
| FAU | Weniger Bewegung bei fester Bindung? | wirkt nur auf BEWEG_P, bei YB klein, dämpft aber den Trend wie in v444 Lauf 17 | nur zusammen mit FAT | KT_AN=not_bindung, v453 |
| FAW | Entscheidet der Chef einer Personenpartei in der Not wie ein pragmatischer (Zielmilieus ab Verhältnis 0, Spanne mit 10 Punkten Toleranz)? | Das Doc verlangt die Entscheidung für die Säkulare Peripherie und schließt sie nach der Regel für Personenparteien zugleich aus. Probe Lauf 0, YB nimmt die Säkulare Peripherie schon im Januar 2015 auf, weil YB dann schon in der Not liegt | nach der Messung | KT_AN=personen_not, v456, zusammen v457, v458 |

Alle Vorschläge zusammen v454, v455 (ohne FAW) und v457, v458 (mit FAW).
