AUFTRAG EICHRUNDE 1.2, FASSUNG 4 (Knesset-Tycoon, 31.12.2026). Gilt anstelle einer früheren Fassung.

Du eichst die Version 1.2. Gebaut ist alles, es fehlen nur noch passende Werte. Repo edguy169/Knesset-Tycoon, Branch fable, zuerst den neuesten Stand holen. Nie auf main, keine GitHub Actions.

LIES ZUERST
1. kern/wahlneu.py (neues Wahlmodell, alle Werte oben in WERT)
2. kern/neuwahlschuld.py (Schuld an Neuwahlen)
3. In kern/milieus.py und kern/koalition.py die Stellen zu 256 (wer Freude und Ärger über Gesetze und Koalition abbekommt)
4. kern/vt/block3.py (reibung und rivale, 272 und 274) und kern/buendnis.py (eigenstaendigkeit und statt_liste, 273, das „CSU-Gesetz“)
5. uebergabe/eich12/varianten.json und uebergabe/eich12/lauf.py (Messwerkzeug)
Das alte Wahlmodell und seine Ausgangswerte gelten nicht mehr.

SO MISST DU
- Ein Lauf bis Ende 2027 dauert etwa 100 Sekunden: python uebergabe/eich12/lauf.py <Variante> <Startwert> <Zieldatei>
- Höchstens 72 Läufe je Messung. Einen Großlauf ab 300 Läufen startet Pascal selbst auf seinem PC, erst ganz am Ende. uebergabe/eich12/packen.py packt den Starter dafür als zip.
- Erst die Ursache messen, dann ändern. Eine Änderung je Messung, dieselben Startwerte vorher und nachher.
- Zwischendurch nur die betroffenen Testdateien, ein Gesamtlauf am Ende.

SO SOLL KULANU LAUFEN, UND SO LÄUFT SIE SEIT HEUTE MEISTENS (nur absichern, nicht neu bauen)
Kleine Mittepartei zwischen den Lagern, ordentlich beliebt in Zentrum, Peripherie und bei den Traditionellen, nirgends überragend, nirgends gehasst. Sie spricht vor allem Pragmatische an. In einer rechten Regierung sammelt sie bei ihren Wählern Ärger an, ein eigenes Gesetz alle zwei Jahre gleicht das nicht aus. Taucht Gantz auf, laufen viele zu ihm über, der Rest schließt sich oft dem Likud an. In den Probeläufen 2019 5 bis 9 Sitze.
Offen dabei:
a. 2015 kommen nur 7 bis 8 % ihrer Wähler aus dem Säkularen Zentrum und rund 50 % von den Traditionellen. Ziel etwa 25 % Zentrum, 25 % Peripherie, 35 % Traditionelle (Schätzung).
b. Ihre Wähler sollen überwiegend pragmatisch sein, einige prinzipientreu, kaum kompromisslos. Im Modell ist die Bindung bei den Kompromisslosen doppelt so hoch wie bei den Pragmatischen, auch bei einer neuen Personenpartei. Prüfen.
c. Der Anschluss an den Likud nach einem schlechten Ergebnis kommt noch selten vor.

ZIELE, IN DIESER REIHENFOLGE
1. Likud. Meist 25 bis 35 Sitze, einzelne Einbrüche sind in Ordnung. Bis 2021 passt es jetzt mit 26 bis 36, ab 2023 fällt er in vielen Probeläufen auf 5 bis 25, oft über Jahre. Seine Wähler sind stark gebunden, er macht ständig Gesetze für seine Milieus und soll deshalb am Regieren kaum verlieren. Ursache für das Abrutschen suchen. Gleichzeitig wird Yisrael Beiteinu nach 2023 mit 13 bis 19 Sitzen zu groß.
2. Neue Parteien. Seit heute höchstens 18 Sitze (vorher in einem Lauf 53 für einen Unbekannten, siehe 266 bis 268 in kern/wahlneu.py). Gantz kommt jetzt nur auf 9 bis 12, er darf als sehr bekannter Kopf in der Mitte deutlich mehr holen (15 bis 30), eine Abspaltung wie die von Sa'ar eher 5 bis 10.
3. Inhalte gegen Köpfe. Bekannte Politiker zogen zu stark, die Werte sind heute um ein Drittel gesenkt. Prüfe, ob Position und Haltung einer Partei jetzt deutlich mehr bewegen als ein bekannter Name.
4. Regieren. Freude und Ärger treffen am stärksten, wer ein Gesetz einbringt, dann die Partei des Ministerpräsidenten, dann die kleinen Partner, bei beidem gleich. Regieren darf leicht kosten, gute Gesetze müssen sich lohnen, für jede Regierungspartei.
5. Neuwahlen. 4 bis 8 Wahlen bis Ende 2027 sind in Ordnung, Dauerneuwahlen nicht.
6. Ab und zu eine Protestpartei, bisher nie eine. Mehr Listen, die knapp an der Hürde scheitern.
7. Gemeinsame Listen. Neu gebaut am 31.12.2026, Zahlen noch ungeeicht. Parteien mit denselben Wählern reiben sich auf einer Liste, wenig bei Erfolg oder mit Ämtern, viel bei Verlusten, dazu Stress aus Abstimmungen, bei denen man sich nicht einig ist. Wer allein an der Hürde scheitern würde, bleibt trotzdem. Fusionen nur, wenn sie mehr bringen als die Liste, wer an der Spitze stehen will (Tibi), behält seine Partei. Ziele: Awoda mit Hatnua, Blau-Weiß und die Vereinte Liste entstehen, zerbrechen aber auch mal und kommen wieder. Zurzeit hält die Vereinte Liste noch fast immer, in einem von zwei Läufen ging Ra'am 2022 allein. Bei den Haredim prüfen, ob UTJ und Shas zu oft zusammen antreten.
   Nischen der arabischen Parteien je Flügel gebunden (NISCHE in kern/waehler.py). Ra'am hat die Religiösen und die Pragmatischen, Hadash die meiste Identifikation, Balad die Kompromisslosen, Ta'al nur Tibi und seine Fans. Das muss über die Jahre so bleiben.
