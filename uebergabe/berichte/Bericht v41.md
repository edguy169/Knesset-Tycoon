# Bericht v41 (14. Dezember 2026, Folgeauftrag zu Bericht v40, nach Großlauf 2, wird nach jedem Schritt fortgeschrieben)

**Stand für den Großlauf.** Commit 222224f, Zweig fable. Im Standard neu 312 (Mitglieder in Nachverhandlung und Erweiterung), 313 (Wehrdienst bei den Soldaten und Reservisten) und 316 (Verhindern wird belohnt). 314 (antiklerikaler Flügel) und 315 (Chef bestimmt die Richtung) bleiben hinter Schaltern, das Band hielt mit ihnen nicht. Feste Tests alle 12 grün. Band 8 und 8 (v482, v483, wie der alte Standard v459, v460), Prüfpunkte ok, etwa 65 s je Lauf, 36 Läufe rund 20 Minuten.

| Fassung für den Großlauf | Schalter | Band (Startwerte 0) | YB geht auf | YB eigene Partei bis 2022 |
| --- | --- | --- | --- | --- |
| Standard | keine | 8 (v482) | 22 | 20 |
| mit Lieberman als Volkstribun und Not ab 20 % | KT_AN=lieberman_volkstribun,not_20 | 9 (v464, ohne 316) | 5 | 36 |
| dazu Flügel, Chef und Verhindern (löst YB am besten) | KT_AN=lieberman_volkstribun,not_20,personen_chef,sek_antiklerikal | 9 (v473), Startwerte 100 12 (v469) | 6 | 34 |

Auskünfte vorher und nachher (Startwerte 0). Alter Standard v459, YB eigene Partei bis Ende 2022 in 22 Läufen, eigene Liste 2019a 23, 2022 7, YB in der Peripherie 2015 17,0, 2019b 10,3, 2022 1,4. Stand für den Großlauf v482, 20 Läufe, 2019a 24, 2022 9, 17,0, 10,3, 1,1. Mit allen Schaltern der dritten Zeile v473, 34 Läufe, 2019a 27, 2022 16, 20,2, 18,2, 16,7. YB löst sich nur mit FAV (Frage FAV, FBC, FBD).

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v40, Yisrael Beiteinu und der Rest des Absurden. Kein Band, keine neuen Mechanismen außer Berichtigungen und Vorschlägen hinter Schaltern |
| Werkzeuge | wie Bericht v40. Neu, lauf.py schreibt milieu_stimmen (Stimmen je Milieu bei jeder Wahl), kern/buendnis.py gibt mit KT_DBG_NOT=Partei je Prüfung Umfrage, BEWEG_P, Unsicherheit und Chance zu scheitern aus (nur Ausgabe), Werkzeug yb_zerlegung.py |
| Fälle | Großlauf 2 lässt sich hier nicht nachrechnen (Windows gegen Linux, Problemliste 90). Zerlegt habe ich gleichartige Fälle aus v443 und v444 (Standard d0e656e), die hier genau nachrechenbar sind |
| Nächste Nummer | doc_aenderungen 319, Fragen ab FBE, Problemliste ab 99 |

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

## Abschnitt 7, Nachtrag 2, Wehrdienst bei den Säkularen und FAW

