/* All-integrations hub: reveals, hero lines, definition reveal, stack filter, MCP cycle, access principles */
(function(){
var root=document.getElementById('p-integrations');if(!root)return;
var $=function(s,c){return (c||root).querySelector(s)},$$=function(s,c){return [].slice.call((c||root).querySelectorAll(s))};
var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* reveal on scroll */
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08}):null;
$$('.ig-rv,.ig-eco,.ig-pair').forEach(function(el){io?io.observe(el):el.classList.add('in')});
/* hero: curves from each tool card to the Revolte pill */
var eco=$('.ig-eco'),svg=$('.ig-eco__ln');
function lines(){if(!eco||!svg||getComputedStyle(svg).display==='none')return;
 var b=eco.getBoundingClientRect(),hub=$('.ig-eco__hub').getBoundingClientRect(),out='';
 svg.setAttribute('viewBox','0 0 '+b.width+' '+b.height);
 var hy=hub.top+hub.height/2-b.top;
 $$('.ig-tool',eco).forEach(function(t,i){var r=t.getBoundingClientRect(),left=r.left<hub.left;
  var sx=(left?r.right:r.left)-b.left,sy=r.top+r.height/2-b.top,ex=(left?hub.left:hub.right)-b.left,dx=(ex-sx)*.55;
  var d=left?'M'+sx+' '+sy+'C'+(sx+dx)+' '+sy+' '+(ex-dx)+' '+hy+' '+ex+' '+hy:'M'+ex+' '+hy+'C'+(ex-dx)+' '+hy+' '+(sx+dx)+' '+sy+' '+sx+' '+sy;
  out+='<path data-i="'+i+'" d="'+d+'"/><path class="p" pathLength="100" style="--pd:'+(i*.55)+'s" d="'+d+'"/>'});
 svg.innerHTML=out}
if(eco){lines();addEventListener('resize',lines);addEventListener('load',lines);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(lines);
 $$('.ig-tool',eco).forEach(function(t,i){var f=function(on){var p=svg.querySelector('path[data-i="'+i+'"]');if(p)p.classList.toggle('hot',on)};
  t.addEventListener('mouseenter',function(){f(true)});t.addEventListener('mouseleave',function(){f(false)})})}
/* definition: words darken as the paragraph scrolls through the viewport */
var dp=$('.ig-def__p');
if(dp&&!reduce){dp.innerHTML=dp.textContent.trim().split(/\s+/).map(function(w){return '<span class="w">'+w+'</span>'}).join(' ');
 var ws=$$('.w',dp),tick=false;
 var upd=function(){tick=false;var r=dp.getBoundingClientRect(),vh=innerHeight,p=(vh*.86-r.top)/(r.height+vh*.36);p=Math.max(0,Math.min(1,p));var n=Math.round(p*ws.length);
  ws.forEach(function(w,i){w.classList.toggle('on',i<n)})};
 addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd)}},{passive:true});upd()}
/* check your stack: filter the directory */
var tabs=$$('.ig-tabs button'),rows=$$('.ig-row');
function setF(f){tabs.forEach(function(b){b.setAttribute('aria-selected',b.dataset.f===f?'true':'false')});
 rows.forEach(function(r){var on=f==='all'||(' '+r.dataset.c+' ').indexOf(' '+f+' ')>-1;var was=r.classList.contains('off');r.classList.toggle('off',!on);if(on&&f!==r._f){r.classList.remove('pop');void r.offsetWidth;r.classList.add('pop')}r._f=f;
  if(r.dataset.mcp){$$('[data-all]',r).forEach(function(el){var t=el.dataset[on?f:'all']||el.dataset.all;if(el.textContent===t)return;el.classList.add('sw');setTimeout(function(){el.textContent=t;el.classList.remove('sw')},180)})}})}
tabs.forEach(function(b){b.addEventListener('click',function(){setF(b.dataset.f)})});
/* MCP list: the allowlisted connection moves through the list */
var li=$$(':scope .ig-mcp li'),mi=2;function mcp(){li.forEach(function(l,k){var d=Math.abs(k-mi);l.classList.toggle('on',d===0);l.classList.toggle('far',d>1)})}if(li.length)mcp();
if(li.length&&!reduce)setInterval(function(){if(document.hidden)return;mi=(mi+1)%li.length;mcp()},2400);
/* access principles: list drives the connection panel */
var pr=$('.ig-pr'),pb=$$('.ig-pr button'),win=$('.ig-acc .ig-win'),pi=0,timer=null,seen=false;
function setP(i){pi=i;pb.forEach(function(b,k){b.setAttribute('aria-pressed',k===i?'true':'false')});
 var p=pb[i].dataset.p;$$('.ig-win__r',win).forEach(function(r){r.classList.toggle('hot',(' '+r.dataset.p+' ').indexOf(' '+p+' ')>-1)})}
