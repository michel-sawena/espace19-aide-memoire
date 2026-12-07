"""Fiche aide-mémoire 28 « Je lis un QR code avec mon smartphone » (4 pages, modèle fiche_v3).
Usage : python3 fiche_28.py out.pdf url_sujet url_tous url_page img_dir
Écrans dessinés et neutres ; adresses INVENTÉES, marquées « EXEMPLE INVENTÉ ». Sources : sources_28.md."""
import asyncio, base64, io, os, re, sys, qrcode
from playwright.async_api import async_playwright

out, URL_SUJET, URL_TOUS, URL_PAGE, IMG = sys.argv[1:6]
NB, NUM = 4, "28"
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fiche_v3.py")).read()
CSS = re.search(r"CSS = '''(.*?)'''", SRC, re.S).group(1)
CSS += '''
.et{grid-template-columns:11mm 1fr 52mm;padding:2.4mm 4mm;margin-bottom:2.4mm}
.z img{max-height:50mm}
.et.large{grid-template-columns:11mm 1fr 62mm}
.et.large .z img{max-height:34mm}
.signes{margin:1mm 0 0;padding-left:5mm;font-size:10.5pt}
.signes li{margin-bottom:.8mm}
.num{display:inline-block;background:#FFC72C;border-radius:50%;width:5mm;height:5mm;text-align:center;font-weight:800;font-size:9pt;line-height:5mm;margin-right:1mm}
.box.cor p,.box.cor li{font-size:10.3pt}
.tel{font-size:13pt;font-weight:800;color:#93117E}
.regle{font-size:11.5pt}
'''
b64 = lambda path: "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()
img = lambda n: b64(f"{IMG}/{n}.png")
LOGO = b64(f"{IMG}/logo.png")

