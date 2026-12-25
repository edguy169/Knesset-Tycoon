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
| misstrauensvotum | braucht partner (Liste der Fraktionen), angebot ist freiwillig und hat dieselbe Form wie bei der Frage „verhandeln“. pruefen liefert Sitze, Farbe je Partner und einen Vorschlag |
| option_setzen(name, wert) | neu. Historische Ereignisse und Sprache gehen im laufenden Spiel, Kommunalwahlen nur beim Start |
| s.umfragen_institute | Sitze je Institut A, B, C der letzten öffentlichen Umfrage |
| s.fin[Partei]["mitglieder_gruende"] | Eintritte (plus) und Austritte (minus) im laufenden Jahr nach Grund, abgang, schwankung, obergrenze, politiker, buero, wahl, werbung, enttaeuschung, zusammenschluss. Frühere Jahre in mitglieder_gruende_jahre. Die Oberfläche braucht dafür Texte mitglied_abgang und so weiter |
| s.veranstaltungen | gelaufene Großveranstaltungen aller Listen (Tag, Liste, Region) |
| Umfrage im Detail | dazu lebenslagen, laune je Anteil, themen, internet |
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
| Dürfen Parteien so viel ansparen (siehe Geld der Parteien)? Noch nicht geändert, weil es auch die Computerparteien trifft | laufendes Monatsgeld nur aus der Knesset, die Räte zahlen nur das Wahlkampfgeld nach der Kommunalwahl |

## Geld der Parteien (Hinweis der Oberfläche, 347 Mio. Schekel)

Spieler und Computer rechnen mit denselben Regeln, für den Spieler fehlt keine Einnahme und keine Ausgabe. Gemessen Likud, Startwert 1, Ende 2018, in Mio. Schekel, der Spieler gibt nichts aus

| Kommunalwahlen | wer | Vermögen | Monatsgeld Knesset | Monatsgeld Räte | Beiträge | Unterhalt | Werbung |
| --- | --- | --- | --- | --- | --- | --- | --- |
| realistisch | Computer | 141 | 123 | 56 | 26 | 95 | 77 |
| realistisch | Spieler | 242 | 87 | 50 | 13 | 88 | 0 |
| Arcade | Computer | 269 | 119 | 192 | 25 | 95 | 144 |
| Arcade | Spieler | 364 | 85 | 129 | 16 | 80 | 0 |

- Startgeld (Ausgabengrenze plus ein halbes Jahr Unterhalt) und Wahlkampfgeld nach der Wahl kommen dazu. Das Konzept zahlt beides ohne Nachweis, geprüft wird dort nur die Obergrenze der Ausgaben. Eine Regel, nach der ungenutztes Wahlkampfgeld zurückgeht, steht im Konzept nicht, zurückgezahlt wird nur ein zu hoher Vorschuss, das ist gebaut.
- Der große Posten ist das Monatsgeld der Räte. In Arcade gibt es 17 Räte für das ganze Land, zusammen bringen sie allen Parteien etwa 240 Mio. im Jahr, die Knesset nur etwa 118 Mio. Das Konzept schreibt das Monatsgeld ausdrücklich auch den Stadträten zu, die Höhe folgt aus seiner kommunalen Einheit (56 Schekel je Wahlberechtigtem).
- Frage an Pascal unten, geändert ist nichts.

## Was nicht geht oder nicht geprüft ist

| Punkt | Genau |
| --- | --- |
| Bild der Parteien und Kandidaten, Stimmung und Prioritäten in der Umfrage im Detail | fehlt. Das Konzept nennt sie, sagt aber nicht, welche Zahl gemeint ist |
| künftige Termine der Großveranstaltungen von Computerparteien | gibt es nicht, der Computer plant jede Woche neu. Mitgeschrieben werden die gelaufenen |
| Regionale Umfrage | Werte des Milieus im ganzen Land mit dem größeren Fehler der Region, wie beim Computer |
| koalition.misstrauen (Teil 2) und das Votum des Spielers (koalition.alternativregierung) | machen dasselbe zweimal, sollten nach dem Zusammenführen eine Funktion werden |
| Sichern | mit kern/speichern.py aus Teil 2 in einer Kopie geprüft, mitten in einer offenen Frage gesichert, geladen und 20 Wochen weitergespielt, Ergebnis gleich. Nicht geprüft im zusammengeführten Kern |
| seltene Fragen im echten Verlauf (Einheitsregierung, Tempelberg, Rotation, Präsidentenwahl, Verzicht gegen Zusage) | gebaut, aber nicht oder nur einzeln geprüft |
| Spielgefühl und Balance, etwa die Punkte bei Anschluss und Fusion | nicht geprüft, dafür braucht es Läufe mit Menschen |
| Verläufe nach 2019 mit Spieler | nicht geprüft, die Tests enden nach 260 Wochen |
| Tempo | mit Spieler rechnet eine Woche etwa 1 bis 3 Sekunden statt 0,2, weil vor jedem Schritt der Stand gemerkt wird |
