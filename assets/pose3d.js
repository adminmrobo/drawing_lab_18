/* ===================== 포즈 구조도 (입체 인형 + 관절점 17개) =====================
   길이는 키를 1로 둔 비율. ANSUR II(2012) 여성 1,986명 평균에서 계산:
   위팔 31.12 · 아래팔 24.13 · 손 18.11 · 발 24.63 · 엉덩이 옆뼈 높이 84.54 · 무릎 44.90/43.78 · 복사뼈 6.27 · 어깨 너비 36.53 · 엉덩이 너비 35.38 · 키 162.85 (cm)
   좌표: x = 보는 사람 오른쪽, y = 위, z = 보는 사람 쪽. R = 인물의 오른쪽(정면에서 화면 왼쪽), L = 인물의 왼쪽 */
(function(G){
var B={ua:.191,fa:.148,hand:.111,foot:.151,th:.247,sh:.2335,ank:.0385,sw:.098,hw:.052,lo:.115,up:.178,head:.134};
function add(a,b){return [a[0]+b[0],a[1]+b[1],a[2]+b[2]];}function sub(a,b){return [a[0]-b[0],a[1]-b[1],a[2]-b[2]];}function mul(a,k){return [a[0]*k,a[1]*k,a[2]*k];}
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}function crs(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}function len(a){return Math.sqrt(dot(a,a));}function nz(a){var l=len(a)||1;return mul(a,1/l);}
function mix(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];}
function fr(u,f){u=nz(u);f=nz(sub(f,mul(u,dot(f,u))));return {u:u,f:f,l:crs(u,f)};}
/* 두 마디 역산: 끝점과 굽는 방향에서 가운데 관절을 구한다 */
function ik(a,t,L1,L2,pole){var d=sub(t,a),D=Math.min(len(d),(L1+L2)*.999),n=nz(d);var c=(L1*L1+D*D-L2*L2)/(2*L1*D),h=L1*Math.sqrt(Math.max(0,1-c*c));var p=nz(sub(pole,mul(n,dot(pole,n))));var k=add(a,add(mul(n,L1*c),mul(p,h)));return [nz(sub(k,a)),nz(sub(add(a,mul(n,D)),k))];}
function solve(q){var P=fr(q.pu||[0,1,0],q.pf||[0,0,1]),K=fr(q.cu||[0,1,0],q.cf||q.pf||[0,0,1]),N=fr(q.hu||[0,1,0],q.hf||q.cf||q.pf||[0,0,1]);
  var o={P:P,K:K,N:N,bones:{},hand:{},ft:{}},J=o.J={};J.pel=[0,q.ph||.519,0];J.w=add(J.pel,mul(nz(add(P.u,mul(K.u,.35))),B.lo));J.n=add(J.w,mul(K.u,B.up));
  [['R',-1],['L',1]].forEach(function(s){var S=s[0],k=s[1],A=q[S]||{};var rise=A.up||0;
    var ua=A.ua,g=Math.max(0,ua?nz(ua)[1]:0);J['s'+S]=add(J.n,add(mul(K.l,k*(B.sw-g*.018)),add(mul(K.u,-.012+g*.032+rise),mul(K.f,A.fw||0))));
    var d=A.to?ik(J['s'+S],A.to,B.ua,B.fa,A.k||[k*.6,-.6,-.5]):[nz(ua||[k*.1,-1,.02]),nz(A.fa||[k*.04,-1,.1])];o.bones['ua'+S]=d[0];o.bones['fa'+S]=d[1];o.bones['ha'+S]=nz(A.ha||d[1]);o.hand[S]=A.h||'rest';
    J['h'+S]=add(J.pel,mul(P.l,k*B.hw));var E=q[S.toLowerCase()]||{at:[k*.07,0]};
    var e=E.at?ik(J['h'+S],[E.at[0],B.ank+(E.hl||0),E.at[1]],B.th,B.sh,E.k||add(P.f,mul(P.l,k*.25))):[nz(E.th),nz(E.sh)];o.bones['th'+S]=e[0];o.bones['sh'+S]=e[1];o.bones['ft'+S]=nz(E.ft||(E.at?add(P.f,mul(P.l,k*.35)):[0,-.5,.8]));o.ft[S]=!!E.at;});
  return fk(o,q.air||0);}
function fk(o,air){var J=o.J,b=o.bones;['R','L'].forEach(function(S){J['e'+S]=add(J['s'+S],mul(b['ua'+S],B.ua));J['wr'+S]=add(J['e'+S],mul(b['fa'+S],B.fa));J['k'+S]=add(J['h'+S],mul(b['th'+S],B.th));J['a'+S]=add(J['k'+S],mul(b['sh'+S],B.sh));J['t'+S]=add(J['a'+S],add(mul(b['ft'+S],B.foot*.68),[0,-B.ank*.55*Math.max(0,1-Math.abs(b['ft'+S][1])),0]));});
  J.hd=add(J.n,add(mul(o.K.u,.038),mul(o.N.u,.078)));J.top=add(J.hd,mul(o.N.u,.068));J.nose=add(J.hd,add(mul(o.N.f,.052),mul(o.N.u,-.012)));
  var low=1e9;['R','L'].forEach(function(S){low=Math.min(low,J['a'+S][1]-B.ank,J['t'+S][1]-.012,J['k'+S][1]-.036,J['wr'+S][1]-.05);});for(var k in J)J[k]=add(J[k],[0,air-low,0]);o.air=air;
  var m=[[J.hd,.081],[mix(J.n,J.pel,.5),.497]];['R','L'].forEach(function(S){m.push([mix(J['s'+S],J['e'+S],.436),.028],[mix(J['e'+S],J['wr'+S],.68),.022],[mix(J['h'+S],J['k'+S],.433),.1],[mix(J['k'+S],J['a'+S],.606),.061]);});
  o.com=m.reduce(function(a,z){return add(a,mul(z[0],z[1]));},[0,0,0]);return o;}
