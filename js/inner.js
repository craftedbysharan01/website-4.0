/* Inner pages v3: platform board, statement reveal, ticket journey, loop. */
(function(){
var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,phone=matchMedia('(max-width:760px)');
var hasG=!!window.gsap&&!reduce;
if(hasG&&window.ScrollTrigger)gsap.registerPlugin(ScrollTrigger);

/* which card of a horizontal snap strip is in view */
function strip(el,items,cb){var t=null;el.addEventListener('scroll',function(){if(t)return;t=requestAnimationFrame(function(){t=null;
  var x=el.scrollLeft+el.clientWidth*.3,best=0;items.forEach(function(it,i){if(it.offsetLeft-el.offsetLeft<=x)best=i});cb(best)})},{passive:true})}
function slideTo(el,item){el.scrollTo({left:item.offsetLeft-el.offsetLeft-(parseFloat(getComputedStyle(el).paddingLeft)||0),behavior:reduce?'auto':'smooth'})}
function inView(el,cb,th){if(!('IntersectionObserver' in window)){cb(true);return}new IntersectionObserver(function(e){cb(e[0].isIntersecting)},{threshold:th||.3}).observe(el)}

/* hero intro */
if(hasG){gsap.from('.pg-hero__t>*',{y:26,opacity:0,duration:.9,ease:'power3.out',stagger:.08,delay:.1,clearProps:'transform,opacity'});
  var hp=document.querySelector('.pg-hero>.x-ph');if(hp&&window.ScrollTrigger)gsap.fromTo(hp,{scale:1.12},{scale:1,yPercent:8,ease:'none',scrollTrigger:{trigger:'.pg-hero',start:'top top',end:'bottom top',scrub:true}});
  gsap.utils.toArray('.x-rise').forEach(function(el){gsap.fromTo(el,{y:60,opacity:0},{y:0,opacity:1,duration:1.1,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 92%',once:true}})});
  gsap.utils.toArray('.pg-sec.dark>.x-ph').forEach(function(el){gsap.fromTo(el,{yPercent:-8,scale:1.15},{yPercent:8,scale:1.15,ease:'none',scrollTrigger:{trigger:el.parentNode,start:'top bottom',end:'bottom top',scrub:true}})});}

/* platform board: tabs on desktop, swipe deck on phones */
(function(){var map=$('#map');if(!map)return;
var tabs=$$('[role=tab]',map),panes=$$('.x-pane',map),deck=$('#panes'),lanes=$('.x-lanes',map),cur=0,auto=null,seen=false,touched=false;
function set(i,opt){opt=opt||{};cur=i;
  tabs.forEach(function(t,k){t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1});
  panes.forEach(function(p,k){p.classList.toggle('is-on',k===i)});
  if(phone.matches){if(!opt.fromScroll)slideTo(deck,panes[i]);lanes.scrollTo({left:tabs[i].offsetLeft-lanes.offsetLeft-20,behavior:reduce?'auto':'smooth'})}
  if(opt.focus)tabs[i].focus()}
function stop(){touched=true;clearInterval(auto);auto=null}
function play(){if(auto||touched||reduce||phone.matches||!seen)return;auto=setInterval(function(){set((cur+1)%tabs.length)},4200)}
tabs.forEach(function(t,i){t.addEventListener('click',function(){stop();set(i)})});
lanes.addEventListener('keydown',function(e){var i=tabs.indexOf(document.activeElement);if(i<0)return;var n=null,k=e.key;
  if(k==='ArrowDown'||k==='ArrowRight')n=(i+1)%tabs.length;else if(k==='ArrowUp'||k==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;else if(k==='Home')n=0;else if(k==='End')n=tabs.length-1;
  if(n!==null){e.preventDefault();stop();set(n,{focus:true})}});
strip(deck,panes,function(i){if(phone.matches&&i!==cur)set(i,{fromScroll:true})});
['pointerenter','focusin','touchstart'].forEach(function(ev){map.addEventListener(ev,function(){clearInterval(auto);auto=null},{passive:true})});
map.addEventListener('pointerleave',play);
inView(map,function(v){seen=v;if(v)play();else{clearInterval(auto);auto=null}},.4);
})();

/* big statements fill in word by word as they are read (Platform overview, "What is" definitions, Plan and specify) */
(function(){if(!hasG||!window.ScrollTrigger)return;if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
[].forEach.call(document.querySelectorAll('#state, .a-defq > p, .ps-def p, .ps-proof__h p, .cp-ans > p, .gx-ab p, .sc-stat > p'),function(st){if(st.dataset.wf)return;st.dataset.wf='1';
(function w(n){[].slice.call(n.childNodes).forEach(function(k){if(k.nodeType===1){w(k);return}if(k.nodeType!==3||!k.textContent.trim())return;var f=document.createDocumentFragment();
k.textContent.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}var sp=document.createElement('span');sp.className='wf';sp.textContent=p;f.appendChild(sp)});n.replaceChild(f,k)})})(st);
st.classList.add('wf-on');
gsap.to(st.querySelectorAll('.wf'),{opacity:1,stagger:.1,ease:'none',scrollTrigger:{trigger:st,start:'top 82%',end:'bottom 52%',scrub:.4}});
});})();

/* ticket journey: steps drive one run record */
(function(){var list=$('#steps'),rec=$('#rec');if(!list||!rec)return;
var steps=$$('.x-step',list),rows=$$('.x-rec__r li',rec),bars=$$('.x-rec__p i',rec),stat=$('#recs'),cur=-1;
var S=['Started','Briefing','Running','Awaiting approval','Delivered','Measured'];
function set(i){if(i===cur)return;cur=i;
  steps.forEach(function(s,k){s.classList.toggle('is-on',k===i)});
  rows.forEach(function(r,k){r.classList.toggle('is-done',k<i);r.classList.toggle('is-on',k===i)});
  bars.forEach(function(b,k){b.classList.toggle('is-done',k<i);b.classList.toggle('is-on',k===i)});
  $$('.x-st,.x-sg li,.x-scap p',rec).forEach(function(e){var k=[].indexOf.call(e.parentNode.children,e);e.classList.toggle('is-on',k===i);e.classList.toggle('is-done',k<i)});
  stat.textContent=S[i];stat.style.color=i===3?'#f0b35c':''}
set(0);
strip(list,steps,function(i){if(phone.matches)set(i)});
var tick=null;function onScroll(){if(tick||phone.matches)return;tick=requestAnimationFrame(function(){tick=null;var mid=innerHeight*.5,best=0,d=1e9;
  steps.forEach(function(s,k){var r=s.getBoundingClientRect(),c=Math.abs((r.top+r.bottom)/2-mid);if(c<d){d=c;best=k}});set(best)})}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
})();

/* loop: the four steps light up in turn */
(function(){var st=$('#stair');if(!st)return;var li=$$('li',st),i=-1,t=null;
if(reduce)return;
function step(){i=(i+1)%li.length;li.forEach(function(x,k){x.classList.toggle('is-on',k===i)})}
inView(st,function(v){if(v){if(!t){step();t=setInterval(step,1900)}}else{clearInterval(t);t=null}},.35);
})();
})();
/* Book a demo popup + contact links, site wide */
(function(){var s=document.createElement('script');s.src='js/demo.js';s.defer=true;document.head.appendChild(s)})();
