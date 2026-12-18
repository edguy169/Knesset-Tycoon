Folgeauftrag Opus zu Bericht v54 v1 (Knesset-Tycoon, Branch fable, 19. Dezember 2026)

Arbeitskopie wie in Bericht v54 (Zweig fable, Standard 366, 367, 370, 371, Code mit 375 bis 378 hinter Schaltern, Commit 4016cea). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Nächste Nummern doc_aenderungen 379, Fragen FCW, Problemliste 160, Bericht v55.

ZIEL

Zielrahmen aus Nachtrag 1 zu v46 unverändert. Pascal: wir sind weitergekommen, jetzt mal schauen, ob wir ans Ende kommen. Jeder Baustein ist inzwischen einzeln begründet (Bonus nach Sperren 375 mit 364, Flügel nach Quellen 378, Gewicht der Positionen 377, Neuheitsbonus 2,67). Diese Runde räumt die zwei Ursachen aus v54 ab, die den Likud nach unten ziehen, und misst danach alle Bausteine zusammen. Der Großlauf wartet.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v54

| Frage | Entscheidung |
| --- | --- |
| FCU (375 mit 364) | ja als Baustein. Beides erst in den Standard, wenn die Abstürze behoben sind (Punkt 4) |
| FCV | ja, Flügel nach Quellen (378) und Gewicht der Positionen (377) bleiben hinter Schaltern bis zum Gesamtlauf (Punkt 5). Religion der Partei Gantz gegen Quellen prüfen (Punkt 2) |

1. ZUERST. KULANU ALS NEUE PARTEI DER WAHL 2015 AUF DEM STAND MIT DEN NEUEN FLÜGELN (353, FBV neu)

Befund aus v54, 3b. Die Mitte der Traditionellen wählt 2015 Kulanu (57 bis 58 %), wie erwartet. Danach hängt sie an Kulanu und behält 2019 38 bis 66 % für Kulanu. Echt fiel Kulanu 2019 von 10 auf 4 Sitze. Die neue Mitte wird an 2015 geeicht und bekommt damit die volle Bindung an Kulanu als Hauptpartei ihrer Zelle, mit Bindung mal 2,67. Kulanu wurde aber erst im November 2014 gegründet, eine gewachsene Bindung konnte es 2015 nicht geben. FBV wurde in v46 verworfen, weil es damals nichts brachte. Damals gab es keine Mitte, die an Kulanu hängt.

a) 353 (Kulanu als neue Partei der Wahl 2015, WAHLEN_VOR_2015 0) mit Flügeln nach Quellen (378) messen, mit und ohne Paket und Positionen, eigene Eichung. Prüfen, ob es weitere Parteien gibt, die 2015 neu waren oder als neue Liste antraten, und für sie dasselbe nach Doc gilt (nur mit Quelle zum Gründungsdatum).
b) Zeigen, wie viel Bindung die Mitte der Traditionellen und der Säkularen Peripherie danach an Kulanu hat, und wohin sie an der ersten Wahl ab 2019 geht (Kulanu, Blau-Weiß, Likud). Kulanu 2019a echt 4 Sitze.

2. RELIGION DER PARTEI GANTZ GEGEN QUELLEN (FCV)

Die Partei Gantz steht bei Religion auf −40, Kulanu auf −10, die Mitte der Traditionellen auf +2 bis +27, bei den Kompromisslosen fällt Gantz aus der Vorauswahl (Problemliste 156). Mit Quellen prüfen (Programm 2019 von Chosen L'Yisrael und Blau-Weiß, Haltung zu Schabbat, Zivilehe, Wehrpflicht der Ultraorthodoxen, Selbsteinstufung der Wähler von Blau-Weiß nach Religiosität). Nur mit Quelle korrigieren, mit Eintrag in doc_aenderungen.

3. WOHIN DIE SITZE DES LIKUD GEHEN UND DIE FALKEN

a) Zerlegen, wohin der Likud zwischen D (Flügel Mitte mit Paket, 33 bis 35) und H (Flügel nach Quellen, Paket, Positionen 2,67, 22 bis 26) seine Sitze verliert, je Milieu und Flügel und an welche Parteien.
b) Die Falken im Säkularen Zentrum nachrechnen. Laut 3a sind sie 25 % des Milieus und wählen 2019 zu 43 % Likud (3b), das wären allein etwa 11 % Likud im Milieu. Die Zieltabelle zeigt für H im ganzen Milieu 4,6 %. Zahl prüfen, Fehler in Probe oder Modell beheben.

4. ABSTÜRZE DES LIKUD 2024 BIS 2026 (FCU)

Mit 375 fällt der Likud in bis zu 5 von 72 Läufen unter 12 (Standard 1), meist 2024 bis 2026. Jeden dieser Läufe mit Spur zerlegen (Chef, Verfahren, Treue, Abspaltungen, wohin die Wähler gehen, Bonus und Sperren zu dem Zeitpunkt). Liegt es an einem Fehler gegen das Doc, beheben. Liegt es an einer Regel, Mechanismus nach Doc vorschlagen, als Frage an Pascal in einfachen Worten mit Lösungsvorschlag.

5. GESAMTLAUF ALLER BAUSTEINE

Nach 1 bis 4 alle Bausteine zusammen messen. Bonus nach Sperren (375 mit 364), Neuheitsbonus 2,67, Flügel nach Quellen (378), Gewicht der Positionen (2,67 und ein Zwischenwert, wenn nötig), Kulanu als neue Partei (wenn 1 es trägt), Religion der Partei Gantz (wenn 2 eine Quelle hat), Berichtigungen aus 3 und 4. Je 72 Läufe, eigene Eichung.

Zeigen. Zielrahmen vollständig, Likud an jeder Wahl, Abstürze, zwei größte an jeder Wahl 2019a bis 2022 gegen echt (70, 65, 69, 47, 56), Blau-Weiß, Traditionelle und Säkulares Zentrum je Partei gegen die Quellen, Kulanu 2019a (echt 4), Startwahl, test_richtung, Band, Absurdes, Otzma ohne Sitz, Wahlen vor Mitte 2018 (Abschlussbedingung bis April 2019 nah am echten Verlauf, mit Flügeln nach Quellen und Positionen in v54 10 bis 14 von 33).

6. STANDARD UND ABSCHLUSS

a) Hält der Gesamtlauf beide Teile des Zielrahmens, test_richtung ohne Ausnahme grün und nichts Absurdes, alles in den Standard (Werte S und Daten mit Quelle von Pascal freigegeben, 375 und 364 nach FCU, 353 nach diesem Auftrag), mit Einträgen in doc_aenderungen.
b) Hält er es nicht, die beste Fassung mit Lücke zeigen, die Lücke zerlegen und als Frage an Pascal mit Lösungsvorschlag.
c) Ein Gesamtlauf der festen Tests am Ende, sonst nur betroffene Testdateien. Feste Tests nie lockern.
d) „Stand für den Großlauf“ erst, wenn Likud und Blau-Weiß im Zielrahmen sind und alle 12 festen Tests grün sind.
e) Bericht v55 mit Zieltabelle oben, Abschnitten zu 1 bis 6.