| Kanal | Im Doc | Im Code | Ergebnis |
| --- | --- | --- | --- |
| a. Lebenslage Soldaten und Reservisten | Tabelle der Gesetze, Zeile Wehrdienst für Ultraorthodoxe, Lebenslage Soldaten und Reservisten | fehlte. kern/land.py LL_GESETZE kannte bei den Soldaten nur Verteidigungsbudget, Ausgleich für Reservisten, Wehrdienstdauer | Abweichung, berichtigt in 313 (Standard, KT_AUS=ll_wehrdienst). Wirkung über die Laune (Teil Ergebnis, Säkulare Peripherie 12 % Soldaten, Russischsprachige 6 %). Die Laune trifft die Partei des Regierungschefs (milieus.LAUNE_WAHL), sie belohnt die fordernde Partei nicht direkt. Belohnt wird sie nur, wenn das Gesetz beschlossen wird und sie es eingebracht hat (ein Viertel der Freude zusätzlich, koalition.py) |
| b. Achse und Thema | Wirkung, Wichtigkeit und Stimmung auf den Achsen. Gesetz auf Religion Richtung säkular und Nation | vorhanden. Die Säkulare Peripherie will die Pflicht (Haltung −1 schon über die Achsen, die Soldaten verstärken das). Ist das Gesetz Thema, zählt die Haltung der Partei mit dem Gewicht der Achse beim Milieu, Religion ist bei der Säkularen Peripherie Nebenachse (0,05), bei den Russischsprachigen seit 214 Randachse (0,02). Kerninteresse wären 0,1. Thema wird es über Urteile, PR und das Einbringen (Kerninteresse der Ultraorthodoxen), in Lauf 0 und 3 von 2015 bis 2020 sechs- und fünfmal | vorhanden, aber schwach. YB hat davon in der Säkularen Peripherie wenig, weil die Achse dort Nebenachse ist |
| c. Streit wie im Mai 2019 | Lieberman ging wegen des Wehrdienstes nicht in die Regierung | YB führt den Wehrdienst als erste Priorität (vtest.prioritaeten, Wehrdienst, Konversion, Zivilehe). Spur mit FAV (Lauf 0 und 3, Startwerte 0, bis Juni 2020). Lauf 0, YB sitzt auf einer Liste mit Kulanu, für die Liste rechnet und fordert Kulanu (Koalitionsgesetz Zuweisungen an die Städte), die Regierung mit Shas und UTJ entsteht im November 2019. Lauf 3, die Bildung im Juli 2019 scheitert dreimal an der Option Likud mit Kulanu, Shas, YB, UTJ, Bennett und JH, die Antworten zeigt die Spur nicht. YB geht von 7 auf 6 Sitze zurück | einen Streit, der eine Regierung am Wehrdienst scheitern lässt und von den Wählern belohnt wird, zeigt die Spur nicht |

FAW gegen den Weg über FAV. Spur Lauf 0, Startwerte 0, bis 2020.

| Fassung | Potenzial Säkulare Peripherie (Grenze 2 Sitze) | Lieberman in der Spanne | Mitstreiter öffnet | Druck gegen Gegendruck | Säkulare Peripherie wird Ziel |
| --- | --- | --- | --- | --- | --- |
| FAV allein (Standard d0e656e) | 2,19 im Januar 2015, ab Mai 2015 1,96 bis 2,0 | nein (Religion −70, Spanne −60 bis −10) | bis Mitte 2017 (Orly Levy) | 0,45 gegen 0,44 | nein |
| FAV mit FAT und 313 | ab 2016 2,1 bis 2,33, über der Grenze | nein | bis Mitte 2017 | wie oben | nein |
| FAV mit Toleranz (FAW neu, 10 Punkte wie Mitstreiter und Gründung) | wie oben | ja | entfällt | 0,44 bis 0,45 gegen 0,45, das Konto wächst nicht | nein |

Was am Ende hält. Der Machtkampf um das Zielmilieu (Entscheidung 4. Dezember 2026). Die Mitglieder der Russischsprachigen verteidigen ihr Ziel zur Hälfte (Verhältnis 0 zur Säkularen Peripherie), das gleicht Lieberman mit 0,19 und die wenigen Mitglieder aus der Säkularen Peripherie genau aus. Das Doc sagt dagegen bei Personenparteien „Die Zielmilieus folgen aus dem Chef … Bei Personenparteien braucht es keinen eigenen Mechanismus“, und die Partei gehört dem Chef (Doc Herausforderung, Personenpartei). Ob der Machtkampf der Mitglieder in einer Personenpartei gilt, sagt das Doc nicht ausdrücklich.

Spanne der Säkularen Peripherie auf Religion. Doc Spannen je Milieu (Entwurf), −60 bis −10, „Die Werte werden zusammen mit den Startpositionen der Parteien an 2015 geeicht“, eine eigene Quelle für die Untergrenze nennt das Doc nicht. YB steht im Doc bei Religion −70 (Positionen, Yisrael Beiteinu). Beide Werte sind geschätzt, keiner ist belegt.

FAW neu gefasst. Zwei Wege, beide hinter Schaltern, gemessen.

| Weg | Regel | Schalter, Messung |
| --- | --- | --- |
| FAW 1 (personen_not, wie vorgelegt) | in der Not an der Hürde wählt der Chef einer Personenpartei Zielmilieus wie ein pragmatischer (Verhältnis ab 0), mit 10 Punkten Toleranz, ohne Machtkampf der Mitglieder | v456, mit allen v457, v458, mit 313 v462, v463 |
| FAW 2 (richtung_toleranz) | wer zieht, darf wie sein Mitstreiter 10 Punkte außerhalb der Spanne liegen, der Machtkampf bleibt | v461 mit FAV |

