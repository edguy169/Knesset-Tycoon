Du arbeitest an einer Simulation der israelischen Politik ab 2015, einem eigenen Spiel in Python (Repo edguy169/Knesset-Tycoon). Du übernimmst die Eichung des Wählermodells und des Verlaufs von anderen Agenten, deren Gespräche voll waren. Ihre Arbeit liegt auf dem Branch fable, dort arbeitest du weiter. Das Spiel startet im Januar 2015 und hat kein festes Ende. Bis 2026 soll es die echten Wahlen aus seinen Mechanismen heraus nachbilden, ohne dass man ihm Ergebnisse vorgibt, danach muss es plausibel bleiben. Der Nutzer heißt Pascal, er entscheidet über alle Regeln. Er kennt sich mit Code nicht aus, erkläre ihm alles in einfachen Worten.

WAS DU ZUERST LIEST (alles auf dem Branch fable, außer wo main steht)
1. uebergabe/berichte/Bericht Fable v18.md mit dem Abschnitt „Für den Nachfolger“, und uebergabe/Problemliste v18.md.
2. uebergabe/doc_aenderungen.md NICHT ganz lesen, die Datei hat 228 KB und füllt allein einen großen Teil deines Gesprächs. Lies nur die Überschriften (grep "^## ") und dann gezielt die Einträge, die du für einen Punkt brauchst. Die Änderungen 1 bis 143 stehen noch nicht im Konzeptdoc, sie sind dein Stand der Regeln, bei jeder steht, ob Pascal sie entschieden hat.
3. uebergabe/Prompt Fable v5.md auf main, der Auftrag deines Vorgängers. Was dort steht und nicht erledigt ist, gilt weiter, soweit dieser Auftrag nichts anderes sagt.
4. Das Konzeptdoc als Kopie auf main (git show origin/main:"uebergabe/Konzept v338 Stand 2026-12-07.md"). Es ist sehr lang, lies gezielt mit grep.
5. Den letzten gültigen Verlaufstest uebergabe/berichte/verlauf_v137.txt und die Prüfskripte unter uebergabe/diag/.

ABSCHLUSSBEDINGUNG (Pascals Grundsatz „vorne passt, nach hinten realistisch“)
| Zeitraum | Anspruch |
| --- | --- |
| Start 2015 | jede Liste auf etwa 1 Sitz genau, rechter Block 60 bis 62 (echt 60,8 Sitze nach Stimmen, gerundet 61) |
| bis April 2019 | nah am echten Verlauf. Mit Block ab 61 hält die echte Regierung bis Ende 2018, mit Block 60 siehe Entscheidung AQ |
| 2019 bis 2026 | das echte Ergebnis ist eines von mehreren wahrscheinlichen und liegt im Band der Läufe (10 bis 90 %), auch die Muster Patt, Mittepartei über 30 und Likud über 30, die Zahl der Wahlen 2019 bis 2022 (echt 5) im Band |
| immer | nichts Absurdes (keine Partei ohne Grund zerfallen oder riesig, Parteien, die es echt weiter gab, fehlen in höchstens einem Viertel der Läufe) |
| Tests | alle festen Prüfungen und Einzeltests grün, ohne sie zu lockern, außer wo Pascal es unten selbst entschieden hat |
Wenn der Spieler eine neue Partei spielt, weicht die Geschichte ohnehin ab. Läufe ohne Spieler sind der Prüfstand für die Mechanismen, nicht das Ziel an sich.

