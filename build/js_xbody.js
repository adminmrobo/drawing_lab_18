/* ===================== 타이즈를 입은 X1·X2·X3 (실험 인형) =====================
   관절 자리(fpts)와 무게 계산은 그대로 두고, 겉모습만 이음매 없는 한 덩어리 몸으로 그린다.
   하루 자리는 X1, 시아 자리는 X2, 모아 자리는 X3가 대신 선다. */
var XW={haru:1,sia:2,moa:3,teacher:2,doctor:3,x1:1,x2:2,x3:3};
var XC={body:'#46527f',dark:'#1a2040',seam:'#aab6e2',lite:'#5d6b9e'};
function catm(pts){var n=pts.length,d='M'+P2(pts[0][0],pts[0][1]);for(var i=0;i<n;i++){var a=pts[(i-1+n)%n],b=pts[i],c=pts[(i+1)%n],e=pts[(i+2)%n];d+=' C'+P2(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6)+' '+P2(c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6)+' '+P2(c[0],c[1]);}return d+'Z';}
/* 여러 굵기를 매끈하게 잇는 팔다리의 바깥선 */
function sleeve(P,R){var L=[],Q=[],n=P.length;for(var i=0;i<n;i++){var a=P[Math.max(0,i-1)],b=P[Math.min(n-1,i+1)],t=Math.atan2(b[1]-a[1],b[0]-a[0]),x=-Math.sin(t),y=Math.cos(t);L.push([P[i][0]+x*R[i],P[i][1]+y*R[i]]);Q.unshift([P[i][0]-x*R[i],P[i][1]-y*R[i]]);}return catm(L.concat(Q));}
function fighter(s,o){var p=fpts(o),H=p.H,sil=o.sil,x=XW[o.who]||1,g=el('g',{opacity:o.op==null?1:o.op},s);
  var B=sil?(o.silc||BC.sil):XC.body,D=sil?B:XC.dark,bk=o.back||[],hide=o.hide||[],fd=o.fd||{},cv=(o.curve||0)*H,lw=Math.max(1.4,H*.045);
  function shape(d,w){el('path',{d:d,fill:B,stroke:D,'stroke-width':w==null?lw:w,'stroke-linejoin':'round'},g);}
  function dot(c,r){el('circle',{cx:c[0],cy:c[1],r:r,fill:B},g);}
  function seam(pts,w,bent){if(sil)return;pth(g,'M'+P2(pts[0][0],pts[0][1])+(pts.length>2?(bent?' L':' Q')+P2(pts[1][0],pts[1][1])+(bent?' L':' ')+P2(pts[2][0],pts[2][1]):' L'+P2(pts[1][0],pts[1][1])),{stroke:XC.seam,w:w||Math.max(.8,H*.022),op:.75});}
  function arm(k){var L=p[k];if(o.wide&&o.wide[k]){var z=o.wide[k],aw=H*.27;taper(g,L[0],L[1],aw*z[0],aw*z[1],B,sil);taper(g,L[1],L[2],aw*z[1],aw*z[2],B,sil);dot(L[1],aw*z[1]/2-.6);fist(g,L[2],H*.2*z[3],sil?B:XC.lite,D,o.open&&o.open[k]);return;}
    var hc=md(L[2],L[3],.6);fist(g,hc,H*.155,B,D,o.open&&o.open[k]);
    shape(sleeve([L[0],md(L[0],L[1],.35),md(L[0],L[1],.75),L[1],md(L[1],L[2],.3),md(L[1],L[2],.75),L[2]],[H*.135,H*.135,H*.112,H*.1,H*.108,H*.085,H*.07]));dot(L[2],H*.066);seam([md(L[0],L[1],.15),L[1],md(L[1],L[2],.9)],0,1);}
  function leg(k){var L=p[k];if(o.wide&&o.wide[k]){var z=o.wide[k],w=H*.36;taper(g,L[0],L[1],w*z[0],w*z[1],B,sil);taper(g,L[1],L[2],w*z[1],w*z[2],B,sil);dot(L[1],w*z[1]/2-.6);el('ellipse',{cx:L[2][0],cy:L[2][1],rx:H*.2*z[3],ry:H*.3*z[3],fill:sil?B:XC.lite,stroke:D,'stroke-width':lw},g);return;}
    footShape(g,L[2],H,fd[k]||(k==='ll'?-1:1),B,D);
    shape(sleeve([L[0],md(L[0],L[1],.25),md(L[0],L[1],.65),L[1],md(L[1],L[2],.28),md(L[1],L[2],.65),L[2]],[H*.24,H*.255,H*.195,H*.145,H*.16,H*.115,H*.082]));dot(L[2],H*.076);seam([md(L[0],L[1],.2),L[1],md(L[1],L[2],.92)],0,1);}
  /* 리본으로 묶은 옆머리(X1)와 바람 실험용 긴 머리카락 */
  var windy=o.hf!=null||o.hl!=null,hcol=sil?B:'#2b2f45';
  if(windy){var hl=(o.hl||1.9)*H,hf=o.hf||0,r=[p.hd[0],p.hd[1]-H*.25],e=pol(r,hl,hf),m=pol(r,hl*.5,hf*.7),q=pol([0,0],H*.3,hf*.7+90);
    el('path',{d:'M'+P2(r[0]-H*.3,r[1])+' Q'+P2(m[0]-q[0],m[1]-q[1])+' '+P2(e[0]-q[0]*.3,e[1]-q[1]*.3)+' L'+P2(e[0]+q[0]*.3,e[1]+q[1]*.3)+' Q'+P2(m[0]+q[0],m[1]+q[1])+' '+P2(r[0]+H*.3,r[1])+'Z',fill:hcol,stroke:D,'stroke-width':lw,'stroke-linejoin':'round'},g);}
  bk.forEach(function(k){if(hide.indexOf(k)>=0)return;if(k[1]==='l')leg(k);else arm(k);});
  ['ll','rl'].forEach(function(k){if(bk.indexOf(k)<0&&hide.indexOf(k)<0)leg(k);});
  /* 목에서 골반까지 한 번에 이은 몸통 */
  var n0=md(p.ch,p.nk,.45),ax=[p.pel[0]-p.ch[0],p.pel[1]-p.ch[1]],T=Math.hypot(ax[0],ax[1])||1,dn=[ax[0]/T,ax[1]/T],sx=[(p.sR[0]-p.sL[0]),(p.sR[1]-p.sL[1])],S=Math.hypot(sx[0],sx[1])||1;sx=[sx[0]/S,sx[1]/S];var hx=[p.hR[0]-p.hL[0],p.hR[1]-p.hL[1]],Hh=Math.hypot(hx[0],hx[1])||1;hx=[hx[0]/Hh,hx[1]/Hh];
  function at(c,u,a,b){return [c[0]+u[0]*a*H+dn[0]*b*H,c[1]+u[1]*a*H+dn[1]*b*H];}
  var mid=md(p.ch,p.pel,.62),ux=[(sx[0]+hx[0])/2,(sx[1]+hx[1])/2],w0=[mid[0]+cv,mid[1]],rib=md(p.ch,p.pel,.28);rib=[rib[0]+cv*.45,rib[1]];
  var tor=[at(n0,sx,-.115,0),at(p.sL,sx,.1,-.13),at(p.sL,sx,-.06,-.02),at(p.sL,sx,.03,.26),at(rib,sx,-.52,0),at(w0,ux,-.37,0),at(p.hL,hx,-.18,-.12),at(p.hL,hx,-.23,.2),at(p.pel,hx,-.2,.42),at(p.pel,hx,0,.36),at(p.pel,hx,.2,.42),at(p.hR,hx,.23,.2),at(p.hR,hx,.18,-.12),at(w0,ux,.37,0),at(rib,sx,.52,0),at(p.sR,sx,-.03,.26),at(p.sR,sx,.06,-.02),at(p.sR,sx,-.1,-.13),at(n0,sx,.115,0)];
  shape(catm(tor));
  /* 다리와 이어지는 곳의 선을 살로 덮어 한 덩어리로 */
  ['ll','rl'].forEach(function(k){if(bk.indexOf(k)<0&&hide.indexOf(k)<0&&!(o.wide&&o.wide[k])){var L=p[k];el('path',{d:sleeve([md(p.pel,L[0],.75),L[0],md(L[0],L[1],.14),md(L[0],L[1],.26)],[H*.1,H*.2,H*.215,H*.215]),fill:B},g);}});
  if(!sil){var cw=[w0[0],w0[1]],nb=at(p.ch,sx,0,.02);seam([nb,[cw[0]+(cw[0]-(nb[0]+p.pel[0])/2),cw[1]],at(p.pel,hx,0,.2)]);seam([at(p.hL,hx,-.1,.02),at(p.pel,hx,0,.3),at(p.hR,hx,.1,.02)]);}
  ['la','ra'].forEach(function(k){if(bk.indexOf(k)>=0||hide.indexOf(k)>=0)return;arm(k);if(!(o.wide&&o.wide[k])){var L=p[k],i=k==='la'?1:-1;el('path',{d:sleeve([at(L[0],sx,i*.12,.05),L[0],md(L[0],L[1],.18)],[H*.1,H*.115,H*.118]),fill:B},g);}});
  shape(sleeve([md(p.ch,p.nk,.1),md(p.ch,p.nk,.9),md(p.nk,p.hd,.5)],[H*.13,H*.105,H*.11]),lw*.8);dot(md(p.ch,p.nk,.05),H*.12);
  /* 머리 */
  var hg=el('g',{transform:'rotate('+p.ht+' '+p.hd[0]+' '+p.hd[1]+')'},g),c=p.hd,w=H*.78,h=H,lk=(o.look||0)*w*.12,hc2=sil?B:'#39436c';
  if(x===3)[-1,1].forEach(function(k){poly(hg,[[c[0]+k*w*.12,c[1]-h*.42],[c[0]+k*w*.46,c[1]-h*.72],[c[0]+k*w*.5,c[1]-h*.18]],hc2,D,lw);});
  el('path',{d:'M'+P2(c[0]-w*.5,c[1]-h*.08)+' C'+P2(c[0]-w*.52,c[1]-h*.68)+' '+P2(c[0]+w*.52,c[1]-h*.68)+' '+P2(c[0]+w*.5,c[1]-h*.08)+' C'+P2(c[0]+w*.49,c[1]+h*.24)+' '+P2(c[0]+w*.2,c[1]+h*.5)+' '+P2(c[0],c[1]+h*.5)+' C'+P2(c[0]-w*.2,c[1]+h*.5)+' '+P2(c[0]-w*.49,c[1]+h*.24)+' '+P2(c[0]-w*.5,c[1]-h*.08)+'Z',fill:hc2,stroke:D,'stroke-width':lw},hg);
  if(x===1){var bx=c[0]-w*.44,by=c[1]-h*.34;if(!windy)el('path',{d:'M'+P2(bx,by)+' q'+P2(-w*.34,h*.2)+' '+P2(-w*.16,h*.62)+' q'+P2(w*.22,-h*.2)+' '+P2(w*.24,-h*.52)+'Z',fill:hcol,stroke:D,'stroke-width':lw*.8},hg);
    var pk=sil?B:'#f08bb4';poly(hg,[[bx,by],[bx-w*.24,by-h*.17],[bx-w*.26,by+h*.08]],pk,D,lw*.7);poly(hg,[[bx,by],[bx+w*.12,by-h*.24],[bx+w*.26,by-h*.08]],pk,D,lw*.7);}
  if(x===2)el('path',{d:'M'+P2(c[0]-w*.56,c[1]-h*.2)+' C'+P2(c[0]-w*.72,c[1]-h*.62)+' '+P2(c[0]+w*.2,c[1]-h*.78)+' '+P2(c[0]+w*.52,c[1]-h*.28)+' Q'+P2(c[0],c[1]-h*.42)+' '+P2(c[0]-w*.56,c[1]-h*.2)+'Z',fill:sil?B:'#26306b',stroke:D,'stroke-width':lw,'stroke-linejoin':'round'},hg);
  if(!sil){xface(hg,c,w,h,o.face||'calm',lk);
    if(x===2)[-1,1].forEach(function(k){el('circle',{cx:c[0]+k*w*.21+lk,cy:c[1]+h*.05,r:w*.17,fill:'none',stroke:'#2fd0bd','stroke-width':Math.max(1.2,H*.04)},hg);});
    if(x===3){var a1=at(p.ch,sx,-.1,.1),a2=at(p.ch,sx,.1,.1);[a1,a2].forEach(function(a){el('circle',{cx:a[0],cy:a[1],r:H*.075,fill:'#f4c542',stroke:D,'stroke-width':lw*.7},g);});}}
  return p;}