/* 두 자세 사이: 뼈의 방향만 섞고 길이는 그대로 둔다 */
function blend(a,b,t){if(t<=0)return a;if(t>=1)return b;var o={bones:{},hand:t<.5?a.hand:b.hand,ft:{},J:{}};function bf(x,y){return fr(mix(x.u,y.u,t),mix(x.f,y.f,t));}o.P=bf(a.P,b.P);o.K=bf(a.K,b.K);o.N=bf(a.N,b.N);for(var k in a.bones)o.bones[k]=nz(add(mix(a.bones[k],b.bones[k],t),[0,0,1e-4]));
  ['pel','w','n','sR','sL','hR','hL'].forEach(function(k){o.J[k]=mix(sub(a.J[k],a.J.pel),sub(b.J[k],b.J.pel),t);});var px=mix(sub(a.J.pel,a.J.aL),sub(b.J.pel,b.J.aL),t);for(var j in o.J)o.J[j]=add(o.J[j],[px[0],0,px[2]]);return fk(o,a.air+(b.air-a.air)*t);}
/* 카메라 */
function cam(o,v){v=v||{};var y=(v.yaw||0)*Math.PI/180,p=(v.pitch||0)*Math.PI/180,D=v.dist||3.2;var J=o.J,mn=[9,9,9],mx=[-9,-9,-9];for(var k in J)for(var i=0;i<3;i++){mn[i]=Math.min(mn[i],J[k][i]);mx[i]=Math.max(mx[i],J[k][i]);}
  var c=mix(mn,mx,.5);c[1]=(Math.min(mn[1],0)+mx[1])/2;var f=[-Math.sin(y)*Math.cos(p),-Math.sin(p),-Math.cos(y)*Math.cos(p)],r=[Math.cos(y),0,-Math.sin(y)],u=crs(r,f);var e=sub(c,mul(f,D));var C={e:e,f:f,r:r,u:u,D:D,s:1,ox:0,oy:0};
  var a=1e9,b=-1e9,d=1e9,h=-1e9;var L=[];for(var q in J)L.push(q);L.forEach(function(q){var m=q==='top'?.02:q[0]==='w'&&q.length>1?.075:.05;var z=raw(C,J[q]),g=m/z[2];a=Math.min(a,z[0]-g);b=Math.max(b,z[0]+g);d=Math.min(d,z[1]-g);h=Math.max(h,z[1]+g);});
  var asp=v.asp||.72,pad=v.pad||1.1;C.ox=(a+b)/2;C.oy=(d+h)/2;C.s=Math.max((h-d)/2*pad,(b-a)/2/asp*pad);C.asp=asp;return C;}
function raw(C,p){var d=sub(p,C.e),z=dot(d,C.f);return [dot(d,C.r)/z,dot(d,C.u)/z,z];}
function proj(C,p,W,H){var q=raw(C,p);return [W/2+(q[0]-C.ox)/C.s*H/2,H/2-(q[1]-C.oy)/C.s*H/2,q[2]];}
/* 관절점 17개(COCO 순서): 코·눈·귀·어깨·팔꿈치·손목·엉덩이·무릎·발목 */
function kp17(o){var J=o.J,N=o.N;function h(l,u,f){return add(J.hd,add(mul(N.l,l),add(mul(N.u,u),mul(N.f,f))));}return [J.nose,h(.018,.008,.046),h(-.018,.008,.046),h(.046,-.002,0),h(-.046,-.002,0),J.sL,J.sR,J.eL,J.eR,J.wrL,J.wrR,J.hL,J.hR,J.kL,J.kR,J.aL,J.aR];}
var EDGE=[[5,7,'#e03131'],[7,9,'#f76707'],[6,8,'#f59f00'],[8,10,'#fab005'],[5,6,'#94d82d'],[5,11,'#40c057'],[6,12,'#12b886'],[11,12,'#15aabf'],[11,13,'#228be6'],[13,15,'#4c6ef5'],[12,14,'#7950f2'],[14,16,'#be4bdb'],[0,5,'#adb5bd'],[0,6,'#adb5bd']];
function skel(o,C,W,H,op){op=op||{};var K=kp17(o).map(function(p){return proj(C,p,W,H);}),w=H*(op.w||.0125),s='';var E=EDGE.slice().sort(function(a,b){return (K[b[0]][2]+K[b[1]][2])-(K[a[0]][2]+K[a[1]][2]);});var F=function(n){return n.toFixed(1);};
  E.forEach(function(e){var a=K[e[0]],b=K[e[1]];s+='<line x1="'+F(a[0])+'" y1="'+F(a[1])+'" x2="'+F(b[0])+'" y2="'+F(b[1])+'" stroke="'+e[2]+'" stroke-width="'+F(w)+'" stroke-linecap="round"/>';});
  [5,6,7,8,9,10,11,12,13,14,15,16,0].forEach(function(i){s+='<circle cx="'+F(K[i][0])+'" cy="'+F(K[i][1])+'" r="'+F(w*.62)+'" fill="'+(op.dark?'#fff':'#16212b')+'"/>';});
  if(op.com){var c=proj(C,o.com,W,H),g=proj(C,[o.com[0],0,o.com[2]],W,H);s+='<line x1="'+F(c[0])+'" y1="'+F(c[1])+'" x2="'+F(g[0])+'" y2="'+F(g[1])+'" stroke="#e0337f" stroke-width="'+F(w*.5)+'" stroke-dasharray="'+F(w*1.6)+' '+F(w)+'"/><circle cx="'+F(c[0])+'" cy="'+F(c[1])+'" r="'+F(w*.95)+'" fill="#fff" stroke="#e0337f" stroke-width="'+F(w*.5)+'"/>';}
  return s;}
