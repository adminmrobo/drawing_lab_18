/* 구조 먼저 그리기 연구실 18 · 포즈·격투 편 — 실험 패널 모음 (외부 라이브러리 없음) */
(function(){
'use strict';
var NS='http://www.w3.org/2000/svg';
var C={teal:'#0f8f84',orange:'#e8731a',navy:'#1e2f6e',blue:'#2458d6',green:'#13733a',red:'#c9302c',purple:'#6b4fb0',grid:'#e3e8ee',muted:'#5b6874',ink:'#16212b'};
var KFONT='"IBM Plex Sans KR","Malgun Gothic","Noto Sans KR",sans-serif';
var RM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var P={};

/* ---------- 공용 도구 ---------- */
function el(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a){if(a[k]!=null)e.setAttribute(k,a[k]);}if(parent)parent.appendChild(e);return e;}
function ktxt(p,x,y,s,a){a=a||{};var t=el('text',{x:x,y:y,'font-size':a.size||13,fill:a.fill||C.muted,'font-family':KFONT,'text-anchor':a.anchor||'start','font-weight':a.weight||'normal'},p);t.textContent=s;return t;}
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'실험 그림: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','실험 그림: '+noteOf(h));h.appendChild(c);return c;}
function out(h){return h.parentNode.querySelector('.readout');}
function ctl(h){return h.parentNode.querySelector('.ctrl');}
function f2(v,d){d=d==null?2:d;if(d===0)return String(Math.round(v));var m=Math.pow(10,d);var s=(Math.round(v*m)/m).toFixed(d);s=s.replace(/\.?0+$/,'');if(s==='-0')s='0';return s;}
function num(v,d){return v<0?'−'+f2(-v,d):f2(v,d);}
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){c=c.replace('#','');return[parseInt(c.substr(0,2),16),parseInt(c.substr(2,2),16),parseInt(c.substr(4,2),16)];}
function rgb(a){return 'rgb('+a.map(function(v){return Math.round(clamp(v,0,255));}).join(',')+')';}
function mix(c1,c2,t){var a=hex(c1),b=hex(c2);return rgb([lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]);}
function shade(c,k){var a=hex(c);return rgb([a[0]*k,a[1]*k,a[2]*k]);}
function rad(d){return d*Math.PI/180;}
function seg(h,sel,cb){var bs=ctl(h).querySelectorAll(sel);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b);});});}
function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function onIn(inp,f){inp.addEventListener('input',f);}
function svgPt(s,e){var m=s.getScreenCTM().inverse();var q=s.createSVGPoint();q.x=e.clientX;q.y=e.clientY;return q.matrixTransform(m);}


function board(el_,items){el_.innerHTML=items.map(function(it){return '<div class="'+(it[2]?'good':'bad')+'"><span>'+it[0]+'</span><b>'+it[1]+'</b></div>';}).join('');}
function say(el_,lines){el_.innerHTML=lines.map(function(l){return '<div class="line"><img src="../assets/chars/'+l[0]+'_'+l[1]+'.webp" alt="" width="48" height="48"><div class="bub"><b>'+l[2]+'</b>'+l[3]+'</div></div>';}).join('');}
function missions(el_,state,touched){el_.querySelectorAll('li').forEach(function(li,i){if(touched&&state[i])li.classList.add('done');});}
var DONE={};

var PC={ink:'#3a3f47',soft:'#9aa5b1',guide:'#e0337f',paper:'#ffffff',hot:'#e8731a',fill:'#dfe6ee'};
function pth(s,d,a){a=a||{};return el('path',{d:d,fill:a.fill||'none',stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-linejoin':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function ln(s,x1,y1,x2,y2,a){a=a||{};return el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function P2(x,y){return x.toFixed(1)+','+y.toFixed(1);}
function wrapT(t,n){var out=[],cur='';t.split(' ').forEach(function(w){if((cur+' '+w).trim().length>n&&cur){out.push(cur);cur=w;}else cur=(cur?cur+' ':'')+w;});if(cur)out.push(cur);var o2=[];out.forEach(function(l){while(l.length>n+2){o2.push(l.slice(0,n));l=l.slice(n);}o2.push(l);});return o2;}
function wtxt(s,x,y,t,n,lh,a){wrapT(t,n).forEach(function(l,i){ktxt(s,x,y+i*lh,l,a);});}
function pick(h,sel){return ctl(h).querySelector(sel);}
function rv(h,name){var e=pick(h,'[name='+name+']');return e?(e.type==='checkbox'?e.checked:(e.tagName==='SELECT'?e.value:+e.value)):null;}
function allIn(h,f){ctl(h).querySelectorAll('input,select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function bg(s,W,H){el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);}
function seg2(h,cb){var bs=ctl(h).querySelectorAll('button[data-v]');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b.dataset.v);});});}
function verdict(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+(ok?'✔ ':'⚠ ')+txt+'</span>';}
function frame(s,x,y,w,h,a){a=a||{};return el('rect',{x:x,y:y,width:w,height:h,fill:a.fill||PC.paper,stroke:a.stroke||PC.ink,'stroke-width':a.w||1.6,rx:a.rx||0},s);}
var CLIPN=0;
function clipTo(s,x,y,w,h){var id='cl'+(++CLIPN)+'_'+Math.floor(Math.random()*1e6);var d=el('defs',{},s);var c=el('clipPath',{id:id},d);el('rect',{x:x,y:y,width:w,height:h},c);return el('g',{'clip-path':'url(#'+id+')'},s);}
function arrow(s,x1,y1,x2,y2,a){a=a||{};var col=a.stroke||PC.ink,w=a.w||2.4,ang=Math.atan2(y2-y1,x2-x1),L=a.head||10;
  if(a.hollow){var nx=-Math.sin(ang)*w*1.6,ny=Math.cos(ang)*w*1.6;var bx=x2-Math.cos(ang)*L,by=y2-Math.sin(ang)*L;
    el('path',{d:'M'+P2(x1+nx,y1+ny)+' L'+P2(bx+nx,by+ny)+' L'+P2(bx+nx*2.6,by+ny*2.6)+' L'+P2(x2,y2)+' L'+P2(bx-nx*2.6,by-ny*2.6)+' L'+P2(bx-nx,by-ny)+' L'+P2(x1-nx,y1-ny)+'Z',fill:'#fff',stroke:col,'stroke-width':1.8,'stroke-linejoin':'round'},s);return;}
  ln(s,x1,y1,x2-Math.cos(ang)*L*0.6,y2-Math.sin(ang)*L*0.6,{stroke:col,w:w,dash:a.dash});
  el('path',{d:'M'+P2(x2,y2)+' L'+P2(x2-Math.cos(ang-0.45)*L,y2-Math.sin(ang-0.45)*L)+' L'+P2(x2-Math.cos(ang+0.45)*L,y2-Math.sin(ang+0.45)*L)+'Z',fill:col},s);}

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

/* ===================== 실험 1~6장 ===================== */
var PW=560,PH=340,GY=316;
P.p1_1=function(h){panelOf(h,PW,PH,function(s,v){var L=v.w==='L';floor(s,GY);
  var p=fighter(s,{x:180,H:40,gy:GY,who:'haru',sh:v.sh,hp:v.hp,curve:(v.sh-v.hp)/70,la:[-30,70],ra:[14,8],ll:L?[-2,1]:[-14,-6],rl:L?[14,6]:[2,-1],face:'calm'});
  lineThru(s,p.sL,p.sR,26,C.blue,6);lineThru(s,p.hL,p.hR,34,BC.guide,6);
  var opp=v.sh*v.hp<0&&Math.abs(v.sh-v.hp)>=8,side=L?v.hp>=3:v.hp<=-3;
  ktxt(s,330,60,'파랑 = 어깨선 '+num(v.sh,0)+'°',{fill:C.blue,weight:'bold'});ktxt(s,330,84,'분홍 = 골반선 '+num(v.hp,0)+'°',{fill:BC.guide,weight:'bold'});
  okRow(s,330,130,'무게 실은 쪽 골반이 올라감',side);okRow(s,330,156,'어깨선이 골반선과 반대',v.sh*v.hp<0);okRow(s,330,182,'두 선의 차이 8° 이상',Math.abs(v.sh-v.hp)>=8);
  bar(s,330,230,150,'두 선이 벌어진 정도',Math.abs(v.sh-v.hp),0,30,[8,22],f2(Math.abs(v.sh-v.hp),0)+'°');
  return opp&&side?'<b>콘트라포스토 완성</b> — 무게를 실은 '+(L?'왼쪽':'오른쪽')+' 골반이 올라가고 어깨는 반대로 내려갔습니다. (화면에서 본 왼쪽·오른쪽)':v.sh===0&&v.hp===0?'두 선이 모두 수평입니다. <b>몬스터 주판봇의 차렷 저주</b>에 걸린 모습입니다.':side?'골반은 맞았습니다. 이제 어깨선을 반대로 기울여 보세요.':'무게를 실은 쪽 골반이 올라가야 합니다. 분홍 선부터 맞춰 보세요.';});};
/* 가슴과 골반이 몸의 어디인지 보이도록 사람(X1)의 몸 위에 바로 겹친다 */
P.p1_2=function(h){panelOf(h,PW,PH,function(s,v){var w=v.w,half=w/2,kw=.6+.4*w/28,H=58,g=clipTo(s,0,0,318,PH);
  var p=fighter(g,{x:160,y:236,H:H,who:'haru',sh:v.a,hp:-v.b,sw:.70*kw,hw:.42*kw,curve:-(v.a+v.b)/190,la:[-128,142],ra:[128,-142],ll:[-7,-4],rl:[7,4],back:['la','ra']});
  var c1=md(p.ch,p.pel,.2),c2=md(p.pel,p.ch,.04);
  function part(c,a,d,col,st){var q=el('g',{transform:'translate('+P2(c[0],c[1])+') rotate('+a+') scale('+(H*kw).toFixed(2)+','+H+')'},g);el('path',{d:d,fill:col,'fill-opacity':.78,stroke:'#fff','stroke-width':.055,'stroke-linejoin':'round'},q);return q;}
  var a1=part(c1,v.a,'M-.16,-.42 C-.46,-.4 -.6,.05 -.57,.46 Q-.54,.6 -.4,.56 L0,.16 L.4,.56 Q.54,.6 .57,.46 C.6,.05 .46,-.4 .16,-.42Z','#b79df0');
  [-.2,-.04,.12].forEach(function(y){[-1,1].forEach(function(k){el('path',{d:'M'+(k*.05)+','+(y-.02)+' Q'+(k*.34)+','+(y-.1)+' '+(k*.5)+','+(y+.1),fill:'none',stroke:'#fff','stroke-width':.03,opacity:.85},a1);});});
  var b1=part(c2,-v.b,'M-.5,-.34 C-.68,-.3 -.66,.0 -.5,.12 C-.4,.2 -.34,.3 -.22,.36 L-.08,.3 L.08,.3 L.22,.36 C.34,.3 .4,.2 .5,.12 C.66,.0 .68,-.3 .5,-.34 C.36,-.36 .24,-.12 .14,-.08 L-.14,-.08 C-.24,-.12 -.36,-.36 -.5,-.34Z','#f58fb8');[-1,1].forEach(function(k){el('ellipse',{cx:k*.2,cy:.2,rx:.055,ry:.07,fill:XC.body,opacity:.8},b1);el('path',{d:'M'+(k*.52)+',-.24 Q'+(k*.5)+',0 '+(k*.3)+',.08',fill:'none',stroke:'#fff','stroke-width':.03,opacity:.85},b1);});
  function loc(c,a,x,y){var r=rotv(x*H*kw,y*H,a);return [c[0]+r[0],c[1]+r[1]];}
  var Lft=30+half*Math.tan(rad(v.a))+half*Math.tan(rad(v.b)),Rgt=30-half*Math.tan(rad(v.a))-half*Math.tan(rad(v.b));
  [[-1,C.orange,Lft],[1,C.teal,Rgt]].forEach(function(q){var k=q[0],A=loc(c1,v.a,k*.6,.46),B=loc(c2,-v.b,k*.64,-.2),m=[(A[0]+B[0])/2-k*(7-(q[2]<27?6:0)),(A[1]+B[1])/2],d='M'+P2(A[0],A[1])+' Q'+P2(m[0],m[1])+' '+P2(B[0],B[1]);
    if(q[2]<28.5)for(var n=q[2]<22?3:2,z=0;z<n;z++){var t=(z+1)/(n+1),y=lerp(A[1],B[1],t),x=lerp(A[0],B[0],t);pth(g,'M'+P2(x-k*2,y)+' q'+P2(-k*12,-3)+' '+P2(-k*24,4),{stroke:'#fff',w:2.4});}
    pth(g,d,{stroke:'#fff',w:10});pth(g,d,{stroke:q[1],w:6});ktxt(s,m[0]+k*30,m[1]+5,f2(q[2],1)+'cm',{size:15,fill:q[1],weight:'bold',anchor:k<0?'end':'start'});});
  lab(s,c1[0],c1[1]+3,'가슴',{fill:'#2d1b66',size:15});lab(s,c2[0],c2[1]+8,'골반',{fill:'#7a1140',size:15});
  bar(s,330,90,150,'왼쪽 옆구리(주황)',Lft,10,50,null,f2(Lft,1)+' cm');bar(s,330,140,150,'오른쪽 옆구리(초록)',Rgt,10,50,null,f2(Rgt,1)+' cm');
  ktxt(s,330,190,'차이 '+f2(Math.abs(Lft-Rgt),1)+' cm',{size:16,fill:C.ink,weight:'bold'});okRow(s,330,220,'한쪽이 접히고 한쪽이 늘어남',Math.abs(Lft-Rgt)>=3);okRow(s,330,246,'접힌 쪽이 너무 짧지 않음(18cm 이상)',Math.min(Lft,Rgt)>=18);
  return '가슴과 골반이 반대로 기울면 <b>한쪽 옆구리는 '+f2(Math.min(Lft,Rgt),1)+'cm로 접히고, 다른 쪽은 '+f2(Math.max(Lft,Rgt),1)+'cm로 늘어납니다</b>. 흰 주름은 접힌 쪽에 생깁니다.';});};
P.p1_3=function(h){var N={guard:'겨눔 자세',sit:'의자에 앉기',jump:'뛰어오르기',walk:'걸어 들어오기'};panelOf(h,PW,PH,function(s,v){var t=v.t;floor(s,GY);
  function B(k,x){var o={x:x,H:36,gy:GY,who:'haru',sh:-t*k,hp:t*k,curve:-t*k/60};if(v.p==='guard'){o=pz('guard',o);o.sh=-t*k;o.hp=t*k;}if(v.p==='sit'){o.la=[-26,50];o.ra=[20,-20];o.ll=[-62,4];o.rl=[60,-6];el('rect',{x:x-34,y:GY-66,width:68,height:66,fill:'#e6ebf1',stroke:BC.line},s);}if(v.p==='jump'){o=pz('jump',o);o.sh=t*k;o.hp=-t*k;o.air=34;}if(v.p==='walk'){o.la=[-20,-6];o.ra=[22,34];o.ll=[-10,-4];o.rl=[16,-14];}return fighter(s,o);}
  var a=B(0,130),b=B(1,390);lineThru(s,b.sL,b.sR,20,C.blue,5);lineThru(s,b.hL,b.hR,28,BC.guide,5);lab(s,130,24,'기울기 0°');lab(s,390,24,'기울기 '+f2(t,0)+'°씩 반대로');
  return '<b>'+N[v.p]+'</b> — '+(t<4?'두 그림이 거의 같습니다. 기울기를 더 주세요.':t<=14?'팔다리는 그대로인데 오른쪽이 더 살아 보입니다. 바꾼 것은 어깨선과 골반선뿐입니다.':'너무 많이 기울이면 넘어지는 자세로 보입니다. 14° 안쪽이 무난합니다(예시).');});};

