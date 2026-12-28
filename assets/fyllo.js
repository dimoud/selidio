/* Selidio · το φύλλο της πρώτης οθόνης.
   Πλέγμα 72×48 που τυλίγεται γύρω από κύλινδρο ακτίνας R (WebGL2, χωρίς βιβλιοθήκη).
   u = διεύθυνση προς τη γωνία που σηκώνεται, c = θέση του τσακίσματος πάνω στη u.
   Σημείο με απόσταση d = p·u − c: d ≤ 0 επίπεδο · 0 < d < πR πάνω στον κύλινδρο · d ≥ πR αναδιπλωμένο.
   Χωρίς WebGL ή με μειωμένη κίνηση μένει η απλή εναλλαγή εικόνων. */
(function(){
'use strict';
var d=document,sk=d.querySelector('.fy');if(!sk)return;
var hero=sk.closest('.pr'),fs=[].slice.call(sk.querySelectorAll('.f')),N=fs.length,i=0,
 red=matchMedia('(prefers-reduced-motion:reduce)').matches,
 lb=d.querySelector('.xe a'),bp=d.querySelector('.xe .pa'),bn=d.querySelector('.xe .ep-n'),gon=sk.querySelector('.gon'),me=d.querySelector('.xe .me');
function titlos(){lb.textContent=fs[i].dataset.o;lb.href=fs[i].dataset.u;me.textContent=(i+1)+' / '+N;
 fs.forEach(function(x,k){x.classList.toggle('on',k===i)})}
function img(k){var m=fs[k%N].querySelector('img');if(m.dataset.src){m.src=m.dataset.src;m.removeAttribute('data-src')}return m}
function aplo(){bp.hidden=true;gon.hidden=true;bn.onclick=function(){i=(i+1)%N;img(i);titlos();img(i+1)}}
titlos();
var cv=d.createElement('canvas'),gl=red?null:cv.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true});
if(!gl){aplo();return}
cv.className='fyc';cv.setAttribute('aria-hidden','true');

