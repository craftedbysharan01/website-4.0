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
