Folgeauftrag Opus zu Bericht v65 v1 (Knesset-Tycoon, Branch fable, 24. Dezember 2026)

Arbeitskopie wie in Bericht v65 v1 (Zweig fable, Standard G12 ab e90e83d, Stand 7b84c89). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Keine GitHub Actions. Hier nur Messungen auf 72 Läufen (0 bis 35, 100 bis 135) und einzelne Läufe zum Zerlegen, Großläufe macht Pascal auf seinem Rechner. Nächste Nummern doc_aenderungen 414, Fragen FEE, Problemliste 224, Bericht v66.

ZIEL

Das ist die letzte Runde der Eichung. Pascal: Das Spiel ist nicht 100 % realistisch, aber gut genug, und es war nicht als Großprojekt gedacht. Danach geht es an UI und Fertigmachen. Diese Runde behebt nur noch Fehler gegen das Doc und Daten mit Quelle, keine neuen Regeln. Am Ende steht ein Standard G13, ein einziger Großlauf auf Pascals Rechner und der Strich. Was dann nicht im Rahmen liegt, wird bekannte Abweichung mit Grund. Der Großlauf G12 entfällt, Pascal rechnet nur G13.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v65

| Frage | Entscheidung |
| --- | --- |
| 412 (Herzog Ruhewert 45 aus der Personentabelle) | ja, in G13 |
| FEB | keine neue Regel (Bindung nach Eignung der Spitze nein). Erst Punkt 1, danach bekannte Abweichung, wenn sich nichts nach dem Doc findet |
| FED | nicht bauen |
| FEC | Pascal: dass rechts zu wenig an der Hürde scheitert, ist doof. Nur Punkt 2, sonst bekannte Abweichung |
| FEA | 343 nur, wenn Punkt 3 erklärt, warum Gantz schwächer wird, und der Anker hält. Sonst bekannte Abweichung |
| Großlauf | nur einer, auf G13 |

1. VERHASSTE PARTEI, GESPRÄCHE UND EINTRITT DER UNION (FEB)
a) Doc, Gegenreaktion. „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt“, also über die Schmerzgrenze (Vorauswahl), nicht über das Verhältnis der Milieus. Bericht v65 1c prüft „verhasst“ über das Verhältnis (Zentrum zu Peripherie und Traditionellen 0, verhasst −2). Im Code für alle Stellen prüfen, wo „verhasst“ gebraucht wird (Gegenreaktion beim Eintritt, Beliebtheit des Chefs −10 bei Koalition mit verhasster Partei, Groll +30, Ärger der Wähler über Koalitionen, Gespräche nach 95, Unmut über die alte Regierung). Weicht der Code vom Doc ab, nach dem Doc berichtigen.
b) Prüfen, ob der Likud für die Prinzipientreuen des Friedenslagers (Zentrum) außerhalb der Schmerzgrenze liegt, und was mit a für die Union heißt, auf 72 Läufen (Union und Yesh Atid je Halbjahr 2015 bis 2018, Herzog, Blau-Weiß, Likud, Absurdes).
c) Union gleich nach der Startwahl mit dem Likud in der Regierung (G11 86 von 300, echt nie). Zerlegen (Summen der Union beim Beitritt, Abzüge, Gegenreaktion), Fehler gegen das Doc berichtigen. Bleibt es nach dem Doc so, mit Grund berichten.

2. VERFALLENE STIMMEN RECHTS (FEC)
Echt verfielen 2019a rechts rund 6 % (Neue Rechte 3,22 %, Zehut 2,74 %), im Spiel 1,2 %. Prüfen, ob die Neue Rechte (Abspaltung Bennett und Shaked Dezember 2018) im Spiel entsteht und wann, und warum sie selten allein an der Hürde scheitert. Prüfen, ob Zehut und die Neue Rechte beim Ereignis Listen nach dem Doc richtig abwägen (Chance zu scheitern aus den Umfragen, 413 gilt nur ohne Sitz). Nur Fehler gegen das Doc oder Daten mit Quelle beheben, sonst bekannte Abweichung mit Grund.

3. 343 UND GANTZ (FEA)
Erklären, warum Gantz mit 343 schwächer wird (Höchstwert 16,5 statt 19), obwohl er vorher in keiner Partei war (Liste mit Ya'alon, Telem, Yesh Atid, Bonus für das Amt, Lager). Ist das ein Fehler in 343 (trifft jemanden, den es nach dem Wortlaut nicht treffen soll), berichtigen und auf 72 Läufen messen. Hält dann der Anker von Gantz (19 bis 24) und Likud unter 12 wird nicht schlechter, 343 in G13. Sonst 343 aus und FEA bekannte Abweichung.

4. G13 UND GROSSLAUF
a) G13 = G12 mit 412 und dem, was aus 1 bis 3 nach dem Doc berichtigt ist. Auf fable als Standard committen, Standard ohne Schalter gleich G13 mit Schaltern auf 72 von 72.
b) Ein Gesamtlauf der festen Tests auf diesem Commit. Feste Tests nie lockern.
c) Kurzbericht im Chat „bereit für den Großlauf“ mit Commit und Inhalt von G13. Pascal startet „Grosslauf starten v4.bat“ (main, dfdd187) mit Enter bei den Schaltern und lädt die ZIP hoch.
d) Bis die ZIP kommt, Liste der bekannten Abweichungen als eigene Datei vorbereiten (uebergabe/bekannte_abweichungen.md), je Punkt Wert, Ziel, Grund in einfachen Worten, Problemliste. Sie geht in die UI-Phase mit.
e) ZIP unter uebergabe/grosslauf/ auf main ablegen und mit zielrahmen.py auswerten. Läufe auf Pascals Rechner sind nicht bitgleich, auffällige Läufe hier mit demselben Startwert nachrechnen oder ähnliche Fälle in den 72 suchen.
f) Liste für den Strich wie v65 6e mit den Werten des Großlaufs. Was nicht im Rahmen liegt, in bekannte_abweichungen.md. Nur wenn etwas Absurdes neu auftritt (außer FDY), als Blocker an Pascal mit Vorschlag.
g) Bericht v66 mit Zieltabelle oben, Abschnitten zu 1 bis 4, „Stand für den Strich“ mit Commit, Problemliste v66. Kurz am Ende, was für die UI-Phase offen ist (nur Liste, nichts bauen).