var VS='#version 300 es\nprecision highp float;in vec2 a;uniform vec2 V,O,S,u;uniform float c,R,k,m;out vec2 p;out vec2 g;out float th;'+
'void main(){p=a*S;if(m>1.5)p=(a*1.5-.25)*S;vec2 q=p;float z=0.;th=0.;'+
'if(m>.5&&m<1.5){vec2 t=vec2(-u.y,u.x);float w=dot(p-S*.5,t)/length(S);float cc=c+k*w*w;float D=dot(p,u)-cc,n=D;'+
' if(D>0.){th=min(D/R,3.14159);if(th<3.14159){n=R*sin(th);z=R*(1.-cos(th));}else{n=-(D-3.14159*R);z=2.*R;}}'+
' q+=u*(n-D);q=S*.5+(q-S*.5)*(1.+z/2600.);q.y-=z*.10;}'+
'g=q;vec2 s=(O+q)/V*2.-1.;gl_Position=vec4(s.x,-s.y,-z/2000.,1.);}';
var FS='#version 300 es\nprecision highp float;in vec2 p;in vec2 g;in float th;uniform vec2 S,u;uniform float c,R,k,m,op,rd;uniform vec2 L;uniform sampler2D T;out vec4 o;'+
'float rr(vec2 q,float r){vec2 e=abs(q-S*.5)-S*.5+r;return length(max(e,0.))+min(max(e.x,e.y),0.)-r;}'+
/* σκιά του αναδιπλωμένου φύλλου: πού βρισκόταν πριν διπλώσει το σημείο που στέκεται πάνω από το q */
'float sk(vec2 q){vec2 t=vec2(-u.y,u.x);q+=vec2(-.35,-.8)*R*.55;float w=dot(q-S*.5,t)/length(S);float cc=c+k*w*w;float s=dot(q,u)-cc;'+
' vec2 p0=q+u*(3.14159*R-2.*min(s,0.)-max(s,0.));float b=R*1.15;'+
' float a=1.-smoothstep(-b,b*.7,rr(p0,rd));a*=1.-smoothstep(R*.4,R*2.7,s);return a*op;}'+
'void main(){float aa=fwidth(p.x)*.75+.25;float e=rr(p,rd);'+
'if(m>1.5){float a=(1.-smoothstep(-10.,54.,rr(p-vec2(0.,26.),rd)))*.5;a=max(a,sk(p)*.42);o=vec4(0.,.01,.05,1.)*a;return;}'+
'float al=1.-smoothstep(-aa,aa,e);if(al<.004)discard;vec3 C;'+
'if(m<.5){C=texture(T,p/S).rgb;C*=1.-.62*sk(p);}'+
'else{float s=sin(th),co=cos(th);'+
' if(gl_FrontFacing){C=texture(T,p/S).rgb;C*=1.-.30*s;C*=1.-.5*sk(p)*step(th,.001);}'+
/* πίσω όψη: η διαβάθμιση του σήματος, κατά μήκος του τσακίσματος, με φως στην καμπύλη */
' else{vec2 t=vec2(-u.y,u.x);float w=clamp((L.y-dot(p,t))/max(L.y-L.x,1.),0.,1.);'+
'  vec3 A=vec3(.651,.949,1.),B=vec3(.22,.675,1.),D=vec3(.29,.388,1.),E=vec3(.165,.216,.86);'+
'  C=w<.30?mix(A,B,w/.30):w<.68?mix(B,D,(w-.30)/.38):mix(D,E,(w-.68)/.32);'+
'  float l=th<3.1415?mix(.52,1.,smoothstep(1.4,3.1,th)):1.;float D0=dot(p,u)-c;float f=(D0-3.14159*R)/max(R*3.,1.);'+
'  C*=l;C+=vec3(.30,.34,.30)*exp(-pow((th-2.35)*2.6,2.));C*=1.-.10*smoothstep(0.,3.,f);}'+
' al*=op;}'+
'o=vec4(C*al,al);}';
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(x);return x}
var P=gl.createProgram(),U={};
try{gl.attachShader(P,sh(gl.VERTEX_SHADER,VS));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(P,0,'a');gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw gl.getProgramInfoLog(P)}
catch(e){console.warn('Selidio: '+e);aplo();return}
['V','O','S','u','c','R','k','m','op','rd','L','T'].forEach(function(n){U[n]=gl.getUniformLocation(P,n)});
var X=72,Y=48,v=[],ix=[],x,y;for(y=0;y<=Y;y++)for(x=0;x<=X;x++)v.push(x/X,y/Y);
for(y=0;y<Y;y++)for(x=0;x<X;x++){var q=y*(X+1)+x;ix.push(q,q+1,q+X+1,q+1,q+X+2,q+X+1)}
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);
gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);
gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
gl.useProgram(P);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthFunc(gl.LEQUAL);gl.frontFace(gl.CW);

/* υφή = μπάρα περιηγητή + οθόνη του έργου, στις αναλογίες του πλαισίου */
var W,H,ox,oy,VW,VH,dpr,tx=[],TW=1280;
function yfi(k){k%=N;if(tx[k])return tx[k].ok;tx[k]={ok:false};var m=img(k);
 var ft=function(){var a=d.createElement('canvas'),z=a.getContext('2d'),s=TW/W,b=sk.querySelector('.br').offsetHeight*s;a.width=TW;a.height=Math.round(TW*H/W);
  z.fillStyle='#fff';z.fillRect(0,0,a.width,b+1);z.fillStyle='#0a1430';for(var n=0;n<3;n++){z.beginPath();z.arc((18+n*15)*s,b/2,4.5*s,0,7);z.fill()}
  z.fillStyle='#4c5a7c';z.font='600 '+12*s+'px Manrope,sans-serif';z.textBaseline='middle';z.fillText(fs[k].dataset.o,70*s,b/2+s*.5);
  var ih=m.naturalHeight*TW/m.naturalWidth;z.drawImage(m,0,b,TW,Math.max(ih,a.height-b));
  var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,a);gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  tx[k]={ok:true,t:t};last=performance.now();zita()},
  asf=function(){try{ft()}catch(e){console.warn('Selidio: χωρίς υφές, απλή εναλλαγή');clearInterval(arx);clearTimeout(tm);cancelAnimationFrame(raf);cv.remove();sk.classList.remove('gl');aplo()}};
 Promise.all([m.decode?m.decode().catch(function(){}):0,d.fonts?d.fonts.load('600 12px Manrope'):0]).then(asf);return false}