/* 인형의 살: 원뿔 마디와 타원체 목록 */
function flesh(o,hs){var J=o.J,b=o.bones,C=[],E=[];hs=hs||1;function c(a,ra,z,rb,g){C.push([a,ra,z,rb,g]);}function at(p,F,l,u,f){return add(p,add(mul(F.l,l),add(mul(F.u,u),mul(F.f,f))));}
  var P=o.P,K=o.K,N=o.N;
  E.push([at(J.w,K,0,.082,.002),[.076,.098,.056],1,0]);E.push([at(J.pel,P,0,.03,-.004),[.09,.066,.058],0,0]);E.push([mix(J.pel,J.w,.92),[.067,.07,.047],1,0]);
  [-1,1].forEach(function(k){E.push([at(J.w,K,k*.036,.088,.046),[.034,.036,.034],1,0]);E.push([at(J.pel,P,k*.042,-.018,-.032),[.05,.056,.046],0,0]);});
  var hc=add(J.hd,mul(N.u,(hs-1)*.05));E.push([at(hc,N,0,.018*hs,-.006),[.047*hs,.05*hs,.057*hs],2,1]);E.push([at(hc,N,0,-.022*hs,.012),[.034*hs,.044*hs,.041*hs],2,1]);E.push([at(hc,N,0,-.012*hs,.053*hs),[.006,.012,.008],2,1]);
  c(at(J.n,K,0,-.01,-.012),.03,add(J.hd,mul(N.u,-.03)),.026,1);
  ['R','L'].forEach(function(S){var k=S==='R'?-1:1;var s=J['s'+S],e=J['e'+S],w=J['wr'+S],h=J['h'+S],n=J['k'+S],a=J['a'+S];
    c(at(J.n,K,k*.02,-.012,-.008),.028,s,.029,0);c(s,.0315,mix(s,e,.45),.0255,2);c(mix(s,e,.45),.0255,e,.0205,2);c(e,.0205,mix(e,w,.28),.0225,2);c(mix(e,w,.28),.0225,w,.0135,2);
    var hd=b['ha'+S],sd=nz(crs(hd,Math.abs(dot(hd,[0,0,1]))>.8?K.u:K.f));if(dot(sd,K.l)*k>0)sd=mul(sd,-1);var kind=o.hand[S];
    if(kind==='fist'){c(add(w,mul(hd,.02)),.021,add(w,mul(hd,.046)),.0245,2);c(add(w,add(mul(hd,.03),mul(sd,.02))),.0095,add(w,add(mul(hd,.056),mul(sd,.012))),.009,2);}
    else{var sp=kind==='open'?1:.35;c(add(w,mul(hd,.012)),.0145,add(w,mul(hd,.048)),.018,2);[-1.1,-.36,.36,1.1].forEach(function(q,i){var r=add(w,add(mul(hd,.052),mul(sd,q*.0125))),L=[.044,.054,.057,.05][i];c(r,.0076,add(r,mul(nz(add(hd,mul(sd,q*.3*sp))),L)),.0058,2);});c(add(w,add(mul(hd,.02),mul(sd,.014))),.0095,add(w,add(mul(hd,.052),mul(sd,.02+.018*sp))),.0068,2);}
    c(add(h,mul(P.l,k*.006)),.056,mix(h,n,.5),.044,3);c(mix(h,n,.5),.044,n,.0315,3);c(n,.0315,add(mix(n,a,.28),mul(nz(crs(b['sh'+S],crs(b['ft'+S],b['sh'+S]))),-.009)),.0335,3);c(add(mix(n,a,.28),mul(nz(crs(b['sh'+S],crs(b['ft'+S],b['sh'+S]))),-.009)),.0335,a,.019,3);
    var f=b['ft'+S],dn=nz(crs(crs(f,b['sh'+S]),f));if(dot(dn,b['sh'+S])<0)dn=mul(dn,-1);var heel=add(a,add(mul(f,-.022),mul(dn,.018)));c(a,.019,heel,.0195,3);c(add(a,mul(f,.005)),.019,add(add(a,mul(f,.072)),mul(dn,.018)),.0165,3);c(add(add(a,mul(f,.072)),mul(dn,.018)),.0168,add(add(a,mul(f,.108)),mul(dn,.0255)),.0118,3);});
  return {C:C,E:E,F:[P,K,N]};}
