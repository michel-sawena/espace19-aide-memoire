"""Vidéo « 28 - Lire un QR code avec son smartphone » (écrans dessinés, sans voix, sous-titrée).
Usage : python3 render_28.py script.json durations.json out.mp4
        python3 render_28.py --estimate script.json durations.json
Réutilise ../render_01.py (fond, cadre jaune, flèche, loupe, titres, sous-titres, cartes).
Écrans dessinés, neutres, sans logo de marque. Les QR codes dessinés contiennent seulement le texte
« EXEMPLE - Espace 19 Numérique » (aucun lien). Les adresses montrées sont INVENTÉES. Sources : sources_28.md.
"""
import json, math, os, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, ".."))
import render_01 as R
from PIL import Image, ImageDraw
import qrcode

W, H, FPS, YEL, F = R.W, R.H, R.FPS, R.YEL, R.F
INK = (40, 40, 50); VIOLET = (147, 17, 126); CORAIL = (255, 122, 89); VERT = (43, 179, 163); BLEU = (0, 80, 200)

_q = qrcode.QRCode(border=2, box_size=10); _q.add_data("EXEMPLE - Espace 19 Numérique"); _q.make()
QR = _q.make_image(fill_color="black", back_color="white").convert("RGB")
def qr_img(size): return QR.resize((size, size), Image.NEAREST)

def tampon(d, x, y, s=1.0):
    f = F(int(20 * s), "b"); tw = d.textlength("EXEMPLE INVENTÉ", font=f)
    d.rounded_rectangle([x, y, x + tw + 22 * s, y + 34 * s], 8, fill=CORAIL)
    d.text((x + 11 * s, y + 5 * s), "EXEMPLE INVENTÉ", font=f, fill=(255, 255, 255))

def label(d, txt, x, y, col=YEL, size=34):
    d.text((x, y), txt, font=F(size, "b"), fill=col, stroke_width=4, stroke_fill=(0, 0, 0))

# ---------- affiche avec QR code (le « monde réel ») ----------
def affiche(im, x, y, s=1.0):
    d = ImageDraw.Draw(im)
    w, h = int(300 * s), int(400 * s)
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(255, 250, 238), outline=(200, 190, 170), width=3)
    d.text((x + 24 * s, y + 20 * s), "Menu du jour", font=F(int(30 * s), "b"), fill=VIOLET)
    d.text((x + 24 * s, y + 62 * s), "Flashez pour voir la carte", font=F(int(17 * s)), fill=INK)
    q = int(190 * s); im.paste(qr_img(q), (int(x + (w - q) / 2), int(y + 110 * s)))
    return (x + (w - q) / 2, y + 110 * s, x + (w + q) / 2, y + 110 * s + q)

# ---------- téléphone ----------
PX, PY, PW, PH = 700, 92, 330, 462
VX0, VY0, VX1, VY1 = PX + 12, PY + 12, PX + PW - 12, PY + PH - 12   # vitre

def phone_frame(im):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([PX, PY, PX + PW, PY + PH], 44, fill=(20, 20, 26))
    return d

