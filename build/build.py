#!/usr/bin/env python3
"""Selidio: γεννήτρια στατικού ιστότοπου. python3 build/build.py [--proepiskopisi] -> _site/
Κάθε src/<κλειδί>.html είναι δίγλωσσο: [[ελληνικά||English]]. {{>x}} = κομμάτι src/_x.html, {{u:κλειδί}} = σύνδεσμος."""
import re, sys, json, html, shutil, hashlib, pathlib, posixpath
from selides import SEL, FAQ, EPAG, DE, OMAD
from arthra import ARTHRA, COV
from keimena import KEIM
from texno import TEXNO, IAT, IATK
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
 'alexmundo': ('Alex Mundo', 'https://expertease.eu/alexmundo-v2/', '[[Γλύπτης και εικαστικός||Sculptor and artist]]'),
 'selidio': ('selidio.gr', 'https://selidio.gr/', '[[Κατασκευή ιστοσελίδων||Web design]]'),
 'opsis': ('[[ΟΨΙΣ||OPSIS]]', 'https://expertease.eu/opsis/', '[[Πρόγραμμα σχεδίασης οχημάτων||Vehicle drawing software]]')}
def L(s, en): return re.sub(r'\[\[(.*?)\|\|(.*?)\]\]', lambda m: m[2 if en else 1], s, flags=re.S)
def part(k): return (R/f'src/_{k}.html').read_text().rstrip()
LW, LH = (round(float(x)) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', (R/'assets/sima/selidio-orizontio-anoixto.svg').read_text()).groups())
LOGO = lambda n, a: f'<img src="{a}sima/selidio-orizontio-{n}.svg" width="{LW}" height="{LH}" alt="">'

def ypografi():
    return part('ypografi').replace('{{ETOS}}', ETOS)
def dia(f):   # διαστάσεις webp (VP8) από την κεφαλίδα, χωρίς βιβλιοθήκη
    b = (R/f'assets/erga/{f}.webp').read_bytes(); assert b[12:16] == b'VP8 ', f
    return 'width="{}" height="{}"'.format(*(int.from_bytes(b[i:i+2], 'little') & 0x3fff for i in (26, 28)))
MPB = '<div class="mpb" aria-hidden="true"><i></i><i></i><i></i></div>'
def par(k, a, m=1):   # παράθυρο υπολογιστή· η σελίδα κυλά μέσα του. m: στο κινητό δείχνει την εκδοχή κινητού
    if k == 'iat': return f'<div class="zi-p">{MPB}<div class="zi-v">{IAT}</div></div>'
    return f'<div class="zi-p">{MPB}<div class="zi-v"><picture>' + (f'<source media="(max-width:700px)" srcset="{a}erga/{k}-kt.webp" {dia(k+"-kt")}>' if m else '') + f'<img src="{a}erga/{k}-t.webp" {dia(k+"-t")} loading="lazy" alt="[[Η ιστοσελίδα||The website]] {ERGA[k][0]}"></picture></div></div>'
def kin(k, a): return '<div class="kn-p" aria-hidden="true"><div class="zi-v">' + (IATK if k == 'iat' else f'<img src="{a}erga/{k}-kt.webp" {dia(k+"-kt")} loading="lazy" alt="">') + '</div></div>'
def deigma(k, a):
    if k == 'iat': return f'<li><div>{par(k, a)}</div></li>'
    return f'<li><a href="{ERGA[k][1]}" target="_blank" rel="noopener">{par(k, a)}</a></li>'
AGK = {'erga': 'erga', 'times': 'times', 'epikoinonia': 'epikoinonia'}   # ενότητες της αρχικής, όχι χωριστές σελίδες
def sx(pros, apo):   # σχετική διεύθυνση από φάκελο σε φάκελο
    if apo is None: return '/' + pros
    r = posixpath.relpath('/' + pros, '/' + apo); return './' if r == '.' else r + '/'
def url(k, en, apo):
    y = lambda x: SEL[x]['en' if en and 'en' in SEL[x] else 'el'][0]
    if k in AGK: return ('' if apo == y('arxiki') else sx(y('arxiki'), apo)) + '#' + AGK[k]
    return sx(y(k), apo)
def faq(k):   # έως 4: ανοιχτές κάρτες. Περισσότερες: δύο στήλες με κάρτες που ανοίγουν
    q = FAQ[k]
    if len(q) < 5: return f'<div class="fs fs{len(q)}">' + ''.join(f'<div data-r style="--i:{n}"><h3>{x}</h3><p>{y}</p></div>' for n, (x, y) in enumerate(q)) + '</div>'
    d = lambda xs: '<div>' + ''.join(f'<details name="faq"><summary>{x}</summary><p>{y}</p></details>' for x, y in xs) + '</div>'
    m = (len(q)+1)//2; return f'<div class="fq">{d(q[:m])}{d(q[m:])}</div>'
def keimeno(k): return '<section class="e kx-e"><div class="w kx kx' + str(len(KEIM[k])) + '">' + ''.join(f'<div data-r style="--i:{n%3}"><h3>{t}</h3>' + ''.join(f'<p>{x}</p>' for x in ps) + '</div>' for n, (t, ps) in enumerate(KEIM[k])) + '</div></section>'
def arthro(h):   # εισαγωγή, μετά κάθε ενότητα σε δική της κάρτα
    x = re.split(r'(?=<h2>)', h); return x[0], ''.join(f'<section>{y.strip()}</section>' for y in x[1:])
def adeio(s): return re.sub(r' ?<a .*?</a>|<[^>]+>', '', s).replace('&nbsp;', ' ')

ORG = {'@type': ['Organization', 'ProfessionalService'], '@id': DOM+'/#org', 'name': 'Selidio', 'alternateName': ['Σελίδιο', 'Selidio Designs'], 'url': DOM+'/', 'logo': DOM+'/assets/sima/app-512.png', 'image': DOM+'/assets/og.jpg', 'telephone': TIL, 'email': EMAIL, 'sameAs': [INSTA],
       'knowsLanguage': ['el', 'en'], 'areaServed': [{'@type': 'Country', 'name': 'Ελλάδα'}, {'@type': 'Country', 'name': 'Κύπρος'}, {'@type': 'Place', 'name': 'Ευρωπαϊκή Ένωση'}], 'address': {'@type': 'PostalAddress', 'addressLocality': 'Αθήνα', 'addressCountry': 'GR'}}
def ld(k, en, tit, per, p, src):
    u = DOM+'/'+p; g = [ORG, {'@type': 'WebSite', '@id': DOM+'/#site', 'url': DOM+'/', 'name': 'Selidio', 'inLanguage': ['el', 'en'], 'publisher': {'@id': DOM+'/#org'}},
        {'@type': 'WebPage', '@id': u+'#page', 'url': u, 'name': tit, 'description': per, 'inLanguage': 'en' if en else 'el', 'isPartOf': {'@id': DOM+'/#site'}, 'about': {'@id': DOM+'/#org'}}]
    sv = SEL[k].get('sv')
    if sv: g.append({'@type': 'Service', '@id': u+'#service', 'name': L(sv, en), 'provider': {'@id': DOM+'/#org'}, 'areaServed': ORG['areaServed'], 'url': u,
        **({'offers': [{'@type': 'Offer', 'name': L(n, en), 'priceCurrency': 'EUR', 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': t, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': False}} for n, t in (('Landing page', TIM['landing']), ('[[Πλήρης ιστοσελίδα||Full website]]', TIM['site']))]} if k == 'arxiki' else {})})
    if '{{FAQ' in src: g.append({'@type': 'FAQPage', '@id': u+'#faq', 'inLanguage': 'en' if en else 'el', 'mainEntity': [{'@type': 'Question', 'name': adeio(L(q, en)), 'acceptedAnswer': {'@type': 'Answer', 'text': adeio(L(w, en))}} for q, w in FAQ[re.search(r'\{\{FAQO?:(\w+)', src)[1]]]})
    if 'ar' in SEL[k]:
        z = ARTHRA[k]; g.append({'@type': 'Article', '@id': u+'#article', 'headline': z['t'], 'description': per, 'datePublished': z['dt'], 'dateModified': z['dt'], 'inLanguage': 'el', 'image': DOM+'/assets/og.jpg', 'author': {'@id': DOM+'/#org'}, 'publisher': {'@id': DOM+'/#org'}, 'mainEntityOfPage': {'@id': u+'#page'}})
    if k != 'arxiki':
        c = [('Selidio', DOM+('/en/' if en else '/'))] + ([(SEL[SEL[k]['pa']]['en' if en else 'el'][3], DOM+'/'+SEL[SEL[k]['pa']]['en' if en else 'el'][0])] if 'pa' in SEL[k] else []) + [(SEL[k]['en' if en else 'el'][3], u)]
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n+1, 'name': x, 'item': y} for n, (x, y) in enumerate(c)]})
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False)

