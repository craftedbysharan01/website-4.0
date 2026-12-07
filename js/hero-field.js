/* Hero colour field: slow domain-warped fluid, purple base with an accent that walks orange, red, pale peach and rose (two at a time), light and dark pools for depth, rendered in WebGL at reduced resolution. Always moving, very slowly. */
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
  ' float s=t*.018;',
  ' vec2 q=vec2(fbm(p+vec2(0.,s)),fbm(p+vec2(5.2,1.3)-s));',
  ' vec2 w=vec2(fbm(p+3.2*q+vec2(1.7,9.2)+.6*s),fbm(p+3.2*q+vec2(8.3,2.8)-.5*s));',
  ' float f=fbm(p+3.6*w);',
  ' vec3 plum=vec3(.24,.10,.36), violet=vec3(.50,.27,.78), lilac=vec3(.70,.54,.88), mist=vec3(.98,.95,.96);',
  ' vec3 orange=vec3(.98,.55,.30), red=vec3(.88,.30,.36), pale=vec3(.99,.84,.74), rose=vec3(.93,.48,.62);',
  ' float ph=t*.045; float k=mod(ph,4.); float e=smoothstep(0.,1.,fract(ph));',
  ' vec3 a0=k<1.?orange:k<2.?red:k<3.?pale:rose; vec3 a1=k<1.?red:k<2.?pale:k<3.?rose:orange;',
  ' vec3 acc=mix(a0,a1,e);',
  ' vec3 col=mix(lilac,violet,smoothstep(.3,.7,f));',
  ' col=mix(col,acc,smoothstep(.35,.95,length(q))*.92);',
  ' col=mix(col,plum,smoothstep(.5,.85,w.x)*.8);',
  ' col=mix(col,mix(acc,pale,.5),smoothstep(.62,.95,w.y)*.45);',
  ' col*=.78+.4*smoothstep(.25,.85,f*1.1);',
  ' col=mix(col,mist,smoothstep(.55,.0,length((uv-vec2(.02,.08))*vec2(1.,1.4)))*.8);',
  ' col=mix(col,mist,smoothstep(.72,1.,f*w.y*1.7)*.5);',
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
