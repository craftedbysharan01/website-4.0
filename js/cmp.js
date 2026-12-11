/* Compare pages: reveal on scroll. */
(function(){
var root=document.querySelector('main.cp');if(!root)return;
var els=Array.prototype.slice.call(root.querySelectorAll('.cp-rv'));
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05}):null;
els.forEach(function(el){io?io.observe(el):el.classList.add('in')});
})();
