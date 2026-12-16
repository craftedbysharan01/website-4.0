/* Dec 15 (Partha, v587): ten hero concepts in different media, not colour swaps. Temporary review switcher
   (?hero=N, arrow keys, H hides). Only the active concept runs; WebGL ones load js/vendor/three.min.js on demand,
   pause when the hero is off screen and draw a single still frame under prefers-reduced-motion.
   Remove this file and css/hero-x.css's unused concepts once one is chosen. */
(function(){
 var N={110:'Cycle',100:'Red',101:'Red dark',71:'Sage',91:'Purple',92:'Ocean',93:'Slate',94:'Rose',95:'Indigo',96:'Dusk',97:'Mist',98:'Graphite',99:'Forest',72:'Horizon',73:'Live runs',74:'Orbit',75:'Lanes',76:'Floor',77:'Diffs',78:'Image',79:'Blueprint',80:'Agents',0:'Current',2:'Paper',11:'Purple',51:'Dunes',52:'Monolith',53:'Colonnade',54:'Moon sea',55:'Orbit',56:'Gallery',57:'Mist lake',58:'Eclipse',59:'Summits',60:'Ice'},K=[110]; /* v629 (Partha: scrap every earlier idea incl. Paper; ten completely different worlds): ten original 3D scenes rendered in Blender for this hero, assets/hero/*.jpg */ /* v626 (Partha): ten background options, all from the Platform hero texture family (tx-platform excluded) */ /* v610 (Partha): the seven extra backgrounds were rejected; Image is the strongest */ /* v598 (Partha): Drift and concepts 3-10 removed for good; new variations get new ids */
 var hero=document.querySelector('.hero'),bg=hero&&hero.querySelector('.bg');if(!bg)return;
 var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 var stage=null,stop=null,cur=71,vis=true;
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
 /* ===== v647 (Partha, 9:44 PM IST Dec 15): ten CODED hero backgrounds, no images or renders (except 78, the one photo variation).
    Each is a different composition of real product elements and motion around the unchanged centred hero.
    Everything sits in the side zones so the headline, prompt and logos stay clean. ===== */
 var IC={
  play:'<path d="M7 5l11 7-11 7z" fill="currentColor" stroke="none"/>',
  agent:'<rect x="5" y="7" width="14" height="11" rx="3"/><path d="M12 7V4M9 12h.01M15 12h.01"/>',
  test:'<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>',
  shield:'<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/>',
  rocket:'<path d="M5 15c-1 2-1 4-1 5 1 0 3 0 5-1M9 15l-3-3c1-4 5-9 12-9 0 7-5 11-9 12z"/><circle cx="14" cy="10" r="1.6"/>',
  pr:'<circle cx="6" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/><path d="M6 8v8M18 16V9a3 3 0 0 0-3-3h-3"/><path d="M14 4l-2 2 2 2"/>',
  code:'<path d="M9 8l-4 4 4 4M15 8l4 4-4 4"/>',
  plan:'<path d="M5 6h14M5 12h10M5 18h7"/>',
  check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  db:'<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>'};
 function ic(k){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+IC[k]+'</svg>'}
 var LOGO={"github": "<svg aria-hidden=\"true\" viewBox=\"0 0 18 18\" fill=\"none\"><g><path d=\"M9.00007 0.210938C4.0301 0.210938 0 4.24034 0 9.21101C0 13.1875 2.57878 16.5611 6.15481 17.7512C6.60459 17.8345 6.76976 17.5559 6.76976 17.3182C6.76976 17.1036 6.76132 16.3946 6.75752 15.6426C4.2537 16.187 3.72537 14.5807 3.72537 14.5807C3.31594 13.5404 2.72602 13.2638 2.72602 13.2638C1.90948 12.7052 2.78761 12.7167 2.78761 12.7167C3.69134 12.7801 4.16721 13.6441 4.16721 13.6441C4.96997 15.02 6.27272 14.6223 6.78628 14.3923C6.86707 13.8106 7.1003 13.4135 7.35771 13.1888C5.35866 12.9613 3.25723 12.1895 3.25723 8.74097C3.25723 7.75835 3.60879 6.95545 4.18451 6.32517C4.09106 6.09848 3.78302 5.18316 4.2717 3.94341C4.2717 3.94341 5.02748 3.70153 6.7474 4.86598C7.46529 4.66657 8.23521 4.56659 9.00007 4.56314C9.76493 4.56659 10.5355 4.6665 11.2547 4.86598C12.9725 3.7016 13.7272 3.94348 13.7272 3.94348C14.2171 5.18309 13.9089 6.09855 13.8155 6.32517C14.3925 6.95545 14.7417 7.75835 14.7417 8.74097C14.7417 12.1977 12.6363 12.9589 10.6322 13.1817C10.955 13.461 11.2426 14.0087 11.2426 14.8484C11.2426 16.0526 11.2322 17.0217 11.2322 17.3182C11.2322 17.5577 11.3942 17.8384 11.8504 17.7499C15.4245 16.5586 18 13.1862 18 9.21108C18 4.24034 13.9705 0.210938 9.00007 0.210938Z\" fill=\"#161614\"/></g></svg>", "jira": "<svg aria-hidden=\"true\" viewBox=\"0 0 18 18\" fill=\"none\"><g><path d=\"M17.2025 0H8.5575C8.55748 0.512487 8.6584 1.01996 8.85452 1.49344C9.05063 1.96692 9.33808 2.39713 9.70046 2.75951C10.0628 3.1219 10.4931 3.40935 10.9665 3.60546C11.44 3.80157 11.9475 3.9025 12.46 3.90248H14.0525V5.44008C14.0539 7.5934 15.7991 9.3387 17.9524 9.3401V0.749953C17.9524 0.335883 17.6168 0 17.2025 0Z\" fill=\"#2684FF\"/><path d=\"M12.925 4.30762H4.28003C4.28137 6.46094 6.02659 8.20623 8.17998 8.20764H9.77249V9.75016C9.77523 11.9035 11.5217 13.6476 13.675 13.6476V5.05771C13.675 4.6435 13.3392 4.30762 12.925 4.30762Z\" fill=\"url(#paint0_linear_176_4798)\"/><path d=\"M8.64499 8.6123H0C0 10.7676 1.74727 12.5148 3.90248 12.5148H5.49998V14.0523C5.50139 16.2037 7.24359 17.9482 9.39502 17.9523V9.36233C9.39502 8.94812 9.0592 8.6123 8.64499 8.6123Z\" fill=\"url(#paint1_linear_176_4798)\"/></g><defs><linearGradient id=\"paint0_linear_176_4798\" x1=\"13.49\" y1=\"4.32265\" x2=\"9.8349\" y2=\"8.13659\" gradientUnits=\"userSpaceOnUse\"><stop offset=\"0.18\" stop-color=\"#0052CC\"/><stop offset=\"1\" stop-color=\"#2684FF\"/></linearGradient><linearGradient id=\"paint1_linear_176_4798\" x1=\"9.45749\" y1=\"8.6548\" x2=\"5.22947\" y2=\"12.8146\" gradientUnits=\"userSpaceOnUse\"><stop offset=\"0.18\" stop-color=\"#0052CC\"/><stop offset=\"1\" stop-color=\"#2684FF\"/></linearGradient></defs></svg>", "figma": "<svg aria-hidden=\"true\" viewBox=\"0 0 18 18\" fill=\"none\"><g><path d=\"M6 18C7.656 18 9 16.656 9 15V12H6C4.344 12 3 13.344 3 15C3 16.656 4.344 18 6 18Z\" fill=\"#0ACF83\"/><path d=\"M3 9C3 7.344 4.344 6 6 6H9V12H6C4.344 12 3 10.656 3 9Z\" fill=\"#A259FF\"/><path d=\"M3 3C3 1.344 4.344 0 6 0H9V6H6C4.344 6 3 4.656 3 3Z\" fill=\"#F24E1E\"/><path d=\"M9 0H12C13.656 0 15 1.344 15 3C15 4.656 13.656 6 12 6H9V0Z\" fill=\"#FF7262\"/><path d=\"M15 9C15 10.656 13.656 12 12 12C10.344 12 9 10.656 9 9C9 7.344 10.344 6 12 6C13.656 6 15 7.344 15 9Z\" fill=\"#1ABCFE\"/></g></svg>", "aws": "<svg aria-hidden=\"true\" viewBox=\"0 0 18 18\" fill=\"none\"><g><path d=\"M5.09 7.51896C5.09 7.73953 5.11391 7.91834 5.15561 8.04947C5.20855 8.197 5.27228 8.34042 5.34629 8.47859C5.37611 8.52626 5.38799 8.57393 5.38799 8.6157C5.38799 8.67525 5.35227 8.73488 5.27479 8.7945L4.89932 9.04481C4.84567 9.0806 4.79202 9.09846 4.74428 9.09846C4.68472 9.09846 4.6251 9.06865 4.56547 9.015C4.4851 8.92876 4.41326 8.83495 4.35095 8.73488C4.29132 8.63363 4.2317 8.52028 4.16617 8.38324C3.70121 8.93154 3.11711 9.20571 2.41384 9.20576C1.91321 9.20576 1.51384 9.06267 1.22176 8.77664C0.929754 8.49047 0.780762 8.10902 0.780762 7.63223C0.780762 7.12563 0.959566 6.71438 1.32315 6.40444C1.68667 6.0945 2.1695 5.93953 2.7834 5.93953C2.98604 5.93953 3.19466 5.95739 3.41516 5.9872C3.63573 6.01702 3.86221 6.06469 4.10064 6.11834V5.68324C4.10064 5.23022 4.00522 4.91438 3.82044 4.72959C3.62975 4.54481 3.30786 4.45537 2.84893 4.45537C2.64032 4.45537 2.42579 4.47928 2.20522 4.53293C1.98465 4.58658 1.77013 4.65211 1.56151 4.73557C1.46617 4.77727 1.39466 4.8011 1.35289 4.81305C1.31113 4.82501 1.28139 4.83091 1.25755 4.83091C1.17409 4.83091 1.13239 4.77129 1.13239 4.64613V4.35405C1.13239 4.25871 1.14435 4.1872 1.17409 4.14551C1.2039 4.10374 1.25755 4.06205 1.34101 4.02035C1.54961 3.91301 1.79992 3.82359 2.09195 3.75211C2.3841 3.67462 2.69404 3.63891 3.02183 3.63891C3.73114 3.63891 4.2497 3.79978 4.58347 4.12167C4.91127 4.44349 5.07819 4.93223 5.07819 5.5879V7.51896H5.09ZM2.67013 8.42494C2.86686 8.42494 3.0695 8.38922 3.28403 8.31764C3.49862 8.24613 3.68938 8.115 3.85025 7.9362C3.94567 7.82299 4.01718 7.69784 4.05289 7.55475C4.08868 7.41173 4.11252 7.23884 4.11252 7.0362V6.78588C3.93176 6.74192 3.74869 6.70809 3.56415 6.68456C3.37833 6.66098 3.19122 6.64903 3.0039 6.64877C2.60453 6.64877 2.31252 6.72626 2.11586 6.8872C1.91919 7.04815 1.82378 7.27463 1.82378 7.57261C1.82378 7.85273 1.89529 8.06135 2.04428 8.20444C2.18736 8.35343 2.39598 8.42494 2.67013 8.42494ZM7.45623 9.06865C7.34893 9.06865 7.27743 9.05079 7.22975 9.00902C7.18208 8.9733 7.14032 8.88984 7.1046 8.77664L5.70397 4.16934C5.66811 4.05009 5.65025 3.97261 5.65025 3.93091C5.65025 3.83557 5.69793 3.78185 5.79334 3.78185H6.37743C6.49063 3.78185 6.56818 3.79978 6.60988 3.84148C6.65755 3.87727 6.69334 3.96073 6.72906 4.07393L7.73038 8.01966L8.66019 4.07393C8.69 3.95475 8.72579 3.87727 8.77339 3.84148C8.82114 3.80576 8.9046 3.78192 9.01189 3.78192H9.48868C9.60189 3.78192 9.67944 3.79978 9.72704 3.84148C9.77479 3.87727 9.81648 3.96073 9.84032 4.07393L10.7821 8.06733L11.8131 4.07393C11.8489 3.95475 11.8906 3.87727 11.9323 3.84148C11.98 3.80576 12.0575 3.78192 12.1648 3.78192H12.7191C12.8145 3.78192 12.8681 3.82959 12.8681 3.93091C12.8681 3.96073 12.8621 3.99054 12.8562 4.02626C12.8502 4.06198 12.8383 4.10972 12.8145 4.17532L11.378 8.78255C11.3423 8.9018 11.3005 8.97928 11.2528 9.015C11.2052 9.05079 11.1277 9.07463 11.0264 9.07463H10.5138C10.4006 9.07463 10.3231 9.05677 10.2753 9.015C10.2277 8.9733 10.186 8.89582 10.1621 8.77664L9.23823 4.93223L8.32037 8.77059C8.29063 8.88984 8.25484 8.96733 8.20717 9.00902C8.1595 9.05079 8.07604 9.06865 7.96881 9.06865H7.45623ZM15.1152 9.22959C14.8052 9.22959 14.4953 9.1938 14.1973 9.1223C13.8992 9.05079 13.6669 8.97323 13.5119 8.88394C13.4165 8.83022 13.3509 8.77066 13.3271 8.71702C13.3039 8.6644 13.2918 8.60759 13.2913 8.55009V8.24613C13.2913 8.12098 13.339 8.06135 13.4284 8.06135C13.4649 8.06149 13.5012 8.06754 13.5357 8.07928C13.5714 8.09123 13.6251 8.115 13.6847 8.13884C13.8952 8.23149 14.115 8.30142 14.3403 8.34745C14.5738 8.39479 14.8114 8.41875 15.0496 8.41896C15.4251 8.41896 15.7172 8.35343 15.9198 8.2223C16.1225 8.09116 16.2298 7.90048 16.2298 7.65607C16.2298 7.48922 16.1761 7.35211 16.0688 7.23884C15.9615 7.12556 15.7589 7.02431 15.4669 6.9289L14.6026 6.66073C14.1675 6.52362 13.8457 6.32098 13.6489 6.05273C13.4523 5.79047 13.3509 5.49846 13.3509 5.18852C13.3509 4.93821 13.4046 4.71766 13.5119 4.52688C13.6191 4.3362 13.7622 4.16934 13.941 4.03821C14.1198 3.9011 14.3225 3.79978 14.5609 3.72827C14.7992 3.65677 15.0496 3.62695 15.3118 3.62695C15.443 3.62695 15.5801 3.63293 15.7112 3.65079C15.8483 3.66865 15.9735 3.69248 16.0986 3.71632C16.2178 3.74613 16.3311 3.77595 16.4384 3.81173C16.5456 3.84745 16.6291 3.8832 16.6887 3.91896C16.7721 3.9667 16.8317 4.01437 16.8675 4.06802C16.9033 4.1157 16.9211 4.18125 16.9211 4.26469V4.54481C16.9211 4.66997 16.8735 4.73557 16.784 4.73557C16.7364 4.73557 16.6589 4.71166 16.5576 4.66399C16.2178 4.50902 15.8363 4.43154 15.4132 4.43154C15.0735 4.43154 14.8052 4.48519 14.6204 4.59846C14.4357 4.71166 14.3403 4.88456 14.3403 5.1289C14.3403 5.29582 14.3999 5.43884 14.5191 5.55211C14.6383 5.66538 14.8589 5.77859 15.1748 5.87991L16.0211 6.14815C16.4503 6.28526 16.7602 6.47595 16.945 6.72028C17.1298 6.96462 17.2192 7.24481 17.2192 7.55475C17.2192 7.81104 17.1655 8.04349 17.0642 8.24613C16.9569 8.44877 16.8138 8.62758 16.6291 8.77066C16.4443 8.91966 16.2238 9.02695 15.9675 9.10444C15.6992 9.1879 15.4191 9.22959 15.1152 9.22959Z\" fill=\"#252F3E\"/><path d=\"M16.2416 12.1259C14.2808 13.5743 11.4317 14.3432 8.9821 14.3432C5.54895 14.3432 2.45562 13.0736 0.119204 10.9637C-0.0655774 10.7968 0.101274 10.5704 0.321774 10.7014C2.84895 12.1677 5.96618 13.0558 9.19071 13.0558C11.3662 13.0558 13.7562 12.6028 15.9556 11.673C16.2834 11.5239 16.5635 11.8876 16.2416 12.1259ZM17.0583 11.1961C16.8079 10.8743 15.4013 11.0412 14.7635 11.1187C14.5728 11.1426 14.543 10.9756 14.7159 10.8505C15.8364 10.0637 17.6781 10.2902 17.8927 10.5524C18.1073 10.8207 17.833 12.6624 16.784 13.5445C16.6232 13.6816 16.4682 13.6101 16.5397 13.4313C16.7781 12.8412 17.3086 11.512 17.0583 11.1961Z\" fill=\"#FF9900\"/></g></svg>", "google-cloud": "<svg aria-hidden=\"true\" viewBox=\"0 0 18 18\" fill=\"none\"><g><path d=\"M11.9708 5.75287L13.5355 4.1882L13.6398 3.52937C10.7885 0.936741 6.25613 1.23072 3.68578 4.14278C2.9719 4.95158 2.44224 5.95994 2.15979 7.00119L2.72018 6.92223L5.84944 6.40614L6.09103 6.15913C7.48301 4.6304 9.83658 4.42473 11.4438 5.72544L11.9708 5.75287Z\" fill=\"#EA4335\"/><path d=\"M15.7644 6.95506C15.4048 5.63066 14.6664 4.44005 13.6398 3.5293L11.4438 5.7253C11.9014 6.09927 12.2682 6.57228 12.5164 7.10865C12.7646 7.64501 12.8878 8.23074 12.8767 8.82165V9.21146C13.956 9.21146 14.8312 10.0865 14.8312 11.1659C14.8312 12.2453 13.9561 13.0984 12.8767 13.0984H8.96233L8.578 13.5156V15.8599L8.96233 16.2277H12.8766C15.6842 16.2495 17.978 14.0132 17.9999 11.2057C18.0064 10.3678 17.8058 9.54132 17.4158 8.79974C17.0257 8.05816 16.4585 7.42447 15.7644 6.95506Z\" fill=\"#4285F4\"/><path d=\"M5.0533 16.2278H8.96219V13.0985H5.0533C4.7766 13.0984 4.50319 13.0385 4.25181 12.9229L3.69726 13.093L2.12162 14.6577L1.98438 15.1902C2.86799 15.8574 3.94609 16.2326 5.0533 16.2278Z\" fill=\"#34A853\"/><path d=\"M5.05338 6.07715C2.2458 6.09381 -0.0166421 8.38347 9.22373e-05 11.1911C0.00470282 11.9648 0.18585 12.7272 0.529731 13.4203C0.873613 14.1134 1.37116 14.7188 1.98445 15.1905L4.25189 12.9232C3.26822 12.4787 2.83101 11.3211 3.27546 10.3374C3.7199 9.35371 4.8776 8.91651 5.8612 9.36088C6.29465 9.55674 6.6418 9.90392 6.83763 10.3374L9.10507 8.06995C8.62916 7.4478 8.01578 6.94418 7.31289 6.59848C6.61001 6.25278 5.83667 6.07431 5.05338 6.07715Z\" fill=\"#FBBC05\"/></g></svg>", "mcp": "<svg aria-hidden=\"true\" viewBox=\"0 0 18 18\" fill=\"none\"><g><path d=\"M12.5944 0.915663C13.3175 1.63882 13.6124 2.62819 13.4789 3.56842C14.4191 3.43484 15.4084 3.72973 16.1319 4.45314L16.1684 4.48964C17.3893 5.71055 17.3893 7.69011 16.1684 8.91101L9.77034 15.3091C9.73129 15.3482 9.70935 15.4012 9.70935 15.4564C9.70935 15.5117 9.73129 15.5646 9.77034 15.6037L11.0841 16.9175C11.3283 17.1618 11.3283 17.5576 11.0841 17.8019C10.8399 18.046 10.444 18.046 10.1998 17.8019L8.88613 16.488C8.31632 15.9183 8.31632 14.9945 8.88613 14.4248L15.2841 8.02674C16.0167 7.29417 16.0167 6.10648 15.2838 5.3736L15.2473 5.33709C14.5239 4.61368 13.3566 4.60465 12.622 5.30994L12.5944 5.33709L7.25185 10.6796C7.00769 10.9238 6.61181 10.9238 6.36764 10.6796C6.12341 10.4354 6.12341 10.0395 6.36764 9.79535L11.7101 4.45282C12.4427 3.72019 12.4427 2.53257 11.7101 1.79994C10.9776 1.06743 9.78985 1.06743 9.05729 1.79994L1.9831 8.87425C1.73887 9.11842 1.34299 9.11842 1.09882 8.87425C0.854592 8.63008 0.854592 8.23415 1.09882 7.98998L8.17301 0.915726C9.39398 -0.305242 11.3735 -0.305305 12.5944 0.915663ZM10.8259 2.68434C11.0701 2.92851 11.0701 3.32438 10.8259 3.56855L5.5939 8.80055C4.86127 9.53312 4.86127 10.7208 5.5939 11.4534C6.3264 12.1859 7.51415 12.1859 8.24672 11.4534L13.4787 6.22143C13.7229 5.97726 14.1188 5.97726 14.3629 6.22143C14.6072 6.4656 14.6072 6.86154 14.3629 7.10564L9.13093 12.3377C7.91009 13.5585 5.93053 13.5585 4.70956 12.3377C3.48872 11.1167 3.48872 9.13718 4.70956 7.91627L9.94156 2.68427C10.1858 2.44011 10.5817 2.44017 10.8259 2.68434Z\" fill=\"black\"/></g></svg>"};
 function base(st,cls){st.classList.add('hx-k',cls);var g=el('hk-gr');st.appendChild(g);return fitTo(st)}
 function node(kind,k,title,sub,rows,cls){var d=el('hk-node '+(cls||''));
  d.innerHTML='<header><span class="kk kk-'+kind+'">'+ic(k)+'</span>'+kind.charAt(0).toUpperCase()+kind.slice(1)+'<i class="st"></i></header><div class="in"><b>'+title+'</b><span>'+sub+'</span>'+(rows?'<dl>'+rows.map(function(r){return '<dt>'+r[0]+'</dt><dd>'+r[1]+'</dd>'}).join('')+'</dl>':'')+'</div>';return d}
 function place(d,x,y){d.style.left=x;d.style.top=y;return d}
 function wires(st,pairs,ortho){ // pairs: [elA, sideA, elB|point, sideB]
  var ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('class','hk-wire');st.insertBefore(svg,st.children[1]||null);
  function pt(e,s){if(e.x!==undefined)return [e.x*st.clientWidth,e.y*st.clientHeight];var a=st.getBoundingClientRect(),r=e.getBoundingClientRect(),x=r.left-a.left,y=r.top-a.top;
   if(s==='B'||s==='T')return [x+r.width*.72,s==='B'?y+r.height:y];if(s==='l35')return [x-130,y+r.height*.35];if(s==='b30')return [x+r.width*.3,y+r.height];return s==='r'?[x+r.width,y+r.height/2]:s==='l'?[x,y+r.height/2]:s==='b'?[x+r.width/2,y+r.height]:[x+r.width/2,y]}
  function draw(){svg.innerHTML='';svg.setAttribute('viewBox','0 0 '+st.clientWidth+' '+st.clientHeight);
   pairs.forEach(function(p,i){var A=pt(p[0],p[1]),B=(p[3]==='X'||p[3]==='X2')?[st.clientWidth+24,A[1]]:pt(p[2],p[3]),dx=Math.max(40,Math.abs(B[0]-A[0])*.5),v=(p[1]==='b'||p[1]==='t');
    var c1=v?[A[0],A[1]+(p[1]==='b'?1:-1)*Math.abs(B[1]-A[1])*.5]:[A[0]+(p[1]==='l'?-dx:dx),A[1]],c2=(p[3]==='t'||p[3]==='b')?[B[0],B[1]+(p[3]==='t'?-1:1)*Math.abs(B[1]-A[1])*.5]:[B[0]+(p[3]==='l'?-dx:dx),B[1]];
    var d='M'+A+' C'+c1+' '+c2+' '+B;
    if(p[3]==='X2'){var Y=A[1]+64;B=[st.clientWidth+24,Y];d='M'+A+' L'+A[0]+','+(Y-10)+' Q'+A[0]+','+Y+' '+(A[0]+10)+','+Y+' L'+B;}
    if(ortho&&p[3]!=='X2'){var my=Math.round((A[1]+B[1])/2),sx=B[0]>A[0]?1:-1,r=Math.min(10,Math.abs(B[0]-A[0])/2,Math.abs(B[1]-A[1])/4);
     d=Math.abs(B[0]-A[0])<2?('M'+A+' L'+B):('M'+A+' L'+A[0]+','+(my-r)+' Q'+A[0]+','+my+' '+(A[0]+sx*r)+','+my+' L'+(B[0]-sx*r)+','+my+' Q'+B[0]+','+my+' '+B[0]+','+(my+r)+' L'+B);}
    svg.insertAdjacentHTML('beforeend','<path class="w" d="'+d+'"/><path class="f" pathLength="100" style="animation-delay:'+(-i*1.3)+'s" d="'+d+'"/><circle cx="'+A[0]+'" cy="'+A[1]+'" r="3.2"/><circle cx="'+B[0]+'" cy="'+B[1]+'" r="3.2"/>')})}
  requestAnimationFrame(function(){requestAnimationFrame(draw)});var ro=new ResizeObserver(draw);ro.observe(st);addEventListener('resize',draw);
  return function(){ro.disconnect();removeEventListener('resize',draw)}}
 function dots(st,list){list.forEach(function(p){var d=el('hk-dp');d.style.cssText='left:'+p[0]+';top:'+p[1]+';width:'+p[2]+';height:'+p[3];st.appendChild(d)})}
 function every(ms,fn){if(RM){fn();return function(){}}fn();var t=setInterval(function(){if(vis&&!document.hidden)fn()},ms);return function(){clearInterval(t)}}
 function all(){var a=[].slice.call(arguments);return function(){a.forEach(function(f){f&&f()})}}

 // 71 Nodes (v648, Partha): only the workflow node OUTLINES, no text, ~10% opacity, wires with slow moving light. Pure background.
 function shell(){return el('hk-node hk-ol','<header><i class="kk"></i><i class="ln" style="width:38%"></i><i class="st"></i></header><div class="in"><i class="ln" style="width:70%"></i><i class="ln s" style="width:48%"></i><i class="sep"></i><i class="ln s" style="width:84%"></i><i class="ln s" style="width:62%"></i></div>')}
 C[71]=function(st){var f=base(st,'hk-nodes');st.insertAdjacentHTML('afterbegin','<i class="hk-bgim"></i><i class="hk-bgsc"></i>');dots(st,[['1%','12%','19%','74%'],['82%','20%','17%','40%']]);var dq=st.querySelectorAll('.hk-dp');dq.forEach(function(d){d.classList.add('hk-dp--n')});
  var s=el('hx-side');st.appendChild(s);
  // v651: uneven, one-sided chain; left reads, right dissolves into the background (not mirrored)
  // v679 (Partha): left = two cards only; right card keeps its place and a straight line leaves it at 35% of its height and runs off the screen, with light moving right
  var P=[['1.6%','30%',.95,.13,'hk-lc'],['-64px','66%',.9,.17,'hk-lc'],['calc(100% - 140px)','31%',1,.2,'hk-rc']],N=P.map(function(p,i){var n=place(shell(),p[0],p[1]);n.style.setProperty('--s',p[2]);n.style.setProperty('--o',p[3]);if(p[4])n.classList.add(p[4]);n.style.animationDelay=(-i*2.3)+'s';s.appendChild(n);return n});
  var w=wires(s,[[N[0],'B',N[1],'T'],[N[2],'b30',null,'X2']],1);
  return all(f,w)};
 // v654 (Partha: 10 colour variations of the Nodes background): same Nodes hero, the texture swaps to another Platform hero texture
 var NB={100:'hero-red',101:'hero-red-dark',91:'workflows-and-agents',92:'idp',93:'integrations',94:'delivery-intelligence',95:'why-revolte',96:'solutions',97:'workflows',98:'contact',99:'governance'};
 Object.keys(NB).forEach(function(k){C[k]=function(st){var r=C[71](st);var im=st.querySelector('.hk-bgim');if(im)im.style.backgroundImage='url(assets/img/tx-'+NB[k]+'.jpg)';return r}});
 // v657 (Partha): one hero that very slowly turns Red -> Sage -> Ocean and repeats (~2 min per full cycle)
 C[110]=function(st){var r=C[71](st);var im=st.querySelector('.hk-bgim');if(im){var W=document.createElement('i');W.className='hk-cycw';im.parentNode.insertBefore(W,im);var L=['delivery-intelligence','context-studio','idp'].map(function(t,k){var l=document.createElement('i');l.className='hk-bgim hk-cyc'+(k===0?' on':'');l.style.backgroundImage='url(assets/img/tx-'+t+'.jpg)';W.appendChild(l);return l});im.remove();
  // v690: the outgoing colour turns its hue toward the next one (rose via amber to sage, sage to ocean, ocean via violet to rose) while the next fades in late, so the blend never passes through grey. v677: smooth crossfade. The next colour fades in ON TOP of the current one, which stays fully lit underneath, so the hero never dims.
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){var i=0,z=1;var t=setInterval(function(){var cur=L[i];i=(i+1)%L.length;var nx=L[i];nx.style.transition='none';nx.style.opacity='0';nx.style.zIndex=++z;void nx.offsetWidth;nx.style.transition='';nx.classList.add('on');nx.style.opacity='';var D=[169,50,141][(i+L.length-1)%L.length];cur.style.transition='filter 6s cubic-bezier(.45,0,.55,1)';cur.style.filter='hue-rotate('+D+'deg)';setTimeout(function(){cur.style.transition='none';cur.classList.remove('on');cur.style.filter=''},6200)},30000);return all(r,function(){clearInterval(t)})}}return r};
 // 72 Horizon: a planet-scale arc of light below the logos, sparse stars, a slow dawn
 C[72]=function(st){var f=base(st,'hk-hz');dots(st,[['4%','6%','30%','40%'],['68%','10%','28%','36%']]);
  st.insertAdjacentHTML('beforeend','<i class="hk-hz__glow"></i><i class="hk-hz__arc"></i><i class="hk-hz__rim"></i><i class="hk-hz__sun"></i>');return f};

 // 73 Live runs: run log streaming on the left, events stacking on the right
 C[73]=function(st){var f=base(st,'hk-live');var s=el('hx-side');st.appendChild(s);
  var L=el('hk-log');s.appendChild(L);var Rt=el('hk-ev');s.appendChild(Rt);
  var log=['$ revolte run plan-feature','→ reading 3 repos','→ spec: checkout v2','✓ plan approved by @maya','→ branch feat/checkout-v2','→ writing 14 files','→ running unit tests','✓ 412 tests passed','→ security scan','✓ no new findings','→ opening pull request','✓ PR #482 ready for review','→ preview deploy','✓ pr-482.preview.dev'],li=0;
  var ev=[['pr','PR #482 opened','checkout-v2 · 14 files'],['check','Tests passed','412 of 412 · 3m 12s'],['shield','Security review','No new findings'],['rocket','Preview live','pr-482.preview.dev'],['agent','Agent picked up','JIRA-2291 · Refund flow'],['code','Upgrade merged','react 19 · 6 repos']],ei=0;
  for(var q=0;q<8;q++){var p0=document.createElement('p');p0.textContent=log[li++];if(p0.textContent[0]==='✓')p0.className='ok';L.appendChild(p0)}
  var a=every(900,function(){var p=document.createElement('p');var t=log[li++%log.length];p.textContent=t;if(t[0]==='✓')p.className='ok';L.appendChild(p);while(L.children.length>11)L.removeChild(L.firstChild)});
  for(var q2=0;q2<3;q2++){var e0=ev[ei++],d0=el('hk-evc','<span class="ei">'+ic(e0[0])+'</span><div><b>'+e0[1]+'</b><span>'+e0[2]+'</span></div><time>'+((3-q2)*2)+'s</time>');Rt.prepend(d0)}
  var b=every(2200,function(){var e=ev[ei++%ev.length],d=el('hk-evc','<span class="ei">'+ic(e[0])+'</span><div><b>'+e[1]+'</b><span>'+e[2]+'</span></div><time>now</time>');Rt.prepend(d);[].forEach.call(Rt.children,function(c,k){var t=c.querySelector('time');if(k)t.textContent=(k*2)+'s'});while(Rt.children.length>4)Rt.removeChild(Rt.lastChild)});
  return all(f,a,b)};

 // 74 Orbit: the tools Revolte connects to, orbiting the prompt on fine rings
 C[74]=function(st){var f=base(st,'hk-orb');var o=el('hk-orbs');st.appendChild(o);var keys=Object.keys(LOGO);
  [[24,2,70],[35,3,100],[47,4,140]].forEach(function(r,ri){var ring=el('hk-ring');ring.style.cssText='--r:'+r[0]+'vw;--d:'+r[2]+'s';o.appendChild(ring);
   for(var k=0;k<r[1];k++){var lg=keys[(ri*3+k)%keys.length],t=el('hk-sat','<span>'+LOGO[lg]+'</span>');t.style.setProperty('--a',(k*(360/r[1])+ri*40)+'deg');ring.appendChild(t)}});
  return f};

 // 75 Lanes: five pipeline lanes cross the hero; work packets travel through them
 C[75]=function(st){var f=base(st,'hk-lanes');var s=el('hk-ln');st.appendChild(s);
  [['Plan',22],['Build',36],['Test',62],['Review',74],['Ship',86]].forEach(function(l,i){var d=el('hk-lane','<em>'+l[0]+'</em><b>'+(['14','9','412','6','3'][i])+'</b>');d.style.top=l[1]+'%';
   for(var k=0;k<3;k++){var p=el('pk');p.style.animationDelay=(-(k*4.3+i*1.7))+'s';p.style.animationDuration=(10+i*1.6)+'s';d.appendChild(p)}s.appendChild(d)});return f};

 // 76 Floor: a perspective grid of repos; cells light up as runs finish
 C[76]=function(st){var f=base(st,'hk-floor');st.insertAdjacentHTML('beforeend','<i class="hk-fl__sky"></i><div class="hk-fl"><div class="hk-fl__p"></div></div><i class="hk-fl__hz"></i>');
  var p=st.querySelector('.hk-fl__p'),cells=[];for(var i=0;i<26;i++){var c=document.createElement('i');var x=Math.floor(Math.random()*40),y=Math.floor(Math.random()*14);c.style.cssText='left:'+(x*2.5)+'%;top:'+(y*(100/14))+'%';p.appendChild(c);cells.push(c)}
  var t=every(500,function(){var c=cells[Math.floor(Math.random()*cells.length)];c.classList.remove('on');void c.offsetWidth;c.classList.add('on')});return all(f,t)};

 // 77 Diffs: code changes drift up both sides, added lines green, removed lines red
 C[77]=function(st){var f=base(st,'hk-diff');var s=el('hx-side');st.appendChild(s);
  var A=['@@ checkout/pay.ts @@','- const total = sum(items)','+ const total = sum(items, tax)','+ if (!card) throw new PayError()','  return charge(total)','@@ api/orders.go @@','- func List(ctx) []Order','+ func List(ctx, page) []Order','+   limit := page.Size','  rows := db.Query(q)','@@ web/Cart.tsx @@','- <Button onClick={pay}>','+ <Button onClick={pay} loading={busy}>'],
      B=['@@ package.json @@','- "react": "18.3.1"','+ "react": "19.1.0"','@@ infra/main.tf @@','- instance_type = "t3.large"','+ instance_type = "t4g.large"','@@ tests/refund.spec.ts @@','+ it("refunds partial orders")','+   expect(res.status).toBe(200)','@@ .github/ci.yml @@','- node: 18','+ node: 22'];
  function col(lines,cls){var c=el('hk-dc '+cls),h='';for(var r=0;r<2;r++)lines.forEach(function(l){h+='<p class="'+(l[0]==='+'?'a':l[0]==='-'?'d':l[0]==='@'?'h':'')+'">'+l.replace(/</g,'&lt;')+'</p>'});c.innerHTML='<div>'+h+'</div>';s.appendChild(c)}
  col(A,'l');col(B,'r');return f};

 // 78 Image: the one photo variation (swap the file to change it)
 C[78]=C[11];

 // 79 Blueprint: architecture drawn in fine lines on a technical grid
 C[79]=function(st){var f=base(st,'hk-bp');var s=el('hx-side');st.appendChild(s);
  function box(t,sub,x,y,cls){var d=el('hk-bx '+(cls||''),'<b>'+t+'</b><span>'+sub+'</span>');return place(d,x,y)}
  var a=box('api-gateway','edge · 3 regions','3%','22%'),b=box('orders-svc','go · 14 endpoints','6%','48%','is-hot'),c=box('postgres','primary + 2 replicas','2.5%','74%'),
      d=box('checkout-web','next.js · react 19','81%','20%','is-hot'),e=box('event-bus','kafka · 6 topics','78.5%','47%'),g=box('payments','pci scope','82%','74%');
  [a,b,c,d,e,g].forEach(function(n){s.appendChild(n)});
  s.insertAdjacentHTML('beforeend','<i class="hk-tick t1">1440</i><i class="hk-tick t2">REV 2.0</i>');
  var w=wires(s,[[a,'b',b,'t'],[b,'b',c,'t'],[d,'b',e,'t'],[e,'b',g,'t'],[b,'r',{x:.215,y:.55},'l'],[{x:.785,y:.52},'r',e,'l']]);return all(f,w)};

 // 80 Agents: agent chips arrive from both edges on curved paths and dock beside the prompt
 C[80]=function(st){var f=base(st,'hk-ag');dots(st,[['3%','12%','24%','30%'],['76%','58%','22%','34%']]);var s=el('hx-side');st.appendChild(s);
  var A=[['plan','Planner'],['code','Coder'],['test','Tester'],['shield','Security'],['pr','Reviewer'],['rocket','Release']],items=[];
  A.forEach(function(a,i){var d=el('hk-chip','<span>'+ic(a[0])+'</span>'+a[1]);s.appendChild(d);items.push({el:d,side:i%2,lane:Math.floor(i/2),off:i*0.37})});
  var raf=0,t0=performance.now();function fr(now){raf=requestAnimationFrame(fr);if(!vis||document.hidden)return;var W=st.clientWidth,H=st.clientHeight,T=(now-t0)/1000;
   items.forEach(function(it){var p=((T*0.07+it.off)%1),e=p<.7?p/.7:1,y0=H*(.2+it.lane*.25),x0=it.side?W+40:-160,x1=it.side?W*.79+10:W*.21-150,ex=1-Math.pow(1-e,3);
    var x=x0+(x1-x0)*ex,y=y0+Math.sin(ex*Math.PI)*(it.side?-40:40)+(p>.7?Math.sin(T*2+it.off*9)*3:0),o=p<.08?p/.08:p>.92?(1-p)/.08:1;
    it.el.style.transform='translate('+x+'px,'+y+'px)';it.el.style.opacity=o;it.el.classList.toggle('is-dock',p>.7)})}
  if(RM){fr(performance.now()+9000);cancelAnimationFrame(raf)}else raf=requestAnimationFrame(fr);return all(f,function(){cancelAnimationFrame(raf)})};
 function mount(i){if(stop){stop();stop=null}if(stage){stage.remove();stage=null}
  if(!i||!C[i])return;stage=el('hx-st');stage.setAttribute('aria-hidden','true');var f=bg.querySelector('.fade');bg.insertBefore(stage,f||null);
  stop=C[i](stage)||null}

 /* ---------- review switcher ---------- */
 var q=new URLSearchParams(location.search).get('hero');
 try{var s=localStorage.getItem('rv-hero6');if(s!==null)cur=+s}catch(e){}
 if(q!==null&&!isNaN(+q))cur=+q;
 var sw=document.createElement('nav');sw.className='hx-sw';sw.setAttribute('aria-label','Hero concepts');
 sw.innerHTML='<span>Hero</span>'+K.map(function(i,j){return '<button type="button" data-i="'+i+'">'+(j+1)+' '+N[i]+'</button>'}).join('');
 sw.hidden=K.length<2;document.body.appendChild(sw);
 function set(i){if(K.indexOf(i)<0)i=K[0];cur=i;document.documentElement.setAttribute('data-hero',(TX[cur]||R3[cur]||cur>=71)?11:cur);mount(cur);
  [].forEach.call(sw.querySelectorAll('button'),function(b){var on=+b.dataset.i===cur;b.setAttribute('aria-pressed',on);if(on&&b.scrollIntoView)b.scrollIntoView({block:'nearest',inline:'nearest'})});
  try{localStorage.setItem('rv-hero6',cur)}catch(e){}
  var u=new URL(location.href);u.searchParams.set('hero',cur);history.replaceState(null,'',u)}
 sw.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(+b.dataset.i)});
 document.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey||e.defaultPrevented)return;var t=e.target;if(t&&(t.isContentEditable||/INPUT|TEXTAREA|SELECT/.test(t.tagName)))return;
  var j=K.indexOf(cur);if(e.key==='ArrowRight')set(K[(j+1)%K.length]);else if(e.key==='ArrowLeft')set(K[(j-1+K.length)%K.length]);else if(e.key==='h'||e.key==='H')sw.hidden=!sw.hidden});
 set(cur);
})();
