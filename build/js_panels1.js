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
