NACHTRAG 1 ZU FOLGEAUFTRAG ZU BERICHT V37, nach Bericht v38. Stand da57595 auf fable, Stand für den Großlauf 8463eb6. Prompt Opus v1, seine Grundregeln und alle Folgeaufträge und Nachträge gelten weiter. Du hältst nicht an, weil dein Gesprächsplatz angeblich voll ist. Dann legst du den Bericht als Zwischenbericht ab und arbeitest weiter.

LAGE
Saubere Zerlegung. Der Großlauf läuft jetzt auf Pascals Rechner, mit dem Stand 8463eb6 und KT_AN=aufgedeckt_ja (Starter v2 auf main). Am Spielcode änderst du nichts, bis das Ergebnis da ist. Erlaubt sind Bericht, Doc und tests/verlauf/auswertung.py. Die Läufe liegen danach als JSON in der ZIP, die Auswertung kann also noch einmal darüber laufen.

ENTSCHEIDUNGEN ZU DEINEN FRAGEN
1. FAO 1 ja. Kommt nach dem Großlauf in den Standard, bis dahin über den Schalter. Doc-Zeile mit Datum.
2. FAO 2 nein. Entscheidung V bleibt, nur ein Ja trägt eine Minderheit. Ihr Vorbild ist der Mai 2019 (Block ohne Lieberman bei 60, Neuwahl), und eine Enthaltung, die trägt, würde das Patt ab 2019 eher noch seltener machen (Problemliste 86). Bei Block 60 ist eine zweite Wahl 2015 nach der Auswertung schon erlaubt (Grenze ein Drittel).
3. FAP nein, wie du vorschlägst.
4. FAQ ja, 307 bleibt im Großlauf. Entschieden wird danach.

AUSWERTUNG, NUR tests/verlauf/auswertung.py
5. Prüfung auf Absurdes, „keine Regierung aus der Wahl 2015“ nur noch bei einem Block ab 61 zählen. Bei 60 bleibt es eine Auskunft (Zahl der Läufe), geprüft wird es über die vorhandene Grenze ein Drittel.
6. Minderheiten als Auskunft, kein Prüfpunkt. Je Lauf jede Regierung ohne eigene Mehrheit mit Beginn, Ende, Dauer in Tagen und Tolerierern, dazu die Verteilung der Dauer über alle Läufe (Anteil über 1 und über 2 Jahre, längste mit Lauf). Echter Vergleich ist Rabin 1993 bis 1995 mit Duldung durch die arabischen Parteien, etwa 2 Jahre, Quelle selbst prüfen und eintragen.
7. Die Auswertung muss mit 300 Läufen und Lücken (fehlende Läufe) laufen, ohne abzubrechen. Probe mit einem Ordner aus 3 Läufen, in dem einer fehlt.
8. Commit und Push. Der Großlauf nimmt die Auswertung, die bei seinem Start auf fable lag. Die neue schicke ich danach getrennt über die Ergebnisse.

BERICHT
Bericht v39 und Problemliste v39, kurz, nach jedem Schritt fortschreiben, committen und pushen. Nächste Nummern doc_aenderungen 308, Fragen ab FAR, Problemliste ab 89.
