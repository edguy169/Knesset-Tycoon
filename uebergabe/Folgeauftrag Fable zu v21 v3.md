AUFTRAG FÜR DEN NEUEN FABLE, Stand Bericht Fable v21. Du bist ein neuer Chat und übernimmst die Arbeit des bisherigen Fable auf dem Branch fable.

WAS DU LIEST, UND NUR DAS
1. Aus Prompt Fable v7 (uebergabe/Prompt Fable v7.md auf main) nur zwei Abschnitte, mit Zeilenbereichen statt der ganzen Datei. ABSCHLUSSBEDINGUNG (etwa Zeilen 10 bis 19) und REGELN FÜR DIE ARBEIT (ab etwa Zeile 40). Seine Leseliste, seine Entscheidungen zu v18 und seine Arbeitsliste sind erledigt und gelten nicht mehr. Bericht v18, Problemliste v18, Prompt v5 und verlauf_v137 liest du nicht. In seiner Regel 11 ist der Teil gestrichen, nach dem du einen Bericht schreibst, wenn der Platz zur Neige geht. Es gilt stattdessen die Grundregel unten.
2. Von Bericht Fable v21 (uebergabe/berichte auf fable) zuerst nur den Abschnitt für den Nachfolger und die Tabelle der Entscheidungen, den Rest gezielt, wenn ein Punkt ihn braucht. Problemliste v21 ganz, sie ist kurz.
3. doc_aenderungen.md nur über die Überschriften (grep "^## ") und gezielt einzelne Einträge. Das Konzeptdoc (Kopie auf main, uebergabe/Konzept v338 Stand 2026-12-07.md) nur mit grep.
4. Code, Verlaufstests und Prüfskripte nur gezielt mit grep, head oder Zeilenbereichen. Lange Ausgaben von Tests und Messungen schreibst du in Dateien und liest nur die Zahlen, die du brauchst.
Frühere Folgeaufträge liegen unter uebergabe/ auf main. Du liest sie nur, wenn dieser Auftrag auf einen verweist.

GRUNDREGEL, VOR ALLEM ANDEREN
Du hältst nicht an, weil der Gesprächsplatz zur Neige geht. Das ist kein Grund und war nie einer. Wird der Platz knapp, schreibst du einen Zwischenbericht, committest und pushst ihn und arbeitest im selben Zug weiter. Die automatische Zusammenfassung trägt dich weiter, danach liest du nur die Überschriften von doc_aenderungen und deinen letzten Bericht und machst beim nächsten offenen Punkt weiter. Jeder Bericht ist ein Zwischenbericht. Fertig bist du erst, wenn die Abschlussbedingung aus Prompt v7 erfüllt ist. Brauchst du eine Entscheidung von mir, stellst du die Frage im Bericht und arbeitest an allem weiter, was nicht daran hängt.

Für alle Punkte gilt wie bisher. Erst messen, dann bauen. Jeder Bau mit Vorbild, Gegenprobe und Quelle, keine Regel nur für ein einzelnes Ereignis, kein festes Datum für ein Ereignis, das das Spiel selbst erzeugen soll. Was du ohne meine Entscheidung baust, markieren und als Frage mit Vorschlag in den Bericht.