def ecran_accueil(im):
    d = phone_frame(im)
    d.rounded_rectangle([VX0, VY0, VX1, VY1], 34, fill=(70, 110, 170))
    d.rounded_rectangle([PX + PW / 2 - 45, PY + 18, PX + PW / 2 + 45, PY + 34], 8, fill=(20, 20, 26))
    d.text((VX0 + 30, VY0 + 34), "9:41", font=F(20, "s"), fill=(255, 255, 255))
    icons = [("Messages", (80, 200, 120)), ("Agenda", (240, 240, 240)), ("Photos", (250, 190, 70)), ("Réglages", (150, 150, 160)),
             ("Horloge", (40, 40, 50)), ("Météo", (90, 170, 240)), ("Notes", (255, 220, 90)), ("Plans", (120, 200, 150))]
    for i, (n, c) in enumerate(icons):
        cx = VX0 + 30 + (i % 4) * 72; cy = VY0 + 70 + (i // 4) * 90
        d.rounded_rectangle([cx, cy, cx + 54, cy + 54], 14, fill=c)
        tw = d.textlength(n, font=F(12)); d.text((cx + 27 - tw / 2, cy + 58), n, font=F(12), fill=(255, 255, 255))
    # dock avec l'appareil photo
    d.rounded_rectangle([VX0 + 14, VY1 - 100, VX1 - 14, VY1 - 18], 26, fill=(255, 255, 255, 80))
    cam = cam_rect()
    for k in range(4):
        cx = VX0 + 30 + k * 72
        if k == 3:
            d.rounded_rectangle(cam, 14, fill=(60, 60, 70)); icone_photo(d, cam)
        else:
            d.rounded_rectangle([cx, VY1 - 86, cx + 54, VY1 - 32], 14, fill=[(80, 200, 120), (90, 140, 240), (240, 90, 80)][k])
    return d

def cam_rect():
    cx = VX0 + 30 + 3 * 72
    return (cx, VY1 - 86, cx + 54, VY1 - 32)

def icone_photo(d, r, col=(255, 255, 255)):
    x0, y0, x1, y1 = r; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle([x0 + 9, y0 + 16, x1 - 9, y1 - 12], 6, outline=col, width=3)
    d.rectangle([cx - 8, y0 + 11, cx + 8, y0 + 17], fill=col)
    d.ellipse([cx - 9, cy - 6, cx + 9, cy + 12], outline=col, width=3)

def viseur(im, zoom=1.0, lien=None, lien_mauvais=False):
    """Appareil photo ouvert : on voit l'affiche à travers l'écran ; lien = texte du lien affiché."""
    d = phone_frame(im)
    d.rounded_rectangle([VX0, VY0, VX1, VY1], 34, fill=(30, 30, 34))
    # image de la caméra
    vw, vh = VX1 - VX0 - 20, VY1 - VY0 - 150
    cam = Image.new("RGB", (int(vw), int(vh)), (120, 105, 90))
    s = 0.55 + 0.35 * zoom
    affiche(cam, int(vw / 2 - 150 * s), int(vh / 2 - 200 * s), s)
    im.paste(cam, (int(VX0 + 10), int(VY0 + 60)))
    d = ImageDraw.Draw(im)
    # coins du viseur
    qx0, qy0 = VX0 + 10 + vw / 2 - 95 * s - 10, VY0 + 60 + vh / 2 - 200 * s + 110 * s - 10
    qx1, qy1 = qx0 + 190 * s + 20, qy0 + 190 * s + 20
    if zoom >= 1:
        for (x, y, dx, dy) in ((qx0, qy0, 1, 1), (qx1, qy0, -1, 1), (qx0, qy1, 1, -1), (qx1, qy1, -1, -1)):
            d.line([x, y, x + 26 * dx, y], fill=(255, 255, 255), width=5); d.line([x, y, x, y + 26 * dy], fill=(255, 255, 255), width=5)
    # bouton photo
    d.ellipse([PX + PW / 2 - 34, VY1 - 96, PX + PW / 2 + 34, VY1 - 28], fill=(255, 255, 255), outline=(150, 150, 150), width=4)
    d.text((PX + PW / 2 - 28, VY0 + 24), "PHOTO", font=F(16, "b"), fill=(255, 210, 0))
    r = None
    if lien:
        r = lien_rect()
        d.rounded_rectangle(r, 18, fill=(255, 255, 255))
        d.text((r[0] + 16, r[1] + 10), "Ouvrir le site :", font=F(15), fill=INK)
        d.text((r[0] + 16, r[1] + 32), lien, font=F(18, "b"), fill=CORAIL if lien_mauvais else BLEU)
    return d, (qx0, qy0, qx1, qy1)

def lien_rect():
    return (VX0 + 14, VY0 + 250, VX1 - 14, VY0 + 314)

def zoombox(im, r, x, y, k=2.0, clean=None):
    """Agrandissement rectangulaire de la zone r, posé en (x, y), cadre jaune + « zoom »."""
    pad = 8; src = (clean or im).crop((int(r[0] - pad), int(r[1] - pad), int(r[2] + pad), int(r[3] + pad)))
    src = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS); im.paste(src, (int(x), int(y)))
    d = ImageDraw.Draw(im)
    d.rectangle([x - 4, y - 4, x + src.width + 4, y + src.height + 4], outline=(0, 0, 0), width=3)
    d.rectangle([x - 8, y - 8, x + src.width + 8, y + src.height + 8], outline=YEL, width=6)
    d.text((x, y + src.height + 12), "zoom", font=F(20, "b"), fill=YEL, stroke_width=3, stroke_fill=(0, 0, 0))
    return d

