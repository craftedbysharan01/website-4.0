/* Hero colour field: slow domain-warped fluid, rendered in WebGL at reduced resolution. Always moving, very slowly. */
(function(){
  var bg=document.querySelector('.hero .bg');if(!bg)return;
  var c=document.createElement('canvas');c.className='hfield';c.setAttribute('aria-hidden','true');bg.insertBefore(c,bg.firstChild);
  var gl=c.getContext('webgl',{antialias:false,alpha:false,premultipliedAlpha:false,powerPreference:'low-power'});
  if(!gl){bg.classList.add('nogl');return}
  var vs='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
  var fs=[
  'precision highp float;uniform vec2 r;uniform float t;',
  'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}',
  'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}',
  'float fbm(vec2 p){float v=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<3;i++){v+=a*n(p);p=m*p;a*=.5;}return v;}',
  'void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=(gl_FragCoord.xy-.5*r)/r.y*.8;',
  ' float s=t*.03;',
  ' vec2 q=vec2(fbm(p+vec2(0.,s)),fbm(p+vec2(5.2,1.3)-s));',
  ' vec2 w=vec2(fbm(p+3.2*q+vec2(1.7,9.2)+.6*s),fbm(p+3.2*q+vec2(8.3,2.8)-.5*s));',
  ' float f=fbm(p+3.6*w);',
  ' float v=fract(f*1.5+q.x*.7+uv.x*.55-uv.y*.25+t*.010);',
  ' vec3 P0=vec3(.30,.21,.52),P1=vec3(.58,.34,.50),P2=vec3(.68,.43,.36),P3=vec3(.76,.66,.54),P4=vec3(.24,.30,.56);',
  ' vec3 col=P0;',
  ' col=mix(col,P1,smoothstep(.22,.36,v));',
  ' col=mix(col,P2,smoothstep(.42,.54,v));',
  ' col=mix(col,P3,smoothstep(.58,.66,v));',
  ' col=mix(col,P4,smoothstep(.70,.82,v));',
  ' col=mix(col,P0,smoothstep(.88,1.,v));',
  ' col=mix(col,vec3(.86,.82,.88),smoothstep(.5,.0,length((uv-vec2(.02,.06))*vec2(1.,1.4)))*.4);',
  ' col=mix(vec3(dot(col,vec3(.3,.59,.11))),col,.82);',
  ' col=mix(col,col*.82,smoothstep(.55,.0,length((uv-vec2(.5,.68))*vec2(1.,1.8)))*.6);',
' gl_FragColor=vec4(col,1.);}'].join('\n');
  function sh(ty,src){var s=gl.createShader(ty);gl.shaderSource(s,src);gl.compileShader(s);return s}
  var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){bg.classList.add('nogl');c.remove();return}
  gl.useProgram(pr);
  var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  var lp=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
  var ur=gl.getUniformLocation(pr,'r'),ut=gl.getUniformLocation(pr,'t');
  var SC=.5,vis=true,t0=performance.now()-60000*Math.random();
  function size(){var w=Math.max(2,Math.round(c.clientWidth*SC)),hh=Math.max(2,Math.round(c.clientHeight*SC));if(c.width!==w||c.height!==hh){c.width=w;c.height=hh;gl.viewport(0,0,w,hh)}gl.uniform2f(ur,w,hh)}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function frame(now){if(vis){size();gl.uniform1f(ut,((now-t0)/1000)*(reduce?.15:1));gl.drawArrays(gl.TRIANGLES,0,3)}requestAnimationFrame(frame)}
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(bg);
  addEventListener('resize',size);size();bg.classList.add('gl');requestAnimationFrame(frame);
})();