MIN = 'Ιανουαρίου Φεβρουαρίου Μαρτίου Απριλίου Μαΐου Ιουνίου Ιουλίου Αυγούστου Σεπτεμβρίου Οκτωβρίου Νοεμβρίου Δεκεμβρίου'.split()
def imer(d): y, m, h = d.split('-'); return f'{int(h)} {MIN[int(m)-1]} {y}'
def keim(k):
    s = (R/f"src/{SEL[k].get('src', k)}.html").read_text(); v = SEL[k].get('v')
    s = s.replace('{{K}}', k)
    if 'ar' in SEL[k]: z = ARTHRA[k]; s = s.replace('{{H}}', z['t']).replace('{{DTG}}', imer(z['dt'])).replace('{{DT}}', z['dt']).replace('{{COV}}', COV[k]).replace('{{EIS}}', arthro(z['s'])[0]).replace('{{SOMA}}', arthro(z['s'])[1])
    if v: s = s.replace('{{H}}', v['H']).replace('{{LD}}', v['LD']).replace('{{DEZ}}', '{{ZI1:'+v['ER']+'}}').replace('{{DE}}', DE[k]).replace('{{ER}}', v['ER']).replace('w du">', 'w du li4">' if len(v['LI']) == 4 else 'w du">', 1).replace('{{LI}}', ''.join(f'<li><div>{x}<span>{y}</span></div></li>' for x, y in v['LI']))
    return s
