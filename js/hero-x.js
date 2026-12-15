/* Dec 15: temporary hero option switcher for Partha's review (?hero=N, arrow keys, H hides). Remove once one is chosen. */
(function(){
 var N=['Current','Noir','Horizon','Sage','Lagoon','Graphite','Grid','Iris','Aurora','Harbor','Eclipse'];
 var bg=document.querySelector('.hero .bg');if(!bg)return;
 ['hx-l','hx-g'].forEach(function(c){var d=document.createElement('div');d.className=c;d.setAttribute('aria-hidden','true');bg.appendChild(d)});
 var q=new URLSearchParams(location.search).get('hero'),cur=1;
 try{var s=localStorage.getItem('rv-hero');if(s!==null)cur=+s}catch(e){}
 if(q!==null&&!isNaN(+q))cur=+q;
 var sw=document.createElement('nav');sw.className='hx-sw';sw.setAttribute('aria-label','Hero options');
 sw.innerHTML='<span>Hero</span>'+N.map(function(n,i){return '<button type="button" data-i="'+i+'">'+(i?i+' ':'')+n+'</button>'}).join('');
 document.body.appendChild(sw);
 function set(i){cur=(i+N.length)%N.length;document.documentElement.setAttribute('data-hero',cur);
  [].forEach.call(sw.querySelectorAll('button'),function(b){var on=+b.dataset.i===cur;b.setAttribute('aria-pressed',on);if(on&&b.scrollIntoView)b.scrollIntoView({block:'nearest',inline:'nearest'})});
  try{localStorage.setItem('rv-hero',cur)}catch(e){}
  var u=new URL(location.href);u.searchParams.set('hero',cur);history.replaceState(null,'',u)}
 sw.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(+b.dataset.i)});
 document.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey||e.defaultPrevented)return;var t=e.target;if(t&&(t.isContentEditable||/INPUT|TEXTAREA|SELECT/.test(t.tagName)))return;
  if(e.key==='ArrowRight')set(cur+1);else if(e.key==='ArrowLeft')set(cur-1);else if(e.key==='h'||e.key==='H')sw.hidden=!sw.hidden});
 set(cur);
})();