function metra(){var a=hero.getBoundingClientRect(),b=sk.getBoundingClientRect();W=b.width;H=b.height;ox=b.left-a.left;oy=b.top-a.top;VW=a.width;VH=a.height;dpr=Math.min(2,devicePixelRatio||1);
 cv.width=Math.round(VW*dpr);cv.height=Math.round(VH*dpr);gl.viewport(0,0,cv.width,cv.height)}

/* κατάσταση: γωνία της u, θέση τσακίσματος σε ποσοστό t (0 κλειστό, 1 γυρισμένο) */
var A0=.86,REST=.20,an=A0,t=0,tv=0,ts=REST,as=A0,av=0,op=1,ph='anoigma',tg0=0,raf=0,last=0,tm=0,run=true,see=true,drag=null;
function mx(a){return W*Math.cos(a)+H*Math.sin(a)}
function sxed(){var Rr=Math.min(W,H)*(.052+.05*Math.sin(Math.PI*Math.min(1,t))),M=mx(an),u=[Math.cos(an),Math.sin(an)],c=M-(M+Rr*3.6)*t;
 gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.uniform2f(U.V,VW,VH);gl.uniform2f(U.S,W,H);gl.uniform2f(U.O,ox,oy);gl.uniform2f(U.u,u[0],u[1]);gl.uniform1f(U.c,c);gl.uniform1f(U.R,Rr);gl.uniform1f(U.rd,parseFloat(getComputedStyle(sk).borderTopLeftRadius)||16);
 gl.uniform1f(U.k,-H*.55*Math.min(1,t*3)*(1-t));gl.uniform1f(U.op,op);
 var ka=c-H*u[1]>0?[(c-H*u[1])/u[0],H]:[0,c/u[1]],de=c-W*u[0]>0?[W,(c-W*u[0])/u[1]]:[c/u[0],0];gl.uniform2f(U.L,-u[1]*de[0]+u[0]*de[1],-u[1]*ka[0]+u[0]*ka[1]);
 var dr=function(m){gl.uniform1f(U.m,m);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_SHORT,0)};
 gl.disable(gl.DEPTH_TEST);dr(2);
 if(tx[(i+1)%N]&&tx[(i+1)%N].ok){gl.bindTexture(gl.TEXTURE_2D,tx[(i+1)%N].t);dr(0)}
 gl.enable(gl.DEPTH_TEST);gl.bindTexture(gl.TEXTURE_2D,tx[i].t);if(op<1){gl.colorMask(false,false,false,false);dr(1);gl.colorMask(true,true,true,true)}if(op>.01)dr(1)}
function vima(now){raf=0;var dt=Math.min(.034,(now-last)/1000||.016);last=now;
 if(ph==='gyrisma'){tg0+=dt/1.55;var e=tg0<.5?4*tg0*tg0*tg0:1-Math.pow(-2*tg0+2,3)/2;if(tg0>=1){epomeno();}else{t=ap+(1-ap)*e;an+=(1.08-an)*Math.min(1,dt*4);op=1-Math.max(0,Math.min(1,(t-.62)/.3))}}
 else{var w=ph==='syrsimo'?16:7;tv+=(-2*w*tv-w*w*(t-ts))*dt;t+=tv*dt;av+=(-2*w*av-w*w*(an-as))*dt;an+=av*dt}
 sxed();
 if(ph==='gyrisma'||ph==='syrsimo'||Math.abs(tv)+Math.abs(av)>.0006||Math.abs(t-ts)>.0006)zita();else if(ph==='anoigma'){ph='iremo';prog()}}
