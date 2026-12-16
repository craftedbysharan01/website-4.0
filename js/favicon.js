/* Favicon shimmer: on about 1 in 10 page loads a soft light sweeps once across the mark.
   Add ?shimmer=1 to the URL to always see it. Skipped for reduced motion. */
(function(){
  try{
    var q=location.search.indexOf('shimmer=1')>-1;
    if(!q&&Math.random()>=0.1)return;
    if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    var link=document.querySelector('link[rel="icon"][type="image/svg+xml"]');
    if(!link||!window.Path2D)return;
    var orig=link.getAttribute('href'),N=64,k=N/32;
    var mark=new Path2D('M21.69 14.86H16.61C16.44 14.86 16.35 15.07 16.48 15.19L20.16 18.43C20.21 18.49 20.29 18.52 20.38 18.53H26.28L22.38 15.12C22.18 14.95 21.95 14.87 21.68 14.86H21.69ZM22.55 7.64C22.52 7.45 22.42 7.27 22.28 7.14L17.16 2.69C16.89 2.45 16.54 2.31 16.18 2.31H2.24C2.18 2.31 2.16 2.40 2.20 2.44L7.43 7.08C7.84 7.44 8.37 7.64 8.92 7.64H16.18L4.96 18.13C4.92 18.16 4.90 18.20 4.89 18.25C4.88 18.29 4.89 18.34 4.91 18.38C4.92 18.42 4.95 18.46 4.99 18.49C5.03 18.51 5.08 18.53 5.12 18.53H12.08L22.33 8.28C22.50 8.11 22.57 7.87 22.55 7.64Z');
    var c=document.createElement('canvas');c.width=c.height=N;var x=c.getContext('2d');
    var m=document.createElement('canvas');m.width=m.height=N;var y=m.getContext('2d');
    function rr(g,w,r){g.beginPath();g.moveTo(r,0);g.arcTo(w,0,w,w,r);g.arcTo(w,w,0,w,r);g.arcTo(0,w,0,0,r);g.arcTo(0,0,w,0,r);g.closePath();}
    function frame(t){
      x.clearRect(0,0,N,N);rr(x,N,7*k);x.fillStyle='#0a0a0b';x.fill();
      y.clearRect(0,0,N,N);y.save();y.scale(k,k);y.translate(2.03,5.79);y.scale(.98,.98);y.fillStyle='rgba(255,255,255,'+(1-.5*Math.sin(Math.PI*t))+')';y.fill(mark);y.restore();
      y.globalCompositeOperation='source-atop';
      var p=-0.5+t*2,g=y.createLinearGradient(N*p,0,N*(p+.5),N);
      g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.3,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,1)');g.addColorStop(.7,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,255,255,0)');
      y.fillStyle=g;y.fillRect(0,0,N,N);y.globalCompositeOperation='source-over';
      var h=x.createLinearGradient(N*p,0,N*(p+.5),N);
      h.addColorStop(0,'rgba(255,255,255,0)');h.addColorStop(.5,'rgba(255,255,255,.10)');h.addColorStop(1,'rgba(255,255,255,0)');
      x.save();rr(x,N,7*k);x.clip();x.fillStyle=h;x.fillRect(0,0,N,N);x.restore();
      x.drawImage(m,0,0);link.setAttribute('href',c.toDataURL('image/png'));
    }
    var D=1400,t0=0;
    function run(ts){if(!t0)t0=ts;var t=Math.min(1,(ts-t0)/D);frame(t);if(t<1)requestAnimationFrame(run);else link.setAttribute('href',orig);}
    setTimeout(function(){requestAnimationFrame(run)},1500);
  }catch(e){}
})();
