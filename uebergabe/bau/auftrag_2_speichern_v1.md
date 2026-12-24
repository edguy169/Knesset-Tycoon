# Auftrag 2 v1, Spielstand, Namen, Chroniken, Editor

Du baust im Spiel Knesset-Tycoon (Python) alles, was um die Rechnung herum fehlt, also Speichern und Laden, die erfundenen Namen in der Anzeige, die Chroniken und die Daten für den Editor.

Arbeitsordner /home/claude/bau/speichern, Branch bau-speichern. Lies zuerst uebergabe/bau/schnittstelle_v1.md, sie ist verbindlich. Konzept in /home/claude/bau/konzept.md, neuere Regeln in uebergabe/doc_aenderungen.md (vor allem 416 bis 424). Entwürfe in /home/claude/bau/entwuerfe (HTML) und /home/claude/bau/bilder (PNG), Generatoren in /home/claude/bau/generator.

## Was entsteht, in dieser Reihenfolge

| Stufe | Inhalt |
| --- | --- |
| A | kern/speichern.py. Viel Zustand liegt nicht im Spielstand, sondern in Modulvariablen (waehler, regierung._V, koalition, modell, politiker, land, sys.modules["abgeleitet"], spiel.KI_STIMMEN, spiel._S_AKT und weitere). kern/reset.py kennt einen Teil davon. Suche alle selbst, etwa durch Vergleich aller Modulvariablen vor und nach 60 und 260 Wochen, und verlasse dich nicht auf diese Liste. Verweise zwischen Modulen auf dasselbe Objekt müssen nach dem Laden wieder dasselbe Objekt sein. Format sicher, versioniert, mit verständlichem Fehler bei kaputter oder fremder Datei |
| B | kern/anzeige.py und daten/namen.json. Echte Namen bleiben in der Rechnung, angezeigt werden nur die erfundenen. Quellen sind der Abschnitt „Fiktive Namen“ im Konzept, Doc-Änderung 416, generator/pol_namen.json, rename.py und texte.json. Auch Politiker, die im Spiel neu entstehen, und neue Parteien prüfen. Deutsch und Englisch für Gesetze, Optionen, Ressorts, Regionen und Milieus. Jede Meldung aus s.melde bekommt einen verständlichen Text in beiden Sprachen ohne echte Namen, ohne interne Kürzel und ohne Zahlen, die das Konzept verdeckt hält. Dazu alle Aufrufe von melde sammeln |
| C | kern/statistik.py. Chroniken ab 1948 aus daten/chronik_vor_2015.json, danach das laufende Spiel. Verläufe für Umfragen, Sitze, Wirtschaft. Wo der Kern einen Verlauf nicht merkt, wird er einmal je Woche mitgeschrieben, ohne Wirkung auf die Rechnung |
| D | Doc-Änderung 417, eine Alternativregierung ist auch möglich, wenn ein Partner auf Stufe 3 (Blockade) steht. Für einen Spieler immer möglich. Für Computerparteien hinter dem Schalter KT_AN=misstrauen_stufe3, Standard aus, weil das die geeichte Rechnung ändert. Miss mit höchstens 24 Läufen, was der Schalter bewirkt, und lege es Pascal als Frage mit Vorschlag vor |
| E | kern/editor.py. Startdaten lesen, ändern, prüfen und als eigenes Szenario ablegen, nach dem Abschnitt Editor im Konzept und den Entwürfen Editor*. Das Szenario 2015 selbst bleibt unverändert |

## Fertig, wenn

- Test, 3 Startwerte, sichern in Woche 40, 100 und 230 (auch mitten im Wahlkampf und während der Regierungsbildung), in einem neuen Prozess laden, 60 Wochen weiterrechnen, Chronik, Sitze und Zufallsstand gleich wie ohne Sichern
- Test, 260 Wochen spielen, keine angezeigte Meldung enthält einen echten Namen aus den Startdaten oder ein internes Kürzel, in beiden Sprachen
- `python3 tests/abdruck.py 260` gleich ist und alle festen Tests grün sind

## Arbeitsweise

Es gelten die gemeinsamen Regeln am Ende der Schnittstelle. Partie gibt es noch nicht, baue zum Testen eine kleine Klasse mit s, spieler, am_zug und optionen. Die Maschine hat 2 Kerne und zwei andere Agenten arbeiten gleichzeitig, also höchstens ein Prozess mit Rechnung zugleich. Committe nach jeder Stufe und pushe den Branch bau-speichern. Halte nicht an, auch nicht, weil dein Gesprächsplatz knapp wird. Lege dann einen Zwischenbericht ab und arbeite weiter, bis der Auftrag erfüllt ist. Fragen an Pascal sammelst du im Bericht mit einem Vorschlag, in einfachen Worten, und baust solange den Vorschlag markiert ein.

Bericht auf Deutsch, kompakt, nach uebergabe/bau/bericht_2_speichern.md. Inhalt Stand je Stufe, was nicht geht, Fragen, Änderungen der Schnittstelle. Sag ehrlich, was nicht geprüft ist. Commit-Endung
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
