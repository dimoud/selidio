#!/usr/bin/env python3
"""Selidio: γεννήτρια στατικού ιστότοπου. python3 build/build.py [--proepiskopisi] -> _site/
Κάθε src/<κλειδί>.html είναι δίγλωσσο: [[ελληνικά||English]]. {{>x}} = κομμάτι src/_x.html, {{u:κλειδί}} = σύνδεσμος."""
import re, sys, json, html, shutil, hashlib, pathlib, posixpath
from selides import SEL, FAQ, EPAG
R = pathlib.Path(__file__).resolve().parent.parent; S = R/'_site'; PRO = '--proepiskopisi' in sys.argv
DOM = 'https://selidio.gr'; TIL = '+302107561836'; TEL = '210 756 1836'; EMAIL = 'info@selidio.gr'; ETOS = '2026'
INSTA = 'https://www.instagram.com/selidio_websites/'
IXN = '3d640936f3633264b12a0480a998240a'   # κλειδί IndexNow (Bing)
GA_ID = ''   # G-XXXXXXX, όταν δημιουργηθεί η ιδιότητα
GSC = 'Mfncx3dYkmuk9sSQRVUdJUsVIFXX6GlvubNtIRv_hXY'   # Search Console, λογαριασμός selidio.digital@gmail.com
# Φόρμα: δικό της Apps Script στον λογαριασμό selidio.digital@gmail.com. Το κλειδί είναι φρένο για ρομπότ, όχι απόρρητο
KEY = 'k_0U3x0CP5K2EHYgfV3M6X_U5t'
EXEC = 'https://script.google.com/macros/s/AKfycbwIp1WYoV0yXqHihnKfzkti3qXhOwXWNAL6vgLoziIUQN-I3hB7ntRGRSqe0LdOPcj9/exec'
e = html.escape
INS = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.1" cy="6.9" r=".9"/></svg>'
VL = '<svg class="vl" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>'
# κλειδί: (όνομα, διεύθυνση, είδος)
ERGA = {
 'malliaris': ('malliarisandpartners.gr', 'https://malliarisandpartners.gr/', '[[Υγεία και ασφάλεια στην εργασία||Workplace health and safety]]'),
 'liapis': ('vaiosliapis.gr', 'https://vaiosliapis.gr/', '[[Πολιτικός μηχανικός||Civil engineer]]'),
 'nakou': ('nakoulaw.gr', 'https://nakoulaw.gr/', '[[Δικηγορικό γραφείο||Law office]]'),
 'moudiotis': ('moudiotis.gr', 'https://moudiotis.gr/', '[[Τεχνικό γραφείο οχημάτων||Vehicle engineering office]]'),
 'moundo': ('The Inward Lab', 'https://expertease.eu/moundo/', '[[Life coach, Λονδίνο||Life coach, London]]'),
 'polichnis': ('1dim-polichnis.gr', 'https://1dim-polichnis.gr/', '[[Δημοτικό σχολείο||Primary school]]'),
 'giannis': ('[[Κομμωτήριο Γιάννης||Giannis Hair Salon]]', 'https://expertease.eu/giannis_haircut/', '[[Κομμωτήριο, Θεσσαλονίκη||Hair salon, Thessaloniki]]'),
 'expertease': ('expertease.eu', 'https://expertease.eu/', '[[Μηχανολογικός σχεδιασμός||Mechanical design]]'),
 'kratisi': ('[[Κομμωτήριο Γιάννης||Giannis Hair Salon]]', 'https://expertease.eu/giannis_haircut/kratisi/', ''),
 'opsis': ('[[ΟΨΙΣ||OPSIS]]', 'https://expertease.eu/opsis/', '[[Πρόγραμμα σχεδίασης οχημάτων||Vehicle drawing software]]')}