Bewertung. FAW 2 ist die allgemeinere Regel, sie bringt aber nach der Spur allein nichts, weil der Machtkampf hält. FAW 1 trifft die Entscheidung, umgeht dafür den Machtkampf und schon im Januar 2015 (YB liegt dann schon in der Not). Das ist nah an einer Sonderregel, wie du schreibst. Sauberer wäre die Doc-Frage, ob in einer Personenpartei der Chef die Zielmilieus setzt (Doc Parteitypen) statt der Mitglieder. Dann bliebe für YB noch der Anteil (prinzipientreu nimmt nur +1 und +2) und die Spanne (−70 gegen −60).

## Abschnitt 8, Nachtrag 3, Entscheidungen von Pascal (14. Dezember 2026, abends)

FAW 1 und FAW 2 sind erledigt durch 315 und 314. Die Schalter personen_not und richtung_toleranz bleiben nur für die Messreihe (v456 bis v463).

| Punkt | Gebaut | Eintrag, Schalter |
| --- | --- | --- |
| 1 Personenpartei, Chef bestimmt die Richtung | Geprüft, wo der Machtkampf der Mitglieder heute die Richtung einer Personenpartei bestimmt. Zwei Stellen, parteien.richtung (Konto aus Druck und Gegendruck) und parteien.programmwechsel (Tausch nach Fusion und Chefwechsel, bei Personenparteien ausdrücklich). haltung_aendern ist kein Machtkampf der Mitglieder, sondern die Haltung der Partei zu Themen, bleibt. Mit Schalter gilt in der Personenpartei sofort der Wunsch des Chefs nach seinem Typ, programmwechsel entfällt. Abspaltung und Groll der Gruppen beim Aufgeben eines Milieus bleiben | 315, KT_AN=personen_chef |
| 2 Antiklerikaler Flügel | Flügel mit Bereich wie 173, Religion −80 bis −60, sonst wie das Milieu, Bindung des Hauptflügels. Ein Chef liegt im Milieu, wenn er im Bereich eines Flügels liegt (parteien._passt). Säkulares Zentrum und Russischsprachige brauchen ihn nicht (Spannen −100 bis −40 und −90 bis −25 decken −70 und −65) | 314, KT_AN=sek_antiklerikal, Anteil KT_SEK_ANTI |
| 3 Verhindern wird belohnt | Drohung im Doc nur für Kerninteressen, die Erweiterung auf Lebenslagen gilt für die Gutschrift (Anteil der Lebenslage im Milieu), damit zählt Wehrdienst bei den Soldaten (313). Anlässe, Regierung ablehnen, Austritt, Neuwahl, Abstimmung, Kabinett. Sichtbarkeit nach Typ, Groll 5 beim Öffentlichmachen | 316, KT_AN=verhindern |
| 4 Fall Lauf 0, November 2019 | siehe unten | Frage FAX, KT_AN=prio_gegen |
| 5 Bildschirme | Abstimmung bis Erweiterung Knopf „Öffentlich machen“ mit Vorschau, Meldung in Nachrichten und Zeitung, Milieus mit der Zeile Antiklerikale Rechte 7 %, Parteizentrale mit Hinweis | 317 |

### Anteil des antiklerikalen Flügels (Startwahl 2015, Lauf 0, Anteile in der Säkularen Peripherie in %)

Quellen geben nur den Rahmen (IDI Wahlstudie 1/2019, säkulare Juden 25 % rechts, 20 % Mitte-rechts, Rafi Smith bei Hiddush 2019, säkulare Rechte 10 bis 15 % aller Stimmen, IDI 79 % der Säkularen für den Wehrdienst der Ultraorthodoxen). Für den Teil bei Religion −60 und darunter gibt es keine Zahl, deshalb an YB 17 % geeicht.

| Anteil | YB | Likud | Yesh Atid | Kulanu | ZU | YB bei den Russischsprachigen |
| --- | --- | --- | --- | --- | --- | --- |
| ohne Flügel | 15,7 | 31,2 | 7,5 | 13,3 | 31,4 | 28,0 |
| 4 % | 16,5 | 30,3 | 7,7 | 13,3 | 31,4 | 27,4 |
| 7 % (Standard des Schalters) | 16,9 | 29,6 | 7,7 | 13,4 | 31,5 | 27,2 |
| 10 % | 17,6 | 28,7 | 7,8 | 13,5 | 31,5 | 26,8 |
| 15 % | 18,7 | 27,3 | 8,0 | 13,6 | 31,6 | 26,2 |

