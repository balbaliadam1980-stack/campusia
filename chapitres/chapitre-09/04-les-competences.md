# scripts/taux_presence.py
import sys

presents, inscrits = int(sys.argv[1]), int(sys.argv[2])
taux = 0.0 if inscrits == 0 else 100 * presents / inscrits
print(f"{presents}/{inscrits} ({taux:.0f} %)")
