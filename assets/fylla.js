/* Selidio · η οθόνη είναι φύλλο.
   Κάθε .fl είναι ζωντανό HTML σε όλη την οθόνη. Η κύλιση το ξεφυλλίζει: το ορατό τμήμα κόβεται με clip-path
   στην ακμή του κυλίνδρου και ο καμβάς (WebGL2, χωρίς βιβλιοθήκη) ζωγραφίζει την πίσω όψη, το φως και τη σκιά.
   u = διεύθυνση προς τη γωνία, c = θέση τσακίσματος πάνω στη u, R = ακτίνα κυλίνδρου, d = p·u − c:
   d ≤ 0 επίπεδο · 0 < d < πR πάνω στον κύλινδρο · d ≥ πR αναδιπλωμένο.
   Χωρίς WebGL ή με μειωμένη κίνηση οι ενότητες μένουν η μία κάτω από την άλλη.
   SCRUB_OK: η κύλιση που γυρίζει το φύλλο ζητήθηκε ρητά (28/12/2026), με ορμή ώστε να μη «κυνηγά» το δάχτυλο. */
(function(){
'use strict';
var d=document,rt=d.documentElement,bi=d.querySelector('.bi');
function stat(){rt.classList.remove('kin')}
if(!bi||!rt.classList.contains('kin')){stat();return}
var v=bi.querySelector('.bi-v'),fs=[].slice.call(v.querySelectorAll('.fl')),N=fs.length,gon=v.querySelector('.gon'),
 cv=d.createElement('canvas'),gl=cv.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true});
if(!gl){stat();return}
cv.className='bi-c';cv.setAttribute('aria-hidden','true');

var VS='#version 300 es\nprecision highp float;in vec2 a;uniform vec2 S,u;uniform float c,R,k,m,F;out vec2 p;out float th;'+
'void main(){p=a*S;vec2 q=p;float z=0.;th=0.;if(m<.5){vec2 t=vec2(-u.y,u.x);float w=dot(p-S*.5,t)/length(S);float cc=c+k*w*w;float D=dot(p,u)-cc,n=D;'+
' if(D>0.){th=min(D/R,3.14159);if(th<3.14159){n=R*sin(th);z=R*(1.-cos(th));}else{n=-(D-3.14159*R);z=2.*R;}}'+
' q+=u*(n-D);q=S*.5+(q-S*.5)*(1.+z/F);q.y-=z*.12;}'+
'vec2 s=q/S*2.-1.;gl_Position=vec4(s.x,-s.y,-z/4000.,1.);}';
var FS='#version 300 es\nprecision highp float;in vec2 p;in float th;uniform vec2 S,u;uniform float c,R,k,m;uniform vec2 L;out vec4 o;'+
'float ed(vec2 q){vec2 e=abs(q-S*.5)-S*.5;return length(max(e,0.))+min(max(e.x,e.y),0.);}'+
/* σκιά: πού βρισκόταν πριν διπλώσει το σημείο που στέκεται πάνω από το q */
'float sk(vec2 q){vec2 t=vec2(-u.y,u.x);q+=vec2(-.30,-.75)*R*.6;float w=dot(q-S*.5,t)/length(S);float cc=c+k*w*w;float s=dot(q,u)-cc;'+
' vec2 p0=q+u*(3.14159*R-2.*min(s,0.)-max(s,0.));float b=R*1.25;'+
' float a=1.-smoothstep(-b,b*.8,ed(p0));a*=1.-smoothstep(R*.3,R*3.1,s);return a;}'+
'void main(){if(m>.5){float a=sk(p)*.46;o=vec4(vec3(.02,.05,.16)*a,a);return;}'+
'if(th<=0.)discard;'+
'if(gl_FrontFacing){float s=sin(min(th,1.5708));float a=.05*s+.27*s*s*s;o=vec4(vec3(.03,.07,.22)*a,a);return;}'+
/* πίσω όψη: η διαβάθμιση του σήματος κατά μήκος του τσακίσματος, φως στην καμπύλη, λευκή ακμή χαρτιού */
'vec2 t=vec2(-u.y,u.x);float w=clamp((L.y-dot(p,t))/max(L.y-L.x,1.),0.,1.);'+
'vec3 A=vec3(.651,.949,1.),B=vec3(.22,.675,1.),D=vec3(.27,.38,1.),E=vec3(.15,.20,.84);'+
'vec3 C=w<.28?mix(A,B,w/.28):w<.66?mix(B,D,(w-.28)/.38):mix(D,E,(w-.66)/.34);'+
'float l=th<3.1415?mix(.50,1.,smoothstep(1.35,3.05,th)):1.;float f=(dot(p,u)-c-3.14159*R)/max(R*3.,1.);'+
'C*=l;C+=vec3(.34,.38,.32)*exp(-pow((th-2.38)*2.9,2.));C+=vec3(.05)*smoothstep(0.,1.4,f)*(1.-smoothstep(1.4,4.,f));C*=1.-.12*smoothstep(1.2,5.,f);'+
'float e=ed(p);C=mix(C,vec3(1.),smoothstep(-2.6,-.4,e)*.85);o=vec4(C,1.);}';
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(x);return x}
var P=gl.createProgram(),U={};
try{gl.attachShader(P,sh(gl.VERTEX_SHADER,VS));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(P,0,'a');gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw gl.getProgramInfoLog(P)}
catch(e){console.warn('Selidio: '+e);stat();return}
['S','u','c','R','k','m','F','L'].forEach(function(n){U[n]=gl.getUniformLocation(P,n)});
var X=144,Y=96,ve=[],ix=[],x,y;for(y=0;y<=Y;y++)for(x=0;x<=X;x++)ve.push(x/X,y/Y);
for(y=0;y<Y;y++)for(x=0;x<X;x++){var q=y*(X+1)+x;ix.push(q,q+1,q+X+1,q+1,q+X+2,q+X+1)}
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(ve),gl.STATIC_DRAW);
gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);
gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
gl.useProgram(P);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthFunc(gl.LEQUAL);gl.frontFace(gl.CW);

