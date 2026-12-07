"""Images zoomées (cadres jaunes) pour la fiche 28. Usage : python3 crops_28.py dossier_sortie
Écrans dessinés et neutres ; adresses INVENTÉES ; QR codes sans lien (texte « EXEMPLE - Espace 19 Numérique »)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_28 as V
from PIL import ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
YEL = V.YEL
def cadre(d, r, pad=6, col=YEL, w=7):
    d.rounded_rectangle([r[0] - pad, r[1] - pad, r[2] + pad, r[3] + pad], 10, outline=col, width=w)
def save(im, box, name):
    im.crop(tuple(int(v) for v in box)).save(f"{OUT}/{name}.png")
TEL = (V.PX - 6, V.PY - 6, V.PX + V.PW + 6, V.PY + V.PH + 6)

im = V.R.bg(); d = V.ecran_accueil(im); cadre(d, V.cam_rect()); save(im, TEL, "ouvrir")
im = V.R.bg(); d, q = V.viseur(im, 1.0); cadre(d, q, 4); save(im, TEL, "viser")
im = V.R.bg(); d, _ = V.viseur(im, 1.0, lien="ville-exemple.fr/menu"); cadre(d, V.lien_rect(), 4); save(im, TEL, "lien")
im = V.R.bg(); d = V.lens(im); cadre(d, V.lens_rect(), 4); save(im, (V.VX0, V.VY0 + 90, V.VX1, V.VY0 + 200), "lens")
im = V.R.bg(); d, r = V.parcmetre(im, True); cadre(d, r, 4, V.CORAIL); V.tampon(d, 470, 130); save(im, (160, 100, 720, 560), "piege")
im = V.R.bg(); d, b = V.deux_liens(im); save(im, (150, 110, V.W - 150, 540), "liens_exo")
print("ok")
