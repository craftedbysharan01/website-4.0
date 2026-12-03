/* Phone homepage behaviours. Everything here acts only on <main id="m"> and the
   footer below 761px; the desktop page is untouched. */
(function(){
var mq=matchMedia('(max-width:760px)'),reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var m=document.getElementById('m');

/* footer groups fold on phones */
document.querySelectorAll('footer .fgrp>.mono').forEach(function(h){h.setAttribute('role','button');h.setAttribute('tabindex','0');h.setAttribute('aria-expanded','false');
function t(){if(!mq.matches)return;var o=h.parentNode.classList.toggle('open');h.setAttribute('aria-expanded',o)}
h.addEventListener('click',t);h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}})});

if(!m)return;
m.classList.add('js');

/* prompts: example chips fill the hero box; Enter submits */
var pin=document.getElementById('m-pin');
m.querySelectorAll('.m-chip').forEach(function(c){c.addEventListener('click',function(){pin.value=c.dataset.p;pin.focus()})});
m.querySelectorAll('.m-prompt textarea').forEach(function(t){t.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();t.form.requestSubmit()}})});
m.querySelectorAll('.m-prompt').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var s=document.getElementById('m-start');s.scrollIntoView({behavior:reduce?'auto':'smooth'})})});

/* film: same action as the desktop play button */
var fb=m.querySelector('.m-film__frame'),dp=document.querySelector('#film .play');if(fb&&dp)fb.addEventListener('click',function(){dp.click()});

/* platform: one component open at a time, product card scaled to the screen */
var accs=[].slice.call(m.querySelectorAll('.m-acc'));
function fit(){m.querySelectorAll('.m-px').forEach(function(p){var w=p.clientWidth;if(w)p.style.setProperty('--ps',Math.min(1,w/430).toFixed(3))})}
accs.forEach(function(a){var b=a.querySelector('button'),p=a.querySelector('.m-acc__p');b.addEventListener('click',function(){var open=a.classList.contains('is-open');accs.forEach(function(x){x.classList.remove('is-open');x.querySelector('button').setAttribute('aria-expanded','false');x.querySelector('.m-acc__p').hidden=true});if(!open){a.classList.add('is-open');b.setAttribute('aria-expanded','true');p.hidden=false;fit();var r=a.getBoundingClientRect();if(r.top<70)window.scrollBy({top:r.top-80,behavior:reduce?'auto':'smooth'})}})});
fit();addEventListener('resize',fit);

/* templates: mirror the desktop library (same data), laid out two by two */
var dtabs=document.getElementById('tgf'),dgrid=document.getElementById('tgg'),mt=document.getElementById('m-tgf'),mg=document.getElementById('m-tgg');
function cards(){if(!dgrid)return;mg.innerHTML='';dgrid.querySelectorAll('.tcard').forEach(function(c){var li=document.createElement('li'),a=document.createElement('a');a.className='m-tc rv in';a.href=c.getAttribute('href')||'#';
 var ic=c.querySelector('.tico'),h=c.querySelector('h3'),p=c.querySelector('p'),tools=c.querySelectorAll('.ttools b');
 a.innerHTML='<span class="m-tc__ic" aria-hidden="true">'+(ic?ic.innerHTML:'')+'</span><b>'+(h?h.textContent:'')+'</b><p>'+(p?p.textContent:'')+'</p><span class="m-tc__tools" aria-hidden="true">'+[].map.call(tools,function(t){return '<b>'+t.innerHTML+'</b>'}).join('')+'</span>';
 li.appendChild(a);mg.appendChild(li)})}
function tabs(){if(!dtabs)return;mt.innerHTML='';dtabs.querySelectorAll('button').forEach(function(d,i){var b=document.createElement('button');b.type='button';b.setAttribute('role','tab');var on=d.getAttribute('aria-selected')==='true'||d.classList.contains('on');b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;var em=d.querySelector('em');b.textContent=(em?d.textContent.replace(em.textContent,''):d.textContent).trim();
 b.addEventListener('click',function(){want=i;d.click()});
 b.addEventListener('keydown',function(e){var all=[].slice.call(mt.children),k=all.indexOf(b);if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();all[(k+(e.key==='ArrowRight'?1:-1)+all.length)%all.length].click()}});
 mt.appendChild(b)})}
var want=-1,deb;
function sync(){tabs();cards();if(want>-1){var b=mt.children[want];if(b){b.setAttribute('aria-selected','true');[].forEach.call(mt.children,function(x){if(x!==b){x.setAttribute('aria-selected','false');x.tabIndex=-1}});b.tabIndex=0;b.focus({preventScroll:true});b.scrollIntoView({inline:'nearest',block:'nearest'})}}}
if(dgrid){new MutationObserver(function(){clearTimeout(deb);deb=setTimeout(sync,60)}).observe(dgrid,{childList:true});if(dgrid.children.length)sync()}

/* statement: words light up as it scrolls through */
var s=document.getElementById('m-def');
if(s&&!reduce&&'IntersectionObserver' in window){s.innerHTML=s.textContent.trim().split(/\s+/).map(function(w){return '<span class="w">'+w+'</span>'}).join(' ');s.classList.add('js');var ws=[].slice.call(s.querySelectorAll('.w'));
 function upd(){var r=s.getBoundingClientRect(),vh=innerHeight,p=(vh*.85-r.top)/(r.height+vh*.35);p=Math.max(0,Math.min(1,p));var n=Math.round(p*ws.length);ws.forEach(function(w,i){w.classList.toggle('on',i<n)})}
 var ticking=false;new IntersectionObserver(function(e){if(e[0].isIntersecting){if(!ticking){ticking=true;(function loop(){upd();if(ticking)requestAnimationFrame(loop)})()}}else ticking=false}).observe(s);upd()}

/* gentle reveal for cards as they enter */
if(!reduce&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
 m.querySelectorAll('.m-vp li,.m-om__step,.m-int__tiles,.m-door,.m-ent__g li,.m-stat,.m-essays li').forEach(function(el){el.classList.add('rv');io.observe(el)})}
else m.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')});
})();
