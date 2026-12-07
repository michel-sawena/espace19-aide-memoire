"""Images zoomées (cadre jaune) pour la fiche 27, version PDF24. Usage : python3 crops_27_pdf24.py dossier_sortie"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_27_pdf24 as V
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
YEL = V.YEL; R = V.R; N = V.V
def frame(d, r, pad=8): d.rounded_rectangle([r[0] - pad, r[1] - pad, r[2] + pad, r[3] + pad], 10, outline=YEL, width=8)
def save(im, crop, name, scale=1.0):
    c = im.crop(tuple(int(v) for v in crop)); c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS); c.save(f"{OUT}/{name}.png")
def shot(im, r, crop, name, scale=1.0, cur=True):
    d = ImageDraw.Draw(im); frame(d, r)
    if cur: R.cursor(d, *R.center(r), 1.2)
    save(im, crop, name, scale)

save(V.notepad(), (N.NX - 6, N.NY - 6, N.NX + 520, N.NY + 260), "ouvrir", 0.9)
shot(V.notepad("hover"), V.ITEM_IMP, (N.NX - 6, N.NY + 40, N.NX + 420, V.DROP[3] + 10), "fichier", 0.9)
shot(V.print_dialog("hover"), V.OPT_PDF, (V.PX - 6, V.PY + 50, V.PX + 430, V.opt(2)[3] + 20), "imprimante", 0.9)
shot(V.print_dialog("pdf"), V.BTN_IMP, (V.PX - 6, V.PY + 50, V.PX + 430, V.PY + V.PH + 10), "imprimer", 0.75)
shot(V.save_dialog(), V.D_DOC, (N.DX - 6, N.DY + 30, N.DX + 520, N.DY + 320), "documents", 0.9)
im = V.save_dialog(True, V.NOM_PDF); d = ImageDraw.Draw(im); frame(d, V.NAME_FIELD, 5); shot(im, V.BTN_ENR, (N.DX, N.DY + N.DH - 160, N.DX + N.DW + 10, N.DY + N.DH + 10), "nom", 0.75)
shot(V.explorer_docs(True), V.PDF_R, (R.WX - 6, R.WY - 6, R.WX + 840, R.WY + 360), "retrouver", 0.7)
print("ok")
shot(V.assistant(True), V.BTN_SAVE, (V.AX - 6, V.AY - 6, V.AX + V.AW + 6, V.AY + 420), "assistant", 0.6)
im, bar = V.site_pdf24(); save(im, (140, 90, 1140, 420), "site", 0.5)
print("ok assistant")
