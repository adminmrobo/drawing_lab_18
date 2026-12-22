/* ===================== 겨루기 인형 엔진 (18 포즈·격투 편) =====================
   뼈마다 화면 기준 각도로 자세를 준다. 각도: 0 = 아래, +90 = 보는 사람 오른쪽, −90 = 왼쪽, 180 = 위.
   무게중심은 몸 부위의 무게 비율(Winter 2009)로 실제 계산한다. */
var BC={skin:'#fff0e4',line:'#3a3f47',guide:'#e0337f',box:'#e9eef5',boxd:'#c9d3df',sil:'#2b3038'};
function lab(s,x,y,t,o){o=o||{};ktxt(s,x,y,t,{size:o.size||13,anchor:o.anchor||'middle',fill:o.fill||C.ink,weight:o.weight||'bold'});}
function V(h){var v={};ctl(h).querySelectorAll('input,select').forEach(function(i){v[i.name]=i.type==='checkbox'?i.checked:(i.tagName==='SELECT'?i.value:+i.value);});return v;}
function okRow(s,x,y,t,ok){ktxt(s,x,y,(ok?'✔ ':'✘ ')+t,{size:12.5,fill:ok?C.green:C.red,weight:'bold'});}
function bar(s,x,y,w,lab_,v,mn,mx,good,txt){ktxt(s,x,y-6,lab_,{size:12,fill:C.muted,weight:'bold'});el('rect',{x:x,y:y,width:w,height:12,rx:6,fill:'#e9edf2'},s);
  if(good)el('rect',{x:x+w*(good[0]-mn)/(mx-mn),y:y,width:w*(good[1]-good[0])/(mx-mn),height:12,rx:4,fill:'#d6f0dd'},s);
  var t=clamp((v-mn)/(mx-mn),0,1);el('rect',{x:x,y:y,width:w*t,height:12,rx:6,fill:C.teal,opacity:0.8},s);ktxt(s,x+w+6,y+11,txt,{size:12,fill:C.ink,weight:'bold'});}