EIK = json.loads((R/'src/_eik.json').read_text())
# επαγγέλματα: κλειδί σχεδίου, εικονίδιο γραμμής, κείμενο
EIK['Ιατρεία'] = '<svg viewBox="0 0 120 96" aria-hidden="true"><path class="fa" d="M22 34h76v52H22z"/><path class="so" d="M44 14h32v20H44z"/><path d="M22 86V34h22V14h32v20h22v52M14 86h92"/><path class="fg" d="M57 18h6v5h5v6h-5v5h-6v-5h-5v-6h5z"/><path class="okk" d="M52 86V66h16v20M60 66v20"/><path class="th" d="M30 44h10v10H30zM80 44h10v10H80zM30 64h10v10H30zM80 64h10v10H80zM55 44h10v10H55z"/></svg>'
ik = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
EPL = [
 ('dikigoroi', '[[Δικηγόροι||Lawyers]]', 'Δικηγόροι', ik('<path d="M12 4v16M7 20h10M5 7h14M5 7l-3 7h6zM19 7l-3 7h6z"/>'), '[[Σελίδα για κάθε τομέα δικαίου, ραντεβού στο γραφείο ή με βιντεοκλήση, αγγλικά.||A page for each area of law, appointments in person or by video call, English.]]'),
 ('michanikoi', '[[Μηχανικοί||Engineers]]', 'Μηχανικοί', ik('<path d="M3 20L20 3v17zM9 20v-2M13 20v-2M17 20v-2M16 12v4h-4z"/>'), '[[Σελίδα για κάθε υπηρεσία, δικαιολογητικά, έργα με φωτογραφίες, φόρμα για προσφορά.||A page for each service, required documents, project photos, a quote form.]]'),
 ('kommotiria', '[[Κομμωτήρια||Hair salons]]', 'Κομμωτήρια', ik('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4L8.200 15.900M14.500 14.500L20 20M8.200 8.100L12 12"/>'), '[[Ραντεβού ανά κομμωτή, τιμοκατάλογος, φωτογραφίες.||Booking by stylist, price list, photos.]]'),
 ('iatreia', '[[Ιατρεία||Medical practices]]', 'Ιατρεία', ik('<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>'), '[[Online ραντεβού, σελίδα για κάθε εξέταση ή θεραπεία, ωράριο.||Online booking, a page for each examination or treatment, opening hours.]]'),
 ('psychologoi', '[[Ψυχολόγοι και coaches||Psychologists and coaches]]', 'Coaches', ik('<path d="M4 5h16v11H10l-5 4v-4H4zM8 9h8M8 12h5"/>'), '[[Παρουσίαση, θέματα, κράτηση συνεδριών από κοντά ή online.||Your approach, topics, session booking in person or online.]]'),
 ('symvouloi', '[[Σύμβουλοι||Consultants]]', 'Σύμβουλοι', ik('<path d="M4 4v16h16M8 16v-4M12 16V8M16 16v-6M20 16V5"/>'), '[[Σελίδα για κάθε υπηρεσία, κλάδοι πελατών, ομάδα, φόρμα για προσφορά.||A page for each service, client sectors, team, a quote form.]]'),
 ('sxoleia', '[[Σχολεία||Schools]]', 'Σχολεία', ik('<path d="M2 9l10-5 10 5-10 5zM6 11.500V16c3 2.500 9 2.500 12 0v-4.500M22 9v6"/>'), '[[Ανακοινώσεις, αρχείο ανά σχολικό έτος, προσβασιμότητα.||Announcements, an archive by school year, accessibility.]]')]
