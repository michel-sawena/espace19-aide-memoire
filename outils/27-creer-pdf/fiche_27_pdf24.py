"""Fiche aide-mémoire 27 « Je crée un PDF » – version 2 avec PDF24 Creator (consigne de Michel du 07/12/2026), 4 pages, modèle fiche_v3.
Usage : python3 fiche_27_pdf24.py out.pdf url_sujet url_tous img_dir   (page d'entraînement : 27-creer-pdf/)"""
import asyncio, base64, io, os, re, sys, qrcode
from playwright.async_api import async_playwright

out, URL_SUJET, URL_TOUS, IMG = sys.argv[1:5]
NB, NUM = 4, "27"
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fiche_v3.py")).read()
CSS = re.search(r"CSS = '''(.*?)'''", SRC, re.S).group(1)
SG = re.search(r"SG = '(.*?)'\n", SRC).group(1)     # pictogramme clic gauche du modèle
CSS += '''
.et{grid-template-columns:11mm 1fr 62mm;padding:3mm 4mm;margin-bottom:3mm}
.z img{max-height:36mm}
.et.w{grid-template-columns:11mm 1fr 92mm}
.duo img{max-height:34mm;object-fit:contain;background:#fff}
.p2 .z img{max-height:33mm}
.p2 .et{margin-bottom:2.2mm}
.p2 .et{grid-template-columns:11mm 1fr 78mm}
.p2 .box.cor p{margin-bottom:1mm;font-size:10.3pt}
.analog img{width:34mm;flex:none;border-radius:3mm}
.chemin{display:flex;gap:2mm;align-items:center;flex-wrap:wrap;font-weight:700;font-size:11pt}
.chemin span{background:#fff;border:2px solid #3a0a33;border-radius:2.5mm;padding:1mm 2.5mm}
.chemin i{font-style:normal;color:var(--v);font-size:14pt}
'''
b64 = lambda path: "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()
img = lambda n: b64(f"{IMG}/{n}.png")
LOGO = b64(f"{IMG}/logo.png")