def L(s, en): return re.sub(r'\[\[(.*?)\|\|(.*?)\]\]', lambda m: m[2 if en else 1], s, flags=re.S)
def part(k): return (R/f'src/_{k}.html').read_text().rstrip()
LW, LH = (round(float(x)) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', (R/'assets/sima/selidio-orizontio-anoixto.svg').read_text()).groups())
LOGO = lambda n, a: f'<img src="{a}sima/selidio-orizontio-{n}.svg" width="{LW}" height="{LH}" alt="">'

def ypografi():
    return part('ypografi').replace('{{ETOS}}', ETOS)
def fyllo(i, k, a):
    o, u, x = ERGA[k]
    return (f'<div class="fl fl-i" data-x="{x}"><picture><source media="(max-width:700px)" srcset="{a}erga/{k}-k.webp" width="800" height="1680"><img src="{a}erga/{k}-f.webp" width="2000" height="1125" loading="lazy" alt="[[Η ιστοσελίδα||The website]] {o}"></picture>'
            f'<a class="k k3 fl-n" href="{u}" target="_blank" rel="noopener">{o}{VL}</a></div>')
AGK = {'erga': 'erga', 'times': 'times', 'epikoinonia': 'epikoinonia'}   # ενότητες της αρχικής, όχι χωριστές σελίδες
def sx(pros, apo):   # σχετική διεύθυνση από φάκελο σε φάκελο
    if apo is None: return '/' + pros
    r = posixpath.relpath('/' + pros, '/' + apo); return './' if r == '.' else r + '/'
def url(k, en, apo):
    y = lambda x: SEL[x]['en' if en and 'en' in SEL[x] else 'el'][0]
    if k in AGK: return ('' if apo == y('arxiki') else sx(y('arxiki'), apo)) + '#' + AGK[k]
    return sx(y(k), apo)
def faq(k): return ''.join(f'<details name="faq"><summary>{q}</summary><p>{w}</p></details>' for q, w in FAQ[k])
def adeio(s): return re.sub(r'<[^>]+>', '', s).replace('&nbsp;', ' ')

ORG = {'@type': ['Organization', 'ProfessionalService'], '@id': DOM+'/#org', 'name': 'Selidio', 'alternateName': ['Σελίδιο', 'Selidio Designs'], 'url': DOM+'/', 'logo': DOM+'/assets/sima/app-512.png', 'image': DOM+'/assets/og.jpg', 'telephone': TIL, 'email': EMAIL, 'sameAs': [INSTA],
       'knowsLanguage': ['el', 'en'], 'areaServed': [{'@type': 'Country', 'name': 'Ελλάδα'}, {'@type': 'Country', 'name': 'Κύπρος'}, {'@type': 'Place', 'name': 'Ευρωπαϊκή Ένωση'}], 'address': {'@type': 'PostalAddress', 'addressLocality': 'Αθήνα', 'addressCountry': 'GR'}}
def ld(k, en, tit, per, p, src):
    u = DOM+'/'+p; g = [ORG, {'@type': 'WebSite', '@id': DOM+'/#site', 'url': DOM+'/', 'name': 'Selidio', 'inLanguage': ['el', 'en'], 'publisher': {'@id': DOM+'/#org'}},
        {'@type': 'WebPage', '@id': u+'#page', 'url': u, 'name': tit, 'description': per, 'inLanguage': 'en' if en else 'el', 'isPartOf': {'@id': DOM+'/#site'}, 'about': {'@id': DOM+'/#org'}}]
    sv = SEL[k].get('sv')
    if sv: g.append({'@type': 'Service', '@id': u+'#service', 'name': L(sv, en), 'provider': {'@id': DOM+'/#org'}, 'areaServed': ORG['areaServed'], 'url': u,
        **({'offers': [{'@type': 'Offer', 'name': L(n, en), 'priceCurrency': 'EUR', 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': t, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': False}} for n, t in (('Landing page', '250'), ('[[Ιστοσελίδα||Website]]', '450'), ('[[Ανάλυση και αναβάθμιση SEO||SEO analysis and upgrade]]', '300'))]} if k == 'arxiki' else {})})
    if '{{FAQ' in src: g.append({'@type': 'FAQPage', '@id': u+'#faq', 'inLanguage': 'en' if en else 'el', 'mainEntity': [{'@type': 'Question', 'name': adeio(L(q, en)), 'acceptedAnswer': {'@type': 'Answer', 'text': adeio(L(w, en))}} for q, w in FAQ[re.search(r'\{\{FAQ:(\w+)', src)[1]]]})
    if k != 'arxiki':
        c = [('Selidio', DOM+('/en/' if en else '/'))] + ([(SEL[SEL[k]['pa']]['en' if en else 'el'][3], DOM+'/'+SEL[SEL[k]['pa']]['en' if en else 'el'][0])] if 'pa' in SEL[k] else []) + [(SEL[k]['en' if en else 'el'][3], u)]
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n+1, 'name': x, 'item': y} for n, (x, y) in enumerate(c)]})
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False)

def keim(k):
    s = (R/f"src/{SEL[k].get('src', k)}.html").read_text(); v = SEL[k].get('v')
    s = s.replace('{{K}}', k)
    if v: s = s.replace('{{H}}', v['H']).replace('{{LD}}', v['LD']).replace('{{ER}}', v['ER']).replace('{{H2}}', v['H2']).replace('{{LI}}', ''.join(f'<li><div>{x}<span>{y}</span></div></li>' for x, y in v['LI']))
    return s
