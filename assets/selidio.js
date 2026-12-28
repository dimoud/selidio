/* Selidio · μενού, ήρεμη εμφάνιση, σκηνή «σελίδα και πίνακας», πριν/μετά */
(function(){
'use strict';
var d=document,red=matchMedia('(prefers-reduced-motion:reduce)').matches,$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))};
d.documentElement.classList.add('is-ok');
var m=$('.men'),n=$('.kef nav'),cl=function(o){n.classList.toggle('an2',o);m.setAttribute('aria-expanded',o);m.setAttribute('aria-label',o?'Κλείσιμο μενού':'Μενού')},op=function(){return n.classList.contains('an2')};
m.onclick=function(){cl(!op())};
d.addEventListener('click',function(e){if(op()&&!e.target.closest('.kef'))cl(false)});
addEventListener('scroll',function(){if(op())cl(false)},{passive:true});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&op()){cl(false);m.focus()}});n.addEventListener('click',function(e){if(e.target.closest('a'))cl(false)});
var tx0;n.addEventListener('touchstart',function(e){tx0=e.touches[0].clientX},{passive:true});n.addEventListener('touchend',function(e){if(Math.abs(e.changedTouches[0].clientX-tx0)>50)cl(false)});

var io=new IntersectionObserver(function(l){l.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}})},{rootMargin:'0px 0px -7% 0px'});
$$('[data-r]').forEach(function(x){io.observe(x)});

/* έργα στο κινητό: η κάρτα που φαίνεται ολόκληρη κυλά μόνη της */
if(!red&&matchMedia('(hover:none)').matches){var ie=new IntersectionObserver(function(l){l.forEach(function(x){x.target.classList.toggle('vl',x.isIntersecting)})},{threshold:.96});$$('.er>a').forEach(function(x){ie.observe(x)})}

/* πριν / μετά */
var pm=$('.pm');if(pm){var ip=$('input',pm),st=function(v){pm.style.setProperty('--x',v+'%')};ip.addEventListener('input',function(){ag=true;st(ip.value)});
 var ag=red;new IntersectionObserver(function(l,o){if(!l[0].isIntersecting||ag)return;o.disconnect();var t0=performance.now();(function k(t){if(ag)return;var x=Math.max(0,Math.min(1,(t-t0-500)/3200)),v=52+34*Math.sin(x*Math.PI*2)*(1-x*.35);st(v);ip.value=v;if(x<1)requestAnimationFrame(k)})(t0)},{threshold:.7}).observe(pm)}

/* σκηνή: κάθε βήμα έχει 4 καταστάσεις b1..b4 και το δάχτυλο πηγαίνει στο στοιχείο που πατιέται */
var sc=$('.sc');if(sc){
 var bs=$$('.dx-l button'),da=$('.da',sc),pb=$('.sc-p'),k=0,tms=[],raf=0,see=false,pai=false,teleio=false,DI=6600,arx=0;
 var SX=[[[700,'.or s:nth-child(2)',1],[1700,null,2],[2500,'.kb0 .nai',0],[3500,'.kb0 .nai',3],[4100,null,4]],
  [[600,'.kb1 .al',1],[1500,null,2],[2400,'.kb1 .nai',0],[3300,'.kb1 .nai',3],[3800,null,4]],
  [[600,null,1],[1500,null,2],[2900,'.kb2 .nai',0],[3700,'.kb2 .nai',3],[4300,null,4]]];
 var sb=function(b){for(var j=1;j<5;j++)sc.classList.toggle('b'+j,j<=b)};
 var pig=function(s){var q=$(s,sc).getBoundingClientRect(),z=sc.getBoundingClientRect();da.style.transform='translate('+(q.left-z.left+q.width*.62)+'px,'+(q.top-z.top+q.height*.62)+'px)'};
 var kath=function(){tms.forEach(clearTimeout);tms=[];cancelAnimationFrame(raf)};
 var dei=function(j,telos){k=j;kath();sc.classList.add('nk');sb(telos?4:0);sc.offsetWidth;sc.classList.remove('nk');sc.dataset.k=j;da.classList.remove('o','pa2');bs.forEach(function(b,x){b.setAttribute('aria-pressed',x===j);b.style.setProperty('--p',telos?1:0)})};
 var paixe=function(j,mono){dei(j,red);if(red)return;pai=true;teleio=false;kou();arx=performance.now();
  SX[j].forEach(function(b){tms.push(setTimeout(function(){if(b[1]){pig(b[1]);da.classList.add('o');da.classList.toggle('pa2',b[2]>0)}else da.classList.remove('o','pa2');if(b[2])sb(b[2])},b[0]))});
  (function f(t){var p=Math.min(1,(t-arx)/DI);bs[j].style.setProperty('--p',p);if(p<1)raf=requestAnimationFrame(f);else if(!mono&&j<2)paixe(j+1);else{pai=false;teleio=true;kou()}})(arx)};
 var kou=function(){pb.classList.toggle('sta',!pai);pb.setAttribute('aria-label',pai?pb.dataset.a:pb.dataset.b)};
 pb.onclick=function(){if(pai){pai=false;dei(k,true);teleio=true;kou()}else paixe(0)};
 bs.forEach(function(b,j){b.onclick=function(){paixe(j,true)}});
 if(red){dei(0,true);pb.hidden=true}else{dei(0);new IntersectionObserver(function(l){var v=l[0].isIntersecting;if(v&&!see&&!teleio)paixe(k);if(!v&&see&&pai){pai=false;kath()}see=v},{threshold:.45}).observe(sc)}
}
})();
