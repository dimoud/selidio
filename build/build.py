#!/usr/bin/env python3
"""Selidio · γεννήτρια: src/ + assets/ -> _site/.  python3 build/build.py [--proepiskopisi]
Κάθε σελίδα δηλώνεται μία φορά στο SEL. Όποια δεν έχει χτιστεί ακόμη οδηγεί στο αντίστοιχο τμήμα της αρχικής."""
import json, shutil, sys, hashlib, html, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent; S = R/'_site'
DOM = 'https://selidio.gr'
GA_ID = ''            # G-XXXXXXX. Κενό: ούτε Analytics ούτε μπάρα συγκατάθεσης
GSC = ''              # μόνο αν η επαλήθευση ΔΕΝ γίνει με DNS
TIL, TEL = '+302107561836', '210 756 1836'
EMAIL = 'selidio.digital@gmail.com'   # προσωρινό· θα γίνει info@selidio.gr
PRO = '--proepiskopisi' in sys.argv
# κλειδί: (διαδρομή, τμήμα της αρχικής ως τότε, όνομα στο μενού)
SEL = {'istoselides': ('istoselides/', '#lyseis', 'Ιστοσελίδες'), 'rantevou': ('rantevou/', '#diaxeirisi', 'Ραντεβού'),
 'seo-geo': ('seo-geo/', '#lyseis', 'SEO και GEO'), 'ananeosi': ('ananeosi/', '#lyseis', 'Ανανέωση'),
 'erga': ('erga/', '#erga', 'Έργα'), 'times': ('times/', '#erotiseis', 'Τιμές'), 'epikoinonia': ('epikoinonia/', '#epikoinonia', 'Επικοινωνία')}
ERGA = [('malliaris', 'malliarisandpartners.gr', 'https://www.malliarisandpartners.gr/', 'Υγεία και ασφάλεια στην εργασία', 'Δίγλωσση, με σελίδα ανά υπηρεσία'),
 ('nakou', 'nakoulaw.gr', 'https://nakoulaw.gr/', 'Δικηγορικό γραφείο', 'Με online ραντεβού'),
 ('moundo', 'The Inward Lab', 'https://expertease.eu/moundo/', 'Life coach στο Λονδίνο', 'Με κράτηση πρώτης κλήσης'),
 ('polichnis', '1dim-polichnis.gr', 'https://1dim-polichnis.gr/', 'Δημοτικό σχολείο', 'Με ανακοινώσεις που ανεβάζει το σχολείο'),
 ('liapis', 'vaiosliapis.gr', 'https://vaiosliapis.gr/', 'Πολιτικός μηχανικός', 'Δίγλωσση, με παρουσίαση έργων'),
 ('giannis', 'Κομμωτήριο Γιάννης', 'https://expertease.eu/giannis_haircut/', 'Κομμωτήριο', 'Με ραντεβού ανά κομμωτή και πίνακα')]
FAQ = [('Μπορώ να αλλάζω μόνος μου τη σελίδα;', 'Ναι. Μας λέτε τι θέλετε να αλλάζετε, για παράδειγμα τιμές, νέα ή φωτογραφίες, και το στήνουμε σε δικό σας πίνακα, που ανοίγει και από το κινητό.'),
 ('Πόσο χρόνο παίρνει μια ιστοσελίδα;', 'Μπορεί να είναι έτοιμη σε 5 ημέρες από τη στιγμή που υπάρχουν ξεκάθαρες οδηγίες. Μια μεγαλύτερη σελίδα ή τα online ραντεβού θέλουν περισσότερο. Η ημερομηνία γράφεται στην προσφορά.'),
 ('Υπάρχει ετήσιο κόστος;', 'Η σελίδα παραδίδεται χωρίς κόστος φιλοξενίας και χωρίς μηνιαία συνδρομή. Αν θέλετε δικό σας όνομα (.gr), πληρώνετε μόνο την ανανέωσή του.'),
 ('Θα με βρίσκουν στη Google και στο ChatGPT;', 'Τη φτιάχνουμε ώστε να τη διαβάζουν σωστά και μετά τη δημοσίευση τη δηλώνουμε στη Google και στο Bing. Συγκεκριμένη θέση δεν μπορεί να υποσχεθεί κανείς.'),
 ('Δουλεύετε με πελάτες εκτός Αθήνας;', 'Ναι, σε όλη την Ελλάδα και την ΕΕ, στα ελληνικά ή στα αγγλικά. Αρκούν το τηλέφωνο, το email και ένας σύνδεσμος για να βλέπετε την πρόοδο.')]