/* 흰 눈 둘과 작은 입만으로 감정을 보인다 */
function xface(g,c,w,h,k,dx){var f=FACE[k]||FACE.calm,W='#ffffff',lw=Math.max(1.3,h*.05);[-1,1].forEach(function(q){var x=c[0]+q*w*.21+dx,y=c[1]+h*.05;
    if(k==='joy'||k==='fun')pth(g,'M'+P2(x-w*.09,y+h*.03)+' Q'+P2(x,y-h*.1)+' '+P2(x+w*.09,y+h*.03),{stroke:W,w:lw*1.3});
    else el('ellipse',{cx:x,cy:y,rx:w*(k==='surprise'?.095:.075),ry:h*(k==='surprise'?.12:.095),fill:W,transform:'rotate('+(q*f[0]*14)+' '+x+' '+y+')'},g);
    if(k!=='calm'&&k!=='joy'&&k!=='surprise')ln(g,x-w*.11,y-h*.16-q*f[0]*h*.04,x+w*.11,y-h*.16+q*f[0]*h*.04,{stroke:W,w:lw});});
  if(k==='calm')return;var my=c[1]+h*.29,mw=w*.13;if(f[2])el('ellipse',{cx:c[0]+dx,cy:my,rx:mw,ry:h*.07*Math.max(.7,f[2]),fill:W},g);else pth(g,'M'+P2(c[0]+dx-mw,my-f[1]*h*.03)+' Q'+P2(c[0]+dx,my+f[1]*h*.06)+' '+P2(c[0]+dx+mw,my-f[1]*h*.03),{stroke:W,w:lw});}
/* 어두운 몸 위에서도 보이도록 흰 테를 두른 안내선 */
function lineThru(s,a,b,ext,col,w){var g=Math.atan2(b[1]-a[1],b[0]-a[0]),c=Math.cos(g)*ext,n=Math.sin(g)*ext;ln(s,a[0]-c,a[1]-n,b[0]+c,b[1]+n,{stroke:'#fff',w:(w||4)+3.4,op:.95});ln(s,a[0]-c,a[1]-n,b[0]+c,b[1]+n,{stroke:col,w:w||4,op:1});}
function comMark(s,p,gy,ok){var c=p.com,q=ok?C.green:C.red;ln(s,c[0],c[1],c[0],gy,{stroke:'#fff',w:5.6});ln(s,c[0],c[1],c[0],gy,{stroke:q,w:2.8,dash:'6 4'});el('circle',{cx:c[0],cy:c[1],r:6.5,fill:'#fff',stroke:q,'stroke-width':3},s);}
