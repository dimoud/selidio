/* Selidio · καρουζέλ όπου οι ιστοσελίδες είναι φύλλα.
   Κάθε .fl είναι ζωντανό HTML μέσα στο παράθυρο .bi-s. Το επάνω φύλλο γυρίζει και πηγαίνει τελευταίο, σε συνεχή κύκλο.
   Το ορατό τμήμα κόβεται με clip-path στην ακμή του κυλίνδρου και ο καμβάς (WebGL2, χωρίς βιβλιοθήκη) ζωγραφίζει την πίσω όψη, το φως και τη σκιά.
   u = διεύθυνση προς τη γωνία, c = θέση τσακίσματος πάνω στη u, R = ακτίνα κυλίνδρου, d = p·u − c:
   d ≤ 0 επίπεδο · 0 < d < πR πάνω στον κύλινδρο · d ≥ πR αναδιπλωμένο.
   Χωρίς JavaScript ή με μειωμένη κίνηση οι σελίδες μένουν η μία κάτω από την άλλη. */
(function(){
'use strict';
var d=document,rt=d.documentElement,bi=d.querySelector('.bi');
function stat(){bi&&bi.classList.remove('gyr')}
if(!bi||!rt.classList.contains('kin'))return;
bi.classList.add('gyr');
var v=bi.querySelector('.bi-s'),fs=[].slice.call(v.querySelectorAll('.fl')),N=fs.length,gon=v.querySelector('.gon'),cv,gl,ct,ap=/[?&]apli\b/.test(location.search);
/* Χωρίς κάρτα γραφικών ο Chrome τρέχει το WebGL στον επεξεργαστή (~20 καρέ/s). Εκεί το ίδιο φύλλο σχεδιάζεται με Canvas 2D. */
function neos(){var x=d.createElement('canvas');x.className='bi-c';x.setAttribute('aria-hidden','true');return x}
cv=neos();gl=!ap&&cv.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true});
if(gl){var ei=gl.getExtension('WEBGL_debug_renderer_info'),re=String(gl.getParameter(ei?ei.UNMASKED_RENDERER_WEBGL:gl.RENDERER));if(/basic render|swiftshader|llvmpipe|software|softpipe/i.test(re)&&!/[?&]gl\b/.test(location.search))gl=null}
if(!gl){cv=neos();ct=cv.getContext('2d')}
if(!gl&&!ct){stat();return}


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
var P,U={},ix=[];
if(gl){try{P=gl.createProgram();gl.attachShader(P,sh(gl.VERTEX_SHADER,VS));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(P,0,'a');gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw gl.getProgramInfoLog(P)}
catch(e){console.warn('Selidio: '+e);gl=null;cv=neos();ct=cv.getContext('2d');if(!ct){stat();return}}}
if(gl){
['S','u','c','R','k','m','F','L'].forEach(function(n){U[n]=gl.getUniformLocation(P,n)});
var X=144,Y=96,ve=[],x,y;for(y=0;y<=Y;y++)for(x=0;x<=X;x++)ve.push(x/X,y/Y);
for(y=0;y<Y;y++)for(x=0;x<X;x++){var q=y*(X+1)+x;ix.push(q,q+1,q+X+1,q+1,q+X+2,q+X+1)}
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(ve),gl.STATIC_DRAW);
gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);
gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
gl.useProgram(P);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthFunc(gl.LEQUAL);gl.frontFace(gl.CW)}

var W,H,A0,REST,DP,FO=1500;
function metra(){var b=v.getBoundingClientRect();W=b.width;H=b.height;DP=gl?Math.min(devicePixelRatio||1,W>1700?1.5:2):1;cv.width=Math.round(W*DP);cv.height=Math.round(H*DP);if(gl)gl.viewport(0,0,cv.width,cv.height);
 var pl=W/H;A0=pl>1?.66:.98;REST=pl>1?.2:.16}