var NC=52,NE=10;
var FS='precision highp float;uniform vec2 R;uniform vec3 ce,cf,cr,cu;uniform vec4 cw;uniform vec4 A['+NC+'],Z['+NC+'];uniform vec3 Ec['+NE+'],Er['+NE+'];uniform float Ef['+NE+'];uniform vec3 X[3],Y[3],W[3];uniform vec3 jp[8],jd[8];uniform vec3 wp,co;uniform float sg,bga,ln;uniform float gr['+NC+'];\n'
+'float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}\n'
+'float cn(vec3 p,vec4 a,vec4 b){vec3 d=b.xyz-a.xyz,q=p-a.xyz;float h=clamp(dot(q,d)/max(dot(d,d),1e-6),0.,1.);return length(q-d*h)-mix(a.w,b.w,h);}\n'
+'float el(vec3 p,vec3 c,vec3 r,float f){vec3 q=p-c;vec3 x,y,z;if(f<.5){x=X[0];y=Y[0];z=W[0];}else if(f<1.5){x=X[1];y=Y[1];z=W[1];}else{x=X[2];y=Y[2];z=W[2];}vec3 l=vec3(dot(q,x),dot(q,y),dot(q,z));float k0=length(l/r),k1=length(l/(r*r));return k0*(k0-1.)/max(k1,1e-4);}\n'
+'vec4 part(vec3 p){float t=1e3,h=1e3,a=1e3,g=1e3;for(int i=0;i<7;i++){float d=el(p,Ec[i],Er[i],Ef[i]);if(i<3)t=sm(t,d,.05);else t=sm(t,d,.022);}for(int i=7;i<NEE;i++)h=sm(h,el(p,Ec[i],Er[i],Ef[i]),.02);for(int i=0;i<NCC;i++){if(gr[i]<-.5)continue;float d=cn(p,A[i],Z[i]);if(gr[i]<.5)t=sm(t,d,.045);else if(gr[i]<1.5)h=sm(h,d,.014);else if(gr[i]<2.5)a=sm(a,d,.007);else g=sm(g,d,.014);}return vec4(t,h,a,g);}\n'.replace(/NEE/g,NE).replace(/NCC/g,NC)
+'float mp(vec3 p){vec4 q=part(p);return sm(sm(sm(q.x,q.w,.034),q.z,.018),q.y,.022);}\n'
+'void main(){vec2 u=(gl_FragCoord.xy/R*2.-1.);vec2 s=vec2(u.x*cw.w*cw.x+cw.y,u.y*cw.x+cw.z);vec3 rd=normalize(cf+cr*s.x+cu*s.y);float t=max(length(ce)-1.6,.12),d=0.,mnd=1.;bool hit=false;for(int i=0;i<90;i++){d=mp(ce+rd*t);mnd=min(mnd,d/t);if(d<.0006){hit=true;break;}t+=d*.92;if(t>length(ce)+2.)break;}\n'
+'vec3 bg=vec3(1.);float al=bga;if(!hit){if(mnd<cw.x*.0042){gl_FragColor=vec4(.13,.16,.23,1.);return;}if(sg>.5&&rd.y<-.001){float q=-ce.y/rd.y;vec3 g=ce+rd*q;float o=mp(g+vec3(0.,.004,0.));float k=.42*exp(-max(o,0.)*26.)+.10*exp(-max(o,0.)*6.);if(bga<.5){gl_FragColor=vec4(.10,.13,.20,k);return;}bg=mix(vec3(1.),vec3(.45,.50,.62),k*1.5);}gl_FragColor=vec4(bg*al,al);return;}\n'
+'vec3 p=ce+rd*t;vec2 e=vec2(.0009,-.0009);vec3 n=normalize(e.xyy*mp(p+e.xyy)+e.yyx*mp(p+e.yyx)+e.yxy*mp(p+e.yxy)+e.xxx*mp(p+e.xxx));vec4 q=part(p);float m=min(min(q.x,q.y),min(q.z,q.w));bool tor=q.x<=m+.0015;bool hed=!tor&&q.y<=m+.0005;\n'
+'vec3 c=tor?vec3(.56,.66,.80):vec3(.93,.87,.82);if(hed)c=vec3(.95,.89,.84);float nv=dot(n,-rd);vec3 L=normalize(-cr*.45+cu*.75-cf*.75);float df=dot(n,L)*.5+.5;df=df*df;float ao=clamp(.45+.55*mp(p+n*.03)/.03,0.,1.);float f1=smoothstep(.30,.36,df);c*=mix(.70,1.02,.45*df+.55*f1)*mix(.78,1.,ao);c+=.06*(1.-f1)*vec3(.3,.4,.8)*.5;\n'
+'if(ln>.5){float w=.0016;vec3 kc=vec3(.86,.18,.42);if(tor){bool up=dot(p-wp,Y[1])>0.;float x=up?dot(p-wp,X[1]):dot(p-wp,X[0]);if(abs(x)<w)c=mix(c,kc,.85);if(abs(dot(p-wp,Y[1]))<w)c=mix(c,vec3(.12,.2,.45),.7);}if(hed){vec3 o=p-Ec[7];if(abs(dot(o,X[2]))<w*.8&&dot(o,W[2])>0.)c=mix(c,kc,.85);if(abs(dot(o,Y[2])+.020)<w*.8&&dot(o,W[2])>0.)c=mix(c,kc,.6);}for(int i=0;i<8;i++){vec3 o=p-jp[i];if(length(o)<.045&&abs(dot(o,jd[i]))<w*.9)c=mix(c,vec3(.12,.2,.45),.6);}}\n'
+'c=mix(vec3(.24,.27,.36),c,mix(.45,1.,smoothstep(.03,.22,nv)));gl_FragColor=vec4(c,1.);}';
function gl3(cv){var g=cv.getContext('webgl',{antialias:false,preserveDrawingBuffer:true,premultipliedAlpha:false,alpha:true});if(!g)return null;function sh(t,s){var o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(o));return o;}
  var p=g.createProgram();try{g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));g.attachShader(p,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw new Error(g.getProgramInfoLog(p));}catch(e){if(window.console)console.warn('pose3d',e.message);return null;}
  g.useProgram(p);var b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');var la=g.getAttribLocation(p,'a');g.enableVertexAttribArray(la);g.vertexAttribPointer(la,2,g.FLOAT,false,0,0);var U={};function u(n){return U[n]||(U[n]=g.getUniformLocation(p,n));}
  return function(o,C,op){op=op||{};var f=flesh(o,op.hs),fl=function(a){return new Float32Array([].concat.apply([],a));};g.viewport(0,0,cv.width,cv.height);g.uniform2f(u('R'),cv.width,cv.height);g.uniform3fv(u('ce'),C.e);g.uniform3fv(u('cf'),C.f);g.uniform3fv(u('cr'),C.r);g.uniform3fv(u('cu'),C.u);g.uniform4f(u('cw'),C.s,C.ox,C.oy,cv.width/cv.height);
    var a=[],z=[],gr=[];for(var i=0;i<NC;i++){var c=f.C[i];if(c){a.push(c[0].concat(c[1]));z.push(c[2].concat(c[3]));gr.push(c[4]);}else{a.push([0,0,0,0]);z.push([0,1,0,0]);gr.push(-1);}}g.uniform4fv(u('A[0]'),fl(a));g.uniform4fv(u('Z[0]'),fl(z));g.uniform1fv(u('gr[0]'),new Float32Array(gr));
    g.uniform3fv(u('Ec[0]'),fl(f.E.map(function(e){return e[0];})));g.uniform3fv(u('Er[0]'),fl(f.E.map(function(e){return e[1];})));g.uniform1fv(u('Ef[0]'),new Float32Array(f.E.map(function(e){return e[2];})));
    g.uniform3fv(u('X[0]'),fl(f.F.map(function(q){return q.l;})));g.uniform3fv(u('Y[0]'),fl(f.F.map(function(q){return q.u;})));g.uniform3fv(u('W[0]'),fl(f.F.map(function(q){return q.f;})));
    var J=o.J,b=o.bones,jp=[],jd=[];['R','L'].forEach(function(S){jp.push(J['e'+S],J['wr'+S],J['k'+S],J['a'+S]);jd.push(nz(add(b['ua'+S],b['fa'+S])),b['fa'+S],nz(add(b['th'+S],b['sh'+S])),b['sh'+S]);});g.uniform3fv(u('jp[0]'),fl(jp));g.uniform3fv(u('jd[0]'),fl(jd));
    g.uniform3fv(u('wp'),J.w);g.uniform1f(u('sg'),op.shadow===false?0:1);g.uniform1f(u('bga'),op.clear?0:1);g.uniform1f(u('ln'),op.lines===false?0:1);g.disable(g.BLEND);g.drawArrays(g.TRIANGLES,0,3);};}
