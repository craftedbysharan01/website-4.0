/* Scales the product screens (.rvp inside .rv-fit) to their container.
   data-w/data-h: desktop design size. data-mw/data-mh: the narrow layout used under 700px,
   where the sidebar and side panel drop away. */
(function(){
  var fits=[].slice.call(document.querySelectorAll('.rv-fit'));
  if(!fits.length)return;
  function fit(f){
    var rv=f.querySelector('.rvp'); if(!rv)return;
    var cw=f.clientWidth, narrow=cw<700 && f.dataset.mw;
    var w=+(narrow?f.dataset.mw:f.dataset.w)||1200, h=+(narrow?f.dataset.mh:f.dataset.h)||720;
    rv.classList.toggle('rv-m',!!narrow);
    rv.style.width=w+'px'; rv.style.height=h+'px';
    var s=Math.min(1.25,cw/w);
    rv.style.transform='scale('+s+')';
    f.style.height=Math.round(h*s)+'px';
  }
  function all(){fits.forEach(fit)}
  all();
  if('ResizeObserver' in window){var ro=new ResizeObserver(all);fits.forEach(function(f){ro.observe(f)})}
  else window.addEventListener('resize',all);
})();
