/* Selidio · μενού, εμφανίσεις, σκηνή «σελίδα και πίνακας» με την κύλιση, πριν/μετά, συγκατάθεση */
(function(){
'use strict';
var d=document,rt=d.documentElement,red=matchMedia('(prefers-reduced-motion:reduce)').matches,$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))};
rt.classList.add('is-ok');
var m=$('.men'),n=$('.kef nav'),sk=d.createElement('div'),yps=$$('.ypo',n),cl=function(o){n.classList.toggle('an2',o);sk.classList.toggle('an2',o);if(!o)yps.forEach(function(y){y.classList.remove('anm');y.firstChild.setAttribute('aria-expanded',false)});m.setAttribute('aria-expanded',o);m.setAttribute('aria-label',m.dataset[o?'b':'a'])},op=function(){return n.classList.contains('an2')};
sk.className='skia';d.body.appendChild(sk);
/* κινητό: τα υπομενού ανοίγουν με πάτημα, ένα κάθε φορά */
yps.forEach(function(y){y.firstChild.addEventListener('click',function(){var a=!y.classList.contains('anm');yps.forEach(function(z){z.classList.toggle('anm',z===y&&a);z.firstChild.setAttribute('aria-expanded',z===y&&a)})})});
m.onclick=function(){cl(!op())};
d.addEventListener('click',function(e){if(op()&&!e.target.closest('.kef'))cl(false)});
var sy=0;addEventListener('scroll',function(){if(op()&&Math.abs(scrollY-sy)>12)cl(false);else if(!op())sy=scrollY},{passive:true});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&op()){cl(false);m.focus()}});n.addEventListener('click',function(e){if(e.target.closest('a'))cl(false)});
var tx0;d.addEventListener('touchstart',function(e){tx0=e.touches[0].clientX},{passive:true});d.addEventListener('touchend',function(e){if(op()&&Math.abs(e.changedTouches[0].clientX-tx0)>50)cl(false)});

