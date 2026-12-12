/* Enterprise page v2: hero wires between teams, Revolte and systems; governance index follows the scroll. */
(function(){
  var arch=document.querySelector('.aent .en-arch');
  if(arch){
    var svg=arch.querySelector('.en-wires'),NS='http://www.w3.org/2000/svg';
    function draw(){
      if(getComputedStyle(svg).display==='none')return;
      var b=arch.getBoundingClientRect(),core=arch.querySelector('[data-w="core"]').getBoundingClientRect(),h='';
      svg.setAttribute('viewBox','0 0 '+b.width+' '+b.height);
      arch.querySelectorAll('li[data-w]').forEach(function(li,i){
        var r=li.getBoundingClientRect(),left=li.getAttribute('data-w')[0]==='l';
        var x1=left?r.right-b.left:core.right-b.left,y1=left?r.top+r.height/2-b.top:core.top+core.height/2-b.top;
        var x2=left?core.left-b.left:r.left-b.left,y2=left?core.top+core.height/2-b.top:r.top+r.height/2-b.top;
        if(!left){y1=core.top+core.height/2-b.top}
        var m=(x1+x2)/2,d='M'+x1+' '+y1+' C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2;
        h+='<path d="'+d+'"/><path class="f" d="'+d+'" style="animation-delay:-'+(i*.23)+'s"/>';
      });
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
})();
