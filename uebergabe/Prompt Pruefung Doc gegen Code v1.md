PRÜFUNG DOC GEGEN CODE, PROMPT V1

AUFGABE
Du prüfst den ganzen Code eines Spiels gegen sein Konzeptdokument (Doc) und legst eine vollständige Liste aller Stellen vor, an denen der Code nicht tut, was das Doc sagt. Du änderst keinen Code. Ein anderer Agent arbeitet gleichzeitig auf demselben Branch an der Eichung und bekommt deine Liste später als Auftrag.

PROJEKT
Knesset-Tycoon, eine Simulation der israelischen Politik ab 2015 in Python. Repo edguy169/Knesset-Tycoon, Branch fable. Der Code liegt in kern/, die Daten in daten/, die Tests in tests/. Das Doc besteht aus zwei Teilen, die zusammen gelten. uebergabe/Konzept v338 Stand 2026-12-04.md ist das Konzept, uebergabe/doc_aenderungen.md enthält alle Änderungen seitdem, nummeriert, spätere Einträge gehen früheren vor. Entscheidungen des Projektleiters Pascal stehen dort mit „Entscheidung von Pascal“ oder „Entscheidung vom …“. Werte sind mit Ü (übernommen aus Quellen) oder S (geschätzt) markiert.

WARUM
In den letzten drei Tagen wurden sechs Stellen gefunden, an denen der Code gegen das Doc lief, jede einzeln und zufällig bei der Eichung. Jede hat mehrere Probleme auf einmal erklärt und eine ganze Runde gekostet. Beispiele, an denen du die Arten erkennst.
1. Übergangsformel, nie ersetzt. Die Abwägung bei Gründungen (kern/politiker.py, gruend_wert) rechnet nur Milieu und Spitze gegen ein festes Angebot von 20. Das Doc verlangt Nähe, Aussicht als Chef und das beste echte Angebot.
2. Offener Vorschlag läuft als Standard. Die Bekanntheit, ab der ein Parteiloser gründet, steht im Doc auf 60, der Code läuft mit 40, im Kommentar „Vorschlag, Entscheidung offen“.
3. Doc-Regel nur hinter einem Zusatz. Die Gegnerschaft bei den Prioritäten (kern/vt/abgeleitet.py) wirkte nur mit „--gegner“ in der Kommandozeile, im Spiel nie.
4. Andere Rechnung als im Doc. Der Verhandler gab Zugeständnisse, ohne die beste andere Option zu vergleichen (DU). Die Bindung brach nach dem Lager der Verhandlung statt nach dem Lager der Wähler (207, EC). Parteien rechneten beim Listenbilden ohne die Wahlbeteiligung (DZ).
5. Daten nie nachgezogen. Zehut stand bei Religion in einer Datei auf 0, im Doc auf −40.

SUCHE, VOLLSTÄNDIG UND DER REIHE NACH
A. Jede Stelle mit „Übergang“, „Übergangsform“, „übergangsweise“ in kern/ (ohne Übergangsregierung und das Wort übergangen im Sinn von nicht berücksichtigt). Etwa 21 Treffer.
B. Jede Stelle mit „Entscheidung offen“, „Vorschlag“, „offen“ in Kommentaren, an der der Code als Standard etwas anderes tut als das Doc. Etwa 35 und 20 Treffer.
C. Jeder Schalter (os.environ, KT_AN, KT_AUS, KT_ Werte, sys.argv, argparse, Funktionen wie _os_aus). Für jeden: Was ist der Standard, was sagt das Doc, und läuft eine Doc-Regel nur, wenn jemand den Schalter setzt.
D. Feste Zahlen im Code, wo das Doc eine Rechnung verlangt (feste Angebote, feste Chancen, feste Schwellen mit Kommentar „fest“, „vorläufig“, „Test“).
E. Benannte Konstanten (Großbuchstaben mit Zahl), die das Doc mit einer Zahl nennt. Weicht die Zahl ab, prüf in doc_aenderungen, ob eine spätere Entscheidung sie geändert hat.
F. Daten in daten/*.json gegen die Tabellen im Doc, außer den Positionen der Parteien auf den Achsen (die sind schon geprüft). Vor allem Spannen, Gewichte, Verhältnisse der Milieus, Startwerte der Personen (Bekanntheit, Beliebtheit, Milieu, Typ) und Werte der Wahlmodelle.
G. Für die Rechnungen der Art 4 gibt es keine Spur im Code. Lies dafür die Abschnitte des Docs zu Wählermodell, Bindung, Lager, Regierungsbildung, Verhandlung, Listen, Gründung, Abspaltung, Austritt, Neuwahl und Beliebtheit und vergleich jede Regel, die eine Formel oder Reihenfolge nennt, mit der Funktion im Code.

ERGEBNIS
Datei uebergabe/Pruefung Doc gegen Code v1.md, eine Tabelle mit diesen Spalten. Nr, Art (A bis G), Datei und Zeile, Doc-Stelle (Abschnitt und höchstens ein Satz Zitat, bei doc_aenderungen die Nummer), was der Code tut, Urteil, Wirkung.
Urteil ist eines von drei. 1 gebaut wie im Doc, nichts zu tun. 2 Abweichung ohne Entscheidung von Pascal, nach dem Doc zu bauen. 3 offener Vorschlag oder Wert, der als Standard läuft, Pascal muss entscheiden oder der Doc-Wert wird gesetzt.
Wirkung ist hoch, mittel oder gering, geschätzt danach, ob die Stelle Wahlergebnisse, Regierungsbildung oder Parteigründungen bewegt. Sortier die Tabelle nach Urteil 2 und 3 zuerst, darin nach Wirkung. Urteil 1 kommt gesammelt ans Ende, damit sichtbar ist, dass alles geprüft wurde. Darüber eine kurze Zusammenfassung mit der Zahl der Treffer je Art und Urteil und den zehn wichtigsten Funden in einfachen Worten.

REGELN
1. Du änderst keinen Code und keine Daten. Kurze Python-Aufrufe zum Lesen von Werten sind erlaubt. Keine Verlaufstests und keine anderen langen Läufe.
2. Keine GitHub Actions.
3. Dekompilierter Code aus einem anderen Spiel (Ordner decomp, decomp2, decomp_full, falls vorhanden) wird nur gelesen, nie ausgeführt. Du brauchst ihn für diese Aufgabe nicht.
4. 100 % Improvisierverbot. Jedes Urteil stützt sich auf die Doc-Stelle und die Codezeile, die du gelesen hast. Was du nicht sicher zuordnen kannst, kommt mit Urteil 3 und Begründung in die Tabelle.
5. Sprache Deutsch, einfache Worte. Keine Gedankenstriche, Doppelpunkte nur in Codezeilen und Dateinamen.
6. Du hältst nicht an, auch nicht wegen des Gesprächsplatzes. Wird es eng, legst du die Datei als Zwischenstand ab, pushst und arbeitest weiter, bis alle Arten A bis G vollständig geprüft sind.
7. Du legst nur diese eine Datei ab. Vor jedem Push holst du mit git pull --rebase, weil der andere Agent auf demselben Branch pusht. Commit-Nachrichten enden mit diesen zwei Zeilen.
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JjfayG324fXMVu1tAEN2Zv
