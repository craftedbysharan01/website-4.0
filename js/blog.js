/* Blog listing filters and article table of contents. */
(function(){
var root=document.getElementById('p-blog');if(!root)return;
function $$(s,c){return Array.prototype.slice.call((c||root).querySelectorAll(s))}
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08}):null;
$$('.bl-rv').forEach(function(el){io?io.observe(el):el.classList.add('in')});

var grid=document.getElementById('bg');
if(grid){
 var cards=$$('.bl-card',grid),pills=$$('#bp button'),q=document.getElementById('bq'),aud=document.getElementById('ba'),more=document.getElementById('bm'),empty=document.getElementById('be'),cat='',PAGE=9,shown=PAGE;
 function apply(){
  var t=q.value.trim().toLowerCase(),a=aud.value,n=0,total=0;
  cards.forEach(function(c){
   var ok=(!cat||c.dataset.cat===cat)&&(!a||c.dataset.aud===a)&&(!t||c.dataset.q.indexOf(t)>-1);
   if(ok)total++;
   c.hidden=!(ok&&n<shown);if(ok&&n<shown)n++;
  });
  more.hidden=total<=shown;empty.hidden=total>0;
 }
 function setCat(c){cat=c;shown=PAGE;pills.forEach(function(b){b.setAttribute('aria-selected',b.dataset.c===c?'true':'false')});apply()}
 pills.forEach(function(b){b.addEventListener('click',function(){setCat(b.dataset.c)})});
 q.addEventListener('input',function(){shown=PAGE;apply()});
 aud.addEventListener('change',function(){shown=PAGE;apply()});
 more.addEventListener('click',function(){shown+=PAGE;apply()});
 document.getElementById('bx').addEventListener('click',function(){q.value='';aud.value='';setCat('')});
 $$('a[data-c][href="#all"]').forEach(function(a){a.addEventListener('click',function(){q.value='';aud.value='';setCat(a.dataset.c)})});
 apply();
}

var links=$$('.bl-toc a');
var ag=document.querySelector('.bl-ag');function tx(){if(ag)ag.style.setProperty('--tx',Math.round(ag.getBoundingClientRect().left+parseFloat(getComputedStyle(ag).paddingLeft))+'px')}tx();window.addEventListener('resize',tx);
if(links.length&&'IntersectionObserver' in window){
 var secs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});
 function mark(){var y=window.innerHeight*.35,cur=0;secs.forEach(function(s,i){if(s.getBoundingClientRect().top<=y)cur=i});links.forEach(function(a,i){a.classList.toggle('on',i===cur)});var m=document.querySelector('.bl-toc__m');if(m){var l=links[cur];m.style.transform='translateY('+(l.offsetTop+Math.round(parseFloat(getComputedStyle(l).paddingTop))+9)+'px)'}}
 window.addEventListener('scroll',mark,{passive:true});mark();
}
})();
