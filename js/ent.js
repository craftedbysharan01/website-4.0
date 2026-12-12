/* Enterprise page v2: hero wires between teams, Revolte and systems; governance index follows the scroll. */
(function(){
  var arch=document.querySelector('.aent .en-arch');
  if(arch){
    var svg=arch.querySelector('.en-wires'),NS='http://www.w3.org/2000/svg';
    function draw(){
      if(getComputedStyle(svg).display==='none')return;
      var b=arch.getBoundingClientRect(),core=arch.querySelector('[data-w="core"]').getBoundingClientRect(),h='';
      svg.setAttribute('viewBox','0 0 '+b.width+' '+b.height);
      var cy=function(i,n){return core.top-b.top+core.height*(.22+.56*(n>1?i/(n-1):.5))};
      var L=[].slice.call(arch.querySelectorAll('li[data-w^="l"]')),R=[].slice.call(arch.querySelectorAll('li[data-w^="r"]'));
      [[L,1],[R,0]].forEach(function(g){g[0].forEach(function(li,i){
        var r=li.getBoundingClientRect(),left=g[1],n=g[0].length,ly=r.top+r.height/2-b.top,ty=cy(i,n);
        var x1=left?r.right-b.left+10:core.right-b.left,y1=left?ly:ty,x2=left?core.left-b.left:r.left-b.left-10,y2=left?ty:ly;
        var m=(x1+x2)/2,d='M'+x1+' '+y1+' C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2;
        var ex=left?x1:x2,ey=left?y1:y2;
        h+='<path d="'+d+'"/><path class="f" d="'+d+'" style="animation-delay:-'+(i*.31)+'s"/><circle cx="'+(left?ex-5:ex+5)+'" cy="'+ey+'" r="4"/>';
      })});
      svg.innerHTML=h;
    }
    draw();addEventListener('resize',draw);if(document.fonts)document.fonts.ready.then(draw);setTimeout(draw,600);
  }
  var links=[].slice.call(document.querySelectorAll('.aent .en-gx nav a'));
  if(links.length&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('is-on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-40% 0px -55% 0px'});
    document.querySelectorAll('.aent .en-gp').forEach(function(p){io.observe(p)});
    links[0].classList.add('is-on');
  }
  /* v517 deployment: pick a model, the three parts slide to the side of the boundary they run on */
  var dm=document.querySelector('.aent .en-dm');
  if(dm){
    var its=[].slice.call(dm.querySelectorAll('.en-dm__i'));
    its.forEach(function(it,i){it.querySelector('button').addEventListener('click',function(){
      dm.setAttribute('data-m',i);
      its.forEach(function(x,j){x.classList.toggle('is-on',j===i);x.querySelector('button').setAttribute('aria-expanded',j===i)});
    })});
  }
  /* v519 How Revolte works: a live run. It works, then stops at the gate and waits for the visitor. */
  var hw=document.querySelector('.aent .en-hw');
  if(hw){
    var sec=hw.closest('section'),arc=hw.querySelector('.arc'),C=2*Math.PI*140,big=hw.querySelector('.en-hw__big'),clock=hw.querySelector('.en-hw__clock'),
        N=['Plan','Build','Test','Fix'],st=0,raf=0,tm=0,rm=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
    function set(s){st=s;hw.setAttribute('data-s',s);sec.setAttribute('data-s',s)}
    function phase(k){hw.setAttribute('data-p',k);big.textContent=N[k]}
    function gate(){set(2);arc.style.strokeDashoffset=0;phase(3);var s0=Date.now();clock.textContent='0:00';clearInterval(tm);
      tm=setInterval(function(){var s=Math.floor((Date.now()-s0)/1000);clock.textContent=Math.floor(s/60)+':'+('0'+s%60).slice(-2)},1000)}
    function run(from){clearInterval(tm);cancelAnimationFrame(raf);if(rm){gate();return}set(1);var t0=performance.now(),D=6400*(1-from);
      (function f(now){if(st!==1)return;var p=Math.min(1,from+(now-t0)/D*(1-from));arc.style.strokeDashoffset=C*(1-p);phase(Math.min(3,Math.floor(p*4)));
        if(p<1)raf=requestAnimationFrame(f);else gate()})(t0)}
    function reset(){clearInterval(tm);cancelAnimationFrame(raf);arc.style.strokeDashoffset=C;hw.removeAttribute('data-p');set(0)}
    hw.addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;var a=b.getAttribute('data-a');
      if(a==='start')run(0);else if(a==='approve'){clearInterval(tm);set(3)}else if(a==='adjust')run(.5);else reset()});
    set(0);
    if('IntersectionObserver' in window){var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&st===0){io2.disconnect();setTimeout(function(){if(st===0)run(0)},900)}})},{threshold:.45});io2.observe(hw)}
  }
})();

