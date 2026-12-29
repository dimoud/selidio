/* Selidio · μενού, εμφανίσεις, σκηνή «σελίδα και πίνακας» με την κύλιση, πριν/μετά, συγκατάθεση */
(function(){
'use strict';
var d=document,rt=d.documentElement,red=matchMedia('(prefers-reduced-motion:reduce)').matches,$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))};
rt.classList.add('is-ok');
var m=$('.men'),n=$('.kef nav'),cl=function(o){n.classList.toggle('an2',o);m.setAttribute('aria-expanded',o);m.setAttribute('aria-label',m.dataset[o?'b':'a'])},op=function(){return n.classList.contains('an2')};
m.onclick=function(){cl(!op())};
d.addEventListener('click',function(e){if(op()&&!e.target.closest('.kef'))cl(false)});
addEventListener('scroll',function(){if(op())cl(false)},{passive:true});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&op()){cl(false);m.focus()}});n.addEventListener('click',function(e){if(e.target.closest('a'))cl(false)});
var tx0;n.addEventListener('touchstart',function(e){tx0=e.touches[0].clientX},{passive:true});n.addEventListener('touchend',function(e){if(Math.abs(e.changedTouches[0].clientX-tx0)>50)cl(false)});

var io=new IntersectionObserver(function(l){l.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}})},{rootMargin:'0px 0px -7% 0px'});
$$('[data-r]').forEach(function(x){io.observe(x)});
/* η «Επικοινωνία» της κεφαλής μένει στη σελίδα που διαβάζει ο επισκέπτης, όταν έχει δική της φόρμα */
var ek=$('#epikoinonia');if(ek)$$('.kef a[href$="#epikoinonia"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();ek.scrollIntoView({behavior:red?'auto':'smooth'})})});

/* πρώτη οθόνη: όπου ο περιηγητής δεν έχει animation-timeline, η θέση της κύλισης περνά στη μεταβλητή --h */
var he=$('.he'),tri=$('.tri');
/* στο τέλος της σκηνής το παράθυρο στενεύει μόνο του και γίνεται κινητό */
if(tri&&!red){var mo=function(){var p=scrollY/Math.max(1,he.offsetHeight-innerHeight);tri.classList.toggle('kn',tri.classList.contains('kn')?p>.6:p>.68)};addEventListener('scroll',mo,{passive:true});mo()}
if(he&&!red&&!CSS.supports('animation-timeline:view()')){var hr=0,hf=function(){hr=0;var l=he.classList.contains('yp')?innerHeight*.46:he.offsetHeight-innerHeight;he.style.setProperty('--h',Math.max(0,Math.min(1,scrollY/Math.max(1,l))).toFixed(4))};addEventListener('scroll',function(){if(!hr)hr=requestAnimationFrame(hf)},{passive:true});hf()}
var pr=$('.par');if(pr)setTimeout(function(){pr.classList.add('is-in')},120);

/* αυτοέλεγχος ανακατασκευής */
var ch=$('.ch');if(ch){var cp=$$('input',ch),cr=$('.ch-r p',ch),cu=function(){var n=cp.filter(function(x){return x.checked}).length;$('.ch-m i',ch).style.setProperty('--p',n/cp.length);var t=cr.dataset['t'+(n===0?0:n<2?1:n<4?2:3)];if(cr.textContent!==t)cr.textContent=t};cp.forEach(function(x){x.addEventListener('change',cu)});cu()}

/* πριν / μετά */
var pm=$('.pm');if(pm){var ip=$('input',pm),st=function(v){pm.style.setProperty('--x',v+'%')},ag=red;ip.addEventListener('input',function(){ag=true;st(ip.value)});
 new IntersectionObserver(function(l,o){if(!l[0].isIntersecting||ag)return;o.disconnect();var t0=performance.now();(function k(t){if(ag)return;var x=Math.max(0,Math.min(1,(t-t0-500)/3200)),v=52+34*Math.sin(x*Math.PI*2)*(1-x*.35);st(v);ip.value=v;if(x<1)requestAnimationFrame(k)})(t0)},{threshold:.7}).observe(pm)}

/* διαχείριση: κάθε βήμα έχει 4 καταστάσεις b1..b4 και το δάχτυλο πηγαίνει στο στοιχείο που πατιέται.
   Το βήμα το διαλέγει η κύλιση ή το πάτημα. Παίζει μία φορά και στέκεται στο τελικό καρέ. */
var sc=$('.sc');if(sc){
 var dx=sc.closest('.dx'),pin=rt.classList.contains('kin')&&innerHeight>560,bs=$$('.dx-l button'),da=$('.da',sc),k=-1,tms=[];
 if(pin)dx.classList.add('pin');
 var SX=[[[500,'.or s:nth-child(2)',1],[1300,null,2],[1900,'.kb0 .nai',0],[2600,'.kb0 .nai',3],[3000,null,4]],
  [[400,'.kb1 .al',1],[1100,null,2],[1700,'.kb1 .nai',0],[2300,'.kb1 .nai',3],[2700,null,4]],
  [[400,null,1],[1100,null,2],[2100,'.kb2 .nai',0],[2700,'.kb2 .nai',3],[3100,null,4]]];
 var sb=function(b){for(var j=1;j<5;j++)sc.classList.toggle('b'+j,j<=b)};
 var pig=function(s){var q=$(s,sc),x=q.offsetWidth*.62,y=q.offsetHeight*.62,e=q;while(e&&e!==sc){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}da.style.transform='translate('+x+'px,'+y+'px) translateZ(60px)'};
 var dei=function(j,telos){k=j;tms.forEach(clearTimeout);tms=[];sc.classList.add('nk');sb(telos?4:0);sc.offsetWidth;sc.classList.remove('nk');sc.dataset.k=j;da.classList.remove('o','pa2');
  bs.forEach(function(b,x){b.setAttribute('aria-pressed',x===j);if(!pin)b.style.setProperty('--p',x===j?1:0)});
  if(!telos)SX[j].forEach(function(b){tms.push(setTimeout(function(){if(b[1]){pig(b[1]);da.classList.add('o');da.classList.toggle('pa2',b[2]>0)}else da.classList.remove('o','pa2');if(b[2])sb(b[2])},b[0]))})};
 if(pin){var q=0,vq=0,tq=0,raf=0,la=0,tp,ln,see=false,
  met=function(){var v=$('.dx-v',dx);tp=dx.getBoundingClientRect().top+scrollY-(parseFloat(getComputedStyle(v).top)||0);ln=dx.offsetHeight-v.offsetHeight;kin()},
  kin=function(){tq=Math.max(0,Math.min(1,(scrollY-tp)/ln));if(!raf){la=performance.now();raf=requestAnimationFrame(f)}},
  f=function(t){raf=0;var dt=Math.min(.034,(t-la)/1000||.016),w=9;la=t;vq+=(-2*w*vq-w*w*(q-tq))*dt;q+=vq*dt;if(Math.abs(vq)+Math.abs(q-tq)<.0005){q=tq;vq=0}
   sc.style.setProperty('--q',q.toFixed(4));var j=Math.min(2,Math.floor(q*3));bs.forEach(function(b,x){b.style.setProperty('--p',Math.max(0,Math.min(1,q*3-x)).toFixed(3))});if(see&&j!==k)dei(j);if(q!==tq)raf=requestAnimationFrame(f)};
  addEventListener('scroll',function(){if(see)kin()},{passive:true});new ResizeObserver(met).observe(d.body);met();
  new IntersectionObserver(function(l){see=l[0].isIntersecting;if(see){met();if(k<0)dei(Math.min(2,Math.floor(tq*3)))}},{threshold:.35}).observe(sc);
  bs.forEach(function(b,j){b.onclick=function(){scrollTo({top:tp+ln*(j/3+.12),behavior:'smooth'})}});
 }else{sc.style.setProperty('--q',.7);dei(0,true);bs.forEach(function(b,j){b.onclick=function(){dei(j,red)}});if(!red)new IntersectionObserver(function(l,o){if(l[0].isIntersecting){o.disconnect();dei(0)}},{threshold:.45}).observe(sc)}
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
