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
})();
