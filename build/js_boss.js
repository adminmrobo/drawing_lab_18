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
