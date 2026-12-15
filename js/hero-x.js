/* Dec 15 (Partha, v587): ten hero concepts in different media, not colour swaps. Temporary review switcher
   (?hero=N, arrow keys, H hides). Only the active concept runs; WebGL ones load js/vendor/three.min.js on demand,
   pause when the hero is off screen and draw a single still frame under prefers-reduced-motion.
   Remove this file and css/hero-x.css's unused concepts once one is chosen. */
(function(){
 var N=['Current','Drift','Paper','Chrome','Terrain','Silk','Monolith','Live runs','Cloud','Kinetic','Fluted glass'];
 var hero=document.querySelector('.hero'),bg=hero&&hero.querySelector('.bg');if(!bg)return;
 var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 var stage=null,stop=null,cur=1,vis=true;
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

 /* ---------- the ten concepts ---------- */
 var C={};
 // 1 Drift: real landscape, slow camera drift, a motion-blurred pass streaking across
 C[1]=function(st){st.classList.add('hx-drift');st.append(el('a'),el('b'),el('hx-vg'),el('hx-gr'))};
 // 2 Paper: plain white, two hairlines framing the content
 C[2]=function(st){st.classList.add('hx-paper');st.append(el('ln'));var H=document.documentElement;
  function upd(){var b=hero.getBoundingClientRect();H.classList.toggle('hx-navlight',b.top<=30&&b.bottom>30)}upd();addEventListener('scroll',upd,{passive:true});
  return function(){removeEventListener('scroll',upd);H.classList.remove('hx-navlight')}};
 // 3 Chrome: a liquid-metal form, slowly breathing (Three.js, matcap chrome)
 C[3]=function(st){st.append(el('hx-vg'));return gl(st,function(T,r){
  var c=document.createElement('canvas');c.width=c.height=512;var x=c.getContext('2d'),g;
  g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,'#f2f2f4');g.addColorStop(.36,'#8c8c93');g.addColorStop(.5,'#141416');g.addColorStop(.62,'#4a4a50');g.addColorStop(1,'#09090a');
  x.fillStyle=g;x.fillRect(0,0,512,512);
  g=x.createRadialGradient(170,140,4,170,140,150);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,512,512);
  g=x.createRadialGradient(256,256,180,256,256,256);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.9,'rgba(0,0,0,.35)');g.addColorStop(1,'rgba(220,220,230,.8)');x.fillStyle=g;x.fillRect(0,0,512,512);
  var tex=new T.CanvasTexture(c),sc=new T.Scene(),cam=new T.PerspectiveCamera(32,1,.1,100);cam.position.set(0,0,7.4);
  var u={t:{value:0},mc:{value:tex}};
  var m=new T.Mesh(new T.IcosahedronGeometry(1.55,72),new T.ShaderMaterial({uniforms:u,
   vertexShader:'uniform float t;varying vec3 vN;'+NOISE+'float d(vec3 p){return sn(p*.9+vec3(0.,0.,t*.18))*.32+sn(p*2.1-vec3(t*.12))*.08;}'+
    'void main(){vec3 n=normalize(position);vec3 p=position+n*d(position);vec3 tg=normalize(cross(n,vec3(0.,1.,.01)));vec3 bt=cross(n,tg);float e=.02;'+
    'vec3 pa=position+tg*e;pa+=normalize(pa)*d(pa);vec3 pb=position+bt*e;pb+=normalize(pb)*d(pb);vec3 nn=normalize(cross(pa-p,pb-p));'+
    'vN=normalize(normalMatrix*nn);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}',
   fragmentShader:'uniform sampler2D mc;varying vec3 vN;void main(){vec2 uv=vN.xy*.495+.5;vec3 col=texture2D(mc,uv).rgb;gl_FragColor=vec4(col*.62,1.);}'}));
  sc.add(m);
  return {resize:function(w,h){cam.aspect=w/h;var s=Math.min(.78,w/h*.62);m.scale.setScalar(Math.max(.42,s));m.position.set(w<700?.0:1.9,w<700?-1.5:-.45,0);cam.updateProjectionMatrix()},
   frame:function(t){u.t.value=t;m.rotation.y=t*.07;m.rotation.x=Math.sin(t*.1)*.15;r.render(sc,cam)}}})};
 // 4 Terrain: a field of light points rolling toward the horizon (Three.js points)
 C[4]=function(st){st.append(el('hx-vg'));return gl(st,function(T,r){
  var sc=new T.Scene(),cam=new T.PerspectiveCamera(48,1,.1,200);cam.position.set(0,2.4,9);cam.lookAt(0,.6,-10);
  var W=300,H=150,pos=new Float32Array(W*H*3),i=0;for(var z=0;z<H;z++)for(var xx=0;xx<W;xx++){pos[i++]=(xx/(W-1)-.5)*60;pos[i++]=0;pos[i++]=-z*.42+8}
  var geo=new T.BufferGeometry();geo.setAttribute('position',new T.BufferAttribute(pos,3));var u={t:{value:0},pr:{value:r.getPixelRatio()}};
  sc.add(new T.Points(geo,new T.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,
   vertexShader:'uniform float t,pr;varying float vA;'+NOISE+'void main(){vec3 p=position;float h=sn(vec3(p.x*.09,p.z*.09+t*.12,t*.05))*1.35+sn(vec3(p.x*.25,p.z*.25-t*.2,1.))*.25;p.y=h;'+
    'vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;float dz=-mv.z;gl_PointSize=pr*clamp(26./dz,.6,3.2);'+
    'vA=smoothstep(64.,10.,dz)*smoothstep(1.5,5.,dz)*(.35+.65*smoothstep(-.6,1.2,h));}',
   fragmentShader:'varying float vA;void main(){vec2 c=gl_PointCoord-.5;if(dot(c,c)>.25)discard;gl_FragColor=vec4(vec3(.92,.93,.95),min(1.,vA*1.15));}'})));
  return {resize:function(w,h){cam.aspect=w/h;cam.updateProjectionMatrix()},frame:function(t){u.t.value=t;r.render(sc,cam)}}})};
 // 5 Silk: dark satin folding in slow motion (fragment shader)
 C[5]=function(st){st.append(el('hx-vg'),el('hx-gr'));return gl(st,function(T,r){return fullscreen(T,r,
  'float h(vec2 p){vec2 q=vec2(sn(vec3(p*.7,t*.05)),sn(vec3(p*.7+3.1,t*.05)));return sn(vec3(p*.9+q*1.6,t*.07))*.6+sn(vec3(p*.35+q*.8,t*.04+7.))*1.1;}'+
  'void main(){vec2 p=(vU-.5)*vec2(res.x/res.y,1.)*2.6;float e=.012;float a=h(p),bx=h(p+vec2(e,0.)),by=h(p+vec2(0.,e));vec3 n=normalize(vec3((a-bx)/e*.09,(a-by)/e*.09,1.));'+
  'vec3 L=normalize(vec3(-.45,.7,.55));float df=max(dot(n,L),0.);float sp=pow(max(dot(reflect(-L,n),vec3(0.,0.,1.)),0.),18.);'+
  'vec3 col=mix(vec3(.035,.035,.04),vec3(.2,.2,.215),df*df)+sp*vec3(.62,.6,.56);col*=1.-.55*length(vU-vec2(.5,.45));gl_FragColor=vec4(col,1.);}')})};
 // 6 Monolith: one large brushed-metal Revolte mark with a light sweep (CSS)
 C[6]=function(st){st.classList.add('hx-mono');st.append(el('mk'),el('dim'),el('fl'),el('hx-gr'))};
 // 7 Live runs: the product, three rows of real Workflow Studio runs moving at different depths
 C[7]=function(st){st.classList.add('hx-live');var src=document.querySelector('.mfeat .mfv svg');
  ['r1','r2','r3'].forEach(function(k){var row=el('row '+k);for(var j=0;j<4;j++)if(src)row.appendChild(src.cloneNode(true));st.appendChild(row)});st.append(el('sh'),el('hx-vg'))};
 // 8 Cloud: weather moving over a dark sky, lit from above (fragment shader)
 C[8]=function(st){st.append(el('hx-vg'),el('hx-gr'));return gl(st,function(T,r){return fullscreen(T,r,
  'float fbm(vec3 p){float v=0.,a=.5;for(int i=0;i<6;i++){v+=a*sn(p);p*=2.03;a*=.5;}return v;}'+
  'void main(){vec2 p=(vU-vec2(.5,.0))*vec2(res.x/res.y,1.);vec3 q=vec3(p*1.6+vec2(t*.025,0.),t*.02);float d=fbm(q+fbm(q*.5)*.6);float dl=fbm(q+vec3(-.03,.05,0.)+fbm(q*.5)*.6);'+
  'float dens=smoothstep(-.15,.55,d)*smoothstep(1.05,.15,vU.y);float lit=clamp((d-dl)*6.+.55,0.,1.);'+
  'vec3 sky=mix(vec3(.045,.05,.06),vec3(.02,.02,.025),vU.y);vec3 cl=mix(vec3(.13,.14,.16),vec3(.78,.74,.68),lit*lit);'+
  'vec3 col=mix(sky,cl,dens*.9);col+=vec3(.35,.3,.24)*pow(1.-vU.y,6.)*.25;gl_FragColor=vec4(col,1.);}')})};
 // 9 Kinetic: the work Revolte does, as type sliding past
 C[9]=function(st){st.classList.add('hx-kin');var R=[['Plan','Specify','Refine','<b>Plan</b>','Estimate'],['Build','Review','Test','<b>Ship</b>','Merge'],['Patch','Upgrade','Migrate','<b>Secure</b>','Audit'],['Triage','Resolve','Operate','<b>Run</b>','Report']];
  R.forEach(function(w){var p=document.createElement('p'),s=w.join(' · ')+' · ';p.innerHTML=s+s+s+s;st.appendChild(p)});st.append(el('sh'),el('hx-gr'))};
 // 10 Fluted glass: soft light seen through a ribbed glass wall
 C[10]=function(st){st.classList.add('hx-glass');st.append(el('bl b1'),el('bl b2'),el('bl b3'),el('fl'),el('sh'),el('hx-gr'))};

 // mark mask for Monolith, from the logo itself
 (function(){var p=document.querySelector('#nav .logo svg path');if(!p)return;var d=p.getAttribute('d');
  var svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="1.4 2 27.4 17"><path fill="#000" d="'+d+'"/></svg>';
  document.documentElement.style.setProperty('--hx-mark','url("data:image/svg+xml,'+encodeURIComponent(svg)+'")')})();

 function mount(i){if(stop){stop();stop=null}if(stage){stage.remove();stage=null}
  if(!i||!C[i])return;stage=el('hx-st');stage.setAttribute('aria-hidden','true');var f=bg.querySelector('.fade');bg.insertBefore(stage,f||null);
  stop=C[i](stage)||null}

 /* ---------- review switcher ---------- */
 var q=new URLSearchParams(location.search).get('hero');
 try{var s=localStorage.getItem('rv-hero2');if(s!==null)cur=+s}catch(e){}
 if(q!==null&&!isNaN(+q))cur=+q;
 var sw=document.createElement('nav');sw.className='hx-sw';sw.setAttribute('aria-label','Hero concepts');
 sw.innerHTML='<span>Hero</span>'+N.map(function(n,i){return '<button type="button" data-i="'+i+'">'+(i?i+' ':'')+n+'</button>'}).join('');
 document.body.appendChild(sw);
 function set(i){cur=(i+N.length)%N.length;document.documentElement.setAttribute('data-hero',cur);mount(cur);
  [].forEach.call(sw.querySelectorAll('button'),function(b){var on=+b.dataset.i===cur;b.setAttribute('aria-pressed',on);if(on&&b.scrollIntoView)b.scrollIntoView({block:'nearest',inline:'nearest'})});
  try{localStorage.setItem('rv-hero2',cur)}catch(e){}
  var u=new URL(location.href);u.searchParams.set('hero',cur);history.replaceState(null,'',u)}
 sw.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(+b.dataset.i)});
 document.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey||e.defaultPrevented)return;var t=e.target;if(t&&(t.isContentEditable||/INPUT|TEXTAREA|SELECT/.test(t.tagName)))return;
  if(e.key==='ArrowRight')set(cur+1);else if(e.key==='ArrowLeft')set(cur-1);else if(e.key==='h'||e.key==='H')sw.hidden=!sw.hidden});
 set(cur);
})();
