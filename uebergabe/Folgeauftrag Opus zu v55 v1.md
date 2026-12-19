Folgeauftrag Opus zu Bericht v55 v1 (Knesset-Tycoon, Branch fable, 19. Dezember 2026)

Arbeitskopie wie in Bericht v55 (Zweig fable, Standard 366, 367, 370, 371, Code mit 375 bis 385 hinter Schaltern, Commit 59f3607). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Nächste Nummern doc_aenderungen 386, Fragen FDC, Problemliste 172, Bericht v56.

ZIEL

Zielrahmen aus Nachtrag 1 zu v46 unverändert. Grundlage ist G1 (Gesamtlauf ohne 383). Dort liegt der Likud fast im Rahmen (26 bis 29), die Traditionellen wählen nach Lage (Likud 49 %), Gantz startet wie echt. Es fehlt das Duell (Blau-Weiß 21, zwei größte 52 / 48 / 47). In Q3 (v53, Bonus nach der Startwahl immer 2,67) gab es das Duell (Blau-Weiß 30, zwei größte 69 / 65). Mit 375 steigt der Bonus nur bei Sperren gegen den Ministerpräsidenten, an den Wahlen 2019 liegt deren Anteil in der Mitte bei 0,11 (v54, 1), der Bonus bleibt meist 1,0. Echt hatten Arbeitspartei, Lapid und Gantz Netanyahu schon im Januar 2019 ausgeschlossen, vor der Ankündigung der Anklage (28. Februar 2019), wegen der laufenden Ermittlungen und der Empfehlungen der Polizei 2018. Für April 2019 hast du selbst 60 % Sperren errechnet. Der Großlauf wartet.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v55

| Frage | Entscheidung |
| --- | --- |
| FCX | ja, Doc-Text „gilt für Parteien mit höchstens zwei Knessetwahlen vor 2015, ältere starten voll“, Code bleibt |
| FCY (383) | nein, vorerst. G2 hält den Likud, verliert aber Blau-Weiß bei den Traditionellen (6 %), 11 Abstürze, test_richtung rot. G1 ist der Weg. 383 bleibt hinter dem Schalter |
| FCZ (384) | ja. Ein Flügel Mitte hat kein hartes Ende, test_richtung prüft bei ihm keine Reihenfolge. Das ist der richtige Inhalt für diesen Flügel, keine Lockerung. In den Gesamtlauf und mit ihm in den Standard |
| FDA | ja. Die Wahlgeschichte der Strömung zählt bei Fortsetzung unter neuem Namen ohne die alte Partei daneben (Otzma voll), Abspaltungen einer Person zählen neu (Yachad 0, Hatnua 1) |
| FDB | nicht jetzt, tritt nur mit 383 auf. test_richtung bleibt unverändert |

1. WARUM DIE SPERREN 2019 FEHLEN

a) Für jede erste Wahl ab 2019 in G1 (v756/v760) zeigen. Wird gegen Netanyahu ermittelt (seit wann), ist die Anklage angekündigt (seit wann), welche Listen haben eine Sperre gegen ihn und über welchen Weg (Groll ab 60, 364), wie hoch ist der Anteil, welcher Bonus ergibt sich. Dazu die Verteilung über alle Läufe.
b) Prüfen, ob die Verfahren gegen Netanyahu im Doc als historisches Ereignis mit Datum stehen (Ermittlungen ab Ende 2016, Empfehlungen der Polizei Februar und Dezember 2018, Ankündigung der Anklage 28. Februar 2019, Anklage November 2019) oder nur über die Zufallsregeln für Ermittlungen (Doc Skandale, 193) laufen. Wenn sie als Ereignis im Doc stehen und der Code sie anders rechnet, Fehler gegen das Doc beheben.
c) Je nach Ergebnis. Gilt 364 erst ab der Ankündigung der Anklage und kommt sie im Spiel meist zu spät, 364 schon ab einer Ermittlung gegen den Ministerpräsidenten gelten lassen (Vorschlag Pascals Assistenz, gilt für alle, Schalter, Eintrag in doc_aenderungen als Ergänzung zu 364). Echter Ablauf, Gabbay schloss Netanyahu im Januar 2019 aus, Gantz und Lapid ebenso, vor der Ankündigung. Liegt es an etwas anderem (Bezugsgröße des Anteils, Grenzen 20 und 60 %, Gantz noch nicht gegründet), das mit Zahlen zeigen und eine Lösung nach Doc als Frage vorschlagen.
d) Messen auf G1 mit der Lösung, 72 Läufe, eigene Eichung. Zeigen, wie oft und wie stark der Bonus an jeder Wahl 2019a bis 2022 steigt, und den vollständigen Zielrahmen, vor allem Blau-Weiß und die zwei größten gegen echt (70, 65, 69, 47, 56). Das Duell soll 2019 bis 2020 entstehen und 2021 schwächer sein.

2. test_spiel_2015 ROT IM GESAMTLAUF (Problemliste 171)

Im Gesamtlauf G1 ist die erste Regierung 2015 oft eine Einheitsregierung Likud, Zionistische Union und Kulanu (8 von 20), die echte Koalition Likud, Kulanu, Jüdisches Heim, Shas, UTJ nur 7 von 20, Likud mit Zionistischer Union und Yisrael Beiteinu 4 von 20. Die Startwahl selbst trifft. Abschlussbedingung 2 verlangt bis April 2019 den echten Verlauf.

a) Zerlegen, welcher Baustein des Gesamtlaufs die Regierungsbildung 2015 verschiebt (je Baustein einzeln an- und abschalten, Flügel nach Quellen, Gewicht der Positionen, Paket, 353, 381, 384, Neuheitsbonus 2,3) und über welchen Teil der Bildung (Wunschkoalition, Nähe der Partner, Lager, Abzüge, Kosten, Angebote).
b) Liegt es an einem Fehler gegen das Doc, beheben. Liegt es an einer Regel, Lösung nach Doc als Frage. Den Test nicht anpassen.

3. GESAMTLAUF UND STANDARD

a) Nach 1 und 2 den Gesamtlauf neu (G1 mit der Lösung aus 1, Berichtigungen aus 2, 384 nach FCZ, 381 mit Otzma nach FDA), 72 Läufe, eigene Eichung, vollständiger Zielrahmen wie in v55, dazu test_spiel_2015 und die erste Regierung 2015 je Koalition.
b) Hält er beide Teile des Zielrahmens, alle 12 festen Tests grün und nichts Absurdes, alles in den Standard (Werte S und Daten mit Quelle freigegeben, 375 und 364 nach FCU, 353, 378, 381, 382, 384, 385 und die Lösung aus 1 nach Pascals Entscheidung), mit Einträgen in doc_aenderungen.
c) Hält er es nicht, die beste Fassung mit Lücke zeigen, die Lücke zerlegen und als Frage an Pascal mit Lösungsvorschlag.
d) Ein Gesamtlauf der festen Tests am Ende, sonst nur betroffene Testdateien. Feste Tests nie lockern.
e) „Stand für den Großlauf“ erst, wenn Likud und Blau-Weiß im Zielrahmen sind und alle 12 festen Tests grün sind.
f) Bericht v56 mit Zieltabelle oben, Abschnitten zu 1 bis 3.
