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
var ek=$('#epikoinonia');if(ek)$$('.kef a[href$="#epikoinonia"],.mbk a[href$="#epikoinonia"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();ek.scrollIntoView({behavior:red?'auto':'smooth'})})});

/* βοηθητικό: fn(true/false) όταν το στοιχείο μπαίνει ή βγαίνει από την οθόνη· εκτός οθόνης δεν τρέχει τίποτα */
var fan=function(el,fn,th){new IntersectionObserver(function(l){fn(l[l.length-1].isIntersecting)},{threshold:th||.25}).observe(el)};
/* πρώτη οθόνη, λούπα 11 s: πλάγια, ανοιχτά φύλλα, κλειστή, κινητό */
var tri=$('.tri');if(tri&&!red){var ts=0,BI=[['',1300],['op',3300],['is',1700],['is kn',3400]],tb=0,te=function(){tri.className='tri '+BI[tb][0];ts=setTimeout(function(){tb=(tb+1)%4;te()},BI[tb][1])};fan(tri,function(o){clearTimeout(ts);if(o)te()})}
var pr=$('.par');if(pr)setTimeout(function(){pr.classList.add('is-in')},120);
/* παράθυρα: η σελίδα κυλά μέσα τους μόνο όσο φαίνονται */
$$('.zi-v,.tx-c').forEach(function(x){fan(x,function(o){x.classList.toggle('v',o)},.12)});
/* δείγματα, φερμουάρ: --o είναι το άνοιγμα κάθε γραμμής, ο δρομέας στέκεται στην τελευταία κλειστή */
$$('.zp').forEach(function(z){var l=$$('li:not(.dr-w)',z),dw=$('.dr-w',z),kl=0,th=function(){l.forEach(function(x,i){x.style.setProperty('--o',Math.max(0,Math.min(3,(i>>1)-kl+1)))});var q=l[Math.min(l.length,kl*2)-1];dw.style.setProperty('--dy',(kl?q.offsetTop+q.offsetHeight+(kl*2<l.length?6:-14):0)+'px')};
 if(red)kl=l.length;th();addEventListener('resize',th);
 if(!red){var zo=new IntersectionObserver(function(e){var p=kl;e.forEach(function(x){if(x.isIntersecting){kl=Math.max(kl,(l.indexOf(x.target)>>1)+1);zo.unobserve(x.target)}});if(kl!==p)th()},{rootMargin:'0px 0px -24% 0px'});l.forEach(function(x){zo.observe(x)})}});
/* υπηρεσίες: η ανοιχτή κάρτα αλλάζει μόνη της, ώσπου να διαλέξει ο επισκέπτης */
var yk=$('.yk4');if(yk){var yl=$$('li',yk),yi=0,yt=0,ys=false,yo=function(n){yi=n;yl.forEach(function(x,j){x.classList.toggle('on',j===n)})};
 yl.forEach(function(x,j){x.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){ys=true;clearInterval(yt);yo(j)}});x.addEventListener('focusin',function(){ys=true;clearInterval(yt);yo(j)})});
 if(!red&&innerWidth>1080)fan(yk,function(o){clearInterval(yt);if(o&&!ys)yt=setInterval(function(){yo((yi+1)%yl.length)},3600)},.5)}
/* επαγγέλματα: καρτέλες, αλλάζουν μόνες τους ώσπου να διαλέξει ο επισκέπτης */
var ep=$('.ep');if(ep){var et=$$('[role=tab]',ep),ei=0,ev=0,es=false,eo=function(n,f){ei=(n+et.length)%et.length;et.forEach(function(x,q){var o=q===ei;x.setAttribute('aria-selected',o);x.tabIndex=o?0:-1;d.getElementById(x.getAttribute('aria-controls')).classList.toggle('on',o)});var b=et[ei],r=b.parentNode;r.scrollTo({left:b.offsetLeft-(r.clientWidth-b.offsetWidth)/2,behavior:red?'auto':'smooth'});if(f)b.focus({preventScroll:true})},ex=function(){es=true;clearInterval(ev)};
 et.forEach(function(x,q){x.addEventListener('click',function(){ex();eo(q)});x.addEventListener('keydown',function(e){var g={ArrowRight:1,ArrowLeft:-1}[e.key];if(g){e.preventDefault();ex();eo(ei+g,true)}})});
 $('.ep-g',ep).addEventListener('pointerdown',ex);$('.ep-g',ep).addEventListener('focusin',ex);
 if(!red)fan(ep,function(o){clearInterval(ev);if(o&&!es)ev=setInterval(function(){eo(ei+1)},5200)},.4)}

/* υπολογιστής κόστους: σύνολο χωρίς ΦΠΑ, μεταφορά επιλογών στη φόρμα */
var yp=$('.yp-k');if(yp){var yin=$$('input',yp),en=rt.lang==='en',eu=function(n){return en?'\u20ac'+n:n+'\u00a0\u20ac'},pr2=function(){return yin.filter(function(x){return x.checked})},ysu=function(){return pr2().reduce(function(a,x){return a+ +x.value},0)},ycu=function(){$('[data-sy]',yp).textContent=eu(ysu())};
 yin.forEach(function(x){x.addEventListener('change',ycu)});ycu();
 $('[data-yp]',yp).addEventListener('click',function(e){var f=$('#clientContactForm');if(!f)return;var m=f.elements.message,h=this.dataset.yp+': ';m.value=h+pr2().map(function(x){return x.dataset.t}).join(', ')+'. '+(en?'Total from ':'Σύνολο από ')+eu(ysu())+(en?' + VAT.':' + ΦΠΑ.')+(m.value&&m.value.indexOf(h)!==0?'\n\n'+m.value:'');e.preventDefault();$('#epikoinonia').scrollIntoView({behavior:red?'auto':'smooth'});setTimeout(function(){f.elements.name.focus({preventScroll:true})},700)})}
/* μόνιμη μπάρα: φεύγει όσο φαίνεται η επικοινωνία */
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

/* στατιστικά: τίποτα δεν φορτώνει πριν από την αποδοχή */
var ga=rt.dataset.ga,KC='selidio-cc',get=function(){try{return localStorage.getItem(KC)}catch(e){return null}},set=function(v){try{localStorage.setItem(KC,v)}catch(e){}};
function fort(){if(!ga||window.gtag)return;var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ga;d.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
 gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});gtag('js',new Date());gtag('config',ga)}
var cc=$('.cc');if(ga&&cc){if(get()==='nai')fort();else if(get()!=='oxi')setTimeout(function(){cc.hidden=false},1800);
 cc.addEventListener('click',function(e){var b=e.target.closest('[data-cc]');if(!b)return;set(b.dataset.cc);cc.hidden=true;if(b.dataset.cc==='nai')fort()})}
$$('[data-cc-reset]').forEach(function(b){b.hidden=!ga;b.onclick=function(){try{localStorage.removeItem(KC)}catch(e){}d.cookie.split(';').forEach(function(c){var x=c.split('=')[0].trim();if(/^_ga/.test(x))d.cookie=x+'=;max-age=0;path=/;domain=.'+location.hostname.replace(/^www\./,'')});location.reload()}});
d.addEventListener('click',function(e){var a=e.target.closest('a[href^="tel:"],a[href^="mailto:"]');if(a&&window.gtag)gtag('event',a.href.indexOf('tel:')===0?'click_tilefono':'click_email')});
})();
