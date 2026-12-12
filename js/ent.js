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
})();

/* v506: "How Revolte works" field. Light rays from the core, plus a thread to every chip with a particle that travels
   inward for inputs (your teams) and outward for outputs (verified results). */
(function(){
  var gx=document.querySelector('.aent .en-hx');if(!gx)return;
  var cv=gx.querySelector('canvas'),ctx=cv.getContext('2d'),core=gx.querySelector('.en-hx__m'),chips=[].slice.call(gx.querySelectorAll('.en-hx__c'));
  var still=matchMedia('(prefers-reduced-motion:reduce)').matches,W,H,cx,cy,dpr,rays=[],on=false,raf=0;
  function rnd(a,b){return a+Math.random()*(b-a)}
  function size(){
    var r=cv.getBoundingClientRect();dpr=Math.min(devicePixelRatio||1,2);W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;
    var c=core.getBoundingClientRect();cx=c.left+c.width/2-r.left;cy=c.top+c.height/2-r.top;
    rays=[];var n=W<700?90:220,R=Math.hypot(W,H)/2;
    for(var i=0;i<n;i++)rays.push({a:rnd(0,6.283),l:rnd(.35,1.05)*R,o:rnd(.08,.38),w:rnd(.5,1.3),p:rnd(0,6.283),s:rnd(.2,.8),t:Math.random(),v:rnd(.04,.14)});
  }
  function frame(ms){
    var t=ms/1000,r=cv.getBoundingClientRect();
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);ctx.lineCap='round';
    rays.forEach(function(y){
      var ex=cx+Math.cos(y.a)*y.l,ey=cy+Math.sin(y.a)*y.l,o=y.o*(.55+.45*Math.sin(t*y.s+y.p));
      var g=ctx.createLinearGradient(cx,cy,ex,ey);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.12,'rgba(225,255,246,'+o+')');g.addColorStop(1,'rgba(255,255,255,0)');
      ctx.strokeStyle=g;ctx.lineWidth=y.w;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(ex,ey);ctx.stroke();
      var inward=Math.cos(y.a)<0,f=((t*y.v+y.t)%1),q=inward?1-f:f,px=cx+Math.cos(y.a)*y.l*q,py=cy+Math.sin(y.a)*y.l*q;
      ctx.fillStyle='rgba(255,255,255,'+(.5*Math.sin(Math.PI*f))+')';ctx.beginPath();ctx.arc(px,py,y.w*.9,0,6.283);ctx.fill();
    });
    chips.forEach(function(c,i){
      var b=c.getBoundingClientRect(),x=b.left+b.width/2-r.left,y=b.top+b.height/2-r.top,inn=c.dataset.k==='in';
      var g=ctx.createLinearGradient(cx,cy,x,y);g.addColorStop(0,'rgba(255,255,255,.75)');g.addColorStop(1,'rgba(255,255,255,.14)');
      ctx.strokeStyle=g;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(x,y);ctx.stroke();
      for(var k=0;k<2;k++){var f=((t*.22+i*.137+k*.5)%1),q=inn?1-f:f,px=cx+(x-cx)*q,py=cy+(y-cy)*q;
        ctx.shadowColor='rgba(170,255,235,.95)';ctx.shadowBlur=12;ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(px,py,2.2,0,6.283);ctx.fill();ctx.shadowBlur=0;}
    });
    if(on&&!still)raf=requestAnimationFrame(frame);
  }
  size();frame(0);
  addEventListener('resize',function(){size();if(!on||still)frame(performance.now())});
  if(document.fonts)document.fonts.ready.then(function(){size();frame(0)});
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){on=e[0].isIntersecting;cancelAnimationFrame(raf);if(on&&!still)raf=requestAnimationFrame(frame)},{rootMargin:'100px'}).observe(gx);
})();
