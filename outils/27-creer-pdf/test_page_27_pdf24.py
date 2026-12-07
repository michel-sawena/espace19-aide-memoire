"""Test de la page interactive 27, version PDF24 (assistant PDF24 après « Imprimer »). Usage : python3 test_page_27_pdf24.py dossier_captures"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = "file:///home/claude/espace19-aide-memoire/27-creer-pdf/index.html"
SP = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1280, "height": 900})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL)
        # 1) réussite à la souris
        await pg.click("#b-exo"); await pg.click("#fichier"); await pg.click("#imprimer")
        await pg.click("#liste"); await pg.click("#o-pdf"); await pg.screenshot(path=SP + "/p_pdf.png")
        await pg.click("#bimp"); a = await pg.is_visible("#assist"); print("assistant visible:", a); await pg.screenshot(path=SP + "/p_assistant.png")
        await pg.click("#bsave"); await pg.click("#docs"); await pg.fill("#nom", "Ma liste"); await pg.click("#benr")
        ok1 = await pg.is_visible("#bravo"); print("réussite -> bravo:", ok1)
        await pg.screenshot(path=SP + "/p_bravo.png")
        # 1 bis) clavier : Ctrl+P et Entrée
        await pg.click("#bravo [data-act=recommencer]")
        await pg.keyboard.press("Control+p"); vis = await pg.is_visible("#pd"); print("Ctrl+P ouvre l'impression:", vis)
        await pg.click("#liste"); await pg.click("#o-pdf"); await pg.click("#bimp"); await pg.click("#bsave"); await pg.click("#docs")
        await pg.keyboard.type("Moi"); await pg.keyboard.press("Enter")
        ok1b = await pg.is_visible("#bravo"); print("clavier -> bravo:", ok1b)
        # 1 ter) dans l'assistant : mauvais bouton et croix comptés comme essais ratés
        await pg.click("#bravo [data-act=recommencer]")
        await pg.click("#fichier"); await pg.click("#imprimer"); await pg.click("#liste"); await pg.click("#o-pdf"); await pg.click("#bimp")
        await pg.click("#assist .a-o >> nth=0"); await pg.click("#a-croix"); e2 = await pg.text_content("#essais"); print("assistant, mauvais choix:", e2)
        ok3 = "2 / 3" in e2 and await pg.is_visible("#assist")
        # 2) 3 échecs (nouvel exercice)
        await pg.goto(URL); await pg.click("#b-exo")
        await pg.click("#ic3"); print("essais:", await pg.text_content("#essais"))                 # échec 1
        await pg.click("#fichier"); await pg.click("#imprimer"); await pg.click("#bimp")           # échec 2 (pas PDF)
        print("essais:", await pg.text_content("#essais")); await pg.screenshot(path=SP + "/p_echec.png")
        await pg.click("#liste"); await pg.click("#o-imp1")                                         # échec 3 -> solution
        await pg.wait_for_timeout(500); print("consigne:", await pg.text_content("#txt"))
        await pg.wait_for_timeout(2500 + 9 * 3600 + 2000 + 1500)
        ok2 = await pg.is_visible("#fin"); print("3 échecs -> solution puis fin:", ok2)
        await pg.screenshot(path=SP + "/p_fin.png")
        await pg.click("#fin [data-act=terminer]"); print("terminer:", await pg.text_content("#txt"))
        # 3) démonstration
        await pg.goto(URL); await pg.click("#b-demo"); await pg.wait_for_timeout(27000)
        print("démo, imprimante choisie:", await pg.text_content("#liste"))
        await pg.screenshot(path=SP + "/p_demo.png")
        await pg.wait_for_timeout(39000); print("démo, nom:", await pg.input_value("#nom"), "| fenêtre fermée:", not await pg.is_visible("#dlg"))
        await pg.wait_for_timeout(8000); print("démo -> exercice:", await pg.text_content("#essais"))
        await pg.set_viewport_size({"width": 700, "height": 800}); await pg.wait_for_timeout(300)
        await pg.screenshot(path=SP + "/p_petit.png")
        print("erreurs JS:", errs)
        await b.close()
        assert ok1 and ok1b and ok2 and ok3 and vis and a and not errs
asyncio.run(main())