var W,H,top,len,A0,REST,FO=1500;
function metra(){var b=v.getBoundingClientRect();W=b.width;H=b.height;top=bi.getBoundingClientRect().top+scrollY-(parseFloat(getComputedStyle(v).top)||0);len=Math.max(1,bi.offsetHeight-H);
 var dp=Math.min(devicePixelRatio||1,W>1700?1.5:2);cv.width=Math.round(W*dp);cv.height=Math.round(H*dp);gl.viewport(0,0,cv.width,cv.height);
 var pl=W/H;A0=pl>1?.66:.98;REST=.36;
 /* η γωνία του γυρισμένου φύλλου σταματά πριν από τα κείμενα της πρώτης οθόνης, σε κάθε μέγεθος οθόνης */
 var tx=0,ty=0;[].forEach.call(fs[0].querySelectorAll('h1,.l,.kk'),function(e){var r=d.createRange();r.selectNodeContents(e);var q=r.getBoundingClientRect();tx=Math.max(tx,q.right-b.left);ty=Math.max(ty,q.bottom-b.top)});
 for(;REST>.1;REST-=.005){var g=gonia(REST);if(pl>1?g[0]>tx+34||g[1]>ty+30:g[1]>ty+26)break}}
function akt(t){return Math.min(W,H)*(.085+.075*Math.sin(Math.PI*Math.min(1,t)))*Math.min(1,.35+t*4)}
function gonia(t){var R=akt(t),M=mx(A0),D=(M+R*3.7)*t,s=2*D-Math.PI*R,f=1+2*R/FO,x=W-Math.cos(A0)*s,y=H-Math.sin(A0)*s;return[W/2+(x-W/2)*f,H/2+(y-H/2)*f-R*.24]}
function mx(a){return W*Math.cos(a)+H*Math.sin(a)}
function ss(x){x=x<0?0:x>1?1:x;return x*x*(3-2*x)}

/* ένα καρέ: φύλλο k, ποσοστό t (0 κλειστό, 1 γυρισμένο), γωνία an */
function sxed(k,t,an){var el=fs[k];
 if(t<=.0005){el.style.clipPath='none';if(cv.dataset.on){gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);cv.dataset.on=''}return}
 var R=akt(t),M=mx(an),u=[Math.cos(an),Math.sin(an)],c=M-(M+R*3.7)*t,Ln=Math.hypot(W,H),kk=-H*.42*Math.min(1,t*2.4)*(1-t);
 /* ακμή του κυλίνδρου όπως φαίνεται, ίδιος τύπος με τον vertex shader */
 var no=(W*u[0]+H*u[1])/2,J=14,ps=[],j,w,th,cc,n,z,f,qx,qy,g,be,bx,by;
 for(j=-J;j<=J;j++){w=j/J*.95;cc=c+kk*w*w;be=-1e9;
  for(th=0;th<2.3;th+=.1){n=cc+R*Math.sin(th)-no;z=R*(1-Math.cos(th));f=1+z/FO;qx=W/2+(u[0]*n-u[1]*w*Ln)*f;qy=H/2+(u[1]*n+u[0]*w*Ln)*f-z*.12;g=qx*u[0]+qy*u[1];if(g>be){be=g;bx=qx;by=qy}}
  ps.push(bx.toFixed(1)+'px '+by.toFixed(1)+'px')}
 var B=4*Ln;ps.push((bx-u[0]*B).toFixed(0)+'px '+(by-u[1]*B).toFixed(0)+'px');var a0=ps[0].split('px ');ps.push((a0[0]-u[0]*B).toFixed(0)+'px '+(parseFloat(a0[1])-u[1]*B).toFixed(0)+'px');
 el.style.clipPath='polygon('+ps.join(',')+')';
 cv.dataset.on='1';gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.uniform2f(U.S,W,H);gl.uniform2f(U.u,u[0],u[1]);gl.uniform1f(U.c,c);gl.uniform1f(U.R,R);gl.uniform1f(U.k,kk);gl.uniform1f(U.F,FO);
 var ka=c-H*u[1]>0?[(c-H*u[1])/u[0],H]:[0,c/u[1]],de=c-W*u[0]>0?[W,(c-W*u[0])/u[1]]:[c/u[0],0];gl.uniform2f(U.L,-u[1]*de[0]+u[0]*de[1],-u[1]*ka[0]+u[0]*ka[1]);
 gl.disable(gl.DEPTH_TEST);gl.uniform1f(U.m,1);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_SHORT,0);
 gl.enable(gl.DEPTH_TEST);gl.uniform1f(U.m,0);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_SHORT,0)}