function deg(a,b){return Math.round(Math.acos(Math.max(-1,Math.min(1,dot(a,b))))*180/Math.PI);}
function info(o,C){var J=o.J,b=o.bones,s=function(p,q){var a=proj(C,p,100*C.asp,100),z=proj(C,q,100*C.asp,100);if(a[0]>z[0]){var t=a;a=z;z=t;}if(Math.abs(dot(sub(p,q),C.f))>.78*len(sub(p,q)))return null;return Math.round(Math.atan2(a[1]-z[1],z[0]-a[0])*180/Math.PI)||0;};
  var P=[];['R','L'].forEach(function(S){var a=J['a'+S],t=J['t'+S],f=b['ft'+S];if(a[1]-B.ank<.02)P.push([a[0]-f[0]*.04,a[2]-f[2]*.04]);if(t[1]-.012<.03)P.push([t[0]+f[0]*.02,t[2]+f[2]*.02],[t[0]-f[2]*.028,t[2]+f[0]*.028],[t[0]+f[2]*.028,t[2]-f[0]*.028]);if(J['k'+S][1]<.05)P.push([J['k'+S][0],J['k'+S][2]]);if(J['wr'+S][1]<.09)P.push([J['wr'+S][0],J['wr'+S][2]]);});
  var c=[o.com[0],o.com[2]],ins=null;if(o.air<.01&&P.length>2){P.sort(function(a,z){return a[0]-z[0]||a[1]-z[1];});var x=function(a,z,q){return (z[0]-a[0])*(q[1]-a[1])-(z[1]-a[1])*(q[0]-a[0]);},h=[],k;[P,P.slice().reverse()].forEach(function(L){k=h.length;L.forEach(function(q){while(h.length>=k+2&&x(h[h.length-2],h[h.length-1],q)<=0)h.pop();h.push(q);});h.pop();});ins=h.every(function(a,i){return x(a,h[(i+1)%h.length],c)>=-.0004;});}
  return {sh:s(J.sR,J.sL),hp:s(J.hR,J.hL),eR:deg(b.uaR,b.faR),eL:deg(b.uaL,b.faL),kR:deg(b.thR,b.shR),kL:deg(b.thL,b.shL),ins:ins,air:o.air>.01};}