def qr(u):
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(u); q.make()
    b = io.BytesIO(); q.make_image(fill_color="#3a0a33", back_color="white").save(b, format="PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

# pictogrammes
DBL = SG.replace('class="pic"', 'class="pic"').replace('</svg>', '<text x="30" y="70" font-size="26" font-weight="800" text-anchor="middle" fill="#93117E" font-family="Inter">×2</text></svg>')
CLAV = '<svg viewBox="0 0 120 70" class="pic key"><rect x="4" y="12" width="112" height="46" rx="8" fill="#fff" stroke="#3a0a33" stroke-width="4"/><g fill="#93117E">' + ''.join(f'<rect x="{14+i*18}" y="22" width="12" height="10" rx="2"/>' for i in range(5)) + '<rect x="30" y="40" width="60" height="10" rx="2"/></g></svg>'
CHEMIN = '<svg viewBox="0 0 120 70" class="pic key"><rect x="4" y="14" width="112" height="42" rx="7" fill="#fff" stroke="#3a0a33" stroke-width="4"/><path d="M22 35 h14 M30 28 l8 7 -8 7 M58 35 h14 M66 28 l8 7 -8 7" fill="none" stroke="#93117E" stroke-width="5" stroke-linecap="round"/><rect x="86" y="27" width="20" height="16" rx="3" fill="#FFC72C"/></svg>'

def pied(n):
    return f'<div class="pied"><img src="{LOGO}"><span>Espace 19 Numérique · Formation débutant · Aide-mémoire n° {NUM}</span><span class="pn">{n} / {NB}</span></div>'

def titre(t, ico):
    return f'<h2><span class="ico">{ico}</span>{t}</h2>'

def etape(n, action, detail, image, geste="", nom=""):
    g = f'<span class="g">{geste}{nom}</span>' if (geste or nom) else ""
    if isinstance(image, str):
        zone = f'<div class="z"><img src="{img(image)}"></div>'; cls = "et"
    else:
        zone = f'<div class="duo">{"".join(f"<div><img src={chr(34)}{img(i)}{chr(34)}><small>{c}</small></div>" for i, c in image)}</div>'; cls = "et w"
    return f'<div class="{cls}"><div class="n">{n}</div><div class="t"><h3>{action}</h3><p>{detail}</p>{g}</div>{zone}</div>'


CTRLP = '<svg viewBox="0 0 120 70" class="pic key"><rect x="4" y="14" width="52" height="42" rx="7" fill="#fff" stroke="#3a0a33" stroke-width="4"/><text x="30" y="43" font-size="18" font-weight="800" text-anchor="middle" fill="#93117E" font-family="Inter">Ctrl</text><rect x="64" y="14" width="52" height="42" rx="7" fill="#fff" stroke="#3a0a33" stroke-width="4"/><text x="90" y="44" font-size="22" font-weight="800" text-anchor="middle" fill="#93117E" font-family="Inter">P</text></svg>'
P = []
PAGE = "michel-sawena.github.io/espace19-aide-memoire/27-creer-pdf/"
P.append(f'''<section class="page">
<div class="entete"><img src="{LOGO}"><div class="bandeau"><span class="k">AIDE-MÉMOIRE N° {NUM} · DÉBUTANT · 15 MIN</span>
<h1>Je crée un PDF</h1><div class="s">Transformer un document en PDF avec le logiciel gratuit PDF24 Creator (Windows), puis le retrouver.</div></div></div>
<div class="intro"><div class="box vc"><h3>À quoi ça sert ?</h3>
<p>Un <b>PDF</b>, c'est comme une <b>photocopie</b> de votre document : il ne bouge plus, et il s'ouvre sur <b>tous les ordinateurs et téléphones</b>.</p>
<p style="margin:0">C'est pratique pour <b>l'envoyer par mail</b>, ou pour une <b>démarche en ligne</b> qui demande un PDF.</p></div>
<div class="box"><h3>Les 3 gestes utiles</h3><div class="gestes">
<div class="ge">{SG}<b>Clic gauche</b>bouton gauche, une fois</div><div class="ge">{CLAV}<b>Taper au clavier</b>pour donner un nom</div><div class="ge">{CTRLP}<b>Ctrl + P</b>raccourci pour imprimer</div></div></div></div>
<div class="box jc" style="margin-bottom:4mm"><h3>Le mot du jour : « PDF »</h3>
<p style="margin:0">Trois lettres qu'on prononce « pé-dé-èf ». Sur l'ordinateur, un fichier PDF a souvent une <b>petite étiquette rouge</b>.</p></div>
<div class="box vc" style="margin-bottom:3mm;padding:2.5mm 4mm"><p style="margin:0"><b>Avant de commencer (une seule fois) :</b> installez le logiciel gratuit <b>PDF24 Creator</b>, <b>uniquement depuis le site officiel pdf24.org</b>. Espace 19 peut vous aider à l'installer.</p></div>
<div class="rassure"><b>Prenez votre temps.</b> Votre document d'origine ne change pas : le PDF est une copie en plus.</div>
{titre("J'ouvre l'impression", "1")}
{etape(1, "Ouvrez votre document", "Par exemple votre <b>liste de courses</b> dans le <b>Bloc-notes</b> (aide-mémoire n° 10).", "ouvrir", DBL, "double-clic")}
{etape(2, "Cliquez sur « Fichier », puis « Imprimer »", "« Fichier » est <b>en haut à gauche</b>. Dans le menu, cliquez sur <b>Imprimer</b>.", "fichier", SG, "clic gauche")}
{pied(1)}</section>''')

P.append(f'''<section class="page p2">
{titre("Je choisis le PDF", "2")}
{etape(3, "Choisissez l'imprimante « PDF24 »", "Une fenêtre s'ouvre. Cliquez sur la <b>liste des imprimantes</b>, puis sur <b>PDF24</b>.", "imprimante", SG, "clic gauche")}
{etape(4, "Cliquez sur « Imprimer »", "Le bouton est <b>en bas</b>. Rien ne sort de votre imprimante : <b>c'est normal</b>, PDF24 fabrique un fichier.", "imprimer", SG, "clic gauche")}
{etape(5, "Assistant PDF24 : « Enregistrer »", "La fenêtre <b>assistant PDF24</b> s'ouvre. Cliquez sur le bouton <b>Enregistrer</b>, avec la petite <b>disquette</b>.", "assistant", SG, "clic gauche")}
{titre("Je range mon PDF", "3")}
{etape(6, "Choisissez « Documents »", "Une fenêtre d'enregistrement s'ouvre. À gauche, cliquez sur <b>Documents</b>.", "documents", SG, "clic gauche")}
{etape(7, "Donnez un nom, puis « Enregistrer »", "Dans la case <b>Nom de fichier</b>, tapez un nom facile (ex. : <b>Ma liste</b>). Cliquez sur <b>Enregistrer</b>.", "nom", CLAV, "clavier")}
{pied(2)}</section>''')

P.append(f'''<section class="page">{titre("Je retrouve mon PDF", "4")}
{etape(8, "Retrouvez votre PDF", "Ouvrez l'<b>Explorateur de fichiers</b> (dossier jaune, en bas), puis <b>Documents</b>. Le voici, avec son étiquette <b>PDF</b>.", "retrouver", DBL, "double-clic pour l'ouvrir")}
<div class="box cor"><h3 style="margin-bottom:1mm">Pas de panique</h3><div class="deux">
<p><b>« PDF24 » n'est pas dans la liste ?</b> Le logiciel n'est pas installé : installez-le depuis <b>pdf24.org</b>, ou demandez à l'animateur d'Espace 19. <b>Assistant fermé trop vite ?</b> Le PDF n'est pas créé : recommencez à « Imprimer ».</p>
<p><b>Rien ne sort de l'imprimante ?</b> C'est normal : le PDF est un <b>fichier</b>, rangé dans « Documents ».</p></div></div>
<div class="deux" style="margin-top:3mm"><div class="box jc"><h3>À vous de jouer !</h3>
<div class="check"><i></i>J'ouvre ma liste de courses</div>
<div class="check"><i></i>« Fichier », puis « Imprimer »</div>
<div class="check"><i></i>« PDF24 », puis « Enregistrer »</div>
<div class="check"><i></i>Je range dans « Documents »</div>
<div class="check"><i></i>Je retrouve mon PDF</div></div>
<div class="box quiz"><h3>Petit quiz</h3><ol>
<li>Un PDF, c'est…<div class="ch"><span>A. une photocopie</span><span>B. une imprimante</span></div></li>
<li>Je choisis l'imprimante…<div class="ch"><span>A. PDF24</span><span>B. la mienne</span></div></li>
<li>Une feuille sort de l'imprimante ?<div class="ch"><span>A. oui</span><span>B. non</span></div></li></ol>
<div class="rep">Réponses : 1 → A · 2 → A · 3 → B</div></div></div>
<div class="memo" style="margin-top:3mm"><span class="cis">✂ à découper et à garder près de l'ordinateur</span><h3>Mon PDF</h3>
<div class="row"><div><i>1</i>Fichier,<br>Imprimer</div><div><i>2</i>PDF24,<br>Imprimer</div><div><i>3</i>Assistant :<br>Enregistrer</div><div><i>4</i>Documents,<br>Enregistrer</div></div></div>
<div class="deux" style="margin-top:3mm;align-items:stretch"><div class="box vert bravo"><div class="med">{NUM}</div><div><h3 style="margin:0">Bravo !</h3><p style="margin:0">Vous savez <b>créer un PDF</b> et le retrouver.</p></div></div>
<div class="box" style="display:flex;gap:4mm;align-items:center"><img src="{qr(URL_SUJET)}" style="width:28mm;border:2px solid #3a0a33;border-radius:2.5mm;padding:1.5mm">
<div><h3>Revoir la vidéo</h3><p style="font-size:10pt;margin:0">Visez ce QR code avec l'appareil photo du téléphone.</p></div></div></div>
<p style="font-size:10pt;margin:2mm 0 0"><b>Bonus :</b> <b>Ctrl + P</b> ouvre aussi l'impression. Sans rien installer, le site <b>PDF24 Tools</b> (tools.pdf24.org/fr) crée aussi des PDF. <b>S'entraîner en ligne :</b> {PAGE}</p>
{pied(3)}</section>''')

P.append(f'''<section class="page">{titre("Mes notes", "✎")}
<p style="font-size:10.5pt;color:#6b5a68">Écrivez ici les noms de vos PDF, à qui vous les envoyez, vos questions…</p>
<div class="lignes">{''.join('<div class="l"></div>' for _ in range(21))}</div>
<div class="box vc" style="position:absolute;left:14mm;right:14mm;bottom:22mm;display:flex;gap:5mm;align-items:center"><img src="{qr(URL_TOUS)}" style="width:20mm;border:2px solid #3a0a33;border-radius:2mm;padding:1mm">
<div><h3 style="margin:0">Tous les aide-mémoire de la formation</h3><p style="margin:0;font-size:10pt">Ce QR code ouvre la liste complète : vidéos et fiches de tous les sujets.</p></div></div>
{pied(4)}</section>''')

HTML = f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{NUM} - Je crée un PDF</title><style>{CSS}</style></head><body>{"".join(P)}</body></html>'
open(out.replace(".pdf", ".html"), "w").write(HTML)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto("file://" + out.replace(".pdf", ".html")); await pg.wait_for_timeout(400)
        over = await pg.evaluate("""() => [...document.querySelectorAll('.page')].map((s,i)=>{const pied=s.querySelector('.pied').getBoundingClientRect().top;let m=0;s.querySelectorAll('*').forEach(e=>{if(e.closest('.pied'))return;if(e.closest('.box.vc')&&e.closest('.box.vc').style.position==='absolute')return;const b=e.getBoundingClientRect();if(b.bottom>m)m=b.bottom});return {page:i+1,deborde:Math.round(m-pied)}})""")
        print(over)
        await pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
