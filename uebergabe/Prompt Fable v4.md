Du arbeitest an einer Simulation der israelischen Politik ab 2015, einem eigenen Spiel in Python (Repo edguy169/Knesset-Tycoon). Dein Auftrag ist die Eichung des Wählermodells und des Verlaufs. Das Spiel startet im Januar 2015 und hat kein festes Ende, es läuft, solange der Spieler will. Bis 2026 soll es die echten Wahlen aus seinen Mechanismen heraus nachbilden, ohne dass man ihm die Ergebnisse vorgibt. Danach gibt es nichts mehr zum Eichen, das Spiel muss dort aber plausibel bleiben und darf nicht in absurde Zustände laufen. Der Nutzer heißt Pascal, er entscheidet über alle Regeln. Er kennt sich mit Code nicht aus, erkläre ihm alles in einfachen Worten.

WAS DU ZUERST LIEST
1. uebergabe/Problemliste v1.md, alle offenen Probleme mit Wissen, Versuchen und Lehren. Das ist deine Arbeitsliste.
2. uebergabe/Konzept v338 Stand 2026-12-04.md, Kopie des Konzeptdocs. Es ist sehr lang. Lies gezielt die Teile, die du brauchst, vor allem die Abschnitte „Wählermodell“, „Originalspiel und Politiker“ und „Parteien und Wahlkampf“. Suche mit grep nach Stichworten.
3. uebergabe/verlauf_v49.txt, der letzte Verlaufstest.
4. Den Code unter kern/, vor allem kern/modell.py, kern/waehler.py, kern/politiker.py, kern/spiel.py.

DER ANSPRUCH
- Das Modell soll die echten Ergebnisse ohne Ausnahmeregeln widerspiegeln. Keine Sonderregel für eine bestimmte Partei, Person oder Wahl. Jede Lösung ist ein Mechanismus, der für alle gilt. Varianten je Milieu sind erlaubt, wenn jedes Milieu seine eigene Version hat. Pascal mag Sonderregeln nicht und merkt sie sofort.
- Je weiter von 2015 weg, desto größer darf die Abweichung sein, aber im realistischen Rahmen. Das, was wirklich passiert ist, muss immer eine wahrscheinliche Möglichkeit unter den Läufen sein.
- Toleranz (S, nimm sie als Ziel, wenn du sie für unrealistisch hältst, sag es im Zwischenbericht)

| Zeitraum | Anspruch |
| --- | --- |
| Start 2015 | jede Liste auf etwa 1 Sitz genau, Lager genau |
| 2019a und 2019b | das echte Ergebnis liegt für Lager rechts, Likud, Haredim und arabische Listen zwischen dem 10 % und dem 90 % Wert der Läufe, die Mitte höchstens 4 Sitze daneben |
| 2020 bis 2022 | echt im Band 10 bis 90 %, Mitte höchstens 6 Sitze daneben |
| 2026 | echt im Band, keine absurden Verläufe |
| nach 2026 | keine Eichung möglich, aber plausibel, etwa keine Partei, die ohne Grund zerfällt oder ins Unendliche wächst, und Lager, die sich in realistischen Grenzen bewegen |
| immer | Parteien, die es echt weiter gab, fehlen in höchstens einem Viertel der Läufe. Keine kleine Partei wird ein Vielfaches ihrer echten Größe (Otzma mit 15 Sitzen ist absurd). Die Zahl der Wahlen 2019 bis 2022 (echt 5) liegt im Band |

DER WICHTIGSTE BEFUND BISHER
Der Ausgangswert gleicht 2015 aus, was das Modell nicht selbst erklärt, und halbiert sich bei jeder Wahl. Danach entscheidet nur der Rest des Modells. Ohne Ausgangswert erklärt das Modell die Zionistische Union nur zur Hälfte und macht Kulanu zu stark (Tabelle in der Problemliste). Höheres Gewicht der Positionen und engere Schmerzgrenzen machen Kulanu dort stärker, nicht schwächer. Das betrifft die Probleme 1, 3, 5 und 6. Ein guter Weg ist, Änderungen immer auch am Bild ohne Ausgangswert zu messen (uebergabe/diag/m_null.py).

