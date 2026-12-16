/* m3 (2026-12-04): phone behaviours. Shared by every page; each block checks for its own markup. */
(function(){
var mq=matchMedia('(max-width:760px)'),reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e}
function esc(t){return t.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function visible(node,cb,th){if(!('IntersectionObserver' in window)){cb(true);return}new IntersectionObserver(function(e){cb(e[0].isIntersecting)},{threshold:th||.3}).observe(node)}

/* ---------- menu: a full-screen sheet built from the desktop mega menu ---------- */
(function(){var nav=$('#nav');if(!nav)return;var ul=$('ul',nav),cta=$('.cta',nav)||$('.wrap',nav);if(!ul)return;
 var btn=el('button','pm-btn','<i></i><i></i>');btn.type='button';btn.setAttribute('aria-label','Open menu');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-controls','pm');cta.appendChild(btn);
 var h='';
 $$(':scope>li',ul).forEach(function(li){var top=$('.top',li);
  if(!top){var a=$('a',li);if(a)h+='<div class="pm-g"><a class="pm-h" href="'+a.getAttribute('href')+'">'+esc(a.textContent.trim())+'</a></div>';return}
  var body='';
  $$('.mega .mcol',li).forEach(function(col){var ph=$('.ph',col);if(ph)body+='<span class="pm-l">'+esc(ph.textContent.trim())+'</span>';
   var jobs=$('.mjobs',col);
   if(jobs){body+='<div class="pm-chips">'+$$('a',jobs).map(function(a){return '<a href="'+a.getAttribute('href')+'">'+esc(a.textContent.trim())+'</a>'}).join('')+'</div>';return}
   var rows=$$(':scope>a',col);
   if(rows.length&&rows[0].classList.contains('mr')){body+='<div class="pm-chips">'+rows.map(function(a){return '<a href="'+a.getAttribute('href')+'">'+esc(a.textContent.trim())+'</a>'}).join('')+'</div>';return}
   rows.forEach(function(a){var ic=$('.mic',a),b=$('b',a),s=$$('span',a).filter(function(x){return !x.classList.contains('mic')})[0];
    body+='<a class="pm-it" href="'+a.getAttribute('href')+'">'+(ic?'<span class="mic">'+ic.innerHTML+'</span>':'')+'<b>'+esc(b?b.textContent.trim():a.textContent.trim())+'</b>'+(s?'<small>'+esc(s.textContent.trim())+'</small>':'')+'</a>'})});
  var feat=$('.mega .mfeat',li);
  if(feat){var em=$('.mft b',feat),fb=$('.mft span',feat);if(em&&fb)body='<a class="pm-it" href="'+feat.getAttribute('href')+'"><span class="mic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></span><b>'+esc(em.textContent.trim())+'</b><small>'+esc(fb.textContent.trim())+'</small></a>'+body}
  h+='<div class="pm-g"><button class="pm-h" type="button" aria-expanded="false">'+esc(top.textContent.trim())+'<i></i></button><div class="pm-b"><div class="pm-in"><div>'+body+'</div></div></div></div>'});
 var si=$$('.cta a',nav);
 var m=el('div','pm','<nav class="pm-sc" aria-label="Menu">'+h+'</nav><div class="pm-foot"><a href="'+(si[0]?si[0].getAttribute('href'):'#')+'">Sign in</a><a href="'+(si[1]?si[1].getAttribute('href'):'#')+'">Start free</a></div>');
 m.id='pm';m.setAttribute('role','dialog');m.setAttribute('aria-modal','true');m.setAttribute('aria-label','Menu');document.body.appendChild(m);
 var root=document.documentElement;
 function set(o){root.classList.toggle('pm-open',o);btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu');if(o)$('.pm-sc',m).scrollTop=0}
 btn.addEventListener('click',function(){set(!root.classList.contains('pm-open'))});
 $$('.pm-h',m).forEach(function(b){if(b.tagName!=='BUTTON')return;b.addEventListener('click',function(){var g=b.parentNode,o=!g.classList.contains('open');$$('.pm-g.open',m).forEach(function(x){if(x!==g){x.classList.remove('open');$('.pm-h',x).setAttribute('aria-expanded','false')}});g.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
 m.addEventListener('click',function(e){var a=e.target.closest('a');if(a)set(false)});
 addEventListener('keydown',function(e){if(e.key==='Escape')set(false)});
 mq.addEventListener('change',function(){if(!mq.matches)set(false)});
})();

/* ---------- hero logos: one row that drifts ---------- */
(function(){var t=$('.hero .trust');if(!t||$('.mq',t))return;var kids=[].slice.call(t.children);var row=el('div','mq');kids.forEach(function(k){k.style.opacity='';k.style.filter='';k.style.transform='';row.appendChild(k)});if(window.gsap&&!reduce)row.style.opacity=0;
 kids.forEach(function(k){var c=k.cloneNode(true);c.classList.add('dup');c.setAttribute('aria-hidden','true');row.appendChild(c)});t.appendChild(row)})();

/* ---------- operating model: progress segments and the four-stage track, synced to the desktop timeline ---------- */
(function(){var root=$('#om');if(!root)return;var line=$('.omx-line',root),bar=$('.omx-line i',root),tabs=$$('.omx-tabs button',root),sts=$$('.omx-line .st',root);if(!line||!bar)return;
 var tr=el('div','pm-track','<b></b>'+sts.map(function(s){return '<span>'+esc(s.textContent.trim())+'</span>'}).join(''));line.appendChild(tr);
 var spans=$$('span',tr),POS=sts.map(function(s){return parseFloat(s.style.left)});var seg=[0,POS[1],POS[2],100];
 function sync(){var w=parseFloat(bar.style.width)||0;tr.style.setProperty('--p',Math.min(1,w/100));
  sts.forEach(function(s,k){spans[k].classList.toggle('on',s.classList.contains('on'))});
  tabs.forEach(function(t,k){t.classList.toggle('done',w>=seg[k+1]-.5&&!t.classList.contains('on'))})}
 new MutationObserver(sync).observe(root,{subtree:true,attributes:true,attributeFilter:['style','class']});sync();
 /* restart the fill animation each time a tab turns on */
 new MutationObserver(function(ms){ms.forEach(function(m){var t=m.target;if(t.classList.contains('on')&&m.oldValue&&m.oldValue.indexOf('on')<0){t.style.animation='none';void t.offsetWidth;t.style.animation=''}})}).observe($('.omx-tabs',root),{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});
})();

/* ---------- platform: chip rail + caption + swipe, auto-advancing while in view ---------- */
(function(){var root=$('#pfa');if(!root)return;var stage=$('.stage',root),tabs=$$('.pt',root).sort(function(a,b){return a.dataset.i-b.dataset.i});if(!stage||!tabs.length)return;
 var rail=el('div','pf-rail');rail.setAttribute('role','tablist');rail.setAttribute('aria-label','Platform components');
 tabs.forEach(function(t,i){var mono=$('.mono',t),h=$('h3',t);var b=el('button','','<i class="rnum">'+esc($('.pn',t).textContent)+'</i>'+esc(h.textContent));b.type='button';b.setAttribute('role','tab');b.addEventListener('click',function(){user();t.click()});rail.appendChild(b)});
 var cap=el('div','pf-cap','<span class="mono"></span><h3></h3><p></p><div class="pf-pg">'+tabs.map(function(){return '<i></i>'}).join('')+'</div>');
 root.insertBefore(rail,root.firstChild);stage.parentNode.insertBefore(cap,stage.nextSibling);
 var cur=-1,held=0,vis=false,timer=null;
 function sync(){var i=tabs.findIndex(function(t){return t.classList.contains('on')});if(i<0||i===cur)return;var first=cur<0;cur=i;var t=tabs[i];
  $$('button',rail).forEach(function(b,k){b.classList.toggle('on',k===i);b.setAttribute('aria-selected',k===i)});
  var rb=rail.children[i];if(mq.matches&&!first)rail.scrollTo({left:rb.offsetLeft-20,behavior:'smooth'});
  function fill(){$('.mono',cap).innerHTML=$('.mono',t).innerHTML;$('h3',cap).textContent=$('h3',t).textContent;$('p',cap).textContent=$('p',t).textContent;
   $$('.pf-pg i',cap).forEach(function(x,k){x.className=k<i?'done':(k===i?'on':'')})}
  if(first||reduce){fill()}else{cap.classList.add('sw');setTimeout(function(){fill();cap.classList.remove('sw')},260)}}
 new MutationObserver(sync).observe(root,{subtree:true,attributes:true,attributeFilter:['class']});sync();
 function user(){held=Date.now()+12000;restart()}
 function restart(){clearInterval(timer);timer=null;if(!mq.matches||reduce||!vis)return;timer=setInterval(function(){if(Date.now()<held||document.hidden)return;tabs[(cur+1)%tabs.length].click()},6000);
  var on=$('.pf-pg i.on',cap);if(on){on.className='';void on.offsetWidth;on.className='on'}}
 visible(root,function(v){vis=v;restart()},.35);mq.addEventListener('change',restart);
 var x0=null,y0=0;stage.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
 stage.addEventListener('touchend',function(e){if(x0==null)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(dx)<40||Math.abs(dx)<Math.abs(dy))return;user();tabs[(cur+(dx<0?1:tabs.length-1))%tabs.length].click()},{passive:true});
})();

/* ---------- templates: count and a browse link under the rail ---------- */
(function(){var g=$('#tgg'),top=$('.uc .tgtop');if(!g||!top)return;var more=el('div','pm-more','<span class="n"></span>');var a=top.cloneNode(true);a.className='';more.appendChild(a);g.parentNode.parentNode.appendChild(more);
 function upd(){var n=g.querySelectorAll('.tcard').length,b=$('#tgf button[aria-selected="true"]');$('.n',more).textContent=n+' templates shown'}
 new MutationObserver(upd).observe(g,{childList:true});new MutationObserver(upd).observe($('#tgf'),{subtree:true,attributes:true,attributeFilter:['aria-selected']});upd();
 /* bring the chosen stage into view and reset the card rail */
 $('#tgf').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||!mq.matches)return;var f=$('#tgf');f.scrollTo({left:b.offsetLeft-20,behavior:'smooth'});g.scrollTo({left:0})});
})();

/* ---------- run: each step shows its node, and the line fills as you read ---------- */
(function(){var notes=$('#notes');if(!notes)return;var ns=$$('.note',notes);
 var IC={play:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l10-6.5z"/></svg>',bot:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/></svg>',flask:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/></svg>',split:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="12" r="2"/><path d="M6 8v8M8 6h3a5 5 0 0 1 5 5"/></svg>',pr:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/><path d="M6 8v8M18 16V9a3 3 0 0 0-3-3h-4"/><path d="m13 4-2 2 2 2"/></svg>'};
 var NODE=[['play','Manual trigger','Chat'],['bot','Developer','Sonnet 5'],['flask','QA','Tests, lint, scan'],['split','If / else','QA passed?'],['pr','Create draft PR','webhook-monitor']];
 ns.forEach(function(n,i){var d=NODE[i];if(!d)return;n.appendChild(el('div','pm-node',IC[d[0]]+'<span>'+d[1]+'</span><small>'+d[2]+'</small>'))});
 var prog=el('div','run-prog','<b></b>');notes.insertBefore(prog,notes.firstChild);var b=prog.firstChild;
 var ticking=false;
 function upd(){ticking=false;if(!mq.matches)return;var r=notes.getBoundingClientRect(),mid=innerHeight*.62;var p=(mid-r.top-22)/(r.height-44);b.style.setProperty('--p',Math.max(0,Math.min(1,p)));
  ns.forEach(function(n){n.classList.toggle('lit',reduce||n.getBoundingClientRect().top+20<mid)})}
 var on=false;visible(notes,function(v){on=v;upd()},0);
 addEventListener('scroll',function(){if(on&&!ticking){ticking=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);upd();
})();

/* ---------- doors: dots under the swipe rail ---------- */
(function(){var r=$('#pdoors');if(!r)return;var ds=$$('.pdoor',r);var dots=el('div','pm-dots',ds.map(function(){return '<i></i>'}).join(''));r.parentNode.appendChild(dots);
 var is=$$('i',dots);function upd(){var w=ds[0].offsetWidth+10,i=Math.round(r.scrollLeft/w);is.forEach(function(x,k){x.classList.toggle('on',k===Math.min(i,ds.length-1))})}
 r.addEventListener('scroll',function(){requestAnimationFrame(upd)},{passive:true});upd()})();

/* ---------- footer groups fold ---------- */
$$('footer .fgrp>.mono').forEach(function(h){h.setAttribute('role','button');h.setAttribute('tabindex','0');h.setAttribute('aria-expanded','false');
 function t(){if(!mq.matches)return;var o=h.parentNode.classList.toggle('open');h.setAttribute('aria-expanded',o)}
 h.addEventListener('click',t);h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}})});
})();