def site(im):
    d = phone_frame(im)
    d.rounded_rectangle([VX0, VY0, VX1, VY1], 34, fill=(255, 255, 255))
    d.rounded_rectangle([VX0 + 14, VY0 + 46, VX1 - 14, VY0 + 84], 12, fill=(235, 235, 240))
    d.text((VX0 + 28, VY0 + 54), "ville-exemple.fr/menu", font=F(17, "s"), fill=INK)
    d.text((VX0 + 24, VY0 + 110), "Menu du jour", font=F(30, "b"), fill=VIOLET)
    for i, t in enumerate(["Soupe de légumes", "Poulet rôti, haricots", "Tarte aux pommes"]):
        d.text((VX0 + 24, VY0 + 170 + i * 48), "• " + t, font=F(20), fill=INK)
    tampon(d, VX0 + 24, VY0 + 330)
    return d

# ---------- Google Lens (dessin neutre) ----------
def lens(im):
    d = phone_frame(im)
    d.rounded_rectangle([VX0, VY0, VX1, VY1], 34, fill=(245, 246, 250))
    bar = barre_rect()
    d.rounded_rectangle(bar, 26, fill=(255, 255, 255), outline=(200, 200, 210), width=2)
    d.text((bar[0] + 20, bar[1] + 14), "Rechercher…", font=F(18), fill=(110, 110, 120))
    icone_photo(d, lens_rect(), col=(60, 60, 70))
    d.text((VX0 + 24, VY0 + 60), "Écran d'accueil", font=F(16), fill=(90, 90, 100))
    return d

def barre_rect(): return (VX0 + 14, VY0 + 120, VX1 - 14, VY0 + 172)
def lens_rect(): b = barre_rect(); return (b[2] - 62, b[1] + 2, b[2] - 8, b[3] - 2)

# ---------- parcmètre piégé ----------
def parcmetre(im, faux=True):
    d = ImageDraw.Draw(im)
    x, y = 180, 120
    d.rectangle([x + 110, y + 380, x + 150, H - 60], fill=(90, 90, 100))
    d.rounded_rectangle([x, y, x + 260, y + 400], 20, fill=(70, 80, 95), outline=(30, 30, 40), width=4)
    d.text((x + 50, y + 20), "PARKING", font=F(30, "b"), fill=(255, 255, 255))
    d.rounded_rectangle([x + 30, y + 70, x + 230, y + 140], 8, fill=(170, 210, 170))
    d.text((x + 50, y + 90), "Payez ici", font=F(24, "s"), fill=INK)
    q = 150; qx, qy = x + 55, y + 170
    im.paste(qr_img(q), (qx, qy))
    if faux:   # autocollant collé par-dessus, un peu de travers
        st = Image.new("RGBA", (q + 24, q + 24), (255, 255, 255, 255))
        st.paste(qr_img(q - 6).rotate(180), (15, 15))
        st = st.rotate(6, expand=True, fillcolor=(0, 0, 0, 0))
        im.paste(st, (qx - 20, qy - 16), st)
        d = ImageDraw.Draw(im)
    return d, (qx - 22, qy - 20, qx + q + 26, qy + q + 26)

