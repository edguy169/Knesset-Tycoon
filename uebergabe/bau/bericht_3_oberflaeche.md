# Bericht Teil 3, Oberfläche

Branch bau-oberflaeche. Stand je Bildschirm in bildschirme_stand.md, Bauen unter Windows in anleitung_windows.md.

## Stand je Stufe

| Stufe | Stand |
| --- | --- |
| A Gerüst | fertig. Fenster, Brücke, Seitenwechsel ohne Neuladen, Heebo mitgeliefert, Deutsch und Englisch, start.py, Attrappe, Testserver |
| B Rahmen und Spiel | fertig. Sichern wartet auf einen Fehler im Kern (unten) |
| C Lesen | fertig, alle 73 Bildschirme mit echten Daten, vier davon mit Lücken im Kern (unten) |
| D Entscheiden | fertig gegen den Arbeitsstand von Teil 1. Alle Knöpfe gehen über pruefen und ausfuehren, für 44 Fragearten gibt es ein Formular. Ohne kern/api.py sind die Knöpfe gesperrt |
| E Editor, Zuschauer, Spieler, Paket | Zuschauer und bis zu 4 Spieler gehen. Editor zeigt alles, Speichern ist gesperrt, bis kern/editor.py da ist. Paket vorbereitet |

## Geprüft

| Prüfung | Ergebnis |
| --- | --- |
| tests/test_oberflaeche_seiten.py | 73 Seiten, Deutsch und Englisch, Woche 1, 30, 100 und 200, 1440x900 und 1280x720, keine Meldung |
| tests/test_oberflaeche_abdruck.py | 60 Wochen, alle Ansichten alle 5 Wochen aufgerufen, Fingerabdruck gleich |
| tests/test_oberflaeche_fragen.py | 28 Formulare mit gestellten Angaben auf Deutsch und Englisch, keine Meldung |
| tests/abdruck.py 260 | gleich |
| feste Tests | alle laufen ohne Fehler durch |
| tests/test_oberflaeche_spiel.py | spielt im Browser und füllt jede Frage aus, gegen Teil 1 und 2 zusammen in einer Kopie. 215 Wochen mit Maoz, 45 mit Kol Echad, 40 mit zwei Spielern auf Englisch, 20 mit vier Spielern, 25 mit gegründeter Partei. Kein Abbruch. Die gefundenen Textlücken sind behoben |
| Entwürfe | alle 73 neben der Seite angesehen, auf Deutsch in Woche 30 |
| Fenster | pywebview unter Linux ohne Bildschirm gestartet, Menü, neues Spiel und eine Woche gehen |
| Paket | PyInstaller läuft unter Linux durch, das gebaute Programm rechnet 3 Wochen |

## Nicht geprüft

| Was | Warum |
| --- | --- |
| Windows, Edge WebView2, bauen.bat | gibt es hier nicht |
| Rund 20 seltene Fragen im echten Spiel, etwa Veto, Eintritt, Tolerieren, Einheitsregierung, Bestätigung, Nominierung, Ratsangebot | kamen in den Testspielen nicht vor. Ihre Formulare sind nur mit gestellten Angaben gezeichnet (tests/test_oberflaeche_fragen.py), nicht mit der Folge im Kern |
| Gemeinsamer Staat, Präsidentenwahl 2021, Bezirkswahlen im Arcade | in den Läufen nicht erreicht |
| Englisch von Hand | nur Stichproben angesehen, der Rest nur durch den Test |
| Fragen auf Englisch | nur im Lauf mit zwei Spielern |

## Für Teil 1, Teil 2 und die Zusammenführung

| An | Punkt |
| --- | --- |
| Teil 2 | Sichern scheitert mit dem Kern von Teil 1, weil kern.spiel.SCHRITTE eine Lambda enthält. Mit ("kern.spiel", "SCHRITTE") in LASSEN in kern/speichern.py gehen Sichern, Laden und Löschen, in der Kopie geprüft |
| Zusammenführung | bau-spieler und bau-speichern geraten in kern/spiel.py, koalition.py, parteien.py und politiker.py aneinander. bau-oberflaeche ändert nichts in kern |
| Teil 2 | kern/editor.py fehlt. Die Oberfläche gibt Bruecke.szenario_sichern ein Dict aus Pfad und Wert, etwa „gesetz/Sperrklausel“. Die Anbindung kommt nach oberflaeche/aktionen.py, editor_sichern |
| Teil 2 | Regionen heißen in namen.json „Bezirk Tel Aviv außerhalb der Großstädte“, in den Entwürfen „Gusch Dan“ |
| Teil 1 | Es fehlen die Institute B und C (Wunsch s.umfragen_institute), Lebenslagen in der Umfrage im Detail, Gründe für Ein- und Austritte der Mitglieder, Großveranstaltungen der Computer, der Wechsel der Ereignisse im laufenden Spiel und die einzelnen Schritte der Regierungsbildung |
| Teil 1 | Beim Misstrauensvotum wählt der Kern die Partner, der Entwurf lässt den Spieler wählen |
| Teil 1 | Vor jedem weiteren Versuch fragt die Sondierung jeden Spieler neu, bei vier Spielern waren es 51 Fragen in 20 Wochen |
| Teil 1 | Maoz hatte 2018 im Testspiel 347 Mio. Schekel auf dem Konto. Der Tester gab wenig aus, die Höhe ist trotzdem einen Blick wert |

Änderungen an der Schnittstelle gibt es keine. Verläufe, die der Kern nicht merkt, liegen in partie.optionen["mitschrift"] und ["wahlen"], eigene Logos und Aussehen in ["parteien_ui"] und ["aussehen"].

## Fragen an Pascal, Vorschlag ist eingebaut

| Frage | Vorschlag |
| --- | --- |
| Ab wann ist Groll grün, gelb, orange, rot, schwarz? | 20, 40, 60, 80 |
| Wie genau sieht man den Groll in anderen Parteien? | nur geschätzt, mit 12 Punkten Fehler |
| Darf man sehen, dass ein Partner nur pokert? | ja, wie im Entwurf zum Stadtrat. Dann weiß man aber, dass man nicht nachgeben muss |
| Welche Farben gelten für Wohnpreise, Lage in den Regionen und Beziehungen? | vier Stufen, grün bis rot |
| Welche Beteiligung zeigt der Wahlabend? | die aus dem Modell, 75,5 % für 2015, echt waren es 72,3 % |
| Was steht im Lebenslauf vor 2015? | nichts, bis jemand Stationen schreibt |
| Mehrere Spieler an einem Rechner, soll der Bildschirm beim Wechsel verdeckt sein? | ja, bis der Nächste auf Weiter drückt |
| Gibt es Knöpfe für das Thema der Partei, den Dauerbefehl und den Austritt aus der gemeinsamen Fraktion? In den Entwürfen fehlen sie | ja, in Parteizentrale und Verteidigung |