P.p2_1=function(h){panelOf(h,PW,PH,function(s,v){var k=v.k;floor(s,GY);var p=fighter(s,{x:170+k*14,H:40,gy:GY,who:'sia',lean:-14*k,curve:0.42*k,sh:10*k,hp:-14*k,head:20*k,la:[-20-60*k,-10-120*k],ra:[16+40*k,8+20*k],ll:[-4-10*k,-3+22*k],rl:[6+22*k,4-46*k],hf:-26*k,face:'calm'});
  var ft=[p.ll[2][0],p.ll[2][1]+4];pth(s,'M'+P2(p.hd[0],p.hd[1]-22)+' C'+P2(p.hd[0]-60*k,p.ch[1])+' '+P2(p.pel[0]+80*k,p.pel[1]-20)+' '+P2(ft[0],ft[1]),{stroke:BC.guide,w:10,op:0.35});
  var W=8+k*42,Hh=165,r=W/Hh;bar(s,340,80,140,'S자의 가로 폭 ÷ 키',r,0,0.35,[0.12,0.26],f2(r,2));
  var t=r<0.08?'차렷처럼 곧다':r<0.12?'조금 풀렸지만 약하다':r<=0.26?'부드럽게 흐른다':'허리가 꺾여 보인다';ktxt(s,340,130,t,{size:16,fill:r>=0.12&&r<=0.26?C.green:C.orange,weight:'bold'});
  ktxt(s,340,170,'가로 폭 '+f2(W,0)+'cm, 키 165cm(예시)',{size:12.5});okRow(s,340,205,'머리 → 허리 → 발끝이 한 줄로 이어짐',k>=0.2);
  return 'S자 폭이 '+f2(W,0)+'cm면 키 165cm의 '+f2(r*100,0)+'%입니다. <b>'+t+'</b>. 머리(시작), 허리(꺾이는 곳), 발끝(마무리) 세 곳을 함께 움직입니다.';});};
P.p2_2=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var n=1;if(v.bg2){pth(s,'M20 250 C140 180 120 90 260 70 S460 60 545 20',{stroke:'#cfe4e1',w:26,op:0.8});n++;}
  if(v.sash){n++;}var p=fighter(s,{x:230,H:38,gy:GY,who:'sia',lean:-10,curve:0.3,sh:8,hp:-11,head:12,la:[-80,-150],ra:[60,30],ll:[-10,12],rl:[24,-30],hf:v.hair?-62:0,hl:v.hair?2.8:1.7});if(v.hair)n++;
  if(v.sash){pth(s,'M'+P2(p.hR[0],p.hR[1]-6)+' c50,-20 60,40 120,6 s60,-10 90,-40',{stroke:BC.line,w:12});pth(s,'M'+P2(p.hR[0],p.hR[1]-6)+' c50,-20 60,40 120,6 s60,-10 90,-40',{stroke:'#c9ced8',w:8});}
  if(v.pole){ln(s,470,20,470,GY,{stroke:'#8d99a6',w:9});}
  pth(s,'M'+P2(p.hd[0],p.hd[1]-20)+' C'+P2(p.hd[0]-46,p.ch[1])+' '+P2(p.pel[0]+66,p.pel[1])+' '+P2(p.ll[2][0],p.ll[2][1]),{stroke:BC.guide,w:9,op:0.3});
  lab(s,80,30,'흐르는 곡선 '+n+'개',{size:15,fill:C.teal});
  return '곡선이 '+n+'개입니다. '+(n>=3?'몸은 그대로인데 화면 전체가 부드럽게 흐릅니다.':'머리카락이나 띠를 흘려 곡선을 보태 보세요.')+(v.pole?' 곧은 기둥 하나가 옆에 있으면 곡선이 더 부드러워 보입니다. 기둥이 여러 개면 기둥이 주인공이 됩니다.':'');});};
P.p2_3=function(h){panelOf(h,PW,PH,function(s,v){var x0=30,W=300,H=290,y0=24;var top=v.e>=9.5;frame(s,x0,y0,W,H,{fill:'#a9d8c9'});var g=clipTo(s,x0,y0,W,H);
  var hz=y0+H*0.22,f=150,E=v.e;function proj(X,Z){if(top)return [x0+W/2+X*30,y0+H-(Z-2)/24*H];return [x0+W/2+X*f/Z,hz+E*f/Z*0.62];}
  if(!top)el('rect',{x:x0,y:y0,width:W,height:H*0.22,fill:'#e6f2fb'},g);var L=[],R_=[];for(var z=1.2;z<=26;z+=0.3){var X=Math.sin((z-2)*0.42)*2.2*(top?1:0.4+z/12);L.push(proj(X-1,z));R_.unshift(proj(X+1,z));}
  poly(g,L.concat(R_),'#fff');frame(s,x0,y0,W,H,{fill:'none',w:2.4});
  var near=hz+E*f/3*0.62,far=hz+E*f/12*0.62,sp=top?0:Math.min(near,y0+H)-far;var q=top?0.25:clamp(sp/(H*0.78),0,1);
  var good=!top&&E>=2.4&&E<=5.5;bar(s,360,80,130,'눈높이(m)',E,0.5,10,[2.4,5.5],f2(E,1));ktxt(s,360,130,top?'바로 위에서 봄: 납작하다':E<2.4?'너무 낮음: S자가 눌린다':good?'S자가 잘 보인다':'높음: 지도처럼 보인다',{size:14.5,fill:good?C.green:C.orange,weight:'bold'});
  ktxt(s,360,170,'3m 앞 길의 화면 자리',{size:12.5});ktxt(s,360,190,'지평선 아래 '+(top?'—':f2(E/3*100,0)),{size:15,fill:C.ink,weight:'bold'});ktxt(s,360,216,'12m 앞 길의 화면 자리',{size:12.5});ktxt(s,360,236,'지평선 아래 '+(top?'—':f2(E/12*100,0)),{size:15,fill:C.ink,weight:'bold'});
  return top?'바로 위에서 내려다보면 원근이 사라져 길이 무늬처럼 보입니다.':'지평선에서 내려온 거리 = 100 × 눈높이 ÷ 거리(예시 단위). 가까운 길과 먼 길이 <b>'+f2(E/3*100-E/12*100,0)+'</b>만큼 벌어집니다. '+(good?'두 자리가 넉넉히 벌어져 S자와 깊이가 함께 보입니다.':'눈높이를 2.4~5.5m로 맞춰 보세요.');});};

P.p3_1=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var e=v.e,k=v.k;var u=70;var p=fighter(s,{x:200,H:38,gy:GY,who:'doctor',lean:4,la:[-24,-150],ra:[u,u+e],ll:[-10,-6],rl:[44,44-k],face:e<0||k<0?'surprise':'calm',back:['la']});
  var J=[[p.ra[1],e<0],[p.rl[1],k<0]];J.forEach(function(j){el('circle',{cx:j[0][0],cy:j[0][1],r:15,fill:'none',stroke:j[1]?C.red:C.green,'stroke-width':3,'stroke-dasharray':j[1]?'5 3':null},s);});
  bar(s,370,80,110,'팔꿈치 굽힘',e,-40,150,[0,145],num(e,0)+'°');bar(s,370,130,110,'무릎 굽힘',k,-40,150,[0,140],num(k,0)+'°');okRow(s,370,180,'팔꿈치는 안쪽으로만',e>=0&&e<=145);okRow(s,370,206,'무릎은 뒤쪽으로만',k>=0&&k<=140);
  return e<0||k<0?'<b>반대로 꺾였습니다!</b> 팔꿈치와 무릎은 곧게 편 0°가 끝입니다. 그 너머로 그리면 다친 그림이 됩니다. 옆으로 흔드는 움직임은 어깨와 골반이 맡습니다.':'팔꿈치 '+f2(e,0)+'°, 무릎 '+f2(k,0)+'° — 움직일 수 있는 범위 안입니다.';});};
P.p3_2=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var hp=v.hip,pt=v.p,A=hp+pt;var p=fighter(s,{x:200,H:34,gy:GY,who:'doctor',lean:-pt*0.9,hp:-pt*0.5,sh:0,la:[-50,-150],ra:[30,130],ll:[-3,-2],rl:[A,A],head:pt*0.5,face:'shout'});
  var ht=90-90*Math.cos(rad(A));ln(s,p.rl[2][0]-20,p.rl[2][1],350,p.rl[2][1],{stroke:C.orange,w:1.6,dash:'5 4'});
  bar(s,370,70,110,'다리만 드는 각',hp,0,60,[0,45],f2(hp,0)+'°');bar(s,370,120,110,'골반이 기운 각',pt,0,70,[0,60],f2(pt,0)+'°');ktxt(s,370,168,'합한 각 '+f2(A,0)+'°',{size:16,fill:C.ink,weight:'bold'});ktxt(s,370,194,'발 높이 '+f2(ht,0)+' cm',{size:16,fill:C.orange,weight:'bold'});
  var ok=hp<=45;okRow(s,370,224,'다리 혼자 45° 안(예시)',ok);var z=ht<45?'무릎 높이':ht<100?'허리 높이':ht<135?'가슴 높이':'얼굴 높이';ktxt(s,370,254,'→ '+z,{size:14,fill:C.teal,weight:'bold'});
  return '옆차기 각 = 다리 '+f2(hp,0)+'° + 골반 '+f2(pt,0)+'° = '+f2(A,0)+'°. 발 높이는 <b>'+f2(ht,0)+'cm</b>('+z+')입니다. '+(ok?'몸통이 반대로 누운 만큼 발이 올라갑니다.':'다리만 45° 넘게 벌리면 골반이 빠진 인형처럼 보입니다. 골반을 함께 기울이세요.');});};
P.p3_3=function(h){panelOf(h,PW,PH,function(s,v){var m=v.m,pal=v.palm==='front',H=50,g=clipTo(s,0,0,300,PH);
  var p=fighter(g,{x:150,y:214,H:H,who:'doctor',sw:.8+m*.06,hw:.4,la:[-24,-14],ra:[24,14],ll:[-8,-4],rl:[8,4],open:pal?{la:4,ra:4}:null});
  if(m>=.05){var W=function(d,col,w){pth(g,d,{stroke:'#fff',w:w+2.2,op:.25+m*.5});pth(g,d,{stroke:col,w:w,op:.45+m*.55});},w=1.4+m*2.2,c=p.ch,b=p.pel;
    [-1,1].forEach(function(k){var S=k<0?p.sL:p.sR,L=k<0?p.la:p.ra;
      W('M'+P2(c[0]+k*7,c[1]-13)+' Q'+P2(c[0]+k*18,c[1]-6)+' '+P2(S[0]-k*2,S[1]-6),'#f2a04a',w);
      W('M'+P2(c[0]+k*3,c[1]+8)+' L'+P2(c[0]+k*3,c[1]+34)+' Q'+P2(c[0]+k*24,c[1]+42)+' '+P2(S[0]-k*5,S[1]+20),'#c9a6ff',w);
      W('M'+P2(S[0]-k*4,S[1]+3)+' Q'+P2(S[0]+k*1,S[1]+22)+' '+P2(S[0]+k*13,S[1]+25)+' Q'+P2(S[0]+k*13,S[1]+8)+' '+P2(S[0]+k*4,S[1]-5),'#ff9db0',w);
      var e=L[1],f=md(L[1],L[2],pal?.45:.35);el('ellipse',{cx:f[0]+k*(pal?4:1),cy:f[1],rx:(pal?6.5:3.5)*(0.6+m*.5),ry:15,fill:'#7fe0d2',opacity:.35+m*.45,transform:'rotate('+(-k*14)+' '+f[0]+' '+f[1]+')'},g);});
    W('M'+P2(c[0],c[1]+40)+' L'+P2(b[0],b[1]-6),'#8fc3ff',w*.8);for(var z=0;z<Math.round(1+m*2);z++){var y=c[1]+50+z*14;W('M'+P2(c[0]-12,y)+' Q'+P2(c[0],y+4)+' '+P2(c[0]+12,y),'#8fc3ff',w*.7);}}
  var r=[['승모근(주황)','목에서 어깨로 비스듬히'],['대흉근(보라)','가슴을 십자로 나눈 위쪽'],['복직근(파랑)','가슴 아래에서 골반까지'],['삼각근(분홍)','위팔 길이의 위쪽 40~50%'],['아래팔(청록)',pal?'손바닥이 앞: 바깥으로 볼록':'손바닥이 몸쪽: 좁아 보임']];r.forEach(function(q,i){ktxt(s,310,70+i*44,q[0],{size:14,fill:C.ink,weight:'bold'});ktxt(s,310,88+i*44,q[1],{size:12.5});});
  return m<0.05?'근육이 없는 매끈한 몸입니다. 여기서 자세와 각도를 먼저 정합니다.':'근육 선명도 '+f2(m*100,0)+'%. '+(m<0.45?'만화풍 도복 차림에는 이 정도면 충분합니다.':m<0.8?'격투 장면의 힘이 보입니다.':'선이 많아 단순한 화풍과는 어울리지 않을 수 있습니다.')+' 관절 자리는 상자 때와 같습니다.';});};

function ovp(s,o){/* 정면 정권: 주먹이 보는 사람 쪽 */return fighter(s,{x:o.x,H:o.H||36,gy:o.gy||GY+70,who:o.who||'moa',lean:4,sh:-6,hp:6,la:[-40,-150],ra:[10,4],back:['ra'],hide:['ra'],ll:[-16,-8],rl:[20,6],face:'shout',hf:-20,op:1});}
function armOut(s,a,e,f,w,who,sil){var c=WHO[who||'moa'];taper(s,a,e,w[0],w[1],XC.body,sil);taper(s,e,f,w[1],w[2],XC.body,sil);el('circle',{cx:a[0],cy:a[1],r:w[0]/2-1,fill:XC.body},s);el('circle',{cx:e[0],cy:e[1],r:w[1]/2-1,fill:XC.body},s);fist(s,f,w[3],XC.lite,XC.dark);}
P.p4_1=function(h){panelOf(h,PW,PH,function(s,v){var r=v.reach,D=100;var ke=D/(D-r/2),kf=D/(D-r);var a=ovp(s,{x:140}).sR;var B=v.block;
  if(B)armOut(s,a,[200+r*0.35,a[1]+10+r*0.1],[228+r*0.6,a[1]+24+r*0.35],[17,15*ke,16*Math.min(ke*1.1,kf),12*kf]);else armOut(s,a,[198+r*0.35,a[1]+12],[228+r*0.6,a[1]+24],[17,17,17,13]);
  bar(s,390,70,100,'팔꿈치의 배율',B?ke:1,1,4,null,f2(B?ke:1,2)+'배');bar(s,390,120,100,'주먹의 배율',B?kf:1,1,4,[1.8,3.2],f2(B?kf:1,2)+'배');okRow(s,390,170,'세 덩어리로 나눔',B);okRow(s,390,196,'주먹이 다가옴(1.8배 이상)',B&&kf>=1.8);
  return B?'카메라까지 100cm, 주먹을 '+f2(r,0)+'cm 내밀면 주먹은 100 ÷ '+f2(D-r,0)+' = <b>'+f2(kf,2)+'배</b>, 팔꿈치는 100 ÷ '+f2(D-r/2,0)+' = '+f2(ke,2)+'배입니다. 위팔·아래팔·주먹의 배율이 따로 커집니다.':'팔을 막대 하나로 보면 굵기가 같아서 옆으로 뻗은 팔처럼 보입니다. "덩어리로 나누기"를 켜 보세요.';});};
