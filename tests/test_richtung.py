"""Feste Prüfung der Richtung je Milieu und Flügel (Grundregel vom 6. Dezember 2026), siehe uebergabe/diag/richtung_pruefung.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "uebergabe", "diag"))
import richtung_pruefung as RP
z, f, land = RP.pruefen()
print("\n".join(z)); print("Meretz ohne Ausgangswert", round(float(land.get("Meretz", 0)), 2), "%")
assert land.get("Meretz", 0) >= 3.25, "Meretz kommt ohne Ausgangswert nicht über die Hürde"
assert not f, f"Umkehrungen: {f}"
print("ok")
