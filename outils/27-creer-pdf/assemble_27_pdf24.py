"""Assemblage du sujet 27, version PDF24 : identique à ../assemble_v2.py, avec un ajustement du comptage de syllabes
pour les mots épelés ou anglais : « PDF24 » se dit « pé dé èf vingt-quatre », « PDF » « pé dé èf »,
« Creator » « cré a teur », « Tools » « toul » ; « P » (touche) se dit « pé ».
Usage : python3 assemble_27_pdf24.py script_27_pdf24.json 27_pdf24.mp3 sortie.mp4 render_27_pdf24.py
"""
import os, re, runpy, sys

OUTILS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, OUTILS)
import aligne as A

_orig = A.syllabes
def syllabes(t):
    t = re.sub(r"\bPDF24\b", "pé dé èf vin catre", t)
    t = re.sub(r"\bPDF\b", "pé dé èf", t)
    t = re.sub(r"\bCreator\b", "cré a teur", t)
    t = re.sub(r"\bTools\b", "toul", t)
    t = re.sub(r"\bet P\b", "et pé", t)
    return _orig(t)
A.syllabes = syllabes

sys.argv = [os.path.join(OUTILS, "assemble_v2.py")] + sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
