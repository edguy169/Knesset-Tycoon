# Bericht 1, der Spieler im Kern (24. Dezember 2026)

Branch bau-spieler. Tabelle aller Aktionen und Fragen in uebergabe/bau/aktionen.md.

## Stand je Stufe

| Stufe | Stand |
| --- | --- |
| A Partie | fertig. Startparteien, Zehut, eigene Gründung, 1 bis 4 Spieler, Zuschauer. Ein zweites Spiel im selben Programm rechnet mit demselben Startwert jetzt gleich |
| B eigene Partei | fertig. Wahlkampf für Knesset, gemeinsame Liste und Städte, Agentur, Gebäude, Kredit, Rücklage, Umfragen, Thema, Haltung, Politiker, Aufstellung, Rat |
| C Knesset | fertig. Vormerken, passen, eigene Stimme, Notfall, Auflösung, Misstrauensvotum, Austritt, Partner entlassen, Koalition erweitern |
| D Regierung | fertig. Regierungsbildung aus beiden Rollen, Tolerieren, Ministeramt, Zustimmung, Veto, jährliche Bestätigung, Einsätze, Einheitsregierung |
| E Ereignisse | fertig. Listen in 3 Runden, Stimmteilung, Anschluss und Fusion, Herausforderung, Präsidentenwahl, Kommunalwahl, Verhandlungen zwischen Spielern |

## Wie Fragen gestellt werden

| Fall | Ablauf |
| --- | --- |
| die Woche kann ohne die Antwort nicht weiter (Regierungsbildung, Listen, eigene Runde, Angriff, Zustimmung, Bestätigung) | nach „Woche beenden“ bleibt die Rechnung stehen, stellt den Stand vor dem Schritt wieder her und legt die Frage vor. Mit der Antwort rechnet der Schritt von vorn und kommt wegen des gemerkten Zufalls an dieselbe Stelle. Im Spielstand liegt nie eine halbe Rechnung |
| alles andere (Bewerbung, Herausforderung, Nominierung, Abstimmung, Angebote zu Anschluss und Fusion) | steht im nächsten Zug da. Ohne Antwort gilt nach Ablauf die Standardantwort, nur die Herausforderung muss beantwortet werden |

## Änderungen der Schnittstelle

Die alte Form geht weiter, neu ist

| Punkt | Neu |
| --- | --- |
| zug_beenden | liefert dazu grund (frage_offen), wenn der Zug nicht endet |
| antworten | liefert dazu zug mit dem Ergebnis von zug_beenden, wenn die Woche nach der Antwort weiterlief. Die Meldungen der Woche stehen dann dort |
| ausfuehren | grund „antwort_noetig“ heißt, die Aktion wartet auf eine Antwort, auch von einem anderen Spieler. am_zug wechselt so lange zu ihm |
| Partie.neu | wirft ValueError mit dem Kürzel, vorher prüfbar mit Partie.start_pruefen und gruendung_pruefen |
| api.VORBEREITEN | Liste von Funktionen, die vor jedem neuen Spiel laufen. Der Editor (Teil 2) muss geänderte Startdaten dort einhängen, weil ein neues Spiel sonst alles auf den Programmstart zurückstellt |
| fragen | Feld bis, der Tag, an dem die Standardantwort gilt |

## Vorschläge, die schon eingebaut sind (Fragen an Pascal)

| Frage | Eingebauter Vorschlag |
| --- | --- |
| Wer die Koalition als Spieler verlässt, gilt der als Bruch? | ja, außer in den 26 Wochen nach einer gebrochenen Zusage oder nachdem ein für ihn schwarzes Gesetz beschlossen wurde |
| Wie oft fragt der Computer nach einem Nein wieder? | Gesetz im eigenen Ressort, Auflösung, Bewerbung, Anschluss und Fusion je nach einem halben Jahr |
| Wie viel Ärger macht eine Entlassung im Flügel? Das Konzept nennt keine Zahl | +15 Groll bei der Gruppe des Entlassenen, wie bei einem Chefwechsel |
| Was sind Plätze, Chef, Zusage und Gesetz bei Anschluss und Fusion wert? | je Platz 5, Chef 10 (Egoist dreifach), Zusage 20 mal Chance zu regieren, Gesetz 10 |
| Wie viele Wähler der übrigen Milieus gehen mit, wenn der Rat eine neue Partei gründet? | die Hälfte bei den Prinzipientreuen und Kompromisslosen, keine Pragmatischen |
| Wie oft darf der Ministerpräsident als Spieler eine Erweiterung versuchen? | alle 2 Wochen, wie der Computer ohne Mehrheit. Geht bei höchstens 62 Sitzen oder einem blockierenden Partner |
| Laufen verdeckte Schläge ohne Zutun des Spielers? | ja, nach der Position seiner Partei bei Sicherheit, bis er den Dauerbefehl selbst setzt |
| Verdeckter Einsatz auch gegen Hamas und Hisbollah? | ja, einmal im Jahr je Ziel, mit derselben Chance wie gegen den Iran |
| Zehut startet mit wie viel Geld? | wie jede neue Partei 10 Einheiten, vorher standen 80.000 Schekel im Code |
| Bekommt eine eigene Gründung den Neuheitsbonus? | ja, wie jede neue Partei mit bekannter Spitze |
| Wen schlägt eine Spielerpartei dem Präsidenten vor? | jeder Spieler darf auch sich selbst nennen, wie ein Egoist beim Computer |
| Wer entscheidet beim gemeinsamen Staat über Name und Flagge? | der Ministerpräsident, eine von drei Flaggen oder die alte |

## Was nicht geht oder nicht geprüft ist

| Punkt | Genau |
| --- | --- |
