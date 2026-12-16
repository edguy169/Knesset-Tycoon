Nachtrag 2 zu Folgeauftrag Opus zu v46 v1 (Knesset-Tycoon, Branch fable, 17. Dezember 2026)

Gilt zusätzlich zum Folgeauftrag zu v46 und zu Nachtrag 1. Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Die laufenden Messungen (Gewicht des Bonus für das Amt bei Prinzipientreuen und Kompromisslosen, Sitze hoch 5) laufen weiter.

1. FCA, ANTWORT PASCAL. DIE TREUE GEHÖRT DER PERSON

Dein Vorschlag (Austritte nach Urteil getrennt zählen, nicht absurd) ist abgelehnt. Absurd ist nicht der Austritt, sondern dass Netanyahu nach Urteil und Begnadigung seinen Nachfolger knapp verliert (v591 Lauf 12 gegen Regev 49 zu 51, v591 Lauf 17 gegen Ya'alon 50 zu 50). Pascal dazu sinngemäß: ein verurteilter und begnadigter Netanyahu hätte jeden Nachfolger klar geschlagen. Die Mitglieder hängen an ihm, nicht am Vorsitz.

Ursache laut deiner Spur. Die Treue hängt im Code am Amt. Nach der Sperre fängt der Nachfolger bei 30 an, Netanyahu geht mit Treue 0 in die Herausforderung (als Chef 2020 waren es etwa 16 Punkte, 108,8 zu 86,0 gegen Regev). 337 regelt nur die Rückkehr ins Amt, nicht den Weg dorthin. Das ist eine Lücke im Doc.

Neue Regel (Entscheidung Pascal, gilt für alle Parteien mit Herausforderung, Werte S, Eintrag in doc_aenderungen mit der nächsten freien Nummer, Abschnitt Chef, Treue)

| Fall | Regel |
| --- | --- |
| Chef verliert den Vorsitz, ohne dass die Partei gegen ihn entschieden hat (Sperre nach Urteil, Rücktritt, Krankheit) | er nimmt seine Treue als Person mit |
| solange er nicht Chef ist | sie rückt nach jeder Knessetwahl ein Viertel auf 30 zu, baut sich also langsam ab |
| er fordert den Nachfolger heraus oder kandidiert bei der Wahl des Vorsitzes | er bekommt den Bonus aus seiner Treue wie als Chef, (Treue minus 30) durch 3,5 bei allen Gruppen |
| er verliert eine Herausforderung oder die Wahl des Vorsitzes | die Partei hat gegen ihn entschieden, seine Treue ist weg |
| er gewinnt | 337 wie bisher, er führt seine Treue als Chef weiter |
| Nachfolger | fängt wie bisher bei 30 an |

Umsetzung in kern/treue.py, hinter Messschalter, im Standard. Prüfpunkt „Netanyahu verlässt den Likud“ bleibt bei 0 und zählt alle Fälle, auch nach Urteil. Getrennt ausweisen darfst du sie zur Auskunft. Messen auf dem besten Stand aus Punkt 1 und 2 des Folgeauftrags, die Spur der Wahl des Vorsitzes (KT_SPUR_VORSITZ) für alle Herausforderungen mit einem früheren Chef als Herausforderer zeigen.

2. BLAU-WEISS ZERLEGEN, BEVOR WEITER AN GEWICHTEN GEDREHT WIRD

Mit stärkerer Bindung wird Blau-Weiß kleiner (mal 2,67 17 / 8 / 17), weil neue Parteien keine Bindung haben. Echt war Blau-Weiß 2019 eine gemeinsame Liste von Gantz und Yesh Atid (Lapid gab die Spitze ab). Nach dem Doc hat eine gemeinsame Liste die Bindung ihrer besten Partei, mit Yesh Atid auf der Liste brächte sie deren Stammwähler mit, und stärkere Bindung würde Blau-Weiß halten statt schwächen. „Blau-Weiß (Liste Gantz)“ im Zwischenstand zeigt nicht, ob Yesh Atid dabei ist.

a) Für 2019a, 2019b und 2020 je Variante (Standard v590, Bindung mal 2, mal 2,67, β 2, Bindung mal 2 mit β 2) angeben, in wie vielen Läufen Gantz und Yesh Atid auf einer Liste antreten, und Blau-Weiß mit und ohne Yesh Atid getrennt (Mitte, 10 %, 90 %).
b) Wo die Liste ausbleibt oder zerbricht, mit der Spur der Listenverhandlung zeigen, warum (wer lehnt ab, an welcher Bedingung, Groll, Spitzenplatz, Rotation). Wo sie steht und trotzdem klein bleibt, zeigen, ob die Bindung der Liste der von Yesh Atid entspricht, wie es das Doc verlangt.
c) Liegt es an einem Fehler im Code gegen das Doc, beheben. Liegt es an einer Regel im Doc, als Frage mit Lösungsvorschlag an Pascal, bis dahin weiterarbeiten. Erst danach entscheiden, ob für Blau-Weiß noch ein anderer Hebel nötig ist (Sammeln, 350).

3. BERICHT

Beides in Bericht v47, eigene Abschnitte. Zielrahmen aus Nachtrag 1 gilt weiter. Feste Tests nie lockern.
