"""Test de la page interactive 28 : réussite, 3 échecs → solution, démonstration, aucune erreur JavaScript.
Usage : python3 test_page_28.py chemin/vers/index.html dossier_captures"""
import sys, os
from playwright.sync_api import sync_playwright
page_path, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 900})
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
    url = "file://" + os.path.abspath(page_path)
    # 1. réussite
    pg.goto(url); pg.click("#b-go"); pg.screenshot(path=f"{out}/debut.png")
    pg.click("#b-photo"); assert pg.is_visible("#v-photo")
    pg.click("#qr"); pg.wait_for_selector("#lien", state="visible"); pg.screenshot(path=f"{out}/lien.png")
    pg.click("#lien"); assert pg.is_visible("#v-site")
    pg.wait_for_selector("#choix2", state="visible"); pg.screenshot(path=f"{out}/choix.png")
    pg.click(".choix2 [data-l='2']")
    assert pg.is_visible("#fin") and pg.inner_text("#fin-t") == "Bravo !"
    pg.screenshot(path=f"{out}/reussite.png"); print("réussite OK")
    # 2. trois échecs → solution animée
    pg.click("#b-re"); pg.click(".dock [data-a='autre']"); pg.click("#qr")
    assert "2 / 3" in pg.inner_text("#essais")
    pg.click(".dock [data-a='autre']")
    pg.wait_for_selector("#fin", state="visible", timeout=40000)
    assert pg.inner_text("#fin-t") == "Voici la solution"; pg.screenshot(path=f"{out}/solution.png"); print("solution OK")
    pg.click("#b-stop"); assert "terminée" in pg.inner_text("#txt")
    # 2 bis. mauvais lien et bouton photo comptent comme échecs
    pg.goto(url); pg.click("#b-go"); pg.click("#b-photo"); pg.click("#shutter"); assert "1 / 3" in pg.inner_text("#essais")
    pg.click("#qr"); pg.wait_for_selector("#lien", state="visible"); pg.click("#lien"); pg.wait_for_selector("#choix2", state="visible")
    pg.click(".choix2 [data-l='1']"); assert "2 / 3" in pg.inner_text("#essais"); print("mauvais choix OK")
    # 3. démonstration
    pg.goto(url); pg.click("#b-demo"); pg.wait_for_function("document.querySelector('#txt').innerText.startsWith('Étape 1')", timeout=40000)
    assert pg.is_visible("#v-accueil"); print("démonstration OK")
    b.close()
print("erreurs JS :", errs); assert not errs