function akt(t){return Math.min(W,H)*(.085+.075*Math.sin(Math.PI*Math.min(1,t)))*Math.min(1,.35+t*4)}
function gonia(t){var R=akt(t),M=mx(A0),D=(M+R*3.7)*t,s=2*D-Math.PI*R,f=1+2*R/FO,x=W-Math.cos(A0)*s,y=H-Math.sin(A0)*s;return[W/2+(x-W/2)*f,H/2+(y-H/2)*f-R*.24]}
function mx(a){return W*Math.cos(a)+H*Math.sin(a)}
function ss(x){x=x<0?0:x>1?1:x;return x*x*(3-2*x)}

/* ένα καρέ: φύλλο k, ποσοστό t (0 κλειστό, 1 γυρισμένο), γωνία an */
function sxed(k,t,an){var el=fs[k];
 if(t<=.0005){el.style.clipPath='none';if(cv.dataset.on){if(gl){gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)}else ct.clearRect(0,0,W,H);cv.dataset.on=''}return}
 var R=akt(t),M=mx(an),u=[Math.cos(an),Math.sin(an)],c=M-(M+R*3.7)*t,Ln=Math.hypot(W,H),kk=-H*.42*Math.min(1,t*2.4)*(1-t);
 /* ακμή του κυλίνδρου όπως φαίνεται, ίδιος τύπος με τον vertex shader */
 var no=(W*u[0]+H*u[1])/2,J=14,ps=[],j,w,th,cc,n,z,f,qx,qy,g,be,bx,by;
 for(j=-J;j<=J;j++){w=j/J*.95;cc=c+kk*w*w;be=-1e9;
  for(th=0;th<2.3;th+=.1){n=cc+R*Math.sin(th)-no;z=R*(1-Math.cos(th));f=1+z/FO;qx=W/2+(u[0]*n-u[1]*w*Ln)*f;qy=H/2+(u[1]*n+u[0]*w*Ln)*f-z*.12;g=qx*u[0]+qy*u[1];if(g>be){be=g;bx=qx;by=qy}}
  ps.push(bx.toFixed(1)+'px '+by.toFixed(1)+'px')}
 var B=4*Ln;ps.push((bx-u[0]*B).toFixed(0)+'px '+(by-u[1]*B).toFixed(0)+'px');var a0=ps[0].split('px ');ps.push((a0[0]-u[0]*B).toFixed(0)+'px '+(parseFloat(a0[1])-u[1]*B).toFixed(0)+'px');
 el.style.clipPath='polygon('+ps.join(',')+')';
 cv.dataset.on='1';if(!gl){aplo(c,R,u,kk,Ln,no);return}
 gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.uniform2f(U.S,W,H);gl.uniform2f(U.u,u[0],u[1]);gl.uniform1f(U.c,c);gl.uniform1f(U.R,R);gl.uniform1f(U.k,kk);gl.uniform1f(U.F,FO);
 var ka=c-H*u[1]>0?[(c-H*u[1])/u[0],H]:[0,c/u[1]],de=c-W*u[0]>0?[W,(c-W*u[0])/u[1]]:[c/u[0],0];gl.uniform2f(U.L,-u[1]*de[0]+u[0]*de[1],-u[1]*ka[0]+u[0]*ka[1]);
 gl.disable(gl.DEPTH_TEST);gl.uniform1f(U.m,1);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_SHORT,0);
 gl.enable(gl.DEPTH_TEST);gl.uniform1f(U.m,0);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_SHORT,0)}