var io=new IntersectionObserver(function(l){l.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}})},{rootMargin:'0px 0px -7% 0px'});
$$('[data-r]').forEach(function(x){io.observe(x)});
/* η «Επικοινωνία» της κεφαλής μένει στη σελίδα που διαβάζει ο επισκέπτης, όταν έχει δική της φόρμα */
var ek=$('#epikoinonia');if(ek)$$('.kef a[href$="#epikoinonia"],.mbk a[href$="#epikoinonia"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();ek.scrollIntoView({behavior:red?'auto':'smooth'})})});

/* βοηθητικό: fn(true/false) όταν το στοιχείο μπαίνει ή βγαίνει από την οθόνη· εκτός οθόνης δεν τρέχει τίποτα */
var fan=function(el,fn,th){new IntersectionObserver(function(l){fn(l[l.length-1].isIntersecting)},{threshold:th||.25}).observe(el)};
/* πρώτη οθόνη, λούπα 11 s: πλάγια, ανοιχτά φύλλα, κλειστή, κινητό */
var tri=$('.tri');if(tri&&!red){var ts=0,BI=[['',1300],['op',3300],['is',1700],['is kn',3400]],tb=0,tk=0,tf=0,te=function(){tri.className='tri '+BI[tb][0]+(tk?tk%2?' b2':' b1':'');ts=setTimeout(function(){tb=(tb+1)%4;if(!tb&&tf)tk++;te()},BI[tb][1])};addEventListener('load',function(){setTimeout(function(){$$('[data-ss]',tri).forEach(function(s){s.srcset=s.dataset.ss});var q=$$('[data-s]',tri),n=q.length;q.forEach(function(m){m.onload=function(){if(!--n)tf=1};m.src=m.dataset.s})},1200)});fan(tri,function(o){clearTimeout(ts);if(o)te()})}
var pr=$('.par');if(pr)setTimeout(function(){pr.classList.add('is-in')},120);
/* γραφικά τεχνογνωσίας: κινούνται μόνο όσο φαίνονται */
$$('.tx-c').forEach(function(x){fan(x,function(o){x.classList.toggle('v',o)},.12)});
/* δείγματα: μικρή κίνηση από το πλάι, μία φορά */
$$('.zp>li').forEach(function(x){io.observe(x)});
/* αυτόματη εναλλαγή: κάθε ms όσο το στοιχείο φαίνεται· παύση όσο κινείται το ποντίκι ή υπάρχει εστίαση, και για λίγο μετά από πάτημα ή άγγιγμα */
var gyr=function(el,ep,ms){var o=false,f=false,t0=0,hv=matchMedia('(hover:hover)').matches;if(red)return function(){};fan(el,function(x){if(x&&!o)t0=Math.max(t0,Date.now()+ms);o=x},.3);
 el.addEventListener('pointermove',function(e){if(e.pointerType==='mouse')t0=Math.max(t0,Date.now()+4000)},{passive:true});
 el.addEventListener('focusin',function(e){f=e.target.matches(':focus-visible')});el.addEventListener('focusout',function(){f=false});
 el.addEventListener('pointerdown',function(e){t0=Date.now()+(e.pointerType==='mouse'?9000:5500)});
 setInterval(function(){if(o&&!f&&!(hv&&$('.ep-o:hover',el))&&!d.hidden&&Date.now()>t0){t0=Date.now()+ms;ep()}},250);
 return function(x){t0=Math.max(t0,Date.now()+x)}};
/* υπηρεσίες: η ανοιχτή κάρτα */
var yk=$('.yk4');if(yk){var yl=$$('li',yk),yi=0,yo=function(n){yi=n;yl.forEach(function(x,j){x.classList.toggle('on',j===n)})};
 yl.forEach(function(x,j){x.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')yo(j)});x.addEventListener('focusin',function(){yo(j)})});
 if(innerWidth>1080)gyr(yk,function(){yo((yi+1)%yl.length)},3600)}
/* οριζόντια κύλιση καρέ καρέ με τις στάσεις κλειστές: το scrollTo smooth μαζί με scroll-snap δεν κινείται σε όλα τα κινητά */
var kyl=function(el,x){cancelAnimationFrame(el._k);x=Math.max(0,Math.min(x,el.scrollWidth-el.clientWidth));var a=el.scrollLeft,t=0;if(red||Math.abs(x-a)<2){el.scrollLeft=x;return}
 if(!el._s){el._s=1;['touchstart','wheel','pointerdown'].forEach(function(n){el.addEventListener(n,function(){cancelAnimationFrame(el._k);el.style.scrollSnapType=''},{passive:true})})}
 el.style.scrollSnapType='none';el._k=requestAnimationFrame(function f(n){t=t||n;var p=Math.min(1,(n-t)/620);el.scrollLeft=a+(x-a)*(1-Math.pow(1-p,3));if(p<1)el._k=requestAnimationFrame(f);else el.style.scrollSnapType=''})};
/* επαγγέλματα: καρτέλες· σε οθόνη αφής οι κάρτες σέρνονται με το δάχτυλο (φυσική κύλιση με στάσεις) */
var ep=$('.ep');if(ep){var et=$$('[role=tab]',ep),eg=$('.ep-g',ep),ec=$$('.ep-p',ep),ed=$$('.ep-d i',ep),em=matchMedia('(max-width:1080px),(hover:none)'),ei=0,eq=false,es=0,eh,eb=function(){return ec[1].offsetLeft-ec[0].offsetLeft},ez=function(ms){clearTimeout(es);es=setTimeout(function(){eq=false;if(em.matches)eu2()},ms)},eu2=function(){var n=Math.max(0,Math.min(et.length-1,Math.round(eg.scrollLeft/eb())));if(n!==ei)eo(n,false,true)},eo=function(n,f,s){ei=(n+et.length)%et.length;et.forEach(function(x,q){var o=q===ei;x.setAttribute('aria-selected',o);x.tabIndex=o?0:-1;d.getElementById(x.getAttribute('aria-controls')).classList.toggle('on',o);ed[q].classList.toggle('on',o)});if(!s&&em.matches){eq=true;ez(700);kyl(eg,ei*eb())}var b=et[ei],r=b.parentNode;r.scrollTo({left:b.offsetLeft-(r.clientWidth-b.offsetWidth)/2,behavior:red?'auto':'smooth'});if(f)b.focus({preventScroll:true})};
 et.forEach(function(x,q){x.addEventListener('click',function(){eo(q)});x.addEventListener('keydown',function(e){var g={ArrowRight:1,ArrowLeft:-1}[e.key];if(g){e.preventDefault();eo(ei+g,true)}})});
 eh=gyr(ep,function(){eo(ei+1)},4200);ed[0].classList.add('on');
 var ew=false;eg.addEventListener('touchstart',function(){eq=false;ew=true;ep.classList.remove('dei')},{passive:true});
 eg.addEventListener('scroll',function(){if(!em.matches)return;ez(160);if(!eq){eu2();eh(5500)}},{passive:true});
 /* υπόδειξη: οι κάρτες μετακινούνται λίγο και ένα χέρι δείχνει την κίνηση, ως δύο φορές, ώσπου να συρθούν */
 var en2=0;if(!red)fan(eg,function(o){if(o&&!ew&&en2<2&&em.matches){en2++;eh(6500);ep.classList.remove('dei');void ep.offsetWidth;ep.classList.add('dei')}else if(!o)ep.classList.remove('dei')},.6)}
/* νέα: καρουζέλ */
var nc=$('.nc');if(nc){var ns=nc.closest('section'),nl=$$('li',nc),nd=$$('.nb-k i',ns),bi=function(){return nl[1].offsetLeft-nl[0].offsetLeft},ni=function(){var m=nc.scrollWidth-nc.clientWidth;return nc.scrollLeft>m-4?nl.length-1:Math.round(nc.scrollLeft/bi())},np=function(g){var n=(ni()+g+nl.length)%nl.length;kyl(nc,n*bi())};
 nc.addEventListener('scroll',function(){var n=ni();nd.forEach(function(x,q){x.classList.toggle('on',q===n)})},{passive:true});
 $$('.nb-k button',ns).forEach(function(b,q){b.addEventListener('click',function(){np(q?1:-1)})});gyr(ns,function(){np(1)},5000)}

/* υπολογιστής κόστους: σύνολο χωρίς ΦΠΑ, μεταφορά επιλογών στη φόρμα */
var yp=$('.yp-k');if(yp){var yin=$$('input',yp),en=rt.lang==='en',eu=function(n){return en?'\u20ac'+n:n+'\u00a0\u20ac'},pr2=function(){return yin.filter(function(x){return x.checked})},ysu=function(){return pr2().reduce(function(a,x){return a+ +x.value},0)},ycu=function(){$('[data-sy]',yp).textContent=eu(ysu())};
 yin.forEach(function(x){x.addEventListener('change',ycu)});ycu();
 $('[data-yp]',yp).addEventListener('click',function(e){var f=$('#clientContactForm');if(!f)return;var m=f.elements.message,h=this.dataset.yp+': ';m.value=h+pr2().map(function(x){return x.dataset.t}).join(', ')+'. '+(en?'Total from ':'Σύνολο από ')+eu(ysu())+(en?' + VAT.':' + ΦΠΑ.')+(m.value&&m.value.indexOf(h)!==0?'\n\n'+m.value:'');e.preventDefault();$('#epikoinonia').scrollIntoView({behavior:red?'auto':'smooth'});setTimeout(function(){f.elements.name.focus({preventScroll:true})},700)})}
/* μόνιμη μπάρα: φεύγει όσο φαίνεται η επικοινωνία */
if(matchMedia('(hover:none)').matches){var kio=new IntersectionObserver(function(l){l.forEach(function(x){x.target.classList.toggle('kyl',x.isIntersecting)})},{rootMargin:'-49% 0px -50% 0px'});$$('.zi li').forEach(function(x){kio.observe(x)})}
var mbk=$('.mbk');if(mbk&&$('#epikoinonia'))new IntersectionObserver(function(l){mbk.classList.toggle('kr',l[0].isIntersecting)},{rootMargin:'0px 0px -90px 0px'}).observe($('#epikoinonia'));

/* πριν / μετά */
var pm=$('.pm');if(pm){var ip=$('input',pm),st=function(v){pm.style.setProperty('--x',v+'%')},ag=red;ip.addEventListener('input',function(){ag=true;st(ip.value)});
 new IntersectionObserver(function(l,o){if(!l[0].isIntersecting||ag)return;o.disconnect();var t0=performance.now();(function k(t){if(ag)return;var x=Math.max(0,Math.min(1,(t-t0-500)/3200)),v=52+34*Math.sin(x*Math.PI*2)*(1-x*.35);st(v);ip.value=v;if(x<1)requestAnimationFrame(k)})(t0)},{threshold:.7}).observe(pm)}

/* διαχείριση: τρεις εργασίες σε λούπα, καταστάσεις b1..b4, το δάχτυλο πηγαίνει στο στοιχείο που πατιέται */
var sc=$('.sc');if(sc){
 var da=$('.da',sc),k=0,tms=[];
 var SX=[[[500,'.or s:nth-child(2)',1],[1300,null,2],[1900,'.kb0 .nai',0],[2600,'.kb0 .nai',3],[3000,null,4]],
  [[400,'.kb1 .al',1],[1100,null,2],[1700,'.kb1 .nai',0],[2300,'.kb1 .nai',3],[2700,null,4]],
  [[400,null,1],[1100,null,2],[2100,'.kb2 .nai',0],[2700,'.kb2 .nai',3],[3100,null,4]]];
 var sb=function(b){for(var j=1;j<5;j++)sc.classList.toggle('b'+j,j<=b)};
 var pig=function(s){var q=$(s,sc),x=q.offsetWidth*.62,y=q.offsetHeight*.62,e=q;while(e&&e!==sc){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}da.style.transform='translate('+x+'px,'+y+'px) translateZ(60px)'};
 var dei=function(j){k=j;tms.forEach(clearTimeout);tms=[];sc.classList.add('nk');sb(0);sc.offsetWidth;sc.classList.remove('nk');sc.dataset.k=j;da.classList.remove('o','pa2');
  SX[j].forEach(function(b){tms.push(setTimeout(function(){if(b[1]){pig(b[1]);da.classList.add('o');da.classList.toggle('pa2',b[2]>0)}else da.classList.remove('o','pa2');if(b[2])sb(b[2])},b[0]))});
  tms.push(setTimeout(function(){dei((j+1)%3)},5600))};
 if(red)sb(4);else fan(sc,function(o){tms.forEach(clearTimeout);tms=[];if(o)dei(k)},.3)
}

/* online ραντεβού: μία κράτηση από την αρχή ως το ημερολόγιο, σε λούπα. [ms, στοιχείο δαχτύλου, πάτημα, κατάσταση b1..b8, οθόνη 1..4] */
var bk=$('.bk');if(bk){
 var bd=$('.da',bk),bt=[],bl=$$('.bm li'),BS=[[0,null,0,0,1],[900,'.t1',0],[1600,'.t1',1,1],[2200,null,0,0,2],[2900,'.t2',0],[3600,'.t2',1,3],[4400,'.t3',0],[5100,'.t3',1,4],[5800,null,0,0,3],[6200,null,0,5],[8000,'.t4',0],[8700,'.t4',1,6],[9100,null,0,7,4],[9700,null,0,8]],
 bo=function(n){bk.dataset.b=n;bl.forEach(function(x,q){x.classList.toggle('on',q<n)})},bs=function(n){for(var q=1;q<9;q++)bk.classList.toggle('b'+q,q<=n)},
 bf=function(s){var q=$(s,bk),x=q.offsetWidth*.84,y=q.offsetHeight*.7,e=q;while(e&&e!==bk){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}bd.style.transform='translate('+x+'px,'+y+'px)'},
 br=function(){bt.forEach(clearTimeout);bk.classList.add('nk');bs(0);bo(1);bk.offsetWidth;bk.classList.remove('nk');
  bt=BS.map(function(b){return setTimeout(function(){if(b[1])bf(b[1]);bd.classList.toggle('o',!!b[1]);bd.classList.toggle('pa2',!!b[2]);if(b[3])bs(b[3]);if(b[4])bo(b[4])},b[0])});bt.push(setTimeout(br,14200))};
 if(red){bo(4);bs(8)}else{bo(1);fan(bk,function(o){bt.forEach(clearTimeout);if(o)br()},.3)}
}

/* στατιστικά: τίποτα δεν φορτώνει πριν από την αποδοχή */
var ga=rt.dataset.ga,KC='selidio-cc',get=function(){try{return localStorage.getItem(KC)}catch(e){return null}},set=function(v){try{localStorage.setItem(KC,v)}catch(e){}};
function fort(){if(!ga||window.gtag)return;var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ga;d.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
 gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});gtag('js',new Date());gtag('config',ga)}
var cc=$('.cc');if(ga&&cc){if(get()==='nai')fort();else if(get()!=='oxi')setTimeout(function(){cc.hidden=false},1800);
 cc.addEventListener('click',function(e){var b=e.target.closest('[data-cc]');if(!b)return;set(b.dataset.cc);cc.hidden=true;if(b.dataset.cc==='nai')fort()})}
$$('[data-cc-reset]').forEach(function(b){b.hidden=!ga;b.onclick=function(){try{localStorage.removeItem(KC)}catch(e){}d.cookie.split(';').forEach(function(c){var x=c.split('=')[0].trim();if(/^_ga/.test(x))d.cookie=x+'=;max-age=0;path=/;domain=.'+location.hostname.replace(/^www\./,'')});location.reload()}});
d.addEventListener('click',function(e){var a=e.target.closest('a[href^="tel:"],a[href^="mailto:"]');if(a&&window.gtag)gtag('event',a.href.indexOf('tel:')===0?'click_tilefono':'click_email')});
})();
