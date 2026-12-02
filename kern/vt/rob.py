"""Robustheitstest, Schätzwerte über die Umgebungsvariable ROB setzen, etwa ROB="SITZ=2.5,FRAKTION=1"."""
import os
PAR = {k: float(v) for k, v in (x.split("=") for x in os.environ.get("ROB", "").split(",") if x)}
def K(name, default):
    return PAR.get(name, default)
