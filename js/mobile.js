/* m2 (2026-12-03): phone behaviours */
(function(){var mq=matchMedia('(max-width:760px)');
/* footer groups fold on phones */
document.querySelectorAll('footer .fgrp>.mono').forEach(function(h){h.setAttribute('role','button');h.setAttribute('tabindex','0');function t(){if(mq.matches)h.parentNode.classList.toggle('open')}h.addEventListener('click',t);h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}})});
/* run strip: follow the active step, show progress */
var sc=document.querySelector('.flow-scroll'),notes=[].slice.call(document.querySelectorAll('#notes .note'));if(!sc||!notes.length)return;
var sw=document.createElement('div');sw.className='swipe';sw.innerHTML='<span>Swipe</span><i><b></b></i><span class="n">01 / 0'+notes.length+'</span>';sc.parentNode.insertBefore(sw,sc.nextSibling);
var bar=sw.querySelector('b'),num=sw.querySelector('.n'),touched=0;
function prog(){var m=sc.scrollWidth-sc.clientWidth;var p=m>0?sc.scrollLeft/m:0;bar.style.transform='translateX('+(p*400)+'%)'}
sc.addEventListener('scroll',prog,{passive:true});['touchstart','pointerdown','wheel'].forEach(function(ev){sc.addEventListener(ev,function(){touched=Date.now()},{passive:true})});
new MutationObserver(function(){if(!mq.matches)return;var i=notes.findIndex(function(n){return n.classList.contains('act')});if(i<0)return;num.textContent='0'+(i+1)+' / 0'+notes.length;if(Date.now()-touched<6000)return;var r=sc.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var x=notes[i].offsetLeft-20;sc.scrollTo({left:Math.max(0,x),behavior:'smooth'})}).observe(document.getElementById('notes'),{subtree:true,attributes:true,attributeFilter:['class']});
prog();})();
/* m2: keep the active operating-model tab in view on phones */
(function(){var strip=document.querySelector('#om .omx-tabs');if(!strip)return;var mq=matchMedia('(max-width:760px)');
new MutationObserver(function(){if(!mq.matches)return;var b=strip.querySelector('button.on');if(!b)return;strip.scrollTo({left:b.offsetLeft-20,behavior:'smooth'})}).observe(strip,{subtree:true,attributes:true,attributeFilter:['class']})})();
/* m2 round 2: platform list opens one item at a time, and the open item carries the product card */
(function(){var root=document.getElementById('pfa');if(!root)return;var stage=root.querySelector('.stage');var mq=matchMedia('(max-width:760px)');var home=stage.parentNode,next=stage.nextSibling;
function place(){if(mq.matches){var on=root.querySelector('.pt.on');if(on&&on.nextSibling!==stage){on.parentNode.insertBefore(stage,on.nextSibling);dispatchEvent(new Event('resize'))}}else if(stage.parentNode!==home){home.insertBefore(stage,next);dispatchEvent(new Event('resize'))}}
root.querySelectorAll('.pt').forEach(function(t){t.addEventListener('click',function(){setTimeout(place,0)})});
mq.addEventListener('change',place);place();})();
/* m2 round 2: run steps light up in turn while in view */
(function(){var n=[].slice.call(document.querySelectorAll('#notes .note'));if(!n.length)return;var mq=matchMedia('(max-width:760px)'),i=-1,t=null,red=matchMedia('(prefers-reduced-motion: reduce)').matches;
function step(){i=(i+1)%n.length;n.forEach(function(x,k){x.classList.toggle('mact',k===i)})}
if(red){n.forEach(function(x){x.classList.add('mact')});return}
new IntersectionObserver(function(e){if(e[0].isIntersecting&&mq.matches){if(!t){step();t=setInterval(step,1800)}}else{clearInterval(t);t=null}},{threshold:.4}).observe(document.getElementById('notes'));})();