function panelOf(h,W,H,draw){function go(){var s=svgOf(h,W,H);bg(s,W,H);var t=draw(s,V(h));out(h).innerHTML=t||'';}allIn(h,go);go();}
function pol(p,L,a){return [p[0]+Math.sin(rad(a))*L,p[1]+Math.cos(rad(a))*L];}
function md(a,b,t){return [lerp(a[0],b[0],t),lerp(a[1],b[1],t)];}
function rotv(x,y,a){var c=Math.cos(rad(a)),n=Math.sin(rad(a));return [x*c-y*n,x*n+y*c];}
function poly(s,pts,fill,stroke,w,op){return el('path',{d:'M'+pts.map(function(p){return P2(p[0],p[1]);}).join(' L')+'Z',fill:fill,stroke:stroke||BC.line,'stroke-width':w==null?1.8:w,'stroke-linejoin':'round',opacity:op},s);}
function cap(s,pts,w,fill,stroke,sw){var d='M'+pts.map(function(p){return P2(p[0],p[1]);}).join(' L');sw=sw==null?1.9:sw;
  el('path',{d:d,fill:'none',stroke:stroke||BC.line,'stroke-width':w+sw*2,'stroke-linecap':'round','stroke-linejoin':'round'},s);el('path',{d:d,fill:'none',stroke:fill,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round'},s);}
/* 점점 굵어지는 마디: 과장 원근에 쓴다 */
function taper(s,a,b,wa,wb,fill,sil){var g=Math.atan2(b[1]-a[1],b[0]-a[0]),nx=-Math.sin(g),ny=Math.cos(g);var st=sil?BC.sil:BC.line;
  el('circle',{cx:a[0],cy:a[1],r:wa/2,fill:fill,stroke:st,'stroke-width':1.9},s);el('circle',{cx:b[0],cy:b[1],r:wb/2,fill:fill,stroke:st,'stroke-width':1.9},s);
  poly(s,[[a[0]+nx*wa/2,a[1]+ny*wa/2],[b[0]+nx*wb/2,b[1]+ny*wb/2],[b[0]-nx*wb/2,b[1]-ny*wb/2],[a[0]-nx*wa/2,a[1]-ny*wa/2]],fill,'none',0);
  ln(s,a[0]+nx*wa/2,a[1]+ny*wa/2,b[0]+nx*wb/2,b[1]+ny*wb/2,{stroke:st,w:1.9});ln(s,a[0]-nx*wa/2,a[1]-ny*wa/2,b[0]-nx*wb/2,b[1]-ny*wb/2,{stroke:st,w:1.9});}
var WHO={haru:{top:'#dcd0f5',bot:'#ffffff',belt:'#26306b',hair:'#f4a9c4',long:1},sia:{top:'#4a4d5a',bot:'#5b5f6e',belt:'#c9ced8',hair:'#23252d',long:1},moa:{top:'#e6c9a0',bot:'#fffaf2',belt:'#b8434b',hair:'#cdbb9f',long:1},
 teacher:{top:'#aab0b9',bot:'#3d4453',belt:'#e9c14e',hair:'#2c3560',long:0},doctor:{top:'#ffffff',bot:'#ffffff',belt:'#24262c',hair:'#3a3840',long:0},'':{top:'#eef2f7',bot:'#e3e9f1',belt:'#9aa5b1',hair:'',long:0}};
/* o: x,y(골반 가운데) · H(머리 높이) · lean 몸통 · sh 어깨선 · hp 골반선 · curve 몸통 휨 · head · la,ra,ll,rl=[위 마디, 아래 마디] · sw,hw 너비 · gy 바닥(가장 낮은 발을 맞춤) · who · sil · hf 머리카락 방향 · hl 길이 · back 뒤에 그릴 팔다리 · face */
function fpts(o){var H=o.H||34,x=o.x,y=o.y==null?200:o.y,lean=o.lean||0;var up=function(L,a){return [Math.sin(rad(a))*L,-Math.cos(rad(a))*L];};
  var pel=[x,y];var u=up(H*2.05,lean);var ch=[pel[0]+u[0],pel[1]+u[1]];var sw=(o.sw==null?0.72:o.sw)*H,hw=(o.hw==null?0.42:o.hw)*H;
  var a=rotv(-sw,0,(o.sh||0)+lean),b=rotv(sw,0,(o.sh||0)+lean),c=rotv(-hw,0,(o.hp||0)),d=rotv(hw,0,(o.hp||0));
  var P_={H:H,pel:pel,ch:ch,sL:[ch[0]+a[0],ch[1]+a[1]],sR:[ch[0]+b[0],ch[1]+b[1]],hL:[pel[0]+c[0],pel[1]+c[1]],hR:[pel[0]+d[0],pel[1]+d[1]]};
  var ls=o.ls||{};function limb(s0,an,L1,L2,L3,k){k=k||[1,1,1];var e=pol(s0,L1*H*k[0],an[0]),w=pol(e,L2*H*k[1],an[1]);return [s0,e,w,pol(w,L3*H*k[2],an[2]==null?an[1]:an[2])];}
  P_.la=limb(P_.sL,o.la||[-8,-4],1.25,1.1,0.42,ls.la);P_.ra=limb(P_.sR,o.ra||[8,4],1.25,1.1,0.42,ls.ra);
  P_.ll=limb(P_.hL,o.ll||[-4,-3],1.72,1.68,0,ls.ll);P_.rl=limb(P_.hR,o.rl||[4,3],1.72,1.68,0,ls.rl);
  var nk=up(H*0.32,lean+(o.head||0)*0.4);P_.nk=[ch[0]+nk[0],ch[1]+nk[1]];var hd=up(H*0.5,lean*0.6+(o.head||0));P_.hd=[P_.nk[0]+hd[0],P_.nk[1]+hd[1]];P_.ht=lean*0.6+(o.head||0);
  if(o.gy!=null){var low=Math.max(P_.ll[2][1],P_.rl[2][1])+H*0.2;var dy=o.gy-(o.air||0)-low;['pel','ch','sL','sR','hL','hR','nk','hd'].forEach(function(k){P_[k]=[P_[k][0],P_[k][1]+dy];});['la','ra','ll','rl'].forEach(function(k){P_[k]=P_[k].map(function(q){return [q[0],q[1]+dy];});});}
  P_.com=comOf(P_);return P_;}
var MASS=[['hd',0.081],['tr',0.497],['la',0.05],['ra',0.05],['ll',0.161],['rl',0.161]];
function comOf(p){var X=0,Y=0;function ad(q,m){X+=q[0]*m;Y+=q[1]*m;}ad(p.hd,0.081);ad(md(p.ch,p.pel,0.5),0.497);['la','ra'].forEach(function(k){ad(md(p[k][0],p[k][1],0.44),0.028);ad(md(p[k][1],p[k][2],0.68),0.022);});['ll','rl'].forEach(function(k){ad(md(p[k][0],p[k][1],0.43),0.1);ad(md(p[k][1],p[k][2],0.61),0.061);});return [X,Y];}
/* 굵기가 점점 변하는 팔다리: 선을 먼저, 살을 나중에 그려 한 덩어리로 보이게 한다 */
function tlimb(g,pts,ws,fill,st){[1,0].forEach(function(k){for(var i=0;i<pts.length;i++){el('circle',{cx:pts[i][0],cy:pts[i][1],r:ws[i]/2+k*1.9,fill:k?st:fill},g);if(i<pts.length-1){var a=pts[i],b=pts[i+1],t=Math.atan2(b[1]-a[1],b[0]-a[0]),nx=-Math.sin(t),ny=Math.cos(t),p=ws[i]/2+k*1.9,q=ws[i+1]/2+k*1.9;poly(g,[[a[0]+nx*p,a[1]+ny*p],[b[0]+nx*q,b[1]+ny*q],[b[0]-nx*q,b[1]-ny*q],[a[0]-nx*p,a[1]-ny*p]],k?st:fill,'none',0);}}});}
function footShape(s,a,H,dir,fill,st){el('path',{d:'M'+P2(a[0]-H*0.14*dir,a[1]-H*0.05)+' L'+P2(a[0]+H*0.12*dir,a[1]-H*0.05)+' Q'+P2(a[0]+H*0.5*dir,a[1]+H*0.06)+' '+P2(a[0]+H*0.5*dir,a[1]+H*0.2)+' L'+P2(a[0]-H*0.18*dir,a[1]+H*0.2)+'Z',fill:fill,stroke:st,'stroke-width':1.7,'stroke-linejoin':'round'},s);}
function fighter(s,o){var p=fpts(o),H=p.H,W=WHO[o.who||''],sil=o.sil,st=sil?(o.silc||BC.sil):BC.line,g=el('g',{opacity:o.op==null?1:o.op},s);var F=function(c){return sil?(o.silc||BC.sil):c;};
  var bk=o.back||[],aw=H*0.27,lw=H*0.36;var fd=o.fd||{};
  if(W.long){var hl=(o.hl||1.9)*H,hf=o.hf==null?0:o.hf;var r=[p.hd[0],p.hd[1]-H*0.25],e=pol(r,hl,hf),m=pol(r,hl*0.5,hf*0.7),n=hf>=0?1:-1;var q=pol([0,0],H*0.36,hf*0.7+90);
    el('path',{d:'M'+P2(r[0]-H*0.36,r[1])+' Q'+P2(m[0]-q[0],m[1]-q[1])+' '+P2(e[0]-q[0]*0.5,e[1]-q[1]*0.5)+' L'+P2(e[0]+q[0]*0.4,e[1]+q[1]*0.4)+' Q'+P2(m[0]+q[0],m[1]+q[1])+' '+P2(r[0]+H*0.36,r[1])+'Z',fill:F(W.hair),stroke:st,'stroke-width':1.6,'stroke-linejoin':'round'},g);}
  var fem=o.who==='haru'||o.who==='sia'||o.who==='moa'||o.who==='teacher';
  function arm(k){var L=p[k];if(o.wide&&o.wide[k]){var z=o.wide[k];taper(g,L[0],L[1],aw*z[0],aw*z[1],F(W.top),sil);taper(g,L[1],L[2],aw*z[1],aw*z[2],F(W.top),sil);fist(g,L[2],H*0.2*z[3],F(BC.skin),st,o.open&&o.open[k]);return;}
    if(fem)tlimb(g,[L[0],md(L[0],L[1],.5),L[1],md(L[1],L[2],.3),L[2]],[H*.27,H*.245,H*.2,H*.21,H*.15],F(W.top),st);else cap(g,[L[0],L[1],L[2]],aw,F(W.top),st);var hc=md(L[2],L[3],0.6);fist(g,hc,H*0.17,F(BC.skin),st,o.open&&o.open[k]);}
  function leg(k){var L=p[k];if(o.wide&&o.wide[k]){var z=o.wide[k];taper(g,L[0],L[1],lw*z[0],lw*z[1],F(W.bot),sil);taper(g,L[1],L[2],lw*z[1],lw*z[2],F(W.bot),sil);el('ellipse',{cx:L[2][0],cy:L[2][1],rx:H*0.2*z[3],ry:H*0.3*z[3],fill:F(BC.skin),stroke:st,'stroke-width':1.8},g);return;}
    if(fem)tlimb(g,[L[0],md(L[0],L[1],.4),L[1],md(L[1],L[2],.3),L[2]],[H*.5,H*.46,H*.31,H*.32,H*.18],F(W.bot),st);else cap(g,[L[0],L[1],L[2]],lw,F(W.bot),st);footShape(g,L[2],H,fd[k]||(k==='ll'?-1:1),F(BC.skin),st);}
  var hd_=o.hide||[];bk.forEach(function(k){if(hd_.indexOf(k)>=0)return;if(k[1]==='l')leg(k);else arm(k);});['ll','rl'].forEach(function(k){if(bk.indexOf(k)<0)leg(k);});
  var cv=(o.curve||0)*H;var wl=md(p.sL,p.hL,0.62),wr=md(p.sR,p.hR,0.62);var ww=H*(fem?0.2:0.1),hx=H*(fem?0.23:0.14);
  el('path',{d:'M'+P2(p.sL[0],p.sL[1])+' L'+P2(p.sR[0],p.sR[1])+' Q'+P2(wr[0]-ww+cv,wr[1])+' '+P2(p.hR[0]+hx,p.hR[1]+H*0.1)+' L'+P2(p.hL[0]-hx,p.hL[1]+H*0.1)+' Q'+P2(wl[0]+ww+cv,wl[1])+' '+P2(p.sL[0],p.sL[1])+'Z',fill:F(W.top),stroke:st,'stroke-width':2,'stroke-linejoin':'round'},g);
  if(!sil){var bl=md(p.hL,p.sL,0.16),br=md(p.hR,p.sR,0.16);cap(g,[[bl[0]+cv*0.3,bl[1]],[br[0]+cv*0.3,br[1]]],H*0.13,W.belt,W.belt,0);var nk=md(p.sL,p.sR,0.5),cc=md(p.ch,p.pel,0.45);pth(g,'M'+P2(nk[0]-H*0.18,nk[1])+' L'+P2(cc[0]+cv*0.6,cc[1])+' L'+P2(nk[0]+H*0.18,nk[1]),{w:1.4,stroke:'#7b8592'});}
  ['la','ra'].forEach(function(k){if(bk.indexOf(k)<0)arm(k);});
  cap(g,[md(p.ch,p.nk,0.3),p.nk],H*0.24,F(BC.skin),st,1.5);
  var hg=el('g',{transform:'rotate('+p.ht+' '+p.hd[0]+' '+p.hd[1]+')'},g),c=p.hd,w=H*0.8,h=H;
  if(o.who==='doctor')el('path',{d:'M'+P2(c[0]-w*0.62,c[1]-h*0.05)+' l'+P2(w*0.06,-h*0.3)+' l'+P2(w*0.14,-h*0.02)+' l'+P2(w*0.08,-h*0.24)+' l'+P2(w*0.2,h*0.08)+' l'+P2(w*0.2,-h*0.16)+' l'+P2(w*0.18,h*0.18)+' l'+P2(w*0.2,h*0.02)+' l'+P2(w*0.02,h*0.2)+' l'+P2(w*0.16,h*0.24)+'Z',fill:F(W.hair),stroke:st,'stroke-width':1.6,'stroke-linejoin':'round'},hg);
  else if(o.who==='teacher')el('path',{d:'M'+P2(c[0]-w*0.62,c[1]+h*0.4)+' Q'+P2(c[0]-w*0.75,c[1]-h*0.62)+' '+P2(c[0],c[1]-h*0.6)+' Q'+P2(c[0]+w*0.75,c[1]-h*0.62)+' '+P2(c[0]+w*0.62,c[1]+h*0.4)+'Z',fill:F(W.hair),stroke:st,'stroke-width':1.6},hg);
  el('ellipse',{cx:c[0],cy:c[1],rx:w/2,ry:h/2,fill:F(BC.skin),stroke:st,'stroke-width':1.9},hg);
  if(o.who==='haru')[-1,1].forEach(function(k){el('circle',{cx:c[0]+k*w*0.36,cy:c[1]-h*0.48,r:w*0.17,fill:F(W.hair),stroke:st,'stroke-width':1.5},hg);});
  if(o.who&&!sil){if(W.long)el('path',{d:'M'+P2(c[0]-w*0.52,c[1]+h*0.05)+' Q'+P2(c[0]-w*0.55,c[1]-h*0.55)+' '+P2(c[0],c[1]-h*0.54)+' Q'+P2(c[0]+w*0.55,c[1]-h*0.55)+' '+P2(c[0]+w*0.52,c[1]+h*0.05)+' Q'+P2(c[0]+w*0.3,c[1]-h*0.2)+' '+P2(c[0],c[1]-h*0.12)+' Q'+P2(c[0]-w*0.3,c[1]-h*0.2)+' '+P2(c[0]-w*0.52,c[1]+h*0.05)+'Z',fill:W.hair,stroke:st,'stroke-width':1.4},hg);
    if(o.who==='haru')ln(hg,c[0],c[1]-h*0.5,c[0],c[1]-h*0.14,{stroke:'#26306b',w:Math.max(2.4,H*0.09)});
    if(o.who==='teacher'){pth(hg,'M'+P2(c[0]-w*0.48,c[1])+' Q'+P2(c[0]-w*0.2,c[1]-h*0.5)+' '+P2(c[0]+w*0.48,c[1]-h*0.02),{fill:W.hair,w:1});ln(hg,c[0]+w*0.5,c[1]+h*0.02,c[0]+w*0.8,c[1]-h*0.2,{stroke:'#e0a520',w:3});}
    if(o.who==='moa'){pth(hg,'M'+P2(c[0]-w*0.5,c[1]-h*0.28)+' Q'+P2(c[0],c[1]-h*0.72)+' '+P2(c[0]+w*0.5,c[1]-h*0.28),{stroke:'#fff',w:H*0.12});pth(hg,'M'+P2(c[0]-w*0.5,c[1]-h*0.28)+' Q'+P2(c[0],c[1]-h*0.72)+' '+P2(c[0]+w*0.5,c[1]-h*0.28),{stroke:'#9aa5b1',w:1,dash:'2 3'});var bx=c[0]+w*0.52,by=c[1]-h*0.12;poly(hg,[[bx,by],[bx-H*0.16,by-H*0.12],[bx-H*0.16,by+H*0.12]],'#fff');poly(hg,[[bx,by],[bx+H*0.18,by-H*0.12],[bx+H*0.18,by+H*0.12]],'#fff');}
    faceOf(hg,c,w,h,o.face||'calm',o.look||0,o.who==='doctor');
    if(o.who==='doctor'){[-1,1].forEach(function(k){el('rect',{x:c[0]+k*w*0.22-w*0.15+(o.look||0)*w*0.1,y:c[1]-h*0.02,width:w*0.3,height:h*0.15,fill:'none',stroke:C.teal,'stroke-width':1.7,rx:1.5},hg);});}}
  return p;}
function fist(g,c,r,fill,st,open){if(open){[-50,-20,10,40].forEach(function(a){var e=pol(c,r*1.9,a+open);cap(g,[c,e],r*0.42,fill,st,1.3);});}el('circle',{cx:c[0],cy:c[1],r:r,fill:fill,stroke:st,'stroke-width':1.8},g);if(!open&&r>9){[-0.45,0,0.45].forEach(function(k){ln(g,c[0]+k*r,c[1]-r*0.62,c[0]+k*r,c[1]-r*0.05,{w:1.4,stroke:st,op:0.7});});}}
/* 표정: 기쁨 joy · 분노 anger · 슬픔 sad · 즐거움 fun · 기합 shout · 차분 calm */
var FACE={joy:[-1,1,1],anger:[1.2,-1,0.7],sad:[-1.3,-1,0],fun:[-0.4,1,0],shout:[1,-0.2,1],calm:[0,0.15,0],surprise:[-1.2,0,1]};
function faceOf(g,c,w,h,k,look,big){var f=FACE[k]||FACE.calm,dx=look*w*0.1;[-1,1].forEach(function(q){var ex=c[0]+q*w*0.21+dx,ey=c[1]+h*0.05;if(k==='joy'||k==='fun')pth(g,'M'+P2(ex-w*0.08,ey+h*0.02)+' Q'+P2(ex,ey-h*0.07)+' '+P2(ex+w*0.08,ey+h*0.02),{w:1.6});else el('ellipse',{cx:ex,cy:ey,rx:w*0.055,ry:h*(k==='surprise'?0.085:0.06),fill:BC.line},g);
    ln(g,ex-w*0.1,ey-h*0.13-q*f[0]*h*0.035,ex+w*0.1,ey-h*0.13+q*f[0]*h*0.035,{w:big?3.2:1.7});});
  var my=c[1]+h*0.27,mw=w*0.15;if(f[2])el('path',{d:'M'+P2(c[0]+dx-mw,my-f[1]*h*0.02)+' Q'+P2(c[0]+dx,my+f[1]*h*0.02-h*0.04)+' '+P2(c[0]+dx+mw,my-f[1]*h*0.02)+' Q'+P2(c[0]+dx,my+h*0.15)+' '+P2(c[0]+dx-mw,my-f[1]*h*0.02)+'Z',fill:'#9c3b48',stroke:BC.line,'stroke-width':1.2},g);
  else pth(g,'M'+P2(c[0]+dx-mw,my-f[1]*h*0.03)+' Q'+P2(c[0]+dx,my+f[1]*h*0.05)+' '+P2(c[0]+dx+mw,my-f[1]*h*0.03),{w:1.6});}
/* 자세 사전 */
var PZ={stand:{},guard:{lean:6,sh:-4,hp:5,la:[-28,-150],ra:[42,150],ll:[-22,-8],rl:[24,6]},
 punch:{lean:16,sh:-3,hp:4,la:[-60,-150],ra:[88,90],ll:[-38,-30],rl:[36,-2]},wind:{lean:-8,sh:8,hp:-5,la:[60,112],ra:[-62,40],ll:[-22,-10],rl:[26,4]},
 mid:{lean:8,sh:2,hp:2,la:[-30,-125],ra:[30,110],ll:[-34,-26],rl:[34,0]},kick:{lean:-26,sh:-8,hp:-20,la:[-40,-140],ra:[30,120],ll:[-4,4],rl:[104,98],hf:-70},
 hook:{lean:10,sh:10,hp:-8,la:[-70,60],ra:[95,170],ll:[-28,-14],rl:[30,4]},dodge:{lean:-34,curve:-0.2,sh:-6,hp:10,la:[-60,-150],ra:[20,100],ll:[-30,14],rl:[22,20]},
 fall:{lean:-48,sh:-12,hp:-14,la:[-120,-150],ra:[70,110],ll:[10,30],rl:[60,40],head:-10},win:{sh:-5,hp:6,la:[-160,-170],ra:[60,150],ll:[-14,-6],rl:[14,8],head:-6},
 squat:{lean:18,la:[-20,60],ra:[30,120],ll:[-68,10],rl:[70,-12]},jump:{lean:8,sh:8,hp:-8,la:[-50,-120],ra:[165,172],ll:[-30,-80],rl:[24,-60]},
 cast:{lean:-6,sh:-5,hp:6,la:[-70,-110],ra:[100,86],ll:[-26,-10],rl:[26,4]},bow:{lean:34,head:26,la:[6,2],ra:[10,4],ll:[-3,-2],rl:[3,2]}};
function pz(n,o){var r={};for(var k in PZ[n])r[k]=PZ[n][k];for(var j in o)r[j]=o[j];return r;}
/* 좌우 뒤집기 */
function flip(o){var r={};for(var k in o)r[k]=o[k];function ng(a){return a?a.map(function(v){return -v;}):a;}r.lean=-(o.lean||0);r.sh=-(o.sh||0);r.hp=-(o.hp||0);r.head=-(o.head||0);r.curve=-(o.curve||0);r.hf=-(o.hf||0);r.la=ng(o.ra);r.ra=ng(o.la);r.ll=ng(o.rl);r.rl=ng(o.ll);
  if(o.open){r.open={};if(o.open.ra)r.open.la=-o.open.ra;if(o.open.la)r.open.ra=-o.open.la;}if(o.back)r.back=o.back.map(function(k){return (k[0]==='l'?'r':'l')+k[1];});if(o.wide){r.wide={};for(var q in o.wide)r.wide[(q[0]==='l'?'r':'l')+q[1]]=o.wide[q];}if(o.fd){r.fd={};for(var z in o.fd)r.fd[(z[0]==='l'?'r':'l')+z[1]]=-o.fd[z];}r.look=-(o.look||0);return r;}
function floor(s,y,W){ln(s,16,y,(W||560)-16,y,{stroke:'#c3ccd6',w:2.4});}
function lineThru(s,a,b,ext,col,w){var g=Math.atan2(b[1]-a[1],b[0]-a[0]),c=Math.cos(g)*ext,n=Math.sin(g)*ext;ln(s,a[0]-c,a[1]-n,b[0]+c,b[1]+n,{stroke:col,w:w||4,op:0.6});}
function comMark(s,p,gy,ok){var c=p.com;ln(s,c[0],c[1],c[0],gy,{stroke:ok?C.green:C.red,w:2.6,dash:'6 4'});el('circle',{cx:c[0],cy:c[1],r:6,fill:'#fff',stroke:ok?C.green:C.red,'stroke-width':3},s);}
function baseOf(p,gy){var H=p.H,xs=[];[p.ll[2],p.rl[2]].forEach(function(a,i){if(a[1]+H*0.2>gy-6){var d=i?1:-1;xs.push(a[0]-H*0.18*d,a[0]+H*0.5*d);}});return xs.length?[Math.min.apply(null,xs),Math.max.apply(null,xs)]:null;}
function rays(s,cx,cy,r0,r1,n,col,w,op){for(var i=0;i<n;i++){var a=i*360/n+((i*37)%11),k=1+((i*53)%7)/9;var p1=pol([cx,cy],r0*k,a),a1=pol([cx,cy],r1,a-w),a2=pol([cx,cy],r1,a+w);poly(s,[p1,a1,a2],col,'none',0,op);}}
function magicCircle(s,cx,cy,rx,ry,col){[1,0.86,0.5].forEach(function(k){el('ellipse',{cx:cx,cy:cy,rx:rx*k,ry:ry*k,fill:'none',stroke:col,'stroke-width':k===1?3:1.6,opacity:0.8},s);});for(var j=0;j<2;j++){var pts=[];for(var i=0;i<3;i++){var a=rad(i*120+j*60-90);pts.push([cx+Math.cos(a)*rx*0.86,cy+Math.sin(a)*ry*0.86]);}poly(s,pts,'none',col,1.8,0.8);}}
/* 실루엣 넓이: 몸을 격자 점으로 재서 둘러싼 상자에서 빈 곳의 비율을 구한다 */
function areaOf(p){var H=p.H,S=[];function ad(a,b,w){S.push([a,b,w/2]);}ad(md(p.sL,p.sR,0.25),md(p.hL,p.hR,0.2),H*0.62);ad(md(p.sL,p.sR,0.75),md(p.hL,p.hR,0.8),H*0.62);ad(p.sL,p.sR,H*0.3);ad(p.hd,p.hd,H*0.94);['la','ra'].forEach(function(k){ad(p[k][0],p[k][1],H*0.31);ad(p[k][1],p[k][2],H*0.31);ad(p[k][3],p[k][3],H*0.36);});['ll','rl'].forEach(function(k){ad(p[k][0],p[k][1],H*0.4);ad(p[k][1],p[k][2],H*0.4);});
  var x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;S.forEach(function(q){[q[0],q[1]].forEach(function(z){x0=Math.min(x0,z[0]-q[2]);x1=Math.max(x1,z[0]+q[2]);y0=Math.min(y0,z[1]-q[2]);y1=Math.max(y1,z[1]+q[2]);});});
  var st=H/8,n=0,m=0;for(var x=x0;x<=x1;x+=st)for(var y=y0;y<=y1;y+=st){n++;for(var i=0;i<S.length;i++){var a=S[i][0],b=S[i][1],vx=b[0]-a[0],vy=b[1]-a[1],L=vx*vx+vy*vy,t=L?clamp(((x-a[0])*vx+(y-a[1])*vy)/L,0,1):0,dx=x-a[0]-t*vx,dy=y-a[1]-t*vy;if(dx*dx+dy*dy<=S[i][2]*S[i][2]){m++;break;}}}
  return {empty:1-m/n,box:[x0,y0,x1,y1]};}
