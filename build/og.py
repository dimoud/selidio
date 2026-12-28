"""Εικόνες κοινοποίησης 1200×630 από την πρώτη οθόνη της αρχικής: python3 build/og.py (θέλει playwright και διακομιστή στο :8150)"""
import io, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
CSS = '''.kef{background:none!important;box-shadow:none!important;position:absolute!important;left:0;right:0;top:44px!important}.kef nav,.men,.kk{display:none!important}.sima{width:230px!important}:root{--hh:0px!important}
.kef .w,.he .w{width:calc(100% - 112px)!important}.he h1{font-size:70px!important}.he .l{font-size:25px!important;max-width:16em!important}.he-v{height:630px!important;min-height:0!important;padding:70px 0 0!important}.tri{--tw:690px!important;right:14px!important;margin-top:-23em!important}'''
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    for u, n in (('', 'og'), ('en/', 'og-en')):
        g = b.new_context(viewport={'width': 1200, 'height': 630}, device_scale_factor=2).new_page()
        g.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=%r;document.head.appendChild(s)})" % CSS)
        g.goto(f'http://localhost:8150/{u}'); g.wait_for_timeout(3500)
        Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1200, 630), Image.LANCZOS).save(R/f'assets/{n}.jpg', quality=88, optimize=True)
    b.close()
