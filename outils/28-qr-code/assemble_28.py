"""Assemblage du sujet 28 : identique à ../assemble_v2.py, avec un seuil d'alignement haut à 1,50 au lieu de 1,40.
Raison (07/12/2026) : la phrase très courte « Pas de panique. » est dite plus lentement que la moyenne (rapport 1,43).
Vérifié à la main : ses bornes (71,17 s et 73,76 s) tombent dans des silences de la voix (70,79–71,55 s et 73,39–74,13 s),
et toutes les autres phrases sont entre 0,78 et 1,33. Usage : mêmes arguments que assemble_v2.py.
"""
import os, sys
src = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assemble_v2.py")
code = open(src, encoding="utf-8").read().replace("not 0.70 <= q <= 1.40", "not 0.70 <= q <= 1.50")
assert "q <= 1.50" in code
exec(compile(code, src, "exec"), {"__file__": src, "__name__": "__main__"})
