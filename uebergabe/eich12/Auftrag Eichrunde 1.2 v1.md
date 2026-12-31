AUFTRAG EICHRUNDE 1.2 (Knesset-Tycoon, v1, 31.12.2026)

Du eichst die Version 1.2. Gebaut ist alles, es fehlen nur noch passende Werte. Repo edguy169/Knesset-Tycoon, Branch fable, vorher den neuesten Stand holen. Nie auf main, keine GitHub Actions.

LIES ZUERST
1. kern/wahlneu.py (neues Wahlmodell, alle Werte oben in WERT)
2. kern/neuwahlschuld.py (Schuld an Neuwahlen)
3. In kern/milieus.py die Stellen zu 256 (Regieren kann Wähler gewinnen)
4. uebergabe/eich12/varianten.json und uebergabe/eich12/lauf.py (Messwerkzeug)
Das alte Wahlmodell und seine alten Ausgangswerte gelten nicht mehr. Alte Messungen (G1 bis G13) nur noch als Vergleich für das Ziel, nicht für die Werte.

SO MISST DU
- Ein Lauf bis Ende 2027 dauert etwa 100 Sekunden: python uebergabe/eich12/lauf.py <Variante> <Startwert> <Zieldatei>
- Du rechnest höchstens 72 Läufe je Messung. Einen Großlauf ab 300 Läufen startet Pascal selbst auf seinem PC, und erst ganz am Ende, wenn deine kleinen Messungen passen. Den Starter dafür gibt es schon (uebergabe/eich12/packen.py packt ihn als zip).
- Immer erst die Ursache messen, dann ändern. Eine Änderung je Messung, dieselben Startwerte vorher und nachher.
- Keine Gesamtläufe der Tests zwischendurch, nur die betroffenen Testdateien. Ein Gesamtlauf am Ende.

ZIELE, IN DIESER REIHENFOLGE
1. Kulanu. Echt 10 Sitze 2015, 4 im April 2019, danach auf der Liste des Likud. Im Spiel wächst sie auf 10 bis 28 Sitze. Bekannt ist:
   a. Echt gingen viele ihrer Wähler zu Blau Weiß, weil sie eine Regierung unter Netanyahu nicht ausschloss. Die Reste schlossen sich dem Likud an. Genau dieser Weg soll im Spiel häufig vorkommen.
   b. Ihre Wähler lagen zwischen den Lagern, viele kamen 2015 von Yesh Atid. Das Säkulare Zentrum ist deshalb seit heute Nebenmilieu, das reicht aber nicht, sie bekommt dort nur 4 bis 13 %.
   c. Sie rückt im Spiel bei der Sicherheit von 30 auf 39 und 47 nach rechts. Das ist falsch, Ursache suchen.
   d. Sie holt 30 bis 40 % der Säkularen Peripherie, vor allem über Kahlon. Prüfe, ob der Kopf einer Personenpartei dort zu viel zählt und warum die Regierungsjahre ihm nicht schaden.
   e. Ihr Anschluss an den Likud nach einem schlechten Ergebnis kam in vier Probeläufen nie vor.
2. Gantz und andere neue Gesichter. Er soll 2018 oder 2019 meist selbst gründen und schnell viele Wähler ziehen, mit Partnern um 30 Sitze. Bis heute ging er zu Kulanu oder Awoda. Zwei Fehler sind behoben (258, eigener Wert neu, und er rechnet mit dem Neuheitsbonus vom Tag der Gründung). In vier Probeläufen danach gründete er trotzdem nicht. Ursache suchen (KT_DBG_GRUEND="Benny Gantz").
3. Likud. Meist 25 bis 35 Sitze, einzelne Einbrüche sind in Ordnung. In den Probeläufen 2019 meist 24 bis 31, ab 2022 aber oft nur 8 bis 20.
4. Regierungsparteien. Regieren soll im Schnitt höchstens leicht kosten, und gute Gesetze sollen Wähler bringen, für jede Regierungspartei, nicht nur für die des Ministerpräsidenten.
5. Neuwahlen. 4 bis 8 Wahlen bis Ende 2027 sind in Ordnung, Dauerneuwahlen nicht. Zwei der letzten vier Probeläufe hatten 8 und 10, das ist zu viel.
6. Neue Parteien. Ab und zu eine Protestpartei, bisher nie eine. Mehr Listen, die knapp an der Hürde scheitern.
7. Vereinte Liste. Soll auch mal zerbrechen, wie 2019 und 2021.
8. Tkuma bei den kompromisslosen Nationalreligiösen vor dem Jüdischen Heim, Likud und Jüdisches Heim bei den pragmatischen vorn (tests/test_richtung.py, heute drei Abweichungen).
9. Haredim nicht stärkste Kraft, keine Ergebnisse wie Juni 2020 mit 18 Sitzen für eine gemeinsame Liste vor allen anderen.
10. Umfragen springen weniger. Von einer Umfrage zur nächsten höchstens 3 bis 4 Sitze, außer nach großen Ereignissen.
11. Anschläge und Proteste sollen bei Beteiligung und Parteien sichtbar etwas bewegen. Das wichtigste Thema eines Milieus muss zur Lage passen.
12. Eine eigene neue Partei soll mit bekanntem Chef und Wahlkampf über die Hürde kommen können.
Die Wahl 2015 muss weiter genau stimmen (tests/test_wahl_2015.py, test_regierung_2015.py, test_listen_2015.py).

FESTE REGELN VON PASCAL
- Keine Sonderregeln, weder für den Spieler noch für einzelne Parteien. Stimmt etwas nur mit einer Ausnahme, ist der Mechanismus falsch.
- Nichts über einen Ausgangswert zurechtbiegen, was ein Fehler im Modell ist.
- Hauptmilieu steht seit der Gründung fest. Zufall am Wahltag gibt es nicht.
- Jede Partei ab der ersten Neuwahl: Groll von allen, die keine wollten. Ab der zweiten in zwei Jahren kostet es auch Wähler, außer mit gutem Grund (rote Linie oder Regierung ohne Mehrheit). Nach einer Neuwahl sperrt Groll keine Regierung mehr, er zählt nur als Minus.
- Die echte Geschichte soll einer der häufigsten Verläufe sein, nicht der einzige.
- Zahlen darfst du selbst festlegen, mit Begründung im Kommentar. Eine neue Regel nur, wenn es ohne nicht geht. Dann bauen, klar markieren und im Bericht als Frage vorlegen.

ARBEITSWEISE
- Du hältst nicht von dir aus an, auch nicht, weil dein Gesprächsplatz angeblich voll ist. Dann legst du einen Zwischenbericht ab und arbeitest weiter, bis alle Ziele erreicht sind oder die Ursache für ein offenes Ziel gemessen ist.
- Hängt etwas an einer Entscheidung von Pascal, stellst du die Frage und arbeitest an allem weiter, was nicht daran hängt.
- Etwa stündlich ein kurzer Zwischenstand, wenn es den Ablauf nicht stört.
- Nach jedem fertigen Schritt auf fable sichern.

ABGABE
- Bericht als uebergabe/eich12/Bericht Eichrunde 1.2 v1.md, bei jeder neuen Fassung mit neuer Nummer. Am Anfang eine Tabelle mit Ziel, vorher, nachher, Zahl der Läufe. Danach je Änderung ein Satz zur Ursache und der neue Wert.
- Wenn deine kleinen Messungen passen, baust du mit packen.py das Paket für den Großlauf. Pascal startet es und gibt dir die Ergebnisdatei.
- Kein Windows-Bau und keine neue Spielversion, das gibt Pascal frei.