EIK = json.loads((R/'src/_eik.json').read_text())
POI = [('Δικηγόροι', 'Lawyers', 'dikigoroi'), ('Μηχανικοί', 'Engineers', 'michanikoi'), ('Κομμωτήρια', 'Hair salons', 'kommotiria'), ('Ψυχολόγοι και coaches', 'Psychologists and coaches', 'psychologoi'), ('Σύμβουλοι', 'Consultants', None), ('Σχολεία', 'Schools', None)]
def poioi(en, ap):   # λωρίδα επαγγελμάτων· στα ελληνικά όσα έχουν σελίδα είναι σύνδεσμοι
    o = ''
    for n, (el, ag, k) in enumerate(POI):
        x = EIK.get('Coaches' if k == 'psychologoi' else el); t = f'{x}<h3>{ag if en else el}{VL if k and not en else ""}</h3>'
        o += f'<li data-r style="--i:{n}">' + (f'<a href="{url(k, en, ap)}">{t}</a>' if k and not en else f'<div>{t}</div>') + '</li>'
    return f'<ul class="poi">{o}</ul>'
# PageSpeed Insights, κινητό, ζωντανές σελίδες (29/12/2026)· αλλάζουν μόνο με νέα μέτρηση
METR = json.loads((R/'src/_metriseis.json').read_text())
def metr():
    r = 45; per = 2*3.14159265*r
    dl = lambda n, i: f'<div class="dl" style="--v:{n/100};--i:{i}"><svg viewBox="0 0 104 104" aria-hidden="true"><circle cx="52" cy="52" r="{r}"/><circle cx="52" cy="52" r="{r}" pathLength="1"/></svg><b>{n}</b></div>'
    E = {**ERGA, 'selidio': ('selidio.gr', '', '[[Η σελίδα που βλέπετε||The one you are on]]')}
    H = ('[[Ταχύτητα||Speed]]', '[[Προσβασιμότητα||Accessibility]]', '[[Τεχνικό SEO||Technical SEO]]')
    o = ''.join(f'<li data-r><h3>{E[k][0]}<small>{E[k][2]}</small></h3>' + ''.join(f'<div class="mt"><span>{H[i]}</span>{dl(n, i)}</div>' for i, n in enumerate(v)) + '</li>' for k, v in METR.items())
    return f'<section class="e" id="metriseis"><div class="w mw"><div class="ti" data-r><h2>[[Μετρημένες στο κινητό||Measured on a phone]]</h2><p class="l">[[Βαθμοί στα 100 από το PageSpeed Insights της Google, Δεκέμβριος 2026.||Scores out of 100 from Google PageSpeed Insights, December 2026.]]</p></div><ul class="me">{o}</ul></div></section>'
def syggenika(k, en, ap):   # «Δείτε και»: οι άλλες υπηρεσίες
    T = {'istoselides': '[[Από μία σελίδα ως πλήρη παρουσίαση||From one page to a full site]]', 'rantevou': '[[Κρατήσεις στη δική σας σελίδα||Bookings on your own site]]', 'seo': '[[Για να σας βρίσκουν||So that people find you]]', 'ananeosi': '[[Για ιστοσελίδα που πάλιωσε||For a website that has aged]]'}
    return '<nav class="e sg" aria-label="[[Άλλες υπηρεσίες||Other services]]"><div class="w">' + ''.join(f'<a href="{url(x, en, ap)}"><b>{SEL[x]["en" if en else "el"][3]}{VL}</b><span>{t}</span></a>' for x, t in T.items() if x not in (k, SEL[k].get('pa'))) + '</div></nav>'
