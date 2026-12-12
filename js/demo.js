/* Book a demo popup, site wide (loaded by js/inner.js and js/home.js).
   Content matches the live revolte.ai popup: "Revolte Demo", 30 mins, Google Meet, and the HubSpot scheduler
   (https://meetings-na2.hubspot.com/revolte-demo/revolte-product-demo), which loads only when the popup opens.
   Any link or button whose label is "Book a demo" opens it. "Contact" / "Contact us" links without a target go to contact.html. */
(function(){
if(window.__rvDemo)return;window.__rvDemo=1;
var URL='https://meetings-na2.hubspot.com/revolte-demo/revolte-product-demo';
var CSS='.rvdm{position:fixed;inset:0;z-index:1000;display:grid;place-items:center;padding:20px;visibility:hidden;opacity:0;transition:opacity .25s ease,visibility 0s .25s}'
+'.rvdm.is-on{visibility:visible;opacity:1;transition:opacity .25s ease}'
+'.rvdm__bg{position:absolute;inset:0;background:rgba(8,9,11,.62);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}'
+'.rvdm__p{position:relative;display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);width:min(1040px,100%);height:min(680px,calc(100dvh - 40px));border-radius:10px;overflow:hidden;background:#0e0e0f;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 40px 120px rgba(0,0,0,.5);transform:translateY(16px) scale(.985);transition:transform .45s cubic-bezier(.16,1,.3,1)}'
+'.rvdm.is-on .rvdm__p{transform:none}'
+'.rvdm__l{position:relative;isolation:isolate;display:flex;flex-direction:column;padding:32px;overflow:hidden}'
+'.rvdm__l::before{content:"";position:absolute;inset:0;z-index:-1;background:url(assets/platform/landscape.jpg) center/cover}'
+'.rvdm__l::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(8,9,11,.5),rgba(8,9,11,.86))}'
+'.rvdm__m{width:112px;height:auto;color:#fff}'
+'.rvdm__k{margin-top:auto;font:400 11px/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:rgba(255,255,255,.6)}'
+'.rvdm__l h2{margin:14px 0 0;font:300 40px/1.05 "Stack Sans Headline","Creato Display",system-ui,sans-serif;letter-spacing:-.04em;color:#fff}'
+'.rvdm__r{list-style:none;margin:28px 0 0;padding:0;border-top:1px solid rgba(255,255,255,.16)}'
+'.rvdm__r li{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.16);font:400 14px/1.3 "Creato Display",system-ui,sans-serif}'
+'.rvdm__r span{color:rgba(255,255,255,.62)}.rvdm__r b{font-weight:500;color:#fff}'
+'.rvdm__f{position:relative;background:#fff;min-height:0}'
+'.rvdm__f iframe{position:relative;display:block;width:100%;height:100%;border:0;background:transparent}'
+'.rvdm__w{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:24px;text-align:center;color:#141414;font:400 15px/1.5 "Creato Display",system-ui,sans-serif}'
+'.rvdm__w b{font:400 22px/1.2 "Stack Sans Headline","Creato Display",system-ui,sans-serif;letter-spacing:-.02em}'
+'.rvdm__w a{color:#141414;text-decoration:underline;text-underline-offset:3px}'
+'.rvdm__x{all:unset;box-sizing:border-box;position:absolute;right:12px;top:12px;z-index:2;display:grid;place-items:center;width:36px;height:36px;border-radius:6px;background:#fff;color:#141414;cursor:pointer;box-shadow:inset 0 0 0 1px rgba(20,20,20,.12);transition:background .2s}'
+'.rvdm__x:hover{background:#f1f1ef}.rvdm__x:focus-visible{outline:2px solid #141414;outline-offset:2px}'
+'.rvdm__x svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}'
+'@media (max-width:820px){.rvdm{padding:0}.rvdm__p{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);width:100%;height:100dvh;border-radius:0}.rvdm__l{padding:20px 64px 20px 20px}.rvdm__m{display:none}.rvdm__k{margin-top:0}.rvdm__l h2{font-size:28px;margin-top:8px}.rvdm__r{display:flex;gap:20px;margin-top:14px;border:0}.rvdm__r li{padding:0;border:0;gap:8px;font-size:13px;white-space:nowrap}}'
+'@media (prefers-reduced-motion:reduce){.rvdm,.rvdm__p{transition:none}}';
var el,frame,last;
function build(){
 var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
 el=document.createElement('div');el.className='rvdm';el.setAttribute('role','dialog');el.setAttribute('aria-modal','true');el.setAttribute('aria-labelledby','dm-t');
 var mark=document.querySelector('.nav svg, header svg');
 el.innerHTML='<div class="rvdm__bg" data-x></div><div class="rvdm__p">'
  +'<div class="rvdm__l"><span class="rvdm__mk"></span><span class="rvdm__k">Book a demo</span><h2 id="dm-t">Revolte Demo</h2>'
  +'<ul class="rvdm__r"><li><span>Meeting duration</span><b>30 mins</b></li><li><span>Meeting location</span><b>Google Meet</b></li></ul></div>'
  +'<div class="rvdm__f"><div class="rvdm__w"><b>What time works best?</b><span>Loading the scheduler.</span><a href="'+URL+'" rel="noopener" target="_blank">Open the scheduler in a new tab</a></div></div>'
  +'<button class="rvdm__x" type="button" aria-label="Close" data-x><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>';
 if(mark){var c=mark.cloneNode(true);c.setAttribute('class','rvdm__m');c.removeAttribute('id');el.querySelector('.rvdm__mk').appendChild(c)}
 document.body.appendChild(el);
 el.addEventListener('click',function(e){if(e.target.closest('[data-x]'))close()});
}
function open(from){
 if(!el)build();last=from||document.activeElement;
 if(!frame){frame=document.createElement('iframe');frame.title='Revolte demo scheduler';frame.src=URL+'?embed=true';el.querySelector('.rvdm__f').appendChild(frame)}
 el.classList.add('is-on');document.documentElement.style.overflow='hidden';el.querySelector('.rvdm__x').focus();
}
function close(){if(!el)return;el.classList.remove('is-on');document.documentElement.style.overflow='';if(last&&last.focus)last.focus()}
function label(n){return (n.textContent||'').replace(/\s+/g,' ').trim().toLowerCase()}
document.addEventListener('click',function(e){
 var t=e.target.closest&&e.target.closest('a,button');if(!t||t.closest('.rvdm'))return;
 var l=label(t);
 if(l==='book a demo'||l==='request a demo'||l==='book a demo →'){e.preventDefault();open(t)}
});
document.addEventListener('keydown',function(e){
 if(!el||!el.classList.contains('is-on'))return;
 if(e.key==='Escape'){close();return}
});
function links(){[].forEach.call(document.querySelectorAll('a[href="#"]'),function(a){var l=label(a);if(l==='contact'||l==='contact us'||l==='contact sales')a.setAttribute('href','contact.html')})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',links);else links();
/* contact form: no backend in this build, so only block empty submits and mark the missing fields */
document.addEventListener('submit',function(e){var f=e.target;if(!f.classList||!f.classList.contains('ct-form'))return;e.preventDefault();
 var bad=null;[].forEach.call(f.querySelectorAll('[required]'),function(i){var ok=i.value.trim()&&(i.type!=='email'||/^\S+@\S+\.\S+$/.test(i.value.trim()));i.parentNode.classList.toggle('is-bad',!ok);i.setAttribute('aria-invalid',ok?'false':'true');if(!ok&&!bad)bad=i});
 if(bad)bad.focus()});
window.rvDemo={open:open,close:close};
})();
