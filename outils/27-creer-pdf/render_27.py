"""Vidéo « 27 - Créer un PDF » (écrans dessinés, sans voix, sous-titrée).
Usage : python3 render_27.py script.json durations.json out.mp4
        python3 render_27.py --estimate script.json durations.json
Réutilise ../10-fichier-texte/render_10.py (Bloc-notes, fenêtre d'enregistrement, touches, action « cliquer »),
../render_01.py, ../01-ordinateur/render_01_ordinateur.py et ../04-arborescence/render_04.py.
Libellés écrits tels quels (voir sources_27.md) : « Fichier », « Imprimer », « Microsoft Print to PDF »,
bouton « Imprimer », « Documents », « Nom de fichier », bouton « Enregistrer », « Ctrl + P ».
Non écrits (non confirmés en français) : titres des fenêtres d'impression et d'enregistrement, nom des réglages
de la fenêtre d'impression, nom de l'imprimante habituelle, bouton d'annulation : dessinés en barres grises.
"""
import json, math, os, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__))
for p in ("..", "../01-ordinateur", "../04-arborescence", "../10-fichier-texte"): sys.path.insert(0, os.path.join(ICI, p))
import render_01 as R
import render_01_ordinateur as O
import render_04 as Q
import render_10 as V
from PIL import Image, ImageDraw

W, H, FPS, YEL, F = R.W, R.H, R.FPS, R.YEL, R.F
INK = (40, 40, 50); GRIS = V.GRIS; ROUGE = (200, 30, 40)
NOM_TXT = "Courses.txt"; NOM_PDF = "Ma liste"; PDF_PR = "Microsoft Print to PDF"

# ---------- Bloc-notes avec le menu « Fichier » ----------
def drop_item(i): return (V.DROP[0] + 6, V.DROP[1] + 6 + i * 40, V.DROP[2] - 6, V.DROP[1] + 6 + i * 40 + 36)
DROP = (V.DROP[0], V.DROP[1], V.DROP[2], V.DROP[1] + 8 * 40 + 12)
ITEM_IMP = drop_item(6)

def notepad(menu=False):
    im = V.notepad(3, name=NOM_TXT); d = ImageDraw.Draw(im)
    if menu:
        d.rounded_rectangle(V.MENU_FICHIER, 6, fill=(220, 232, 248))
        d.text((V.MENU_FICHIER[0] + 10, V.MENU_FICHIER[1] + 6), "Fichier", font=F(19, "s"), fill=(20, 20, 20))
        d.rounded_rectangle(DROP, 8, fill=(252, 252, 254), outline=(180, 185, 195), width=2)
        for i in range(8):
            r = drop_item(i)
            if i == 6:
                if menu == "hover": d.rounded_rectangle(r, 5, fill=(225, 235, 250))
                d.text((r[0] + 14, r[1] + 7), "Imprimer", font=F(19, "s"), fill=(20, 20, 20))
            else: d.rounded_rectangle([r[0] + 14, r[1] + 12, r[0] + 130 + (i * 37) % 60, r[1] + 24], 5, fill=GRIS)
    return im

# ---------- fenêtre d'impression ----------
PX, PY, PW, PH = 230, 92, 820, 520
LIST = (PX + 24, PY + 70, PX + 400, PY + 120)          # liste des imprimantes
def opt(i): return (LIST[0] + 4, LIST[3] + 6 + i * 48, LIST[2] - 4, LIST[3] + 6 + i * 48 + 44)
OPT_PDF = opt(1)
BTN_IMP = (PX + 24, PY + PH - 66, PX + 200, PY + PH - 20)

def printer_icon(d, x, y, s=1.0, col=(90, 100, 120)):
    d.rounded_rectangle([x + 6 * s, y, x + 26 * s, y + 8 * s], 2, fill=(255, 255, 255), outline=col, width=2)
    d.rounded_rectangle([x, y + 8 * s, x + 32 * s, y + 22 * s], 3, fill=col)
    d.rectangle([x + 6 * s, y + 18 * s, x + 26 * s, y + 28 * s], fill=(255, 255, 255), outline=col, width=2)

def pdf_icon(d, x, y, s=1.0):
    w, h = 64 * s, 82 * s
    d.polygon([(x, y), (x + w - 18 * s, y), (x + w, y + 18 * s), (x + w, y + h), (x, y + h)], fill=(255, 255, 255), outline=(120, 130, 150))
    d.polygon([(x + w - 18 * s, y), (x + w - 18 * s, y + 18 * s), (x + w, y + 18 * s)], fill=(215, 222, 235), outline=(120, 130, 150))
    d.rounded_rectangle([x - 6 * s, y + 40 * s, x + w - 8 * s, y + 66 * s], 4, fill=ROUGE)
    d.text((x + 4 * s, y + 41 * s), "PDF", font=F(max(10, int(20 * s)), "b"), fill=(255, 255, 255))

