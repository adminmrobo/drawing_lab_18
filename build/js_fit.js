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