P.p4_2=function(h){panelOf(h,PW,PH,function(s,v){var a0=ovp(s,{x:150}).sR;var k=v.k,f=[268,a0[1]+30],R=15*k;armOut(s,a0,[222,a0[1]+14],f,[18,18+k*3,17+k*6,R]);
  if(v.line&&k>1){[-0.45,0,0.45].forEach(function(q){ln(s,f[0]+q*R,f[1]-R*0.62,f[0]+q*R,f[1]-R*0.05,{w:1.4*k,stroke:BC.line});});el('circle',{cx:f[0],cy:f[1],r:R,fill:'none',stroke:BC.line,'stroke-width':1.8*k},s);}
  var g=clamp(R*0.2,2,20);el('rect',{x:f[0]-R-g,y:f[1]-R-g,width:2*(R+g),height:2*(R+g),fill:'none',stroke:C.orange,'stroke-width':1.8,'stroke-dasharray':'6 4'},s);
  bar(s,390,80,100,'주먹 확대',k,1,4,[1.8,2.8],f2(k,1)+'배');bar(s,390,130,100,'선 굵기',v.line?k:1,1,4,null,f2(v.line?1.8*k:1.8,1)+'px');var t=k<1.4?'소심하다':k<1.8?'조금 아쉽다':k<=2.8?'박력 있다':'주먹만 보인다';ktxt(s,390,180,t,{size:17,fill:k>=1.8&&k<=2.8?C.green:C.orange,weight:'bold'});okRow(s,390,214,'선 굵기가 다른 곳과 같음',!v.line||k<1.3);
  return '확대 '+f2(k,1)+'배 — <b>'+t+'</b>. '+(v.line&&k>=1.3?'그림째 확대하면 선도 '+f2(k,1)+'배로 굵어져 붙인 티가 납니다. 밑그림 단계에서 키우고 선은 새로 긋습니다.':'밑그림에서 크기만 키우고 선은 새로 그은 상태입니다.');});};
P.p4_3=function(h){panelOf(h,PW,PH,function(s,v){var n=v.n,f=v.f;var o={x:290,H:42,gy:GY+80,who:'moa',lean:-6,sh:10,hp:-4,ll:[-20,-10],rl:[24,8],la:[-100,-104],ra:[84,90],hf:50,hl:2.4,face:'shout',look:-1,ls:{la:[1,1,0.6],ra:[0.8,0.75,0.6]},wide:{la:[1,1+(n-1)*0.35,1+(n-1)*0.7,n],ra:[1,(1+f)/2,f,f]},open:{la:180,ra:180}};var p=fighter(s,o);
  ln(s,p.la[2][0]-10,p.la[2][1]-14*n,p.ra[2][0]+14,p.ra[2][1]-10*f,{stroke:BC.guide,w:7,op:0.28});ln(s,p.la[2][0]-10,p.la[2][1]+16*n,p.ra[2][0]+14,p.ra[2][1]+10*f,{stroke:BC.guide,w:7,op:0.28});
  var r=n/f;lab(s,90,30,'앞손 '+f2(n,1)+'배',{fill:C.orange});lab(s,480,30,'뒷손 '+f2(f,1)+'배',{fill:C.blue});lab(s,480,320,'앞 ÷ 뒤 = '+f2(r,1)+'배',{size:16});
  return '앞손 '+f2(n,1)+' ÷ 뒷손 '+f2(f,1)+' = <b>'+f2(r,2)+'배</b> 차이. '+(r<1.6?'납작하게 보입니다.':r<2.4?'깊이가 조금 느껴집니다.':r<=4.5?'앞뒤로 깊은 공간이 생겼습니다. 앞손을 덜 키워도 뒷손을 줄이면 같은 효과가 납니다.':'너무 벌어져 한 사람의 손으로 보이지 않습니다.');});};

P.p5_1=function(h){var arms={body:[[-6,30],[8,-30]],hip:[[-44,42],[40,-44]],up:[[-150,-165],[42,-44]],wide:[[-92,-100],[150,165]]};panelOf(h,PW,PH,function(s,v){floor(s,GY);var a=arms[v.arm],sp=v.leg;var o={x:112,H:33,gy:GY,who:'teacher',sh:-4,hp:5,la:a[0],ra:a[1],ll:[-sp,-sp*0.6],rl:[sp,sp*0.6]};fighter(s,o);var q={};for(var k in o)q[k]=o[k];q.x=296;q.sil=true;var p=fighter(s,q);var A=areaOf(p);el('rect',{x:A.box[0],y:A.box[1],width:A.box[2]-A.box[0],height:A.box[3]-A.box[1],fill:'none',stroke:C.orange,'stroke-width':1.8,'stroke-dasharray':'6 4'},s);
  var out=[p.la[3],p.ra[3],p.la[1],p.ra[1]].filter(function(z){return z[0]<p.sL[0]-12||z[0]>p.sR[0]+12||z[1]<p.hd[1];}).length;ktxt(s,425,80,'빈 곳의 비율',{size:12.5});ktxt(s,425,108,f2(A.empty*100,0)+'%',{size:24,fill:A.empty>=0.5?C.green:C.orange,weight:'bold'});ktxt(s,425,146,'몸 밖의 손·팔꿈치',{size:12.5});ktxt(s,425,172,out+'개',{size:20,fill:C.ink,weight:'bold'});
  var ok=A.empty>=0.5&&out>=1;ktxt(s,425,214,ok?'검게 칠해도':'검게 칠하면',{size:13.5,fill:ok?C.green:C.red,weight:'bold'});ktxt(s,425,234,ok?'동작이 읽힌다':'덩어리로 뭉친다',{size:13.5,fill:ok?C.green:C.red,weight:'bold'});
  return '주황 상자 안에서 몸이 차지하지 않은 곳이 <b>'+f2(A.empty*100,0)+'%</b>입니다(그림에서 직접 잰 값). '+(ok?'팔과 몸 사이, 다리 사이의 빈 곳이 동작을 알려 줍니다.':'손이 몸 앞에 있으면 검게 칠했을 때 사라집니다. 몸 밖으로 꺼내 보세요.');});};
P.p5_2=function(h){var Q={tri:['삼각형','버티는 힘, 안정',{la:[-34,50],ra:[34,-50],ll:[-34,-28],rl:[34,28]}],inv:['역삼각형','뛰어오르는 힘, 움직임',{la:[-140,-150],ra:[140,150],ll:[-4,8],rl:[8,-30]}],cir:['원','회전, 부드러움',{la:[-120,140],ra:[60,-10],ll:[-30,20],rl:[36,-46],curve:-0.3,lean:8}],y:['Y자','환호, 승리',{la:[-150,-155],ra:[150,155],ll:[-2,-1],rl:[2,1]}]};panelOf(h,PW,PH,function(s,v){floor(s,GY);var q=Q[v.q],o={x:180,H:37,gy:GY,who:'teacher'};for(var k in q[2])o[k]=q[2][k];if(v.sil)o.sil=true;var p=fighter(s,o);var x=180;
  var tp=p.hd[1]-30;var st={fill:'none',stroke:BC.guide,'stroke-width':8,opacity:0.4,'stroke-linejoin':'round'};
  if(v.q==='tri')st.d='M'+P2(x,tp-14)+' L'+P2(x+120,GY)+' L'+P2(x-120,GY)+'Z';if(v.q==='inv')st.d='M'+P2(x-104,tp-20)+' L'+P2(x+104,tp-20)+' L'+P2(x,GY)+'Z';if(v.q==='y')st.d='M'+P2(x-88,p.la[3][1]-10)+' L'+P2(x,p.ch[1]+20)+' L'+P2(x+88,p.ra[3][1]-10)+' M'+P2(x,p.ch[1]+20)+' L'+P2(x,GY);
  if(v.q==='cir')el('ellipse',{cx:x+6,cy:(tp+GY)/2,rx:112,ry:(GY-tp)/2+8,fill:'none',stroke:BC.guide,'stroke-width':8,opacity:0.4},s);else el('path',st,s);
  ktxt(s,350,110,q[0],{size:24,fill:C.navy,weight:'bold'});ktxt(s,350,142,q[1],{size:14.5});
  return '<b>'+q[0]+'</b>으로 묶으면 '+q[1]+'이 느껴집니다. 팔다리 끝을 도형의 꼭짓점이나 둘레에 놓으면 검은 덩어리가 한 모양으로 정리됩니다.';});};
P.p5_3=function(h){var Q={guard:pz('guard'),kick:pz('kick'),win:pz('win')};panelOf(h,PW,PH,function(s,v){var st=v.st;floor(s,GY);var o={x:v.q==='kick'?220:200,H:39,gy:GY,who:'teacher'};var z=Q[v.q];for(var k in z)o[k]=z[k];
  if(v.out)el('rect',{x:30,y:10,width:360,height:306,fill:'#8fb0dd'},s);
  var q={};for(k in o)q[k]=o[k];if(st===1){q.sil=true;q.silc=v.out?'#ffffff':BC.sil;fighter(s,q);}
  if(st===2){q.sil=true;q.silc=v.out?'#ffffff':'#c3cad4';var p=fighter(s,q);[['la'],['ra'],['ll'],['rl']].forEach(function(n){pth(s,'M'+p[n[0]].map(function(u){return P2(u[0],u[1]);}).join(' L'),{stroke:C.red,w:3});});pth(s,'M'+P2(p.hd[0],p.hd[1])+' L'+P2(p.ch[0],p.ch[1])+' L'+P2(p.pel[0],p.pel[1]),{stroke:C.red,w:3});lineThru(s,p.sL,p.sR,2,C.red,3);lineThru(s,p.hL,p.hR,2,C.red,3);}
  if(st===3)fighter(s,o);var N=['','① 덩어리부터 칠한다','② 안에 뼈대를 찾는다','③ 얼굴과 옷을 입힌다'];ktxt(s,405,90,N[st],{size:13.5,fill:C.navy,weight:'bold'});wtxt(s,405,120,v.out?'몸이 아니라 바깥의 파란 빈 곳을 본다':'검은 덩어리의 바깥선을 본다',11,20,{size:13});
  return '순서 '+N[st]+'. '+(st===1?'얼굴도 옷도 없으니 모양에만 집중할 수 있습니다.':st===2?'덩어리 안에서 어깨선·골반선·팔다리를 찾습니다. 조금 벗어나도 됩니다.':'처음의 덩어리가 좋았기 때문에 마무리도 읽힙니다.')+(v.out?' 바깥의 빈 곳을 그리면 "팔은 이렇게 생겼지"라는 선입견 없이 모양을 옮길 수 있습니다.':'');});};

/* 두 발은 땅에 붙이고 골반만 기운 쪽으로 옮긴다. 짧아진 쪽 무릎은 저절로 굽는다 */
function planted(x0,H,w,lean,o){var A=1.72*H,B=1.68*H,L=(A+B)*0.995,half=L*Math.sin(rad(w));var sf=clamp(L*Math.sin(rad(lean)),-(L*0.93-half),L*0.93-half);var h=Math.sqrt(L*L-Math.pow(half+Math.abs(sf),2));
  function leg(d,out){var r=Math.min(Math.sqrt(d*d+h*h),L),g=Math.atan2(d,h)*180/Math.PI,k=Math.acos(clamp((A*A+r*r-B*B)/(2*A*r),-1,1))*180/Math.PI,m=Math.acos(clamp((B*B+r*r-A*A)/(2*B*r),-1,1))*180/Math.PI;return [g+out*k,g-out*m];}
  o.x=x0+sf;o.H=H;o.lean=lean;o.ll=leg(-half-sf,-1);o.rl=leg(half-sf,1);return o;}
P.p6_1=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var w=v.w,ln_=v.lean;var p=fighter(s,planted(170,38,w,ln_,{gy:GY,who:'haru',la:[-24,-20],ra:[24,20],face:'calm'}));var b=baseOf(p,GY),c=p.com[0];var m=Math.min(c-b[0],b[1]-c),ok=m>0;
  el('rect',{x:b[0],y:GY-2,width:b[1]-b[0],height:10,fill:ok?'#9ad7ae':'#f2aaa7'},s);comMark(s,p,GY,ok);var mc=m/38*23;
  ktxt(s,370,80,'발이 디딘 너비',{size:12.5});ktxt(s,370,104,f2((b[1]-b[0])/38*23,0)+' cm',{size:18,fill:C.ink,weight:'bold'});ktxt(s,370,144,'가장자리까지 여유',{size:12.5});ktxt(s,370,168,num(mc,1)+' cm',{size:18,fill:ok?C.green:C.red,weight:'bold'});ktxt(s,370,214,!ok?'넘어진다':mc<6?'아슬아슬하다':'버틴다',{size:19,fill:!ok?C.red:mc<6?C.orange:C.green,weight:'bold'});
  return '초록·빨강 점선은 무게중심에서 곧게 내린 선입니다. '+(!ok?'선이 두 발 밖으로 나갔습니다. <b>넘어지는 중</b>으로 보입니다.':mc<6?'가장자리와 '+f2(mc,1)+'cm밖에 남지 않아 <b>긴장감</b>이 생깁니다.':'여유가 '+f2(mc,1)+'cm 있어 <b>안정</b>적입니다. 발을 벌릴수록 여유가 늘어납니다.');});};
P.p6_2=function(h){panelOf(h,PW,PH,function(s,v){var kg=v.kg,sl=v.sl,l=v.lean;var need=Math.atan2(kg*25,60*100)*180/Math.PI;var g=el('g',{},s);var t=Math.tan(rad(sl));poly(s,[[20,GY-20+180*t],[400,GY-20-200*t],[400,PH],[20,PH]],'#e3e9f0');
  function gyAt(x){return GY-20+(200-x)*t;}var o={x:200,y:200,H:36,who:'haru',lean:-l,la:[-30,-140],ra:[20,-60],ll:[-13,-10],rl:[16,10],hf:20,face:'calm'};var p=fpts(o);var lowL=p.ll[2][1]+7-gyAt(p.ll[2][0]),lowR=p.rl[2][1]+7-gyAt(p.rl[2][0]);
  /* 비탈: 두 발의 높이가 땅에 맞게 다리 각을 조정한다 */o.y-=(lowL+lowR)/2;for(var i=0;i<12;i++){p=fpts(o);var a=p.ll[2][1]+7-gyAt(p.ll[2][0]),b=p.rl[2][1]+7-gyAt(p.rl[2][0]);o.y-=(Math.max(a,b)>0?Math.max(a,b):Math.max(a,b))*0.9;if(b>a+1){o.rl=[o.rl[0]+3,o.rl[1]-2];}else if(a>b+1){o.ll=[o.ll[0]-3,o.ll[1]+2];}}
  var bs=24+kg*0.9;p=fpts(o);var bc=[md(p.ch,p.pel,0.35)[0]+20+bs*0.55,md(p.ch,p.pel,0.35)[1]];if(kg)el('rect',{x:bc[0]-bs*0.55,y:bc[1]-bs*0.75,width:bs*1.1,height:bs*1.5,rx:8,fill:'#d9b98a',stroke:BC.line,'stroke-width':2,transform:'rotate('+(-l)+' '+bc[0]+' '+bc[1]+')'},s);p=fighter(s,o);
  var M=60,cx=(p.com[0]*M+bc[0]*kg)/(M+kg),cy=(p.com[1]*M+bc[1]*kg)/(M+kg);var b0=p.ll[2][0]-20,b1=p.rl[2][0]+20;var ok=cx>b0+4&&cx<b1-4,mid=Math.abs(cx-(b0+b1)/2);var yg=gyAt(cx);ln(s,cx,cy,cx,yg,{stroke:ok?C.green:C.red,w:2.6,dash:'6 4'});el('circle',{cx:cx,cy:cy,r:6,fill:'#fff',stroke:ok?C.green:C.red,'stroke-width':3},s);
  var mv=kg*25/60;ktxt(s,425,70,'짐 '+f2(kg,0)+'kg',{size:14,fill:C.ink,weight:'bold'});ktxt(s,425,96,'몸을 앞으로',{size:12.5});ktxt(s,425,120,f2(mv,1)+' cm',{size:19,fill:C.orange,weight:'bold'});ktxt(s,425,146,'옮겨야 균형',{size:12.5});okRow(s,425,190,'중심선이 발 사이',ok);okRow(s,425,216,'한가운데 가까움',mid<14);
  return '60kg인 사람이 등 뒤 25cm에 '+f2(kg,0)+'kg을 지면, '+f2(kg,0)+' × 25 ÷ 60 = <b>'+f2(mv,1)+'cm</b>만큼 몸을 앞으로 옮겨야 균형이 맞습니다. '+(ok?'':'지금은 중심선이 발 밖입니다. 몸을 숙여 보세요. ')+(sl?'비탈에서도 중심선은 땅과 직각이 아니라 <b>곧게 아래로</b> 떨어집니다.':'');});};
