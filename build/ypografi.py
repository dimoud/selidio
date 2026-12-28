"""Υπογραφή «Selidio Designs» v2: ένα CSS και μία σήμανση για το Selidio και για όλους τους ιστότοπους πελατών.
Γράφει assets/selidio-credit.css και src/_ypografi.html. Κλάσεις .xsig* ώστε να ισχύουν οι ρυθμίσεις που έχει ήδη κάθε ιστότοπος."""
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
SVG='<svg class="xsig-m" width="24" height="24" viewBox="0 0 400 400" aria-hidden="true"><g transform="translate(-56 -56)"><path fill-rule="evenodd" d="M144 56H368A88 88 0 0 1 456 144V164C402 192 346 211 288 227C250 238 222 257 205 292C184 336 167 392 144 456A88 88 0 0 1 56 368V144A88 88 0 0 1 144 56ZM140 122a20 20 0 1 0 .01 0ZM200 122a20 20 0 1 0 .01 0ZM260 122a20 20 0 1 0 .01 0Z"/><path class="xsig-f" d="M168 456C190 398 206 346 226 304C240 274 260 259 292 250C350 234 406 216 456 188C406 326 306 420 168 456Z"/></g></svg>'
def onoma(t='Selidio Designs'):
    return '<span class="xsig-n"><b class="xsig-sr">'+t+'</b><span class="xsig-g" aria-hidden="true">'+''.join(f'<i style="--i:{n}" data-c="{c}"></i>' for n,c in enumerate(t))+'</span></span>'