def qr(u):
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(u); q.make()
    b = io.BytesIO(); q.make_image(fill_color="#3a0a33", back_color="white").save(b, format="PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def pied(n):
    return f'<div class="pied"><img src="{LOGO}"><span>Espace 19 Numérique · Formation débutant · Aide-mémoire n° {NUM}</span><span class="pn">{n} / {NB}</span></div>'

def titre(t, ico):
    return f'<h2><span class="ico">{ico}</span>{t}</h2>'

def carte(n, action, detail, image):
    return f'<div class="et"><div class="n">{n}</div><div class="t"><h3>{action}</h3>{detail}</div><div class="z"><img src="{img(image)}"></div></div>'

N = lambda k: f'<span class="num">{k}</span>'

P = []
P.append(f'''<section class="page">
<div class="entete"><img src="{LOGO}"><div class="bandeau"><span class="k">AIDE-MÉMOIRE N° {NUM} · DÉBUTANT · 10 MIN</span>
<h1>Je lis un QR code avec mon smartphone</h1><div class="s">Avec l'appareil photo du téléphone, sur iPhone comme sur Android.</div></div></div>
<div class="intro"><div class="box vc"><h3>À quoi ça sert ?</h3>
<p>Un <b>QR code</b> est un petit carré noir et blanc, rempli de points. On le trouve sur une affiche, un courrier, un menu de restaurant. Comme une <b>étiquette d'adresse</b>, il cache l'adresse d'un <b>site internet</b> : votre téléphone la lit pour vous, sans rien taper.</p></div>
<div class="box"><h3>Les gestes utiles</h3>
<p>👆 <b>Toucher</b> : appuyer une fois du bout du doigt sur l'écran.</p><p style="margin:0">📷 <b>Viser</b> : tenir le téléphone face au QR code, immobile.</p></div></div>
<div class="box jc" style="margin-bottom:3mm"><h3>Le mot du jour : « flasher »</h3>
<p>« Flasher un QR code », c'est simplement <b>le lire avec le téléphone</b>. On ne prend pas de photo : le téléphone reconnaît le code tout seul.</p></div>
<div class="rassure"><b>Pas de panique.</b> Vous ne pouvez rien casser. Pas besoin d'installer d'application : l'appareil photo du téléphone suffit.</div>
{titre("Pas à pas", "1")}
{carte(1, "Ouvrez l'appareil photo", "<p>Touchez l'icône de l'<b>appareil photo</b>, comme pour prendre une photo.</p><p style='margin:0'>C'est pareil sur <b>iPhone</b> et sur <b>Android</b>.</p>", "ouvrir")}
{pied(1)}</section>''')

P.append(f'''<section class="page">
{carte(2, "Visez le QR code", "<p>Le QR code doit être <b>entier</b> sur l'écran. Tenez le téléphone <b>immobile</b>, à une vingtaine de centimètres.</p><p style='margin:0'><b>N'appuyez pas</b> sur le bouton photo : inutile.</p>", "viser")}
{carte(3, "Touchez le lien qui apparaît", "<p>Un <b>lien</b> s'affiche sur l'écran. <b>Lisez l'adresse</b>, puis touchez le lien du doigt.</p><p style='margin:0'>Le site s'ouvre. <b>Bravo !</b></p>", "lien")}
<div class="deux" style="margin-bottom:0"><div class="box vert"><h3>Bonus Android : rien n'apparaît ?</h3>
<img src="{img('lens')}" style="width:100%;max-height:18mm;object-fit:contain;margin-bottom:1mm">
<p style="margin:0">Ouvrez <b>Google Lens</b> : l'<b>icône appareil photo</b> à droite de la barre de recherche Google. Visez le QR code, puis touchez le résultat.</p></div>
<div class="box cor"><h3>Pas de panique</h3>
<p><b>Rien ne se passe ?</b> Reculez un peu, ou rapprochez-vous. Le code doit être net et bien éclairé.</p>
<p style="margin:0"><b>Le téléphone est en mode « Vidéo » ou « Portrait » ?</b> Revenez au mode photo normal.</p></div></div>
{titre("Prudence : les QR codes piégés", "!")}
<div class="et large"><div class="n">!</div><div class="t"><h3>Un faux QR code collé par-dessus le vrai</h3><p>Exemple inventé : sur un parcmètre, un escroc colle un <b>autocollant</b>. Le lien mène à un faux site qui vole votre argent.</p>
<ul class="signes"><li>QR code en <b>autocollant</b>, ou reçu d'un <b>inconnu</b> : je ne le lis pas.</li><li>Je <b>lis l'adresse</b> avant de toucher le lien. Bizarre ? Je m'arrête.</li><li>On me demande de <b>payer vite</b> ou mes <b>codes</b> : c'est un piège.</li></ul></div><div class="z"><img src="{img('piege')}"></div></div>
<p style="font-size:10pt;margin:0 0 2.5mm">J'ai payé ou donné un code ? J'appelle <b>vite ma banque</b>, et je me fais guider sur <b>17cyber.gouv.fr</b>.</p>
{pied(2)}</section>''')

P.append(f'''<section class="page">{titre("À vous de jouer !", "♪")}
<div class="deux"><div class="box jc"><h3>Exercice</h3>
<p style="margin:0 0 1mm">Ces 2 liens sont apparus après la lecture d'un QR code. Lequel est <b>douteux</b> ? (exemple inventé)</p>
<img src="{img('liens_exo')}" style="width:100%;max-height:36mm;object-fit:contain">
<div class="check"><i></i>Lien 1</div><div class="check"><i></i>Lien 2</div></div>
<div class="box quiz"><h3>Petit quiz</h3><ol>
<li>Pour lire un QR code, j'ouvre…<div class="ch"><span>A. l'appareil photo</span><span>B. le téléphone</span></div></li>
<li>Je dois appuyer sur le bouton photo…<div class="ch"><span>A. oui</span><span>B. non</span></div></li>
<li>Un QR code en autocollant sur un parcmètre…<div class="ch"><span>A. je me méfie</span><span>B. je paie</span></div></li></ol>
<div class="rep">Réponses : exercice → lien 2 · 1 → A · 2 → B · 3 → A</div></div></div>
<div class="memo" style="margin-top:2.5mm"><span class="cis">✂ à découper et à garder près du téléphone</span><h3>Je lis un QR code</h3>
<div class="row"><div><i>1</i>J'ouvre<br>l'appareil photo</div><div><i>2</i>Je vise<br>le QR code</div><div><i>3</i>Je lis<br>l'adresse</div><div><i>4</i>Je touche<br>le lien</div></div></div>
<div class="box" style="margin-top:2.5mm;display:flex;gap:6mm;align-items:center"><img src="{qr(URL_SUJET)}" style="width:28mm;border:2px solid #3a0a33;border-radius:2.5mm;padding:1.5mm">
<div><h3>Revoir la vidéo de cet aide-mémoire</h3><p style="font-size:10.5pt;margin:0 0 1.5mm">À vous ! Visez ce QR code avec l'appareil photo de votre téléphone, puis touchez le lien qui apparaît.</p>
<p style="font-size:9.5pt;color:#6b5a68;margin:0">S'entraîner sur ordinateur : <b>{URL_PAGE.replace("https://", "")}</b></p></div></div>
<div class="box vert bravo" style="margin-top:2.5mm"><div class="med">{NUM}</div><div><h3 style="margin:0">Bravo !</h3><p style="margin:0">Vous savez <b>lire un QR code</b> et repérer un QR code douteux. Dans le doute, parlez-en à Espace 19 Numérique.</p></div></div>
{pied(3)}</section>''')

P.append(f'''<section class="page">{titre("Mes notes", "✎")}

<p style="font-size:10.5pt;color:#6b5a68">Écrivez ici où vous avez trouvé des QR codes, les sites ouverts, vos questions…</p>
<div class="lignes">{''.join('<div class="l"></div>' for _ in range(21))}</div>
<div class="box vc" style="position:absolute;left:14mm;right:14mm;bottom:22mm;display:flex;gap:5mm;align-items:center"><img src="{qr(URL_TOUS)}" style="width:20mm;border:2px solid #3a0a33;border-radius:2mm;padding:1mm">
<div><h3 style="margin:0">Tous les aide-mémoire de la formation</h3><p style="margin:0;font-size:10pt">Ce QR code ouvre la liste complète : vidéos et fiches de tous les sujets.</p></div></div>
{pied(4)}</section>''')

HTML = f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{NUM} - Je lis un QR code avec mon smartphone</title><style>{CSS}</style></head><body>{"".join(P)}</body></html>'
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