P.p6_3=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var k=v.k;var o={x:210,H:37,gy:GY,air:k>0.75?8:0,who:'haru',lean:-26*k,la:[-30-20*k,-60-60*k],ra:[20+36*k,-10-30*k],ll:[-8-44*k,-8+22*k],rl:[8+26*k,8+(v.next?58:16)*k],hf:46*k,face:k>0.5?'shout':'calm',fd:{ll:-1,rl:-1}};var p=fighter(s,o);var sup=k>0.4?[p.ll[2][0]-20,p.ll[2][0]+14]:[Math.min(p.ll[2][0],p.rl[2][0])-22,Math.max(p.ll[2][0],p.rl[2][0])+14];var c=p.com[0],inb=c>sup[0]&&c<sup[1];
  comMark(s,p,GY,inb);if(v.next&&k>0.3){var nx=p.pel[0]-120*k;el('ellipse',{cx:nx,cy:GY,rx:24,ry:6,fill:'none',stroke:C.blue,'stroke-width':2.4,'stroke-dasharray':'5 4'},s);pth(s,'M'+P2(p.rl[2][0],p.rl[2][1])+' Q'+P2(p.pel[0]-10,GY-70)+' '+P2(nx+16,GY-10),{stroke:C.blue,w:2.4,dash:'6 5'});lab(s,nx,GY-16,'다음 발',{fill:C.blue,size:12});}
  ktxt(s,385,90,k<0.25?'서 있음':k<0.6?'앞으로 나가는 중':'달려드는 중',{size:17,fill:C.navy,weight:'bold'});okRow(s,385,130,'중심선이 디딘 발 안',inb);okRow(s,385,156,'뒷발이 다음 동작을 예고',v.next&&k>0.3);
  var msg=inb?'멈춰 있어도 버티는 자세입니다.':v.next?'중심선이 발 밖이지만 <b>다음 발이 놓일 자리</b>가 보여 달리는 것으로 읽힙니다.':'중심선이 발 밖인데 뒷발에 힘이 없어 <b>넘어지는 것</b>처럼 보입니다.';return msg+' 움직이는 자세에서는 "발 안에 있나"보다 "다음 발이 보이나"를 봅니다.';});};

/* ===================== 실험 7~12장 ===================== */
P.p7_1=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var u=v.u,wd=v.wd,f=wd+u;/* 몸은 왼쪽(−)으로 u m/s, 바람은 오른쪽(+)이 양수 → 머리카락이 느끼는 바람 = 바람 + 몸 속도 */var hf=Math.atan2(f,3.5)*180/Math.PI;if(v.bad)hf=-hf;
  var k=u/8;var p=fighter(s,{x:230,H:38,gy:GY,who:'sia',lean:-22*k,la:[-20-40*k,-40-80*k],ra:[16+40*k,-6-40*k],ll:[-6-40*k,-6+14*k],rl:[8+24*k,8+40*k],hf:hf,hl:2.3,look:-1,fd:{ll:-1,rl:-1},face:'calm'});
  if(u)arrow(s,120,60,120-u*9,60,{stroke:C.orange,w:4,head:13});lab(s,96,44,'몸 '+f2(u,0)+' m/s',{fill:C.orange,size:12.5});if(wd)arrow(s,wd>0?20:150,96,(wd>0?20:150)+wd*9,96,{stroke:C.blue,w:4,head:13});lab(s,96,122,'바람 '+num(wd,0)+' m/s',{fill:C.blue,size:12.5});
  ktxt(s,385,90,'머리카락이 느끼는 바람',{size:12.5});ktxt(s,385,118,num(f,0)+' m/s',{size:22,fill:C.teal,weight:'bold'});ktxt(s,385,142,Math.abs(f)<0.5?'아래로 늘어짐':f>0?'오른쪽(뒤)으로 흐름':'왼쪽(앞)으로 날림',{size:14,fill:C.ink,weight:'bold'});okRow(s,385,182,'움직임을 돕는 방향',!v.bad&&f>0);
  return v.bad?'<b>반대로 그렸습니다.</b> 앞으로 달리는데 머리카락도 앞으로 가면 등 뒤에서 강풍이 부는 그림이 됩니다.':'몸이 왼쪽으로 '+f2(u,0)+'m/s, 바람이 '+num(wd,0)+'m/s면 머리카락은 <b>'+num(f,0)+'m/s</b>의 바람을 느낍니다. '+(f<-0.5?'등 뒤 바람이 달리기보다 세서 앞으로 날립니다. 이런 특별한 상황이면 맞는 그림입니다.':Math.abs(f)<0.5?'서로 비겨 머리카락이 아래로 늘어집니다.':'몸이 가는 쪽의 반대로 흐릅니다.');});};
P.p7_2=function(h){panelOf(h,PW,PH,function(s,v){var a=v.a,th=v.th;var q0=fighter(s,{x:150,y:236,H:50,who:'sia',la:[-24,-8],ra:[20,10],back:['ra'],hide:['ra'],ll:[-8,-4],rl:[8,4],look:1});var sx=q0.sR[0],sy=q0.sR[1]+4,Z=.8;var g=el('g',{transform:'translate('+sx+' '+sy+') rotate('+(90-a)+') scale('+Z+') translate('+(-sx)+' '+(-sy)+')'},s);function sleeveArm(){el('path',{d:sleeve([[sx+6,sy],[sx+70,sy],[sx+128,sy],[sx+190,sy],[sx+226,sy]],[17,16,13,13,9]),fill:XC.body,stroke:XC.dark,'stroke-width':2.4},g);fist(g,[sx+236,sy],16,XC.body,XC.dark,0);}/* 팔이 오른쪽(+x)으로 뻗은 좌표 */
  var d=v.dir*(1-th*0.45);var L=150,w0=30,w1=58;if(v.box){sleeveArm();var bx=el('g',{'fill-opacity':.45},g);poly(bx,[[sx,sy-w0],[sx+L,sy-w1/2-8],[sx+L,sy+w1],[sx,sy+w0]],'#cfe0ff');poly(bx,[[sx+L,sy-w1/2-8],[sx+L+22,sy-w1/2-20],[sx+L+22,sy+w1-12],[sx+L,sy+w1]],'#9fb6e6');}
  else{var off=d*46;var hemT=[sx+L-4,sy-w1/2+6-Math.max(0,-off)],hemB=[sx+L-6,sy+w1*0.62+Math.max(0,off)];el('ellipse',{cx:sx+L-2,cy:(hemT[1]+hemB[1])/2,rx:15+th*6,ry:(hemB[1]-hemT[1])/2,fill:'#8b8f9d',stroke:BC.line,'stroke-width':1.8},g);sleeveArm();
    pth(g,'M'+P2(sx,sy-w0)+' Q'+P2(sx+L*0.5,sy-w0-2)+' '+P2(hemT[0],hemT[1])+' Q'+P2(hemT[0]-13-th*5,(hemT[1]+hemB[1])/2)+' '+P2(hemB[0],hemB[1])+' Q'+P2(sx+L*0.5,sy+w0+6+Math.max(0,off)*0.4)+' '+P2(sx,sy+w0)+'Z',{fill:WHO.sia.top,w:2});
    var nf=Math.round(5-th*3);for(var i=0;i<nf;i++){var y=sy+(d>=0?-w0+8:w0-8)+(d>=0?1:-1)*i*7;pth(g,'M'+P2(sx+14,y)+' Q'+P2(sx+L*0.5,y+off*0.2)+' '+P2(sx+L*0.72,y+off*0.5),{stroke:'#c7cad4',w:1.6+th});}}
  lab(s,sx+10,40,'어깨',{size:12.5});ln(s,sx+8,46,sx+2,sy-22,{stroke:'#9aa5b1',w:1.4});
  return v.box?'X2의 팔에 네모난 통을 씌웠습니다. 이 통이 소매의 첫 모양입니다. 이제 통을 끄고 천을 살펴보세요.':(v.dir===0?'팔이 멈춰 소매가 고르게 늘어집니다.':'팔이 가는 쪽 천은 팔에 붙고, <b>반대쪽 천이 뒤에 남아</b> 부풉니다.')+(th<0.4?' 얇은 천이라 주름이 많고 뒤가 길게 처집니다.':' 두꺼운 천이라 주름이 굵고 적으며 상자 모양이 남습니다.');});};
P.p7_3=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var hf=v.hf,b=v.belt;var tri=[[44,46],[330,46],[250,GY]];poly(s,tri,'none',BC.guide,8,0.35);
  if(b){pth(s,'M262 190 C200 '+(190-b)+' 140 '+(180-b*1.2)+' '+(232-b*1.6)+' '+(170-b*0.9),{stroke:BC.line,w:15});pth(s,'M262 190 C200 '+(190-b)+' 140 '+(180-b*1.2)+' '+(232-b*1.6)+' '+(170-b*0.9),{stroke:'#c9ced8',w:11});}
  var p=fighter(s,{x:262,H:38,gy:GY,who:'sia',sh:-4,hp:5,la:[-30,70],ra:[36,-70],ll:[-4,-3],rl:[8,4],hf:-hf,hl:v.len});
  /* 채움 비율: 삼각형 안 점이 머리카락·띠·몸에 덮인 정도(모형) */var fill=clamp(0.34+(hf/90)*(v.len/3.4)*0.36+(b/100)*0.22,0,1);bar(s,390,90,100,'역삼각형이 채워진 정도',fill,0,1,[0.7,0.95],f2(fill*100,0)+'%');ktxt(s,390,140,fill<0.5?'서 있는 사람':fill<0.7?'조금 부족하다':'역삼각형 완성',{size:16,fill:fill>=0.7?C.green:C.orange,weight:'bold'});okRow(s,390,176,'포즈는 그대로',true);
  return '팔짱 낀 자세만으로는 역삼각형이 되지 않습니다. 머리카락 '+f2(hf,0)+'°, 띠 '+f2(b,0)+'을 바람에 날려 빈 귀퉁이를 채우면 '+f2(fill*100,0)+'%입니다(예시 모형). '+(fill>=0.7?'몸을 움직이지 않고도 <b>움직이는 도형</b>이 됐습니다.':'');});};

var EMO={joy:['기쁨',1,1,0.4,0.7],anger:['분노',1,0.7,1,1],sad:['슬픔',-1,-1,0.2,-0.6],fun:['즐거움',-0.2,-0.1,0,0.2]};
P.p8_1=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY+30);var S=v.s,A=v.a,f=v.f,hr=v.hr;var best=null,bd=9,all=[];for(var k in EMO){var e=EMO[k],d=Math.sqrt(Math.pow(S-e[1],2)+Math.pow(A-e[2],2)+Math.pow(f-e[3],2)+Math.pow(hr-e[4],2)*0.6);all.push([e[0],Math.exp(-d*d/1.1)]);if(d<bd){bd=d;best=k;}}
  var up=60+A*90;var o={x:170,H:46,gy:GY+70,who:'moa',la:A<-0.3?[-6-4*S,-4]:[-40-A*60,-90-A*80],ra:A<-0.3?[6+4*S,4]:[40+A*60,90+A*80],ll:[-10,-6],rl:[10,6],head:S<-0.5?14:0,face:v.show?best:'none',hf:hr>0.3?0:0,hl:hr>0?1.5:2.2,open:f<0.5?{la:A>0?180:0,ra:A>0?180:0}:null};var p0=fpts(o);o.y=(o.y||200);
  var g=el('g',{},s);if(hr>0.2){for(var i=0;i<11;i++){var a=180+(i-5)*22*(1.1);var q=pol([170,p0.hd[1]+6],46*(0.8+hr*0.75),a);poly(g,[pol([170,p0.hd[1]+4],20,a-24),q,pol([170,p0.hd[1]+4],20,a+24)],WHO.moa.hair,BC.line,1.4);}}
  /* 어깨 올림: 목을 짧게 */var pp=(function(){var r={};for(var k in o)r[k]=o[k];return r;})();fighter(s,pp);lineThru(s,[p0.sL[0],p0.sL[1]-S*12],[p0.sR[0],p0.sR[1]-S*12],14,C.blue,5);
  if(hr<-0.2)[-14,-5,4,13].forEach(function(x){ln(s,170+x*1.4,8,170+x*1.4,24,{stroke:C.blue,w:2});});
  all.forEach(function(q,i){bar(s,370,60+i*46,120,q[0],q[1],0,1,null,f2(q[1]*100,0));});ktxt(s,370,262,'→ '+EMO[best][0],{size:20,fill:C.navy,weight:'bold'});
  return '얼굴을 가려도 어깨·손·머리카락이 가장 가까운 감정은 <b>'+EMO[best][0]+'</b>입니다. '+{joy:'어깨와 손이 올라가고 머리가 퍼집니다.',anger:'어깨가 솟고 주먹을 쥐고 머리카락이 곤두섭니다.',sad:'어깨와 손이 처지고 머리카락이 늘어집니다.',fun:'힘을 뺀 편안한 자세입니다.'}[best]+' (막대는 예시 점수)';});};
P.p8_2=function(h){var Z={joy:{la:[-160,-170],ra:[160,172],ll:[-40,-90],rl:[34,-70],sh:6,hp:-6,air:20},anger:{lean:10,la:[-50,-30],ra:[80,150],ll:[-30,-20],rl:[30,14]},sad:{lean:8,head:26,la:[-14,160],ra:[14,-160],ll:[-2,0],rl:[2,0]},fun:{sh:-4,hp:5,la:[-54,-70],ra:[56,72],ll:[-6,-4],rl:[10,2]}};panelOf(h,PW,PH,function(s,v){var x0=30,y0=20,W=260,H=300;frame(s,x0,y0,W,H,{fill:v.e==='sad'?'#e8edf6':v.e==='anger'?'#fdeee8':'#fffaf0'});var g=clipTo(s,x0,y0,W,H);var sz=v.z;var Hh=H*sz/6.6;var o={x:x0+W*(v.e==='sad'?0.3:0.5),H:Hh,gy:sz>1?y0+H*(0.6+sz*0.45):y0+H-14,who:v.e==='anger'?'doctor':'moa',face:v.e};for(var k in Z[v.e])o[k]=Z[v.e][k];if(v.e==='sad')poly(g,[[o.x+6,o.gy],[o.x+200*sz+60,o.gy-110],[o.x+230*sz+60,o.gy-100],[o.x+18,o.gy+2]],'#9fb0cc','none',0,0.8);fighter(g,o);frame(s,x0,y0,W,H,{fill:'none',w:2.4});
  var em=clamp(1-Math.pow(Math.min(sz,1.1),1)*0.62,0.05,0.95);var R={joy:[0.95,1.5],anger:[1.05,1.6],sad:[0.3,0.62],fun:[0.7,1]}[v.e];var ok=sz>=R[0]&&sz<=R[1];bar(s,330,80,130,'인물 크기 ÷ 화면',sz,0.3,1.6,R,f2(sz,2));bar(s,330,130,130,'화면의 여백(어림)',em,0,1,null,f2(em*100,0)+'%');ktxt(s,330,180,ok?EMO[v.e][0]+'에 어울린다':sz>R[1]?'너무 가깝다':'너무 멀다',{size:17,fill:ok?C.green:C.orange,weight:'bold'});
  return {joy:'기쁨은 화면을 꽉 채웁니다. 손끝이 잘려도 힘이 넘칩니다.',anger:'분노도 여백을 줄입니다. 가까울수록 압박이 커집니다.',sad:'슬픔은 <b>빈자리</b>를 남깁니다. 작은 인물과 긴 그림자가 외로움을 보여 줍니다.',fun:'즐거움은 온몸이 편히 들어오는 크기가 좋습니다.'}[v.e]+(ok?'':' 크기를 초록 구간으로 옮겨 보세요.');});};
