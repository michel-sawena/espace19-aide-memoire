"""Vidéo « 27 - Créer un PDF », version 2 avec PDF24 Creator (consigne de Michel du 07/12/2026).
Usage : python3 render_27_pdf24.py script_27_pdf24.json durations.json out.mp4
        python3 render_27_pdf24.py --estimate script_27_pdf24.json durations.json
Réutilise render_27.py (version 1, Microsoft Print to PDF) : Bloc-notes, fenêtre d'impression, enregistrement, Explorateur.
Libellés écrits tels quels (voir sources_27_pdf24.md) : imprimante « PDF24 », « assistant PDF24 », « PDF24 Tools »,
« Fichier », « Imprimer », « Documents », « Nom de fichier », bouton « Enregistrer », « Ctrl + P ».
Bouton d'enregistrement de l'assistant : libellé français non confirmé par l'aide officielle (anglais « Save as PDF ») ;
dessiné avec une disquette et le mot « Enregistrer », comme dans la consigne de Michel. Autres boutons de l'assistant :
icônes et barres grises (non écrits). Aucun logo de marque reproduit.
"""
import json, math, os, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import render_27 as B
from render_27 import R, O, V, W, H, FPS, F, YEL, INK, GRIS, ROUGE, notepad, ITEM_IMP, LIST, BTN_IMP, opt, \
    printer_icon, pdf_icon, save_dialog, NAME_FIELD, BTN_ENR, D_DOC, explorer_docs, PDF_R, ACCUEIL, act, PX, PY, PW, PH
from PIL import Image, ImageDraw

NOM_PDF = B.NOM_PDF
BLEU = (0, 103, 192)
B.PDF_PR = "PDF24"          # nom de l'imprimante dans la liste (confirmé)
OPT_PDF = opt(1)

def p24_icon(d, x, y, s=1.0):
    """Petite imprimante PDF neutre (pas le logo PDF24)."""
    printer_icon(d, x, y + 4 * s, s, (150, 30, 40))

def print_dialog(state="ferme"):
    """Même fenêtre qu'en version 1, l'imprimante « PDF24 » remplace « Microsoft Print to PDF »."""
    return B.print_dialog(state)

