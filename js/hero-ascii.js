/* Hero: faint AI neural-network pattern over the gradient: layered nodes and links in soft patches, with slow signals travelling along links */
(function(){
  var bg=document.querySelector('.hero .bg');if(!bg)return;
  var c=document.createElement('canvas');c.className='hascii';c.setAttribute('aria-hidden','true');bg.appendChild(c);
  var x=c.getContext('2d'),W,H,dpr=Math.min(2,devicePixelRatio||1),nets=[];
  function rnd(a,b){return a+Math.random()*(b-a)}
  function make(cx,cy,w,h,layers){var L=[];for(var i=0;i<layers.length;i++){var col=[],n=layers[i];for(var j=0;j<n;j++)col.push({x:cx-w/2+w*i/(layers.length-1),y:cy-h/2+h*(n==1?.5:j/(n-1))*(.4+.6*n/Math.max.apply(null,layers))+h*(1-(.4+.6*n/Math.max.apply(null,layers)))/2});L.push(col)}
    var E=[];for(var i=0;i<L.length-1;i++)L[i].forEach(function(a){L[i+1].forEach(function(b){if(Math.random()<.55)E.push([a,b,Math.random()])})});
    return {L:L,E:E,ph:Math.random()*6.28,sp:rnd(.15,.3),dx:rnd(-6,6),dy:rnd(-4,4)}}
  function size(){W=c.clientWidth;H=c.clientHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
    var m=W<700;nets=m?[make(W*.5,H*.2,W*.9,H*.22,[3,5,7,5,2]),make(W*.5,H*.82,W*.9,H*.2,[4,6,6,3])]
      :[make(W*.16,H*.3,W*.24,H*.42,[4,6,8,6,3]),make(W*.84,H*.34,W*.26,H*.46,[3,6,9,9,5,2]),make(W*.5,H*.86,W*.5,H*.2,[5,8,10,8,4])]}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,t0=performance.now();
  function draw(now){requestAnimationFrame(draw);if(!vis)return;var t=(now-t0)/1000*(reduce?.05:1);x.clearRect(0,0,W,H);
    nets.forEach(function(N){var ox=Math.sin(t*.05+N.ph)*N.dx*3,oy=Math.cos(t*.04+N.ph)*N.dy*3,breathe=.75+.25*Math.sin(t*N.sp+N.ph);
      x.lineWidth=.6;N.E.forEach(function(e){var a=e[0],b=e[1];x.strokeStyle='rgba(255,255,255,'+(.22*breathe).toFixed(3)+')';x.beginPath();x.moveTo(a.x+ox,a.y+oy);x.lineTo(b.x+ox,b.y+oy);x.stroke();
        var k=(t*.12+e[2])%1;if(e[2]>.7){x.fillStyle='rgba(255,255,255,'+(.55*Math.sin(k*Math.PI)).toFixed(3)+')';x.beginPath();x.arc(a.x+(b.x-a.x)*k+ox,a.y+(b.y-a.y)*k+oy,1.3,0,6.283);x.fill()}});
      N.L.forEach(function(col){col.forEach(function(p){x.fillStyle='rgba(255,255,255,'+(.7*breathe).toFixed(3)+')';x.beginPath();x.arc(p.x+ox,p.y+oy,2,0,6.283);x.fill();
        x.strokeStyle='rgba(255,255,255,'+(.35*breathe).toFixed(3)+')';x.beginPath();x.arc(p.x+ox,p.y+oy,4.5,0,6.283);x.stroke()})})})}
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(bg);
  addEventListener('resize',size);size();requestAnimationFrame(draw);
})();
