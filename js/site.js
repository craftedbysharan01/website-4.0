/* Shared behaviour for the inner pages: nav, FAQ, reveals. */
(function(){
var $$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* nav: placeholder links stay put, menus open on hover and focus */
$$('#nav a[href="#"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault()})});
$$('#nav .mi').forEach(function(m){var t=m.querySelector('.top');function set(v){t.setAttribute('aria-expanded',v)}
  m.addEventListener('mouseenter',function(){set(true)});m.addEventListener('mouseleave',function(){set(false)});
  m.addEventListener('focusin',function(){set(true)});m.addEventListener('focusout',function(e){if(!m.contains(e.relatedTarget))set(false)});
  m.addEventListener('keydown',function(e){if(e.key==='Escape'){set(false);t.focus();m.classList.add('shut');setTimeout(function(){m.classList.remove('shut')},400)}})});
var nav=document.getElementById('nav'),darks=$$('.hero,.x-dg,.dark,.close,.pg-hero,.x-dark,.rvx,.x-dk'),lastY=scrollY;
function onS(){var y=scrollY;nav.classList.toggle('scrolled',y>24);
  nav.classList.toggle('ondark',darks.some(function(d){var r=d.getBoundingClientRect();return r.top<=30&&r.bottom>30}));
  if(y>lastY+6&&y>400)nav.classList.add('away');else if(y<lastY-6||y<=400)nav.classList.remove('away');lastY=y}
onS();addEventListener('scroll',onS,{passive:true});

/* FAQ: one answer open at a time */
$$('.q').forEach(function(q){var b=q.querySelector('button'),a=q.querySelector('.a');if(!b||!a)return;
  var id='qa'+Math.random().toString(36).slice(2,8);a.id=id;b.setAttribute('aria-controls',id);
  b.addEventListener('click',function(){var open=!q.classList.contains('open');
    $$('.q.open',q.parentNode).forEach(function(o){if(o!==q)toggle(o,false)});toggle(q,open)})});
function toggle(q,open){var b=q.querySelector('button'),a=q.querySelector('.a');q.classList.toggle('open',open);b.setAttribute('aria-expanded',open);
  if(window.gsap&&!reduce)gsap.to(a,{height:open?'auto':0,duration:.45,ease:'power3.inOut'});else a.style.height=open?'auto':'0'}

/* reveals */
if(!window.gsap||reduce){$$('.rv').forEach(function(e){e.style.opacity=1});return}
gsap.registerPlugin(ScrollTrigger);
$$('.rv').forEach(function(el){gsap.fromTo(el,{y:28,opacity:0,filter:'blur(10px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.9,ease:'power3.out',clearProps:'filter,transform',scrollTrigger:{trigger:el,start:'top 90%',once:true}})});
var bg=document.querySelector('.pg-hero .bg');if(bg)gsap.to(bg,{yPercent:12,ease:'none',scrollTrigger:{trigger:'.pg-hero',start:'top top',end:'bottom top',scrub:true}});
addEventListener('load',function(){ScrollTrigger.refresh()});
})();