EPX = {   # δείγμα, χρώμα πάνελ, τρία σημεία
 'dikigoroi': ('nakou', '#f6eedd', ('[[Σελίδα για κάθε τομέα δικαίου||A page for each area of law]]', '[[Ραντεβού στο γραφείο ή με βιντεοκλήση||Appointments in person or by video call]]', '[[Ελληνικά και αγγλικά||Greek and English]]')),
 'michanikoi': ('liapis', '#e9edf6', ('[[Σελίδα για κάθε υπηρεσία||A page for each service]]', '[[Δικαιολογητικά και διαδικασία||Documents and process]]', '[[Έργα με φωτογραφίες||Projects with photos]]')),
 'kommotiria': ('giannis', '#f9ecd6', ('[[Online ραντεβού ανά κομμωτή||Online booking by stylist]]', '[[Τιμοκατάλογος με διάρκεια||Price list with duration]]', '[[Φωτογραφίες από δουλειές||Photos of your work]]')),
 'iatreia': ('iat', '#dcf3f1', ('[[Online ραντεβού με επιβεβαίωση||Online booking with confirmation]]', '[[Σελίδα για κάθε εξέταση||A page for each examination]]', '[[Ωράριο, χάρτης, ασφαλιστικοί φορείς||Opening hours, map, insurance]]')),
 'psychologoi': ('moundo', '#e9eee0', ('[[Παρουσίαση σε απλή γλώσσα||Your approach in plain language]]', '[[Σελίδα για κάθε θέμα||A page for each topic]]', '[[Κράτηση συνεδριών||Session booking]]')),
 'symvouloi': ('malliaris', '#ffebe1', ('[[Σελίδα για κάθε υπηρεσία||A page for each service]]', '[[Κλάδοι πελατών||Client sectors]]', '[[Φόρμα για προσφορά||Quote form]]')),
 'sxoleia': ('polichnis', '#e0f0ff', ('[[Ανακοινώσεις από το προσωπικό||Announcements posted by staff]]', '[[Αρχείο ανά σχολικό έτος||Archive by school year]]', '[[Προσβασιμότητα||Accessibility]]'))}
def karteles(en, ap, a):
    TK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.500l3.400 3.400L13 5"/></svg>'
    kt = ''.join(f'<button type="button" role="tab" id="ek-{k}" aria-controls="ep-{k}" aria-selected="{"true" if n == 0 else "false"}"{"" if n == 0 else " tabindex=-1"}>{i}{t}</button>' for n, (k, t, _, i, _) in enumerate(EPL))
    pn = ''.join(f'<div class="ep-p{" on" if n == 0 else ""}" role="tabpanel" id="ep-{k}" aria-labelledby="ek-{k}" style="--c:{EPX[k][1]}"><div class="ep-k"><h3>{t}</h3><ul>' + ''.join(f'<li>{TK}{x}</li>' for x in EPX[k][2]) + '</ul>' + ('' if en else f'<a class="k k1" href="{url(k, en, ap)}">{dict(KTS)[k]}</a>') + f'</div><div class="ep-o">{par(EPX[k][0], a, 0)}{kin(EPX[k][0], a)}</div></div>' for n, (k, t, _, _, _) in enumerate(EPL))
    return f'<div class="ep"><div class="ep-t" role="tablist" aria-label="[[Επαγγέλματα||Professions]]">{kt}</div><div class="ep-w"><div class="ep-g">{pn}</div><span class="ep-x" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 11.500V5.200a1.600 1.600 0 0 1 3.200 0v5.300l4.900 1a2.200 2.200 0 0 1 1.800 2.500l-.6 4a3.400 3.400 0 0 1-3.400 3h-2.600a3.400 3.400 0 0 1-2.700-1.300L5.500 14.800a1.500 1.500 0 0 1 2.200-2z"/></svg></span></div><div class="ep-d" aria-hidden="true">{'<i></i>'*pn.count('role="tabpanel"')}</div></div>'
# τιμές χωρίς ΦΠΑ (εντολή 29/12/2026). Μία πηγή: υπολογιστής, σύνολα, δομημένα δεδομένα
# Εορταστικές προσφορές, χωρίς ημερομηνία λήξης (εντολή 29/12/2026). Όταν τελειώσουν: GIO = False, και μπαίνουν οι κανονικές τιμές
KAN = {'landing': 340, 'site': 550, 'rantevou': 230, 'diax': 290, 'seo': 340}
EOR = {'landing': 250, 'site': 450, 'rantevou': 150, 'diax': 200, 'seo': 250}
GIO = '--kanonikes' not in sys.argv
TIM = EOR if GIO else KAN
SKO = '<svg class="sko" viewBox="0 0 120 96" aria-hidden="true"><path fill="#d8202f" d="M16 72C18 34 44 8 74 12c16 2 28 16 32 34l-14 4c-2-8-6-13-11-14 7 10 10 22 10 36z"/><path fill="#a91422" d="M81 36c7 10 10 22 10 36H70c4-14 4-26-2-38 5-1 9 0 13 2z"/><rect x="8" y="66" width="92" height="22" rx="11" fill="#fff"/><path fill="#dfe8f8" d="M12 80c20 5 64 5 84 0-2 5-6 8-10 8H20c-4 0-7-3-8-8z"/><circle cx="101" cy="52" r="12" fill="#fff"/><path fill="#dfe8f8" d="M91 57c6 5 14 5 21-1-2 5-6 8-11 8s-8-3-10-7z"/></svg>'
eu = lambda n, pl='': f'[[{pl}{n}&nbsp;€||{pl}€{n}]]'
meta_ = lambda k, pl='': '<small class="mt">[[Προσφορά||Offer]]</small>' if GIO else ''
def giorti(): return f'<p class="gio">{SKO}<span><b>[[Εορταστικές προσφορές||Holiday offers]]</b></span></p>' if GIO else ''
PAK = [('landing', 'Landing page', '[[Μία σελίδα με τα βασικά.||One page with the essentials.]]', ('[[Υπηρεσία, φωτογραφίες, στοιχεία||Service, photos, details]]', '[[Φόρμα επικοινωνίας||Contact form]]', '[[Σχεδίαση από την αρχή, για υπολογιστή και κινητό||Designed from scratch, for computers and phones]]', '[[Δήλωση στη Google και στο Bing||Submitted to Google and Bing]]')),
 ('site', '[[Πλήρης ιστοσελίδα||Full website]]', '[[Όσα έχει η landing page, με υποσελίδες.||Everything in the landing page, plus subpages.]]', ('[[Σελίδα για κάθε υπηρεσία||A page for each service]]', '[[Έργα με φωτογραφίες||Past work with photos]]', '[[Σελίδα εταιρείας||About page]]', '[[Επικοινωνία με χάρτη και ωράριο||Contact with map and opening hours]]'))]