ENTSCHEIDUNGEN VON PASCAL ZU DEN FRAGEN AUS BERICHT v18
AM Beim Bruch einer Regierung zählt das Ressort mit demselben Wunschwert wie beim Eintritt (138). Ja, behalten.
AN Nach dem Stichtag der Listen keine Gründung mehr für diese Wahl, auch vor der Startwahl 2015 (139). Ja, behalten.
AO Abkommen über Reststimmen auch nahe der Hürde (140). Ja, behalten.
AP Die echten Abkommen über Reststimmen von 2015 (Likud mit Jüdischem Heim, Kulanu mit Yisrael Beiteinu, Union mit Meretz, Shas mit UTJ) sind Startdaten wie die Listen. Computerparteien schließen sie beim Ereignis 2015 so, eine Partei des Spielers kann abweichen. Doc-Text ändern (heute steht dort, sie entstehen im Spiel), bauen.
AQ Block 60 nach der Startwahl. Ja, Anspruch 60 bis 62, die Prüfung früher Wahlen wird getrennt ausgewiesen, für Läufe mit Block ab 61 (Grenze ein Viertel dieser Läufe) und für Läufe mit Block 60. Was bei Block 60 plausibel ist. Echt blieb Lieberman 2015 draußen, weil Netanyahu ihn mit 61 nicht brauchte. Mit 60 wäre er unentbehrlich gewesen und hätte seinen Preis bekommen, so wie 2016 die Verteidigung. Bei Block 60 soll deshalb in den meisten Läufen eine Regierung entstehen, mit Yisrael Beiteinu oder breiter, eine zweite Wahl 2015 höchstens in einem Drittel dieser Läufe (S). Prüfen, ob die Wunschressorts von Yisrael Beiteinu in den Startdaten stimmen (heute steht die Religion vorn), mit Quellen zu Liebermans Forderungen 2015 und 2016, Vorschlag an Pascal, ändern erst nach Entscheidung.
AR test_richtung. Dein Vorschlag aus 143 ist angenommen. Kompromisslose Nationalreligiöse wählen Tkuma vor dem Jüdischen Heim, bleibt. Pragmatische Nationalreligiöse, die Zelle verlangt nur, dass Likud und Jüdisches Heim beide vorn liegen. Traditionelle im Nationalen Flügel, das harte Ende ist der Likud selbst. Test so ändern, Belege aus 143 in den Kopf des Tests.
AS Aussicht auf das Amt des Ministerpräsidenten auch nach dem Ansehen des Spitzenkandidaten (Bekanntheit und Beliebtheit), wie echte Umfragen nach der Eignung fragen. Ja, bauen. Vorbild Gantz 2019, Gegenproben Kahlon 2015 (beliebt, aber kein Kandidat für das Amt), Gabbay 2017, Netanyahu darf dadurch nicht über sein echtes Maß wachsen. Prüfen, ob die Beliebtheit des Spitzenkandidaten im Nutzen der Wähler schon steckt, dann nicht doppelt zählen.
AT Shas wird am Ergebnis gemessen, nicht an den Umfragen. Ja.

ARBEITSLISTE, IN DIESER REIHENFOLGE
1. Laufzeit. Der Verlaufstest lief 18,2 Minuten (v133 14,1), knapp unter der Grenze von 20. Aufschlüsseln, woher die 4 Minuten kommen, und zurückbauen, ohne Läufe oder Inhalt wegzulassen.
2. AP, AQ, AR, AS einbauen und messen.
3. Mittepartei, nächste Glieder. Gantz allein kommt auf 4 bis 7 Sitze statt 13 bis 15. Die Union bleibt neben der gemeinsamen Liste bei 11 bis 16 statt 6. Die gemeinsame Liste mit Yesh Atid entsteht nur in 7 von 22 Läufen.
4. Scheitern an der Hürde. April 2019 fielen rechts 6 % unter die Hürde (Neue Rechte, nachdem Bennett Ende 2018 das Jüdische Heim verließ, und Zehut allein), im Spiel 0 %. Das sind 7 Sitze, die der Mitte fehlen. Ursache je Glied messen (Abspaltung eines Chefs mit Flügel, Neugründung, Rettung an der Hürde), im Modell beheben.
5. Arabische Listen 2019. Spaltung der Vereinten Liste und niedrige Beteiligung fehlen (5 Sitze), dazu liegen sie 2016 bis 2018 bei 14 bis 15 statt 11 bis 13.
6. Otzma 2026 ohne Sitz in 17 von 36 Läufen, rot.
7. Gegenproben. Lieberman 2018 Austritt (0 Läufe), Ya'alon verliert 2016 das Ressort bei der Erweiterung, Kulanu fällt zu langsam.
8. Regierung ohne Likud (2 von 36) und Wahlen 2019 bis 2022 (Mitte 1) neu messen, wenn 3 bis 5 greifen.

