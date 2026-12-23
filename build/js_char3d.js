/* ===================== 입체 캐릭터 (하루·시아·모아·작화선생) =====================
   포즈 구조도의 뼈대에 머리·얼굴·옷을 입힌다. 네 사람 모두 인형과 뼈 길이가 같다. */
(function(G){
var P3=G.POSE3D,V=P3.v3,add=V.add,sub=V.sub,mul=V.mul,dot=V.dot,crs=V.crs,len=V.len,nz=V.nz,mix=V.mix;
function hex(h){return [1,3,5].map(function(i){return parseInt(h.substr(i,2),16)/255;});}
var CH={
haru:{id:1,skin:'#fbdcc8',hair:'#ea6f8d',hair2:'#24306e',jacket:'#b9a0da',inner:'#ffffff',pants:'#f3f1f8',belt:'#27346f',glove:'#5b5589',hem:[.050,.047,.047],cut:.70,len:.066,wave:0,eye:'#2f7fe0',eye2:'#123a86',brow:'#b84a68',lash:'#3a2438',up:0},
sia:{id:2,skin:'#fbdfcf',hair:'#23232c',hair2:'#23232c',jacket:'#35323a',inner:'#35323a',pants:'#434049',belt:'#b9b4ba',glove:'#3c3d44',hem:[.054,.060,.030],cut:.72,len:.066,wave:0,eye:'#7f828f',eye2:'#33353f',brow:'#23232c',lash:'#17171d',up:1},
moa:{id:3,skin:'#fddcc6',hair:'#bfa088',hair2:'#bfa088',jacket:'#c99a56',inner:'#ffffff',pants:'#faeee0',belt:'#8f2f38',glove:'#36383d',hem:[.050,.047,.047],cut:.70,len:.064,wave:1,eye:'#e0982a',eye2:'#7a4310',brow:'#8a6a55',lash:'#4a3024',up:0},
teacher:{id:4,skin:'#f3cfb4',hair:'#2b2f55',hair2:'#2b2f55',jacket:'#7f7c86',inner:'#7f7c86',pants:'#34344f',belt:'#e0a92e',glove:'#34363c',hem:[.056,.060,.064],cut:.16,len:0,wave:0,eye:'#74798a',eye2:'#30333f',brow:'#23264a',lash:'#1b1d38',up:1}};
var NB=35,NH=24,NA=8;
var FS='precision highp float;uniform vec2 R;uniform vec3 ce,cf,cr,cu;uniform vec4 cw;uniform vec4 A['+NB+'],Z['+NB+'],H['+NH+'],Q['+NA+'],S['+NA+'];uniform vec3 qc['+NA+'];uniform vec3 X[3],Y[3],W[3];uniform vec3 wp,pp,hc;uniform float hs,who,bga,sg,grd;uniform vec3 cS,cH,cH2,cJ,cI,cP,cB,cG;uniform sampler2D ft;\n'
+'float gt,gp,gs,ga,gg,gk,gf,gh,gr,gq,gb,gw;vec3 qq;\n'
+'float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}\n'
+'float cn(vec3 p,vec4 a,vec4 b){vec3 d=b.xyz-a.xyz,q=p-a.xyz;float h=clamp(dot(q,d)/max(dot(d,d),1e-6),0.,1.);return length(q-d*h)-mix(a.w,b.w,h);}\n'
+'float fl(vec3 p,vec4 a,vec4 b){vec3 n=normalize(b.xyz-a.xyz);return max(cn(p,a,vec4(b.xyz+n*b.w,b.w)),dot(p-b.xyz,n));}\n'
+'float eb(vec3 l,vec3 r){float a=length(l/r),b=length(l/(r*r));return a*(a-1.)/max(b,1e-4);}\n'
+'vec3 fr(vec3 q,int i){return i==0?vec3(dot(q,X[0]),dot(q,Y[0]),dot(q,W[0])):i==1?vec3(dot(q,X[1]),dot(q,Y[1]),dot(q,W[1])):vec3(dot(q,X[2]),dot(q,Y[2]),dot(q,W[2]));}\n'
+'float bang(float x){float z=abs(fract(x*38.+.5)-.5)*2.;if(who<1.5)return .007+.011*z+.05*abs(x);if(who<2.5)return .016+.007*z+.32*max(x+.012,0.)+.10*max(-x-.012,0.);if(who<3.5)return .006+.009*z+.04*abs(x);return .020+.004*z+.42*max(x-.004,-.028)*step(-.03,x)+.0;}\n'
+'float mp(vec3 p){vec3 k=fr(p-wp,1),e=fr(p-pp,0);\n'
+'gt=eb(k-vec3(0.,.086,.002),vec3(.083,.102,.063));gt=sm(gt,eb(vec3(abs(k.x),k.yz)-vec3(.034,.086,.042),vec3(.040,.042,.034)),.04);gt=sm(gt,eb(k-vec3(0.,-.005,0.),vec3(.074,.07,.054)),.05);gt=sm(gt,cn(p,A[0],Z[0]),.04);gt=sm(gt,cn(p,A[1],Z[1]),.04);\n'
+'float sk=max(eb(e-vec3(0.,.026,-.004),vec3(.119,.165,.079)),-(e.y+.086));gt=sm(gt,sk,.03);gb=max(gt-.0055,abs(dot(p-wp,Y[1])+.018)-.0135);\n'
+'gs=1e3;ga=1e3;gg=1e3;gk=1e3;gp=eb(e-vec3(0.,-.012,-.006),vec3(.094,.07,.066));gf=1e3;\n'
+'for(int i=3;i<21;i++){int j=i>=12?i-12:i-3;float d;if(j==1){d=fl(p,A[i],Z[i]);gs=sm(gs,d,.012);continue;}d=cn(p,A[i],Z[i]);if(j==0)gs=sm(gs,d,.012);else if(j==2)ga=min(ga,d);else if(j==3)gg=min(gg,d);else gk=sm(gk,d,.004);}\n'
+'for(int i=21;i<35;i++){int j=i>=28?i-28:i-21;if(j==2){gp=min(gp,fl(p,A[i],Z[i]));continue;}float d=cn(p,A[i],Z[i]);if(j<2)gp=sm(gp,d,.02);else gf=sm(gf,d,.014);}\n'
+'vec3 l=fr(p-hc,2)/hs;qq=l;gh=eb(l-vec3(0.,.018,-.006),vec3(.047,.050,.056));gh=sm(gh,eb(l-vec3(0.,-.019,.012),vec3(.0345,.043,.040)),.022);gh=min(gh,eb(l-vec3(0.,-.017,.0515),vec3(.0045,.006,.006)));gh=min(gh*hs,cn(p,A[2],Z[2]));\n'
+'float cp=eb(l-vec3(0.,.020,-.007),vec3(.0605,.0610,.0685));if(who>3.5)cp=sm(cp,max(eb(l-vec3(0.,-.022,-.012),vec3(.0625,.066,.060)),-(l.y+.066+.004*sin(l.x*160.))),.02);cp+=.0009*sin(atan(l.x,l.z-.0)*26.)*step(l.y,.06);\n'
+'float op=max(max(.010-l.z,l.y-bang(l.x)),abs(l.x)-.0455);cp=max(cp,-op);gr=cp*hs;float hd=1e3;for(int i=0;i<NHH;i++){if(H[i+1].w<0.)continue;hd=sm(hd,cn(p,vec4(H[i].xyz,abs(H[i].w)),H[i+1]),.018);}gr=sm(gr,hd,.02);\n'
+'gw=1e3;if(who>2.5&&who<3.5){float a=atan(l.x,l.y-.01);gw=max(max(eb(l-vec3(0.,.020,-.007),vec3(.067,.0675,.075))-.0022*sin(a*30.),abs(l.z-.016+.2*(l.y-.03))-.0085),.010-l.y)*hs;}\n'
+'gq=1e3;for(int i=0;i<NAA;i++)gq=min(gq,cn(p,Q[i],S[i]));\n'
+'float c=sm(gt,gp,.012);c=sm(c,gs,.014);return min(min(min(min(c,gb),min(ga,gg)),min(min(gk,gf),min(gh,gr))),min(gq,gw));}\n'
+'float gl(vec2 g,float t){vec2 f=abs(fract(g/.2+.5)-.5)*.2;float w=.0011*t;return max(smoothstep(w*1.8,w*.6,f.x),smoothstep(w*1.8,w*.6,f.y));}\n'
+'void main(){vec2 u=(gl_FragCoord.xy/R*2.-1.);vec2 s=vec2(u.x*cw.w*cw.x+cw.y,u.y*cw.x+cw.z);vec3 rd=normalize(cf+cr*s.x+cu*s.y);float t=max(length(ce)-1.6,.12),d=0.,mn=1.;bool hit=false;for(int i=0;i<110;i++){d=mp(ce+rd*t);mn=min(mn,d/t);if(d<.0006){hit=true;break;}t+=d*.82;if(t>length(ce)+2.)break;}\n'
+'vec3 ink=vec3(.16,.13,.20);if(!hit){if(mn<cw.x*.0040){gl_FragColor=vec4(ink,1.);return;}vec3 bg=vec3(1.);if(rd.y<-.001){float q=-ce.y/rd.y;vec3 g=ce+rd*q;float fa=smoothstep(1.7,.9,length(g.xz));if(grd>.5)bg=mix(bg,vec3(.70,.78,.90),gl(g.xz,q)*fa*smoothstep(.015,.10,-rd.y));if(sg>.5&&fa>0.){float o=max(mp(g+vec3(0.,.004,0.)),0.);bg=mix(bg,vec3(.45,.50,.62),.62*exp(-o*26.)+.12*exp(-o*6.));}}gl_FragColor=vec4(bg,1.);return;}\n'
+'vec3 p=ce+rd*t;vec2 e=vec2(.0008,-.0008);vec3 n=normalize(e.xyy*mp(p+e.xyy)+e.yyx*mp(p+e.yyx)+e.yxy*mp(p+e.yxy)+e.xxx*mp(p+e.xxx));float ao=clamp(.5+.5*mp(p+n*.028)/.028,0.,1.);mp(p);\n'
+'float m=1e3,m2=1e3;vec3 c=cS;float k=0.;vec3 K=fr(p-wp,1);\n'
+'vec3 cj=cJ;{bool cl=who>1.5&&who<2.5||who>3.5;float v0=cl?.122:.092;float v=(K.y-v0)*(cl?.80:.62);float x=K.x;if(K.z>0.&&K.y>.03){float ed=abs(x)-v*.62;if(ed<0.&&K.y>v0){cj=(cl||K.y>.158)?cS:cI;}else if(ed<.014&&K.y>v0-.02)cj=cJ*.90;if(K.y>v0-.02&&(abs(ed)<.0016||abs(ed-.014)<.0012))cj=mix(cJ,ink,.7);}else if(K.z>0.&&abs(x+(K.y-.03)*.4)<.0013)cj=mix(cJ,ink,.7);}\n'
+'vec3 bl=cB;if(who>2.5&&who<3.5){vec3 z=p*95.;float a=step(.72,fract(K.x*26.)),b=step(.62,fract(K.y*60.));bl=mix(cB,vec3(.16,.18,.34),max(a,b)*.8);if(fract(K.x*26.+.3)<.06)bl=vec3(.85,.78,.6);}\n'
+'vec3 hr=cH;if(who<1.5){float x=abs(qq.x);float w=qq.y>-.03?.0085:.013+.004*sin(qq.y*90.);if(x<w)hr=cH2;}{float st=sin(atan(qq.x,qq.z-.02)*15.+sin(qq.y*24.)*.7);hr*=1.-.10*smoothstep(.55,.95,st);float hl=smoothstep(.012,.0,abs(qq.y-.043-.004*sin(qq.x*220.)));hr=mix(hr,vec3(1.),hl*.26*step(0.,qq.z+.02));}\n'
+'float g[12];vec3 col[12];g[0]=gt;col[0]=cj;g[1]=gp;col[1]=cP;g[2]=gs;col[2]=cJ;g[3]=ga;col[3]=cS;g[4]=gg;col[4]=cG;g[5]=gk;col[5]=cS;g[6]=gf;col[6]=cS;g[7]=gh;col[7]=cS;g[8]=gr;col[8]=hr;g[9]=gb;col[9]=bl;g[10]=gw;col[10]=vec3(.98);vec3 ac=vec3(1.);float am=1e3;for(int i=0;i<NAA;i++){float d2=cn(p,Q[i],S[i]);if(d2<am){am=d2;ac=qc[i];}}g[11]=gq;col[11]=ac;\n'
+'float id=0.;for(int i=0;i<12;i++){if(g[i]<m){m2=m;m=g[i];c=col[i];id=float(i);}else m2=min(m2,g[i]);}\n'
+'if(id>6.5&&id<7.5){vec3 l=qq;if(l.z>.0){vec4 f=texture2D(ft,vec2(l.x/.1+.5,(l.y+.065)/.1));c=mix(c,f.rgb/max(f.a,.001),f.a);}}\n'
+'float nv=dot(n,-rd);vec3 L=normalize(-cr*.45+cu*.75-cf*.75);float df=dot(n,L)*.5+.5;float f1=smoothstep(.50,.54,df*mix(.80,1.,ao));if(id>6.5&&id<7.5&&qq.y>-.055)f1=max(f1,.75);c*=mix(vec3(.74,.70,.84),vec3(1.),f1)*mix(.93,1.,ao);if(id>6.5&&id<7.5&&qq.z>.01&&qq.y<-.056)c*=vec3(.90,.84,.88);\n'
+'float same=(id<2.5&&m2<.0013)?1.:0.;float ln=smoothstep(.0014*max(t,.8)*.8,.0004,m2);if(id==7.||id==5.)ln*=.75;c=mix(c,ink,ln*.8);c=mix(ink,c,mix(.35,1.,smoothstep(.02,.16,nv)));gl_FragColor=vec4(c,1.);}';
FS=FS.replace(/NHH/g,NH-1).replace(/NAA/g,NA);
/* 얼굴: 정면에서 붙이는 그림. 가로 -.05~.05, 세로 -.065~.035(머리 크기 1 기준) */
function face(ch,ex){var c=document.createElement('canvas'),S=512;c.width=c.height=S;var g=c.getContext('2d');function X(x){return (x/.1+.5)*S;}function Yy(y){return (1-(y+.065)/.1)*S;}var u=S/.1;g.lineCap='round';g.lineJoin='round';
  var narrow=ch.up?.78:1,ey=-.0085;[-1,1].forEach(function(k){var x=X(k*.0205),y=Yy(ey),w=.0104*u,h=.0121*u*narrow*(ex==='shout'?1.04:ex==='sad'?.72:1);
    if(ex==='smile2'){return;}
    if(ex==='hurt'){g.strokeStyle=ch.lash;g.lineWidth=.0019*u;g.beginPath();g.moveTo(x-w*k*-1,y-h*.45);g.lineTo(x-w*k*.6,y);g.lineTo(x+w*k,y+h*.45);g.stroke();}
    else{g.save();g.beginPath();g.ellipse(x,y,w,h,0,0,7);g.fillStyle='#fff';g.fill();g.clip();var gr=g.createLinearGradient(0,y-h,0,y+h);gr.addColorStop(0,ch.eye2);gr.addColorStop(.55,ch.eye);gr.addColorStop(1,'#ffffff');g.fillStyle=gr;g.beginPath();g.ellipse(x-k*w*.06,y+h*.04,w*.70,h*.96,0,0,7);g.fill();g.fillStyle=ch.eye2;g.beginPath();g.ellipse(x-k*w*.06,y+h*.02,w*.30,h*.44,0,0,7);g.fill();g.fillStyle='rgba(20,16,40,.22)';g.fillRect(x-w,y-h,w*2,h*.55);g.fillStyle='#fff';g.beginPath();g.ellipse(x-w*.30,y-h*.36,w*.23,h*.22,0,0,7);g.fill();g.beginPath();g.ellipse(x+w*.30,y+h*.42,w*.12,h*.11,0,0,7);g.fill();g.restore();
      g.strokeStyle=ch.lash;g.lineWidth=.0026*u;g.beginPath();g.moveTo(x-k*w*.98,y-h*.42);g.quadraticCurveTo(x-k*w*.1,y-h*1.28,x+k*w*1.0,y-h*(ch.up?.62:.38));g.lineTo(x+k*w*1.28,y-h*(ch.up?.72:.30));g.stroke();g.lineWidth=.0010*u;g.beginPath();g.moveTo(x-k*w*.4,y+h*1.02);g.quadraticCurveTo(x+k*w*.3,y+h*1.12,x+k*w*.8,y+h*.72);g.stroke();}
    g.strokeStyle=ch.brow;g.lineWidth=.0017*u;var by=y-.0178*u,ti=ex==='shout'?.0040*u:ex==='sad'||ex==='hurt'?-.0034*u:-.0002*u;g.beginPath();g.moveTo(x-k*.0085*u,by+ti);g.quadraticCurveTo(x,by-.0022*u,x+k*.0095*u,by-ti*.35+.0012*u);g.stroke();
    if(!ch.up){g.fillStyle='rgba(240,110,120,.24)';g.beginPath();g.ellipse(X(k*.0275),Yy(-.0235),.0072*u,.0034*u,0,0,7);g.fill();}});
  var my=Yy(-.0395),mx=X(0);g.strokeStyle='#8a3b40';g.lineWidth=.0014*u;if(ex==='shout'){g.fillStyle='#a23a42';g.beginPath();g.moveTo(mx-.0072*u,my-.0022*u);g.quadraticCurveTo(mx,my-.0046*u,mx+.0072*u,my-.0022*u);g.quadraticCurveTo(mx+.0052*u,my+.0086*u,mx,my+.0086*u);g.quadraticCurveTo(mx-.0052*u,my+.0086*u,mx-.0072*u,my-.0022*u);g.fill();g.stroke();g.fillStyle='#fff';g.fillRect(mx-.0048*u,my-.0028*u,.0096*u,.0018*u);}
  else{g.beginPath();var q=ex==='smile'?.0044:ex==='sad'||ex==='hurt'?-.0026:.0016;g.moveTo(mx-.0058*u,my-(q>.003?.0012*u:0));g.quadraticCurveTo(mx,my+q*u,mx+.0058*u,my-(q>.003?.0012*u:0));g.stroke();}
  return c;}
function build(o,ch,hs){var J=o.J,b=o.bones,P=o.P,K=o.K,N=o.N,A=[],Z=[];function c(a,ra,z,rb){A.push(a.concat(ra));Z.push(z.concat(rb));}function at(p,F,l,u,f){return add(p,add(mul(F.l,l),add(mul(F.u,u),mul(F.f,f))));}
  var hc=add(J.hd,mul(N.u,(hs-1)*.05));
  ['R','L'].forEach(function(S){var k=S==='R'?-1:1;c(at(J.n,K,k*.02,-.014,-.008),.030,J['s'+S],.032);});c(at(J.n,K,0,-.012,-.012),.0245,add(J.hd,mul(N.u,-.035)),.0215);
  ['R','L'].forEach(function(S){var k=S==='R'?-1:1,s=J['s'+S],e=J['e'+S],w=J['wr'+S];c(s,.0365,e,.036);c(e,.036,mix(e,w,ch.cut),ch.cut<.3?.037:.041);c(e,.0215,w,.0138);
    var hd=b['ha'+S],sd=nz(crs(hd,Math.abs(hd[2])>.8?K.u:K.f));if(dot(sd,K.l)*k>0)sd=mul(sd,-1);var kind=o.hand[S];c(add(w,mul(hd,-.018)),.0175,add(w,mul(hd,kind==='fist'?.040:.044)),kind==='fist'?.0245:.0195);
    if(kind==='fist'){[-.0135,-.0045,.0045,.0135].forEach(function(q){var r=add(w,add(mul(hd,.058),mul(sd,q)));c(r,.0085,add(r,mul(hd,.004)),.0085);});c(add(w,add(mul(hd,.03),mul(sd,.021))),.0092,add(w,add(mul(hd,.056),mul(sd,.017))),.0085);}
    else{var sp=kind==='open'?1:.35;[-1.1,-.36,.36,1.1].forEach(function(q,i){var r=add(w,add(mul(hd,.052),mul(sd,q*.0125)));c(r,.0078,add(r,mul(nz(add(hd,mul(sd,q*.3*sp))),[.044,.054,.057,.05][i])),.006);});c(add(w,add(mul(hd,.02),mul(sd,.014))),.0095,add(w,add(mul(hd,.052),mul(sd,.02+.018*sp))),.0068);}});
  ['R','L'].forEach(function(S){var k=S==='R'?-1:1,h=J['h'+S],n=J['k'+S],a=J['a'+S],f=b['ft'+S],H=ch.hem;c(add(h,mul(P.l,k*.002)),.058,n,H[0]);var low=mix(n,a,.62);c(n,H[0],low,H[1]);c(low,H[1],mix(n,a,.93),H[2]);c(mix(n,a,.5),.026,a,.0185);
    var dn=nz(crs(crs(f,b['sh'+S]),f));if(dot(dn,b['sh'+S])<0)dn=mul(dn,-1);c(a,.0185,add(a,add(mul(f,-.022),mul(dn,.018))),.0195);c(add(a,mul(f,.005)),.0185,add(add(a,mul(f,.072)),mul(dn,.018)),.0165);c(add(add(a,mul(f,.072)),mul(dn,.018)),.0168,add(add(a,mul(f,.108)),mul(dn,.0255)),.0118);});
  /* 머리카락: 뒤통수에서 늘어뜨리고 몸통 밖으로 밀어낸다 */
  var Hh=[],wd=o.wind;function out(p,r){var ax=sub(J.n,J.pel),t=Math.max(-.25,Math.min(1.05,dot(sub(p,J.pel),ax)/dot(ax,ax))),q=add(J.pel,mul(ax,t)),d=sub(p,q),f=t<.35?P.f:K.f,l=t<.35?P.l:K.l,z=dot(d,f),x=dot(d,l),e=Math.sqrt(x*x/((.098+r)*(.098+r))+z*z/((.066+r)*(.066+r)));if(e<1){var bk=Math.max(0,1-e);if(Math.abs(z)<.02||z<0)p=add(p,mul(f,-Math.sqrt(Math.max(0,1-Math.min(1,x*x/((.098+r)*(.098+r)))))*(.066+r)-z));else p=add(q,mul(d,1/Math.max(e,.2)));}if(p[1]<r)p=[p[0],r,p[2]];return p;}
  function chain(st,n,L,rs,dx){var p=st,g=nz(add([0,-1,0],wd)),dir=nz(add(mul(N.u,-.6),mul(N.f,-.25)));for(var i=0;i<n;i++){Hh.push(p.concat(i===0?-rs[0]:rs[i]));dir=nz(add(mul(dir,.45),g));var q=add(p,mul(dir,L));if(ch.wave)q=add(q,mul(K.l,.006*Math.sin(i*2.1+dx*60)));p=out(q,rs[Math.min(i+1,n-1)]*.8);}}
  if(ch.len){[-1,0,1].forEach(function(k){chain(at(hc,N,k*.036*hs,-.004*hs,-.042*hs),6,ch.len,[.034,.036,.036,.033,.026,.009].map(function(r){return r*(ch.wave?1.1:1);}),k);});}else for(var i=0;i<18;i++)Hh.push(hc.concat(-.01));
  [-1,1].forEach(function(k){if(ch.id===4){for(var i=0;i<3;i++)Hh.push(hc.concat(-.01));return;}var L=.050*hs;var p=at(hc,N,k*.0505*hs,-.004*hs,.024*hs),g=nz(add([0,-1,0],mul(wd,.8)));Hh.push(p.concat(-.0085));p=add(p,mul(nz(add(mul(N.u,-1),mul(g,.8))),L));Hh.push(p.concat(.0085));p=add(p,mul(g,L));Hh.push(out(p,.004).concat(.003));});
  /* 장식과 띠 자락 */
  var Q=[],S2=[],q3=[];function ac(a,ra,z,rb,col){Q.push(a.concat(ra));S2.push(z.concat(rb));q3.push(hex(col));}function hp(x,y,z){return at(hc,N,x*hs,y*hs,z*hs);}
  var sd=ch.id===2,kn=sd?at(J.w,K,.052,-.018,.050):at(J.w,K,.004,-.018,.063),g2=nz(add([0,-1,0],mul(wd,.7)));function tail(x,L,r,col){var a=add(kn,mul(P.l,x*.3)),z=add(a,add(mul(g2,L),mul(P.l,x)));var f=dot(sub(z,J.pel),P.f);var mnz=sd?.074:.088;if(f<mnz)z=add(z,mul(P.f,mnz-f));ac(a,r*.7,z,r,col);}
  ac(add(kn,mul(P.l,-.007)),.011,add(kn,mul(P.l,.007)),.011,ch.belt);if(ch.id===2){tail(.034,.27,.016,ch.belt);tail(.012,.21,.015,ch.belt);}else{tail(-.030,.125,.0105,ch.belt);tail(.030,.13,.0105,ch.belt);}
  if(ch.id===1){[-1,1].forEach(function(k){ac(hp(k*.047,.064,-.004),.0275*hs,hp(k*.050,.068,-.004),.026*hs,ch.hair);});ac(hp(0,.078,.004),.0022,hp(.018,.094,.010),.001,ch.hair);}
  if(ch.id===2)[-1,1].forEach(function(k){ac(hp(k*.047,-.030,.018),.0022,hp(k*.047,-.040,.018),.0032,'#d9dde6');});
  if(ch.id===3){ac(hp(.062,.004,.018),.004,hp(.076,.020,.020),.0095,'#ffffff');ac(hp(.062,.002,.018),.004,hp(.078,-.010,.020),.0095,'#ffffff');ac(hp(.062,0,.018),.0045,hp(.066,-.036,.022),.005,'#ffffff');}
  if(ch.id===4)ac(hp(.0585,.004,.036),.0030*hs,hp(.0665,.030,-.020),.0036*hs,'#f2b91d');
  while(Q.length<NA)ac([0,-9,0],.001,[0,-9.1,0],.001,'#ffffff');
  return {A:A,Z:Z,H:Hh,Q:Q,S:S2,qc:q3,hc:hc};}
function glc(cv){var g=cv.getContext('webgl',{antialias:false,preserveDrawingBuffer:true,alpha:false});if(!g)return null;function sh(t,s){var o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(o));return o;}
  var p=g.createProgram();try{g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));g.attachShader(p,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw new Error(g.getProgramInfoLog(p));}catch(e){if(window.console)console.warn('char3d',e.message);return null;}
  g.useProgram(p);var b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);var la=g.getAttribLocation(p,'a');g.enableVertexAttribArray(la);g.vertexAttribPointer(la,2,g.FLOAT,false,0,0);var U={},T={};function u(n){return U[n]||(U[n]=g.getUniformLocation(p,n));}function fl(a){return new Float32Array([].concat.apply([],a));}
  function tex(w,ex){var k=w+ex;if(T[k])return T[k];var t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,true);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,face(CH[w],ex));g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);return T[k]=t;}
  return function(o,C,w,op){op=op||{};var ch=CH[w],hs=op.hs||1.12,f=build(o,ch,hs);g.viewport(0,0,cv.width,cv.height);g.uniform2f(u('R'),cv.width,cv.height);g.uniform3fv(u('ce'),C.e);g.uniform3fv(u('cf'),C.f);g.uniform3fv(u('cr'),C.r);g.uniform3fv(u('cu'),C.u);g.uniform4f(u('cw'),C.s,C.ox,C.oy,cv.width/cv.height);
    g.uniform4fv(u('A[0]'),fl(f.A));g.uniform4fv(u('Z[0]'),fl(f.Z));g.uniform4fv(u('H[0]'),fl(f.H));g.uniform4fv(u('Q[0]'),fl(f.Q));g.uniform4fv(u('S[0]'),fl(f.S));g.uniform3fv(u('qc[0]'),fl(f.qc));var F=[o.P,o.K,o.N];
    g.uniform3fv(u('X[0]'),fl(F.map(function(q){return q.l;})));g.uniform3fv(u('Y[0]'),fl(F.map(function(q){return q.u;})));g.uniform3fv(u('W[0]'),fl(F.map(function(q){return q.f;})));g.uniform3fv(u('wp'),o.J.w);g.uniform3fv(u('pp'),o.J.pel);g.uniform3fv(u('hc'),f.hc);g.uniform1f(u('hs'),hs);g.uniform1f(u('who'),ch.id);g.uniform1f(u('sg'),1);g.uniform1f(u('grd'),op.grid?1:0);
    [['cS','skin'],['cH','hair'],['cH2','hair2'],['cJ','jacket'],['cI','inner'],['cP','pants'],['cB','belt'],['cG','glove']].forEach(function(x){g.uniform3fv(u(x[0]),hex(ch[x[1]]));});g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,tex(w,o.face||'calm'));g.uniform1i(u('ft'),0);g.disable(g.BLEND);g.drawArrays(g.TRIANGLES,0,3);};}
G.CHAR3D={CH:CH,gl:glc};
})(window);
