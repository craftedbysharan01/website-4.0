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