PRS = [('rantevou', '[[Online ραντεβού||Online booking]]', '[[Φόρμα κράτησης, email επιβεβαίωσης και σύνδεση με το Google Calendar.||Booking form, confirmation emails and Google Calendar.]]', '<a href="{{u:rantevou}}">[[Λειτουργίες||Features]]</a>'),
 ('diax', '[[Πίνακας διαχείρισης||Management panel]]', '[[Αλλαγή κειμένων, τιμών και φωτογραφιών και ανάρτηση νέων, από υπολογιστή ή κινητό.||Change text, prices and photos and post news, from a computer or a phone.]]', ''),
 ('seo', '[[SEO και GEO||SEO and GEO]]', '[[Έρευνα αναζητήσεων, έλεγχος ανταγωνισμού, κείμενα και τίτλοι ανά υπηρεσία, δομημένα δεδομένα.||Search research, competitor check, text and titles for each service, structured data.]]', '<a href="{{u:seo}}">[[Περιγραφή||Description]]</a>')]
def paketa():
    TK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.500l3.400 3.400L13 5"/></svg>'; F = '<i>[[+ ΦΠΑ||+ VAT]]</i>'
    tm = lambda k, pl='': f'<p class="pk-t"><b>{eu(TIM[k], pl)}</b>{F}{meta_(k, pl)}</p>'
    return ('<div class="pk">' + ''.join(f'<div class="pk-v" data-r style="--i:{n}">{SKO if GIO else ""}<h3>{t}</h3><p>{w}</p>{tm(k)}<ul>' + ''.join(f'<li>{TK}{x}</li>' for x in xs) + '</ul></div>' for n, (k, t, w, xs) in enumerate(PAK))
      + '</div><h3 class="pk-h" data-r>[[Προσθήκες||Extras]]</h3><div class="pk pk3">' + ''.join(f'<div data-r style="--i:{n}"><h4>{t}</h4>{tm(k, "+")}<p>{w} {a}</p></div>' for n, (k, t, w, a) in enumerate(PRS)) + '</div>')
def ypologistis():
    F = '<i>[[+ ΦΠΑ||+ VAT]]</i>'
    b = lambda k, t, w, c: f'<label><input type="radio" name="yp-b" value="{TIM[k]}" data-t="{t}"{" checked" if c else ""}><span><b>{t}</b><small>{w}</small></span><em>{eu(TIM[k])}{F}{meta_(k)}</em></label>'
    x = lambda k, t, w: f'<label><input type="checkbox" value="{TIM[k]}" data-t="{t}"><span><b>{t}</b><small>{w}</small></span><em>{eu(TIM[k], "+")}{F}{meta_(k, "+")}</em></label>'
    s0 = TIM['site']
    return (giorti() + '<div class="yp-k"><div class="yp-e"><fieldset><legend>[[Ιστοσελίδα||Website]]</legend>'
      + b('landing', 'Landing page', '[[Μία σελίδα με τα βασικά||One page with the essentials]]', 0) + b('site', '[[Πλήρης ιστοσελίδα||Full website]]', '[[Με υποσελίδες για υπηρεσίες και έργα||With subpages for services and work]]', 1)
      + '</fieldset><fieldset><legend>[[Προσθήκες||Extras]]</legend>'
      + x('rantevou', '[[Online ραντεβού||Online booking]]', '[[Κρατήσεις και Google Calendar||Bookings and Google Calendar]]') + x('diax', '[[Πίνακας διαχείρισης||Management panel]]', '[[Αλλαγές από εσάς||Changes made by you]]') + x('seo', '[[SEO και GEO||SEO and GEO]]', '[[Για Google και ChatGPT||For Google and ChatGPT]]')
      + f'</fieldset></div><div class="yp-s">{SKO if GIO else ""}<p class="yp-t">[[Σύνολο||Total]]</p><p class="yp-n" role="status" aria-live="polite"><small>[[από||from]]</small><b data-sy>{eu(s0)}</b><span>[[+ ΦΠΑ||+ VAT]]</span></p>'
      + '<ul><li>[[Φιλοξενία||Hosting]]<b>[[0&nbsp;€||€0]]</b></li><li>[[Μηνιαίο κόστος||Monthly cost]]<b>[[0&nbsp;€||€0]]</b></li><li>[[Ετήσιο κόστος||Yearly cost]]<b>[[0&nbsp;€||€0]]</b></li></ul><p class="yp-d">[[Λύσεις για δωρεάν φιλοξενία. Πληρώνετε μόνο το όνομα της ιστοσελίδας (domain).||Free hosting options. You only pay for your domain name.]]</p><a class="k k1" href="#epikoinonia" data-yp="[[Από τον υπολογιστή κόστους||From the cost calculator]]">[[Αποστολή επιλογών||Send my choices]]</a></div></div>')
