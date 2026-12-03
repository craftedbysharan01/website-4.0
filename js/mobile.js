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