# ---------- assistant PDF24 ----------
AX, AY, AW, AH = 200, 70, 880, 560
def abtn(i): x = AX + AW - 300; y = AY + 80 + i * 74; return (x, y, x + 270, y + 60)
BTN_SAVE = abtn(0)
def assistant(hover=False):
    im = notepad(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([AX + 8, AY + 10, AX + AW + 8, AY + AH + 10], 12, fill=(10, 30, 70))
    d.rounded_rectangle([AX, AY, AX + AW, AY + AH], 12, fill=(248, 248, 250), outline=(140, 150, 170), width=2)
    d.rounded_rectangle([AX, AY, AX + AW, AY + 50], 12, fill=(236, 238, 243)); d.rectangle([AX, AY + 38, AX + AW, AY + 50], fill=(236, 238, 243))
    p24_icon(d, AX + 16, AY + 10, 0.8); d.text((AX + 54, AY + 12), "Assistant PDF24", font=F(21, "s"), fill=(20, 20, 20))
    V.croix(d, AX + AW - 26, AY + 25)
    # aperçu du document
    pg = (AX + 60, AY + 90, AX + 420, AY + AH - 40)
    d.rectangle([pg[0] + 6, pg[1] + 6, pg[2] + 6, pg[3] + 6], fill=(195, 200, 210)); d.rectangle(pg, fill=(255, 255, 255), outline=(170, 175, 185))
    for k, ln in enumerate(V.TEXTE): d.text((pg[0] + 30, pg[1] + 30 + k * 34), ln, font=F(22), fill=(30, 30, 30))
    # boutons à droite
    for i in range(6):
        r = abtn(i)
        if i == 0:
            d.rounded_rectangle(r, 8, fill=(0, 84, 160) if hover else BLEU)
            x, y = r[0] + 18, r[1] + 14                           # disquette
            d.rounded_rectangle([x, y, x + 32, y + 32], 4, fill=(255, 255, 255))
            d.rectangle([x + 7, y + 3, x + 25, y + 12], fill=BLEU); d.rectangle([x + 6, y + 18, x + 26, y + 30], fill=(200, 215, 235))
            d.text((r[0] + 66, r[1] + 15), "Enregistrer", font=F(23, "b"), fill=(255, 255, 255))
        else:
            d.rounded_rectangle(r, 8, fill=(255, 255, 255), outline=(190, 195, 205), width=2)
            d.rounded_rectangle([r[0] + 18, r[1] + 16, r[0] + 46, r[1] + 44], 6, fill=(205, 210, 220))
            d.rounded_rectangle([r[0] + 66, r[1] + 24, r[0] + 150 + (i * 29) % 70, r[1] + 36], 5, fill=GRIS)
    return im

def site_pdf24(online=False):
    """Navigateur dessiné : adresse du site officiel (sans logo)."""
    im = R.bg() if hasattr(R, "bg") else Image.new("RGB", (W, H), (230, 234, 240)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 140, 90, W - 140, H - 120
    d.rounded_rectangle([x0 + 8, y0 + 10, x1 + 8, y1 + 10], 14, fill=(10, 30, 70))
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=(255, 255, 255), outline=(150, 155, 170), width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 70], 14, fill=(232, 235, 241)); d.rectangle([x0, y0 + 56, x1, y0 + 70], fill=(232, 235, 241))
    bar = (x0 + 30, y0 + 16, x1 - 30, y0 + 56)
    d.rounded_rectangle(bar, 20, fill=(255, 255, 255), outline=(190, 195, 205))
    adr = "tools.pdf24.org" if online else "pdf24.org"
    d.text((bar[0] + 24, bar[1] + 7), adr, font=F(23, "s"), fill=(20, 20, 20))
    titre = "PDF24 Tools : en ligne, sans installer" if online else "PDF24 Creator : gratuit"
    tw = d.textlength(titre, font=F(36, "b")); d.text((W / 2 - tw / 2, y0 + 120), titre, font=F(36, "b"), fill=INK)
    if online:
        for k in range(3):
            r = (W / 2 - 330 + k * 230, y0 + 200, W / 2 - 130 + k * 230, y0 + 340)
            d.rounded_rectangle(r, 14, fill=(248, 234, 245), outline=(147, 17, 126), width=2); pdf_icon(d, r[0] + 70, r[1] + 22, 0.9)
    else:
        printer_icon(d, W / 2 - 64, y0 + 210, 4.0, (150, 30, 40))
    return im, bar

