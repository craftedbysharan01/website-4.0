/* Hero: a faint neural network drifting over the colour field. Nodes link when near, signals run along the links. */
(function(){
  var bg=document.querySelector('.hero .bg');if(!bg)return;
  var c=document.createElement('canvas');c.className='hascii';c.setAttribute('aria-hidden','true');bg.appendChild(c);
  var x=c.getContext('2d'),W,H,dpr=Math.min(2,devicePixelRatio||1),N=[],P=[],R=150;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,lt=performance.now();
  function size(){W=c.clientWidth;H=c.clientHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
    var n=Math.round(Math.min(110,W*H/14000));N=[];P=[];
    for(var i=0;i<n;i++){var a=Math.random()*6.283,v=14+Math.random()*22;N.push({x:Math.random()*W,y:Math.random()*H,vx:Math.cos(a)*v,vy:Math.sin(a)*v,r:Math.random()<.18?2.2:1.3})}}
  function draw(now){requestAnimationFrame(draw);if(!vis)return;var dt=Math.min(.05,(now-lt)/1000)*(reduce?.15:1);lt=now;
    x.clearRect(0,0,W,H);var i,j,a,b,dx,dy,d;
    for(i=0;i<N.length;i++){a=N[i];a.x+=a.vx*dt;a.y+=a.vy*dt;if(a.x<-20)a.x=W+20;if(a.x>W+20)a.x=-20;if(a.y<-20)a.y=H+20;if(a.y>H+20)a.y=-20}
    x.lineWidth=.7;
    for(i=0;i<N.length;i++)for(j=i+1;j<N.length;j++){a=N[i];b=N[j];dx=a.x-b.x;dy=a.y-b.y;d=dx*dx+dy*dy;if(d>R*R)continue;d=Math.sqrt(d);
      x.strokeStyle='rgba(255,255,255,'+((1-d/R)*.32).toFixed(3)+')';x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke();
      if(!reduce&&P.length<26&&Math.random()<.0009)P.push({a:i,b:j,t:0,s:1.1+Math.random()*1.2})}
    for(i=P.length-1;i>=0;i--){var p=P[i];a=N[p.a];b=N[p.b];dx=a.x-b.x;dy=a.y-b.y;if(dx*dx+dy*dy>R*R||(p.t+=p.s*dt)>=1){P.splice(i,1);continue}
      var px=a.x+(b.x-a.x)*p.t,py=a.y+(b.y-a.y)*p.t;x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.arc(px,py,1.6,0,6.283);x.fill();
      x.fillStyle='rgba(255,255,255,.18)';x.beginPath();x.arc(px,py,5,0,6.283);x.fill()}
    for(i=0;i<N.length;i++){a=N[i];x.fillStyle='rgba(255,255,255,'+(a.r>2?.75:.5)+')';x.beginPath();x.arc(a.x,a.y,a.r,0,6.283);x.fill()}}
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(bg);
  addEventListener('resize',size);size();requestAnimationFrame(draw);
})();
