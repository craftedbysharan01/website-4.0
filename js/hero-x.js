/* Dec 15 (Partha, v587): ten hero concepts in different media, not colour swaps. Temporary review switcher
   (?hero=N, arrow keys, H hides). Only the active concept runs; WebGL ones load js/vendor/three.min.js on demand,
   pause when the hero is off screen and draw a single still frame under prefers-reduced-motion.
   Remove this file and css/hero-x.css's unused concepts once one is chosen. */
(function(){
 var N={0:'Current',2:'Paper',11:'Purple',51:'Dunes',52:'Monolith',53:'Colonnade',54:'Moon sea',55:'Orbit',56:'Gallery',57:'Mist lake',58:'Eclipse',59:'Summits',60:'Ice'},K=[51,52,53,54,55,56,57,58,59,60]; /* v629 (Partha: scrap every earlier idea incl. Paper; ten completely different worlds): ten original 3D scenes rendered in Blender for this hero, assets/hero/*.jpg */ /* v626 (Partha): ten background options, all from the Platform hero texture family (tx-platform excluded) */ /* v610 (Partha): the seven extra backgrounds were rejected; Image is the strongest */ /* v598 (Partha): Drift and concepts 3-10 removed for good; new variations get new ids */
 var hero=document.querySelector('.hero'),bg=hero&&hero.querySelector('.bg');if(!bg)return;
 var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 var stage=null,stop=null,cur=51,vis=true;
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
 var TX={41:'context-studio',42:'idp',43:'integrations',44:'delivery-intelligence',45:'why-revolte',46:'solutions',47:'workflows',48:'contact',49:'governance'};
 Object.keys(TX).forEach(function(k){C[k]=function(st){st.classList.add('hx-pho');var im=el('im');im.style.backgroundImage='url(assets/img/tx-'+TX[k]+'.jpg)';st.append(im,el('sc'));return fitTo(st)}});
 // v629: rendered 3D worlds. LT = light scenes (dark text).
 var R3={51:'dunes',52:'monolith',53:'colonnade',54:'ocean',55:'planet',56:'gallery',57:'mist-lake',58:'eclipse',59:'summits',60:'ice'},LT={56:1,59:1};
 Object.keys(R3).forEach(function(k){C[k]=function(st){st.classList.add('hx-pho','hx-3d','hx-3d--'+R3[k]);var im=el('im');im.style.backgroundImage='url(assets/hero/'+R3[k]+'.jpg)';st.append(im,el('sc'));var f=fitTo(st),l=LT[k]?light(true):null;return function(){f();l&&l()}}});
 // v608 (Partha): BACKGROUND variations only; the layout never changes. Each is a different thing a hero background can be.
 function simple(cls,html,isLight){return function(st){st.classList.add(cls);if(html)st.innerHTML=html;var f=fitTo(st),l=isLight?light(true):null;return function(){f();l&&l()}}}
 C[31]=simple('hx-noir','<i class="g"></i>');                         // material: black, grey light, grain
 C[32]=simple('hx-grid','<i class="l"></i><i class="c c1"></i><i class="c c2"></i><i class="c c3"></i><i class="c c4"></i>'); // structure: ruled grid
 C[33]=function(st){st.classList.add('hx-cv');var f=fitTo(st),src=document.querySelector('.mfeat .mfv svg'); // product: the workflow canvas
  if(src){['s sl','s sr'].forEach(function(k){var d=el(k),c=src.cloneNode(true);c.removeAttribute('width');c.removeAttribute('height');d.appendChild(c);st.appendChild(d)})}return f};
 C[34]=simple('hx-hz','<i class="o"></i><i class="g"></i>');           // light: a horizon arc
 C[35]=simple('hx-cf','<i class="im"></i><i class="g"></i>');          // colour: grainy colour field
 C[36]=simple('hx-ln','<i class="d"></i>',true);                       // drawing: line illustration on light
 C[37]=simple('hx-day','<i class="im"></i>',true);                     // light theme photo: daylight sky
 function mount(i){if(stop){stop();stop=null}if(stage){stage.remove();stage=null}
  if(!i||!C[i])return;stage=el('hx-st');stage.setAttribute('aria-hidden','true');var f=bg.querySelector('.fade');bg.insertBefore(stage,f||null);
  stop=C[i](stage)||null}

 /* ---------- review switcher ---------- */
 var q=new URLSearchParams(location.search).get('hero');
 try{var s=localStorage.getItem('rv-hero5');if(s!==null)cur=+s}catch(e){}
 if(q!==null&&!isNaN(+q))cur=+q;
 var sw=document.createElement('nav');sw.className='hx-sw';sw.setAttribute('aria-label','Hero concepts');
 sw.innerHTML='<span>Hero</span>'+K.map(function(i,j){return '<button type="button" data-i="'+i+'">'+(j+1)+' '+N[i]+'</button>'}).join('');
 document.body.appendChild(sw);
 function set(i){if(K.indexOf(i)<0)i=51;cur=i;document.documentElement.setAttribute('data-hero',(TX[cur]||R3[cur])?11:cur);mount(cur);
  [].forEach.call(sw.querySelectorAll('button'),function(b){var on=+b.dataset.i===cur;b.setAttribute('aria-pressed',on);if(on&&b.scrollIntoView)b.scrollIntoView({block:'nearest',inline:'nearest'})});
  try{localStorage.setItem('rv-hero5',cur)}catch(e){}
  var u=new URL(location.href);u.searchParams.set('hero',cur);history.replaceState(null,'',u)}
 sw.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(+b.dataset.i)});
 document.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey||e.defaultPrevented)return;var t=e.target;if(t&&(t.isContentEditable||/INPUT|TEXTAREA|SELECT/.test(t.tagName)))return;
  var j=K.indexOf(cur);if(e.key==='ArrowRight')set(K[(j+1)%K.length]);else if(e.key==='ArrowLeft')set(K[(j-1+K.length)%K.length]);else if(e.key==='h'||e.key==='H')sw.hidden=!sw.hidden});
 set(cur);
})();
