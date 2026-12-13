# Bericht v37 (13. Dezember 2026, Folgeauftrag zu Bericht v36, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v417 (v392 mit 295, 296, 297, 299, 301), Stand c3d379a |
| Jetzt | dazu 300 (FAM 4) und 302 (Doc-Zeile FAM 1), feste Tests grün (12) |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 303, Fragen ab FAN, Problemliste ab 82 |

## Schritt 1, FAM 4 und FAM 1

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FAM 4 | 300 in den Standard | KT_AUS=empoerung_richtung, doc_aenderungen 300 nachgetragen, feste Tests grün (12) |
| FAM 1 | Gantz nicht über den Ärger, Doc-Zeile nur Bennett 2021, Faktor 1 | doc_aenderungen 302, Problemliste 75 und 76 geschlossen |

## Schritt 4 vorgezogen (Diagnose ohne Rechenlauf), FAM 2 warum UTJ das Kulturbudget will (uebergabe/diag/utj_kultur.py, Stand 2015, mit kleinen Ministerien)

| Partei | Kultur und Sport | woher | Wissenschaft | Landwirtschaft | Tourismus | Aliyah |
| --- | --- | --- | --- | --- | --- | --- |
| UTJ | 0,60 | Kultur- und Sportbudget (Haltung mehr, Gewicht 0,6), Verteilung der Kulturförderung 0 | 0,60 | 0,60 | 0,60 | 0,60 |
| Likud | 1,08 | Verteilung der Kulturförderung | 0 | 0 | 0 | 0 |
| Jüdisches Heim | 0,88 | Verteilung der Kulturförderung | 0 | 0 | 0 | 0 |
| Kulanu | 1,98 | Verteilung 1,08, Budget 0,90 | 0,90 | 0,90 | 0,90 | 0,90 |
| Shas | 1,77 | Budget 0,90, Verteilung 0,88 | 0,90 | 0,90 | 0,90 | 0,90 |

Befund. Kein Fehler in Daten oder Code. Die Verteilung der Kulturförderung (B3 e) ist für UTJ wie im Entwurf 0. Der Wert kommt aus dem Kultur- und Sportbudget, einem der neuen Budgets mit Betrag auf der Achse Wirtschaft (B3, Start 35 wie die übrigen Budgets für Leistungen). Jede Partei links auf der Wirtschaft will mehr von jedem Budget, UTJ deshalb alle kleinen Budgets gleich stark (je 0,6), nicht Kultur im Besonderen. Probe, das Kulturbudget nur für Parteien mit Säkularem Zentrum, Säkularer Peripherie oder Traditionellen als Zielmilieu zählen lassen. Die Verteilung 2015 mit B und FX bleibt in Lauf 0 genau gleich (Kultur beim Jüdischen Heim, UTJ Landwirtschaft und Wissenschaft, Justiz beim Likud), die Probe ist deshalb wieder entfernt. Kultur bei UTJ gab es nur mit 298, das verworfen ist. B bleibt aus, Problemliste 78 bleibt als Befund. Eigentliche Ursache in B, UTJ nimmt nach Gesundheit zwei kleine Ressorts für seinen Anspruch, echt verzichtete UTJ auf Minister (Litzman als Vizeminister).

## Schritt 6 vorgezogen, UTJ, Größe des Milieus (uebergabe/diag/utj_wachstum.py, Lauf 0, gegen Quellen)

| Jahr | Spiel, Ultraorthodoxe wahlberechtigt | Spiel, Anteil (Basis 5,88 Mio. 2015, Register mit Ausland) | Quelle |
| --- | --- | --- | --- |
| 2015 | 514.070 | 8,74 % | IDI Statistical Report 2016, Ende 2015 etwa 950.000 Ultraorthodoxe (11 % der Bevölkerung). Mit dem Erwachsenenanteil des Docs (45 %) etwa 428.000, bei 5,3 Mio. Wahlberechtigten im Land (Zentralbüro für Statistik) etwa 8,1 % |
| 2019 | 585.816 | 9,21 % | keine direkte Zahl gefunden |
| 2022 | 639.898 | 9,53 % | Zentralbüro für Statistik zur Wahl 2022, 11 % der Wahlberechtigten im Land (6,2 Mio., also etwa 680.000) |
| 2026 | etwa 710.000 (Fortschreibung) | | Zentralbüro für Statistik zur Wahl 2026, 10,5 % der 6,5 Mio. Wahlberechtigten im Land, etwa 684.000 |

Befund. Die Daten sind nicht falsch. In absoluten Zahlen liegt das Spiel 2015 etwas über der Schätzung aus Bevölkerung und Erwachsenenanteil, 2022 etwas unter der gerundeten Zahl des Zentralbüros, 2026 etwas darüber. Die Anteile im Spiel sind kleiner als die des Zentralbüros, weil das Spiel auf das Register mit den im Ausland Lebenden hochrechnet (etwa 10 % mehr), nicht weil Ultraorthodoxe fehlen. Keine Berichtigung. UTJ bleibt bei 6 Sitzen, weil es im Milieu nur etwa die Hälfte holt und Shas den Rest (2021 kippt es im Lauf 0 auf 40 zu 38 %), Problemliste 70 bleibt als Befund.