P.p8_3=function(h){var Z={joy:{la:[-30,150],ra:[30,-150],sh:-4,hp:5},anger:{la:[-60,40],ra:[50,165],lean:4,ll:[-26,-20],rl:[26,20]},sad:{la:[-4,-2],ra:[4,2],head:14,lean:6},fun:{la:[-54,-70],ra:[40,-44],sh:-5,hp:6}};var MX={joyanger:'웃으며 위협하는 광기',angerjoy:'화난 척하는 귀여움',sadjoy:'울면서 기뻐하는 감격',joysad:'괜찮은 척하는 웃음',angersad:'분을 삭이는 패배',sadanger:'울분',funanger:'여유로운 도발',angerfun:'삐친 투덜거림',sadfun:'쓸쓸한 여유',funsad:'지친 뒤의 안도',joyfun:'밝은 기쁨',funjoy:'잔잔한 기쁨'};panelOf(h,PW,PH,function(s,v){floor(s,GY);var o={x:180,H:40,gy:GY,who:'moa',face:v.f,ll:[-8,-5],rl:[10,5]};for(var k in Z[v.p])o[k]=Z[v.p][k];fighter(s,o);var same=v.f===v.p;ktxt(s,340,80,'얼굴: '+EMO[v.f][0],{size:15,fill:C.ink,weight:'bold'});ktxt(s,340,106,'포즈: '+EMO[v.p][0],{size:15,fill:C.ink,weight:'bold'});ktxt(s,340,160,same?'같은 감정':'다른 감정',{size:13});wtxt(s,340,190,same?EMO[v.f][0]+'이 또렷하다':(MX[v.f+v.p]||'섞인 감정'),13,24,{size:17,fill:same?C.green:C.purple,weight:'bold'});
  return same?'얼굴과 몸이 같은 말을 하니 <b>'+EMO[v.f][0]+'</b>이 바로 읽힙니다.':'얼굴은 '+EMO[v.f][0]+', 몸은 '+EMO[v.p][0]+'입니다. <b>'+(MX[v.f+v.p]||'섞인 감정')+'</b>처럼 읽힙니다(예시 해석). 일부러 쓴 것이면 좋은 연출, 모르고 쓴 것이면 어긋난 그림입니다.';});};

function mixPose(a,b,t){var r={};['lean','sh','hp','head','curve','hf'].forEach(function(k){r[k]=lerp(a[k]||0,b[k]||0,t);});['la','ra','ll','rl'].forEach(function(k){var x=a[k]||[0,0],y=b[k]||[0,0];r[k]=[lerp(x[0],y[0],t),lerp(x[1],y[1],t)];});return r;}
P.p9_1=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var t=v.t,pos=(1-Math.cos(Math.PI*t))/2,sp=Math.sin(Math.PI*t);var A=PZ.wind,B={lean:18,sh:-4,hp:6,la:[-60,-150],ra:[90,90],ll:[-40,-32],rl:[36,-4]},A2={lean:-8,sh:8,hp:-5,la:[60,112],ra:[-50,60],ll:[-22,-10],rl:[26,4]};
  if(v.ghost)[0.25,0.6].forEach(function(q){var z=mixPose(A2,B,pos*q);z.x=170+pos*q*24;z.H=37;z.gy=GY;z.who='haru';z.op=0.16;fighter(s,z);});var o=mixPose(A2,B,pos);o.x=170+pos*24;o.H=37;o.gy=GY;o.who='haru';o.hf=-60*sp;o.hl=2;o.face='shout';o.look=1;var p=fighter(s,o);
  /* 속도 곡선 */var gx=380,gy=150,gw=150,gh=80;ln(s,gx,gy,gx+gw,gy,{stroke:'#9aa5b1',w:1.6});var d='M';for(var i=0;i<=30;i++)d+=(i?' L':'')+P2(gx+gw*i/30,gy-gh*Math.sin(Math.PI*i/30));pth(s,d,{stroke:C.orange,w:2.6});el('circle',{cx:gx+gw*t,cy:gy-gh*sp,r:6,fill:C.orange},s);ktxt(s,gx,60,'주먹의 속도',{size:12.5,weight:'bold'});ktxt(s,gx,gy+18,'당김',{size:11.5});ktxt(s,gx+gw,gy+18,'다 뻗음',{size:11.5,anchor:'end'});
  ktxt(s,gx,210,'뻗은 정도 '+f2(pos*100,0)+'%',{size:14.5,fill:C.ink,weight:'bold'});ktxt(s,gx,236,'속도 '+f2(sp*100,0)+'%',{size:14.5,fill:C.orange,weight:'bold'});ktxt(s,gx,270,t<0.2?'직전: 기대감':t<0.8?'도중: 움직임':'정점: 박력',{size:17,fill:C.navy,weight:'bold'});
  return '시간 '+f2(t*100,0)+'%에서 주먹은 '+f2(pos*100,0)+'% 뻗었고 속도는 가장 빠를 때의 '+f2(sp*100,0)+'%입니다. '+(t<0.2?'아직 움직이기 전, 무엇이 올지 기다리게 합니다.':t<0.8?'<b>가장 빠른 순간</b>이라 멈춘 그림에서도 움직임이 느껴집니다.':'다 뻗은 정점은 멋지지만 속도는 0에 가깝습니다. 멈춘 자세로 보이기 쉽습니다.');});};
P.p9_2=function(h){panelOf(h,PW,PH,function(s,v){var x0=20,y0=20,W=390,H=300;frame(s,x0,y0,W,H,{fill:'#e9f1fa'});var g=clipTo(s,x0,y0,W,H);if(v.lines)for(var i=0;i<8;i++)ln(g,x0-20,y0+30+i*38,x0+W+20,y0-20+i*38,{stroke:'#c3d3e6',w:5});else for(i=0;i<6;i++)ln(g,x0+30+i*70,y0,x0+30+i*70,y0+H,{stroke:'#d2dce8',w:5});
  var px=x0+W*v.x;if(v.pole)poly(g,[[px-86,y0],[px-68,y0],[px-68,y0+H],[px-86,y0+H]],'#516079');floor(g,GY-10,470);var o=flip(pz('punch',{}));var r=mixPose({lean:-20,la:[-60,-120],ra:[50,-20],ll:[-46,-10],rl:[34,72]},{lean:-20,la:[-60,-120],ra:[50,-20],ll:[-46,-10],rl:[34,72]},0);r.x=px;r.H=34;r.gy=GY-12;r.who='sia';r.hf=62;r.hl=2.3;r.look=-1;r.face='calm';r.fd={ll:-1,rl:-1};fighter(g,r);frame(s,x0,y0,W,H,{fill:'none',w:2.4});arrow(s,px-20,44,px-90,44,{stroke:C.orange,w:4,head:13});
  var fr=v.x,sc=(fr>=0.55?1:0)+(v.pole?0:1)+(v.lines?1:0);ktxt(s,428,70,'앞쪽 공간',{size:12.5});ktxt(s,428,96,f2(fr*100,0)+'%',{size:20,fill:fr>=0.55?C.green:C.orange,weight:'bold'});okRow(s,424,140,'앞이 넓다',fr>=0.55);okRow(s,424,166,'앞길이 비었다',!v.pole);okRow(s,424,192,'배경도 기울었다',v.lines);ktxt(s,428,236,'도움 '+sc+' / 3',{size:16,fill:C.navy,weight:'bold'});
  return (v.pole?'얼굴 앞의 기둥 때문에 <b>곧 부딪힐 것처럼</b> 보여 달리는 힘이 막힙니다. ':'앞길이 비어 시원하게 달립니다. ')+(v.lines?'배경 선이 기울어 속도를 돕습니다.':'배경의 세로선은 움직임을 멈추게 합니다.')+(fr<0.55?' 앞쪽 공간을 더 넓혀 보세요.':'');});};
P.p9_3=function(h){panelOf(h,PW,PH,function(s,v){floor(s,GY);var k=v.k;var hp_=fighter(s,pz('punch',{x:112,H:35,gy:GY,who:'haru',hf:-50,face:'shout',look:1}));var st={lean:0,la:[-30,-150],ra:[40,150],ll:[-16,-8],rl:[16,6]},fl=v.m==='dodge'?{lean:44,sh:8,hp:-14,la:[-40,-150],ra:[70,120],ll:[-34,26],rl:[-6,-26],head:6}:{lean:44,sh:14,hp:-12,la:[-110,-130],ra:[60,130],ll:[-50,-66],rl:[-14,-34],head:14};
  var o=mixPose(st,fl,k);o.x=262;o.H=35;o.gy=GY;o.who='sia';o.hf=-50*k;o.face=k>0.4&&v.m==='hit'?'surprise':'calm';o.look=-1;var p=fighter(s,o);var b=baseOf(p,GY),c=p.com[0];var inb=b&&c>b[0]&&c<b[1];comMark(s,p,GY,inb);if(v.m==='hit'&&k>0.1){var im=hp_.ra[3];rays(s,im[0],im[1],8,22+k*16,9,'#f5b942',7,0.95);}
  ktxt(s,415,70,'중심선',{size:12.5});ktxt(s,415,94,inb?'발 안':'발 밖',{size:19,fill:inb?C.blue:C.orange,weight:'bold'});var good=k>=0.4;okRow(s,410,136,'맞은 티가 남',good);okRow(s,410,162,'일부러 무너뜨림',!inb);
  return v.m==='hit'?(good?'점수를 내준 쪽의 <b>균형이 무너지니</b> 맞힌 쪽의 힘이 보입니다. 다치게 그리지 않아도 됩니다.':'정타를 맞았는데 똑바로 서 있습니다. 주먹이 가벼워 보입니다.'):(good?'몸을 크게 젖혀 아슬아슬하게 피했습니다. 중심선이 발 밖이어도 <b>다음 순간 다시 설 것</b>을 보는 사람이 압니다.':'피하는 동작이 작아 주먹이 닿은 것처럼 보입니다.');});};

P.p10_1=function(h){var T={pre:['직전','힘을 모은다: 인물의 매력',{lean:-10,sh:8,hp:-6,la:[50,80],ra:[-40,50],ll:[-34,-10],rl:[32,8]}],mid:['한가운데','가장 크고 어렵다: 박력',null],post:['직후','고요하다: 여운',{lean:10,sh:-3,hp:4,la:[-34,-30],ra:[40,30],ll:[-30,-6],rl:[52,-60],head:14}]};panelOf(h,PW,PH,function(s,v){var q=T[v.t],e=v.fx;el('rect',{x:20,y:12,width:370,height:316,fill:v.t==='post'?'#eef1f5':'#fff6e9'},s);var g=clipTo(s,20,12,370,316);floor(g,GY,400);
  if(v.t==='pre')rays(g,200,170,70+(1-e)*60,330,Math.round(10+e*20),'#f3a24b',2.2,0.35+e*0.4);
  if(v.t==='mid')rays(g,250,190,60+(1-e)*60,360,Math.round(12+e*22),'#e8731a',2.6,0.35+e*0.45);
  if(v.t==='post'){pth(g,'M390 40 L40 300',{stroke:'#7d8ea8',w:4+e*18,op:0.45});}
  if(v.t==='mid'){var pm=fighter(g,{x:180,H:42,gy:GY+50,who:'haru',lean:6,sh:-8,hp:6,la:[-40,-150],ra:[10,4],back:['ra'],hide:['ra'],ll:[-20,-8],rl:[24,6],face:'shout',hf:-50,hl:2.3});armOut(g,pm.sR,[236,170],[262,196],[20,30,40,44],'haru');}
  else{var o={x:200,H:40,gy:GY,who:'haru',hf:v.t==='pre'?30:-8,face:v.t==='pre'?'shout':'calm'};for(var k in q[2])o[k]=q[2][k];var p=fighter(g,o);if(v.t==='pre'){var hh=p.ra[3];el('circle',{cx:hh[0],cy:hh[1],r:16+e*14,fill:'#ffd36b',opacity:0.6},g);}}
  frame(s,20,12,370,316,{fill:'none',w:2.4});ktxt(s,408,70,q[0],{size:21,fill:C.navy,weight:'bold'});wtxt(s,408,100,q[1],10,20,{size:13});var cover=v.t==='mid'?0.3+e*0.5:v.t==='pre'?0.15+e*0.5:0.05+e*0.25;bar(s,408,190,90,'효과의 양',cover,0,1,{pre:[0.2,0.5],mid:[0.5,0.8],post:[0.05,0.18]}[v.t],f2(cover*100,0)+'%');
  return '<b>'+q[0]+'</b> — '+{pre:'얼굴과 자세가 효과에 묻히지 않아 인물을 돋보이게 하기 좋습니다.',mid:'주먹이 앞으로 나오고 효과도 가장 큽니다. 그리기 어려운 만큼 인상이 강합니다.',post:'효과를 거의 지우고 조용히 둡니다. 끝난 뒤의 침묵이 힘을 말해 줍니다.'}[v.t]+' 그리다가 순간을 바꾸면 어중간해지니 처음에 하나를 고릅니다.';});};
P.p10_2=function(h){panelOf(h,PW,PH,function(s,v){el('rect',{x:20,y:12,width:370,height:316,fill:'#ffffff'},s);var g=clipTo(s,20,12,370,316);var F={fist:[262,200],face:[178,98],corner:[60,60]}[v.at];rays(g,F[0],F[1],34+(1-v.d)*70,420,Math.round(12+v.n),'#5c7fc4',v.th,0.55);
  var pm=fighter(g,{x:175,H:42,gy:GY+50,who:'haru',lean:6,sh:-8,hp:6,la:[-40,-150],ra:[10,4],back:['ra'],hide:['ra'],ll:[-20,-8],rl:[24,6],face:'shout',hf:-50,hl:2.3});armOut(g,pm.sR,[232,172],[262,200],[20,28,36,38],'haru');frame(s,20,12,370,316,{fill:'none',w:2.4});el('circle',{cx:F[0],cy:F[1],r:9,fill:'none',stroke:C.red,'stroke-width':3},s);
  var ink=clamp((12+v.n)*v.th*2/360*1.0,0,1);bar(s,408,80,90,'선이 덮은 각',ink,0,1,[0.2,0.5],f2(ink*100,0)+'%');ktxt(s,408,126,'시선이 가는 곳',{size:12.5});ktxt(s,408,150,{fist:'주먹',face:'얼굴',corner:'빈 구석'}[v.at],{size:19,fill:v.at==='corner'?C.red:C.green,weight:'bold'});okRow(s,404,190,'선의 양이 알맞다',ink>=0.2&&ink<=0.5);
  return '선 '+(12+v.n)+'개 × 벌어진 각 '+f2(v.th*2,1)+'° = '+f2((12+v.n)*v.th*2,0)+'°, 한 바퀴 360°의 <b>'+f2(ink*100,0)+'%</b>입니다. '+(v.at==='corner'?'선이 빈 구석으로 모여 시선도 그리로 갑니다. 모이는 점을 주먹이나 얼굴로 옮기세요.':'선이 모이는 <b>'+{fist:'주먹',face:'얼굴'}[v.at]+'</b>에 시선이 꽂힙니다.')+(ink>0.5?' 선이 너무 많아 인물이 묻힙니다.':'');});};