CSS='''/* ============================================================
   ΥΠΟΓΡΑΦΗ SELIDIO DESIGNS, v2 (29/12/2026): ίδια σε όλους τους ιστότοπους
   Μία γραμμή: Σχεδίαση ιστοτόπου, σήμα, όνομα | δικαιώματα και έτος. Φόντο, χρώμα και γράμματα τα παίρνει από το υποσέλιδο της σελίδας.
   Κίνηση, κύκλος 6 s: το φύλλο του σήματος σηκώνεται και παίρνει χρώμα, όλο το σήμα γυρίζει σαν σελίδα γύρω από το τσάκισμα,
   και το γύρισμα περνά στο όνομα σαν κύμα, γράμμα γράμμα. Εκτός οθόνης δεν τρέχει τίποτα.
   Ρυθμίσεις ανά ιστότοπο: --xsig-font (γράμματα του ονόματος), --xsig-pad, --xsig-color, --xsig-bg.
   ============================================================ */
.xsig{position:relative;display:flex;align-items:center;justify-content:center;gap:0 18px;box-sizing:border-box;width:100%;max-width:none;margin:0;padding:var(--xsig-pad,10px 20px);background:var(--xsig-bg,none);color:var(--xsig-color,inherit);font-size:14px;line-height:1.4;letter-spacing:0;text-transform:none;text-align:center;white-space:nowrap}
.xsig .xsig-copy,.xsig .xsig-by{font-size:14px;font-weight:400;letter-spacing:0;text-transform:none;color:inherit;opacity:.74}
.xsig .xsig-copy{padding-left:18px;border-left:1px solid color-mix(in srgb,currentColor 45%,transparent)}
.xsig .xsig-copy span{font:inherit;letter-spacing:inherit;color:inherit;opacity:1}
.xsig .xsig-a{display:inline-flex;align-items:center;gap:10px;min-height:44px;color:inherit;text-decoration:none}
.xsig .xsig-m{display:block;flex:none;width:24px;height:24px;max-width:none;margin:0;overflow:visible;color:inherit;fill:currentColor}
.xsig .xsig-n{position:relative;font-family:var(--xsig-font,inherit);font-size:17px;font-weight:600;letter-spacing:0;color:inherit}
.xsig .xsig-sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.xsig .xsig-g{display:inline-block;font:inherit;color:inherit;white-space:pre;background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .5s}
.xsig .xsig-g i{display:inline-block;font:inherit;font-style:normal;color:inherit;white-space:pre}
.xsig .xsig-g i::before{content:attr(data-c)}
.xsig .xsig-a:hover .xsig-g,.xsig .xsig-a:focus-visible .xsig-g{background-size:100% 1px}
.xsig-a:focus-visible{outline:2px solid currentColor;outline-offset:4px;border-radius:4px}
/* άξονας στροφής = η χορδή του τσακίσματος, από (168,456) ως (456,188) */
.xsig-f{transform-box:view-box;transform-origin:312px 322px;transform:rotate(-42.94deg) scaleY(1) rotate(42.94deg)}
@media(prefers-reduced-motion:no-preference){
  .xsig-a{content-visibility:auto;contain-intrinsic-size:auto 300px auto 44px}
  .xsig .xsig-m{animation:xsig-t 6s infinite}
  .xsig-f{animation:xsig-f 6s infinite}
  .xsig .xsig-g i{animation:xsig-k 6s calc(var(--i)*70ms) infinite}
}
html.motion-paused .xsig :is(.xsig-m,.xsig-f,.xsig-g i){animation:none}
@keyframes xsig-f{0%,4%{transform:rotate(-42.94deg) scaleY(1) rotate(42.94deg);fill:currentColor;animation-timing-function:cubic-bezier(.3,0,.2,1)}
  14%{transform:rotate(-42.94deg) scaleY(.22) rotate(42.94deg);fill:#38acff;animation-timing-function:cubic-bezier(.4,0,.2,1)}
  27%{transform:rotate(-42.94deg) scaleY(1) rotate(42.94deg);fill:#38acff}48%{fill:#6f8bff}62%,100%{transform:rotate(-42.94deg) scaleY(1) rotate(42.94deg);fill:currentColor}}
@keyframes xsig-t{0%,12%{transform:perspective(90px) rotate3d(1,-.93,0,0deg);animation-timing-function:cubic-bezier(.45,0,.2,1)}34%,100%{transform:perspective(90px) rotate3d(1,-.93,0,-360deg)}}
@keyframes xsig-k{0%,24%{transform:none;color:inherit;animation-timing-function:cubic-bezier(.3,0,.3,1)}29%{transform:translateY(-6px) rotate(-9deg);color:#38acff;animation-timing-function:cubic-bezier(.3,0,.2,1)}37%{transform:none;color:#6f8bff}45%,100%{transform:none;color:inherit}}
/* σελίδα που αλλάζει γλώσσα επί τόπου: δύο κείμενα, φαίνεται όποιο ταιριάζει στο lang του html */
html:lang(en) .xsig-el,html:not(:lang(en)) .xsig-en{display:none}
@media(max-width:860px){.xsig{gap:0 14px;padding:var(--xsig-pad,8px 12px)}.xsig .xsig-copy{padding-left:14px}.xsig-l{display:none}}
@media(max-width:420px){.xsig{gap:0 8px}.xsig .xsig-copy{padding-left:8px}.xsig .xsig-copy,.xsig .xsig-by{font-size:13px}.xsig .xsig-a{gap:6px}.xsig .xsig-n{font-size:15px}.xsig .xsig-m{width:20px;height:20px}}
@media(max-width:380px){.xsig .xsig-copy,.xsig .xsig-by{font-size:12px}.xsig .xsig-n{font-size:14px}.xsig .xsig-m{width:18px;height:18px}}
@media(max-width:350px){.xsig .xsig-copy{display:none}}
'''
if __name__=='__main__':
    (R/'assets/selidio-credit.css').write_text(CSS)
    (R/'src/_ypografi.html').write_text('<div class="xsig"><a class="xsig-a" href="{{u:arxiki}}"><span class="xsig-by">[[Σχεδίαση ιστοτόπου||Website by]]</span>'+SVG+onoma()+'</a><span class="xsig-copy">© {{ETOS}}</span></div>\n')