1. STARTDATEN UND CHEFWAHL (BJ), zuerst
a) Chefwahl, eine Regel für alle Parteien. Heute stimmen bei einer normalen Partei die Mitglieder nach AJ ab (Bekanntheit mal 1, Ansehen mal 3), antreten dürfen aber nur die zwei mit dem höchsten Politikerwert (3 mal Bekanntheit plus 2 mal Beliebtheit, politiker.py pw und nachfolge). Bei einer Partei mit Rat setzt der Rat direkt den mit dem höchsten Politikerwert an die Spitze (chef_nach_wahl). Es gewinnt also fast immer der Bekannteste. Deshalb wird Ali Sallam, Bürgermeister von Nazareth, in 33 Läufen Chef von Ra'am und Mansour Abbas nur in einem. Neu gilt:
- Antreten dürfen alle aktiven Politiker der Partei, auch ein Bürgermeister.
- Gewertet wird für alle nach AJ. Bei einer Partei mit Rat entscheidet der Rat statt der Mitglieder, nach demselben Maß. Die Personenpartei bleibt beim Gründer.
- Gewinnt ein Bürgermeister, bleibt er Chef und Bürgermeister bis zum Stichtag der Listen der nächsten Knessetwahl. Dann gibt er das Amt ab und geht in die nationale Politik (den Wechsel gibt es schon). Danach kann er nicht mehr für ein kommunales Amt kandidieren. Die gesetzliche Frist, bis zu der ein Bürgermeister vor einer Kandidatur für die Knesset zurücktreten muss, mit Quelle nachschlagen und als Stichtag nehmen.
- Sallam bleibt bei Ra'am (seine Liste in Nazareth 2013 galt als Ra'am nahe, Ynet).
- Mit Quelle nachschlagen, warum Abbas 2018 Vorsitzender wurde und Ghnaim abgelöst wurde (Rücktritt, Begrenzung der Amtszeit, Posten als Generalsekretär seit 2007 oder anderes), und das über einen vorhandenen oder allgemeinen Mechanismus abbilden. Nach AJ allein läge Ghnaim bei etwa 171 und Abbas bei 160.
- Alle Werte sind gesetzt (S) und werden über die Gegenproben geeicht. Gegenproben sind Gabbay gewinnt die Vorwahl der Awoda 2017 (Herzog scheidet aus), Peretz 2019, Michaeli 2021, Netanyahu gegen Sa'ar Dezember 2019, Deri bleibt bei Shas, Litzman bei UTJ, Abbas wird 2018 Chef von Ra'am.
b) In personen2015.json stehen alle Parteilosen unter „Zehut“ (Gantz, Ashkenazi, Barak, Nissenkorn, Raed Salah, Leef, Rivlin, Peres). Prüfe jede Stelle im Code, die diese Datei liest (waehler.py _CHEFS, kommunal.py Bürgermeister, vtest.py PERS), ob die falsche Partei irgendwo wirkt, und behebe die Zuordnung. Prüfe die übrigen Startdaten auf weitere Personen in der falschen Partei.

2. DIE MITTE (Problem 1), sofort danach
Likud im April 2019 in der Mitte 27 statt 35, Bennett allein 4 bis 8 statt Scheitern, Rechts ohne Yisrael Beiteinu in 28 Läufen bei 61, kaum Patt, Regierung ohne Likud in 1 Lauf. Mein Verdacht ist eine einzige Kette. Das strategische Wählen für die Partei, die den MP stellen kann, hängt an der Knappheit des Rennens (Doc Wählermodell, Wahl des Regierungschefs, Entscheidung vom 4. Dezember). Ohne starke Mitte ist das Rennen nicht knapp. Dann zieht der Likud keine Stimmen von den kleinen Rechten ab, die bleiben verteilt, keine fällt unter die Hürde. Echt trieb die Gefahr durch Gantz 2019 rechte Wähler zum Likud.
a) Messen je Lauf im Wahlkampf April 2019. Knappheit, Chance der beiden Stärksten, Bonus des Likud aus dem strategischen Wählen, Stimmen der kleinen Rechten davor und danach.
b) Dann die Mitte selbst, wie in deinen nächsten Schritten aus v19 (Bindung in der Mitte, Gantz allein 5 bis 10 statt echt 13 bis 15 in den Umfragen, Liste mit Yesh Atid 13 bis 21 statt 35, Yesh Atid in den Umfragen 2016 bis 2018 zu niedrig).
c) Danach neu messen. Likud im Band, Scheitern rechts, Patt, Regierung ohne Likud. Erst wenn es ein Patt gibt, B 3 a (wachsender Wille gegen den Regierungschef).

