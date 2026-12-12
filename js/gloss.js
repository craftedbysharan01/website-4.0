/* Glossary hub: search, category filter, letter jump, open a term from a link. */
(function(){
var root=document.getElementById('p-gloss');if(!root)return;
function $$(s,c){return Array.prototype.slice.call((c||root).querySelectorAll(s))}
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08}):null;
$$('.gx-rv').forEach(function(el){io?io.observe(el):el.classList.add('in')});

var q=document.getElementById('gq'),cat=document.getElementById('gc'),empty=document.getElementById('ge');
var terms=$$('.gx-t'),groups=$$('.gx-g'),az=$$('#gaz a');
terms.forEach(function(t){t._q=t.textContent.toLowerCase()});
function apply(){
 var s=q.value.trim().toLowerCase(),c=cat.value,n=0;
 terms.forEach(function(t){var ok=(!c||t.dataset.cat===c)&&(!s||t._q.indexOf(s)>-1);t.hidden=!ok;if(ok)n++});
 groups.forEach(function(g){var any=$$('.gx-t',g).some(function(t){return !t.hidden});g.hidden=!any;
  var a=root.querySelector('#gaz a[href="#'+g.id+'"]');if(a)a.classList.toggle('off',!any)});
 empty.hidden=n>0;
}
q.addEventListener('input',apply);cat.addEventListener('change',apply);

function open(id,scroll){
 var t=document.getElementById(id);if(!t||!t.classList.contains('gx-t'))return false;
 if(t.hidden){q.value='';cat.value='';apply()}
 t.open=true;t.classList.remove('is-hit');void t.offsetWidth;t.classList.add('is-hit');
 if(scroll)t.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'});
 return true;
}
root.addEventListener('click',function(e){
 var a=e.target.closest('a[href^="#t-"]');if(!a)return;
 if(open(a.getAttribute('href').slice(1),true)){e.preventDefault();history.replaceState(null,'',a.getAttribute('href'))}
});
if(location.hash.indexOf('#t-')===0)setTimeout(function(){open(location.hash.slice(1),true)},60);

var hf=document.getElementById('ghf'),hq=document.getElementById('ghq');
if(hf)hf.addEventListener('submit',function(e){e.preventDefault();q.value=hq.value;cat.value='';apply();
 document.getElementById('all').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})});
var tabs=$$('#gcm .gx-tab'),panes=$$('#gcm .gx-pane');
tabs.forEach(function(b,i){b.addEventListener('click',function(){tabs.forEach(function(x,k){x.classList.toggle('is-on',k===i);x.setAttribute('aria-selected',k===i)});
 panes.forEach(function(x,k){x.hidden=k!==i;x.classList.toggle('is-on',k===i)})})});

if('IntersectionObserver' in window){
 var seen=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){az.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-90px 0px -75% 0px'});
 groups.forEach(function(g){seen.observe(g)});
}

/* v414 hero: tiny A to Z letter field on a canvas (magnifies under the pointer, click jumps to that letter),
   line globe drawn in, search bar grows from a disc and types term names. */
