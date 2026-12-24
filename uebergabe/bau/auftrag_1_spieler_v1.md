# Auftrag 1 v1, der Spieler im Kern

Du baust im Spiel Knesset-Tycoon (Python) den Spieler ein. Bis jetzt spielt der Computer alle Parteien, im Kern kommt ein Spieler praktisch nicht vor. Danach kann ein Mensch jede Partei führen, bis zu 4 Menschen nacheinander an einem Rechner.

Arbeitsordner /home/claude/bau/spieler, Branch bau-spieler. Lies zuerst uebergabe/bau/schnittstelle_v1.md, sie ist verbindlich. Konzept in /home/claude/bau/konzept.md, dort vor allem „Mehrere Spieler“, „Gleiche Regeln für alle“, „Wie der Computer plant“, „Eigene Partei des Spielers“, die Zeilen „Spielerpartei“ und den Teil „Bildschirme“ mit der Spalte „Was der Spieler tut“. Die Entwürfe der Bildschirme liegen in /home/claude/bau/entwuerfe (HTML) und /home/claude/bau/bilder (PNG), sie zeigen, welche Knöpfe es gibt.

## Was entsteht

1. kern/spieler.py mit der Frage „ist diese Partei von einem Menschen geführt“ und der Liste offener Fragen. Ohne Spieler ist alles wie vorher.
2. kern/api.py mit der Klasse Partie wie in der Schnittstelle.
3. An jeder Entscheidungsstelle des Computers die Trennung in entscheiden und ausführen. Für Parteien mit Spieler entscheidet der Computer nicht mehr. Die Ausführung ist für beide dieselbe Funktion.
4. Alle Aktionen des Spielers. Leite die Liste aus der Spalte „Was der Spieler tut“ ab und lege sie als Tabelle in uebergabe/bau/aktionen.md an (Aktion, Quelle im Konzept, Funktion im Kern, Stand, Test).

Reihenfolge, jede Stufe wird fertig gemacht und committet, bevor die nächste anfängt.

| Stufe | Inhalt |
| --- | --- |
| A | Partie.neu mit Startparteien und eigener Gründung (auch Zehut), Zug beenden, mehrere Spieler, Zuschauer |
| B | eigene Partei, Wahlkampf (Region, Internet, Agentur, gemeinsame Liste, Städte), Gebäude, Kredit, Umfragen, Thema der Partei, Politiker (anwerben, anbieten, entlassen, Chef wechseln, Aufstellung), Mitglieder, Rat ablegen |
| C | Knesset, Gesetz einbringen mit Abstimmung, eigenes Stimmverhalten, Haltung ändern, Misstrauensvotum, Neuwahl, Austritt, Partner entlassen, Koalition erweitern |
| D | Regierungsbildung und Nachverhandlung aus beiden Rollen, Ressorts und Ministeramt, Zustimmung und Veto, jährliche Bestätigung, Verteidigung und Einsätze |
| E | Ereignisse, Listen, Stimmteilung, Fusion und Anschluss, Herausforderung des Chefs, Präsidentenwahl, Kommunalwahl mit Listen, Stimmteilung und Ratskoalition, Verhandlungen zwischen zwei Spielern |

Was mitten in der Woche an den Spieler geht, wird im Konzept in seinem nächsten Zug abgefragt. Wo die Wochenrechnung ohne die Antwort nicht weiterkann (Regierungsbildung nach der Wahl, Ereignis Listen vor dem Termin), lege fest, wie die Frage vor der Rechnung gestellt wird, und schreibe es in den Bericht.

pruefen() darf keinen Zufall aus s.zufall verbrauchen, sonst ändert Nachsehen den Spielverlauf. Der Spielstand muss sich sichern lassen, also keine Lambdas, Generatoren oder offenen Dateien in s oder Partie ablegen.

## Fertig, wenn

- ein Test spielt mit festen Startwerten je 260 Wochen als Likud, Yesh Atid, Shas, Hadash und eigene Neugründung über die api, beantwortet jede Frage und beendet das ohne Fehler. Ein weiterer mit 3 Spielern
- je Aktion ein Test, der Wirkung und Ablehnungsgründe prüft
- `python3 tests/abdruck.py 260` gleich ist und alle festen Tests grün sind

## Arbeitsweise

Es gelten die gemeinsamen Regeln am Ende der Schnittstelle. Die Maschine hat 2 Kerne und zwei andere Agenten arbeiten gleichzeitig, also höchstens ein Prozess mit Rechnung zugleich. Committe nach jeder Stufe und pushe den Branch bau-spieler. Halte nicht an, auch nicht, weil dein Gesprächsplatz knapp wird. Lege dann einen Zwischenbericht ab und arbeite weiter, bis der Auftrag erfüllt ist. Fragen an Pascal sammelst du im Bericht mit einem Vorschlag, in einfachen Worten, und baust solange den Vorschlag markiert ein.

Bericht auf Deutsch, kompakt, nach uebergabe/bau/bericht_1_spieler.md. Inhalt Stand je Stufe, was nicht geht, Fragen, Änderungen der Schnittstelle. Sag ehrlich, was nicht geprüft ist. Commit-Endung
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
