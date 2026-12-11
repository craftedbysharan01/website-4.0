/* Pricing: reveal on scroll, billing toggle, plan picker for the comparison table on phones. FAQ is handled by the site script. */
(function(){
var root=document.getElementById('p-gloss');if(!root||!root.classList.contains('prc'))return;
function $$(s){return Array.prototype.slice.call(root.querySelectorAll(s))}
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05}):null;
$$('.gx-rv').forEach(function(el){io?io.observe(el):el.classList.add('in')});
var tg=$$('.pz-tg button'),sw=$$('[data-m]');
tg.forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-bill');
tg.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
sw.forEach(function(e){e.textContent=e.getAttribute(k==='m'?'data-m':'data-a')})})});
var t=root.querySelector('.pz-tbl[data-show]'),pk=$$('.pz-pick button');
pk.forEach(function(b){b.addEventListener('click',function(){t.setAttribute('data-show',b.getAttribute('data-p'));pk.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
})();
/* AI credits: steps drive one record, like the ticket journey on Platform */
(function(){var list=document.getElementById('crs'),rec=document.getElementById('crr');if(!list||!rec)return;
var steps=[].slice.call(list.querySelectorAll('.x-step')),st=document.getElementById('crst'),cur=-1,phone=matchMedia('(max-width:760px)');
var L=['Unit','Included','Extra','Cloud'];
function set(i){if(i===cur)return;cur=i;steps.forEach(function(s,k){s.classList.toggle('is-on',k===i)});
[].forEach.call(rec.querySelectorAll('.x-st,.x-sg li'),function(e){var k=[].indexOf.call(e.parentNode.children,e);e.classList.toggle('is-on',k===i);e.classList.toggle('is-done',k<i)});
if(st)st.textContent=L[i]}
set(0);
var t=null;function pick(){t=null;var best=0,d=1e9;
if(phone.matches){var m=list.getBoundingClientRect(),c=m.left+m.width/2;steps.forEach(function(s,k){var r=s.getBoundingClientRect(),x=Math.abs((r.left+r.right)/2-c);if(x<d){d=x;best=k}})}
else{var mid=innerHeight*.5;steps.forEach(function(s,k){var r=s.getBoundingClientRect(),x=Math.abs((r.top+r.bottom)/2-mid);if(x<d){d=x;best=k}})}
set(best)}
function q(){if(!t)t=requestAnimationFrame(pick)}
addEventListener('scroll',q,{passive:true});list.addEventListener('scroll',q,{passive:true});addEventListener('resize',q);pick();
})();
/* momentum: line drawings draw in once, like Platform "Why it compounds" */
(function(){var l=document.querySelector('#p-gloss.prc .pz-xw');if(!l)return;
[].forEach.call(l.querySelectorAll('.xw-a *'),function(e){try{e.style.setProperty('--l',Math.ceil(e.getTotalLength()))}catch(x){}});
if(!('IntersectionObserver' in window)){l.classList.remove('is-wait');return}
var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){l.classList.remove('is-wait');o.disconnect()}},{threshold:.3});o.observe(l)})();