var gb=document.getElementById('ggb');
if(gb){(function(){
 var rm=matchMedia('(prefers-reduced-motion:reduce)').matches,host=document.getElementById('gazp'),
  L=(gb.dataset.let||'ABCDEFGHIJKLMNOPQRSTUVWXYZ').split(''),cv=document.createElement('canvas'),cx=cv.getContext('2d'),
  dpr=Math.min(2,window.devicePixelRatio||1),W=0,H=0,cells=[],mx=-1e4,my=-1e4,ease=0,raf=0,t0=0,hot=null,font=(getComputedStyle(gb).getPropertyValue('--lf')||'Geist Mono, monospace').trim();
 host.appendChild(cv);
 function layout(){var r=gb.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+'px';cv.style.height=H+'px';
  var gx=W<700?34:52,gy=W<700?34:46,cols=Math.ceil(W/gx)+1,rows=Math.ceil(H/gy)+1,ox=(W-(cols-1)*gx)/2,i=0;cells=[];
  for(var y=0;y<rows;y++)for(var x=0;x<cols;x++){var px=ox+x*gx,py=12+y*gy,dx=px-W/2,dy=py-H*.58;
   cells.push({x:px,y:py,c:L[(i++)%L.length],d:Math.sqrt(dx*dx+dy*dy)})}
  draw()}
 function draw(now){
  raf=0;cx.setTransform(dpr,0,0,dpr,0,0);cx.clearRect(0,0,W,H);cx.textAlign='center';cx.textBaseline='middle';
  var el=rm?1e9:((now||performance.now())-t0),near=null,nd=1e9,R=110,maxd=Math.sqrt(W*W+H*H)/2;
  var gr=gb.getBoundingClientRect(),holes=[].map.call(gb.querySelectorAll('.gx-gc,.gx-gb__q,.gx-gb__t .gx-h1,.gx-gb__t .gx-lede,.gx-gl--m'),function(e){var b=e.getBoundingClientRect();if(!b.width)return null;return [b.left-gr.left-26,b.top-gr.top-22,b.right-gr.left+26,b.bottom-gr.top+22]}).filter(Boolean);
  for(var i=0;i<cells.length;i++){var c=cells[i],dx=c.x-mx,dy=c.y-my,d2=dx*dx+dy*dy,k=Math.exp(-d2/(2*44*44))*ease;
   var a=Math.max(0,Math.min(1,(el-c.d*.5)/650));if(a<=0)continue;
   var hid=false;for(var h=0;h<holes.length;h++){var o=holes[h];if(c.x>o[0]&&c.x<o[2]&&c.y>o[1]&&c.y<o[3]){hid=true;break}}if(hid)continue;
   if(d2<nd){nd=d2;near=c}
   var d=Math.sqrt(d2)||1,push=k*18,px=c.x+dx/d*push,py=c.y+dy/d*push,sz=10+k*16,al=(.2+k*.45)*a;
   if(c===hot&&ease>.5)continue;
   cx.font=(k>.5?500:400)+' '+sz.toFixed(1)+'px '+font;cx.fillStyle='rgba(20,20,20,'+al.toFixed(3)+')';
   cx.fillText(c.c,px,py)}
  hot=nd<26*26?near:null;
  if(hot&&ease>.5){cx.font='500 40px '+font;cx.fillStyle='#141414';cx.fillText(hot.c,hot.x,hot.y)}
  gb.classList.toggle('is-hot',!!hot);
  if(!rm&&(el<maxd*1.6+800||Math.abs(ease-(mx>-1e3?1:0))>.01||(vis2&&gb.classList.contains('is-qt')&&holes.length>3))){ease+=((mx>-1e3?1:0)-ease)*.18;raf=requestAnimationFrame(draw)}
 }
 function kick(){if(!raf)raf=requestAnimationFrame(draw)}
 function free(e){var t=e.target;return !(t.closest&&t.closest('form,a,button,input,h1,p,nav'))}
 gb.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;var r=gb.getBoundingClientRect();
  if(free(e)){mx=e.clientX-r.left;my=e.clientY-r.top}else{mx=my=-1e4}kick()});
 gb.addEventListener('pointerleave',function(){mx=my=-1e4;kick()});
 gb.addEventListener('click',function(e){if(!free(e))return;var r=gb.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,b=null,bd=1e9;
  cells.forEach(function(c){var d=(c.x-x)*(c.x-x)+(c.y-y)*(c.y-y);if(d<bd){bd=d;b=c}});
  if(b&&bd<26*26){var g=document.getElementById('az-'+b.c);if(g){g.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});history.replaceState(null,'','#az-'+b.c)}}});
 var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(layout,120)});
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);

 var gs=gb.querySelector('.gx-gb__s'),gw=gb.querySelector('.gx-gw'),gcs=$$('.gx-gc',gb),q=gb.querySelector('.gx-gb__q');
 function wires(now){
  if(!gw||!gcs.length||getComputedStyle(gcs[0]).display==='none')return;
  var r=gs.getBoundingClientRect(),qr=q.getBoundingClientRect(),qy=qr.top+qr.height/2-r.top,ql=qr.left-r.left,qrr=qr.right-r.left,t=(now||0)/1000,o='';
  gw.setAttribute('viewBox','0 0 '+r.width+' '+r.height);
  gcs.forEach(function(c,i){
   var f=rm?0:Math.sin(t*.7+i*1.3)*7;c.style.transform='translateY('+f.toFixed(2)+'px)';
   var cr=c.getBoundingClientRect(),l=c.classList.contains('gx-gc--l'),x1=l?cr.right-r.left:cr.left-r.left,y1=cr.top+cr.height/2-r.top,
    x2=l?ql+6:qrr-6,y2=qy+(i%4-1.5)*6,mx=(x1+x2)/2;
   o+='<path d="M'+x1.toFixed(1)+' '+y1.toFixed(1)+' C'+mx.toFixed(1)+' '+y1.toFixed(1)+' '+mx.toFixed(1)+' '+y2.toFixed(1)+' '+x2.toFixed(1)+' '+y2.toFixed(1)+'"/>'+
     '<circle r="2.5" cx="'+x1.toFixed(1)+'" cy="'+y1.toFixed(1)+'"/>'});
  gw.innerHTML=o}
 var vis2=true;if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis2=es[0].isIntersecting}).observe(gb);
 (function floatLoop(now){if(vis2&&gb.classList.contains('is-q'))wires(now);requestAnimationFrame(floatLoop)})(0);

 var hq2=document.getElementById('ghq'),ph=hq2.getAttribute('placeholder');
 function type(){
  var words=[ph,'Context engineering','Approval gate','Long-running agent','Evidence pack','Model routing','Flaky test'],w=0,c=0,dir=1;
  (function tick(){
   if(document.activeElement===hq2||hq2.value){hq2.setAttribute('placeholder',ph);setTimeout(tick,1200);return}
   var word=words[w];c+=dir;hq2.setAttribute('placeholder',word.slice(0,c)||'​');
   var wait=dir>0?50:24;if(dir>0&&c>=word.length){dir=-1;wait=w===0?2400:1400}else if(dir<0&&c<=0){dir=1;w=(w+1)%words.length;wait=280}
   setTimeout(tick,wait)})();
 }
 layout();
 if(rm){gb.classList.add('is-in','is-q','is-qt','is-gd')}
 else{hq2.setAttribute('placeholder','');t0=1e12;
  requestAnimationFrame(function(){requestAnimationFrame(function(){gb.classList.add('is-in','is-q')})});
  setTimeout(function(){gb.classList.add('is-qt');t0=performance.now();kick();type()},550);
  setTimeout(function(){gb.classList.add('is-gd')},900)}
})()}
})();
/* v447: concept map accordion switches the term window beside it */
document.querySelectorAll('#gcm .gx-pane--s').forEach(function(p){var it=p.querySelectorAll('.gx-ac'),sc=p.querySelectorAll('.gx-sc');
 it.forEach(function(el,k){el.querySelector('button').addEventListener('click',function(){it.forEach(function(x,j){var on=j===k;x.classList.toggle('is-on',on);x.querySelector('button').setAttribute('aria-expanded',on);sc[j].classList.toggle('is-on',on)})})})});