KTS = [('landing', 'Κατασκευή landing page'), ('dikigoroi', 'Κατασκευή ιστοσελίδας για δικηγόρους'), ('michanikoi', 'Κατασκευή ιστοσελίδας για μηχανικούς'), ('kommotiria', 'Κατασκευή ιστοσελίδας για κομμωτήρια'), ('iatreia', 'Κατασκευή ιστοσελίδας για ιατρεία'), ('psychologoi', 'Κατασκευή ιστοσελίδας για ψυχολόγους'), ('symvouloi', 'Κατασκευή ιστοσελίδας για συμβούλους'), ('sxoleia', 'Κατασκευή ιστοσελίδας για σχολεία')]
NXR = {'emfanisi': ('#dbe7ff', '#a9ccff', ''), 'chatgpt': ('#0b6573', '#1c9fd0', '#fff'), 'yliko': ('#fbe3a4', '#ffab7d', '')}   # φόντο και χρώμα κειμένου ανά άρθρο
def nea(ks, ap, h='h3', kl='nl'):
    f = lambda k: ''.join(f'--{n}:{v};' for n, v in zip(('c1', 'c2', 'tc'), NXR[k]) if v)
    return f'<ul class="{kl}">' + ''.join(f'<li><a class="nk-a" style="{f(k)}" href="{url(k, False, ap)}"><div><{h}>{ARTHRA[k]["t"]}</{h}><p>{ARTHRA[k]["x"]}</p><span class="dv">Ανάγνωση{VL}</span></div><span class="ex">{COV[k].replace("xMidYMid slice", "xMidYMid meet")}</span></a></li>' for k in ks) + '</ul>'
def karouzel(ap):
    b = lambda n, p: f'<button type="button" aria-label="{n}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="{p}"/></svg></button>'
    ks = list(ARTHRA)
    return f'<section class="e" id="nea"><div class="w ti" data-r><h2>Νέα</h2></div>{nea(ks, ap, kl="nc")}<div class="nb-k">{b("Προηγούμενο άρθρο", "M10 3L5 8l5 5")}' + ''.join(f'<i{" class=on" if n == 0 else ""}></i>' for n in range(len(ks))) + f'{b("Επόμενο άρθρο", "M6 3l5 5-5 5")}</div></section>'