def frame(sid, t, D, cap):
    p = t / D
    if sid == "titre":
        im = R.card("Créer un PDF", ["avec PDF24", "Aide-mémoire n° 27 · Formation débutant"], "Espace 19 Numérique")
        d = ImageDraw.Draw(im); pdf_icon(d, W / 2 - 48, 330, 1.4); return im
    if sid == "intro": return B.frame("intro", t, D, cap)
    if sid == "logiciel":
        im, bar = site_pdf24(); d = ImageDraw.Draw(im); R.highlight(d, bar, t)
        if p > 0.55:
            d.rounded_rectangle([W / 2 - 330, H - 260, W / 2 + 330, H - 170], 18, fill=(43, 179, 163))
            ln = "Une seule fois, puis c'est prêt !"; tw = d.textlength(ln, font=F(32, "b")); d.text((W / 2 - tw / 2, H - 240), ln, font=F(32, "b"), fill=(255, 255, 255))
        R.caption(d, cap); return im
    if sid in ("ouvrir", "fichier"): return B.frame(sid, t, D, cap)
    if sid == "imprimante":
        if p < 0.45: return act(lambda: print_dialog(), lambda: print_dialog("ouvert"), LIST, (W / 2 + 250, H / 2 + 120), t, 0.45 * D, cap, place=(900, 420))
        return act(lambda: print_dialog("hover"), lambda: print_dialog("pdf"), OPT_PDF, R.center(LIST), t - 0.45 * D, 0.55 * D, cap, place=(900, 420))
    if sid == "imprimer":
        if p < 0.5: return act(lambda: print_dialog("pdf"), lambda: print_dialog("pdf"), BTN_IMP, R.center(OPT_PDF), t, 0.5 * D, cap, place=(900, 330))
        im = assistant(); d = ImageDraw.Draw(im)
        if p > 0.6:
            d.rounded_rectangle([W / 2 - 300, 300, W / 2 + 300, 420], 18, fill=(255, 122, 89))
            for k, ln in enumerate(["Pas de panique :", "rien ne sort de l'imprimante."]):
                tw = d.textlength(ln, font=F(32, "b")); d.text((W / 2 - tw / 2, 315 + k * 46), ln, font=F(32, "b"), fill=(255, 255, 255))
        R.caption(d, cap); return im
    if sid == "assistant":
        return act(lambda: assistant(True), lambda: save_dialog(), BTN_SAVE, (W / 2 - 100, H / 2 + 100), t, D, cap, place=(330, 330))
    if sid in ("dossier", "nom", "retrouver", "raccourci", "pause1", "attente"): return B.frame(sid, t, D, cap)
    if sid == "enligne":
        im, bar = site_pdf24(True); d = ImageDraw.Draw(im); R.highlight(d, bar, t); R.caption(d, cap); return im
    if sid == "exercice":
        return R.card("Exercice", ["Ouvrez votre liste de courses.", "Avec PDF24, créez un PDF", "dans « Documents »."], "Mettez la vidéo en pause, puis faites l'exercice.")
    if sid == "solution":
        seg = [(lambda: notepad(), lambda: notepad(True), V.MENU_FICHIER, (W / 2, H / 2), 0.0, 0.12),
               (lambda: notepad("hover"), lambda: print_dialog(), ITEM_IMP, R.center(V.MENU_FICHIER), 0.12, 0.24),
               (lambda: print_dialog(), lambda: print_dialog("ouvert"), LIST, R.center(ITEM_IMP), 0.24, 0.35),
               (lambda: print_dialog("hover"), lambda: print_dialog("pdf"), OPT_PDF, R.center(LIST), 0.35, 0.46),
               (lambda: print_dialog("pdf"), lambda: assistant(), BTN_IMP, R.center(OPT_PDF), 0.46, 0.57),
               (lambda: assistant(True), lambda: save_dialog(), BTN_SAVE, R.center(BTN_IMP), 0.57, 0.7),
               (lambda: save_dialog(), lambda: save_dialog(True, NOM_PDF), D_DOC, R.center(BTN_SAVE), 0.7, 0.84),
               (lambda: save_dialog(True, NOM_PDF), lambda: notepad(), BTN_ENR, R.center(D_DOC), 0.84, 1.01)]
        for sb, sa, r, s, x0, x1 in seg:
            if x0 * D <= t < x1 * D: return act(sb, sa, r, s, t - x0 * D, (x1 - x0) * D, cap, loupe=False)
    if sid == "resume":
        return R.card("À retenir", ["1. « Fichier », puis « Imprimer »", "2. Choisissez « PDF24 », « Imprimer »", "3. Assistant PDF24 : « Enregistrer »", "4. « Documents », un nom, « Enregistrer »"], "Bravo ! À bientôt à Espace 19 Numérique !")
    raise KeyError(sid)

def main(script, durs, out):
    sc = json.load(open(script)); du = json.load(open(durs))
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    total = 0
    for s in sc["scenes"]:
        D = du[s["id"]]; n = int(round(D * FPS)); total += n
        for i in range(n):
            im = frame(s["id"], i / FPS, D, s["caption"])
            R.subtitle(im, R.sub_at(s["narration"], i / FPS, D, s.get("_start", 0.4)))
            pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait()
    print("frames", total, "duree", total / FPS)

estimate = B.estimate
# Les autres noms de la version 1 (DROP, opt, D_DOC…) restent accessibles ici (utile pour crops_27_pdf24.py).
globals().update({k: v for k, v in vars(B).items() if not k.startswith('_') and k not in globals()})

if __name__ == "__main__":
    if sys.argv[1] == "--estimate":
        json.dump(estimate(sys.argv[2]), open(sys.argv[3], "w"), indent=1); print(open(sys.argv[3]).read())
    else:
        main(*sys.argv[1:4])
