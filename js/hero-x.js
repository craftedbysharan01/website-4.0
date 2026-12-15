/* Dec 15 (Partha, v587): ten hero concepts in different media, not colour swaps. Temporary review switcher
   (?hero=N, arrow keys, H hides). Only the active concept runs; WebGL ones load js/vendor/three.min.js on demand,
   pause when the hero is off screen and draw a single still frame under prefers-reduced-motion.
   Remove this file and css/hero-x.css's unused concepts once one is chosen. */
(function(){
 var N={0:'Current',2:'Paper',11:'Image',21:'Product',22:'Split',23:'Blueprint',24:'Statement'},K=[0,2,11,21,22,23,24]; /* v598 (Partha): Drift and concepts 3-10 removed for good; new variations get new ids */
 var hero=document.querySelector('.hero'),bg=hero&&hero.querySelector('.bg');if(!bg)return;
 var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 var stage=null,stop=null,cur=2,vis=true;
 new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(hero);

 /* ---------- helpers ---------- */
 function el(cls,html){var d=document.createElement('div');d.className=cls;if(html)d.innerHTML=html;return d}
 var threeP=null;
 function three(){if(window.THREE)return Promise.resolve();if(threeP)return threeP;
  threeP=new Promise(function(res,rej){var s=document.createElement('script');s.src='js/vendor/three.min.js';s.onload=res;s.onerror=rej;document.head.appendChild(s)});return threeP}
 function gl(st,setup){ // shared WebGL scaffold
  var alive=true,raf=0,r,cleanup=function(){alive=false;cancelAnimationFrame(raf);if(r){r.dispose();r.forceContextLoss&&r.forceContextLoss()}};
  three().then(function(){if(!alive)return;var T=THREE;
   r=new T.WebGLRenderer({antialias:true,alpha:false,powerPreference:'high-performance'});
   r.setPixelRatio(Math.min(devicePixelRatio||1,1.5));r.setClearColor(0x0a0a0b,1);st.appendChild(r.domElement);
   var api=setup(T,r);function size(){var w=st.clientWidth,h=st.clientHeight;r.setSize(w,h,false);api.resize&&api.resize(w,h)}
   size();var ro=new ResizeObserver(size);ro.observe(st);var t0=performance.now();
   function tick(now){if(!alive)return;raf=requestAnimationFrame(tick);if(!vis||document.hidden)return;api.frame((now-t0)/1000)}
   if(RM)api.frame(8);else raf=requestAnimationFrame(tick);
   var c=cleanup;cleanup=function(){ro.disconnect();c()}}).catch(function(){});
  return function(){cleanup()}}
 var NOISE='vec3 m289(vec3 x){return x-floor(x*(1./289.))*289.;}vec4 m289(vec4 x){return x-floor(x*(1./289.))*289.;}vec4 pm(vec4 x){return m289(((x*34.)+1.)*x);}vec4 ti(vec4 r){return 1.79284291400159-.85373472095314*r;}'+
  'float sn(vec3 v){const vec2 C=vec2(1./6.,1./3.);const vec4 D=vec4(0.,.5,1.,2.);vec3 i=floor(v+dot(v,C.yyy));vec3 x0=v-i+dot(i,C.xxx);vec3 g=step(x0.yzx,x0.xyz);vec3 l=1.-g;vec3 i1=min(g.xyz,l.zxy);vec3 i2=max(g.xyz,l.zxy);vec3 x1=x0-i1+C.xxx;vec3 x2=x0-i2+C.yyy;vec3 x3=x0-D.yyy;i=m289(i);'+
  'vec4 p=pm(pm(pm(i.z+vec4(0.,i1.z,i2.z,1.))+i.y+vec4(0.,i1.y,i2.y,1.))+i.x+vec4(0.,i1.x,i2.x,1.));float n_=.142857142857;vec3 ns=n_*D.wyz-D.xzx;vec4 j=p-49.*floor(p*ns.z*ns.z);vec4 x_=floor(j*ns.z);vec4 y_=floor(j-7.*x_);vec4 x=x_*ns.x+ns.yyyy;vec4 y=y_*ns.x+ns.yyyy;vec4 h=1.-abs(x)-abs(y);'+
  'vec4 b0=vec4(x.xy,y.xy);vec4 b1=vec4(x.zw,y.zw);vec4 s0=floor(b0)*2.+1.;vec4 s1=floor(b1)*2.+1.;vec4 sh=-step(h,vec4(0.));vec4 a0=b0.xzyw+s0.xzyw*sh.xxyy;vec4 a1=b1.xzyw+s1.xzyw*sh.zzww;vec3 p0=vec3(a0.xy,h.x);vec3 p1=vec3(a0.zw,h.y);vec3 p2=vec3(a1.xy,h.z);vec3 p3=vec3(a1.zw,h.w);'+
  'vec4 nr=ti(vec4(dot(p0,p0),dot(p1,p1),dot(p2,p2),dot(p3,p3)));p0*=nr.x;p1*=nr.y;p2*=nr.z;p3*=nr.w;vec4 m=max(.6-vec4(dot(x0,x0),dot(x1,x1),dot(x2,x2),dot(x3,x3)),0.);m=m*m;return 42.*dot(m*m,vec4(dot(p0,x0),dot(p1,x1),dot(p2,x2),dot(p3,x3)));}';
 function fullscreen(T,r,frag){ // one-quad shader scene
  var sc=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,0,1),u={t:{value:0},res:{value:new T.Vector2(1,1)}};
  sc.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:u,vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position,1.);}',fragmentShader:'precision highp float;varying vec2 vU;uniform float t;uniform vec2 res;'+NOISE+frag})));
  return {resize:function(w,h){u.res.value.set(w,h)},frame:function(t){u.t.value=t;r.render(sc,cam)}}}

 /* ---------- concepts ---------- */
 var C={};
 C[2]=function(st){st.classList.add('hx-paper');st.append(el('ln'));var H=document.documentElement;
  function upd(){var b=hero.getBoundingClientRect();H.classList.toggle('hx-navlight',b.top<=30&&b.bottom>30)}upd();addEventListener('scroll',upd,{passive:true});
  return function(){removeEventListener('scroll',upd);H.classList.remove('hx-navlight')}};

 // mark mask for Monolith, from the logo itself
 (function(){var p=document.querySelector('#nav .logo svg path');if(!p)return;var d=p.getAttribute('d');
  var svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="1.4 2 27.4 17"><path fill="#000" d="'+d+'"/></svg>';
  document.documentElement.style.setProperty('--hx-mark','url("data:image/svg+xml,'+encodeURIComponent(svg)+'")')})();

 // v601 (Partha): a photo is ONE variation (the image is swappable); the rest are different hero LAYOUTS taken from landing-page references.
 var wrap=hero.querySelector('.wrap'),H=document.documentElement;
 function fitTo(st){function f(){st.style.height=hero.offsetHeight+'px'}f();addEventListener('resize',f);var ro=window.ResizeObserver?new ResizeObserver(f):null;ro&&ro.observe(hero);return function(){removeEventListener('resize',f);ro&&ro.disconnect()}}
 function light(on){function u(){var b=hero.getBoundingClientRect();H.classList.toggle('hx-navlight',on&&b.top<=30&&b.bottom>30)}H.classList.toggle('hx-light',on);u();addEventListener('scroll',u,{passive:true});return function(){removeEventListener('scroll',u);H.classList.remove('hx-navlight','hx-light')}}
 function steps(){return [].map.call(document.querySelectorAll('#notes .note'),function(n){return {n:n.querySelector('.mono').textContent,t:n.querySelector('h3').textContent,d:n.querySelector('p').textContent}})}
 var CK='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 8.5l3 3 6-7"/></svg>';
 function add(cls,html){var d=el(cls,html);wrap.appendChild(d);return d}
 function cycle(rows,ms){if(RM){rows.forEach(function(r){r.classList.add('is-done')});return function(){}}
  var i=0,t=setInterval(function(){if(!vis)return;if(i>=rows.length+2){rows.forEach(function(r){r.classList.remove('is-done','is-on')});i=0;return}
   rows.forEach(function(r,k){r.classList.toggle('is-done',k<i);r.classList.toggle('is-on',k===i)});i++},ms);return function(){clearInterval(t)}}
 // 11 Image: one photo behind the current layout (swap the file to change it)
 C[11]=function(st){st.classList.add('hx-pho');st.append(el('im'),el('sc'));return fitTo(st)};
 // 21 Product: centred message, the product window rises from the bottom edge
 C[21]=function(st){var f=fitTo(st),src=document.querySelector('.mfeat .mfv svg');
  var w=add('hx-pw','<div class="hx-pw__b"><i></i><i></i><i></i><span>'+(document.querySelector('#run .mono')||{}).textContent+'</span></div><div class="hx-pw__c"></div>');
  if(src){var c=src.cloneNode(true);c.removeAttribute('width');c.removeAttribute('height');w.querySelector('.hx-pw__c').appendChild(c)}
  return function(){f();w.remove()}};
 // 22 Split: message and prompt left, a run on the right
 C[22]=function(st){var f=fitTo(st),S=steps();
  var w=add('hx-run','<div class="hx-pw__b"><i></i><i></i><i></i><span>'+(document.querySelector('#run .mono')||{}).textContent+'</span></div><ol>'+S.map(function(x){return '<li><em>'+x.n+'</em><div><b>'+x.t+'</b><p>'+x.d+'</p></div><u>'+CK+'</u></li>'}).join('')+'</ol>');
  var c=cycle([].slice.call(w.querySelectorAll('li')),1400);return function(){f();c();w.remove()}};
 // 23 Blueprint: light, ruled grid; message, prompt and the five steps each in a cell
 C[23]=function(st){var f=fitTo(st),l=light(true),S=steps();
  var w=add('hx-bp','<ol>'+S.map(function(x){return '<li><em>'+x.n+'</em><b>'+x.t+'</b><p>'+x.d+'</p></li>'}).join('')+'</ol>');
  var c=cycle([].slice.call(w.querySelectorAll('li')),1600);return function(){f();l();c();w.remove()}};
 // 24 Statement: the headline as the picture, prompt docked beneath
 C[24]=function(st){return fitTo(st)};
 function mount(i){if(stop){stop();stop=null}if(stage){stage.remove();stage=null}
  if(!i||!C[i])return;stage=el('hx-st');stage.setAttribute('aria-hidden','true');var f=bg.querySelector('.fade');bg.insertBefore(stage,f||null);
  stop=C[i](stage)||null}

 /* ---------- review switcher ---------- */
 var q=new URLSearchParams(location.search).get('hero');
 try{var s=localStorage.getItem('rv-hero2');if(s!==null)cur=+s}catch(e){}
 if(q!==null&&!isNaN(+q))cur=+q;
 var sw=document.createElement('nav');sw.className='hx-sw';sw.setAttribute('aria-label','Hero concepts');
 sw.innerHTML='<span>Hero</span>'+K.map(function(i,j){return '<button type="button" data-i="'+i+'">'+(j?j+' ':'')+N[i]+'</button>'}).join('');
 document.body.appendChild(sw);
 function set(i){if(K.indexOf(i)<0)i=2;cur=i;document.documentElement.setAttribute('data-hero',cur);mount(cur);
  [].forEach.call(sw.querySelectorAll('button'),function(b){var on=+b.dataset.i===cur;b.setAttribute('aria-pressed',on);if(on&&b.scrollIntoView)b.scrollIntoView({block:'nearest',inline:'nearest'})});
  try{localStorage.setItem('rv-hero2',cur)}catch(e){}
  var u=new URL(location.href);u.searchParams.set('hero',cur);history.replaceState(null,'',u)}
 sw.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(+b.dataset.i)});
 document.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey||e.defaultPrevented)return;var t=e.target;if(t&&(t.isContentEditable||/INPUT|TEXTAREA|SELECT/.test(t.tagName)))return;
  var j=K.indexOf(cur);if(e.key==='ArrowRight')set(K[(j+1)%K.length]);else if(e.key==='ArrowLeft')set(K[(j-1+K.length)%K.length]);else if(e.key==='h'||e.key==='H')sw.hidden=!sw.hidden});
 set(cur);
})();
