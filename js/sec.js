/* Security hero (v575): the shield sits in a card with every control as its own chip around it. Hovering a chip shows its
   one-line detail under the shield. No wires, no fill animation. */
(function(){
  var r=document.querySelector('.asc .sc-sh');if(!r)return;
  var ps=[].slice.call(r.querySelectorAll('.sc-pl')),stw=r.parentNode.querySelector('.sc-sh__st'),st=stw&&stw.querySelector('span');
  function over(p){
    r.setAttribute('data-h','1');ps.forEach(function(x){x.classList.toggle('is-h',x===p)});
    if(st&&p.getAttribute('data-d'))st.textContent=p.getAttribute('data-d');if(stw)stw.classList.add('is-d');
  }
  function out(){
    r.removeAttribute('data-h');ps.forEach(function(x){x.classList.remove('is-h')});
    if(stw)stw.classList.remove('is-d');if(st)st.textContent='';
  }
  ps.forEach(function(p){p.addEventListener('mouseenter',function(){over(p)});p.addEventListener('mouseleave',out)});
})();
