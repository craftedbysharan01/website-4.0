/* Hero colour field: slow domain-warped fluid, rendered in WebGL at reduced resolution. Always moving, very slowly. */
(function(){
  var bg=document.querySelector('.hero .bg');if(!bg)return;
  var c=document.createElement('canvas');c.className='hfield';c.setAttribute('aria-hidden','true');bg.insertBefore(c,bg.firstChild);
  var gl=c.getContext('webgl',{antialias:false,alpha:false,premultipliedAlpha:false,powerPreference:'low-power'});
  if(!gl){bg.classList.add('nogl');return}
  var vs='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
  var fs=[
  'precision highp float;uniform vec2 r;uniform float t;uniform vec3 cA;uniform vec3 cB;',
  'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}',
  'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}',
  'float fbm(vec2 p){float v=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<3;i++){v+=a*n(p);p=m*p;a*=.5;}return v;}',
  'void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=(gl_FragCoord.xy-.5*r)/r.y*.8;',
  ' float s=t*.018;',
  ' vec2 q=vec2(fbm(p+vec2(0.,s)),fbm(p+vec2(5.2,1.3)-s));',
  ' vec2 w=vec2(fbm(p+3.2*q+vec2(1.7,9.2)+.6*s),fbm(p+3.2*q+vec2(8.3,2.8)-.5*s));',
  ' float f=fbm(p+3.6*w);',
  ' float v=smoothstep(.2,.8,f*.9+q.x*.5+uv.x*.25-uv.y*.1);',
  ' vec3 col=mix(cA,cB,v);',
  ' col*=.94+.12*smoothstep(.3,.9,w.y);',
  ' col=mix(col,vec3(.97,.95,.97),smoothstep(.5,.0,length((uv-vec2(.02,.06))*vec2(1.,1.4)))*.55);',
' gl_FragColor=vec4(col,1.);}'].join('\n');
  function sh(ty,src){var s=gl.createShader(ty);gl.shaderSource(s,src);gl.compileShader(s);return s}
  var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){bg.classList.add('nogl');c.remove();return}
  gl.useProgram(pr);
  var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  var lp=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
  var ur=gl.getUniformLocation(pr,'r'),ut=gl.getUniformLocation(pr,'t'),ua=gl.getUniformLocation(pr,'cA'),ub=gl.getUniformLocation(pr,'cB');
  /* two complementing colours at a time, same mid lightness; the pair slowly walks the chain pink > blue > purple > orange > yellow > pink */
  var C=[[.86,.56,.72],[.48,.60,.90],[.60,.48,.86],[.92,.62,.48],[.92,.78,.52]],STEP=16;
  function pair(sec){var k=sec/STEP,i=Math.floor(k),u=k-i;u=u<.45?0:(u-.45)/.55;u=u*u*(3-2*u);
    function L(a,b){return [a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u]}
    var n=C.length,a0=C[i%n],a1=C[(i+1)%n],a2=C[(i+2)%n];return [L(a0,a1),L(a1,a2)]}
  var SC=.5,vis=true,t0=performance.now();
  function size(){var w=Math.max(2,Math.round(c.clientWidth*SC)),hh=Math.max(2,Math.round(c.clientHeight*SC));if(c.width!==w||c.height!==hh){c.width=w;c.height=hh;gl.viewport(0,0,w,hh)}gl.uniform2f(ur,w,hh)}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function frame(now){if(vis){size();var sec=Math.max(0,(now-t0)/1000)*(reduce?.15:1),pp=pair(sec);gl.uniform1f(ut,sec);gl.uniform3fv(ua,pp[0]);gl.uniform3fv(ub,pp[1]);gl.drawArrays(gl.TRIANGLES,0,3)}requestAnimationFrame(frame)}
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(bg);
  addEventListener('resize',size);size();bg.classList.add('gl');requestAnimationFrame(frame);
})();