/* Canvas 2D: ίδια γεωμετρία. Περίγραμμα της πίσω όψης, χρώμα κατά μήκος του τσακίσματος, ζώνη φωτισμού που ακολουθεί την καμπύλη, σκιά σε μικρή εικόνα. */
var K=48,PW=K*6,XM=130,TH=80,pro,pri,zo,zp,zc,zpc,si,sc2,bb=null;
function etoima(){var x=function(w,h){var q=d.createElement('canvas');q.width=w;q.height=h;return q},i,n,th,l,w,m;
 pro=x(PW,1);pri=x(K,1);zo=x(PW+XM*2,TH);zp=x(K+XM*2,TH);si=x(8,8);sc2=si.getContext('2d');zc=zo.getContext('2d');zpc=zp.getContext('2d');
 var q=pro.getContext('2d'),a=q.createImageData(PW,1),b=pri.getContext('2d').createImageData(K,1),sm=function(e0,e1,v){v=(v-e0)/(e1-e0);v=v<0?0:v>1?1:v;return v*v*(3-2*v)};
 for(i=0;i<PW;i++){n=1-(i+.5)/K;if(n>0){th=Math.PI-Math.asin(Math.min(1,n));l=.5+.5*sm(1.35,3.05,th);w=.62*Math.exp(-Math.pow((th-2.38)*2.9,2))}else{l=1;w=0}
  m=-n/3;w+=.09*sm(0,1.4,m)*(1-sm(1.4,4,m))+.12*(1-sm(.5,1.67,m));w=Math.min(w,.7);l=1-l;var al=1-(1-l)*(1-w),g=al?w*(1)/al:0;a.data.set([g*215+5,g*230+10,g*215+40,al*255],i*4)}
 q.putImageData(a,0,0);
 for(i=0;i<K;i++){n=(i+.5)/K;b.data.set([8,18,56,(.05*n+.27*n*n*n)*255],i*4)}pri.getContext('2d').putImageData(b,0,0)}
