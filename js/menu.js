/* Phone menu, built from the desktop menu. Shared by every page; links keep their real destinations. */
(function(){var nav=document.getElementById('nav');if(!nav||document.getElementById('mnav'))return;var wrap=nav.querySelector('.wrap'),cta=nav.querySelector('.cta'),ul=nav.querySelector('ul');if(!wrap||!ul)return;
 var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
 var btn=document.createElement('button');btn.type='button';btn.className='mnav-btn';btn.setAttribute('aria-label','Menu');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-controls','mnav');btn.innerHTML='<i></i><i></i><i></i>';
 (cta||wrap).appendChild(btn);
 var m=document.createElement('nav');m.className='mnav';m.id='mnav';m.setAttribute('aria-label','Mobile');var h='';
 [].forEach.call(ul.children,function(li){var top=li.querySelector('.top');
  if(top){var seen={},links='';[].forEach.call(li.querySelectorAll('.mega a'),function(a){var b=a.querySelector('b');var t=b?b.textContent.trim():'';if(t&&!seen[t]){seen[t]=1;links+='<a href="'+esc(a.getAttribute('href')||'#')+'">'+esc(t)+'</a>'}});
   h+='<details><summary>'+esc(top.textContent.trim())+'</summary><div>'+links+'</div></details>'}
  else{var a=li.querySelector('a');if(a)h+='<a href="'+esc(a.getAttribute('href')||'#')+'">'+esc(a.textContent.trim())+'</a>'}});
 h+='<div class="mnav-cta"><a href="#">Sign in</a><a href="#">Start free</a></div>';m.innerHTML=h;document.body.appendChild(m);
 var root=document.documentElement;function set(o){root.classList.toggle('mnav-open',o);btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Menu')}
 btn.addEventListener('click',function(){set(!root.classList.contains('mnav-open'))});
 m.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;if((a.getAttribute('href')||'#')==='#')e.preventDefault();set(false)});
 addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('mnav-open')){set(false);btn.focus()}});
 addEventListener('resize',function(){if(innerWidth>900)set(false)});
})();
