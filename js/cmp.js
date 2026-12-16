/* Compare pages: reveal on scroll. */
(function(){
var root=document.querySelector('main.cp');if(!root)return;
var els=Array.prototype.slice.call(root.querySelectorAll('.cp-rv'));
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05}):null;
els.forEach(function(el){io?io.observe(el):el.classList.add('in')});
})();
/* v395: versus table header gets its band only while it is stuck to the top */
(function(){var hs=[].slice.call(document.querySelectorAll('.cp-vt__h'));if(!hs.length)return;var tk=false;
function upd(){tk=false;hs.forEach(function(h){var t=parseFloat(getComputedStyle(h).top)||0,r=h.getBoundingClientRect(),p=h.parentNode.getBoundingClientRect();h.classList.toggle('is-stuck',r.top<=t+1&&p.top<t-1&&getComputedStyle(h).position==='sticky')})}
addEventListener('scroll',function(){if(!tk){tk=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);upd()})();
/* v400: Why-it-compounds line drawings draw in once */
(function(){[].forEach.call(document.querySelectorAll('main.cp .cp-xw'),function(l){[].forEach.call(l.querySelectorAll('.xw-a *'),function(e){try{e.style.setProperty('--l',Math.ceil(e.getTotalLength()))}catch(x){}});
if(!('IntersectionObserver' in window)){l.classList.remove('is-wait');return}
var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){l.classList.remove('is-wait');o.disconnect()}},{threshold:.3});o.observe(l)})})();
