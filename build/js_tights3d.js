/* ===================== 타이즈 인물 X1·X2·X3 =====================
   인형과 같은 뼈대·같은 살을 쓰되, 몸 전체를 이음매 없이 한 덩어리로 잇는다. 솔기 선이 몸의 가운데와 허리를 보여 준다. */
(function(G){
var P3=G.POSE3D,V=P3.v3,add=V.add,sub=V.sub,mul=V.mul,dot=V.dot,nz=V.nz,mix=V.mix,crs=V.crs;
var CH={x1:{id:1,ac:[.93,.42,.58]},x2:{id:2,ac:[.18,.72,.68]},x3:{id:3,ac:[.95,.74,.24]},d1:{id:4,ac:[.80,.88,.95]}};
var NC=60,NE=10,NH=10,NA=10,EX={calm:0,smile:1,smile2:1,shout:2,hurt:3,sad:4,focus:5};
var FS='precision highp float;uniform vec2 R;uniform vec3 ce,cf,cr,cu;uniform vec4 cw;uniform vec4 A[NCC],Z[NCC],H[NHH],Q[NAA],S[NAA];uniform float gr[NCC],Ef[NEE];uniform vec3 Ec[NEE],Er[NEE],X[3],Y[3],W[3],qc[NAA];uniform vec3 wp,pp,hc,ac,jp[4],jd[4];uniform float hs,who,ex,grd,ln,rs;uniform vec3 ld,tc,bc;uniform float cl;\n'
+'vec3 hl(vec3 p){vec3 q=(p-hc)/hs;return vec3(dot(q,X[2]),dot(q,Y[2]),dot(q,W[2]));}\n'
+'float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*h*k/6.;}\n'
+'float cn(vec3 p,vec4 a,vec4 b){vec3 d=b.xyz-a.xyz,q=p-a.xyz;float h=clamp(dot(q,d)/max(dot(d,d),1e-6),0.,1.);return length(q-d*h)-mix(a.w,b.w,h);}\n'
+'float eb(vec3 l,vec3 r){float a=length(l/r),b=length(l/(r*r));return a*(a-1.)/max(b,1e-4);}\n'
+'float el(vec3 p,vec3 c,vec3 r,float f){vec3 q=p-c,x,y,z;if(f<.5){x=X[0];y=Y[0];z=W[0];}else if(f<1.5){x=X[1];y=Y[1];z=W[1];}else{x=X[2];y=Y[2];z=W[2];}return eb(vec3(dot(q,x),dot(q,y),dot(q,z)),r);}\n'
+'float body(vec3 p){float t=1e3,h=1e3,a=1e3,b=1e3,g=1e3,f=1e3;for(int i=0;i<7;i++){float d=el(p,Ec[i],Er[i],Ef[i]);t=sm(t,d,i<3?.095:.075);}for(int i=7;i<NEE;i++)h=sm(h,el(p,Ec[i],Er[i],Ef[i]),.03);\n'
+'for(int i=0;i<NCC;i++){float k=gr[i];if(k<-.5)continue;float d=cn(p,A[i],Z[i]);if(k<.5)t=sm(t,d,.07);else if(k<1.5)h=sm(h,d,.018);else if(k<2.5)a=sm(a,d,.016);else if(k<3.5)g=sm(g,d,.030);else if(k<4.5)b=sm(b,d,.016);else f=sm(f,d,.030);}\n'
+'float l=min(g,f);float r=sm(t,l,.075);r=sm(r,min(a,b),.034);return sm(r,h,.030);}\n'
+'float hair(vec3 p,vec3 l){float r=1e3;if(who<1.5){r=eb(l-vec3(0.,.020,-.007),vec3(.0545,.0565,.0630));float op=max(max(.010-l.z,l.y-(.020+.55*abs(l.x-.010)*.5)),abs(l.x)-.043);r=max(r,-op);r=max(r,-(l.y+.046));}\n'
+'else if(who<2.5){float a=atan(l.x,l.z);r=eb(l-vec3(0.,.012,-.008),vec3(.0605,.066,.0665));r=max(r,-(l.y+.046+.007*sin(a*11.)+.004*sin(a*23.)));float op=max(max(.012-l.z,l.y-(.016+.006*sin(l.x*170.)+.10*abs(l.x))),abs(l.x)-.043);r=max(r,-op);vec3 b=l-vec3(-.008,.060,-.010);b.y+=b.x*-.22;r=sm(r,eb(b,vec3(.082,.031,.080)),.008);}\n'
+'else if(who>3.5){r=eb(l-vec3(0.,.018,-.010),vec3(.0575,.0600,.0635));r=max(r,-(l.y+.030));float op=max(max(.012-l.z,l.y-(.026+.25*(l.x+.02))),abs(l.x)-.046);r=max(r,-op);r+=.0016*sin(l.x*150.+l.z*60.)*smoothstep(.0,.04,l.y);}\n'
+'else{r=eb(l-vec3(0.,.012,-.010),vec3(.0615,.0665,.0680));float o=max(length((l.xy-vec2(0.,-.012))/vec2(.0415,.0440))-1.,0.);r=max(r,-max((length((l.xy-vec2(0.,-.012))/vec2(.0425,.0450))-1.)*.040,.004-l.z));for(int i=0;i<2;i++){float k=i==0?-1.:1.;vec3 q=l-vec3(k*.042,.066,-.006);q.z*=1.9;q.x-=k*q.y*.22;float c=max(length(q.xz)-.024*(1.-(q.y+.012)/.062),-(q.y+.016));r=sm(r,c*.62,.010);}}\n'
+'r*=hs;float d=1e3;for(int i=0;i<NHH-1;i++){if(H[i+1].w<0.)continue;d=sm(d,cn(p,vec4(H[i].xyz,abs(H[i].w)),H[i+1]),.016);}return sm(r,d,.010);}\n'
+'float gls(vec3 l){if(who<1.5||who>2.5)return 1e3;vec3 q=vec3(abs(l.x)-.0205,l.y+.007,l.z-.0600+.36*max(abs(l.x)-.012,0.));return (length(vec2(length(q.xy)-.0158,q.z))-.0019)*hs;}\n'
+'float acc(vec3 p){float r=1e3;for(int i=0;i<NAA;i++)r=min(r,cn(p,Q[i],S[i]));return r;}\n'
+'float mp(vec3 p){vec3 l=hl(p);float r=body(p);if(length(l)<.20||who<1.5)r=min(r,hair(p,l));return min(min(r,acc(p)),gls(l));}\n'
+'float gl(vec2 g,float t){vec2 f=abs(fract(g/.2+.5)-.5)*.2;float w=.0011*t;return max(smoothstep(w*1.8,w*.6,f.x),smoothstep(w*1.8,w*.6,f.y));}\n'
+'void main(){vec2 u=(gl_FragCoord.xy/R*2.-1.);vec2 s=vec2(u.x*cw.w*cw.x+cw.y,u.y*cw.x+cw.z);vec3 rd=normalize(cf+cr*s.x+cu*s.y);float t=max(length(ce)-1.6,.12),d=0.,pd=1.,mn=1.,ed=0.;bool hit=false;\n'
+'for(int i=0;i<120;i++){d=mp(ce+rd*t);mn=min(mn,d/t);if(d>pd&&pd<cw.x*t*.0034)ed=1.;if(d<.0005){hit=true;break;}pd=d;t+=d*.86;if(t>length(ce)+2.)break;}\n'
+'vec3 ink=vec3(.05,.05,.09),rim=vec3(.60,.64,.90);if(!hit){if(mn<cw.x*.0036){gl_FragColor=vec4(ink,1.);return;}if(cl>.5){gl_FragColor=vec4(0.);return;}vec3 bg=bc;if(rd.y<-.001){float q=-ce.y/rd.y;vec3 g=ce+rd*q;float fa=smoothstep(1.7,.9,length(g.xz));if(grd>.5)bg=mix(bg,vec3(.70,.78,.90),gl(g.xz,q)*fa*smoothstep(.015,.10,-rd.y));if(fa>0.){float o=max(mp(g+vec3(0.,.004,0.)),0.);bg=mix(bg,vec3(.45,.50,.62),.62*exp(-o*26.)+.12*exp(-o*6.));}}gl_FragColor=vec4(bg,1.);return;}\n'
+'vec3 p=ce+rd*t;vec2 e=vec2(.0009,-.0009);vec3 n=normalize(e.xyy*mp(p+e.xyy)+e.yyx*mp(p+e.yyx)+e.yxy*mp(p+e.yxy)+e.xxx*mp(p+e.xxx));float ao=clamp(.35+.65*mp(p+n*.035)/.035,0.,1.);\n'
+'vec3 l=hl(p);float b=body(p),h=hair(p,l),a=acc(p),g=gls(l);float nv=clamp(dot(n,-rd),0.,1.);vec3 L=normalize(cr*ld.x+cu*ld.y+cf*ld.z);float df=dot(n,L)*.5+.5;vec3 c;\n'
+'if(a<=min(min(b,h),g)){float am=1e3;for(int i=0;i<NAA;i++){float q=cn(p,Q[i],S[i]);if(q<am){am=q;c=qc[i];}}c*=mix(vec3(.72,.66,.80),vec3(1.),smoothstep(.42,.50,df*mix(.8,1.,ao)));c=mix(c*.35,c,smoothstep(.10,.30,nv));}\n'
+'else if(g<=min(b,h)){c=vec3(.20,.78,.72)*mix(.7,1.05,df);}\n'
+'else{bool hr=h<b;vec3 lo=hr?vec3(.060,.058,.105):vec3(.085,.087,.140),hi=hr?vec3(.190,.180,.310):vec3(.285,.300,.445);c=mix(lo,hi,max(smoothstep(.38,.98,df),smoothstep(0.,.4,ld.z)*.75*nv*nv)*mix(.55,1.,ao));vec3 hv=normalize(L-rd);c+=(hr?.10:.20)*pow(max(dot(n,hv),0.),hr?40.:14.)*vec3(.62,.66,.92);c*=tc;c+=pow(1.-nv,2.6)*rim*tc*ao*mix(.26,rs,smoothstep(-.1,.7,dot(n,L)));\n'
+'if(hr){float st=who>2.5?0.:smoothstep(.72,.97,sin(atan(l.x,l.z-.01)*17.+sin(l.y*30.)*.8));c+=st*.045*vec3(.8,.8,1.2);c=mix(c,ink,.5*smoothstep(.0016,.0002,abs(b-h)));}\n'
/* 솔기: 몸 앞뒤 가운데와 허리, 손목·발목 */
+'else{vec3 k=p-wp;bool tor=true;for(int i=0;i<NCC;i++){if(gr[i]>1.5&&cn(p,A[i],Z[i])<.004)tor=false;}float w=.0019;if(ln>.5){if(tor&&dot(p-hc,Y[2])<-.075*hs){bool up=dot(k,Y[1])>0.;float x=up?dot(k,X[1]):dot(k,X[0]);c=mix(c,ac,.92*smoothstep(w,w*.55,abs(x)));}if(tor)c=mix(c,ac,.92*smoothstep(w,w*.55,abs(dot(k,Y[1]))));}for(int i=0;i<4;i++){vec3 o=p-jp[i];if(length(o)<.036)c=mix(c,ac,.92*smoothstep(.0046,.0036,abs(dot(o,jd[i]))));}\n'
/* 얼굴: 흰 눈, 볼, 입 */
+'if(l.z>.012&&length(l)<.09){vec2 q=vec2(abs(l.x)-.0205,l.y+.0070);float m=0.;if(ex>2.5&&ex<3.5){vec2 z=vec2(abs(l.x)-.0205,abs(l.y+.007));m=smoothstep(.0024,.0014,abs(z.x-.006+z.y*1.5)*.6)*step(z.y,.0085);}else{vec2 r=ex>1.5&&ex<2.5?vec2(.0078,.0120):ex>3.5&&ex<4.5?vec2(.0072,.0072):vec2(.0070,.0108);if(ex>.5&&ex<1.5){float ar=length(q+vec2(0.,.004))-.0078;m=smoothstep(.0024,.0014,abs(ar))*step(-.004,q.y);}else m=smoothstep(1.12,.95,length(q/r));if(ex>4.5)m*=step(q.y,.0046+q.x*.45);else if(ex>3.5)m*=step(q.y,.0042-q.x*.35);}c=mix(c,vec3(.98),m);\n'
+'c=mix(c,vec3(.90,.42,.52),.85*smoothstep(1.15,.8,length((vec2(abs(l.x),l.y)-vec2(.0295,-.0235))/vec2(.0056,.0032))));vec2 o=vec2(l.x,l.y+.0360);float mo=ex>1.5&&ex<2.5?smoothstep(1.15,.9,length((o+vec2(0.,.002))/vec2(.0062,.0078))):smoothstep(.0014,.0007,abs(o.y-(ex>4.5?0.:ex>2.5?-26.:ex>.5?34.:6.)*o.x*o.x))*step(abs(o.x),.0072);c=mix(c,ex>1.5&&ex<2.5?vec3(.86,.36,.44):vec3(.72,.73,.84),mo);}}}\n'
+'c=mix(c,rim*.95,ed*.80);gl_FragColor=vec4(c,1.);}';
FS=FS.replace(/NCC/g,NC).replace(/NEE/g,NE).replace(/NHH/g,NH).replace(/NAA/g,NA);
function build(o,ch,hs){var J=o.J,K=o.K,N=o.N,P=o.P,b=o.bones,f=P3.flesh(o,hs);function at(p,F,l,u,g){return add(p,add(mul(F.l,l),add(mul(F.u,u),mul(F.f,g))));}
  var hc=add(J.hd,mul(N.u,(hs-1)*.05)),C=f.C.map(function(c){return c.slice();});
  /* 왼팔·왼다리를 따로 묶어, 서로 스칠 때 달라붙지 않게 한다 */
  function near(p,S,T){var r=1e9;for(var i=1;i<T.length;i++){var a=J[T[i-1]+S],z=J[T[i]+S],d=sub(z,a),h=Math.max(0,Math.min(1,dot(sub(p,a),d)/dot(d,d)));r=Math.min(r,V.len(sub(p,add(a,mul(d,h)))));}return r;}
  var arm=0,leg=0,cnt={2:0,3:0};C.forEach(function(c){if(c[4]>1)cnt[c[4]]++;});var seen={2:0,3:0},per=function(S,g){return g;};
  var side='R',ar=[],flip=false;['R','L'].forEach(function(S){});
  C.forEach(function(c){if(c[4]===2){var m=mix(c[0],c[2],.5);if(near(m,'L',['s','e','wr'])<near(m,'R',['s','e','wr']))c[4]=4;}else if(c[4]===3){var q=mix(c[0],c[2],.5);if(near(q,'L',['h','k','a','t'])<near(q,'R',['h','k','a','t']))c[4]=5;}});
  /* 어깨 근육과 종아리·허벅지를 조금 더해 마디 사이를 잇는다 */
  [['R',-1,2,3],['L',1,4,5]].forEach(function(z){var S=z[0],s=J['s'+S],e=J['e'+S],h=J['h'+S],n=J['k'+S];C.push([add(s,mul(K.u,-.006)),.0315,mix(s,e,.42),.0262,z[2]]);C.push([mix(J.w,J.n,.62),.040,mix(s,e,.06),.0265,0]);C.push([add(h,mul(P.f,.006)),.052,mix(h,n,.42),.047,z[3]]);});
  /* 대역(남성 체형): 어깨와 가슴통을 넓히고 골반을 좁힌다 */
  if(ch.id===4){f.E=f.E.map(function(e){return e.slice();});var fe=f.E;fe[0][1]=[.094,.106,.064];fe[1][1]=[.080,.066,.056];fe[2][1]=[.075,.072,.053];[3,5].forEach(function(i){fe[i][0]=add(fe[i][0],mul(K.f,-.020));fe[i][1]=[.044,.034,.034];});[4,6].forEach(function(i){fe[i][1]=[.044,.050,.042];});C.forEach(function(c){if(c[4]===2||c[4]===4||c[4]===1){c[1]*=1.14;c[3]*=1.14;}});['R','L'].forEach(function(S){C.push([mix(J.n,J['s'+S],.55),.036,J['s'+S],.041,0]);});}
  var Hh=[],Q=[],S2=[],q3=[],wd=o.wind;function hp(x,y,z){return at(hc,N,x*hs,y*hs,z*hs);}function ac(a,ra,z,rb,c){Q.push(a.concat(ra));S2.push(z.concat(rb));q3.push(c);}
  if(ch.id===1){var p=hp(-.030,.066,-.040),g=nz(add([0,-1,0],wd)),dir=nz(add(mul(N.l,-.75),add(mul(N.u,.35),mul(N.f,-.55))));[.015,.026,.030,.030,.027,.021,.011].forEach(function(r,i){Hh.push(p.concat(i===0?-r:r));var q=add(p,mul(dir,.046));var ax=sub(J.n,J.pel),tt=Math.max(-.2,Math.min(1.1,dot(sub(q,J.pel),ax)/dot(ax,ax))),m=add(J.pel,mul(ax,tt)),v=sub(q,m),L=V.len(v),nd=.105+r;if(L<nd&&tt<1.05){v=add(v,mul(K.f,-.04));q=add(m,mul(nz(v),nd));}if(q[1]<.03)q[1]=.03;p=q;dir=nz(add(mul(dir,.42),g));});
    var pk=[.95,.45,.60],pd=[.86,.32,.48];[-1,1].forEach(function(k){ac(hp(k*.006,.080,.016),.0060,hp(k*.034,.092,.014),.0145,pk);ac(hp(k*.006,.079,.016),.0050,hp(k*.034,.078,.016),.0110,pk);});ac(hp(-.003,.080,.019),.0088,hp(.003,.080,.019),.0088,pd);
    [-1,1].forEach(function(k){});}
  if(ch.id===2){var tl=[.18,.72,.68];ac(hp(-.0045,-.004,.0612),.0017,hp(.0045,-.004,.0612),.0017,tl);[-1,1].forEach(function(k){ac(hp(k*.0360,-.004,.0505),.0017,hp(k*.0560,.002,.006),.0017,tl);});ac(hp(.006,.086,-.010),.0052,hp(.018,.104,-.010),.0066,[.13,.12,.22]);}
  if(ch.id===3){var au=[.96,.76,.27];[-1,1].forEach(function(k){var a=at(J.n,K,k*.020,.006,.042),z=at(J.w,K,k*.030,.126,.081);ac(a,.0024,z,.0022,au);ac(z,.0092,add(z,mul(K.u,-.001)),.0092,au);});}
  while(Hh.length<NH)Hh.push(hc.concat(-.01));while(Q.length<NA){Q.push([0,-9,0,.001]);S2.push([0,-9.1,0,.001]);q3.push([1,1,1]);}
  return {f:f,C:C,H:Hh,Q:Q,S:S2,qc:q3,hc:hc};}
function glc(cv){var g=cv.getContext('webgl',{antialias:false,preserveDrawingBuffer:true,alpha:true});if(!g)return null;function sh(t,s){var o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(o));return o;}
  var p=g.createProgram();try{g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));g.attachShader(p,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw new Error(g.getProgramInfoLog(p));}catch(e){if(window.console)console.warn('tights3d',e.message);return null;}
  g.useProgram(p);var bf=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,bf);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);var la=g.getAttribLocation(p,'a');g.enableVertexAttribArray(la);g.vertexAttribPointer(la,2,g.FLOAT,false,0,0);var U={};function u(n){return U[n]||(U[n]=g.getUniformLocation(p,n));}function fl(a){return new Float32Array([].concat.apply([],a));}
  return function(o,C,w,op){op=op||{};var ch=CH[w],hs=op.hs||1.12,m=build(o,ch,hs),J=o.J,b=o.bones,i,a=[],z=[],gr=[];g.viewport(0,0,cv.width,cv.height);g.uniform2f(u('R'),cv.width,cv.height);g.uniform3fv(u('ce'),C.e);g.uniform3fv(u('cf'),C.f);g.uniform3fv(u('cr'),C.r);g.uniform3fv(u('cu'),C.u);g.uniform4f(u('cw'),C.s,C.ox,C.oy,cv.width/cv.height);
    for(i=0;i<NC;i++){var c=m.C[i];if(c){a.push(c[0].concat(c[1]));z.push(c[2].concat(c[3]));gr.push(c[4]);}else{a.push([0,0,0,0]);z.push([0,1,0,0]);gr.push(-1);}}g.uniform4fv(u('A[0]'),fl(a));g.uniform4fv(u('Z[0]'),fl(z));g.uniform1fv(u('gr[0]'),new Float32Array(gr));
    var E=m.f.E;g.uniform3fv(u('Ec[0]'),fl(E.map(function(e){return e[0];})));g.uniform3fv(u('Er[0]'),fl(E.map(function(e){return e[1];})));g.uniform1fv(u('Ef[0]'),new Float32Array(E.map(function(e){return e[2];})));
    g.uniform4fv(u('H[0]'),fl(m.H));g.uniform4fv(u('Q[0]'),fl(m.Q));g.uniform4fv(u('S[0]'),fl(m.S));g.uniform3fv(u('qc[0]'),fl(m.qc));var F=[o.P,o.K,o.N];g.uniform3fv(u('X[0]'),fl(F.map(function(q){return q.l;})));g.uniform3fv(u('Y[0]'),fl(F.map(function(q){return q.u;})));g.uniform3fv(u('W[0]'),fl(F.map(function(q){return q.f;})));
    var jp=[],jd=[];['R','L'].forEach(function(S){jp.push(J['wr'+S],add(J['a'+S],mul(b['sh'+S],-.022)));jd.push(b['fa'+S],b['sh'+S]);});g.uniform3fv(u('jp[0]'),fl(jp));g.uniform3fv(u('jd[0]'),fl(jd));
    g.uniform3fv(u('wp'),J.w);g.uniform3fv(u('hc'),m.hc);g.uniform3fv(u('ac'),ch.ac);g.uniform1f(u('hs'),hs);g.uniform1f(u('who'),ch.id);g.uniform1f(u('ex'),EX[o.face]||0);var lt=op.light||{d:[-.5,.8,-.7],t:[1,1,1],r:.26,b:[1,1,1]};g.uniform3fv(u('ld'),lt.d);g.uniform3fv(u('tc'),lt.t);g.uniform3fv(u('bc'),lt.b);g.uniform1f(u('rs'),lt.r);g.uniform1f(u('cl'),op.clear?1:0);g.uniform1f(u('grd'),op.grid?1:0);g.uniform1f(u('ln'),op.lines===false?0:1);g.disable(g.BLEND);g.drawArrays(g.TRIANGLES,0,3);};}
G.TIGHTS3D={CH:CH,gl:glc};
})(window);
