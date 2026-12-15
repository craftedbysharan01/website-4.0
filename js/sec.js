/* Security hero: the shield. Each control is a button wired to one segment of the shield's rim. The controls switch on one
   by one when the hero is seen; the visitor can switch any of them off and on, and the level inside the shield follows. */
(function(){
  var r=document.querySelector('.asc .sc-sh');if(!r)return;
  var ps=[].slice.call(r.querySelectorAll('.sc-pl')),n=ps.length,
      stw=r.parentNode.querySelector('.sc-sh__st'),st=stw&&stw.querySelector('span'),cnt=r.querySelector('.sc-cnt'),hov=null;
  function parts(k){return r.querySelectorAll('[data-s="'+k+'"]')}
  function count(){return ps.filter(function(p){return p.getAttribute('aria-pressed')==='true'}).length}
  function upd(){
    var on=count(),all=on===n;
    r.style.setProperty('--n',on);r.classList.toggle('is-all',all);
    if(cnt)cnt.textContent=on;
    if(stw){stw.classList.toggle('is-all',all);st.setAttribute('data-base',on+' of '+n+' controls on');if(!hov)st.textContent=st.getAttribute('data-base')}
  }
  function set(p,v){
    p.setAttribute('aria-pressed',v?'true':'false');p.classList.toggle('is-on',v);
    [].forEach.call(parts(p.getAttribute('data-k')),function(e){e.classList.toggle('is-on',v)});
  }
  function over(p){
    hov=p;r.setAttribute('data-h','1');
    ps.forEach(function(x){x.classList.toggle('is-h',x===p)});
    [].forEach.call(r.querySelectorAll('[data-s]'),function(e){e.classList.toggle('is-h',e.getAttribute('data-s')===p.getAttribute('data-k'))});
    if(st&&p.getAttribute('data-d'))st.textContent=p.getAttribute('data-d');
    if(stw)stw.classList.add('is-d');
  }
  function out(){
    hov=null;r.removeAttribute('data-h');
    [].forEach.call(r.querySelectorAll('.is-h'),function(e){e.classList.remove('is-h')});
    if(stw)stw.classList.remove('is-d');if(st)st.textContent=st.getAttribute('data-base');
  }
  ps.forEach(function(p){
    p.addEventListener('click',function(){set(p,p.getAttribute('aria-pressed')!=='true');upd()});
    p.addEventListener('mouseenter',function(){over(p)});p.addEventListener('mouseleave',out);
    p.addEventListener('focus',function(){over(p)});p.addEventListener('blur',out);
  });
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(still||!('IntersectionObserver' in window)){upd();return}
  /* entrance: everything off, then one control at a time, left and right in turn */
  ps.forEach(function(p){set(p,false)});upd();
  var L=ps.filter(function(p){return p.classList.contains('sc-pl--l')}),R=ps.filter(function(p){return p.classList.contains('sc-pl--r')}),order=[];
  for(var i=0;i<Math.max(L.length,R.length);i++){if(L[i])order.push(L[i]);if(R[i])order.push(R[i])}
  var io=new IntersectionObserver(function(e){
    if(!e[0].isIntersecting)return;io.disconnect();
    order.forEach(function(p,i){setTimeout(function(){set(p,true);upd()},350+i*230)});
  },{threshold:.35});
  io.observe(r);
})();
