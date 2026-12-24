# Bericht Teil 2, Spielstand, Namen, Chroniken, Editor (25. Dezember 2026)

Branch bau-speichern. Alle Stufen A bis E sind gebaut. abdruck 60 und 260 gleich, alle festen Tests und die eigenen Tests grün.

## Stand

| Stufe | Stand | Geprüft mit |
| --- | --- | --- |
| Feste Reihenfolge | Die Rechnung hing an etwa 25 Stellen an der Reihenfolge von Mengen, die Python je Prozess neu würfelt. Eigener Commit 1c2b654, schon auf fable. Dazu 05af9be, eine Zeile in kern/verhindern.py, betrifft nur ein Protokoll | 4 PYTHONHASHSEED über 260 Wochen, Startwerte 1 und 2, dazu Startwert 3 über 420 Wochen in allen Feldern |
| A Speichern | kern/speichern.py sichert jede Modulvariable mit Daten als ein Netz von Objekten, ohne Liste von Hand. Kein pickle, Prüfsummen, Fassung, verständliche Fehler in beiden Sprachen. Datei 3 bis 6 MB, 0,2 bis 2 Sekunden | test_speichern_weiter (Startwerte 1 bis 3, Woche 40, 100, 230, mitten im Wahlkampf, gleich nach der Wahl, neuer Prozess, 60 Wochen weiter, alle Felder gleich), test_speichern_datei, test_speichern_zustand |
| B Anzeige | kern/anzeige.py, daten/namen.json. 262 Fassungen von melde haben einen Satz auf Deutsch und Englisch, auch die aus Teil 1. Neue Politiker, Parteien und gemeinsame Listen bekommen Namen aus den Pools des Konzepts | test_anzeige_meldungen, Startwerte 1 bis 3 über 260 Wochen, kein echter Name, kein Kürzel |
| C Statistik | kern/statistik.py, daten/chronik_en.json. Chroniken ab 1948 ohne Lücke, Verläufe für Umfragen, Sitze, Wirtschaft, Mitglieder, Milieus, Personen, Wohnpreise. Eine Zeile am Ende von spiel.woche schreibt mit | im selben Test, abdruck gleich |
| D Alternativregierung | Computerparteien hinter KT_AN=misstrauen_stufe3, Standard aus. Für Spieler hat Teil 1 die Aktion schon gebaut (alternative_moeglich) | 18 Läufe mit, 3 Läufe ohne Schalter |
| E Editor | kern/editor.py. Lesen, ändern, prüfen, ablegen, Spiel damit starten. daten/ wird nie beschrieben | test_speichern_editor, über 30 verschiedene Änderungen kommen im Spiel an, danach geht 2015 wie vorher |

Mit der echten Partie aus Teil 1 geprüft (Kopie unter /tmp, bau-spieler f49186f dazugemergt). Zwei Spieler, dreimal gesichert, zweimal davon mit offener Frage, neuer Prozess, 60 Schritte weiter, gleich. Szenario mit einem Spieler und einer Gründung gestartet, 120 Schritte gespielt, jede Meldung hatte einen Satz.

## Messung zu Stufe D

18 Startwerte, je 300 Wochen, Schalter an. In 6 Läufen stand ein Partner einmal auf Stufe 3 oder tiefer, in 3 Läufen gab es zusammen 4 Versuche, keiner hatte Erfolg. In diesen 3 Läufen blieben die Wahltermine gleich wie ohne Schalter, die Sitze des Likud weichen um höchstens 3 ab (nur diese verglichen).

## Zusammenführen

| Was | Genau |
| --- | --- |
| Konflikte mit bau-spieler | drei kleine. koalition.py, misstrauen_pruefen von Teil 1 behalten und den Block MISSTRAUEN_STUFE3 darunter. kommunal.py, Zeile von Teil 1 mit HUERDE_RAT statt 0.75. spiel.py, siehe nächste Zeile |
| spiel.py | die Zeile „from . import statistik as _ST; _ST.woche(s)“ gehört an den Anfang von _w_datum, vor s.datum +=. Sonst fehlen Verläufe und die Namen neuer Parteien |
| Editor in der Oberfläche | in oberflaeche/aktionen.py editor_sichern ersetzen durch „return editor.sichern_pfade(daten, ordner)“. Versteht alle Pfade aus editor.js. Gibt ok, grund, pfad, probleme zurück, Texte in editor.grund_text(grund, sprache) |
| Spiel mit Szenario | editor.neue_partie(editor.lesen(pfad), startwert, spieler, optionen) statt Partie.neu. Hängt sich selbst in api.VORBEREITEN ein. Der erste Aufruf dauert 10 bis 20 Sekunden. In der Oberfläche fehlt noch die Auswahl des Szenarios beim Spielstart und ein Feld für seinen Namen |