Sitze 2015 sind in jeder Fassung gleich (der Ausgangswert eicht auf die Sitze), Block 62. Der Likud verliert in der Peripherie 1,6 Punkte, gewinnt sie bei den Russischsprachigen. Shas hat in der Peripherie im Modell keine Stimmen. Gegenprobe „Likud in der Peripherie nicht schlechter“ hält damit nicht ganz (Frage FAY).

### Fall Lauf 0, November 2019 (Spur mit FAV, Stand s431, KT_DBG_FORM und Ausgabe der Summe des Mitglieds)

YB sitzt auf einer Liste mit Kulanu, Kopf der Fraktion ist Kulanu. Antworten in der Bildung gibt der Kopf (Summe 177,9 und 166,4), YB rechnet nur in der Sondierung als Mitglied mit (vtest.sondierung, --mitglieder).

| Teil der Summe von YB als Mitglied (Option Likud, Shas, Kulanu+YB, UTJ+Yachad, Tkuma+JH+Otzma) | Wert |
| --- | --- |
| Summe, Grenze prinzipientreu | +16,6, Grenze −15, also ja |
| Regierungswille (Personen 0, Volkstribun −10, Lager +10) | 0 |
| Groll Lieberman gegen Netanyahu (42,2, rote Linie erst ab 60) | −10,6 |
| Partner mit Beziehungswert unter 0 (UTJ −28,4) | −5,7 |
| Ärger der Wähler (1,49 Sitze, Stimmengewicht 2) | −14,9 |
| Programm je Ressort | +5,7 |
| Ressorts der Fraktion (Finanzen, Bau, Bildung) und Beziehung zum Likud | Rest, positiv |
| Wehrdienst (erste Priorität von YB, erste von UTJ, zweite von Shas) | 0 |

| Prüfung | Ergebnis |
| --- | --- |
| Priorität | Wehrdienst ist die erste Priorität von YB. Im Doc zählt die Priorität eines Partners gegen die eigene Seite nur als „Kerninteresse verletzt (nur Klientelparteien)“, YB ist Personenpartei. Doc-gemäß, keine Abweichung |
| Gesetz im Vertrag | Koalitionsgesetz der Fraktion ist Zuweisungen an die Städte (Kulanu). Für YB zählt dabei nichts |
| Rote Linie | Groll 42,2, unter 60 |
| Volkstribun will Gesetz statt Ressort | im Doc nur als doppelter Bonus für das eigene Koalitionsgesetz, kein Abzug, wenn es fehlt |
| Ärger der eigenen Wähler | zählt (−14,9), reicht nicht |
| Abweichung im Code | vtest.als_mitglied tauscht Daten, Chef, Wunschressorts und Beziehungen, aber nicht die Prioritäten. Im Standard ohne Wirkung (PRIO der eigenen Fraktion wird für sie nicht gelesen), mit FAX nötig, dort gebaut |

Vorschlag FAX (KT_AN=prio_gegen). Die wichtigste eigene Priorität gegen die Prioritäten der Partner für alle Typen, wie der Abzug für Kerninteressen der Klientelparteien. Je Priorität eines Partners mit Gegenhaltung, bei seiner wichtigsten −30, sonst −10, mal Inhaltegewicht, ein Mitglied rechnet mit seinen eigenen Prioritäten. Spur Lauf 0 mit FAV und FAX, die Regierung im November 2019 ist Likud, Kulanu+YB, Shas, Tkuma+JH+Otzma ohne UTJ (UTJ −30, Shas −10, YB kommt mit Shas noch über −15). Gemessen in v471.

### Spur Lieberman 2019 mit FAV, 1, 2, 3 (Lauf 0, Stand s436, bis März 2020)

Mit allen drei Schaltern und FAT läuft Lauf 0 anders. Lieberman nimmt die Säkulare Peripherie schon im Januar 2015 als Zielmilieu (Entscheidung des Chefs, im Bereich des antiklerikalen Flügels). 2019 gibt es nur eine Wahl (November), der Likud tritt mit YB auf einer Liste an (Likud+YB 23 Sitze). Eine Ablehnung einer Regierung mit Shas und UTJ durch YB kommt in dieser Spur nicht vor, die Frage „gewinnt YB in der Peripherie, wenn es ablehnt“ beantworten die Meldungen „verhindert“ in der Messreihe (v467 bis v469, Auswertung in der Abschlussmessung).

## Abschnitt 9, Messreihe und Abschlussmessung

36 Läufe je Messung, Startwerte 0, sonst angegeben. Dauer ist die Wandzeit, bei v465 nach dem Neustart der Umgebung nur der letzte Teil. Werkzeuge vergleich41.sh, zeile41.sh, verh.py, gegen41.py (in /home/claude/werkzeug, nicht im Repo).

