FOLGEAUFTRAG ZU BERICHT V36. Stand c3d379a auf fable, Standard v417. Prompt Opus v1, seine Grundregeln und alle Folgeaufträge und Nachträge gelten weiter. Du arbeitest ohne Pause, bis die Abschlussbedingung erfüllt ist. Du hältst auch nicht an, weil dein Gesprächsplatz angeblich voll ist. Dann legst du den Bericht als Zwischenbericht ab und arbeitest weiter. Fragen stellst du im Bericht und arbeitest an allem weiter, was nicht an ihnen hängt. Ist nichts mehr übrig, baust du die Vorschläge zu den offenen Fragen hinter Schaltern, misst sie und legst die Ergebnisse vor, statt den Zug zu beenden.

LAGE
Saubere Runde. Der Ärger der Wähler ist an der Quelle geeicht, die Vereinte Liste regiert im Standard nicht mehr mit Likud, Jüdischem Heim oder YB, Ra'am tritt mit dem Netz im Negev allein an. Das Band steht aber seit drei Runden bei 10 bis 11. Das ist die letzte Runde der Eichung. Danach kommt ein Großlauf mit 300 Läufen auf Pascals Rechner, aus ihm eine Prüfung auf absurde Fälle, dann wird eingefroren. Keine neuen Mechanismen außer den unten genannten. Was danach noch außerhalb des Bands liegt, kommt als Befund in den Bericht, nicht als neue Baustelle.

DAUER
Ein paar Minuten über 1200 s sind kein Hindernis, solange es nicht eskaliert. Für R3 gilt unten eine eigene Grenze. Nenn die Dauer weiter in jedem Bericht, mit Rechenzeit je Lauf.

ENTSCHEIDUNGEN ZU DEINEN FRAGEN
1. FAM 6, Kosten der Minderheit halb für gedeckte Sitze (meine Entscheidung, Änderung am Doc). Sitze, die ein Tolerierer schon mit Ja deckt, zählen bei den Kosten der Minderheit (5 je fehlendem Sitz, Entscheidung V) nur halb. Nicht ganz gestrichen, weil ein Tolerierer nach dem Doc frei abstimmt und Bennett 2022 genau daran fiel. Halb passt zur Regel, dass Tolerierer halb zählen. Gegenproben über 72 Läufe, Lauf 1 aus v418 (YB mit Kulanu und Bennett, vom Likud toleriert) nimmt die Vereinte Liste nicht mehr auf, keine Regierung mit der Vereinten Liste als Partner von Likud, Jüdischem Heim, Bennett oder YB, Minderheitsregierungen bleiben nicht absurd lange stehen (Zahl, Dauer, Sturz), Startwahl und Regierung 2015 unverändert, feste Tests grün. Doc-Zeile mit Datum.
2. FAM 5, R3 nach FAM 6 neu messen (Netz, nur im Wahlkampf, 0,2). Ist nichts absurd, kommt R3 in den Standard, solange die Dauer nicht über etwa 1900 s steigt. Liegt sie darüber, als Frage mit Zahlen vorlegen. Gegenproben wie in v415 und v421, dazu die Stufen je Paar für Ra'am und die Vereinte Liste.
3. FAM 1. Gantz 2020 wird nicht über den Ärger erzwungen. Die Doc-Zeile über angekündigte Linien nennt nur noch Bennett 2021. Die Wirkung mal 1,7 kommt nicht, Faktor bleibt 1. Problemliste 75 und 76 als angenommen schließen.
4. FAM 2. Zuerst prüfen, warum UTJ das Kulturbudget will. Nach unserem Entwurf (Nachtrag 4 zu v32, B3 e) interessiert die Kulturförderung nur das Säkulare Zentrum, die Säkulare Peripherie und die Traditionellen, alle anderen Milieus sind egal. Zerleg, woher der Wert für UTJ kommt (Gesetz zum Budget, Programm, Haltung, Ressortwert). Ist es ein Fehler in den Daten oder im Code, berichtigen und B mit FX und erstem Wunsch neu messen. Gegenproben wie in Folgeauftrag zu v35 Punkt 3. Passt die Verteilung dann, kommt B in den Standard. Sonst bleibt B aus und Problemliste 78 als Befund stehen. 298 bleibt verworfen.
5. FAM 3, deine Messung ja, hinter Schalter (beim Ereignis Listen für die Partei Ya'alon die Chance zu regieren mit dem führenden Herausforderer). AMT_BETA bleibt bei 1,0, die feste Prüfung mit Meretz wird nicht geändert. Bringt die Messung nichts, Problemliste 79 als Befund.
6. FAM 4, 300 ja, Berichtigung nach dem Doc, in den Standard. Bei UTJ danach die Größe des Milieus prüfen (Anteil an den Wahlberechtigten 2015 und 2019 gegen Quelle). Nur berichtigen, wenn die Daten falsch sind.

VORBEREITUNG GROSSLAUF UND PRÜFUNG AUF ABSURDES
7. tests/verlauf/auswertung.py liest fest /tmp/verlauf. Den Ordner wie in lauf.py aus VERLAUF_ORDNER nehmen (Standard /tmp/verlauf), damit der Großlauf auf Windows ohne Eingriff läuft. Sonst nichts an der Auswertung ändern.
8. Prüfung auf absurde Fälle als Auswertung, noch kein fester Test. Sammle aus allen Berichten und Problemlisten die Fälle, die wir als absurd bewertet haben, und zähl sie in auswertung.py je Lauf mit Lauf und Datum. Mindestens die Vereinte Liste als Partner von Likud, Jüdischem Heim, Bennett oder YB, Tkuma, Religiöser Zionismus oder Otzma als Tolerierer einer Regierung mit arabischer Liste, Partei Netanyahu mit Hadash und Balad, keine Regierung 2015, Likud unter 10 Sitzen vor 2019. Erfinde keine neuen Fälle. Liste der Fälle mit Quelle (Bericht, Problemliste) in den Bericht. Ob daraus ein fester Test wird, entscheidet Pascal nach dem Großlauf.

REIHENFOLGE
1. FAM 4 (300) und FAM 1 (Doc-Zeile) einbauen, feste Tests grün, neuer Standard.
2. FAM 6, messen.
3. FAM 5 (R3), messen.
4. FAM 2 (UTJ und Kultur, dann B), messen.
5. FAM 3, messen.
6. UTJ, Größe des Milieus.
7. Punkte 7 und 8.
8. Abschlussmessung des Standards mit beiden Sätzen von Startwerten (72 Läufe), mit der Prüfung auf Absurdes. Im Bericht eine Tabelle aller Werte, die noch außerhalb des Bands liegen, mit Ursache in einem Satz.

BERICHT
Bericht v37 und Problemliste v37, nach jedem Schritt fortschreiben, committen und pushen. Nächste Nummern doc_aenderungen 302, Fragen ab FAN, Problemliste ab 82.
