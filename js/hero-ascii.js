/* Hero: faint field of digits over the colour, in drifting patches that keep repopulating, like a data texture */
(function(){
  var bg=document.querySelector('.hero .bg');if(!bg)return;
  var c=document.createElement('canvas');c.className='hascii';c.setAttribute('aria-hidden','true');bg.appendChild(c);
  var x=c.getContext('2d'),W,H,dpr=Math.min(2,devicePixelRatio||1),CW=11,CH=15,cols,rows,grid=[];
  var A='0123456789';
  function h(i,j){var s=Math.sin(i*127.1+j*311.7)*43758.5453;return s-Math.floor(s)}
  function n(px,py){var i=Math.floor(px),j=Math.floor(py),fx=px-i,fy=py-j;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);
    var a=h(i,j),b=h(i+1,j),c2=h(i,j+1),d=h(i+1,j+1);return a+(b-a)*fx+(c2-a)*fy+(a-b-c2+d)*fx*fy}
  function size(){W=c.clientWidth;H=c.clientHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
    cols=Math.ceil(W/CW);rows=Math.ceil(H/CH);grid=[];for(var k=0;k<cols*rows;k++)grid.push(A[(Math.random()*A.length)|0])}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,last=0,t0=performance.now();
  function draw(now){requestAnimationFrame(draw);if(!vis||now-last<60)return;last=now;
    var t=(now-t0)/1000*(reduce?.1:1);x.clearRect(0,0,W,H);x.font='500 10px ui-monospace,SFMono-Regular,Menlo,monospace';x.textBaseline='top';
    for(var j=0;j<rows;j++)for(var i=0;i<cols;i++){
      var v=n(i*.07+t*.07,j*.09-t*.04)*.65+n(i*.21-t*.1,j*.23)*.35;
      if(v<.7)continue;var a=Math.min(1,(v-.7)/.12);
      if(h(i,j+Math.floor(t*1.4))>.5)continue;
      var k=j*cols+i;if(Math.random()<.03)grid[k]=A[(Math.random()*A.length)|0];
      x.fillStyle='rgba(255,255,255,'+(a*.42).toFixed(3)+')';x.fillText(grid[k],i*CW,j*CH)}}
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(bg);
  addEventListener('resize',size);size();requestAnimationFrame(draw);
})();
