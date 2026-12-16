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
/* v596: hero estimator. Services drive the price, users never do. */
(function(){var r=document.getElementById('pzr'),est=document.getElementById('pzest');if(!r||!est)return;
var n=document.getElementById('pzn'),pl=document.getElementById('pzp'),t=document.getElementById('pzt'),u=document.getElementById('pzu'),tiles=[].slice.call(est.querySelectorAll('.pz-est__s i'));
function annual(){var b=document.querySelector('.pz-tg button[data-bill="a"]');return !b||b.getAttribute('aria-pressed')==='true'}
function upd(){var k=+r.value,a=annual(),plan,price;
 if(k<=1){plan='Free';price='$0';}else if(k<=2){plan='Starter';price='$'+(k*(a?20:25));}else if(k<=5){plan='Growth';price='$'+(k*(a?199:249)).toLocaleString('en-US');}else{plan='Enterprise';price='Custom';}
 n.textContent=k;if(pl)pl.textContent=plan;var bd=document.getElementById('pzbd');if(bd)bd.textContent=plan==='Free'?'1 repo, no credit card':plan==='Enterprise'?'6+ repos, priced with our team':(k+' repos × $'+(plan==='Starter'?(a?20:25):(a?199:249))+' per repo');var ct=document.getElementById('pzcta');if(ct)ct.textContent=plan==='Free'?'Start Building':plan==='Enterprise'?'Talk to Sales':'Get Started';est.setAttribute('data-plan',plan.toLowerCase());t.textContent=price;
 u.textContent=plan==='Free'?'free forever':plan==='Enterprise'?'volume pricing, annual contract':('/ month, '+(a?'billed annually':'billed monthly'));
 var us=document.getElementById('pzus'),ud=document.getElementById('pzud');if(us){us.textContent=plan==='Free'?'Up to 3 users':plan==='Starter'?'Up to 10 users':'Unlimited users';ud.textContent=plan==='Free'?'On the Free plan':plan==='Starter'?'On the Starter plan':'Everyone on your team, at no extra cost'}
 r.style.setProperty('--p',((k-1)/9*100)+'%');
 tiles.forEach(function(el,i){el.classList.toggle('on',i<k)});
 document.querySelectorAll('.pz-cards .pz-card').forEach(function(c){var h=c.querySelector('h3,h2,.pz-cn');c.classList.toggle('is-rec',!!h&&h.textContent.trim().indexOf(plan)===0)});}
r.addEventListener('input',upd);est.querySelectorAll('.pz-est__b').forEach(function(b){b.addEventListener('click',function(){r.value=Math.max(1,Math.min(10,+r.value+(+b.dataset.d)));upd()})});
document.querySelectorAll('.pz-tg button').forEach(function(b){b.addEventListener('click',function(){setTimeout(upd,0)})});
upd();})();
