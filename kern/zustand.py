"""Spielstand (Konzept v322). Enthält alles, was sich im Spiel ändert. Module lesen und ändern nur diesen Stand."""
import datetime, random
from dataclasses import dataclass, field

@dataclass
class Spielstand:
    datum: datetime.date
    startwert: int
    zufall: random.Random = field(init=False)
    sitze: dict = field(default_factory=dict)          # Liste -> Sitze in der Knesset
    regierung: dict = field(default_factory=dict)      # Kopf, Koalition, Ressorts
    termine: dict = field(default_factory=dict)        # Art -> Datum der nächsten Wahl
    chronik: list = field(default_factory=list)        # (Datum, Text)
    def __post_init__(self): self.zufall = random.Random(self.startwert)
    def melde(self, text): self.chronik.append((self.datum.isoformat(), text))
