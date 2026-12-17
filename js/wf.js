/* Workflows library: reveals, definition reveal, hero search and shelf, library filters */
(function(){
var root=document.getElementById('p-workflows');if(!root)return;
var $=function(s,c){return (c||root).querySelector(s)},$$=function(s,c){return [].slice.call((c||root).querySelectorAll(s))};
var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08}):null;
$$('.wf-rv').forEach(function(el){io?io.observe(el):el.classList.add('in')});
/* definition: words darken as the paragraph scrolls through the viewport */
var dp=$('.wf-def__p');
if(dp&&!reduce){dp.innerHTML=dp.textContent.trim().split(/\s+/).map(function(w){return '<span class="w">'+w+'</span>'}).join(' ');
 var ws=$$('.w',dp),tick=false;
 var upd=function(){tick=false;var r=dp.getBoundingClientRect(),vh=innerHeight,p=(vh*.86-r.top)/(r.height+vh*.36);p=Math.max(0,Math.min(1,p));var n=Math.round(p*ws.length);
  ws.forEach(function(w,i){w.classList.toggle('on',i<n)})};
 addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd)}},{passive:true});upd()}
/* detail page: the run card ticks through, the run graph opens one step at a time */
var rc=$('.wf-runc');if(rc){if(io)io.observe(rc);else rc.classList.add('in')}
var nodes=$$('.wf-node'),pans=$$('.wf-pan'),gi=0,held=false,gt=null,gseen=false;
function step(i){gi=i;nodes.forEach(function(n,k){n.setAttribute('aria-selected',k===i?'true':'false');n.classList.toggle('done',k<i)});pans.forEach(function(p,k){p.classList.toggle('on',k===i)});
 var n=nodes[i],tr=n.parentNode;if(tr.scrollWidth>tr.clientWidth)tr.scrollTo({left:n.offsetLeft-tr.clientWidth/2+n.offsetWidth/2,behavior:'smooth'})}
if(nodes.length){nodes.forEach(function(n,i){n.addEventListener('click',function(){held=true;clearInterval(gt);step(i)});
  n.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;e.preventDefault();held=true;clearInterval(gt);var k=(i+d+nodes.length)%nodes.length;step(k);nodes[k].focus()})});
 var g=$('.wf-graph');
 if(g&&'IntersectionObserver' in window&&!reduce)new IntersectionObserver(function(es){es.forEach(function(e){clearInterval(gt);if(e.isIntersecting&&!held)gt=setInterval(function(){if(!document.hidden)step((gi+1)%nodes.length)},4200)})},{threshold:.4}).observe(g)}
/* build your own: line drawings draw in when the row enters view (same as Platform "Why it compounds") */
var xw=$('.wf-xw');
if(xw&&'IntersectionObserver' in window&&!reduce){$$('.xw-a *',xw).forEach(function(e){try{e.style.setProperty('--l',Math.ceil(e.getTotalLength()+2))}catch(_){}});xw.classList.add('is-wait');
 new IntersectionObserver(function(en,o){if(en[0].isIntersecting){xw.classList.remove('is-wait');o.disconnect()}},{threshold:.3}).observe(xw)}
/* library filters */
var q=$('#lq'),r=$('#lr'),t=$('#lt'),w=$('#lw'),tabs=$$('#ls button'),msg=$('#lm'),clr=$('#lx'),empty=$('#le'),cards=$$('.wf-card'),grps=$$('.wf-grp'),sol='';
if(!q)return;
function has(list,v){return (','+list+',').indexOf(','+v+',')>-1}
function apply(){
 var qs=q.value.trim().toLowerCase(),rv=r.value,tv=t.value,wv=w.value,n=0,any=!!(qs||sol||rv||tv||wv); [r,t,w].forEach(function(s){s.parentNode.classList.toggle("is-on",!!s.value)});
 cards.forEach(function(c){var d=c.dataset,on=(!qs||d.q.indexOf(qs)>-1)&&(!sol||d.sol===sol)&&(!rv||has(d.role,rv))&&(!tv||d.start===tv)&&(!wv||has(d.tools,wv));
  if(on){n++;if(c.classList.contains('off')){c.classList.remove('pop');void c.offsetWidth;c.classList.add('pop')}}
  c.classList.toggle('off',!on)});
 grps.forEach(function(g){g.hidden=!g.querySelector('.wf-card:not(.off)')});
 tabs.forEach(function(b){b.setAttribute('aria-selected',b.dataset.s===sol?'true':'false')});
 msg.textContent=n===0?'No matches':any?'Showing matching workflows':'Showing all workflows';
 clr.hidden=!any;empty.hidden=n!==0}
function go(){var lib=$('#lib');if(lib)window.scrollTo({top:lib.getBoundingClientRect().top+pageYOffset,behavior:reduce?'auto':'smooth'})}
[q,r,t,w].forEach(function(el){el.addEventListener('input',apply);el.addEventListener('change',apply)});
tabs.forEach(function(b){b.addEventListener('click',function(){sol=b.dataset.s;apply()})});
clr.addEventListener('click',function(){q.value='';r.value='';t.value='';w.value='';sol='';apply()});
/* hero: the search bar, solution chips and shelf tiles all open the library */
var hf=$('#wf-find'),hq=$('#wf-hq');
if(hf)hf.addEventListener('submit',function(e){e.preventDefault();q.value=hq.value;apply();go()});
$$('#wf-chips button').forEach(function(b){b.addEventListener('click',function(){q.value='';hq.value='';sol=b.dataset.s;apply();go()})});
$$('.wf-tile[data-pick]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();q.value=a.dataset.pick;r.value='';t.value='';w.value='';sol='';apply();go()})});
apply();
})();
/* detail page, Make it yours: settings switch the Workflow Studio window; auto-advance while in view until clicked */
(function(){var r=document.getElementById('p-workflows');if(!r)return;[].forEach.call(r.querySelectorAll('.wf-tune__x'),function(x){var tn=[].slice.call(x.querySelectorAll('.wf-tn')),sp=[].slice.call(x.querySelectorAll('.wf-st__p'));if(!tn.length)return;
var cur=0,held=false,tm=null,red=matchMedia('(prefers-reduced-motion:reduce)').matches;
function go(i){cur=i;tn.forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');b.tabIndex=k===i?0:-1});sp.forEach(function(p,k){p.classList.toggle('on',k===i)})}
function hold(){held=true;clearInterval(tm);x.classList.remove('is-auto')}
tn.forEach(function(b,i){b.addEventListener('click',function(){hold();go(i)});
 b.addEventListener('keydown',function(e){var d=e.key==='ArrowDown'||e.key==='ArrowRight'?1:e.key==='ArrowUp'||e.key==='ArrowLeft'?-1:0;if(!d)return;e.preventDefault();hold();var k=(i+d+tn.length)%tn.length;go(k);tn[k].focus()})});
go(0);
if('IntersectionObserver' in window&&!red)new IntersectionObserver(function(es){es.forEach(function(e){clearInterval(tm);x.classList.toggle('is-auto',e.isIntersecting&&!held);if(e.isIntersecting&&!held)tm=setInterval(function(){if(!document.hidden)go((cur+1)%tn.length)},5200)})},{threshold:.35}).observe(x)})})();