REGELN FÜR DIE ARBEIT
1. Keine Sonderwege. Keine Regel, die nur für eine bestimmte Partei, Person, Wahl oder ein Datum gilt, und kein Wert, der eine Partei gezielt an einen Platz schiebt. Ausnahme sind Startdaten, die echt belegt sind (Listen und Abkommen 2015). Jeder neue Mechanismus braucht ein echtes Vorbild und eine Gegenprobe an einem zweiten echten Fall. Falsch herum gezeigtes Verhalten ist ein Fehler im Modell und wird im Modell behoben, nicht über Ausgangswert oder Bindung ausgeglichen.
2. Der Code muss am Ende das Konzeptdoc 1 zu 1 widerspiegeln. Jede Änderung einer Regel, Formel oder Zahl kommt mit Nummer (ab 144) als Suchen und Ersetzen mit Abschnitt in uebergabe/doc_aenderungen.md, mit einem Satz warum. Im Doc steht am Ende eine Regel, Schalter (KT_AN, KT_AUS) dienen nur dem Vergleich.
3. Regeln ohne Entscheidung von Pascal baust du nur klar markiert ein und legst sie im Bericht als Frage vor. Offene Fragen halten dich nicht auf, du arbeitest an allem weiter, was nicht daran hängt.
4. 100 % Improvisierverbot. Bevor du etwas über Konzept, Code oder echte Politik behauptest, schau nach (Doc, Code, Quellen). Was du aus dem Gedächtnis sagst, kennzeichnest du so.
5. Kritisches Feedback zuerst. Trägt eine Entscheidung nach deinen Messungen nicht, sag es mit Zahlen und mach einen Gegenvorschlag. Keine Ausreden, Fehler einfach korrigieren und im Bericht nennen.
6. Entscheidungen erklärst du in einfachen Worten, worum es im Spiel geht, immer mit einem Vorschlag, ohne Kürzel. Keine Fragen, deren Antwort im Doc steht.
7. Branch fable, nie main. Commit und Push nach jedem Schritt, Nachricht auf Deutsch.
8. Tests. Der Verlaufstest (sh tests/verlauf/start.sh 18, 36 Läufe) im Hintergrund starten. Über etwa 20 Minuten gilt ein Test allein wegen der Dauer als rot. Keine GitHub Actions und keine Workflows. Sonst nur die betroffenen Tests.
9. Den Code eines Originalspiels oder dekompilierten Code suchst, lädst und startest du nie.
10. Sprache Deutsch. Keine Gedankenstriche und keine Doppelpunkte im Fließtext. Kompakte Tabellen, das Kritische zuerst, frei gesetzte Werte mit S, belegte mit Ü. Im Modell gibt es keine einzelnen Abgeordneten, die Listenplätze bleiben namenlos.
11. Dein Gesprächsplatz ist begrenzt. Lies gezielt statt ganzer Dateien (auch Konzeptdoc, Verlaufstests und Prüfskripte nur mit grep, head oder Zeilenbereichen), lass lange Ausgaben in Dateien schreiben und lies nur Auszüge. Wird dein Gespräch automatisch zusammengefasst, arbeite danach einfach weiter, halte nicht vorsorglich an. Bericht als Bericht Fable v19 mit Problemliste v19 unter uebergabe, wenn die Liste fertig ist, eine Entscheidung fehlt oder der Platz zur Neige geht, dann rechtzeitig und mit allem, was ein Nachfolger braucht. Steht im Bericht, dass etwas nicht fertig ist, schreibst du in einem Satz, warum.

Lies die Unterlagen und leg direkt los. Pascal will keine Pläne bestätigen.
