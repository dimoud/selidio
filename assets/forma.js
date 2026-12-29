/* Selidio · φόρμα προς Google Apps Script. Επιτυχία μόνο με απάντηση {"result":"success"} */
(function(){
'use strict';
var f=document.getElementById('clientContactForm');if(!f)return;
var st=document.getElementById('formStatus'),b=f.querySelector('[type=submit]'),en=document.documentElement.lang==='en',
 M=en?{s:'Sending…',ok:'Your message was sent. We will reply soon.',el:'Please check the fields marked below.',n:'Please enter your name.',m:'Please enter your email.',m2:'The email is not complete, for example name@example.com.',x:'It was not sent. Please try again or call 210 756 1836.'}
 :{s:'Αποστολή…',ok:'Το μήνυμά σας στάλθηκε. Θα επικοινωνήσουμε μαζί σας.',el:'Ελέγξτε τα πεδία με τη σημείωση.',n:'Συμπληρώστε το όνομά σας.',m:'Συμπληρώστε το email σας.',m2:'Το email δεν είναι ολόκληρο, π.χ. onoma@example.gr.',x:'Το μήνυμα δεν στάλθηκε. Δοκιμάστε ξανά ή καλέστε μας στο 210 756 1836.'};
function pes(t,k){st.textContent=t;st.className=k||''}
function pedio(x){var e=document.getElementById('e-'+x.name),k=x.validity.valid;e.textContent=k?'':x.name==='name'?M.n:x.value?M.m2:M.m;e.hidden=k;x.setAttribute('aria-invalid',!k);return k}
var R=[f.elements.name,f.elements.email];R.forEach(function(x){x.addEventListener('input',function(){if(x.getAttribute('aria-invalid')==='true'&&pedio(x)&&R.every(function(y){return y.validity.valid}))pes('')})});
f.addEventListener('submit',function(e){e.preventDefault();
 if(!R.map(pedio).every(Boolean)){pes(M.el,'oxi');f.querySelector(':invalid').focus();return}
 var t=b.textContent,c=new AbortController(),o=setTimeout(function(){c.abort()},60000),d=new FormData(f);
 d.append('_lang',en?'en':'el');var w=(d.get('site')||'').trim();d.delete('site');if(w)d.set('message',(en?'Current website: ':'Υπάρχουσα ιστοσελίδα: ')+w+'\n\n'+d.get('message'));b.textContent=M.s;b.disabled=true;pes('');
 fetch(f.dataset.url,{method:'POST',body:d,signal:c.signal}).then(function(r){return r.json()}).then(function(j){
  if(j.result!=='success')throw new Error(j.error);pes(M.ok,'nai');f.reset();if(window.gtag)gtag('event','generate_lead',{form_id:'prosfora'})})
 .catch(function(){pes(M.x,'oxi')}).then(function(){clearTimeout(o);b.textContent=t;b.disabled=false})});
})();