function aplo(c,R,u,kk,Ln,no){if(!pro)etoima();
 var tx=-u[1],ty=u[0],cx=W/2,cy=H/2,PI=Math.PI,TS=1.72,f2=1+2*R/FO,i,j,w,
  D=function(x,y){w=((x-cx)*tx+(y-cy)*ty)/Ln;return x*u[0]+y*u[1]-c-kk*w*w},
  pr=function(x,y){var q=D(x,y),th=Math.min(q/R,PI),n=th<PI?R*Math.sin(th):PI*R-q,z=th<PI?R*(1-Math.cos(th)):2*R,f=1+z/FO;return[cx+(x+u[0]*(n-q)-cx)*f,cy+(y+u[1]*(n-q)-cy)*f-z*.12]},
  /* περίμετρος από την κάτω δεξιά γωνία: δε=1 προς τα πάνω, δε=0 προς τα αριστερά */
  pe=function(de,s){return de?(s<H?[W,H-s]:[Math.max(0,W-(s-H)),0]):(s<W?[W-s,H]:[0,Math.max(0,H-(s-W))])},
  to=function(de){var a=0,b=W+H,m,q;for(i=0;i<15;i++){m=(a+b)/2;q=pe(de,m);if(D(q[0],q[1])>TS*R)a=m;else b=m}return a},
  sA=to(0),sB=to(1),q=pe(0,sA),wA=((q[0]-cx)*tx+(q[1]-cy)*ty)/Ln;q=pe(1,sB);var wB=((q[0]-cx)*tx+(q[1]-cy)*ty)/Ln;
 if(D(W,H)<=TS*R){ct.clearRect(0,0,W,H);return}
 var P1=[],P2=[],x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,ad=function(L,p){L.push(p);x0=Math.min(x0,p[0]);y0=Math.min(y0,p[1]);x1=Math.max(x1,p[0]);y1=Math.max(y1,p[1])};
 /* ορατή ακμή του κυλίνδρου από το A ως το B */
 for(j=0;j<=18;j++){w=wA+(wB-wA)*j/18;var cc=c+kk*w*w,be=-1e9,bp,th;for(th=1.2;th<2.2;th+=.1){var n=cc+R*Math.sin(th)-no,z=R*(1-Math.cos(th)),f=1+z/FO,qx=cx+(u[0]*n+tx*w*Ln)*f,qy=cy+(u[1]*n+ty*w*Ln)*f-z*.12,g=qx*u[0]+qy*u[1];if(g>be){be=g;bp=[qx,qy]}}ad(P1,bp)}
 var pt=function(de,s1,rev){var L=[],a=de?H:W,m=26,k;for(k=0;k<=m;k++)L.push(s1*k/m);if(a<s1)L.push(a);L.sort(function(x,y){return x-y});if(rev)L.reverse();L.forEach(function(s){var p=pe(de,s);ad(P2,pr(p[0],p[1]))})};
 pt(1,sB,true);pt(0,sA,false);
 var S=function(g,L,o){g.beginPath();L.forEach(function(p,i){g[i||o?'lineTo':'moveTo'](p[0],p[1])})};
 if(bb)ct.clearRect(bb[0],bb[1],bb[2],bb[3]);
 /* σκιά: μικρή εικόνα, θολή, μεγεθυμένη */
 var M=R*1.6,ox=R*.18,oy=R*.45,sx=Math.max(0,x0-M),sy=Math.max(0,y0-M),ex=Math.min(W,x1+M+R),ey=Math.min(H,y1+M),sk=12,sw=Math.max(2,Math.ceil((ex-sx)/sk)),sh=Math.max(2,Math.ceil((ey-sy)/sk));
 si.width=sw;si.height=sh;sc2.filter='blur('+(R*.42/sk).toFixed(1)+'px)';sc2.setTransform(1/sk,0,0,1/sk,(ox-sx)/sk,(oy-sy)/sk);sc2.beginPath();P1.concat(P2).forEach(function(p,i){sc2[i?'lineTo':'moveTo'](p[0]+(i<19?u[0]*R*.55:0),p[1]+(i<19?u[1]*R*.55:0))});sc2.fillStyle='rgba(5,13,41,.5)';sc2.fill();
 ct.drawImage(si,sx,sy,sw*sk,sh*sk);bb=[sx-2,sy-2,ex-sx+sk+4,ey-sy+sk+4];
 /* ζώνες φωτισμού: μία γραμμή ανά βήμα κατά μήκος, μετατοπισμένη όσο καμπυλώνει το τσάκισμα */
 zc.clearRect(0,0,PW+XM*2,TH);zpc.clearRect(0,0,K+XM*2,TH);var w0=Math.min(wA,wB)-.1,w1=Math.max(wA,wB)+.1,kR=K/R;
 for(j=0;j<TH;j++){w=w0+(w1-w0)*(j+.5)/TH;var de=kk*w*w*kR;zc.drawImage(pro,0,0,PW,1,XM-de,j,PW,1);zpc.drawImage(pri,0,0,K,1,XM+de,j,K,1)}
 var zg=1+1.1*R/FO,bas=function(si2){var n0=c-no;return[u[0]*si2*R/K*zg,u[1]*si2*R/K*zg,tx*Ln*(w1-w0)/TH*f2,ty*Ln*(w1-w0)/TH*f2,cx+(u[0]*n0+tx*w0*Ln)*zg,cy+(u[1]*n0+ty*w0*Ln)*zg-R*.13]},m=bas(1);
 /* μπροστινή όψη που καμπυλώνει */
 ct.save();ct.beginPath();P1.forEach(function(p,i){ct[i?'lineTo':'moveTo'](p[0],p[1])});var e=P1[18],e0=P1[0];ct.lineTo(e[0]-u[0]*R*3+tx*-R,e[1]-u[1]*R*3-ty*R);ct.lineTo(e0[0]-u[0]*R*3+tx*R,e0[1]-u[1]*R*3+ty*R);ct.clip();ct.transform(m[0],m[1],m[2],m[3],m[4],m[5]);ct.drawImage(zp,-XM,0);ct.restore();
 /* πίσω όψη */
 S(ct,P1);P2.forEach(function(p){ct.lineTo(p[0],p[1])});ct.closePath();ct.save();ct.clip();
 var la=wA*Ln*f2,lb=wB*Ln*f2,G=ct.createLinearGradient(cx+tx*la,cy+ty*la,cx+tx*lb,cy+ty*lb);
 G.addColorStop(0,'#92d5e0');G.addColorStop(.28,'#3197e0');G.addColorStop(.66,'#3c55e0');G.addColorStop(1,'#212dbd');ct.fillStyle=G;ct.fillRect(x0-1,y0-1,x1-x0+2,y1-y0+2);
 m=bas(-1);ct.transform(m[0],m[1],m[2],m[3],m[4],m[5]);ct.drawImage(zo,-K-XM,0);ct.restore();
 S(ct,P2);ct.strokeStyle='rgba(255,255,255,.8)';ct.lineWidth=1.6;ct.stroke()}