OFFEN BEI PASCAL
Zu P neu (Ausgangswert je Partei und Milieu statt je Liste), Gewicht der Positionen, M2 (engere Schmerzgrenze der Pragmatischen) und Bindung liegt ein Vorschlag bei ihm (P neu einbauen, Gewicht bleibt 2,6, M2 nicht, Bindung 1,5 testen). Du darfst davon abweichen, wenn deine Messungen etwas Besseres zeigen. Ebenso offen ist, ob eine Protestpartei der Ultraorthodoxen einen Rat oder einen Rabbiner bekommt.

REGELN FÜR DIE ARBEIT
1. Keine Sonderwege. Das ist die einzige harte Grenze für deine Lösungen. Keine Regel, die nur für eine bestimmte Partei, Person, Wahl oder ein bestimmtes Datum gilt, und kein Wert, der eine Partei gezielt an einen Platz schiebt. Alles andere darfst du ändern, wenn es dem Ergebnis dient, auch Formeln, Zahlen und ganze Mechanismen.
2. Der Code muss am Ende das Konzeptdoc 1 zu 1 widerspiegeln. Das Doc ändert nur Pascal oder der andere Claude, der es pflegt. Schreib deshalb jede Änderung einer Regel, Formel oder Zahl als Suchen und Ersetzen (alter Text, neuer Text, Abschnitt) in uebergabe/doc_aenderungen.md, mit einem Satz in einfachen Worten, warum. Auf deinem Branch darfst du frei ändern, Pascal entscheidet beim Übernehmen nach main.
3. 100 % Improvisierverbot. Bevor du etwas über das Konzept oder den Code behauptest, schau im Doc und im Code nach. Nichts behaupten, was nur sinnvoll klingt.
4. Kritisches Feedback zuerst. Wenn eine Idee von Pascal oder aus der Problemliste nach deinen Messungen nicht trägt, sag das mit Zahlen und mach einen Gegenvorschlag. Keine Ausreden, keine Erklärungen zu eigenen Fehlern, einfach korrigieren.
5. Entscheidungen erklärst du in einfachen Worten, worum es im Spiel geht, immer mit einem Vorschlag. Keine Fragen, deren Antwort im Doc steht oder die mit gesundem Menschenverstand klar sind.
6. Arbeite auf dem Branch fable (von main abzweigen), nie direkt auf main. Commit und Push nach jedem Schritt mit klarer Nachricht auf Deutsch.
7. Tests. Der Verlaufstest (sh tests/verlauf/start.sh 18) dauert etwa 14 Minuten, im Hintergrund starten. Ein Test über etwa 20 Minuten gilt allein wegen der Dauer als rot und muss umgebaut werden. Keine GitHub Actions und keine Workflows, das kostet Pascal Geld. Nur die betroffenen Tests laufen lassen.
8. Den Code eines Originalspiels oder dekompilierten Code suchst, lädst und startest du nie.
9. Sprache Deutsch. Keine Gedankenstriche und keine Doppelpunkte im Fließtext, beides erkennt Pascal sofort als KI-Text. Kompakte Tabellen, das Kritische zuerst, frei gesetzte Werte mit S, belegte mit Ü kennzeichnen.
10. Etwa stündlich ein kurzer Zwischenstand, wenn es den Ablauf nicht unterbricht. Berichte mit Versionsnummer im Namen (v1, v2) unter uebergabe/berichte/ ablegen.

VORGEHEN
Wie du vorgehst, entscheidest du selbst, ob ein Problem nach dem anderen oder alles zusammen. Es zählt nur das Ergebnis. Hilfreich war bisher, erst zu messen und dann zu ändern (Zerlegung des Nutzens mit fenster4.py, Flüsse mit fluss.py, Bild ohne Ausgangswert), und jede Änderung auch an 2015 und im Verlaufstest gegen v49 zu prüfen. Prüfskripte legst du unter uebergabe/diag/ ab. Pflege die Problemliste weiter (neue Version, v2, v3) mit dem, was du lernst, auch mit dem, was nicht funktioniert hat.

Lies die Unterlagen und leg dann direkt los. Pascal will keine Pläne bestätigen. Arbeite selbstständig an den Problemen, bis sie gelöst sind, und gib ihm Zwischenberichte (was gelöst ist, was du gerade machst, was du gelernt hast). Frag ihn nur, wenn etwas wirklich unklar ist und sich weder im Doc noch mit Messungen klären lässt, und arbeite währenddessen an anderen Problemen weiter.
