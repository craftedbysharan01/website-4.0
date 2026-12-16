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
})();