P.p10_3=function(h){panelOf(h,PW,PH,function(s,v){var b=v.b,m=v.m;var gr=Math.round(255*(1-b));var bgc='rgb('+Math.round(gr*0.97)+','+gr+','+Math.min(255,gr+18)+')';el('rect',{x:20,y:12,width:370,height:316,fill:bgc},s);var g=clipTo(s,20,12,370,316);
  if(v.arc){for(var i=0;i<3;i++)el('ellipse',{cx:205,cy:180,rx:88+i*32,ry:96+i*30,fill:'none',stroke:b>0.5?'#dfe8ff':'#93a6cc','stroke-width':3-i*0.7,opacity:0.75,'stroke-dasharray':(120+i*50)+' '+(60+i*20)},g);}
  var A={sh:-2,hp:3,la:[-10,-34],ra:[12,-40],ll:[-3,-2],rl:[4,2]},B={lean:14,sh:14,hp:-12,la:[-110,-130],ra:[96,120],ll:[-46,-20],rl:[44,10]};var o=mixPose(A,B,m);o.x=205;o.H=38;o.gy=GY-4;o.who=v.who;o.face=v.who==='doctor'?'calm':'calm';fighter(g,o);frame(s,20,12,370,316,{fill:'none',w:2.4});
  var con=Math.abs(0.95-(1-b));ktxt(s,408,66,'밝기 차이',{size:12.5});ktxt(s,408,92,f2(con,2),{size:20,fill:con>=0.6?C.green:C.orange,weight:'bold'});bar(s,408,130,90,'동작의 크기',m,0,1,[0,0.25],f2(m*100,0)+'%');var q=(m<=0.25?1:0)+(con>=0.6?1:0)+(v.arc?1:0);ktxt(s,408,184,'고요한 힘 '+q+' / 3',{size:15,fill:C.navy,weight:'bold'});okRow(s,404,214,'작은 동작',m<=0.25);okRow(s,404,238,'강한 밝기 차',con>=0.6);okRow(s,404,262,'원으로 모음',v.arc);
  return '도복의 밝기 0.95와 배경의 밝기 '+f2(1-b,2)+'의 차이는 <b>'+f2(con,2)+'</b>입니다. '+(q===3?'거의 움직이지 않는데도 눈을 뗄 수 없습니다. 조용한 필살기입니다.':'동작을 줄이고, 배경을 어둡게 하고, 원 모양의 궤적으로 가운데에 모아 보세요.');});};

P.p11_1=function(h){var T={rpg:['전투형','힘과 속도, 큰 효과',{lean:-12,la:[-92,-90],ra:[50,100],ll:[-36,-16],rl:[34,6]},'sia'],girl:['마법소녀형','곡선과 반짝임, 귀여움 먼저',{lean:4,curve:0.2,sh:-9,hp:11,la:[-40,-60],ra:[165,172],ll:[-2,0],rl:[14,-90]},'moa'],secret:['비밀형','손끝 하나, 효과는 거의 없음',{la:[-10,-150],ra:[8,4],ll:[-3,-2],rl:[4,2]},'teacher']};panelOf(h,PW,PH,function(s,v){var q=T[v.t],e=v.fx,c=v.cv;el('rect',{x:20,y:12,width:370,height:316,fill:v.t==='girl'?'#fff3fa':v.t==='rpg'?'#eef2ff':'#fbfaf6'},s);var g=clipTo(s,20,12,370,316);floor(g,GY,400);var o={x:225,H:40,gy:GY,who:q[3],face:v.t==='girl'?'joy':v.t==='rpg'?'shout':'calm',hf:v.t==='secret'?0:36,hl:2.2};for(var k in q[2])o[k]=q[2][k];o.sh=(o.sh||0)*c*1.6;o.hp=(o.hp||0)*c*1.6;o.open={la:v.t==='secret'?180:-90};if(v.t==='girl')o.open=null;var p=fpts(o),hd=v.t==='girl'?p.ra[3]:p.la[3];
  var n=Math.round(e*16);if(v.t==='rpg'&&e>0){magicCircle(g,hd[0]-20,hd[1],20+e*22,40+e*56,'#4a7bd8');for(var i=0;i<n;i++)pth(g,'M20 '+(40+i*18)+' Q120 '+(hd[1]+((i*31)%40)-20)+' 390 '+(20+((i*47)%290)),{stroke:'#8fb0ea',w:3,op:0.5});}
  if(v.t==='girl'){for(i=0;i<n*2;i++){var a=i*137.5,r=40+((i*29)%140),z=pol([225,170],r,a),q2=3+((i*7)%6);poly(g,[[z[0],z[1]-q2*2],[z[0]+q2*0.6,z[1]-q2*0.6],[z[0]+q2*2,z[1]],[z[0]+q2*0.6,z[1]+q2*0.6],[z[0],z[1]+q2*2],[z[0]-q2*0.6,z[1]+q2*0.6],[z[0]-q2*2,z[1]],[z[0]-q2*0.6,z[1]-q2*0.6]],i%2?'#f59cc4':'#f7cf62','none',0,0.9);}}
  if(v.t==='secret'){for(i=0;i<Math.round(n/2);i++)el('circle',{cx:hd[0]-10+((i*17)%26),cy:hd[1]-14-((i*11)%30),r:2.5,fill:'#e0a520'},g);poly(g,[[70,200],[112,196],[116,236],[74,240]],'#e9dfcf',BC.line,1.8);lab(g,92,190,'떠오른 책',{size:11.5});}
  fighter(g,o);if(v.t==='girl'){var tp=pol(hd,44,150);cap(g,[pol(hd,14,-30),tp],5,'#f2a7c8',BC.line);el('circle',{cx:tp[0],cy:tp[1],r:11,fill:'#f7cf62',stroke:BC.line,'stroke-width':1.8},g);}
  frame(s,20,12,370,316,{fill:'none',w:2.4});ktxt(s,406,60,q[0],{size:19,fill:C.navy,weight:'bold'});wtxt(s,406,86,q[1],10,19,{size:12.5});var RG={rpg:[0.6,1],girl:[0.4,0.85],secret:[0,0.2]}[v.t],ok=e>=RG[0]&&e<=RG[1];bar(s,406,170,90,'효과의 양',e,0,1,RG,f2(e*100,0)+'%');okRow(s,402,216,'유형에 맞는 양',ok);if(v.t==='girl')okRow(s,402,240,'곡선이 살아 있음',c>=0.5);
  return '<b>'+q[0]+'</b>. '+(ok?'효과의 양이 유형과 맞습니다.':v.t==='secret'?'비밀형인데 효과가 많으면 모두에게 들킵니다. 줄여 보세요.':'효과가 이 유형에는 모자랍니다. 초록 구간으로 옮겨 보세요.')+(v.t==='secret'?' 대신 떠오른 책처럼 <b>결과</b>를 같은 화면에 넣어 마법임을 알립니다.':'');});};
P.p11_2=function(h){panelOf(h,PW,PH,function(s,v){el('rect',{x:20,y:12,width:370,height:316,fill:'#f2f7f4'},s);var g=clipTo(s,20,12,370,316);floor(g,GY-8,400);var o={x:v.c==='side'?262:220,H:38,gy:GY-8,who:'teacher',face:v.c==='up'?'shout':'calm',sh:-6,hp:7};if(v.c==='down'){o.la=[-46,-40];o.ra=[46,40];o.ll=[-14,-8];o.rl=[14,8];o.open={la:0,ra:0};}if(v.c==='side'){o.la=[-92,-90];o.ra=[34,60];o.lean=-8;o.ll=[-30,-12];o.rl=[30,6];o.open={la:-90};}if(v.c==='up'){o.la=[-165,-178];o.ra=[165,178];o.head=-8;o.ll=[-14,-8];o.rl=[14,8];}
  var p=fpts(o);var CC={down:[220,GY-4,130,24],side:[p.la[3][0]-26,p.la[3][1],24,78],up:[220,40,120,24]}[v.c];magicCircle(g,CC[0],CC[1],CC[2],CC[3],'#2f9e78');
  var org=v.c==='down'?[220,GY-8]:v.c==='side'?p.la[3]:md(p.la[3],p.ra[3],0.5);var src=v.src?org:[340,90];var tg=v.c==='down'?[[160,60],[220,40],[280,60],[120,120],[320,120]]:v.c==='side'?[[24,70],[24,130],[24,190],[24,250]]:[[60,250],[120,280],[320,280],[380,250]];tg.forEach(function(t){var a=Math.atan2(t[1]-src[1],t[0]-src[0]);poly(g,[src,[t[0]-Math.sin(a)*12,t[1]+Math.cos(a)*12],[t[0]+Math.sin(a)*12,t[1]-Math.cos(a)*12]],'#8ed6b4','none',0,0.55);});
  fighter(g,o);el('circle',{cx:src[0],cy:src[1],r:9,fill:'#fff',stroke:v.src?C.green:C.red,'stroke-width':3},g);frame(s,20,12,370,316,{fill:'none',w:2.4});var N={down:['발밑','기본형, 어디에나'],side:['옆(정면)','공격'],up:['머리 위','아껴 둔 큰 기술']}[v.c];ktxt(s,408,70,N[0],{size:19,fill:C.navy,weight:'bold'});wtxt(s,408,98,N[1],10,20,{size:13});okRow(s,404,150,'빛이 손·발밑에서 나옴',v.src);
  return '마법진이 <b>'+N[0]+'</b>에 있으면 '+N[1]+'의 느낌입니다. '+(v.src?'빛이 손이나 마법진에서 뻗어 나와 누가 마법을 쓰는지 바로 보입니다.':'<b>빛이 엉뚱한 곳에서 나옵니다.</b> 이 사람이 쓴 마법인지, 옆에서 날아온 빛인지 알 수 없습니다.');});};
P.p11_3=function(h){panelOf(h,PW,PH,function(s,v){el('rect',{x:20,y:12,width:370,height:316,fill:'#fff7fb'},s);var g=clipTo(s,20,12,370,316);var o={x:205,H:48,gy:GY+60,who:'moa',face:'joy',sh:-8,hp:9,la:[-100,-150],ra:[70,30],ll:[-10,-6],rl:[14,8],hf:-34,hl:2.3};var p=fpts(o);function rib(k){var y=p.ch[1]+k*62;return 'M-10 '+(y+60)+' C100 '+(y-60)+' 260 '+(y+90)+' 410 '+(y-40);}
  function rb(k,op){pth(g,rib(k),{stroke:'#f2a1c4',w:26,op:op});pth(g,rib(k),{stroke:'#fff',w:6,op:op*0.8});}var n=v.n;for(var i=0;i<n;i++)if(i%2===0||!v.front)rb(i*0.8,0.9);if(!v.face)rb(-1.15,0.95);fighter(g,o);if(v.front)for(i=1;i<n;i+=2)rb(i*0.8-0.2,0.78);if(!v.face)rb(-1.15,0.9);
  frame(s,20,12,370,316,{fill:'none',w:2.4});var lay=1+(v.front&&n>1?1:0)+(n>0?1:0);ktxt(s,408,70,'겹 '+(n?lay:1)+'겹',{size:20,fill:C.navy,weight:'bold'});okRow(s,404,110,'앞뒤로 감쌈',v.front&&n>1);okRow(s,404,136,'얼굴이 보임',v.face);
  return (v.front&&n>1?'뒤의 빛 → 인물 → 앞의 빛, <b>세 겹</b>으로 겹쳐 인물이 마법 속에 들어가 있습니다. ':'빛이 모두 뒤에만 있으면 배경 그림 앞에 선 것처럼 보입니다. ')+(v.face?'얼굴은 가리지 않았습니다.':'<b>빛이 얼굴을 덮었습니다.</b> 눈과 입이 보이게 길을 틔워 주세요.');});};

/* ---------------- 12장 진단 */
var FCHK=['① 기울기와 곡선 — 어깨·골반이 반대인가','② 관절과 원근 — 꺾임·덩어리·배율','③ 무게 — 중심선이 발 안에 있거나 다음 발이 있나','④ 흐름과 감정 — 머리·옷의 방향, 얼굴과 몸','⑤ 효과와 고정값 — 빛의 출발점, 가림, 장식'];
var FCASE=[['차렷 자세로 겨누는 하루',1],['팔꿈치가 거꾸로 꺾인 박사',2],['막대 팔로 내지르는 모아',2],['허공에 기댄 시아',3],['머리카락이 앞으로 날리는 하루',4],['웃는 얼굴로 화내는 모아',4],['빛이 얼굴을 덮은 작화선생',5],['리본이 반대쪽인 모아',5]];
function failFig(s,x,gy,H,i,mark){function rg(p,r){if(mark!==false)el('circle',{cx:p[0],cy:p[1],r:r,fill:'none',stroke:C.red,'stroke-width':2.8,'stroke-dasharray':'6 4'},s);}var o={x:x+(i===4?16:i===2?-16:0),H:H,gy:gy},p;if(i>0){o.sh=-6;o.hp=7;}function go(e){for(var k in e)o[k]=e[k];p=fighter(s,o);}
  if(i===0){go({who:'haru',la:[-20,-150],ra:[20,150]});lineThru(s,p.sL,p.sR,18,C.blue,4);lineThru(s,p.hL,p.hR,24,BC.guide,4);rg(md(p.ch,p.pel,0.5),H*1.5);}
  if(i===1){go({who:'doctor',la:[-28,-150],ra:[70,35],ll:[-16,-8],rl:[20,6],face:'shout'});rg(p.ra[1],H*0.6);}
  if(i===2){go({who:'moa',la:[-28,-150],ra:[72,72],ll:[-16,-8],rl:[20,6],face:'shout'});rg(p.ra[3],H*0.6);}
  if(i===3){o.x=x-14;go({who:'sia',lean:44,sh:4,hp:-5,la:[-20,-60],ra:[10,50],ll:[-11,-11],rl:[-9,-9]});comMark(s,p,gy,false);rg([p.com[0],gy],H*0.6);}
  if(i===4){go({who:'haru',lean:-18,la:[-60,-120],ra:[50,-20],ll:[-44,-10],rl:[34,70],hf:-66,hl:2.1,look:-1,fd:{ll:-1,rl:-1}});arrow(s,x+60,gy-H*7.4,x-10,gy-H*7.4,{stroke:C.orange,w:4,head:12});rg(pol(p.hd,H*1.2,-70),H*0.8);}
  if(i===5){go({who:'moa',la:[-60,40],ra:[50,165],lean:4,ll:[-26,-20],rl:[26,20],face:'joy'});rg(p.hd,H*0.8);rg(p.ra[3],H*0.5);}
  if(i===6){go({who:'teacher',la:[-92,-90],ra:[34,60],ll:[-24,-10],rl:[24,8]});pth(s,'M'+P2(x-80,p.hd[1]+20)+' Q'+P2(x,p.hd[1]-26)+' '+P2(x+90,p.hd[1]+10),{stroke:'#8ed6b4',w:H*0.7,op:0.92});rg(p.hd,H*0.9);}
  if(i===7){var q=el('g',{transform:'translate('+(2*x)+' 0) scale(-1 1)'},s);var t=s;o.who='moa';o.la=[-28,-150];o.ra=[42,150];o.ll=[-20,-8];o.rl=[22,6];p=fighter(q,o);p.hd=[2*x-p.hd[0],p.hd[1]];rg([p.hd[0]-H*0.42,p.hd[1]-H*0.1],H*0.4);}
  return p;}