def selida(k, en, vh):
    p, tit, per, nm = SEL[k]['en' if en else 'el']; ap = p if k != 'x404' else None; b = '../'*p.count('/') if k != 'x404' else '/'; a = b+'assets/'; v = '?v='+vh; src = keim(k)
    for _ in range(3): src = re.sub(r'\{\{>(\w+)\}\}', lambda m: part(m[1]), src)
    s = re.sub(r'\{\{FYLLA:([\w,]+)\}\}', lambda m: ''.join(fyllo(i, k, a) for i, k in enumerate(m[1].split(','))), src)
    s = re.sub(r'\{\{FAQ:(\w+)\}\}', lambda m: faq(m[1]), s).replace('{{POIOI}}', poioi(en, ap)).replace('{{MET}}', metr()).replace('{{SXE}}', syggenika(k, en, ap))
    s = re.sub(r'\{\{SEL:(\w+)\}\}', lambda m: ' selected' if m[1] == k else '', s)
    s = s.replace('{{COOK}}', '[[Αν το επιτρέψετε, το Google Analytics βάζει cookies για να μετρά ποιες σελίδες διαβάζονται. Χωρίς την άδειά σας δεν φορτώνει. <button class="k k2" type="button" data-cc-reset>Αλλαγή επιλογής</button>||If you allow it, Google Analytics sets cookies to count which pages are read. Without your permission it does not load. <button class="k k2" type="button" data-cc-reset>Change your choice</button>]]' if GA_ID else '[[Η ιστοσελίδα δεν χρησιμοποιεί cookies.||This website does not use cookies.]]')
    if k not in ('arxiki', 'x404'):
        psi = f'<nav class="psi" aria-label="[[Διαδρομή||Breadcrumb]]"><a href="{url("arxiki", en, ap)}">[[Αρχική||Home]]</a><span aria-hidden="true">/</span>' + (f'<a href="{{{{u:{SEL[k]["pa"]}}}}}">{SEL[SEL[k]["pa"]]["en" if en else "el"][3]}</a><span aria-hidden="true">/</span>' if 'pa' in SEL[k] else '') + f'<span aria-current="page">{nm}</span></nav>'
        s = s.replace('{{PSI}}', psi)
    NAV = ('istoselides', 'rantevou', 'seo', 'ananeosi', 'erga', 'times')
    Q = ' aria-current="page"'
    ON = {'erga': '[[Έργα||Work]]', 'times': '[[Τιμές||Pricing]]'}
    li = lambda x: f'<a href="{url(x, en, ap)}"{Q if x==k else ""}>{L(ON[x], en) if x in ON else SEL[x]["en" if en else "el"][3]}</a>'
    al = ('en' in SEL[k]) if not en else True
    ge = url(k, not en, ap) if al and k != 'x404' else url('arxiki', not en, ap); gx = 'el' if en else 'en'
    ypo = lambda x: li(x) if en or x != 'istoselides' else f'<div class="ypo">{li(x)}<div class="ypo-l">{"".join(li(y) for y in EPAG)}</div></div>'
    nav = ''.join(ypo(x) for x in NAV) + f'<a class="gl lang-btn" data-lang="{gx}" href="{ge}" lang="{gx}" hreflang="{gx}">{"Ελληνικά" if en else "English"}</a>'
    fo = url('epikoinonia', en, ap)
    ft = lambda t, ks: f'<div><ul aria-label="{t}">' + ''.join(f'<li>{li(x)}</li>' for x in ks if x in SEL and (not en or 'en' in SEL[x])) + '</ul></div>'
    foot = (f'<footer><div class="w"><div class="st"><a class="sima" href="{url("arxiki", en, ap)}" aria-label="Selidio">{LOGO("skouro", a)}</a><p>[[Αθήνα, με εξυπηρέτηση πανελλαδικά και ΕΕ||Athens, serving Greece and the EU]]</p><a class="ins" href="{INSTA}" target="_blank" rel="me noopener">{INS}Instagram</a>{li("aporrito")}</div>'
            + ft('[[Υπηρεσίες||Services]]', NAV[:4]) + ('' if en else ft('Ανά επάγγελμα', EPAG)) + f'</div>{ypografi()}</footer>')
    s = L(s.replace('{{vl}}', VL) + '\x00' + foot, en)
    s = s.replace('{{u:epikoinonia#}}', '#epikoinonia' if 'id="epikoinonia"' in s else fo)
    s = re.sub(r'\{\{u:([\w-]+)\}\}', lambda m: url(m[1], en, ap), s).replace('{{a}}', a).replace('{{b}}', b).replace('{{EXEC}}', EXEC).replace('{{KEY}}', KEY).replace('{{EMAIL}}', EMAIL)
    main, foot = s.split('\x00')
    if 'href="#' in main and '<use' in main: main += part('svg')
    assert not re.search(r'\{\{|\[\[|\|\|', main+foot), (k, en, re.search(r'.{40}(\{\{|\[\[|\|\|).{40}', main+foot)[0])
    can = DOM+'/'+p; hl = ''
    if 'en' in SEL[k] and k != 'x404': hl = ''.join(f'<link rel="alternate" hreflang="{x}" href="{DOM}/{SEL[k][y][0]}">' for x, y in (('el', 'el'), ('en', 'en'), ('x-default', 'el')))
    bi = 'class="bi' in main
    cc = L('<div class="cc" role="dialog" aria-label="Cookies" hidden><p>[[Χρησιμοποιούμε cookies του Google Analytics μόνο αν το επιτρέψετε, για να βλέπουμε ποιες σελίδες διαβάζονται.||We use Google Analytics cookies only if you allow it, to see which pages are read.]] <a href="'+url('aporrito', en, ap)+'#cookies">[[Περισσότερα||More]]</a></p><div><button class="k k2" type="button" data-cc="oxi">[[Απόρριψη||Decline]]</button><button class="k k2" type="button" data-cc="nai">[[Αποδοχή||Accept]]</button></div></div>', en) if GA_ID and 'aporrito' in SEL else ''
    robots = 'noindex' if PRO or k == 'x404' else 'max-image-preview:large'
    return f'''<!DOCTYPE html>
<html lang="{'en' if en else 'el'}"{f' data-ga="{GA_ID}"' if GA_ID else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit)}</title><meta name="description" content="{e(per)}">
<meta name="robots" content="{robots}">{f'<link rel="canonical" href="{can}">' if k != 'x404' else ''}{hl if k != 'x404' else ''}
<meta name="theme-color" content="#0b1a45"><link rel="icon" href="{a}sima/favicon.svg" type="image/svg+xml"><link rel="icon" href="{a}sima/favicon-48.png" sizes="48x48"><link rel="apple-touch-icon" href="{a}sima/app-180.png">{f'<meta name="google-site-verification" content="{GSC}">' if GSC else ''}
<meta property="og:type" content="website"><meta property="og:locale" content="{'en_GB' if en else 'el_GR'}"><meta property="og:site_name" content="Selidio"><meta property="og:url" content="{can}"><meta property="og:title" content="{e(tit)}"><meta property="og:description" content="{e(per)}"><meta property="og:image" content="{DOM}/assets/og{'-en' if en else ''}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{a}grammata/manrope-greek-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{a}grammata/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}selidio.css{v}"><link rel="stylesheet" href="{a}selidio-credit.css{v}">
<script>(function(r){{r.className=matchMedia('(prefers-reduced-motion:reduce)').matches?'js':'js kin';setTimeout(function(){{if(!r.classList.contains('is-ok'))r.className=''}},3500)}})(document.documentElement)</script>
<script type="application/ld+json">{ld(k, en, tit, per, p, src)}</script></head><body>
<a class="skip skip-link" href="#kyrio">{'Skip to content' if en else 'Μετάβαση στο περιεχόμενο'}</a>
<header class="kef"><div class="w"><a class="sima" href="{url('arxiki', en, ap)}" aria-label="Selidio">{LOGO('skouro', a)}</a>
<button class="men" id="hamburger" type="button" aria-label="{'Menu' if en else 'Μενού'}" data-a="{'Menu' if en else 'Μενού'}" data-b="{'Close menu' if en else 'Κλείσιμο μενού'}" aria-expanded="false" aria-controls="navLinks"><svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 9h18"/><path d="M4 17h18"/></svg></button>
<nav id="navLinks" aria-label="{'Main menu' if en else 'Κύριο μενού'}">{nav}<a class="k k1" href="{fo}">{'Contact' if en else 'Επικοινωνία'}</a></nav></div></header>
<main id="kyrio">{main}</main>
{foot}{cc}
{'<script src="'+a+'fylla.js'+v+'" defer></script>' if bi else ''}<script src="{a}selidio.js{v}" defer></script>{'<script src="'+a+'forma.js'+v+'" defer></script>' if 'clientContactForm' in main else ''}</body></html>'''

if S.exists(): shutil.rmtree(S)
S.mkdir(); shutil.copytree(R/'assets', S/'assets')
vh = hashlib.sha256(b''.join(f.read_bytes() for f in sorted((R/'assets').glob('*.[cj]s*')))).hexdigest()[:8]
urls = []
for k in SEL:
    for y in ('el', 'en'):
        if y not in SEL[k]: continue
        f = S/(SEL[k][y][0]+'index.html') if k != 'x404' else S/'404.html'
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(selida(k, y == 'en', vh), encoding='utf-8')
        if k != 'x404': urls.append((k, y))
(S/'robots.txt').write_text('User-agent: *\nDisallow: /\n' if PRO else f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
alt = lambda k: ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{DOM}/{SEL[k][x][0]}"/>' for x in ('el', 'en')) if 'en' in SEL[k] else ''
(S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(f'<url><loc>{DOM}/{SEL[k][y][0]}</loc>{alt(k)}</url>' for k, y in urls) + '\n</urlset>\n')
(S/'CNAME').write_text('selidio.gr\n'); (S/f'{IXN}.txt').write_text(IXN+'\n'); (S/'.nojekyll').write_text('')
print('_site:', len(urls), 'σελίδες', '(προεπισκόπηση)' if PRO else '')
