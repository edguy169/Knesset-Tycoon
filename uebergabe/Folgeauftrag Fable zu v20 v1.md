FOLGEAUFTRAG zu Bericht Fable v20. Gilt zusätzlich zu Prompt Fable v7, nichts davon ersetzt er. Bist du ein neuer Chat, lies zuerst Prompt Fable v7, dann Bericht v20 und Problemliste v20 auf dem Branch fable, dann diesen Auftrag.

Für alle Punkte gilt wie bisher. Erst messen, dann bauen. Jeder Bau mit Vorbild, Gegenprobe und Quelle, keine Regel nur für ein einzelnes Ereignis. Was du ohne meine Entscheidung baust, markieren und als Frage mit Vorschlag in den Bericht.

ENTSCHEIDUNGEN ZU BERICHT V20

AY, der Überfall. Nicht nacheinander, sondern alle drei Teile zusammen.
1. Das Budget der Nachrichtendienste bekommt Schritte von 10 % wie die anderen Budgets statt der drei Stufen. Echt stieg es von 7,5 Mrd. 2016 auf 8,6 Mrd. geplant für 2018 (Doc), also um etwa 15 %, nicht auf das Doppelte.
2. Die harte Schwelle in ereignisse.py (Aufklärung unter 75) wird eine Chance. Hohe Aufklärung senkt sie, aber nie auf null. Das steht so schon im Doc (Aufklärung ist keine Garantie, ein Rest an Überraschung bleibt immer), der Code widerspricht ihm heute.
3. Das Zurückhalten. Trenne, was eine Einheit aufbaut (Fähigkeit), von dem, was sie sichtbar tut (Aktivität). Eine Einheit, die einen großen Schlag vorbereitet, fährt die sichtbare Aktivität zurück, auch eigene Raketenrunden. Das senkt die Aufklärung gegen genau diese Einheit. Gilt für alle Einheiten gleich. Vorbild ist dein geprüfter Befund zu August 2022 und Mai 2023 und die Studie zur Täuschung. Gegenprobe Hisbollah 2015 bis 2023, kein großer Krieg.
Ziel ist der Überfall in etwa 2 von 3 Läufen, und dann meist um Oktober 2023, nicht 2024 oder 2025. Die feste Prüfung zum Anteil der Läufe mit Überfall kommt in den Test (heute nur uebergabe/diag/okt7_laeufe.py).

AZ wird ersetzt durch zwei Schritte, erst 1 bauen und messen, dann 2.
1. Veto der Finanzen. Jeder Schritt eines Budgetgesetzes, der Geld kostet, braucht die Zustimmung des Finanzministers, über den vorhandenen Mechanismus Zustimmung eines zweiten Ressorts (gesetze.py ZUSTIMMUNG, Doc). Kürzungen brauchen sie nicht. Zögert er, kostet das wie überall seine Zufriedenheit, schwarz blockiert. Vorbild steht im Doc, 2016 lehnten Kulanu und das Finanzministerium Liebermans Rentenzuschlag nur für Einwanderer ab, am Ende bekamen ihn alle Älteren. Weil die Zustimmung schon im Ressortwert zählt, bekommt Finanzen damit von selbst Wert aus den Budgetgesetzen. Messen, ob Finanzen 2021 für Yisrael Beiteinu dann besteht. Gegenproben Verteidigung 2016, Bildung beim Jüdischen Heim, Startregierung 2015 (heute 15 von 20), Block 60.
2. Gewicht der Ressorts überall. Das Doc gibt Verteidigung, Finanzen und Außen 3, Justiz, Bildung, Inneres und Bau 2, Gesundheit, Wirtschaft und Soziales und Religion 1. Heute zählt das nur bei der Verteilung nach Sitzanteil, sonst zählen alle Ressorts gleich. Das ist ein Widerspruch im Modell. Zuerst jede Stelle suchen, an der Ressorts verglichen werden (Wunsch, Groll über Plätze, Grenze der Bekanntheit nach Posten, Abwägungen beim Eintritt und anderes), und auflisten, wo heute alle gleich zählen. Dann zählt dort das Gewicht, im Wunsch umgerechnet als S und gewichtet mit dem Ämtergewicht des Chefs.
Dazu zwei Korrekturen, die vermutlich erklären, warum die erste Fassung nach Gewicht (KT_AN=ressort_gewicht, V a, Gegenprobe 2015 rot) kippte. Prüfe das zuerst.
a) Das Amt des Ministerpräsidenten zählt immer mit 4 gegen den Anteil seiner Partei, nicht nur als Wechsel-MP in einer Rotation. Wer den MP stellt, hat das wertvollste Amt schon. Heute erwartet der Kopf Ressorts nach Sitzanteil, als hätte er den MP nicht (vtest.py n_erw).
b) Der Code rechnet den Anspruch nach Zahl der Ressorts (Anteil mal 10), das Doc nach Gewicht (Anteil mal 20). Nach dem Doc rechnen.
Gegenprobe 2015. Likud mit 30 von 61 erwartet 9,8 und hielt echt MP 4, Verteidigung 3 und Außen 3 (Netanyahu selbst) = 10. Kulanu mit 10 von 61 erwartet 3,3 und bekam Finanzen 3 und Bau 2 = 5. Messen, ob die Startregierung 2015 damit hält oder besser wird.

