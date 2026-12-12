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

/* v413 hero globe: spin with inertia, drag, depth shading, staged entrance, search highlights, typed placeholder. */
var gb=document.getElementById('ggb');
if(gb){(function(){
 var g=document.getElementById('ggl'),st=gb.querySelector('.gx-gb__s'),pl=gb.querySelector('.gx-gb__p'),tiles=$$('.gx-tl',g),
  rm=matchMedia('(prefers-reduced-motion:reduce)').matches,D=Math.PI/180;
 tiles.forEach(function(t){t._la=Math.cos(parseFloat(t.dataset.lat)*D);t._lo=parseFloat(t.dataset.lon);t._s=-1;
  var u=t.querySelector('u');t._n=u?u.textContent.toLowerCase():''});
 var ang=-20,tilt=-12,vel=rm?0:170,base=6,drag=null,last=0,vis=true,raf=0;
 function paint(){
  g.style.transform='rotateX('+tilt.toFixed(2)+'deg) rotateY('+ang.toFixed(2)+'deg)';
  for(var i=0;i<tiles.length;i++){var t=tiles[i],z=t._la*Math.cos((t._lo+ang)*D);if(z<-.1)continue;
   var s=Math.round(Math.min(.62,Math.max(0,(1-z)*.62))*20)/20;if(s!==t._s){t._s=s;t.style.setProperty('--sh',s)}}
 }
 function frame(now){raf=0;if(!vis)return;var dt=Math.min(.05,(now-(last||now))/1000);last=now;
  if(!drag){vel+=(base-vel)*Math.min(1,dt*1.5);ang+=vel*dt;tilt+=(-12-tilt)*Math.min(1,dt*2)}
  paint();raf=requestAnimationFrame(frame)}
 function run(){if(!raf&&!rm){last=0;raf=requestAnimationFrame(frame)}}
 if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis)run()}).observe(gb);
 document.addEventListener('visibilitychange',function(){if(!document.hidden&&vis)run()});
 paint();run();

 pl.addEventListener('pointerdown',function(e){drag={x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,t:performance.now(),m:0,el:e.target};
  pl.classList.add('is-drag');try{pl.setPointerCapture(e.pointerId)}catch(_){}});
 pl.addEventListener('pointermove',function(e){if(!drag)return;var dx=e.clientX-drag.x,dy=e.clientY-drag.y,now=performance.now(),dt=Math.max(.008,(now-drag.t)/1000);
  drag.m=Math.max(drag.m,Math.abs(e.clientX-drag.x0)+Math.abs(e.clientY-drag.y0));
  ang+=dx*.32;tilt=Math.max(-38,Math.min(18,tilt-dy*.18));vel=Math.max(-420,Math.min(420,dx*.32/dt));
  drag.x=e.clientX;drag.y=e.clientY;drag.t=now;if(rm)paint()});
 function up(){if(!drag)return;var d=drag;drag=null;pl.classList.remove('is-drag');
  if(d.m<6){var t=d.el.closest&&d.el.closest('.gx-tl');if(t&&t.dataset.t&&open(t.dataset.t,true))history.replaceState(null,'','#'+t.dataset.t)}}
 pl.addEventListener('pointerup',up);pl.addEventListener('pointercancel',function(){drag=null;pl.classList.remove('is-drag')});
 gb.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;var r=st.getBoundingClientRect();
  st.style.setProperty('--px',(((e.clientX-r.left)/r.width-.5)*2).toFixed(3));st.style.setProperty('--py',(((e.clientY-r.top)/r.height-.5)*2).toFixed(3))});

 var hq2=document.getElementById('ghq'),ph=hq2.getAttribute('placeholder'),typing=0;
 hq2.addEventListener('input',function(){var s=hq2.value.trim().toLowerCase();gb.classList.toggle('is-find',!!s);
  tiles.forEach(function(t){t.classList.toggle('is-hit',!!s&&t._n.indexOf(s)>-1)})});
 function type(){
  var seen={},words=[ph];tiles.forEach(function(t){var u=t.querySelector('u');if(u&&!seen[u.textContent]&&u.textContent.length<24){seen[u.textContent]=1;words.push(u.textContent)}});
  words=words.slice(0,9);var w=0,c=0,dir=1;
  (function tick(){
   if(document.activeElement===hq2||hq2.value){hq2.setAttribute('placeholder',ph);typing=setTimeout(tick,1200);return}
   var word=words[w];c+=dir;hq2.setAttribute('placeholder',word.slice(0,c)||'​');
   var wait=dir>0?48:22;if(dir>0&&c>=word.length){dir=-1;wait=w===0?2200:1300}else if(dir<0&&c<=0){dir=1;w=(w+1)%words.length;wait=260}
   typing=setTimeout(tick,wait)})();
 }
 if(rm){gb.classList.add('is-in','is-q','is-qt','is-done')}
 else{
  hq2.setAttribute('placeholder','');
  requestAnimationFrame(function(){requestAnimationFrame(function(){gb.classList.add('is-in')})});
  setTimeout(function(){gb.classList.add('is-q')},1500);
  setTimeout(function(){gb.classList.add('is-qt');type()},2900);
  setTimeout(function(){gb.classList.add('is-done')},3200);
 }
})()}
})();
