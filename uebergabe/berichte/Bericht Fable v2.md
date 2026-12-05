# Bericht Fable v2 (5. Dezember 2026, mittags)

Fortsetzung von Bericht v1. Stand ist der Verlaufstest v75 mit 36 Läufen auf dem Branch fable. Einzelheiten in uebergabe/Problemliste v3.md, alle Regeländerungen als Suchen und Ersetzen in uebergabe/doc_aenderungen.md (Punkte 10 bis 20), die Tests unter uebergabe/berichte/ (verlauf_v66 bis v76). Ü heißt belegt oder gemessen, S heißt frei gesetzt.

## Das Kritische zuerst

| Punkt | Befund |
| --- | --- |
| nicht fertig | 9 von 27 Bandwerten liegen außerhalb (v62 waren es 6). Vier davon sind die arabischen Listen, zwei die obere Grenze des Likud (34 statt 35 und 36), drei die obere Grenze der Haredim (15 bis 15,5 statt 16) |
| die Zahl täuscht in beide Richtungen | der Likud lag in v62 nur im Band, weil er weit streute, die Mitte war 17 bis 25. Jetzt ist die Mitte 28,5 bis 30 und der Likud fehlt 2026 in 1 statt 9 Läufen. Die Bänder sind enger und die echten Werte liegen knapp über dem oberen Rand |
| der Test misst nicht nur Wahlen | er nimmt die Wahlabsicht an den echten Wahltagen, auch wenn im Lauf gerade keine Wahl ist. Bei den tatsächlichen Wahlen der Läufe liegt der Likud 2019 bis 2022 in der Mitte bei 27,5 bis 33 und die arabischen Listen bei 9 bis 16 (Skript uebergabe/diag/wahlen_echt.py) |
| Meretz, Yesh Atid, Tkuma, Otzma | fehlen weiter zu oft (2022 in 29, 16, 10 und 14 von 36 Läufen, Grenze 9). Die Ursache ist bei Meretz die Regel selbst, der Ausgangswert halbiert sich je Wahl und das Modell allein gibt Meretz 2,8 % |
| Zahl der Wahlen 2019 bis 2022 | Mitte 3, echt 5 |

## Was seit v1 gelöst ist

| Problem | Ursache | Lösung | Messung |
| --- | --- | --- | --- |
| Likud zerfällt ab 2021 | Druck aus Washington ließ ihn die Todesstrafe zurücknehmen, 62,5 Groll bei seinen Kompromisslosen, Abspaltung | Partei wägt Druck gegen Groll der eigenen Gruppen (S) | Abspaltungen vom Likud in 6 statt 28 von 36 Läufen, Likud fehlt 2026 in 1 statt 9 |
| Regieren kostet 6 Sitze je Wahl | Laune im Verlauf drei- bis zehnmal so groß wie im Doc angenommen | Faktor 0,015 statt 0,03 (S) | im Mittel 2,2 Sitze (Doc 2 bis 3 Punkte) |
| harte Gesetze gehen durch (Tempelberg, Abriegelung) | Likud ohne eigene Haltung stimmte zu | rote Linien zählen vorab als Kosten (S, Doc nennt sie bei Beträgen) | Unruhen 5 statt 12,5 je Lauf |
| Druck räumt Außenposten wegen des Baubudgets | Code nahm nicht das auslösende Gesetz zurück | wie im Doc | |
| Shas trägt den Ärger der Traditionellen | Umkehr der Laune galt auch bei Ärger | nur bei Freude (S) | Haredim Mitte 14 bis 15 |
| alle Wähler rücken nach rechts | Strömungen aus Protesten wegen der Sicherheit stapelten sich auf 25 Punkte | kein Stapeln (S) | rechts 57 bis 60 statt 59 bis 62, Yesh Atid fehlt 2019a in 2 statt 6 Läufen |
| Gantz wird geworben statt zu gründen | Angebot wurde nicht gegen die eigene Partei gewogen (stand im Doc) | wie im Doc | Gantz gründet in 8 statt 3 Läufen |
| Empörung überdeckt Verdruss | arabische Beteiligung 65 bis 69 % | Verdruss löscht Empörung, ab 50 ganz (S) | 48 bis 55 % |
| Wähler der Opposition bleiben zu Hause | Bilanz des Verdrusses traf jede Oppositionspartei | mal 1 minus Chance zu regieren (S) | Summe der Stimmen 2021 4,65 statt 4,1 Millionen |
| Netanyahu wird gestürzt | verlorene Sitze zogen bis 15 Punkte Zustimmung ab | Wahlbilanz nur als Bonus (S) | 6 statt 13 bis 19 von 36 Läufen |
| Tibi | Ansehen aus Sicht des ganzen Landes | 65 statt 40 (Entscheidung Pascal) | |

## Was nicht funktioniert hat

| Versuch | Ergebnis |
| --- | --- |
| Amtsbonus mal Gewicht des Anteils (v65) | 8 statt 6 Werte außerhalb, zurückgenommen |
| Ra'am darf die Liste ab Beziehungswert −25 verlassen (v74) | geht in jedem Lauf, aber ohne Folgen, die Liste tritt trotzdem gemeinsam an. Ra'am steht allein bei 2,4 % und käme nicht über die Hürde. Zurückgenommen |
| Abzug an der Hürde erst ab überwiegender Gefahr (v76) | Meretz 2015 in 24 statt etwa 7 von 36 Läufen drin, Yachad aber in 12 (echt draußen), Likud 2015 bei 28 statt 30, und 2019 fehlt Meretz trotzdem in 28 Läufen. 10 Werte außerhalb, zurückgenommen |
| Ärger über eine Kennzahl beim Minister des Ressorts (Vorschlag aus v3) | nicht gebaut, die Wohnpreise waren 2019 nicht der Grund für Kulanus Absturz |

## Was offen ist

| Problem | Was ich weiß | Vorschlag |
| --- | --- | --- |
| Meretz und die Mitte-links-Parteien | das Modell allein gibt Meretz 2,8 % und der Zionistischen Union 12,9 %, der Rest hing am Ausgangswert, der sich je Wahl halbiert | Entscheidung Pascal. Bei Parteien, die es 2015 schon lange gab, wandert der Ausgangswert in die Bindung, statt zu verschwinden. Er steht dort für treue Wähler, nicht für einen Neuigkeitsbonus |
| arabische Listen | Beteiligung stimmt jetzt, die Liste zerfällt aber nicht und Ra'am ist allein zu klein | Ra'am und Ta'al brauchen allein eine Chance auf die Hürde. Prüfen, ob die Aufteilung der Wähler auf die vier Parteien (Hadash 3,9, Balad 2,8, Ra'am 2,4, Ta'al 1,6 %) zu den echten Ergebnissen von April 2019 passt (Hadash-Ta'al 4,5, Ra'am-Balad 3,3 %) |
| Ansehen weiterer Politiker | Zoabi, Salah, Marzel, Ben-Gvir, Gopstein und Regev sehen aus Sicht des ganzen Landes gesetzt aus | Tabelle im Zwischenstand vom 5. Dezember, wartet auf Pascal |
| Wahlen 2019 bis 2022 | seit der Likud stabil ist, halten die Regierungen | eine Anklage gegen den Regierungschef senkt die Bereitschaft anderer Lager, mit ihm zu regieren (Pascal hat zugestimmt, noch nicht gebaut) |
| Kulanu | bleibt bei 6 bis 9 Sitzen, echt 4 | hängt am fehlenden großen Herausforderer in der Mitte |
| Tkuma, Otzma, Hadash 2026 | fehlen in 22, 31 und 10 Läufen | nicht untersucht |