function auto(){if(reduce||!pr)return;stop();pr.classList.add('auto');timer=setInterval(function(){if(!document.hidden)setP((pi+1)%pb.length)},5000)}
function stop(){clearInterval(timer);timer=null;if(pr)pr.classList.remove('auto')}
if(pr){setP(0);
 pb.forEach(function(b,i){b.addEventListener('click',function(){stop();setP(i)});b.addEventListener('mouseenter',function(){stop();setP(i)});b.addEventListener('focus',function(){stop();setP(i)})});
 pr.addEventListener('mouseleave',function(){if(seen)auto()});
 if(io){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){if(!seen){seen=true;setP(0)}auto()}else stop()})},{threshold:.3}).observe(pr)}}
})();
/* v239: illustrated steps cycle, ways tabs */
(function(){
var root=document.getElementById('p-integrations');if(!root)return;
var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
var g=root.querySelector('.ig-fsg');
if(g){var it=[].slice.call(g.children),k=-1,t=null;
 function step(){if(k>=0)it[k].classList.remove('on');k=(k+1)%it.length;it[k].classList.add('on','seen');}
 if(reduce){it.forEach(function(e){e.classList.add('seen')})}
 else if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){if(!t){step();t=setInterval(step,2600)}}else if(t){clearInterval(t);t=null}})},{threshold:.35}).observe(g)}
 else{it.forEach(function(e){e.classList.add('seen')})}
 it.forEach(function(e,i){e.addEventListener('mouseenter',function(){if(t){clearInterval(t);t=null}if(k>=0)it[k].classList.remove('on');k=i;e.classList.add('on','seen')})});
}
var tb=root.querySelector('.ig-wt');
if(tb){var bs=[].slice.call(tb.querySelectorAll('.ig-tb')),ps=[].slice.call(tb.querySelectorAll('.ig-tp')),cur=0,tm=null,DUR=8000,vis=false;
 tb.style.setProperty('--tt',DUR/1000+'s');
 function show(i){cur=i;bs.forEach(function(b,j){b.setAttribute('aria-selected',j===i?'true':'false')});ps.forEach(function(p,j){p.classList.toggle('on',j===i)});
  var b=bs[i];b.querySelector('.ig-tb__p').offsetWidth;}
 function restart(){var p=bs[cur].querySelector('.ig-tb__p');bs[cur].setAttribute('aria-selected','false');p.offsetWidth;bs[cur].setAttribute('aria-selected','true')}
 function go(){clearTimeout(tm);if(reduce||tb.classList.contains('held')||!vis)return;tm=setTimeout(function(){show((cur+1)%bs.length);go()},DUR)}
 bs.forEach(function(b,i){b.addEventListener('click',function(){tb.classList.add('held');clearTimeout(tm);show(i)});
  b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();var n=(cur+d+bs.length)%bs.length;tb.classList.add('held');show(n);bs[n].focus()}})});
 if(reduce)tb.classList.add('held');
 if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){vis=e.isIntersecting;if(vis){restart();go()}else clearTimeout(tm)})},{threshold:.3}).observe(tb)}
}
})();
/* v241: MCP scroll journey */
(function(){
var root=document.getElementById('p-integrations');if(!root)return;
var jr=root.querySelector('.ig-jr');if(!jr)return;
var st=[].slice.call(jr.querySelectorAll('.ig-js')),sg=[].slice.call(jr.querySelectorAll('.ig-jg li')),vw=[].slice.call(jr.querySelectorAll('.ig-jv')),cur=-1;
function set(i){if(i===cur)return;cur=i;[st,sg,vw].forEach(function(a){a.forEach(function(e,j){e.classList.toggle('on',j===i)})});
 var v=vw[i];v.classList.remove('seen');void v.offsetWidth;v.classList.add('seen')}
var mq=matchMedia('(max-width:860px)');
if('IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)set(+e.target.dataset.j)})},{rootMargin:'-45% 0px -45% 0px'});
 var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&e.intersectionRatio>.6)set(+e.target.dataset.j)})},{root:jr.querySelector('.ig-jss'),threshold:[.6]});
 st.forEach(function(e){(mq.matches?io2:io).observe(e)});
}
sg.forEach(function(e,i){e.addEventListener('click',function(){set(i)})});
set(0);
})();