3. DER ÜBERFALL, Rest (BC, BD)
BC. „Ein aufgedeckter Überfall kommt nie wieder“ ist eine Sonderregel und fällt weg. Stattdessen kostet ein aufgedeckter Plan die Einheit einen großen Teil der aufgebauten Fähigkeit (S), sie muss neu wachsen. Der zweite Teil bleibt (ein kleiner Einsatz trifft eine stillhaltende Einheit nur zu einem Viertel), gilt für alle Einheiten gleich, Markierung entfernen. Messen, dass der Überfall nicht wieder in 34 von 36 Läufen kommt.
BD. Kein Mindestdatum. Laufend prüfen statt alle 6 Monate. Die Ursache für späte Überfälle steht in deinem Bericht, die Hamas ist im Oktober 2023 in der Hälfte der Läufe zu schwach. Den Aufbau der Hamas eichen, mit Quelle zum echten Aufbau nach 2021, so dass sie meist um 2023 stark genug ist. Ziel bleibt etwa 2 von 3 Läufen mit Überfall, die meisten um Oktober 2023.

4. GEWICHT DER RESSORTS (BE)
Hinter dem Schalter lassen, bis die Ursache gefunden ist, aber die Suche ist jetzt dran und nicht später. Für jede Koalition 2015 die Summen jeder Partei mit und ohne Schalter nebeneinander, und zeigen, welcher Partner kippt und warum Likud mit Union und Kulanu gewinnt. Dazu die Gegenproben von AZ am Ergebnis messen, nicht an der Rangfolge der Wünsche. 2016 lag Finanzen bei Kahlon, Lieberman bekam Verteidigung. Ob Finanzen in seiner Liste vorn steht, ist egal, solange er dann Verteidigung bekommt. 2021 bekam er Finanzen, Religion ging an Yamina (Kahana).

5. WEITERE ENTSCHEIDUNGEN
BF. Ja. Regulärer Wahltermin nach dem Grundgesetz, die Knesset, mit Quelle (nach meinem Stand im Herbst des vierten Jahres, für 2015 also November 2019). Danach das Fenster aus AX neu messen.
BG. Nicht als Ereignis mit Datum. Die Taten in den Fällen gegen Netanyahu liegen vor 2015 (mit Quelle prüfen). Sie kommen als Altlast in die Startdaten. Wann die Ermittlung beginnt und wie sie ausgeht, entscheidet das Spiel über die Dauer des Verfahrens. Echter Zeitplan zum Abgleich aus deinem Bericht (Vernehmung Januar 2017, Empfehlung Februar 2018, Absicht Februar 2019, Anklage November 2019).
BH. Ja, für alle Parteien. Wer eine härtere Antwort wollte, verliert Zufriedenheit wie bei einem widerwillig getragenen Gesetz. Vorbild Liebermans Rücktritt im November 2018. Gegenprobe Bennett, der damals Verteidigung forderte und dann doch blieb (mit Quelle prüfen).
BI. Nicht als Ereignis. Als Mechanismus nach Paragraf 7A Grundgesetz, die Knesset (Ausschluss einer Liste oder eines Kandidaten wegen Hetze zum Rassismus, Ablehnung Israels als jüdischer und demokratischer Staat oder Unterstützung bewaffneten Kampfs), vor jeder Wahl, mit Rückweg über das Höchstgericht. Gilt für alle. Vorbilder sind Ben-Ari und Marzel 2019 und Balad, die mehrfach ausgeschlossen und wieder zugelassen wurde (Doc Parteien). Gegenprobe ist, dass Balad am Ende fast immer antritt. Danach messen, ob Ben-Gvir Chef von Otzma wird und ob seine Bekanntheit mit dem Sitz wächst.

6. DANACH
C 1 (nationaler Flügel der Haredim, der dem Rat nicht folgt, Text in uebergabe/Folgeauftrag Fable zu v19 v2.md auf main, Punkt C), der Rest aus v19 (Zehut, arabische Listen, Tkuma), Laufzeit aus AW zurückholen.

Ergebnisse in den Bericht Fable v22, offene Fragen mit Vorschlag in die Tabelle der Entscheidungen. Und dann weiterarbeiten.
