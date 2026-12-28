"""Εικόνες κοινοποίησης 1200×630 από την πρώτη οθόνη της αρχικής: python3 build/og.py (θέλει playwright και διακομιστή στο :8150)"""
import io, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
CSS = '''.kef{background:none!important;box-shadow:none!important;position:absolute!important;left:0;right:0;top:44px!important}.kef nav,.men,.kk,.kyl,.fl0 .psi{display:none!important}.sima{width:250px!important;margin-top:0}:root{--hh:0px!important}
.kef .w,.fl0 .w{width:calc(100% - 128px)!important;height:auto!important}.fl0 h1{font-size:84px!important;max-width:8.8em!important}.fl0 .l{font-size:27px!important;max-width:19em!important}.kin .fl-e{padding:60px 0 0!important}'''
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    for u, n in (('', 'og'), ('en/', 'og-en')):
        g = b.new_context(viewport={'width': 1200, 'height': 630}, device_scale_factor=2).new_page()
        g.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=%r;document.head.appendChild(s)})" % CSS)
        g.goto(f'http://localhost:8150/{u}?fyllo=1'); g.wait_for_timeout(3500)
        Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1200, 630), Image.LANCZOS).save(R/f'assets/{n}.jpg', quality=88, optimize=True)
    b.close()
