/* Platform overview: system map and the ticket journey. */
(function(){
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
var AR='<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14" /> <path d="m12 5 7 7-7 7" /></svg>';
var CK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';

/* map */
var md={workflows:['AI Workflows & Agents','Repeatable engineering work, from templates or built in Workflow Studio, saved as agents any team can run.'],
 'context-studio':['Context Studio','Manage what your agents know at four levels, from organisation-wide rules to a single workflow, so every run is grounded.'],
 harness:['Revolte Harness','The runtime for long-running agents: a scoped sandbox per run, in the cloud or locally, removed when the run ends.'],
 governance:['Governance','Named approvals, scoped permissions, a full audit trail, and work that closes only on evidence.'],
 idp:['IDP & Platform','Publish workflows as golden paths, control who runs what, and keep one record of every run.'],
 'delivery-intelligence':['Delivery Intelligence','Outcome, quality, time and cost per workflow and team, so you know what AI returns.']};
var map=document.getElementById('map'),det=document.getElementById('md');
if(map){map.addEventListener('click',function(e){var b=e.target.closest('button[data-k]');if(!b)return;var k=b.dataset.k;
  map.querySelectorAll('button[data-k]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  det.innerHTML='<span class="mono">'+esc(md[k][0])+'</span><p>'+esc(md[k][1])+'</p><a class="link" href="#">Explore '+esc(md[k][0])+' '+AR+'</a>';
  det.classList.remove('swap');void det.offsetWidth;det.classList.add('swap')});}

/* journey */
var jr=[
 ['Trigger','Ticket arrives','PAY-412 moves to Ready in Jira, and the "Story to pull request" workflow starts. Nobody writes a prompt.',['AI Workflows & Agents']],
 ['Context','Agents get briefed','Context Studio supplies the payments service structure, its architecture decisions, its owner and the incidents that touched it.',['Context Studio']],
 ['Run','Work begins in a sandbox','Harness creates a sandbox scoped to this service. Agents plan, implement and test, and keep going for as long as it takes.',['Revolte Harness']],
 ['Approve','A person decides','The run pauses for the tech lead to approve the plan, then again before merge. Each decision is recorded.',['Governance']],
 ['Deliver','A verified pull request','The pull request lands in GitHub with test results and any open gaps listed. Jira updates automatically.',['IDP & Platform','Governance']],
 ['Measure','The outcome is counted','Delivery Intelligence records the outcome, cycle time and cost against the workflow and the team.',['Delivery Intelligence']]];
var n2=function(i){return (i<9?'0':'')+(i+1)};
var tabs=document.getElementById('jrt'),pan=document.getElementById('jrp'),mob=document.getElementById('jrm');
if(!tabs)return;
tabs.innerHTML=jr.map(function(s,i){return '<button type="button" role="tab" id="jrt'+i+'" aria-controls="jrp" aria-selected="'+(i===0)+'" tabindex="'+(i===0?0:-1)+'"><i aria-hidden="true">'+n2(i)+'</i><span><span class="mono">'+esc(s[0])+'</span><b>'+esc(s[1])+'</b></span></button>'}).join('');
var btns=[].slice.call(tabs.querySelectorAll('button'));
function chips(c){return c.map(function(x){return '<span class="jr__chip">'+esc(x)+'</span>'}).join('')}
function show(i,focus){var s=jr[i];
  btns.forEach(function(b,k){b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1;b.classList.toggle('done',k<i)});
  if(focus)btns[i].focus();
  pan.setAttribute('aria-labelledby','jrt'+i);
  pan.innerHTML='<div class="jr__top"><span class="mono">Step '+n2(i)+' of 06 · '+esc(s[0])+'</span></div>'+
   '<p class="jr__txt">'+esc(s[2])+'</p>'+
   '<div class="jr__at"><span class="mono">Platform at work</span><div>'+chips(s[3])+'</div></div>'+
   '<ol class="jr__track" aria-hidden="true">'+jr.map(function(t,k){return '<li class="'+(k<i?'done':k===i?'on':'')+'"><i>'+(k<i?CK:'')+'</i><span>'+esc(t[0])+'</span></li>'}).join('')+'</ol>';
  pan.classList.remove('swap');void pan.offsetWidth;pan.classList.add('swap')}
tabs.addEventListener('click',function(e){var b=e.target.closest('button');if(b)show(btns.indexOf(b))});
tabs.addEventListener('keydown',function(e){var i=btns.indexOf(document.activeElement);if(i<0)return;var k=e.key,n=null;
  if(k==='ArrowDown'||k==='ArrowRight')n=(i+1)%jr.length;else if(k==='ArrowUp'||k==='ArrowLeft')n=(i-1+jr.length)%jr.length;else if(k==='Home')n=0;else if(k==='End')n=jr.length-1;
  if(n!==null){e.preventDefault();show(n,true)}});
show(0);
/* phones: the same six steps as one readable timeline */
mob.innerHTML=jr.map(function(s,i){return '<li><i aria-hidden="true">'+n2(i)+'</i><div><span class="mono">'+esc(s[0])+'</span><h3>'+esc(s[1])+'</h3><p>'+esc(s[2])+'</p><div class="jr-m__c">'+chips(s[3])+'</div></div></li>'}).join('');
})();

/* sub-pages: tab sets (workflow explorer and friends) */
(function(){
[].slice.call(document.querySelectorAll('.a-tabset')).forEach(function(ts,n){
  var bs=[].slice.call(ts.querySelectorAll(':scope>.a-tabs>button')),ps=[].slice.call(ts.querySelectorAll(':scope>.a-tp'));
  bs.forEach(function(b,i){b.type='button';b.id='ts'+n+'b'+i;if(ps[i]){ps[i].id='ts'+n+'p'+i;b.setAttribute('aria-controls',ps[i].id);ps[i].setAttribute('aria-labelledby',b.id);ps[i].tabIndex=0}
    b.tabIndex=b.getAttribute('aria-selected')==='true'?0:-1;b.addEventListener('click',function(){go(i)})});
  function go(i,f){bs.forEach(function(x,j){x.setAttribute('aria-selected',j===i);x.tabIndex=j===i?0:-1});ps.forEach(function(p,j){p.classList.toggle('a-on',j===i)});if(f)bs[i].focus()}
  ts.querySelector(':scope>.a-tabs').addEventListener('keydown',function(e){var i=bs.indexOf(document.activeElement);if(i<0)return;var k=e.key,m=null;
    if(k==='ArrowRight'||k==='ArrowDown')m=(i+1)%bs.length;else if(k==='ArrowLeft'||k==='ArrowUp')m=(i-1+bs.length)%bs.length;else if(k==='Home')m=0;else if(k==='End')m=bs.length-1;
    if(m!==null){e.preventDefault();go(m,true)}});
});
})();

/* Context Studio: generic agent versus Revolte, per task */
(function(){
var tt=document.getElementById('cst'),pp=document.getElementById('csp');if(!tt||!pp)return;
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
var cs=[
 ['Stripe webhook','Add a webhook that marks subscriptions paid when an invoice succeeds.',
  ['Updates the users table without tenant scoping','Calls a deprecated Stripe API','Logs to the console instead of your telemetry','No idempotency, so a retried event can apply twice'],
  ['Scopes every write by tenant, as ADR-042 requires','Uses the current subscription model in your schema','Reuses the idempotent event pattern from PR #389','Logs through your telemetry library with PII masking']],
 ['Redis caching','Cache user profile lookups to cut latency on /api/me.',
  ['Caches the full user object, permission claims included','Never invalidates on a role change, so revoked access lingers','Uses a single-node client against a clustered setup','Hard-codes a time-to-live'],
  ['Caches the public profile only, per ADR-017','Invalidates on role and membership events','Uses the cluster-aware client already in your codebase','Reads the time-to-live from your shared cache policy']],
 ['Legacy endpoint','Move GET /v1/orders from the legacy Express app to the Fastify service.',
  ['Copies a validation bug that was fixed in a later patch','Drops response fields two mobile apps still read','Misses the rate limit applied by Express middleware','Writes tests that lock in the bug'],
  ['Carries over the reviewed fix and its regression test','Keeps every field registered consumers use','Applies the same rate-limit policy in Fastify','Runs contract tests against both versions before cut-over']],
 ['Idempotency keys','Add idempotency keys to POST /payments/capture so client retries never charge twice.',
  ['Stores keys in memory, so they are lost on every deploy','No unique constraint, so concurrent retries race','Replays a bare success instead of the original response','Ignores the retention window the payments team set'],
  ['Persists keys in the payments database behind a unique constraint','Returns the stored response for a repeated key','Follows the retention window in the payments ADR','Checks the key before the fraud call, matching the call graph']]];
tt.innerHTML=cs.map(function(c,i){return '<button type="button" role="tab" id="cst'+i+'" aria-controls="csp" aria-selected="'+(i===0)+'" tabindex="'+(i===0?0:-1)+'">'+esc(c[0])+'</button>'}).join('');
var bs=[].slice.call(tt.querySelectorAll('button'));pp.tabIndex=0;
function li(a){return a.map(function(l){return '<li>'+esc(l)+'</li>'}).join('')}
function go(i,f){var x=cs[i];bs.forEach(function(b,k){b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1});if(f)bs[i].focus();pp.setAttribute('aria-labelledby','cst'+i);
  pp.innerHTML='<div class="a-task">Task: "'+esc(x[1])+'"</div><div class="a-vs2"><div><span class="a-lab">Generic agent</span><h3>Compiles. Doesn\'t fit.</h3><ul>'+li(x[2])+'</ul></div><div><span class="a-lab a-us">Revolte with Context Studio</span><h3>Fits your system.</h3><ul>'+li(x[3])+'</ul></div></div>'}
tt.addEventListener('click',function(e){var b=e.target.closest('button');if(b)go(bs.indexOf(b))});
tt.addEventListener('keydown',function(e){var i=bs.indexOf(document.activeElement);if(i<0)return;var m=null;if(e.key==='ArrowRight')m=(i+1)%bs.length;else if(e.key==='ArrowLeft')m=(i-1+bs.length)%bs.length;if(m!==null){e.preventDefault();go(m,true)}});
go(0);
})();

/* Glossary search and Workflow library filters (ported from the artifacts, a- classes) */
(function(){
  var $=function(i){return document.getElementById(i)};
  var gq=$('gq');
  if(gq){
    var gc=$('gc'),ts=[].slice.call(document.querySelectorAll('#gl .a-gt')),ls=[].slice.call(document.querySelectorAll('#gl .a-letter'));
    var gf=function(){
      var q=gq.value.trim().toLowerCase(),c=gc?gc.value:'',n=0;
      ts.forEach(function(t){var ok=(!q||(t.dataset.q||t.textContent.toLowerCase()).indexOf(q)>-1)&&(!c||t.dataset.cat===c);t.style.display=ok?'':'none';if(ok)n++});
      ls.forEach(function(l){var e=l.nextElementSibling,v=false;while(e&&!e.classList.contains('a-letter')){if(e.style.display!=='none')v=true;e=e.nextElementSibling}l.style.display=v?'':'none'});
      if($('ge'))$('ge').style.display=n?'none':'block';
    };
    gq.addEventListener('input',gf);if(gc)gc.addEventListener('change',gf);
  }
  var lq=$('lq');
  if(lq){
    var sel=['ls','lr','lt','lw'].map($).filter(Boolean),cards=[].slice.call(document.querySelectorAll('#lg .a-wcard'));
    var has=function(list,v){return (list||'').split(',').indexOf(v)>-1};
    var f=function(){
      var q=lq.value.trim().toLowerCase(),v=sel.map(function(x){return x.value}),s=v[0],r=v[1],t=v[2],w=v[3],n=0;
      cards.forEach(function(c){var ok=(!q||(c.dataset.q||c.textContent.toLowerCase()).indexOf(q)>-1)&&(!s||c.dataset.sol===s)&&(!r||has(c.dataset.role,r))&&(!t||c.dataset.start===t)&&(!w||has(c.dataset.tools,w));c.style.display=ok?'':'none';if(ok)n++});
      var any=q||s||r||t||w;
      if($('lm'))$('lm').textContent=any?(n?'Showing matching workflows':'No matches'):'Showing all workflows';
      if($('le'))$('le').style.display=n?'none':'block';
    };
    lq.addEventListener('input',f);sel.forEach(function(x){x.addEventListener('change',f)});
    if($('lx'))$('lx').addEventListener('click',function(){lq.value='';sel.forEach(function(x){x.value=''});f()});
  }
})();