Zwei Neustarts der Cloud-Umgebung (15. Dezember 01:03 und 01:56) brachen die Ketten ab. Seitdem rechnet fortsetz.py jeden Lauf einzeln und setzt fort, Ergebnis gleich (lauf.py als eigener Prozess statt Kind von alle.py). Weggelassen v458 und v461 bis v463 (FAW, erledigt durch 314 und 315).

### Vorschläge aus dem Folgeauftrag (Stand s431, mit 312)

| Messung | Schalter | nicht im Band | Wahlen 2019 bis 2022 | Prüfpunkte | YB geht auf (Läufe) | YB eigene Partei bis Ende 2022 | YB in der Peripherie 2015, 2019b, 2022 | Anschlüsse | erste Regierung 2015 ohne YB, Beitritt 2016, Austritt 2018, nach 2019 mit Likud und YB | Dauer s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v445 | Standard d0e656e | 8 | NEIN | ok | 16 | 23 | 17,0, 10,1, 1,7 | 68 | 32, 1, 0, 14 | 1159 |
| v446 | Standard, Startwerte 100 | 11 | ok | ok | 15 | 27 | 17,1, 9,4, 5,0 | 63 | 35, 2, 0, 11 | 1153 |
| v447 | 312 | 8 | NEIN | ok | 16 | 24 | 17,0, 9,7, 1,7 | 70 | 32, 1, 0, 16 | 1280 |
| v448 | 312, Startwerte 100 | 10 | NEIN | ok | 12 | 27 | 17,1, 9,2, 6,6 | 66 | 35, 2, 0, 13 | 1182 |
| v449 | FAR | 9 | NEIN | ok | 3 | 34 | 17,0, 9,7, 11,7 | 49 | 32, 1, 0, 15 | 1159 |
| v450 | FAS | 12 | NEIN | ok | 5 | 34 | 17,0, 9,7, 6,8 | 22 | 32, 1, 0, 18 | 1328 |
| v451 | FAV | 11 | ok | ok | 3 | 34 | 18,8, 12,7, 10,4 | 68 | 35, 0, 0, 16 | 1223 |
| v452 | FAT | 10 | NEIN | ok | 13 | 27 | 17,0, 9,7, 4,9 | 64 | 32, 1, 0, 16 | 1098 |
| v453 | FAU | 8 | NEIN | ok | 16 | 23 | 17,0, 9,7, 2,5 | 59 | 32, 1, 0, 15 | 1140 |
| v454 | FAR FAS FAV FAT FAU | 11 | NEIN | ok | 1 | 36 | 18,8, 12,5, 9,5 | 20 | 35, 0, 0, 13 | 1211 |
| v455 | wie v454, Startwerte 100 | 11 | ok | ok | 2 | 35 | 19,1, 12,5, 3,9 | 22 | 35, 0, 0, 14 | 1221 |
| v456 | FAW 1 | 11 | NEIN | NEIN (1) | 19 | 20 | 10,8, 10,3, 8,2 | 78 | 28, 2, 0, 9 | 1249 |
| v457 | alle mit FAW 1 | 11 | ok | NEIN (2) | 2 | 36 | 19,0, 12,1, 15,1 | 21 | 32, 0, 1, 17 | 1291 |

### Nachtrag 2 und 3 (Stand mit 313)