T = {'arxiki': ('', 'Κατασκευή ιστοσελίδων από 450 € + ΦΠΑ | Selidio',
 'Ιστοσελίδες στα μέτρα της δουλειάς σας, από 450 € + ΦΠΑ. Χωρίς κόστος φιλοξενίας, με online ραντεβού και εύκολη διαχείριση από το κινητό σας.')}
e = html.escape
def exei(k): return (R/f'src/{k}.el.html').exists()
def url(k, b): p, a, _ = SEL[k]; return b + p if exei(k) else (b or './') + a
SIMA = re.sub(r' role="img" aria-label="Selidio"', '', (R/'assets/sima/selidio-orizontio-skouro.svg').read_text())
def ypografi(en=False):
    """Υπογραφή «Selidio Designs»: βλ. assets/selidio-credit.css"""
    return (R/'src/ypografi.html').read_text().replace('{{ETOS}}', '2026').strip()
def sel(k, vh):
    p, tit, per = T[k]; b = '../'*p.count('/'); a = b + 'assets/'; v = '?v=' + vh
    s = (R/f'src/{k}.el.html').read_text()
    s = s.replace('{{FYLLA}}', ''.join(f'<div class="f{" on" if n==0 else ""}" data-o="{o}" data-u="{u}"><div class="br"><i></i><i></i><i></i><span>{o}</span></div><img {"src" if n==0 else "data-src"}="{a}erga/{i}.webp" width="1200" height="750" alt="{"Αρχική σελίδα: "+o}"{" fetchpriority=high" if n==0 else ""}></div>' for n, (i, o, u, *_ ) in enumerate(ERGA[1:]+ERGA[:1])))
    s = s.replace('{{ERGA}}', ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-r style="--i:{n%3}"><div class="ei"><img src="{a}erga/{i}-t.webp" width="800" height="1920" loading="lazy" alt="Η ιστοσελίδα {o}"></div><h3>{o}</h3><p>{x}. {y}.</p></a>' for n, (i, o, u, x, y) in enumerate(ERGA)))
    s = s.replace('{{FAQ}}', ''.join(f'<details name="faq"><summary>{q}</summary><p>{w}</p></details>' for q, w in FAQ))
    s = re.sub(r'\{\{u:([\w-]+)\}\}', lambda m: url(m[1], b), s).replace('{{a}}', a)
    if exei('istoselides'):
        nav = ''.join(f'<a href="{url(x, b)}">{SEL[x][2]}</a>' for x in ('istoselides', 'rantevou', 'seo-geo', 'ananeosi', 'erga', 'times'))
    else:  # ως να χτιστούν οι υποσελίδες: ένα στοιχείο ανά τμήμα της αρχικής
        nav = ''.join(f'<a href="{x}">{y}</a>' for x, y in (('#diaxeirisi', 'Διαχείριση'), ('#erga', 'Έργα'), ('#lyseis', 'Υπηρεσίες'), ('#times', 'Τιμές'), ('#erotiseis', 'Ερωτήσεις')))
    s = s.replace('{{AITIMA}}', f'<a class="k k1" href="{url("epikoinonia", b)}">Ζητήστε προσφορά</a>' if exei('epikoinonia') else f'<a class="k k1" href="mailto:{EMAIL}?subject=%CE%91%CE%AF%CF%84%CE%B7%CE%BC%CE%B1%20%CF%80%CF%81%CE%BF%CF%83%CF%86%CE%BF%CF%81%CE%AC%CF%82">Στείλτε μας email</a>')
    org = {'@type': ['Organization', 'ProfessionalService'], '@id': DOM+'/#org', 'name': 'Selidio', 'alternateName': ['Σελίδιο', 'Selidio Designs'], 'url': DOM+'/', 'logo': DOM+'/assets/sima/app-512.png', 'image': DOM+'/assets/og.jpg', 'telephone': TIL, 'email': EMAIL, 'priceRange': 'από 450 €',
           'areaServed': [{'@type': 'Country', 'name': 'Ελλάδα'}, {'@type': 'Place', 'name': 'Ευρωπαϊκή Ένωση'}], 'address': {'@type': 'PostalAddress', 'addressLocality': 'Αθήνα', 'addressCountry': 'GR'}}
    ld = {'@context': 'https://schema.org', '@graph': [org, {'@type': 'WebSite', '@id': DOM+'/#site', 'url': DOM+'/', 'name': 'Selidio', 'inLanguage': 'el', 'publisher': {'@id': DOM+'/#org'}},
          {'@type': 'Service', '@id': DOM+'/#service', 'name': 'Κατασκευή ιστοσελίδων', 'provider': {'@id': DOM+'/#org'}, 'areaServed': org['areaServed'], 'offers': {'@type': 'Offer', 'priceCurrency': 'EUR', 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': '450', 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': False}}},
          {'@type': 'FAQPage', '@id': DOM+'/#faq', 'inLanguage': 'el', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': w}} for q, w in FAQ]}]}
    can = DOM + '/' + p
    return f'''<!DOCTYPE html>
<html lang="el"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit)}</title><meta name="description" content="{e(per)}">
<meta name="robots" content="{'noindex' if PRO else 'max-image-preview:large'}"><link rel="canonical" href="{can}">
<meta name="theme-color" content="#070d20"><link rel="icon" href="{a}sima/favicon.svg" type="image/svg+xml"><link rel="icon" href="{a}sima/favicon-48.png" sizes="48x48"><link rel="apple-touch-icon" href="{a}sima/app-180.png">
<meta property="og:type" content="website"><meta property="og:locale" content="el_GR"><meta property="og:site_name" content="Selidio"><meta property="og:url" content="{can}"><meta property="og:title" content="{e(tit)}"><meta property="og:description" content="{e(per)}"><meta property="og:image" content="{DOM}/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{a}grammata/manrope-greek-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{a}grammata/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="{a}erga/nakou.webp" fetchpriority="high">
<link rel="stylesheet" href="{a}selidio.css{v}"><link rel="stylesheet" href="{a}selidio-credit.css{v}">
<script>document.documentElement.className='js';setTimeout(function(){{var r=document.documentElement;if(!r.classList.contains('is-ok'))r.classList.remove('js')}},2500)</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<a class="skip skip-link" href="#kyrio">Μετάβαση στο περιεχόμενο</a>
<header class="kef"><div class="w"><a class="sima" href="{b or './'}" aria-label="Selidio, αρχική">{SIMA}</a>
<button class="men" id="hamburger" type="button" aria-label="Μενού" aria-expanded="false" aria-controls="navLinks"><svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 9h18"/><path d="M4 17h18"/></svg></button>
<nav id="navLinks" aria-label="Κύριο μενού">{nav}<a class="k k1" href="{url('epikoinonia', b)}">Ζητήστε προσφορά</a></nav></div></header>
<main id="kyrio">{s}</main>
<footer><div class="w"><a class="sima" href="{b or './'}" aria-label="Selidio, αρχική">{SIMA.replace('sfb','sfc').replace('skb','skc')}</a><p>Αθήνα, με εξυπηρέτηση πανελλαδικά και ΕΕ</p><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TIL}">{TEL}</a></div>{ypografi()}</footer>
<script src="{a}selidio.js{v}" defer></script><script src="{a}fyllo.js{v}" defer></script></body></html>'''
if S.exists(): shutil.rmtree(S)
S.mkdir(); shutil.copytree(R/'assets', S/'assets')
vh = hashlib.sha256(b''.join((R/'assets'/x).read_bytes() for x in ('selidio.css', 'selidio.js', 'fyllo.js', 'selidio-credit.css'))).hexdigest()[:8]
for k in T:
    f = S/T[k][0]/'index.html'; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(sel(k, vh), encoding='utf-8')
(S/'robots.txt').write_text('User-agent: *\nDisallow: /\n' if PRO else f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
(S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{DOM}/{T[k][0]}</loc></url>' for k in T) + '</urlset>\n')
(S/'CNAME').write_text('selidio.gr\n'); (S/'.nojekyll').write_text('')
print('_site:', len(T), 'σελίδες', '(προεπισκόπηση)' if PRO else '')