BA. Nicht annehmen. Die große Koalition bei Block 60 in 5 von 5 Läufen kommt erst seit AW und ist eine Monokultur. Nach AZ Schritt 1 neu messen. Ziel ist eine Mischung, mit Lieberman als häufigstem Weg wie vor AW. Dein Vorbild für Gespräche mit Herzog stammt aus dem Gedächtnis, mit Quelle nachschlagen.

BB. Keine Regel „nie wieder gemeinsame Liste“, die ist zu breit, im September 2019 trat Bennett wieder mit dem Jüdischen Heim an (Yamina). Absurd ist nur die gemeinsame Liste zu genau der Wahl, für die er gegangen ist. Dafür den vorhandenen Mechanismus nutzen. Der Egoist rechnet seine neue Partei doppelt so stark (parteien.py UEBERSCHAETZUNG 2,0), heute nur beim Gehen. Dieselbe Überschätzung gilt auch, wenn er entscheidet, ob er sich zur Wahl wieder mit anderen zusammentut. Dann tritt er im April 2019 allein an und kann an der Hürde scheitern (Problem 2). Danach messen, wie oft die Liste rechts an der Hürde scheitert (echt 6,0 %).

AX, Nachtrag. In 4 von 9 Läufen geht Bennett im April 2018, echt im Dezember 2018 direkt nach dem Beschluss der Neuwahl. Das Fenster öffnet mit dem Beschluss der Neuwahl oder ein Jahr vor dem regulären Termin, was zuerst kommt. Prüfe, warum es heute im April 2018 aufgeht.

PUNKT B WEITER, Regierung ohne Likud
1. Patt. Es gibt nur in 4 von 36 Läufen eines, und der Likud regiert ab 2019 in 25 Läufen ohne Yisrael Beiteinu. Miss zuerst, ob Rechts ohne Yisrael Beiteinu 2019 auf 61 kommt. Wenn ja, liegt es an Problem 1 (Mitte) und braucht keinen neuen Mechanismus. Dazu der Austritt Liebermans 2017 bis 2019 (heute 0 Läufe). Echt trat er im November 2018 wegen der Waffenruhe in Gaza zurück, das löste die Wahl 2019 aus. Woran fehlt es im Modell?
2. Anklage. Kommt in 19 Läufen, bis Ende 2019 nur in 6. Echten Zeitplan mit Quelle nachschlagen (Empfehlungen der Polizei, Ankündigung, Anklage) und messen, woran der späte Zeitpunkt im Modell hängt. Nicht einfach die Chance erhöhen.
3. Ra'am allein. Prüfe, ob es bei Ra'am den Wechsel an der Spitze zu Mansour Abbas gibt (in den Daten Strippenzieher, pragmatisch, Bekanntheit 10) und wann. Seine Linie war der Grund für den Alleingang 2021. Erst danach entscheiden wir über den arabischen Flügel (C 2).
4. B 3 a (wachsender Wille gegen den Regierungschef) erst, wenn es ein Patt gibt.

PUNKT D WEITER, Otzma
Ben-Gvir wird nicht bekannter, weil unsere Regel vom 4. Dezember gilt (ohne Sitz wächst man bis 30, PR wirkt darüber nur als Thema, vorher kam Marzel auf 90). Die Grenze bleibt. Echt kam Ben-Gvir 2021 über eine gemeinsame Liste rechts in die Knesset, erst mit dem Sitz kam die Bühne (mit Quelle prüfen). Miss, ob Otzma 2019 bis 2021 auf eine gemeinsame Liste kommt, ob Ben-Gvir einen Sitz bekommt, ob er Chef von Otzma wird, und was dann mit seiner Bekanntheit passiert. Gegenprobe Feiglin 2019. Danach C 1 (nationaler Flügel der Haredim) wie im Folgeauftrag zu v19.

REIHENFOLGE
1. Feste Prüfung zum Überfall in den Test.
2. AY.
3. AZ Schritt 1, dann BA neu messen.
4. BB und AX Nachtrag, dann Problem 2 messen.
5. AZ Schritt 2.
6. Punkt B 1 bis 3.
7. Punkt D, dann C 1.
8. Mitte über 30 (Problem 1) und der Rest der Liste aus v19 (Bindung in der Mitte, Zehut, arabische Listen, Tkuma).
9. Laufzeit aus AW zurückholen.
Ergebnisse in den Bericht Fable v21, offene Fragen mit Vorschlag in die Tabelle der Entscheidungen.