P.p12_order=function(h){var step=0,last=-1;var W=560,H=330;function draw(){var v=V(h);var k=+v.c;if(k!==last){step=0;last=k;}var F=FCASE[k];var s=svgOf(h,W,H,'실패 진단');bg(s,W,H);floor(s,290,240);failFig(s,120,290,32,k,step>=F[1]);lab(s,125,318,F[0],{size:12.5});
    FCHK.forEach(function(t,i){var y=40+i*52;var hit=i+1===F[1],done=i<step;var col=done?(hit?C.red:C.green):'#9aa5b1';var g=el('g',{style:'cursor:pointer'},s);el('rect',{x:240,y:y-22,width:308,height:42,rx:8,fill:done?(hit?'#fdecec':'#e8f6ec'):'#fff',stroke:col},g);ktxt(g,250,y+4,t.split(' — ')[0]+(done?'':''),{size:13,fill:C.ink,weight:'bold'});if(done)ktxt(g,538,y+4,hit?'걸림':'통과',{size:12.5,anchor:'end',fill:col,weight:'bold'});g.addEventListener('click',function(){if(i===step&&step<F[1]){step++;draw();}});});
    out(h).innerHTML=step<F[1]?'점검표 '+(step+1)+'번 줄을 눌러 짚어 보세요: '+FCHK[step]:'<b>처음 걸린 곳: '+FCHK[F[1]-1].split(' — ')[0]+'</b>. 여기 하나만 고치는 문장을 넣어 다시 만듭니다.';}
  allIn(h,draw);draw();};

/* ===================== 실전 연습장 (18 포즈·격투 편) ===================== */
function practice(){var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'fix');fixer();guess();workshop();desk();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
/* 포즈 교정소 */
var FX={guard:['겨눔 — 단단히 버티며 노려보기',{hp:9,sh:-8,lean:4,w:18,kick:0,hf:0}],dash:['돌진 — 왼쪽으로 달려들기',{hp:8,sh:-10,lean:-26,w:30,kick:1,hf:50}],quiet:['고요 — 조용한 필살기 직전',{hp:3,sh:-3,lean:0,w:6,kick:0,hf:0}]};
function fxFig(s,x,v){return fighter(s,{x:x,H:36,gy:300,who:'haru',lean:v.lean,sh:v.sh,hp:v.hp,la:[-28+v.lean*0.8,-150+v.lean],ra:[40-v.lean*0.3,150+v.lean*4],ll:[-v.w,-v.w*0.4],rl:[v.w,v.kick?v.w+44:v.w*0.6],hf:v.hf,face:v.kick?'shout':'calm',look:-0.6});}
function fixer(){var S=document.getElementById('fix');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var g=q('target').value,v={};['hp','sh','lean','w','hf'].forEach(function(n){v[n]=+q(n).value;});v.kick=q('kick').checked;var s=sv(S,'.g1',400,330,'내가 고친 포즈');floor(s,300,400);var p=fxFig(s,200,v);lineThru(s,p.sL,p.sR,20,C.blue,4);lineThru(s,p.hL,p.hR,26,BC.guide,4);var b=baseOf(p,300),c=p.com[0],inb=!!b&&c>b[0]&&c<b[1];comMark(s,p,300,inb);lab(s,200,322,'내 포즈');
    var df=Math.abs(v.hp-v.sh),op=v.hp*v.sh<0;var T={guard:[['두 선이 반대로 8° 이상',op&&df>=8&&df<=26],['중심선이 발 안',inb],['다리 벌림 12° 이상',v.w>=12&&!v.kick],['머리카락은 가만히',Math.abs(v.hf)<=15]],
      dash:[['두 선이 반대로 8° 이상',op&&df>=8],['왼쪽으로 16° 이상 기욺',v.lean<=-16],['뒷발이 다음 발을 준비',v.kick],['머리카락은 오른쪽으로',v.hf>=25]],
      quiet:[['두 선은 살짝만(2~10°)',op&&df>=2&&df<=10],['몸은 곧게(4° 안)',Math.abs(v.lean)<=4],['발은 모으고(10° 안) 중심선은 발 안',v.w<=10&&inb&&!v.kick],['머리카락은 가만히',Math.abs(v.hf)<=15]]}[g];
    var n=T.filter(function(x){return x[1];}).length;if(touched&&n===4)hit[g]=1;board(S.querySelector('.board'),T.map(function(x){return [x[0],x[1]?'맞음':'아직',x[1]];}));
    var s2=sv(S,'.g2',400,330,'주판봇의 원본');floor(s2,300,400);fxFig(s2,200,{hp:0,sh:0,lean:0,w:3,kick:0,hf:0});lab(s2,200,322,'주판봇이 맡긴 원본(차렷)');
    if(touched)missions(S.querySelector('.missions'),[!!hit.guard,!!hit.dash,!!hit.quiet],true);
    say(S.querySelector('.talk'),[['doctor','e10','박사','주문: '+FX[g][0]+'. 맞은 항목 '+n+' / 4.'],['haru','e10','조수 하루',n===4?'와, 이제 진짜 저 같아요!':'골반 → 어깨 → 무게 → 머리카락 순서로 고쳐 주세요.'],['fruitfly','e09','초파리',g==='dash'?'돌진할 때는 중심선이 발 밖이어도 돼. 뒷발을 봐.':'점선이 발 사이에 떨어지는지 봐.']]);}
  wire(S,upd);upd();}
/* 실루엣 대기실 */
var GP={guard:['겨눔','haru',{}],punch:['정권','moa',{}],kick:['옆차기','doctor',{}],dodge:['몸 젖혀 피하기','sia',{}],win:['승리 포즈','haru',{}],cast:['마법 쏘기','teacher',{open:{ra:90}}],jump:['뛰어오르기','moa',{air:20}],bow:['인사','teacher',{}]};var GPK=Object.keys(GP);
function guess(){var S=document.getElementById('guess');if(!S)return;var r=rng(Date.now()%9973+3),cur=null,streak=0,seen={},wrong=0,right=0,touched=false,lock=false;var box=S.querySelector('.gopts');box.innerHTML='<div class="opts erow">'+GPK.map(function(e){return '<button type="button" data-e="'+e+'">'+GP[e][0]+'</button>';}).join('')+'</div>';
  function next(){lock=false;var k;do{k=GPK[Math.floor(r()*GPK.length)];}while(k===cur);cur=k;box.querySelectorAll('button').forEach(function(b){b.classList.remove('ok','no');});draw(true);upd();}
  function draw(sil){var s=sv(S,'.g1',400,320,'맞힐 실루엣');floor(s,296,400);var o=pz(cur,{x:190,H:35,gy:296,who:GP[cur][1],sil:sil});for(var k in GP[cur][2])o[k]=GP[cur][2][k];fighter(s,o);S.querySelector('.g1').setAttribute('data-ans',cur);}
  box.querySelectorAll('[data-e]').forEach(function(b){b.addEventListener('click',function(){if(lock)return;touched=true;if(b.dataset.e===cur){streak++;right++;seen[cur]=1;b.classList.add('ok');lock=true;draw(false);setTimeout(next,600);}else{streak=0;wrong++;b.classList.add('no');}upd();});});
  function upd(){var n=Object.keys(seen).length;board(S.querySelector('.board'),[['연속 정답',streak,streak>=3],['맞힌 종류',n+' / 8',n>=6],['맞힘',right,right>=5],['틀림',wrong,wrong===0]]);if(touched)missions(S.querySelector('.missions'),[streak>=3,n>=6,right>=5&&wrong===0],true);
    var s2=sv(S,'.g2',360,200,'맞힌 포즈');GPK.forEach(function(e,i){var x=12+(i%4)*86,y=20+Math.floor(i/4)*80;el('rect',{x:x,y:y,width:80,height:66,rx:7,fill:seen[e]?'#e8f6ec':'#f2f4f7',stroke:seen[e]?C.green:'#d5dbe2'},s2);wtxt(s2,x+6,y+26,GP[e][0],6,17,{size:12,fill:C.ink});});
    say(S.querySelector('.talk'),[['doctor','e10','박사','막 뒤에 누군가 있다. 검은 모양만 보고 무슨 동작인지 맞혀 보자.'],['teacher','e10','작화선생','팔과 몸 사이의 빈 곳을 먼저 보세요. 맞히면 막이 걷힙니다.'],['x1','e09','NPC X1','얼굴이 없어도 읽히면 좋은 포즈예요.']]);}
  next();}
/* 필살기 문장 공방 */
var XK=['who','tilt','time','pers','weight','flow','fx'],XN={who:'인물·고정값',tilt:'① 기울기',time:'② 순간',pers:'③ 원근',weight:'④ 무게',flow:'⑤ 흐름·표정',fx:'⑥ 효과'};
var XS={who:[['','(고르기)'],['haru','하루(고정값 + 기준 그림, 성인)'],['name','이름만']],tilt:[['','(고르기)'],['contra','골반과 어깨를 반대로'],['little','아주 살짝만 반대로'],['cool','"cool pose"만']],time:[['','(고르기)'],['mid','한가운데(주먹이 나오는 도중)'],['pre','직전(힘을 모으는 중)'],['post','직후(끝난 뒤의 고요)'],['none','(적지 않음)']],
 pers:[['','(고르기)'],['fist','주먹 약 2.5배, 뒷손은 작게'],['flat','과장 없음, 전신'],['huge','주먹이 화면을 덮음']],weight:[['','(고르기)'],['step','앞발에 싣고 뒷발은 밀어내기'],['still','두 발 사이에 곧게'],['none','(적지 않음)']],flow:[['','(고르기)'],['back','머리카락은 뒤로, 기합 지르는 얼굴'],['calm','머리카락은 아래로, 차분한 얼굴'],['same','머리카락이 앞으로, 웃는 얼굴']],
 fx:[['','(고르기)'],['focus','주먹으로 모이는 선, 얼굴은 비움'],['dark','어두운 배경 + 가는 원 궤적'],['cover','화면 가득 번개']]};
var XE={loud:{tilt:'contra',time:'mid',pers:'fist',weight:'step',flow:'back',fx:'focus'},quiet:{tilt:'little',time:'post',pers:'flat',weight:'still',flow:'calm',fx:'dark'}};
var XT={who:{haru:"Character: Haru, adult in her twenties — EXACTLY TWO round buns, ONE navy streak down the CENTER of the bangs, lavender martial-arts jacket, white pants, navy belt; attach the reference image.",name:'Character: Haru.'},tilt:{contra:'Pose: hips tilted one way, shoulders tilted the opposite way, torso twisting.',little:'Pose: standing almost still, hips and shoulders tilted only slightly in opposite directions.',cool:'Pose: cool pose.'},
 time:{mid:'Moment: mid-punch, the arm still extending, not yet at full reach.',pre:'Moment: just before the strike, winding up.',post:'Moment: just after the strike, everything has gone quiet.',none:'(moment not set)'},pers:{fist:'Perspective: foreshortened front view, the fist about 2.5 times larger than normal, the rear hand small.',flat:'Perspective: full body, eye level, no exaggeration.',huge:'Perspective: the fist covers the whole frame.'},
 weight:{step:'Weight: weight on the front foot, the back foot pushing off the mat.',still:'Weight: center of gravity straight between both feet.',none:'(weight not set)'},flow:{back:'Flow: long hair and belt streaming backward, opposite to her motion; shouting with determined eyebrows.',calm:'Flow: hair hanging straight down, calm closed mouth.',same:'Flow: hair blowing forward, smiling.'},fx:{focus:'Effects: speed lines converging on the fist, face completely clear.',dark:'Effects: dark background, a few thin circular arcs around her, high contrast.',cover:'Effects: lightning everywhere.'}};
function workshop(){var S=document.getElementById('workshop');if(!S)return;var touched=false,hit={},full=false;S.querySelector('.ow').innerHTML=XK.map(function(k){return '<label>'+XN[k]+' <select name="'+k+'">'+XS[k].map(function(o){return '<option value="'+o[0]+'">'+o[1]+'</option>';}).join('')+'</select></label>';}).join('');var goal=S.querySelector('[name=goal]');
  function upd(e){if(e)touched=true;var o={},n=0,W=[],L=[];XK.forEach(function(k){o[k]=S.querySelector('[name='+k+']').value;if(o[k]){n++;L.push(XT[k][o[k]]);}});var g=goal.value,E_=XE[g];
    if(o.who==='name')W.push('이름만 적으면 번 2개와 남색 줄이 흔들립니다(12장 ⑤).');if(o.tilt==='cool')W.push('"cool pose"만 적으면 차렷에 가깝게 나옵니다(12장 ①).');if(o.time==='none')W.push('순간을 적지 않으면 다 뻗은 정지 자세가 나옵니다(9장 1단계).');if(o.pers==='huge')W.push('주먹이 화면을 덮으면 사람이 사라집니다(4장 2단계).');if(o.weight==='none')W.push('무게를 적지 않으면 떠 보이기 쉽습니다(6장 1단계).');if(o.flow==='same')W.push('머리카락이 앞으로 가면 움직임이 막힙니다(7장 1단계).');if(o.fx==='cover')W.push('효과가 얼굴을 덮습니다(11장 3단계).');
    ['tilt','time','pers','weight','flow','fx'].forEach(function(k){if(o[k]&&o[k]!==E_[k]&&['cool','none','huge','same','cover'].indexOf(o[k])<0)W.push(XN[k]+'이(가) 주문과 다릅니다.');});
    S.querySelector('.g1 pre').textContent=L.join('\n')+(n?'\nBroadcast-safe sports sparring, no injury, no blood; no text or logos in the image.':'');var ok=n===7&&!W.length;if(touched&&ok){hit[g]=1;full=true;}
    board(S.querySelector('.board'),[['채운 조각',n+' / 7',n===7],['어긋난 곳',W.length+'개',W.length===0],['시끄러운 필살기',hit.loud?'완성':'아직',!!hit.loud],['조용한 필살기',hit.quiet?'완성':'아직',!!hit.quiet]]);
    var s=sv(S,'.g2',360,320,'문장대로 그린 견본');var dark=o.fx==='dark';if(dark){el('rect',{x:0,y:0,width:360,height:320,fill:'#252a3a'},s);[90,122,150].forEach(function(r,i){el('ellipse',{cx:180,cy:170,rx:r,ry:r,fill:'none',stroke:'#dfe8ff','stroke-width':2,opacity:0.6,'stroke-dasharray':(120+i*50)+' 70'},s);});}
    var fc=o.pers==='fist'?[262,200]:[250,150];if(o.fx==='focus')rays(s,fc[0],fc[1],50,400,24,'#f3a24b',2.2,0.6);var a=XE.quiet.tilt===o.tilt?[-3,3]:o.tilt==='contra'?[-8,8]:[0,0];var P0={x:170,H:o.pers==='fist'?40:36,gy:o.pers==='fist'?350:300,who:'haru',sh:a[0],hp:a[1],lean:o.weight==='step'?10:0,la:[-34,-150],ra:[12,6],ll:o.weight==='step'?[-30,-12]:[-4,-3],rl:o.weight==='step'?[28,6]:[4,3],hf:o.flow==='back'?-55:o.flow==='same'?60:0,face:o.flow==='back'?'shout':o.flow==='same'?'joy':'calm'};
    if(o.time==='mid'&&o.pers!=='fist')P0.ra=[70,86];if(o.time==='pre')P0.ra=[-40,60];if(o.pers==='fist'&&o.time==='mid'){P0.back=['ra'];P0.hide=['ra'];}var p=fighter(s,P0);if(P0.hide)armOut(s,p.sR,[lerp(p.sR[0],262,0.4),lerp(p.sR[1],200,0.45)],[258,196],[18,26,34,36],'haru');if(o.pers==='huge')fist(s,[200,170],120,XC.lite,XC.dark);if(o.fx==='cover')for(var i=0;i<9;i++)pth(s,'M'+(20+i*40)+' 0 l-20 '+(80+i*9)+' l24 0 l-30 '+(130-i*6),{stroke:'#f2c230',w:8});
    if(touched)missions(S.querySelector('.missions'),[!!hit.loud,!!hit.quiet,full&&!!hit.loud&&!!hit.quiet],true);
    say(S.querySelector('.talk'),[['doctor','e10','박사',W.length?W[0]:n<7?'아직 비어 있는 조각: '+XK.filter(function(k){return !o[k];}).map(function(k){return XN[k];}).join(', '):'빠진 조각도, 어긋난 조각도 없다. 이대로 그림 도구에 넣어 보자.'],['jupanbot','e16','주판봇','효과를 화면 가득 넣으면 이기는 거 아닌가요?'],['haru','e10','조수 하루',g==='loud'?'이번 주문은 크게 외치는 필살기예요.':'이번 주문은 아무 말도 하지 않는 필살기예요.']]);}
  wire(S,upd);upd();}
