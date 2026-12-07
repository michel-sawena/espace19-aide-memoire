"""Assemblage du sujet 27 : identique à ../assemble_v2.py, avec un ajustement du comptage de syllabes
pour les mots prononcés à l'anglaise ou épelés : « PDF » se dit « pé dé èf » (3 syllabes, la règle en compte 1),
« Microsoft Print to » se dit « maï cro soft print tou » ; « P » (touche) se dit « pé ».
Usage : python3 assemble_27.py script_27.json 27.mp3 sortie.mp4 render_27.py
"""
import os, re, runpy, sys

OUTILS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, OUTILS)
import aligne as A

_orig = A.syllabes
def syllabes(t):
    t = re.sub(r"Microsoft Print to", "maï cro soft prin tou", t)
    t = re.sub(r"\bPDF\b", "pé dé èf", t)
    t = re.sub(r"\bet P\b", "et pé", t)
    return _orig(t)
A.syllabes = syllabes

sys.argv = [os.path.join(OUTILS, "assemble_v2.py")] + sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
