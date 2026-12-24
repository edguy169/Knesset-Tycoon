"""Feste Reihenfolge für Mengen. Python würfelt die Reihenfolge, in der eine Menge von Texten durchlaufen wird, je Prozess neu. Hängt das
Ergebnis daran, rechnet derselbe Startwert jedes Mal ein anderes Spiel, und nach dem Laden geht es anders weiter.
Wo nur Reihenfolge, aber kein Vorrang im Spiel ist, reicht sorted(). Wo der Erste einen Vorteil hat (Gleichstand, wer zuerst kommt),
nimmt gemischt() eine Reihenfolge, die je Woche, Startwert und Anlass wechselt. So hat niemand dauerhaft Vorrang, weil sein Name mit A
beginnt, und der Zufall des Spiels wird nicht angefasst."""
import zlib

def gemischt(menge, *anlass):
    return sorted(menge, key=lambda x: (zlib.crc32(repr((x,) + anlass).encode()), repr(x)))
