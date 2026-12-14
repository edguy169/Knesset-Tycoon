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