| Messung | Schalter | nicht im Band | Wahlen 2019 bis 2022 | Prüfpunkte | YB geht auf (Läufe) | YB eigene Partei bis Ende 2022 | YB in der Peripherie 2015, 2019b, 2022 | Anschlüsse | erste Regierung 2015 ohne YB, Beitritt 2016, Austritt 2018, nach 2019 mit Likud und YB | Dauer s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v459 | Standard mit 313 | 8 | NEIN | ok | 18 | 22 | 17,0, 10,3, 1,4 | 56 | 32, 1, 0, 14 | 1102 |
| v460 | Standard mit 313, Startwerte 100 | 8 | ok | ok | 17 | 26 | 17,1, 9,5, 4,0 | 74 | 35, 2, 0, 10 | 1108 |
| v464 | FAV FAT | 9 | ok | ok | 5 | 36 | 18,8, 12,9, 14,7 | 74 | 35, 0, 0, 14 | 1361 |
| v465 | FAV FAT personen_chef (Wechsel vor der Startwahl) | 12 | NEIN | ok | 7 | 33 | 11,4, 14,6, 16,4 | 61 | 34, 0, 0, 12 | 52 |
| v474 | FAV FAT personen_chef (berichtigt) | 11 | NEIN | ok | 9 | 32 | 18,8, 17,4, 14,9 | 62 | 35, 0, 0, 16 | 1347 |
| v466 | FAV FAT sek_antiklerikal | 12 | ok | ok | 8 | 33 | 20,1, 12,4, 16,0 | 65 | 36, 0, 0, 9 | 1214 |
| v467 | FAV FAT verhindern (Summe, verworfen) | 8 | ok | ok | 8 | 33 | 18,8, 12,7, 3,6 | 69 | 35, 0, 0, 10 | 1174 |
| v472 | FAV FAT verhindern | 9 | ok | ok | 4 | 35 | 18,8, 13,1, 11,6 | 63 | 35, 0, 0, 14 | 1170 |
| v468 | FAV FAT alle drei (Wechsel vor der Startwahl) | 11 | NEIN | NEIN (1) | 6 | 34 | 12,3, 22,0, 13,6 | 65 | 35, 0, 0, 17 | 1220 |
| v473 | FAV FAT alle drei (berichtigt) | 9 | ok | NEIN (1) | 6 | 34 | 20,2, 18,2, 16,7 | 78 | 35, 0, 0, 13 | 1200 |
| v469 | FAV FAT alle drei, Startwerte 100 | 12 | NEIN | NEIN (1) | 10 | 31 | 20,4, 21,5, 8,8 | 66 | 34, 0, 0, 14 | 1168 |
| v470 | alle drei ohne FAV FAT | 9 | NEIN | NEIN (1) | 23 | 22 | 18,2, 12,7, 1,8 | 92 | 33, 1, 0, 13 | 1168 |
| v471 | FAV FAT alle drei FAX | 13 | ok | NEIN (1) | 11 | 31 | 20,2, 18,9, 10,7 | 78 | 34, 0, 0, 14 | 1388 |
| v475 | neuer Standard (314 bis 316) | 9 | NEIN | NEIN (1) | 23 | 22 | 18,2, 12,7, 1,8 | 91 | 33, 1, 0, 13 | 1180 |
| v476 | Standard mit 314 bis 316, Startwerte 100 | 12 | ok | ok | 18 | 25 | 18,3, 15,4, 4,2 | 72 | 35, 2, 0, 14 | 1266 |
| v479 | Standard mit 314 und 316 | 10 | NEIN | ok | 18 | 23 | 18,2, 11,3, 3,2 | 71 | 33, 1, 0, 9 | 1344 |
| v480 | Standard mit 314 und 316, Startwerte 100 | 11 | NEIN | NEIN (1) | 11 | 30 | 18,3, 13,4, 9,8 | 57 | 35, 2, 0, 15 | 1308 |
| v482 | Standard mit 316 (314 aus) | 8 | NEIN | ok | 22 | 20 | 17,0, 10,3, 1,1 | 65 | 32, 1, 0, 12 | 1244 |
| v483 | Standard mit 316 (314 aus), Startwerte 100 | 8 | NEIN | ok | 14 | 24 | 17,1, 9,5, 7,6 | 57 | 35, 3, 0, 8 | 1322 |

Berichtigungen aus der Messung. v467 rechnete beim Verhindern je Milieu die Summe über alle Gesetze (bis 97 Punkte je Anlass), jetzt die größte Senkung (v472). v465 und v468 ließen Lieberman schon im Januar 2015 wechseln, der Block der Startwahl kam auf 63 und 64, jetzt erst nach der Startwahl (v473, v474, Block im Anspruch).

### Bewertung

