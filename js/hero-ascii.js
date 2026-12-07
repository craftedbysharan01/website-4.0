/* Hero: letter clusters that appear in different places, decode in, hold, then fade, while drifting slightly */
(function(){
  var bg=document.querySelector('.hero .bg');if(!bg)return;
  var c=document.createElement('canvas');c.className='hascii';c.setAttribute('aria-hidden','true');bg.appendChild(c);
  var x=c.getContext('2d'),W,H,dpr=Math.min(2,devicePixelRatio||1),CW=11,CH=15,A='REVOLTEAISDLC',cl=[];
  function R(a){return a[(Math.random()*a.length)|0]}
  function size(){W=c.clientWidth;H=c.clientHeight*.78;c.width=c.clientWidth*dpr;c.height=c.clientHeight*dpr;x.setTransform(dpr,0,0,dpr,0,0)}
  function spawn(now){var tries=0,px,py;do{px=Math.random()*W;py=90+Math.random()*(H-90);tries++}
      while(tries<20&&(Math.abs(px-W/2)<Math.min(420,W*.3)&&py>H*.12&&py<H*.75||cl.some(function(o){return Math.hypot(o.x-px,o.y-py)<220})));
    var cols=6+(Math.random()*12|0),rows=3+(Math.random()*7|0),cells=[];
    for(var j=0;j<rows;j++)for(var i=0;i<cols;i++){var d=Math.hypot((i-cols/2)/cols,(j-rows/2)/rows);if(Math.random()<.75-d)cells.push({i:i,j:j,ch:R(A),d:Math.random()})}
    cl.push({x:px-cols*CW/2,y:py-rows*CH/2,cells:cells,b:now,life:7000+Math.random()*5000,vx:(Math.random()-.5)*.006,vy:(Math.random()-.5)*.004})}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,last=0,next=0;
  function draw(now){requestAnimationFrame(draw);if(!vis||now-last<60)return;last=now;
    if(now>next&&cl.length<(W<700?3:6)){spawn(now);next=now+(reduce?6000:900+Math.random()*1400)}
    x.clearRect(0,0,c.clientWidth,c.clientHeight);x.font='500 10px ui-monospace,SFMono-Regular,Menlo,monospace';x.textBaseline='top';
    cl=cl.filter(function(o){var age=now-o.b;if(age>o.life)return false;var k=age/o.life,ox=o.vx*age,oy=o.vy*age;
      o.cells.forEach(function(e){var on=Math.min(1,Math.max(0,(k*5-e.d)*2)),off=Math.min(1,Math.max(0,((1-k)*4-e.d)*2)),a=on*off;if(a<=0)return;
        if(on<1||Math.random()<.02)e.ch=R(A);x.fillStyle='rgba(255,255,255,'+(a*.7).toFixed(3)+')';x.fillText(e.ch,o.x+e.i*CW+ox,o.y+e.j*CH+oy)});return true})}
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(bg);
  addEventListener('resize',size);size();requestAnimationFrame(draw);
})();
