Folgeauftrag Opus zu Zwischenbericht v66 v1 (Knesset-Tycoon, Branch fable, 24. Dezember 2026)

Arbeitskopie wie im Zwischenbericht v66 (Zweig fable, Standard G13 ab a28ad97, Stand c4ce960). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Nach jedem Schritt committen und pushen. Keine GitHub Actions. Hier nur Messungen auf 72 Läufen und einzelne Läufe zum Zerlegen, Großläufe macht Pascal auf seinem Rechner. Nächste Nummern doc_aenderungen 415, Fragen FEF, Problemliste 225, Bericht v66.

ZIEL

Abschluss der Eichung. Erst alle Entscheidungen ins Doc und in die Dateien, ohne den Standard G13 zu ändern, dann „bereit für den Großlauf“. Pascal rechnet den letzten Großlauf auf genau diesem Stand. Danach Bericht v66 mit dem Strich und der Liste für die UI-Phase.

ENTSCHEIDUNGEN PASCAL ZUM ZWISCHENBERICHT v66

| Frage | Entscheidung |
| --- | --- |
| FEE | Vorschlag ja, so wie in G13. Für Politiker bleibt beim Groll über eine verhasste Partei in der Koalition der alte Auslöser (Milieus stehen sich mit −2 gegenüber), für Wähler und Beliebtheit gilt der Doc-Satz (Schmerzgrenze der Prinzipientreuen). Grund von Pascal: Für einen Wähler ist eine andere Partei zu wählen nur ein Kreuz an anderer Stelle. Ein Politiker, der die Partei wechselt, gibt sein Standing auf und fängt von vorne an, das ist eine viel höhere persönliche Hürde |
| 414 | ja, wie in G13 |
| FEB, Yesh Atid und Blau-Weiß | bekannte Abweichung |
| Union 2015 mit dem Likud in der Regierung | bekannte Abweichung |
| FEC, verfallene Stimmen rechts | bekannte Abweichung |
| FEA, 343 | bleibt aus, bekannte Abweichung |
| Likud unter 12 | bekannte Abweichung |
| Standing als Gegengewicht beim Austritt | nicht jetzt. Auf die Liste für nach der Veröffentlichung (Austrittsschwelle steigt mit dem, was ein Politiker aufgibt, Posten, Listenplatz, Aussicht auf den Vorsitz) |

AUFTRAG

1. Doc und Dateien, ohne Änderung am Spiel
a) doc_aenderungen 415 zu FEE mit Pascals Grund, als Änderung am Doc-Satz der Gegenreaktion für den Groll der Politiker. 414 so anpassen, dass er auf 415 verweist.
b) bekannte_abweichungen.md auf die Entscheidungen oben bringen (FEE nicht mehr als Frage, sondern als entschiedene Abweichung vom Wortlaut mit Pascals Grund).
c) Neue Datei uebergabe/nach_veroeffentlichung.md mit Punkten, die bewusst nicht mehr in die Eichung kommen. Erster Punkt das Standing beim Austritt wie oben, dazu aus den Problemlisten, was als Idee für später genannt wurde (Gespräche mit mehreren Partnern FED, Bindung nach Eignung der Spitze FEB Gegenvorschlag, 343). Je Punkt ein Satz, worum es geht, und die Nummer.
d) Prüfen, dass auf dem letzten Commit Standard ohne Schalter weiter gleich G13 ist (nur Dateien in uebergabe geändert). Kein neuer Gesamtlauf der festen Tests nötig, wenn sich am Spiel nichts geändert hat.

2. Großlauf
a) Kurzbericht im Chat „bereit für den Großlauf“ mit Commit. Pascal startet „Grosslauf starten v3.bat“ (main) mit Enter und lädt die ZIP hoch.
b) Bis dahin nichts mehr am Spiel ändern.
c) ZIP unter uebergabe/grosslauf/ auf main ablegen, prüfen, dass stand.txt den Commit nennt, mit zielrahmen.py auswerten. Auffällige Läufe hier mit demselben Startwert nachrechnen oder ähnliche Fälle in den 72 suchen.

3. Bericht v66
a) Zieltabelle mit G13 (300) neben G12 (300) und G11 (300).
b) Liste für den Strich wie v65 6e mit den Werten des Großlaufs. Werte in bekannte_abweichungen.md durch die aus G13 ersetzen.
c) Nur wenn etwas Absurdes neu auftritt (außer FDY), als Blocker an Pascal mit Vorschlag. Sonst „Stand für den Strich“ mit Commit melden.
d) Am Ende eine kurze Liste, was für die UI-Phase offen ist (nur Liste, nichts bauen).
e) Problemliste v66.