var ap=0,arx=0;
function etoimo(){return tx[(i+1)%N]&&tx[(i+1)%N].ok}
function zita(){if(ph==='anoigma'&&!etoimo())return;if(!raf&&W&&tx[i]&&tx[i].ok){raf=requestAnimationFrame(vima)}}
function epomeno(){i=(i+1)%N;titlos();op=1;t=0;tv=0;an=A0;av=0;as=A0;ts=REST;ph='anoigma';yfi(i+1)}
function gyrna(){if(ph==='gyrisma'||!etoimo())return;clearTimeout(tm);ap=t;tg0=0;ph='gyrisma';last=performance.now();zita()}
function prog(){clearTimeout(tm);if(run&&see&&!d.hidden&&ph==='iremo')tm=setTimeout(gyrna,3800)}

/* ο επισκέπτης πιάνει τη γωνία και γυρίζει μόνος του τη σελίδα */
function thesi(e){var b=sk.getBoundingClientRect();return[e.clientX-b.left,e.clientY-b.top]}
gon.addEventListener('pointerenter',function(e){if(ph==='iremo'&&e.pointerType==='mouse'){clearTimeout(tm);ts=REST+.06;zita()}});
gon.addEventListener('pointerleave',function(){if(ph==='iremo'){ts=REST;zita();prog()}});
gon.addEventListener('pointerdown',function(e){if(ph==='gyrisma')return;gon.setPointerCapture(e.pointerId);clearTimeout(tm);ph='syrsimo';drag={x:e.clientX,y:e.clientY,m:0};sk.classList.add('pi')});
gon.addEventListener('pointermove',function(e){if(!drag)return;var p=thesi(e),dx=W-p[0],dy=H-p[1];drag.m=Math.max(drag.m,Math.hypot(e.clientX-drag.x,e.clientY-drag.y));if(drag.m<5)return;
 var L=Math.max(1,Math.hypot(dx,dy));as=Math.max(.25,Math.min(1.35,Math.atan2(Math.max(dy,1),Math.max(dx,1))));ts=Math.max(.04,Math.min(.8,(L*.5+H*.1)/mx(as)));zita()});
function afise(){if(!drag)return;var m=drag.m;drag=null;sk.classList.remove('pi');if(m<5||t>.31){gyrna();return}ph='anoigma';ts=REST;as=A0;zita()}
gon.addEventListener('pointerup',afise);gon.addEventListener('pointercancel',afise);
bn.onclick=gyrna;
bp.onclick=function(){run=!run;bp.classList.toggle('sta',!run);bp.setAttribute('aria-label',run?bp.dataset.a:bp.dataset.b);run?prog():clearTimeout(tm)};

cv.addEventListener('webglcontextlost',function(e){e.preventDefault();clearTimeout(tm);cancelAnimationFrame(raf);cv.remove();sk.classList.remove('gl');aplo()});
hero.insertBefore(cv,hero.firstChild);metra();
arx=setInterval(function(){if(tx[0]&&tx[0].ok){clearInterval(arx);last=performance.now();sxed();sk.classList.add('gl');zita()}},40);
yfi(0);setTimeout(function(){yfi(1)},300);
var rt;new ResizeObserver(function(){clearTimeout(rt);rt=setTimeout(function(){metra();if(tx[i]&&tx[i].ok)sxed()},60)}).observe(hero);
new IntersectionObserver(function(l){see=l[0].isIntersecting;see?prog():clearTimeout(tm)},{threshold:.3}).observe(sk);
d.addEventListener('visibilitychange',function(){d.hidden?clearTimeout(tm):prog()});
if(/[?&]fyllo=/.test(location.search))window.__fyllo=function(T,a,o){clearTimeout(tm);run=false;ph='x';t=ts=T;an=as=a||A0;op=o==null?1:o;sxed();return cv.toDataURL()};
})();