def print_dialog(state="ferme"):
    """state : 'ferme' (imprimante habituelle), 'ouvert', 'hover' (sur PDF), 'pdf' (choisie)."""
    im = notepad(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([PX + 8, PY + 10, PX + PW + 8, PY + PH + 10], 12, fill=(10, 30, 70))
    d.rounded_rectangle([PX, PY, PX + PW, PY + PH], 12, fill=(250, 250, 252), outline=(140, 150, 170), width=2)
    d.rounded_rectangle([PX + 24, PY + 22, PX + 200, PY + 40], 6, fill=GRIS)           # titre non écrit
    # aperçu à droite
    ax, ay = PX + 450, PY + 40
    d.rectangle([ax, ay, PX + PW - 30, PY + PH - 30], fill=(232, 235, 241))
    pg = (ax + 70, ay + 20, ax + 270, ay + 280)
    d.rectangle([pg[0] + 5, pg[1] + 6, pg[2] + 5, pg[3] + 6], fill=(190, 195, 205)); d.rectangle(pg, fill=(255, 255, 255), outline=(170, 175, 185))
    for k, ln in enumerate(V.TEXTE): d.text((pg[0] + 20, pg[1] + 24 + k * 26), ln, font=F(16), fill=(30, 30, 30))
    # réglages (non écrits)
    for i in range(4):
        y = LIST[3] + 40 + i * 62
        d.rounded_rectangle([LIST[0], y, LIST[0] + 120, y + 12], 5, fill=GRIS)
        d.rounded_rectangle([LIST[0], y + 22, LIST[2], y + 54], 6, fill=(255, 255, 255), outline=(200, 204, 212))
        d.rounded_rectangle([LIST[0] + 12, y + 33, LIST[0] + 150, y + 43], 5, fill=(228, 231, 237))
    # liste des imprimantes
    pdf = state == "pdf"
    d.rounded_rectangle(LIST, 6, fill=(255, 255, 255), outline=(0, 103, 192) if state in ("ouvert", "hover") else (150, 155, 165), width=2)
    if pdf:
        pdf_icon(d, LIST[0] + 12, LIST[1] + 8, 0.4); d.text((LIST[0] + 50, LIST[1] + 12), PDF_PR, font=F(20, "s"), fill=(20, 20, 20))
    else:
        printer_icon(d, LIST[0] + 12, LIST[1] + 11); d.rounded_rectangle([LIST[0] + 56, LIST[1] + 19, LIST[0] + 250, LIST[1] + 31], 5, fill=GRIS)
    cx, cy = LIST[2] - 26, (LIST[1] + LIST[3]) / 2
    d.line([cx - 8, cy - 4, cx, cy + 4, cx + 8, cy - 4], fill=(40, 40, 40), width=3)
    # boutons
    d.rounded_rectangle(BTN_IMP, 6, fill=(0, 103, 192))
    tw = d.textlength("Imprimer", font=F(20, "s")); d.text(((BTN_IMP[0] + BTN_IMP[2]) / 2 - tw / 2, BTN_IMP[1] + 11), "Imprimer", font=F(20, "s"), fill=(255, 255, 255))
    d.rounded_rectangle([BTN_IMP[2] + 14, BTN_IMP[1], BTN_IMP[2] + 190, BTN_IMP[3]], 6, fill=(255, 255, 255), outline=(170, 175, 185), width=2)
    d.rounded_rectangle([BTN_IMP[2] + 54, BTN_IMP[1] + 17, BTN_IMP[2] + 150, BTN_IMP[1] + 29], 5, fill=GRIS)
    if state in ("ouvert", "hover"):
        d.rounded_rectangle([LIST[0], LIST[3] + 2, LIST[2], opt(2)[3] + 6], 8, fill=(255, 255, 255), outline=(170, 175, 185), width=2)
        for i in range(3):
            r = opt(i)
            if i == 1:
                if state == "hover": d.rounded_rectangle(r, 5, fill=(225, 235, 250))
                pdf_icon(d, r[0] + 10, r[1] + 6, 0.4); d.text((r[0] + 46, r[1] + 10), PDF_PR, font=F(20, "s"), fill=(20, 20, 20))
            else:
                printer_icon(d, r[0] + 10, r[1] + 9); d.rounded_rectangle([r[0] + 52, r[1] + 17, r[0] + 200 + i * 30, r[1] + 29], 5, fill=GRIS)
    return im

# ---------- fenêtre d'enregistrement et Explorateur ----------
save_dialog = V.save_dialog
NAME_FIELD, BTN_ENR, D_DOC = V.NAME_FIELD, V.BTN_ENR, V.D_DOC

PDF_POS = 3
def explorer_docs(sel=False):
    im = R.screen({"window": True, "view": "Documents", "folders": ["Lettres", "Factures"]}); d = ImageDraw.Draw(im)
    for pos, nom, ic in ((2, "Courses", Q.file_icon), (PDF_POS, NOM_PDF, pdf_icon)):
        r = R.rect_of(f"folder:{pos}"); ic(d, r[0] + 33, r[1] + 4)
        tw = d.textlength(nom, font=F(17)); d.text(((r[0] + r[2]) / 2 - tw / 2, r[1] + 95), nom, font=F(17), fill=(20, 20, 20))
    if sel: d.rounded_rectangle(R.rect_of(f"folder:{PDF_POS}"), 8, outline=(0, 103, 192), width=3)
    return im
PDF_R = R.rect_of(f"folder:{PDF_POS}")
ACCUEIL = lambda: R.screen({"window": True, "view": "Accueil", "folders": []})

act = V.act

def frame(sid, t, D, cap):
    p = t / D
    if sid == "titre":
        im = R.card("Créer un PDF", ["", "Aide-mémoire n° 27 · Formation débutant"], "Espace 19 Numérique")
        d = ImageDraw.Draw(im); pdf_icon(d, W / 2 - 48, 300, 1.5); return im
    if sid == "intro":
        im = O.room(); d = ImageDraw.Draw(im)
        d.rectangle([180, 190, 430, 520], fill=(255, 255, 255), outline=(150, 150, 160), width=3)
        for k in range(3): d.text((205, 230 + k * 50), V.TEXTE[k], font=F(28), fill=INK)
        O.label(d, "mon document", (305, 130))
        if p > 0.15:
            q = R.ease((p - 0.15) / 0.2); x = 180 + 400 * q
            d.rectangle([x, 190, x + 250, 520], fill=(255, 255, 255), outline=(150, 150, 160), width=3)
            for k in range(3): d.text((x + 25, 230 + k * 50), V.TEXTE[k], font=F(28), fill=INK)
            if q >= 1:
                d.rounded_rectangle([x + 150, 450, x + 240, 500], 6, fill=ROUGE); d.text((x + 165, 457), "PDF", font=F(30, "b"), fill=(255, 255, 255))
                O.label(d, "une photocopie", (x + 125, 130))
        if p > 0.45: O.label(d, "ordinateur", (1080, 220))
        if p > 0.55: O.label(d, "téléphone", (1080, 320))
        if p > 0.7: O.label(d, "mail", (1080, 420))
        R.caption(d, cap); return im
    if sid == "ouvrir":
        im = notepad(); clean = im.copy(); d = ImageDraw.Draw(im); R.highlight(d, V.TXT_ZONE[:2] + (V.TXT_ZONE[0] + 300, V.TXT_ZONE[1] + 140), t)
        R.caption(d, cap); return im
    if sid == "fichier":
        if p < 0.5: return act(lambda: notepad(), lambda: notepad(True), V.MENU_FICHIER, (W / 2, H / 2 + 100), t, 0.5 * D, cap, place=(850, 330))
        return act(lambda: notepad("hover"), lambda: print_dialog(), ITEM_IMP, R.center(V.MENU_FICHIER), t - 0.5 * D, 0.5 * D, cap, loupe=False)
    if sid == "imprimante":
        if p < 0.45: return act(lambda: print_dialog(), lambda: print_dialog("ouvert"), LIST, (W / 2 + 250, H / 2 + 120), t, 0.45 * D, cap, place=(900, 420))
        return act(lambda: print_dialog("hover"), lambda: print_dialog("pdf"), OPT_PDF, R.center(LIST), t - 0.45 * D, 0.55 * D, cap, place=(900, 420))
    if sid == "imprimer":
        if p < 0.5: return act(lambda: print_dialog("pdf"), lambda: print_dialog("pdf"), BTN_IMP, R.center(OPT_PDF), t, 0.5 * D, cap, place=(900, 330))
        im = save_dialog(); d = ImageDraw.Draw(im)
        if p > 0.6:
            d.rounded_rectangle([W / 2 - 300, 300, W / 2 + 300, 420], 18, fill=(255, 122, 89))
            for k, ln in enumerate(["Pas de panique :", "rien ne sort de l'imprimante."]):
                tw = d.textlength(ln, font=F(32, "b")); d.text((W / 2 - tw / 2, 315 + k * 46), ln, font=F(32, "b"), fill=(255, 255, 255))
        R.caption(d, cap); return im
    if sid == "dossier":
        return act(lambda: save_dialog(), lambda: save_dialog(True), D_DOC, (W / 2 + 200, H / 2), t, D, cap, place=(850, 300))
    if sid == "nom":
        if p < 0.5:
            n = int(len(NOM_PDF) * R.ease((p - 0.1) / 0.3)); im = save_dialog(True, NOM_PDF[:max(0, n)]); clean = im.copy(); d = ImageDraw.Draw(im)
            R.highlight(d, NAME_FIELD, t)
            if p > 0.1: R.loupe(im, (NAME_FIELD[0] - 200, NAME_FIELD[1], NAME_FIELD[0] + 200, NAME_FIELD[3]), place=(800, 260), clean=clean); d = ImageDraw.Draw(im)
            R.caption(d, cap); return im
        return act(lambda: save_dialog(True, NOM_PDF), lambda: notepad(), BTN_ENR, R.center(NAME_FIELD), t - 0.5 * D, 0.5 * D, cap, place=(700, 260))
    if sid == "retrouver":
        seg = [(lambda: V.desktop(), ACCUEIL, R.rect_of("explorer"), (W / 2 + 200, H / 2), 0.0, 0.3),
               (ACCUEIL, lambda: explorer_docs(), R.rect_of("nav:Documents"), R.center(R.rect_of("explorer")), 0.3, 0.6)]
        for sb, sa, r, s, x0, x1 in seg:
            if x0 * D <= t < x1 * D: return act(sb, sa, r, s, t - x0 * D, (x1 - x0) * D, cap, loupe=False)
        im = explorer_docs(True); clean = im.copy(); d = ImageDraw.Draw(im); R.highlight(d, PDF_R, t)
        R.loupe(im, PDF_R, place=(400, 450), clean=clean); d = ImageDraw.Draw(im); R.caption(d, cap); return im
    if sid == "raccourci":
        im = notepad()
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 120)); im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(im)
        V.key_combo(d, t, "Ctrl", "P"); R.caption(d, cap); return im
    if sid == "pause1":
        return R.card("Pause", ["Mettez la vidéo en pause", "et essayez sur votre ordinateur."], "Relancez la vidéo quand vous êtes prêt.", "pause")
    if sid == "exercice":
        return R.card("Exercice", ["Ouvrez votre liste de courses.", "Créez un PDF", "dans « Documents »."], "Mettez la vidéo en pause, puis faites l'exercice.")
    if sid == "attente":
        left = max(0, math.ceil(D - t))
        return R.card("À vous !", ["Créez votre PDF."], f"La solution arrive dans {left} s", "pause")
    if sid == "solution":
        seg = [(lambda: notepad(), lambda: notepad(True), V.MENU_FICHIER, (W / 2, H / 2), 0.0, 0.14),
               (lambda: notepad("hover"), lambda: print_dialog(), ITEM_IMP, R.center(V.MENU_FICHIER), 0.14, 0.28),
               (lambda: print_dialog(), lambda: print_dialog("ouvert"), LIST, R.center(ITEM_IMP), 0.28, 0.4),
               (lambda: print_dialog("hover"), lambda: print_dialog("pdf"), OPT_PDF, R.center(LIST), 0.4, 0.52),
               (lambda: print_dialog("pdf"), lambda: save_dialog(), BTN_IMP, R.center(OPT_PDF), 0.52, 0.64),
               (lambda: save_dialog(), lambda: save_dialog(True, NOM_PDF), D_DOC, R.center(BTN_IMP), 0.64, 0.8),
               (lambda: save_dialog(True, NOM_PDF), lambda: notepad(), BTN_ENR, R.center(D_DOC), 0.8, 1.01)]
        for sb, sa, r, s, x0, x1 in seg:
            if x0 * D <= t < x1 * D: return act(sb, sa, r, s, t - x0 * D, (x1 - x0) * D, cap, loupe=False)
    if sid == "resume":
        return R.card("À retenir", ["1. « Fichier », puis « Imprimer »", "2. « Microsoft Print to PDF »", "3. « Imprimer »", "4. « Documents », un nom, « Enregistrer »"], "Bravo ! À bientôt à Espace 19 Numérique !")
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

def estimate(script):
    sc = json.load(open(script)); MARGE = sc.get("marges", {})
    out = {}
    for s in sc["scenes"]:
        if s["id"] == "attente": out[s["id"]] = 10.0
        elif not s["narration"]: out[s["id"]] = 3.0
        else: out[s["id"]] = round(len(s["narration"]) / 15 + 1.0 + MARGE.get(s["id"], 0.4), 1)
    return out

if __name__ == "__main__":
    if sys.argv[1] == "--estimate":
        json.dump(estimate(sys.argv[2]), open(sys.argv[3], "w"), indent=1); print(open(sys.argv[3]).read())
    else:
        main(*sys.argv[1:4])