G.POSE3D={info:info,B:B,solve:solve,blend:blend,cam:cam,proj:proj,kp17:kp17,skel:skel,gl3:gl3,EDGE:EDGE};
})(window);
/* 주요 자세. 두 발을 디딘 다리는 at(발 자리)로, 뜬 다리와 팔은 방향으로 적는다. v = 기본 카메라 */
(function(G){var F='fist',O='open';
G.POSES={
attn:{ph:.519,r:{at:[-.05,0],ft:[-.25,0,1]},l:{at:[.05,0],ft:[.25,0,1]},R:{ua:[-.14,-1,0],fa:[-.05,-1,.06]},L:{ua:[.14,-1,0],fa:[.05,-1,.06]}},
guard:{ph:.468,pu:[-.13,1,.02],pf:[-.35,0,1],cu:[.10,1,.05],cf:[-.45,0,1],hf:[-.2,-.05,1],r:{at:[-.19,.12],k:[-.5,0,1],ft:[-.75,0,.65]},l:{at:[.19,-.09],k:[.35,0,1],ft:[.45,0,.9]},R:{ua:[-.45,-.8,.3],fa:[.18,.85,.45],h:F},L:{ua:[.4,-.85,.35],fa:[-.35,.45,.8],h:F}},
jump:{air:.17,pu:[-.2,1,0],pf:[-.15,0,1],cu:[-.10,1,.05],cf:[-.1,0,1],hu:[.05,1,0],r:{th:[-.5,.12,.8],sh:[.12,-1,-.12],ft:[-.05,-.75,.6]},l:{th:[.34,-.93,.05],sh:[.3,-.92,-.25],ft:[.3,-.8,.45]},R:{ua:[-.35,.92,.1],fa:[-.12,1,.05],h:F},L:{ua:[.5,-.8,.15],fa:[-.05,.55,.8],h:F}},
sdodge:{ph:.485,pu:[-.16,1,.02],pf:[.25,0,1],cu:[-.5,.86,-.02],cf:[.45,0,1],hu:[-.12,1,.05],hf:[.75,-.05,.7],r:{at:[-.27,-.03],k:[-.1,0,1],ft:[-.6,0,.7]},l:{at:[.13,.05],k:[.5,0,1],ft:[.7,0,.6]},R:{ua:[-.2,-.97,-.1],fa:[-.4,-.88,.25],h:O},L:{ua:[.72,-.6,-.15],fa:[.8,-.5,.25],h:O}},
spin:{ph:.556,pu:[.12,1,0],pf:[.35,0,1],cu:[.22,1,.02],cf:[.1,0,1],hu:[-.05,1,0],l:{at:[-0.017,-0.058],hl:.045,ft:[.45,-.45,.8]},r:{th:[-.1,-.96,-.12],sh:[-.72,-.35,-.6],ft:[-.8,-.45,-.3]},R:{ua:[-.75,-.55,.05],fa:[-.8,-.45,.2],h:O},L:{ua:[.85,.3,0],fa:[.95,.12,.15],h:O}},
block:{ph:.40,cu:[.02,1,.04],cf:[.1,0,1],r:{at:[-.24,.03],k:[-.75,0,.8],ft:[-.7,0,.7]},l:{at:[.24,-.02],k:[.75,0,.8],ft:[.7,0,.7]},R:{ua:[-.5,-.45,.65],fa:[.12,1,.12],h:F},L:{ua:[.35,-.85,.35],fa:[-.12,.35,.92],h:F}},
chamber:{ph:.519,pu:[.15,1,0],cu:[.12,1,0],pf:[-.2,0,1],cf:[-.3,0,1],l:{at:[-0.045,-0.037],ft:[.55,0,.8]},r:{th:[-.72,.38,.6],sh:[.35,-.9,-.15],ft:[-.3,-.35,.85]},R:{ua:[-.45,-.8,.3],fa:[.1,.8,.6],h:F},L:{ua:[.4,-.85,.35],fa:[-.25,.65,.7],h:F}},
kick:{ph:.549,pu:[.62,.78,0],pf:[-.05,0,1],cu:[.78,.62,.05],cf:[-.15,0,1],hu:[.4,.92,0],hf:[-.7,-.05,.7],l:{at:[0.01,-0.033],ft:[.7,0,.7]},r:{th:[-.985,.12,.1],sh:[-.98,.18,.04],ft:[-.12,.35,.93]},R:{ua:[-.55,-.55,.45],fa:[-.15,.85,.5],h:F},L:{ua:[.25,-.85,.4],fa:[-.2,.75,.6],h:F}},
punchcam:{ph:.36,pu:[0,1,.12],pf:[.2,0,1],cu:[-.03,.93,.34],cf:[.7,0,1],hu:[.1,1,.1],hf:[0,-.05,1],r:{at:[-.27,.08],k:[-.75,0,.8],ft:[-.7,0,.7]},l:{at:[.29,-.1],k:[.7,0,.8],ft:[.75,0,.6]},R:{ua:[-.10,-.08,1],fa:[-.03,-.02,1],h:F},L:{ua:[.5,-.8,.1],fa:[-.05,.85,.5],h:F},v:{dist:.78,yaw:0,pitch:3}},
palmcam:{ph:.37,pf:[-.35,0,1],cu:[-.05,.95,.25],cf:[-.75,0,1],hu:[-.12,1,.05],hf:[-.1,-.05,1],r:{at:[-.3,-.08],k:[-.75,0,.7],ft:[-.75,0,.65]},l:{at:[.25,.14],k:[.6,0,.9],ft:[.55,0,.85]},R:{ua:[-.8,.12,-.6],fa:[-.8,.3,-.5],h:O},L:{ua:[.22,-.12,1],fa:[.12,.0,1],ha:[.05,.8,.6],h:O},v:{dist:.82,yaw:0,pitch:3}},
triangle:{ph:.485,pu:[-.05,1,0],cu:[.03,1,0],r:{at:[-.21,0],ft:[-.6,0,.8]},l:{at:[.21,0],ft:[.6,0,.8]},R:{ua:[-.62,.78,.03],fa:[-.5,.86,.05],h:F},L:{ua:[.72,-.68,-.12],fa:[-.72,-.62,.32],h:F}},
ypose:{ph:.519,r:{at:[-.045,0],ft:[-.25,0,1]},l:{at:[.045,0],ft:[.25,0,1]},R:{ua:[-.55,.83,0],fa:[-.42,.9,.05],h:F},L:{ua:[.55,.83,0],fa:[.42,.9,.05],h:F}},
low:{ph:.335,pu:[0,1,.02],pf:[-.1,0,1],cu:[-.03,1,.05],cf:[-.25,0,1],hf:[-.75,0,.75],r:{at:[-.285,0],k:[-.85,0,.6],ft:[-.8,0,.6]},l:{at:[.285,0],k:[.85,0,.6],ft:[.8,0,.6]},R:{ua:[-.98,-.12,.15],fa:[-.98,.03,.15],ha:[-.12,1,.05],h:O},L:{ua:[.42,-.85,.3],fa:[-.3,.45,.82],h:F}},
load:{ph:.45,pu:[.18,.95,.15],pf:[.8,0,.7],cu:[.5,.78,.32],cf:[.8,-.4,.7],hu:[.25,.95,.1],hf:[.85,-.1,.6],r:{at:[-.27,-.07],k:[.8,0,.5],ft:[.7,0,.7]},l:{at:[.2,.05],k:[.9,0,.5],ft:[.9,0,.4]},R:{ua:[-.35,-.85,.3],fa:[.35,.8,.5],h:F},L:{ua:[.1,-.95,.0],fa:[.25,.9,.35],h:F}},
dash:{ph:.40,pu:[-.6,.8,0],pf:[-1,-.5,.35],cu:[-.83,.55,.06],cf:[-.6,-.8,.5],hu:[-.5,.85,.1],hf:[-1,-.1,.45],l:{at:[-.1,.04],k:[-1,0,.3],ft:[-1,0,.25]},r:{th:[.8,-.6,-.1],sh:[.72,.32,-.25],ft:[.75,-.1,-.2]},R:{ua:[-.75,-.6,-.1],fa:[-.35,.88,.1],h:O},L:{ua:[.92,.2,.3],fa:[.9,-.3,.2],h:O}},
lunge:{ph:.36,pu:[-.4,.9,0],pf:[-1,-.3,.4],cu:[-.66,.74,.05],cf:[-.7,-.6,.65],hu:[-.35,.93,.1],hf:[-1,-.08,.35],r:{at:[-.34,-.03],k:[-1,0,.35],ft:[-1,0,.2]},l:{th:[.82,-.56,.1],sh:[.95,-.28,.05],ft:[.7,-.7,.0]},R:{ua:[-.55,-.82,.1],fa:[-.55,.75,.2],h:F},L:{ua:[.85,-.1,.45],fa:[.55,-.75,.3],h:F}},
crossed:{ph:.49,pu:[-.03,1,0],cu:[.02,1,-.03],r:{at:[-.18,0],ft:[-.5,0,.85]},l:{at:[.18,0],ft:[.5,0,.85]},R:{ua:[-.3,-.93,.28],fa:[.9,.12,.42],ha:[.9,.3,.1],h:'rest'},L:{ua:[.3,-.93,.24],fa:[-.9,.05,.45],ha:[-.95,-.1,-.05],h:'rest'}},
joy:{ph:.49,cu:[0,1,-.08],hu:[0,.97,-.18],hf:[0,.2,1],r:{at:[-.17,0],ft:[-.5,0,.85]},l:{at:[.17,0],ft:[.5,0,.85]},R:{ua:[-.72,.68,0],fa:[-.55,.83,.05],h:O},L:{ua:[.72,.68,0],fa:[.55,.83,.05],h:O},v:{yaw:180}},
sad:{ph:.517,pu:[0,1,-.03],cu:[0,.96,.26],hu:[0,.8,.6],hf:[0,-.7,.75],r:{at:[-.055,0],ft:[-.05,0,1]},l:{at:[.055,0],ft:[.05,0,1]},R:{ua:[-.08,-1,.05],fa:[.06,-1,.16],up:-.012,fw:.012},L:{ua:[.08,-1,.05],fa:[-.06,-1,.16],up:-.012,fw:.012},v:{yaw:150}},
wind:{ph:.43,pu:[.02,1,0],pf:[-.2,0,1],cu:[.12,1,.02],cf:[-.95,0,.75],hu:[.03,1,0],hf:[-1,-.03,.45],r:{at:[-.25,.05],k:[-.8,0,.6],ft:[-.95,0,.35]},l:{at:[.27,-.06],k:[.3,0,1],ft:[.45,0,.9]},R:{ua:[.5,-.6,-.62],fa:[-.55,-.1,.83],h:F},L:{ua:[-.55,-.62,.55],fa:[-.4,.85,.3],h:F}},
mid:{ph:.40,pu:[-.06,1,0],pf:[-.5,0,1],cu:[-.18,1,.03],cf:[-.25,0,1],hu:[-.1,1,0],hf:[-1,-.03,.5],r:{at:[-.3,.05],k:[-.9,0,.5],ft:[-.95,0,.35]},l:{at:[.34,-.06],k:[.3,0,1],ft:[.45,0,.9]},R:{ua:[-.72,-.38,.55],fa:[-.88,.3,.35],h:F},L:{ua:[.5,-.82,.1],fa:[-.2,.75,.6],h:F}},
full:{ph:.375,pu:[-.08,1,0],pf:[-.35,0,1],cu:[-.24,.97,.03],cf:[.05,0,1],hu:[-.12,1,0],hf:[-1,-.03,.4],r:{at:[-.32,.04],k:[-.95,0,.4],ft:[-.95,0,.3]},l:{at:[.37,-.05],k:[.3,0,1],ft:[.45,0,.9]},R:{ua:[-.99,.02,.12],fa:[-.995,.05,.06],h:F},L:{ua:[.62,-.72,-.2],fa:[-.35,.35,.85],h:F}},
hit:{ph:.49,pu:[.5,.86,-.02],pf:[-.35,0,1],cu:[.62,.78,-.05],cf:[-.5,.1,1],hu:[.35,.93,0],hf:[-.7,-.05,.7],l:{at:[-.17,.0],hl:.03,k:[.1,0,1],ft:[-.35,-.25,.9]},r:{th:[-.52,-.62,.55],sh:[-.2,-.93,-.3],ft:[-.5,-.3,.8]},R:{ua:[-.7,-.25,.6],fa:[.02,.97,.22],h:F},L:{ua:[.7,-.68,.05],fa:[.85,-.45,.2],h:O}},
charge:{ph:.452,pu:[-.10,1,.02],pf:[.3,0,1],cu:[.08,1,.03],cf:[.55,0,1],hu:[-.03,1,0],hf:[0,-.06,1],r:{at:[-.19,.1],k:[-.45,0,1],ft:[-.6,0,.8]},l:{at:[.25,-.05],k:[.4,0,1],ft:[.55,0,.85]},R:{ua:[-.42,-.7,.55],fa:[.05,.92,.4],h:F},L:{ua:[.62,-.55,-.55],fa:[-.25,-.45,.86],h:F}},
kneel:{ph:.285,pu:[0,.97,.2],pf:[.05,0,1],cu:[-.10,.72,.62],cf:[.1,-.7,.8],hu:[0,.85,.52],hf:[0,-.6,.8],l:{at:[.13,.2],k:[.25,.2,1],ft:[.3,0,.95]},r:{th:[-.22,-.97,.08],sh:[-.08,.03,-1],ft:[0,-.2,-.97]},R:{to:[-.13,.075,.3],k:[-.8,0,-.3],ha:[.02,-1,.1],h:F},L:{to:[.13,.345,.17],k:[1,.1,-.4],ha:[-.35,-.3,.8],h:F}},
quiet:{ph:.51,r:{at:[-.095,0],ft:[-.4,0,1]},l:{at:[.095,0],ft:[.4,0,1]},R:{ua:[-.2,-1,.02],fa:[-.12,-1,.12]},L:{ua:[.2,-1,.02],fa:[.12,-1,.12]}},
cast:{ph:.41,pu:[.05,1,0],pf:[1,0,.35],cu:[.04,1,0],cf:[1,0,.15],hf:[1,0,.12],l:{at:[.27,-.05],k:[1,0,.1],ft:[1,0,.05]},r:{at:[-.33,.06],k:[.7,0,.7],ft:[.75,0,.6]},L:{ua:[.99,-.06,-.02],fa:[1,.03,.02],ha:[.12,1,0],h:O},R:{ua:[-.72,-.66,.2],fa:[.85,-.28,.3],h:F}},
wand:{ph:.545,pu:[-.13,1,0],pf:[.15,0,1],cu:[.13,1,-.03],cf:[.05,0,1],hu:[-.12,1,0],r:{at:[0.023,-0.063],hl:.03,ft:[-.05,-.3,1]},l:{th:[.02,-.88,.5],sh:[.55,-.32,-.78],ft:[.5,-.6,-.4]},R:{ua:[-.55,.8,.1],fa:[-.5,.86,.1],h:F},L:{ua:[.75,-.62,.05],fa:[.9,-.32,.2],ha:[.98,0,.15],h:O}}
};
G.POSE_SEQ=[['정권 지르기',['guard','wind','mid','full']],['옆차기',['guard','chamber','kick']],['피하기',['guard','sdodge','guard']],['맞고 무너지기',['block','hit']],['필살기의 세 순간',['charge','mid','kneel']]];
})(window);
/* ===== 포즈 구조도 보기: 돌려 보고, 동작을 이어 보고, 그림으로 저장한다 ===== */
(function(){var $=function(q){return document.querySelector(q);},cv=$('#pv-c');if(!cv)return;var P3=window.POSE3D,PO=window.POSES,SQ=window.POSE_SEQ,NM=JSON.parse($('#pv-data').textContent);var R=null;try{R=P3.gl3(cv);}catch(e){}
  var ov=$('#pv-o'),st={k:'guard',seq:-1,t:0},cache={},W=3,H=4,play=0,raf=0;function sol(k){return cache[k]||(cache[k]=P3.solve(PO[k]));}
  function val(n){var e=$('[name='+n+']');return e.type==='checkbox'?e.checked:e.tagName==='SELECT'?e.value:+e.value;}
  function pose(){if(st.seq<0)return sol(st.k);var L=SQ[st.seq][1],x=st.t*(L.length-1),i=Math.min(L.length-2,Math.floor(x));return P3.blend(sol(L[i]),sol(L[i+1]),x-i);}
  function view(){return {yaw:val('yaw'),pitch:val('pitch'),dist:val('dist'),asp:W/H};}
  function size(q){var w=cv.clientWidth||360,d=Math.min(window.devicePixelRatio||1,2)*q;cv.width=Math.round(w*d);cv.height=Math.round(w*H/W*d);}
  function draw(fast){var o=pose(),C=P3.cam(o,view());if(R){size(fast?.6:1.6);cv.style.visibility=val('body')?'visible':'hidden';if(val('body'))R(o,C,{hs:val('ratio')==='7'?1.12:1,lines:val('lines')});}else cv.style.visibility='hidden';
    ov.innerHTML=(val('bone')?P3.skel(o,C,300,400,{}):'')+(val('com')?P3.skel(o,C,300,400,{com:1}).replace(/^.*?(<line[^>]*dasharray)/,'$1'):'');
    var i=P3.info(o,C),dir=function(a){return a===null?'옆모습이라 재지 않음':a===0?'수평':a>0?'화면 오른쪽이 '+a+'° 높음':'화면 왼쪽이 '+(-a)+'° 높음';};
    $('#pv-info').innerHTML='<div><b>어깨선</b> '+dir(i.sh)+'</div><div><b>골반선</b> '+dir(i.hp)+'</div><div><b>팔꿈치 굽힘</b> 오른팔 '+i.eR+'° · 왼팔 '+i.eL+'°</div><div><b>무릎 굽힘</b> 오른다리 '+i.kR+'° · 왼다리 '+i.kL+'°</div><div><b>중심선</b> '+(i.air?'공중에 떠 있음':i.ins===null?'잴 수 없음':i.ins?'디딘 곳 안 — 버틴다':'디딘 곳 밖 — 움직이는 중이거나 넘어진다')+'</div>';}
  var tm=0;function go(){draw(true);clearTimeout(tm);tm=setTimeout(function(){if(!play)draw(false);},160);}
  function label(){document.querySelectorAll('.pv-pick button').forEach(function(b){b.classList.toggle('on',st.seq<0&&b.getAttribute('data-k')===st.k);});document.querySelectorAll('.pv-seq button[data-q]').forEach(function(b){b.classList.toggle('on',+b.getAttribute('data-q')===st.seq);});
    $('#pv-t').disabled=st.seq<0;$('#pv-play').disabled=st.seq<0;$('#pv-name').textContent=st.seq<0?NM[st.k].n:SQ[st.seq][0]+' — '+SQ[st.seq][1].map(function(k){return NM[k].n;}).join(' → ');$('#pv-prompt').textContent=st.seq<0?NM[st.k].p:'동작에서는 멈춘 장면을 저장해 참고 그림으로 쓰세요. 자세 문장은 위에서 자세를 고르면 나옵니다.';}
  function stop(){play=0;cancelAnimationFrame(raf);$('#pv-play').textContent='▶ 재생';}
  function pick(k){stop();st.k=k;st.seq=-1;var v=PO[k].v||{};$('[name=yaw]').value=v.yaw||0;$('[name=pitch]').value=v.pitch||0;$('[name=dist]').value=v.dist||3.2;label();go();}
  document.querySelectorAll('.pv-pick button').forEach(function(b){b.addEventListener('click',function(){pick(b.getAttribute('data-k'));});});
  document.querySelectorAll('.pv-seq button[data-q]').forEach(function(b){b.addEventListener('click',function(){stop();st.seq=+b.getAttribute('data-q');st.t=0;$('#pv-t').value=0;$('[name=yaw]').value=0;$('[name=dist]').value=3.2;label();go();});});
  $('#pv-t').addEventListener('input',function(){stop();st.t=+this.value/100;go();});
  $('#pv-play').addEventListener('click',function(){if(play){stop();draw(false);return;}play=1;this.textContent='■ 멈춤';var L=SQ[st.seq][1].length-1,t0=null,s0=st.t>=1?0:st.t;(function f(ts){if(!play)return;if(ts){if(t0===null)t0=ts;st.t=s0+(ts-t0)/(L*900);if(st.t>=1){st.t=1;$('#pv-t').value=100;stop();draw(false);return;}var x=st.t*L,i=Math.min(L-1,Math.floor(x)),u=x-i;var keep=st.t;st.t=(i+u*u*(3-2*u))/L;draw(true);st.t=keep;$('#pv-t').value=Math.round(st.t*100);}raf=requestAnimationFrame(f);})();});
  document.querySelectorAll('#pv .ctrl input,#pv .ctrl select').forEach(function(e){e.addEventListener('input',go);e.addEventListener('change',go);});
  var box=$('.pv-stage'),d0=null;box.addEventListener('pointerdown',function(e){d0=[e.clientX,val('yaw')];box.setPointerCapture(e.pointerId);});box.addEventListener('pointermove',function(e){if(!d0)return;var y=d0[1]-(e.clientX-d0[0])*.6;y=((y+180)%360+360)%360-180;$('[name=yaw]').value=Math.round(y);go();});['pointerup','pointercancel'].forEach(function(n){box.addEventListener(n,function(){d0=null;});});
  function save(u,n){var a=document.createElement('a');a.href=u;a.download=n;document.body.appendChild(a);a.click();a.remove();}
  function name(){return st.seq<0?st.k:'motion'+(st.seq+1)+'_'+Math.round(st.t*100);}
  $('#pv-s1').addEventListener('click',function(){if(!R)return;var o=pose(),C=P3.cam(o,view());cv.width=1152;cv.height=1536;R(o,C,{hs:val('ratio')==='7'?1.12:1,lines:val('lines')});save(cv.toDataURL('image/png'),'pose_'+name()+'_body.png');draw(false);});
  $('#pv-s2').addEventListener('click',function(){var o=pose(),C=P3.cam(o,view()),w=1152,h=1536,dk=val('dark'),c=document.createElement('canvas'),g=c.getContext('2d'),im=new Image();c.width=w;c.height=h;im.onload=function(){g.fillStyle=dk?'#000':'#fff';g.fillRect(0,0,w,h);g.drawImage(im,0,0);save(c.toDataURL('image/png'),'pose_'+name()+'_bones.png');};im.src='data:image/svg+xml;utf8,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+P3.skel(o,C,w,h,{dark:dk})+'</svg>');});
  $('#pv-s3').addEventListener('click',function(){var o=pose(),C=P3.cam(o,view());save(URL.createObjectURL(new Blob([JSON.stringify({pose:name(),order:'COCO17',size:[1152,1536],keypoints_2d:P3.kp17(o).map(function(p){return P3.proj(C,p,1152,1536).slice(0,2).map(Math.round);}),keypoints_3d:P3.kp17(o)})],{type:'application/json'})),'pose_'+name()+'.json');});
  $('#pv-copy').addEventListener('click',function(){var b=this;if(navigator.clipboard)navigator.clipboard.writeText($('#pv-prompt').textContent).then(function(){b.textContent='복사됨';setTimeout(function(){b.textContent='복사하기';},1200);});});
  if(!R){$('#pv-nogl').hidden=false;$('#pv-s1').disabled=true;}
  function hash(){var h=location.hash.slice(1).replace(/^p-/,'');if(PO[h]){pick(h);return true;}}window.addEventListener('hashchange',function(){if(hash())$('#pv').scrollIntoView();});window.addEventListener('resize',go);if(!hash())pick('guard');})();