/* κύλιση → πρόοδος με ορμή (κρίσιμη απόσβεση, χωρίς αναπήδηση) */
var tp=0,cp=0,vp=0,rs=0,vr=0,rt0=0,pu=0,ho=0,vh=0,raf=0,la=0,kn=-1,see=true,tm=0;
function stoxos(){var y=(scrollY-top)/len;tp=(y<0?0:y>1?1:y)*(N-1)}
function fyl(k){if(k===kn)return;kn=k;fs.forEach(function(e,i){e.classList.toggle('kr',i<k||i>k+1);e.classList.toggle('en',i===k);if(i!==k)e.style.clipPath='none';if(i===k+1||i===k+2){var m=e.querySelector('img[loading=lazy]');if(m)m.loading='eager'}});gon.hidden=k>=N-1;v.dataset.k=k}
function kare(now){raf=0;var dt=Math.min(.034,(now-la)/1000||.016);la=now;
 var w=9;vp+=(-2*w*vp-w*w*(cp-tp))*dt;cp+=vp*dt;if(Math.abs(vp)+Math.abs(cp-tp)<.0004){cp=tp;vp=0}
 w=3.4;vr+=(-2*w*vr-w*w*(rs-rt0))*dt;rs+=vr*dt;w=6;var h1=ho?.05:0;vh+=(-2*w*vh-w*w*(pu-h1))*dt;pu+=vh*dt;
 var k=Math.min(N-1,Math.floor(cp+1e-6)),s=cp-k,t,an=A0;fyl(k);
 if(k>=N-1)t=0;
 else if(k===0){var e=ss(s/.94);t=(rs+pu)*(1-e)+e;an=A0+.16*Math.sin(Math.PI*e)}
 else{var g=ss(s/.24),e2=ss((s-.24)/.7);t=.13*g*(1-e2)+(1-0)*e2;t=Math.max(t,.13*g);an=A0+.16*Math.sin(Math.PI*e2)}
 sxed(k,Math.min(1,t),an);if(s>.8&&fs[k+1])fs[k+1].classList.add('en');
 if(cp!==tp||Math.abs(vr)+Math.abs(rs-rt0)>.0004||Math.abs(vh)+Math.abs(pu-h1)>.0004)zita()}
function zita(){if(!raf&&W){raf=requestAnimationFrame(kare)}}
function arxi(){la=performance.now();zita()}
addEventListener('scroll',function(){stoxos();if(cp!==tp&&!raf)arxi()},{passive:true});

/* η γωνία ανασαίνει όσο ο επισκέπτης μένει στην πρώτη οθόνη */
function anasa(){clearTimeout(tm);tm=setTimeout(function(){if(see&&!d.hidden&&tp<.02&&!ho){ho=1;arxi();setTimeout(function(){ho=0;arxi()},620)}anasa()},5200)}
gon.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){ho=1;arxi()}});gon.addEventListener('pointerleave',function(){ho=0;arxi()});
gon.addEventListener('click',function(){var k=Math.min(N-1,Math.floor(tp+.02)+1);scrollTo({top:top+len*k/(N-1)+1,behavior:'smooth'})});
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();cancelAnimationFrame(raf);fs.forEach(function(f){f.style.clipPath='none';f.classList.remove('kr')});cv.remove();stat()});
v.insertBefore(cv,gon);metra();stoxos();cp=tp;
var de=/[?&]fyllo=/.test(location.search);
(d.fonts&&d.fonts.ready||Promise.resolve()).then(function(){metra();stoxos();cp=tp;rt0=REST;if(de)rs=REST;arxi();anasa()});
var rz;new ResizeObserver(function(){clearTimeout(rz);rz=setTimeout(function(){metra();rt0=REST;stoxos();cp=tp;arxi()},80)}).observe(v);
new IntersectionObserver(function(l){see=l[0].isIntersecting}).observe(v);
})();