/* πρόοδος 0..1 του επάνω φύλλου, με ορμή (κρίσιμη απόσβεση, χωρίς αναπήδηση) */
var cp=0,tp=0,vp=0,rs=0,vr=0,rt0=0,raf=0,la=0,see=false,tm=0,ex=0,bar=bi.querySelector('.adr a'),bx=bi.querySelector('.adr span'),fo=-1;
function titlos(e){var l=e.querySelector('.fl-n');if(!bar||bar.href===l.href)return;bar.href=l.href;bar.innerHTML=l.innerHTML;bx.textContent=e.dataset.x||''}
function seira(){fs.forEach(function(e,i){e.style.zIndex=N-i;e.classList.toggle('kr',i>1);if(i)e.style.clipPath='none';if(i<3||i===N-1){var m=e.querySelector('img');if(m.loading==='lazy'&&(see||i<2))m.loading='eager'}});titlos(fs[0])}
function kare(now){raf=0;var dt=Math.min(.034,(now-la)/1000||.016),w=5.4;la=now;
 vp+=(-2*w*vp-w*w*(cp-tp))*dt;cp+=vp*dt;w=3.4;vr+=(-2*w*vr-w*w*(rs-rt0))*dt;rs+=vr*dt;
 if(tp===1&&cp>.985){fs.push(fs.shift());cp=tp=vp=rs=vr=0;seira();epomeno()}
 else if(tp===0&&cp<.0015&&Math.abs(vp)<.002&&cp!==0){cp=vp=0;epomeno()}
 var e=ss(cp);if(cp>.45&&tp===1)titlos(fs[1]);
 sxed(0,Math.min(1,rs*(1-e)+e*1.02),A0+.16*Math.sin(Math.PI*e));
 if(cp!==tp||Math.abs(vr)+Math.abs(rs-rt0)>.0004)zita()}
function zita(){if(!raf&&W)raf=requestAnimationFrame(kare)}
function arxi(){la=performance.now();zita()}
/* γυρίζει μόνο του όσο φαίνεται· το πάτημα στη γωνία ή το σύρσιμο το προχωρά */
function epomeno(){clearTimeout(tm);if(see&&!d.hidden&&!(bar&&bar.matches(':focus-visible')))tm=setTimeout(function(){if(cp===0&&tp===0){tp=1;arxi()}},2600)}
function pros(){if(cp!==0)return;clearTimeout(tm);tp=1;arxi()}
function piso(){if(cp!==0)return;clearTimeout(tm);fs.unshift(fs.pop());cp=.98;tp=0;rs=vr=0;seira();arxi()}
gon.addEventListener('click',function(e){e.stopPropagation();if(!ex)pros()});
var px=null,py;v.addEventListener('pointerdown',function(e){px=e.clientX;py=e.clientY;ex=0});
v.addEventListener('pointermove',function(e){if(px===null)return;var x=e.clientX-px;if(Math.abs(x)>34&&Math.abs(x)>Math.abs(e.clientY-py)*1.4){px=null;ex=1;x<0?pros():piso()}});
addEventListener('pointerup',function(){px=null});v.addEventListener('pointercancel',function(){px=null});
v.addEventListener('click',function(){if(ex){ex=0;return}open(fs[0].querySelector('.fl-n').href,'_blank','noopener')});v.addEventListener('dragstart',function(e){e.preventDefault()});
if(gl)cv.addEventListener('webglcontextlost',function(e){e.preventDefault();clearTimeout(tm);cancelAnimationFrame(raf);fs.forEach(function(f){f.style.clipPath='none';f.classList.remove('kr')});cv.remove();stat()});
v.insertBefore(cv,gon);metra();seira();
var rz;new ResizeObserver(function(){clearTimeout(rz);rz=setTimeout(function(){metra();rt0=see?REST:0;arxi()},80)}).observe(v);
new IntersectionObserver(function(l){see=l[0].isIntersecting;if(see){seira();rt0=REST;arxi();epomeno()}else{clearTimeout(tm);rt0=0;arxi()}},{threshold:.3}).observe(v);
d.addEventListener('visibilitychange',epomeno);
})();