## Änderungen der Schnittstelle, die alte Form geht weiter

| Datei | Neu |
| --- | --- |
| speichern | loeschen(pfad), merken(partie) und zurueck(bündel) im Arbeitsspeicher, frisch() vor einem neuen Spiel (Teil 1 hat dafür api.frisch), Endung .ktspiel. liste gibt auch parteien und fehler zurück, beschädigte Dateien stehen mit Kürzel darin. SpielstandFehler hat grund und text(sprache) |
| anzeige | partei(name, datum, sprache), milieu, datum, frau, rabbiner, partei_bedeutung, meldung_art(eintrag). Art klein heißt Monatsbilanz |
| statistik | alle Chroniken mit sprache, dazu chronik_partei und lebenslauf. chronik_aemter gibt drei Listen in einem Dict |
| Spielstand | s.statistik, s.namen_anzeige, s.szenario, s.namen_szenario. Die Rechnung liest keines davon |

## Was nicht geht oder nicht geprüft ist

- Ein Spielstand von einem anderen Stand des Programms lässt sich laden, einfache Regelwerte kommen dann aus dem neuen Programm, Tabellen (Listen und Dicts) aus dem Spielstand. Zahl für Zahl gleich ist es dann nicht. Geprüft nur mit einem nachgebauten Fall.
- Das gepackte Windows-Programm ist nicht geprüft, weder Speichern noch der Editor, der den Rechenkern ein zweites Mal lädt.
- Editor. Neue Parteien und Politiker anlegen oder löschen geht nicht, ein zweites Wunschressort auch nicht (der Kern kennt je Partei eines). Kerninteressen nur aus den 16 vorhandenen Gesetzen und je Gesetz nur in eine Richtung. Ob geänderte Szenarien sich über viele Jahre vernünftig entwickeln, ist nicht gemessen, gespielt wurden bis 72 Wochen.
- Amtsantritte der Bürgermeister vor 2015 stehen nicht in den Startdaten, „seit“ ist dort leer.
- Die Bedeutung der Namen aus den Pools gibt es nur auf Deutsch, so stehen sie im Konzept.
- Seltene Meldungen (Krieg mit Ägypten, gemeinsamer Staat) sind über den Text im Code geprüft, nicht im Spiel gesehen. Die englischen Sätze hat kein Muttersprachler gelesen.
- Keine einzelne Messung hatte mehr als 21 Läufe. Alle Tests und Prüfungen zusammen waren mehr als 72 Läufe, weil mehrere Prüfungen nach Korrekturen wiederholt wurden.

## Fragen an Pascal

Der Vorschlag ist jeweils schon eingebaut, bei Frage 1 hinter dem Schalter.

| Nr. | Frage | Vorschlag |
| --- | --- | --- |
| 1 | Darf auch der Computer eine Regierung stürzen, die noch eine Mehrheit hat, wenn ein Partner blockiert? Spieler dürfen es schon | ja, einschalten. Es kommt selten vor und änderte in 18 Läufen keine Wahl. Der feste Fingerabdruck müsste dann neu geschrieben werden |
| 2 | Der Rabbiner von Eli Yishai hat in den Daten einen echten Namen. Wie soll er heißen? | Eliezer Abergel, aus dem Namenspool der Ultraorthodoxen. Rabbiner von Abspaltungen bekommen ihren Namen auch von dort |
| 3 | Im Editor kann man zwei Parteien eine eigene Beziehung geben, etwa Machar und Maoz auf minus 90. Soll sie immer bleiben oder mit der Zeit verblassen? | verblassen, die Hälfte nach 2 Jahren, wie alle Erinnerungen zwischen Parteien |
| 4 | Ändert man im Editor ein Gesetz zum Start, etwa Zivilehe für alle, soll das Land schon daran gewöhnt sein oder erst im Spiel darauf reagieren? | erst im Spiel reagieren, weil Wirtschaft und Stimmung auf die Gesetze von 2015 abgestimmt sind |
| 5 | Verschiebt man im Editor eine Partei, soll die Wahl im März 2015 anders ausgehen? | ja, sonst hätte die Änderung zum Start keine Wirkung |
| 6 | Echte Namen aus dem Ausland (Assad, der getötete General aus dem Iran) | ohne Namen, etwa „In Syrien stürzt das Regime.“ wie bei den USA |