# ---------- deux liens (exercice) ----------
L1, L2 = "ville-exemple.fr/parking", "p4rking-paiement.xyz"
def deux_liens(im, solution=0.0):
    d = ImageDraw.Draw(im)
    boxes = []
    for i, (t, sous) in enumerate([(L1, "Stationnement – tarifs"), (L2, "PAYEZ VITE 2 € sinon amende !")]):
        x0, y0 = 170, 170 + i * 190; x1, y1 = W - 170, y0 + 150
        d.rounded_rectangle([x0, y0, x1, y1], 22, fill=(255, 255, 255))
        d.ellipse([x0 + 24, y0 + 40, x0 + 94, y0 + 110], fill=YEL); d.text((x0 + 47, y0 + 46), str(i + 1), font=F(44, "b"), fill=INK)
        d.text((x0 + 124, y0 + 26), "Ouvrir le site :", font=F(24), fill=INK)
        d.text((x0 + 124, y0 + 58), t, font=F(36, "b"), fill=BLEU)
        d.text((x0 + 124, y0 + 108), sous, font=F(22), fill=(80, 80, 90))
        boxes.append((x0, y0, x1, y1))
    tampon(d, W - 360, 120)
    return d, boxes

def frame(sid, t, D, cap):
    p = t / D
    if sid == "titre":
        im = R.card("Lire un QR code", ["avec son smartphone", "", "Aide-mémoire n° 28 · Formation débutant"], "Espace 19 Numérique")
        im.paste(qr_img(130), (W // 2 - 65, 360)); return im
    if sid == "intro":
        im = R.bg(); r = affiche(im, 140, 130, 1.05); d = ImageDraw.Draw(im)
        if p > 0.12: R.highlight(d, r, t)
        if p > 0.45:
            d.rounded_rectangle([560, 220, 1150, 330], 20, fill=(255, 255, 255))
            d.text((590, 240), "Il cache l'adresse", font=F(32, "b"), fill=INK); d.text((590, 282), "d'un site internet", font=F(32, "b"), fill=INK)
        if p > 0.72:
            d.rounded_rectangle([560, 360, 1150, 450], 20, fill=YEL)
            d.text((590, 382), "On dit aussi « flasher »", font=F(34, "b"), fill=INK)
        R.caption(d, cap); return im
    if sid == "ouvrir":
        im = R.bg(); affiche(im, 140, 160, 0.9); d = ecran_accueil(im); r = cam_rect()
        if p < 0.75:
            R.highlight(d, r, t); R.arrow(d, r, t)
            if p > 0.5: R.ripple(d, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, (p - 0.5) * 5)
        else:
            im = R.bg(); affiche(im, 140, 160, 0.9); d, _ = viseur(im, 0.0)
            label(d, "Appareil photo ouvert", 120, 500, YEL, 32)
        R.caption(d, cap); return im
    if sid == "viser":
        im = R.bg(); affiche(im, 140, 160, 0.9)
        z = min(1.0, p / 0.35); d, qr_r = viseur(im, z)
        if p > 0.4: R.highlight(d, qr_r, t)
        if p > 0.55: label(d, "QR code entier", 150, 500, YEL, 32)
        if p > 0.75:
            d.line([PX + PW / 2 - 34, VY1 - 96, PX + PW / 2 + 34, VY1 - 28], fill=CORAIL, width=8)
            d.line([PX + PW / 2 - 34, VY1 - 28, PX + PW / 2 + 34, VY1 - 96], fill=CORAIL, width=8)
        R.caption(d, cap); return im
    if sid == "lien":
        im = R.bg(); affiche(im, 140, 110, 0.7)
        if p < 0.7:
            d, _ = viseur(im, 1.0, lien="ville-exemple.fr/menu" if p > 0.08 else None)
            if p > 0.08:
                clean = im.copy(); r = lien_rect(); R.highlight(d, r, t); R.arrow(d, r, t)
                if p > 0.5: R.ripple(d, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, (p - 0.5) * 5)
                d = zoombox(im, r, 60, 400, 1.9, clean)
        else:
            d = site(im); label(d, "Le site s'ouvre !", 140, 500, VERT, 36)
        R.caption(d, cap); return im
    if sid == "android":
        im = R.bg(); d = lens(im); r = lens_rect()
        label(d, "Google Lens", 140, 150, YEL, 40)
        d.text((140, 210), "l'icône appareil photo", font=F(30, "s"), fill=(255, 255, 255))
        d.text((140, 250), "dans la barre de recherche", font=F(30, "s"), fill=(255, 255, 255))
        if p > 0.25:
            clean = im.copy(); R.highlight(d, r, t); R.arrow(d, r, t)
            d = zoombox(im, r, 300, 380, 2.4, clean)
        R.caption(d, cap); return im
    if sid == "pause1":
        return R.card("Pause", ["Mettez la vidéo en pause", "et essayez avec un vrai QR code."], "Relancez la vidéo quand vous êtes prêt.", "pause")
    if sid == "piege":
        im = R.bg(); d, r = parcmetre(im, faux=p > 0.3); tampon(d, 470, 120)
        if p > 0.45:
            R.highlight(d, r, t); label(d, "Autocollant collé", 520, 330, CORAIL, 38); label(d, "par-dessus le vrai !", 520, 380, CORAIL, 38)
        R.caption(d, cap); return im
    if sid == "adresse":
        im = R.bg(); d, _ = viseur(im, 1.0, lien=L2, lien_mauvais=True); r = lien_rect(); clean = im.copy()
        if p > 0.15: R.highlight(d, r, t); d = zoombox(im, r, 40, 190, 1.9, clean)
        if p > 0.55: label(d, "Adresse bizarre ?", 110, 370, CORAIL, 36); label(d, "On s'arrête !", 110, 420, CORAIL, 36)
        tampon(d, 120, 110)
        R.caption(d, cap); return im
    if sid == "reflexe":
        im = R.card("Le bon réflexe", [], None); d = ImageDraw.Draw(im)
        items = [(CORAIL, "QR code en autocollant, ou d'un inconnu :"), (CORAIL, "je ne le lis pas"), (VERT, "Je lis l'adresse avant de toucher"), (VERT, "Dans le doute, je demande conseil")]
        for i, (c, txt) in enumerate(items[:1 + min(3, int(p * 4.5))]):
            y = 170 + i * 92; d.ellipse([170, y, 230, y + 60], fill=c)
            d.text((260, y + 10), txt, font=F(34, "s"), fill=(30, 30, 30))
        return im
    if sid == "exercice":
        im = R.bg(); d, _ = deux_liens(im); R.caption(d, cap); return im
    if sid == "attente":
        left = max(0, math.ceil(D - t)); im = R.bg(); d, _ = deux_liens(im)
        label(d, f"À vous !  Solution dans {left} s", 300, 560, YEL, 34); return im
    if sid == "solution":
        im = R.bg(); d, b = deux_liens(im)
        if p > 0.15:
            r = b[1]; d.rounded_rectangle([r[0] - 10, r[1] - 10, r[2] + 10, r[3] + 10], 24, outline=CORAIL, width=10)
            label(d, "DOUTEUX", r[2] - 250, r[1] + 46, CORAIL, 44)
        if p > 0.55:
            r = b[0]; d.rounded_rectangle([r[0] - 10, r[1] - 10, r[2] + 10, r[3] + 10], 24, outline=VERT, width=8)
        R.caption(d, cap); return im
    if sid == "resume":
        return R.card("À retenir", ["1. J'ouvre l'appareil photo", "2. Je vise le QR code", "3. Je touche le lien", "Avant : je lis l'adresse !"], "Bravo ! À bientôt à Espace 19 Numérique !")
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
