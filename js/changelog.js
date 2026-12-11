/* Changelog: reveal on scroll, category tabs and search. */
(function(){
var root=document.getElementById('p-gloss');if(!root||!root.classList.contains('clg'))return;
function $$(s){return Array.prototype.slice.call(root.querySelectorAll(s))}
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05}):null;
$$('.gx-rv').forEach(function(el){io?io.observe(el):el.classList.add('in')});
var tabs=$$('#ct button'),q=document.getElementById('cq'),items=$$('.cl-i'),rows=$$('.cl-e'),eras=$$('.cl-era'),empty=document.getElementById('ce'),cat='all';
function vis(p,sel){return Array.prototype.some.call(p.querySelectorAll(sel),function(x){return !x.hidden})}
function apply(){var s=(q.value||'').trim().toLowerCase(),n=0;
items.forEach(function(el){var ok=(cat==='all'||el.getAttribute('data-cat')===cat)&&(!s||el.textContent.toLowerCase().indexOf(s)>-1);el.hidden=!ok;if(ok)n++});
rows.forEach(function(r){r.hidden=!vis(r,'.cl-i');if(!r.hidden)r.classList.add('in')});
eras.forEach(function(e){e.hidden=!vis(e,'.cl-e')});
empty.hidden=n>0}
tabs.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');tabs.forEach(function(t){t.setAttribute('aria-selected',t===b?'true':'false')});apply()})});
q.addEventListener('input',apply);
})();