var DESK_SYM=['겨누고 있는데 어깨선과 골반선이 모두 수평이라 차렷처럼 보인다','팔꿈치가 0°를 넘어 거꾸로 꺾여 다친 것처럼 보인다','내지르는 팔이 처음부터 끝까지 같은 굵기라 막대처럼 보인다','몸이 크게 기울었는데 기댈 곳도 다음 발도 없어 떠 있는 것 같다','왼쪽으로 달리는데 머리카락도 왼쪽으로 날린다','주먹을 들고 화를 내는데 얼굴은 활짝 웃고 있다','마법의 빛이 눈과 입을 지나가 누구인지 알 수 없다','모아의 흰 리본이 반대쪽 귀에 달렸다'];
var DESK_CA=['① 기울기 — 어깨·골반이 수평','② 관절 — 움직일 수 있는 범위를 넘음','② 원근 — 세 덩어리로 나누지 않음','③ 무게 — 중심선이 발 밖','④ 흐름 — 몸이 가는 쪽과 같은 방향','④ 감정 — 얼굴과 포즈가 어긋남','⑤ 효과 — 얼굴을 가림','⑤ 고정값 — 장식의 좌우가 바뀜'];
function desk(){var S=document.getElementById('desk');if(!S)return;var cur=0,streak=0,seen={},wrong=0,right=0,touched=false,lock=false;var r=rng(Date.now()%9999+1);
  function next(){lock=false;cur=Math.floor(r()*8);S.querySelector('.sym').textContent='증상: '+DESK_SYM[cur];var o=S.querySelector('.deskopts');o.innerHTML='';var opts=[cur];while(opts.length<4){var k=Math.floor(r()*8);if(opts.indexOf(k)<0)opts.push(k);}opts.sort(function(){return r()-.5;});
    opts.forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=DESK_CA[k];b.addEventListener('click',function(){if(lock)return;touched=true;if(k===cur){streak++;right++;seen[cur]=1;b.classList.add('ok');lock=true;setTimeout(next,500);}else{streak=0;wrong++;b.classList.add('no');}upd();});o.appendChild(b);});upd();}
  function upd(){var n=Object.keys(seen).length;board(S.querySelector('.board'),[['연속 정답',streak,streak>=3],['맞힌 종류',n+' / 8',n===8],['맞힘',right,right>0],['틀림',wrong,wrong===0]]);if(touched)missions(S.querySelector('.missions'),[streak>=3,n===8,right>=5&&wrong===0],true);
    var s=sv(S,'.g2',360,200,'맞힌 실패 종류');DESK_CA.forEach(function(t,i){el('rect',{x:16+(i%4)*86,y:20+Math.floor(i/4)*90,width:78,height:70,rx:8,fill:seen[i]?'#e8f6ec':'#f2f4f7',stroke:seen[i]?C.green:'#d5dbe2'},s);ktxt(s,55+(i%4)*86,60+Math.floor(i/4)*90,'f'+(i+1)+(seen[i]?' ✓':''),{size:14,anchor:'middle',fill:C.ink});});
    var s1=sv(S,'.g1',400,310,'증상 그림');floor(s1,290,400);failFig(s1,200,290,34,cur,false);say(S.querySelector('.talk'),[['doctor','e10','박사','순서: ① 기울기·곡선 → ② 관절·원근 → ③ 무게 → ④ 흐름·감정 → ⑤ 효과·고정값.'],['sia','e10','시아','연속 '+streak+'개, 맞힌 종류 '+n+' / 8이에요.'],['x2','e09','NPC X2',wrong?'틀린 것은 12장 실패 카드에서 다시 보세요.':'아직 틀린 게 없어요!']]);}
  next();}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.copy');if(!b)return;var t=b.parentNode.querySelector('pre').textContent;function ok(){b.textContent='복사했습니다';setTimeout(function(){b.textContent='복사하기';},1400);}
  function old(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok();}catch(x){b.textContent='직접 선택해 복사해 주세요';}a.remove();}
  if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(ok,old);else old();});

/* ===== 몬스터 전투: 공격 그림을 보고 원리를 골라 받아친다. 틀리면 회복소가 되살려 준다 ===== */
function bossFig(s,f){floor(s,250,320);var G=250,H=30,X=160;if(typeof f==='number'){failFig(s,X,G,H,f,true);return;}
  if(f==='bend'){fighter(s,{x:X-14,H:H,gy:G,who:'sia',lean:46,la:[10,4],ra:[16,8],ll:[-3,-2],rl:[3,2],face:'calm'});el('circle',{cx:X-14,cy:G-H*3.5,r:20,fill:'none',stroke:C.red,'stroke-width':2.8,'stroke-dasharray':'6 4'},s);}
  if(f==='blob')fighter(s,{x:X,H:H,gy:G,who:'haru',sil:true,la:[14,95],ra:[-14,-95],ll:[-3,-2],rl:[3,2]});
  if(f==='end'){fighter(s,pz('punch',{x:X-20,H:H,gy:G,who:'haru',face:'shout'}));el('rect',{x:14,y:16,width:292,height:246,fill:'none',stroke:'#b9c3cf','stroke-width':8,rx:4},s);}}
function bosses(){document.querySelectorAll('.boss').forEach(function(b){var R=JSON.parse(b.getAttribute('data-rounds')),N=R.length,r=0,hp=N,heart=3;var q=function(c){return b.querySelector(c);};var log=q('.blog'),op=q('.opts'),next=q('.bnext');
  function bars(){q('.hpv i').style.width=(100*hp/N)+'%';q('.hpt').textContent='체력 '+hp+' / '+N;q('.hearts').textContent='♥♥♥'.slice(0,heart)+'♡♡♡'.slice(0,3-heart);q('.hearts').setAttribute('aria-label','우리 편 하트 '+heart+'개');}
  function hit(){var m=q('.mon');m.classList.remove('hit');void m.offsetWidth;m.classList.add('hit');}
  function round(){var o=R[r];bossFig(svgOf(q('.bfig'),320,280,'몬스터의 공격 그림'),o.fig);q('.atk').textContent='공격 '+(r+1)+' — '+o.atk;log.innerHTML='';next.hidden=true;op.innerHTML='';
    o.opts.forEach(function(t,i){var bt=document.createElement('button');bt.type='button';bt.textContent=t;bt.addEventListener('click',function(){if(bt.disabled)return;
      if(i===o.ans){bt.classList.add('ok');op.querySelectorAll('button').forEach(function(x){x.disabled=true;});hp--;hit();bars();log.innerHTML='<b>받아치기 성공!</b> '+o.ok;if(r<N-1){next.hidden=false;next.textContent='다음 공격 →';}else win();}
      else{bt.classList.add('no');bt.disabled=true;heart--;if(heart<=0){heart=3;bars();log.innerHTML='<b>X3의 회복소</b> — 하트를 모두 채웠어요. 천천히 다시 해 봐요. '+o.no;}else{bars();log.innerHTML='<b>막지 못했습니다.</b> '+o.no;}log.innerHTML+=' <a href="'+o.link[0]+'">'+o.link[1]+' 다시 보기</a>';}});op.appendChild(bt);});}
  function win(){b.classList.add('won');q('.bwin').hidden=false;next.hidden=false;next.textContent='다시 싸우기';}
  next.addEventListener('click',function(){if(r<N-1)r++;else{r=0;hp=N;heart=3;b.classList.remove('won');q('.bwin').hidden=true;bars();}round();});
  bars();round();});}

/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='개념 찾기 (예: S자, 무게중심, 필살기)';inp.setAttribute('aria-label','지식 색인 검색');
  var TY={Concept:'개념',Method:'방법',Analogy:'비유',Application:'쓰임',OpenQuestion:'열린 질문'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+n.definition.ko).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?m.label.ko:'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+n.label.ko+'</b><span class="muted">'+n.label.en+'</span><div>'+n.definition.ko+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">이웃: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">설명 보러 가기 →</a></div>';}).join('');}
  inp.addEventListener('input',render);render();var ex=document.getElementById('export-mount');if(!ex)return;
  ex.innerHTML='<div class="exp-btns"><button class="btn" data-x="json">kg.json</button><button class="btn" data-x="ld">JSON-LD</button><button class="btn" data-x="ttl">Turtle (Protégé)</button><button class="btn" data-x="csv">CSV (Neo4j·Gephi)</button><button class="btn" data-x="bib">BibTeX</button><button class="btn" data-x="ris">RIS</button></div>';
  function dl(name,text,type){var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);}
  var base=K.page;var refs=JSON.parse((document.getElementById('refs-csl')||{textContent:'[]'}).textContent);
  ex.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var x=b.getAttribute('data-x');
    if(x==='json')dl(base+'.kg.json',JSON.stringify(K,null,2),'application/json');
    if(x==='ld')dl(base+'.jsonld',document.getElementById('kg-ld').textContent,'application/ld+json');
    if(x==='ttl'){var t='@prefix lab: <urn:lab:> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n';K.nodes.forEach(function(n){t+='<urn:'+n.id+'> a lab:'+n.type+' ;\n  skos:prefLabel "'+n.label.ko+'"@ko , "'+n.label.en+'"@en ;\n  rdfs:comment "'+n.definition.ko.replace(/"/g,'\\"')+'"@ko .\n\n';});K.edges.forEach(function(e){t+='<urn:'+e.s+'> lab:'+e.p+' <urn:'+e.o+'> .\n';});dl(base+'.ttl',t,'text/turtle');}
    if(x==='csv'){var c='id,type,label_ko,label_en,anchor\n'+K.nodes.map(function(n){return [n.id,n.type,n.label.ko,n.label.en,n.page+n.anchor].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"';}).join(',');}).join('\n');c+='\n\nsource,relation,target\n'+K.edges.map(function(e){return [e.s,e.p,e.o].join(',');}).join('\n');dl(base+'.csv',c,'text/csv');}
    if(x==='bib')dl(base+'.bib',refs.map(function(r){return '@misc{'+r.id+',\n  title = {'+r.title+'},\n  author = {'+r.author+'},\n  note = {'+(r.note||'')+'},\n  year = {'+r.year+'}\n}';}).join('\n\n'));
    if(x==='ris')dl(base+'.ris',refs.map(function(r){return 'TY  - GEN\nTI  - '+r.title+'\nAU  - '+r.author+'\nPY  - '+r.year+'\nN1  - '+(r.note||'')+'\nER  - ';}).join('\n'));});});}

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='실험을 불러오지 못했습니다.';if(window.console)console.warn(k,e);}}});
  document.querySelectorAll('.quiz').forEach(quiz);kg();practice();bosses();
  var pr=document.getElementById('prog');if(pr)window.addEventListener('scroll',function(){var d=document.documentElement;pr.style.width=(100*d.scrollTop/Math.max(1,d.scrollHeight-d.clientHeight))+'%';},{passive:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();

/* ===================== 휴대폰에서 실험 읽기 쉽게 (글자 단을 그림 아래로 내리고, 조절 막대에 지금 값을 적는다) ===================== */
(function(){
function box(e){try{var b=e.getBBox();return b.width||b.height?b:null;}catch(x){return null;}}
function fit(s){
  if(s.__fit)return;var vb=(s.getAttribute('viewBox')||'').split(/\s+/).map(Number),W=vb[2],H=vb[3],w=s.getBoundingClientRect().width;if(!W||!w)return;s.__fit=1;
  var T=[].slice.call(s.querySelectorAll('text'));if(!T.length||w/W>0.8)return;
  var K=[].slice.call(s.children).map(function(e){return {e:e,b:box(e),t:e.tagName.toLowerCase()};}).filter(function(k){return k.b;});
  var xs=K.filter(function(k){return k.t==='text'&&k.b.x>=W*0.45;}).map(function(k){return k.b.x;}).sort(function(a,b){return a-b;});
  var pair=xs.filter(function(x,i){return xs.some(function(y,j){return i!==j&&Math.abs(x-y)<4;});});
  if(pair.length>=2){
    var S=xs.filter(function(x){return x>=pair[0]-14;})[0]-3,right=0,col=[];
    K.forEach(function(k){if(k.b.x>=S)col.push(k);else if(!(k.b.height<4||k.b.x+k.b.width>W*0.93&&k.b.width>W*0.8))right=Math.max(right,k.b.x+k.b.width);});
    var N=Math.max(S-6,Math.min(right+8,S+6)),x1=0,y0=1e9,y1=0;col.forEach(function(k){x1=Math.max(x1,k.b.x+k.b.width);y0=Math.min(y0,k.b.y);y1=Math.max(y1,k.b.y+k.b.height);});
    if(N<W*0.86&&col.length){
      var z=Math.min(1.7,(N-24)/(x1-S)),g=document.createElementNS('http://www.w3.org/2000/svg','g');
      z=Math.min(z,Math.max(1,13.5*N/w/12.5));
      g.setAttribute('transform','translate('+(14-S*z)+','+(H+12-y0*z)+') scale('+z+')');col.forEach(function(k){g.appendChild(k.e);});var bg=document.createElementNS('http://www.w3.org/2000/svg','rect');bg.setAttribute('x',0);bg.setAttribute('y',H);bg.setAttribute('width',N);bg.setAttribute('height',24+(y1-y0)*z);bg.setAttribute('fill','#fbfcfd');s.appendChild(bg);s.appendChild(g);
      s.setAttribute('viewBox','0 0 '+N+' '+(H+24+(y1-y0)*z));w=s.getBoundingClientRect().width;W=N;
    }
  }
  /* 그림 안에 남은 글자가 작으면 키운다 */
  T.forEach(function(t){var m=t.getScreenCTM();if(!m)return;var f=parseFloat(getComputedStyle(t).fontSize)*m.a;if(f<11&&f>0){var k=Math.min(1.7,11.5/f),b=box(t),o=parseFloat(t.getAttribute('font-size')||13);t.setAttribute('font-size',o*k);
    var c=box(t),v=s.viewBox.baseVal;if(b&&c&&t.parentNode===s){var over=c.x+c.width-(v.width-4);if(over>0)t.setAttribute('x',(+t.getAttribute('x')||0)-over);if(c.x<2&&over<=0)t.setAttribute('x',(+t.getAttribute('x')||0)+2-c.x);}}});
}
function scan(r){[].forEach.call(r.querySelectorAll('svg'),fit);}
function vals(p){[].forEach.call(p.querySelectorAll('input[type=range]'),function(i){
  if(i.__v)return;i.__v=1;var o=document.createElement('output');o.className='rv';i.insertAdjacentElement('afterend',o);
  function up(){var v=String(i.value);if(o.textContent!==v)o.textContent=v.replace('-','−');}up();i.addEventListener('input',up);p.addEventListener('click',function(){setTimeout(up,0);});p.addEventListener('change',function(){setTimeout(up,0);});});}
function go(){var P=document.querySelectorAll('.panel');[].forEach.call(P,function(p){vals(p);scan(p);
  new MutationObserver(function(){scan(p);}).observe(p,{childList:true,subtree:true});});
  document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.tabs'))setTimeout(function(){[].forEach.call(P,scan);},0);});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(go,0);});else setTimeout(go,0);
})();
