# Bericht v39 (14. Dezember 2026, Nachtrag 1 zu Folgeauftrag zu Bericht v37)

Kurz, nur Auswertung und Doc. Der Folgeauftrag zu Bericht v38 folgt in Bericht v40.

| Punkt | Ergebnis |
| --- | --- |
| 1 FAO 1 | Doc-Zeile mit Datum als 308. Nach dem Großlauf jetzt im Standard (Folgeauftrag zu v38 Punkt 1), Schalter KT_AUS=aufgedeckt_ja |
| 2 FAO 2 | nein, Code bleibt hinter KT_AN=enthaltung_traegt, Entscheidung V gilt |
| 3 FAP | nein, Code bleibt hinter KT_AN=kandidat_junior |
| 4 FAQ | 307 bleibt, Entscheidung nach dem Großlauf |
| 5 | „keine Regierung aus der Wahl 2015“ zählt nur bei Block ab 61. Bei 60 Auskunft mit Zahl der Läufe. Großlauf 1, ab 61 0 Läufe, bei 60 9 von 300 (Läufe 17, 92, 116, 139, 203, 206, 228, 253, 273) |
| 6 | Minderheiten als Auskunft. Je Minderheit Lauf, Beginn, Ende, Dauer in Tagen, Koalition und Tolerierer (Liste mit VERLAUF_MINDERHEITEN=1), dazu Mitte, Anteil über 1 und über 2 Jahre, längste mit Lauf. Großlauf 1, 506 Minderheiten in 173 von 300 Läufen, Mitte 182 Tage, über 1 Jahr 29 %, über 2 Jahre 12 %, längste 2597 Tage (Lauf 165 ab 11. November 2019, Likud, Partei Gantz, Yesh Atid, toleriert von Partei Bennett und Shas) |
| 6 echt | Rabin, Shas verließ die Regierung am 14. September 1993, Arbeitspartei und Meretz mit 56 Sitzen, geduldet von Hadash und der Arabischen Demokratischen Partei (5 Sitze), ab Januar 1995 mit Yiud 59, bis zum 4. November 1995, 781 Tage (IDI, Wikipedia Twenty-fifth government of Israel, JTA) |
| 7 | Lücken. Fehlende Läufe werden genannt, unlesbare übersprungen, ohne Läufe endet die Auswertung ohne Fehler. Probe mit Ordner aus Lauf 0 und 2 (Lauf 1 fehlt), läuft durch und meldet „fehlende Läufe [1]“. Großlauf 1 (300 Läufe) läuft durch |
| 8 | Commit und Push auf fable |

Grenze der Auskunft 6. Eine Regierung ohne eigene Mehrheit erkennt die Auswertung an den Tolerierern (regierung_bw). Eine Regierung, die nach einem Austritt ohne Mehrheit und ohne Tolerierer weiterregiert, steht nicht in den JSON und fehlt in der Zählung.
