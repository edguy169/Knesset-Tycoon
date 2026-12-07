"""Feste Prüfung der Richtung je Milieu und Flügel (Grundregel vom 6. Dezember 2026), siehe uebergabe/diag/richtung_pruefung.py.

Entscheidung AR von Pascal vom 7. Dezember 2026 zu drei Zellen, Belege aus Änderung 143.
1. Nationalreligiöse kompromisslos, Tkuma vor oder gleichauf mit dem Jüdischen Heim, bleibt. Beleg IDI zur Wahl 2021, Nationalharedim
   wählten den Religiösen Zionismus zu 42 % und Yamina zu 4 % (https://en.idi.org.il/articles/39417).
2. Nationalreligiöse pragmatisch, verlangt wird nur, dass Likud und Jüdisches Heim beide vorn liegen. Belege, 2015 wechselten rechte
   Wähler in den letzten Tagen strategisch zum Likud (https://fivethirtyeight.com/features/how-israels-exit-pollsters-missed-right-wing-rally-for-netanyahu,
   Uvdot-Studie https://www.jpost.com/israel-news/politics-and-diplomacy/study-finds-28-percent-decided-how-to-vote-just-ahead-of-election-398712),
   in den Siedlungen lag das Jüdische Heim nur knapp vor dem Likud (https://www.jpost.com/Israel-Elections/More-settlers-voted-for-Bayit-Yehudi-data-shows-394675),
   2021 wählten 23 % aller Nationalreligiösen Likud (IDI wie oben).
3. Traditionelle im Nationalen Flügel, das harte Ende ist der Likud selbst, geprüft wird Likud gegen die gemäßigteste Partei. Belege
   JPPI, 47 % der wenig religiösen und 55 % der religiösen Traditionellen wählten Likud (https://jppi.org.il/en/%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%AA%D7%99%D7%9D/s/3.1.3/),
   IDI 2021, bei den religiösen Traditionellen Shas 10 % und Religiöser Zionismus 7 %."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "uebergabe", "diag"))
import richtung_pruefung as RP
z, f, land = RP.pruefen()
print("\n".join(z)); print("Meretz ohne Ausgangswert", round(float(land.get("Meretz", 0)), 2), "%")
assert land.get("Meretz", 0) >= 3.25, "Meretz kommt ohne Ausgangswert nicht über die Hürde"
assert not f, f"Umkehrungen: {f}"
print("ok")