7b. Empörung gegen Verdruss. Empörung über eine verhasste Partei in der Regierung treibt an die Urne, Verdruss ab 50 löscht sie heute ganz (themen.beteiligung). Mit Otzma in der Regierung soll die arabische Beteiligung meist steigen (echt 2026 rund 80 % und 19 Sitze, in den Läufen bleibt es bei 11 bis 15 Sitzen). Die Regel gilt für alle Milieus gleich.
8. Tkuma bei den kompromisslosen Nationalreligiösen vor dem Jüdischen Heim, Likud und Jüdisches Heim bei den pragmatischen vorn (tests/test_richtung.py).
9. Haredim nicht stärkste Kraft.
10. Umfragen springen weniger, von einer zur nächsten höchstens 3 bis 4 Sitze, außer nach großen Ereignissen.
11. Anschläge und Proteste sollen bei Beteiligung und Parteien sichtbar etwas bewegen. Das wichtigste Thema eines Milieus muss zur Lage passen.
12. Eine eigene neue Partei soll mit bekanntem Chef und Wahlkampf über die Hürde kommen können.
Die Wahl 2015 muss weiter genau stimmen (tests/test_wahl_2015.py, test_regierung_2015.py, test_listen_2015.py).

FESTE REGELN VON PASCAL
- Keine Sonderregeln, weder für den Spieler noch für einzelne Parteien. Stimmt etwas nur mit einer Ausnahme, ist der Mechanismus falsch.
- Nichts über einen Ausgangswert zurechtbiegen, was ein Fehler im Modell ist.
- Das Hauptmilieu steht seit der Gründung fest. Zufall am Wahltag gibt es nicht.
- Schuld an Neuwahlen: Groll von allen, die keine wollten, bei jeder Neuwahl. Ab der zweiten in zwei Jahren kostet es auch Wähler, außer mit gutem Grund (rote Linie oder Regierung ohne Mehrheit). Nach einer Neuwahl sperrt Groll keine Regierung mehr, er zählt nur als Minus.
- Die echte Geschichte soll einer der häufigsten Verläufe sein, nicht der einzige.
- Zahlen darfst du selbst festlegen, mit Begründung im Kommentar. Eine neue Regel nur, wenn es ohne nicht geht. Dann bauen, klar markieren und im Bericht als Frage vorlegen.

ARBEITSWEISE
- Du hältst nicht von dir aus an, auch nicht, weil dein Gesprächsplatz angeblich voll ist. Dann legst du einen Zwischenbericht ab und arbeitest weiter, bis alle Ziele erreicht sind oder die Ursache für ein offenes Ziel gemessen ist.
- Hängt etwas an einer Entscheidung von Pascal, stellst du die Frage und arbeitest an allem weiter, was nicht daran hängt.
- Etwa stündlich ein kurzer Zwischenstand, wenn es den Ablauf nicht stört.
- Nach jedem fertigen Schritt auf fable sichern.

ABGABE
- Bericht als uebergabe/eich12/Bericht Eichrunde 1.2 v1.md, jede neue Fassung mit neuer Nummer. Am Anfang eine Tabelle mit Ziel, vorher, nachher, Zahl der Läufe. Danach je Änderung ein Satz zur Ursache und der neue Wert.
- Passen deine kleinen Messungen, baust du mit packen.py das Paket für den Großlauf. Pascal startet es und gibt dir die Ergebnisdatei.
- Kein Windows-Bau und keine neue Spielversion, das gibt Pascal frei.