| Punkt | Befund |
| --- | --- |
| Verhindern (316) | hält das Band (v472 9 wie v464 9), Prüfpunkte ok. YB lehnt in Lauf 0 ab 2020 wiederholt Regierungen Likud, Bennett, Shas, UTJ ab, das Muster von 2019. VL bekommt die meisten Gutschriften (Regierung ablehnen, rund 40 je Messung), weil Optionen des größten Kandidaten mit der VL als einzigem Nein zählen. Das folgt der Regel, ist aber inhaltlich schwach (Frage FBB) |
| Chef bestimmt (315) | nicht im Standard, das Band hält nicht. Mit 315 verliert der Likud im Mittel 2019a 3 Sitze (v474 22,4 gegen v464 25,4, 2022 18,6 gegen 22,0), der neue Standard mit 315 kam mit Startwerten 100 auf 12 gegen 8 (v476 gegen v460, neu rot Likud 2021 und 2022, Rechte 2020 und 2022). Ursache, neue Personenparteien nehmen sofort Milieus des Likud (Partei Bennett die Traditionellen in 34, Partei Gantz die Russischsprachigen in 32 von 36 Läufen). 314 und 316 senken den Likud nicht (v466, v472). Frage FBC. Außerdem wirkt 315 nur mit FAV. Lieberman als Strippenzieher hat keinen Wunsch nach einem neuen Milieu (v470, YB geht 23 mal auf). Mit FAV nimmt YB in allen 36 Läufen die Säkulare Peripherie, der Anteil dort hält sich (v473 2022 16,7 % gegen 14,7 % ohne). Partei Gantz nimmt in 26 bis 32 Läufen die Russischsprachigen |
| Antiklerikaler Flügel (314) | nicht im Standard, das Band hält nicht. Allein mit FAV und FAT 12 gegen 9, im Standard mit 316 10 und 11 gegen 8 und 8 mit 316 allein (v479, v480 gegen v482, v483). Die Startwahl bleibt im Anspruch. Mit FAV hält YB die Peripherie (v466 2022 16,0 %), ohne FAV nicht (v479 3,2 %). Frage FBD |
| alle drei mit FAV und FAT | Startwerte 0 Band 9 wie ohne, Startwerte 100 12 (ohne die drei nicht gemessen, alle Vorschläge v455 11). YB bleibt eigene Partei in 31 bis 34 Läufen, geht 6 bis 10 mal auf (Standard 17 bis 18) |
| Prüfpunkt Likud unter 10 vor 2019 | je ein Lauf in v468, v469, v473. Spur v473 Lauf 32 und v469 Lauf 17, die Startwahl kippt schon (Likud 26 gegen ZU 30 und 27), keine Regierung, Neuwahl 2015, Partei Bennett mit 25 und 26 Sitzen, Netanyahu verlässt den Likud. Kein Zusammenhang mit den neuen Regeln gefunden, der Fall kommt im Standard nicht vor (Problemliste 98) |
| FAX (prio_gegen) | v471, Band 13, YB lehnt im November 2019 in drei Läufen eine Regierung mit Shas und UTJ ab, YB in der Peripherie hält sich. Band schlechter |
| Gegenprobe gemeinsame Liste Likud mit YB | weiter möglich, Standard 8 und 11 Läufe, mit allen drei und FAV 16 und 20, mit FAX 27 (echt einmal, 2013). Häufiger als echt (Problemliste 97) |
| Gegenprobe Kulanu zum Likud | bleibt (3 bis 6 je Messung) |
| Gegenprobe Likud zu Mitte-links und YB in religiöse Partei | Prüfpunkte, 0 außer v457 und v470 (je ein Lauf Likud außerhalb des rechten Lagers) |
| Feste Tests | alle 12 grün mit 314 bis 316 (s438), mit 314 und 316 (s439) und mit dem Stand für den Großlauf (313 und 316, s440) |
| Likud schließt sich außerhalb des rechten Lagers an | v475 Lauf 25 (2024) und v480 Lauf 24 (2022). In v475 ist der Likud ein Rest mit 5 Sitzen, Netanyahu hat eine eigene Partei mit 25, der Rest unter Barkat geht zur Partei Gantz. Im Stand für den Großlauf (v482, v483) nicht |

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag | Schalter, Messung |
| --- | --- | --- | --- | --- |
| FAR | Zählt beim Anschluss die eigene Kernachse dessen, der sich anschließt? | YB gibt beim Anschluss an den Likud sein Profil auf (Religion −70 gegen +20), das Gespräch prüft die Religion aber nicht, weil sie dem Likud wenig wichtig ist | ja, Gespräch nur, wenn jede eigene Kernachse höchstens 50 auseinander liegt | KT_AN=anschluss_eigenkern, v449 |
| FAS | Kostet der Anschluss den Chef der kleineren Partei die Spitze? | Lieberman wäre nur noch Minister unter Netanyahu. Bei der Gründung zählt die Spitze (+20 mal Ämtergewicht), beim Anschluss fehlt das Gegenstück | ja, −20 mal Ämtergewicht, beim Egoisten dreifach | KT_AN=spitze_preis, v450 |
| FAV | Ist Lieberman Volkstribun statt Strippenzieher? | Startdaten Strippenzieher, die Tabelle der Typen nennt „Lieberman 2018“ als Vorbild des Volkstribuns. Folgen, Eigenständigkeit 1,5, er zieht die Partei zu neuen Milieus, will lieber das Gesetz als ein Ressort | nach der Messung | KT_AN=lieberman_volkstribun, v451 |
| FAT | Not erst ab 20 % Chance zu scheitern? | Befund 115 meinte etwa 4,3 %, mit der Unsicherheit aus zwei Teilen liegen 10 % heute bei etwa 4,65 % | ja | KT_AN=not_20, v452 |
| FAU | Weniger Bewegung bei fester Bindung? | wirkt nur auf BEWEG_P, bei YB klein, dämpft aber den Trend wie in v444 Lauf 17 | nur zusammen mit FAT | KT_AN=not_bindung, v453 |
| FAW (erledigt durch 314 und 315) | Setzt in einer Personenpartei der Chef die Zielmilieus (Doc Parteitypen) statt des Machtkampfs der Mitglieder, und wie weit darf er dabei außerhalb einer Spanne liegen? | Neu gefasst in Abschnitt 7. Zwei Wege, FAW 1 (in der Not wie ein pragmatischer, ohne Machtkampf) und FAW 2 (10 Punkte Toleranz für den, der zieht) | nach der Messung | KT_AN=personen_not (v456, v457, v458, v462, v463), KT_AN=richtung_toleranz (v461, v462, v463) |
| FAX | Zählt die eigene wichtigste Priorität gegen Partner mit Gegenhaltung bei allen Typen, nicht nur beim Kerninteresse der Klientelparteien? | Lieberman ging 2019 nicht mit Shas und UTJ, im Spiel zählt sein Wehrdienst in der Bildung gar nicht | ja, −30 bei der wichtigsten des Partners, sonst −10, mal Inhaltegewicht, Mitglieder mit eigenen Prioritäten | KT_AN=prio_gegen, v471 |
| FAY | Darf der Likud in der Säkularen Peripherie 2015 durch den antiklerikalen Flügel 1,6 Punkte verlieren? | der Flügel nimmt YB-Wähler aus dem Hauptflügel, dort war der Likud Hauptpartei | ja, die Sitze bleiben, und es entspricht der Herkunft der YB-Wähler. Sonst Anteil 4 % (gemessen YB 16,5 %, Likud 30,3, also −0,9) | KT_SEK_ANTI |
| FAZ | Erzeugt eine Drohung gegen eine Lebenslage auch Empörung wie bei Kerninteressen? | 316 nutzt die Drohung gegen Lebenslagen nur für die Gutschrift beim Verhindern | nein, erst nach eigener Messung, die Empörung ist an 2022 und 2026 geeicht | keiner |
| FBA | Darf der Chef einer Personenpartei schon vor der Startwahl die Richtung ändern? | die Startwahl ist an 2015 geeicht, Lieberman wechselte im Januar 2015 und der Block kam auf 63 und 64 | nein, erst nach der Startwahl (so gebaut, S) | keiner |
| FBB | Zählt beim Verhindern einer Regierung jede Option des größten Kandidaten mit nur einem Nein? | die VL bekommt so rund 40 Gutschriften je Messung für Regierungen, in die sie nie wollte, Jüdisches Heim „schützt“ arabische Bürger | nur Optionen, die der Kandidat in der Bildung wirklich versucht hat (Versuche aus formation) | keiner, nicht gebaut |
| FBC | Soll der Chef einer Personenpartei die Richtung sofort ändern dürfen, oder braucht auch seine Entscheidung Zeit? | mit 315 nehmen neue Personenparteien (Bennett, Gantz) gleich die Milieus des Likud, der Likud verliert 3 Sitze und das Band hält nicht. Lieberman braucht die Regel, um die Säkulare Peripherie zu nehmen | der Chef entscheidet ohne Machtkampf, aber über das Konto wie bisher mit seinem Druck allein (ohne Gegendruck der Mitglieder), dann dauert ein Wechsel etwa ein Jahr. Alternativ nur für Parteien mit Sitzen seit der letzten Wahl | KT_AN=personen_chef, gemessen v465, v474, v473, v469 |
| FBD | Kommt der antiklerikale Flügel trotzdem, mit kleinerem Anteil oder zusammen mit FAV? | der Flügel kostet im Standard 2 bis 3 Punkte im Band, ohne FAV nützt er YB nichts (Lieberman zieht nicht in die Peripherie), mit FAV hält YB dort 16 % | zusammen mit FAV entscheiden. Wenn FAV kommt, 314 mit 4 % (YB 2015 16,5 %, Likud −0,9) im nächsten Großlauf messen | KT_AN=sek_antiklerikal, KT_SEK_ANTI |

Alle Vorschläge zusammen v454, v455 (ohne FAW) und v457, v458 (mit FAW).