def omades(): return ''.join(f'<div class="eo"><h2>{t}</h2><div>' + ''.join(f'<details name="faq"><summary>{q}</summary><p>{w}</p></details>' for q, w in xs) + '</div></div>' for t, xs in OMAD)
def selida(k, en, vh):
    p, tit, per, nm = SEL[k]['en' if en else 'el']; per = per.replace('@L', str(TIM['landing'])).replace('@S', str(TIM['site'])); ap = p if k != 'x404' else None; b = '../'*p.count('/') if k != 'x404' else '/'; a = b+'assets/'; v = '?v='+vh; src = keim(k)
    for _ in range(3): src = re.sub(r'\{\{>(\w+)\}\}', lambda m: part(m[1]), src)
    s = re.sub(r'\{\{ZI:([\w,]+)\}\}', lambda m: '<ul class="zi zp">' + ''.join(deigma(x, a) for x in m[1].split(',')) + '</ul>', src)
    s = re.sub(r'\{\{ZI1:(\w+)\}\}', lambda m: deigma(m[1], a), s)
    if '{{SXED}}' in s: s = s.replace('{{SXED}}', EIK[next(x[2] for x in EPL if x[0] == k)].replace('<svg ', '<svg class="on" ', 1))
    s = re.sub(r'\{\{FAQ:(\w+)\}\}', lambda m: faq(m[1]), s).replace('{{YPK}}', ypologistis()).replace('{{PAK}}', paketa()).replace('{{EPK}}', karteles(en, ap, a)).replace('{{TED}}', TEXNO).replace('{{NEAL}}', nea(list(ARTHRA), ap, 'h2')).replace('{{KEIM}}', keimeno(k) if k in KEIM else '')
    s = s.replace('{{NEA3}}', '' if en else karouzel(ap)).replace('{{FAQO:erotiseis}}', omades() if k == 'erotiseis' else '')
    s = re.sub(r'\{\{SEL:(\w+)\}\}', lambda m: ' selected' if m[1] == k else '', s)
    s = s.replace('{{COOK}}', '[[Αν το επιτρέψετε, το Google Analytics βάζει cookies για να μετρά ποιες σελίδες διαβάζονται. Χωρίς την άδειά σας δεν φορτώνει. <button class="k k2" type="button" data-cc-reset>Αλλαγή επιλογής</button>||If you allow it, Google Analytics sets cookies to count which pages are read. Without your permission it does not load. <button class="k k2" type="button" data-cc-reset>Change your choice</button>]]' if GA_ID else '[[Η ιστοσελίδα δεν χρησιμοποιεί cookies.||This website does not use cookies.]]')
    if k not in ('arxiki', 'x404'):
        psi = f'<nav class="psi" aria-label="[[Διαδρομή||Breadcrumb]]"><a href="{url("arxiki", en, ap)}">[[Αρχική||Home]]</a><span aria-hidden="true">/</span>' + (f'<a href="{{{{u:{SEL[k]["pa"]}}}}}">{SEL[SEL[k]["pa"]]["en" if en else "el"][3]}</a><span aria-hidden="true">/</span>' if 'pa' in SEL[k] else '') + f'<span aria-current="page">{nm}</span></nav>'
        s = s.replace('{{PSI}}', psi)
    YPI = ('landing', 'ananeosi', 'seo', 'rantevou')
    Q = ' aria-current="page"'
    ON = {'erga': '[[Δείγματα||Our work]]', 'times': '[[Τιμές||Pricing]]'}
    li = lambda x: f'<a href="{url(x, en, ap)}"{Q if x==k else ""}>{L(ON[x], en) if x in ON else SEL[x]["en" if en else "el"][3]}</a>'
    al = ('en' in SEL[k]) if not en else True
    ge = url(k, not en, ap) if al and k != 'x404' else url('arxiki', not en, ap)
    ypo = lambda t, ks: f'<div class="ypo"><button type="button" aria-expanded="false">{t}<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.500l5 5 5-5"/></svg></button><div class="ypo-l">{"".join(li(y) for y in ks)}</div></div>'
    nav = li('erga') + ypo('Services' if en else 'Υπηρεσίες', YPI) + ('' if en else ypo('Επαγγέλματα', EPAG)) + li('kostos') + ('' if en else ypo('Νέα', ('nea', *ARTHRA)).replace('>Νέα</a>', '>Όλα τα νέα</a>')) + ypo('Company' if en else 'Εταιρεία', ('etaireia', 'technognosia', 'erotiseis')) + f'<a class="k k1" href="{url("epikoinonia", en, ap)}">{"Contact" if en else "Επικοινωνία"}</a>'
    gm = lambda x, t, m: f'<a class="lang-btn" data-lang="{x}" href="{ge}" lang="{x}" hreflang="{x}" aria-label="{t}">{m}</a>' if (x == 'en') != en else f'<span aria-current="true" aria-label="{t}" role="img">{m}</span>'
    glo = f'<div class="glo" role="group" aria-label="{"Language" if en else "Γλώσσα"}">{gm("el", "Ελληνικά", "ΕΛ")}{gm("en", "English", "EN")}</div>'
    fo = url('epikoinonia', en, ap)
    ft = lambda t, ks: f'<div><h2>{t}</h2><ul>' + ''.join(f'<li>{li(x)}</li>' for x in ks if x in AGK or not en or 'en' in SEL[x]) + '</ul></div>'
    foot = (f'<footer><div class="w"><div class="st"><a class="sima" href="{url("arxiki", en, ap)}" aria-label="Selidio">{LOGO("anoixto", a)}</a><p>[[Αθήνα, με εξυπηρέτηση πανελλαδικά και ΕΕ||Athens, serving Greece and the EU]]</p><a class="ins" href="{INSTA}" target="_blank" rel="me noopener">{INS}Instagram</a></div>'
            + ft('[[Υπηρεσίες||Services]]', YPI) + ('' if en else ft('Επαγγέλματα', EPAG)) + ft('Selidio', ('erga', 'kostos', 'nea', 'erotiseis', 'technognosia', 'etaireia', 'aporrito')) + f'</div>{ypografi()}</footer>')
    foot = '<div class="mbk" role="region" aria-label="[[Γρήγορη επικοινωνία||Quick contact]]">' + part('kk') + '</div>' + foot
    s = L(s.replace('{{vl}}', VL) + '\x00' + foot, en)
    s = s.replace('{{u:epikoinonia#}}', '#epikoinonia' if 'id="epikoinonia"' in s else fo)
    s = re.sub(r'\{\{u:([\w-]+)\}\}', lambda m: url(m[1], en, ap), s).replace('{{a}}', a).replace('{{b}}', b).replace('{{EXEC}}', EXEC).replace('{{KEY}}', KEY).replace('{{EMAIL}}', EMAIL)
    main, foot = s.split('\x00')
    assert not re.search(r'\{\{|\[\[|\|\|', main+foot), (k, en, re.search(r'.{40}(\{\{|\[\[|\|\|).{40}', main+foot)[0])
    can = DOM+'/'+p; hl = ''
    if 'en' in SEL[k] and k != 'x404': hl = ''.join(f'<link rel="alternate" hreflang="{x}" href="{DOM}/{SEL[k][y][0]}">' for x, y in (('el', 'el'), ('en', 'en'), ('x-default', 'el')))
    cc = L('<div class="cc" role="dialog" aria-label="Cookies" hidden><p>[[Χρησιμοποιούμε cookies του Google Analytics μόνο αν το επιτρέψετε, για να βλέπουμε ποιες σελίδες διαβάζονται.||We use Google Analytics cookies only if you allow it, to see which pages are read.]] <a href="'+url('aporrito', en, ap)+'#cookies">[[Περισσότερα||More]]</a></p><div><button class="k k2" type="button" data-cc="oxi">[[Απόρριψη||Decline]]</button><button class="k k2" type="button" data-cc="nai">[[Αποδοχή||Accept]]</button></div></div>', en) if GA_ID and 'aporrito' in SEL else ''
    robots = 'noindex' if PRO or k == 'x404' else 'max-image-preview:large'
    return f'''<!DOCTYPE html>
<html lang="{'en' if en else 'el'}"{f' data-ga="{GA_ID}"' if GA_ID else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit)}</title><meta name="description" content="{e(per)}">
<meta name="robots" content="{robots}">{f'<link rel="canonical" href="{can}">' if k != 'x404' else ''}{hl if k != 'x404' else ''}
<meta name="theme-color" content="#ffffff"><link rel="icon" href="{a}sima/favicon.svg" type="image/svg+xml"><link rel="icon" href="{a}sima/favicon-48.png" sizes="48x48"><link rel="apple-touch-icon" href="{a}sima/app-180.png">{f'<meta name="google-site-verification" content="{GSC}">' if GSC else ''}
<meta property="og:type" content="website"><meta property="og:locale" content="{'en_GB' if en else 'el_GR'}"><meta property="og:site_name" content="Selidio"><meta property="og:url" content="{can}"><meta property="og:title" content="{e(tit)}"><meta property="og:description" content="{e(per)}"><meta property="og:image" content="{DOM}/assets/og{'-en' if en else ''}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{a}grammata/manrope-greek-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{a}grammata/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}selidio.css{v}"><link rel="stylesheet" href="{a}selidio-credit.css{v}">
<script>(function(r){{r.className=matchMedia('(prefers-reduced-motion:reduce)').matches?'js':'js kin';setTimeout(function(){{if(!r.classList.contains('is-ok'))r.className=''}},3500)}})(document.documentElement)</script>
<script type="application/ld+json">{ld(k, en, tit, per, p, src)}</script></head><body>
<a class="skip skip-link" href="#kyrio">{'Skip to content' if en else 'Μετάβαση στο περιεχόμενο'}</a>
<header class="kef"><div class="w"><a class="sima" href="{url('arxiki', en, ap)}" aria-label="Selidio">{LOGO('anoixto', a)}</a>
<button class="men" id="hamburger" type="button" aria-label="{'Menu' if en else 'Μενού'}" data-a="{'Menu' if en else 'Μενού'}" data-b="{'Close menu' if en else 'Κλείσιμο μενού'}" aria-expanded="false" aria-controls="navLinks"><svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 6h20"/><path d="M3 13h20"/><path d="M3 20h20"/></svg></button>
<nav id="navLinks" aria-label="{'Main menu' if en else 'Κύριο μενού'}">{nav}</nav>{glo}</div></header>
<main id="kyrio">{main}</main>
{foot}{cc}
<script src="{a}selidio.js{v}" defer></script>{'<script src="'+a+'forma.js'+v+'" defer></script>' if 'clientContactForm' in main else ''}</body></html>'''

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
# η χωριστή σελίδα «Ιστοσελίδες» καταργήθηκε στις 29/12/2026: οδηγεί στην αρχική
for x, y in (('istoselides', ''), ('en/websites', 'en/')):
    (S/x).mkdir(parents=True, exist_ok=True); (S/x/'index.html').write_text(f'<!DOCTYPE html><html lang="{"en" if y else "el"}"><head><meta charset="utf-8"><title>Selidio</title><link rel="canonical" href="{DOM}/{y}"><meta http-equiv="refresh" content="0;url=/{y}"></head><body><a href="/{y}">selidio.gr/{y}</a></body></html>')
(S/'robots.txt').write_text('User-agent: *\nDisallow: /\n' if PRO else f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
alt = lambda k: ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{DOM}/{SEL[k][x][0]}"/>' for x in ('el', 'en')) if 'en' in SEL[k] else ''
(S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(f'<url><loc>{DOM}/{SEL[k][y][0]}</loc>{alt(k)}</url>' for k, y in urls) + '\n</urlset>\n')
(S/'CNAME').write_text('selidio.gr\n'); (S/f'{IXN}.txt').write_text(IXN+'\n'); (S/'.nojekyll').write_text('')
print('_site:', len(urls), 'σελίδες', '(προεπισκόπηση)' if PRO else '')
