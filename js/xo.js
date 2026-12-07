/* Platform "Do it once": step list drives one product panel, auto-advances while in view */
(function(){var r=document.querySelector('.xo');if(!r)return;
var S=[].slice.call(r.querySelectorAll('.xo-s')),V=[].slice.call(r.querySelectorAll('.xo-v')),cur=0,t=null,vis=false,hold=false,D=5000;
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function show(i){cur=i;S.forEach(function(s,k){s.classList.toggle('is-on',k===i);s.querySelector('button').setAttribute('aria-pressed',k===i)});V.forEach(function(v,k){v.classList.toggle('is-on',k===i)});r.style.setProperty('--d',D+'ms');tick()}
function tick(){clearTimeout(t);r.classList.remove('is-run');void r.offsetWidth;if(!vis||hold||reduce)return;r.classList.add('is-run');t=setTimeout(function(){show((cur+1)%S.length)},D)}
S.forEach(function(s,i){s.querySelector('button').addEventListener('click',function(){show(i)})});
r.addEventListener('mouseenter',function(){hold=true;tick()});r.addEventListener('mouseleave',function(){hold=false;tick()});
new IntersectionObserver(function(e){vis=e[0].isIntersecting;tick()},{threshold:.35}).observe(r);
show(0)})();
