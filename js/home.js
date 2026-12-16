
(function(){
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const AR='<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14" /> <path d="m12 5 7 7-7 7" /></svg>';

/* ---------- workflow template gallery */
const TGI={'zap':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15.914 4a1.5 1.5 0 00-2.474-1.561l-9 9A1.5 1.5 0 005.5 14h4.002a.5.5 0 01.471.666L8.086 20a1.5 1.5 0 002.475 1.56l9-9A1.5 1.5 0 0018.5 10h-3.997a.5.5 0 01-.472-.667z" /></svg>','bot':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8V4H8" /> <rect width="16" height="12" x="4" y="8" rx="2" /> <path d="M2 14h2" /> <path d="M20 14h2" /> <path d="M15 13v2" /> <path d="M9 13v2" /></svg>','user-check':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m16 11 2 2 4-4" /> <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" /> <circle cx="9" cy="7" r="4" /></svg>','list-tree':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5h13" /> <path d="M13 12h8" /> <path d="M13 19h8" /> <path d="M3 10a2 2 0 0 0 2 2h3" /> <path d="M3 5v12a2 2 0 0 0 2 2h3" /></svg>','code':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m16 18 6-6-6-6" /> <path d="m8 6-6 6 6 6" /></svg>','flask-conical':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2v6a2 2 0 0 0 .245.96l5.51 10.08A2 2 0 0 1 18 22H6a2 2 0 0 1-1.755-2.96l5.51-10.08A2 2 0 0 0 10 8V2" /> <path d="M6.453 15h11.094" /> <path d="M8.5 2h7" /></svg>','shield-check':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z" /> <path d="m9 12 2 2 4-4" /></svg>','refresh-cw':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8" /> <path d="M21 3v5h-5" /> <path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16" /> <path d="M8 16H3v5" /></svg>','layers':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z" /> <path d="M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12" /> <path d="M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17" /></svg>','siren':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 18v-6a5 5 0 1 1 10 0v6" /> <path d="M5 21a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2z" /> <path d="M21 12h1" /> <path d="M18.5 4.5 18 5" /> <path d="M2 12h1" /> <path d="M12 2v1" /> <path d="m4.929 4.929.707.707" /> <path d="M12 12v6" /></svg>','scan-search':'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7V5a2 2 0 0 1 2-2h2" /> <path d="M17 3h2a2 2 0 0 1 2 2v2" /> <path d="M21 17v2a2 2 0 0 1-2 2h-2" /> <path d="M7 21H5a2 2 0 0 1-2-2v-2" /> <circle cx="12" cy="12" r="3" /> <path d="m16 16-1.9-1.9" /></svg>'};
const PV={"Plan": ["Epic ready for refinement", "Architect agent", "Architect picks an option", "p-sand"], "Build": ["Story ready for dev", "Developer and QA agents", "Reviewed pull request", "p-steel"], "Assure": ["Pull request opened", "QE agent", "QE lead approves", "p-amber"], "Secure": ["Scan completed", "Security agent", "Re-scan verified", "p-field"], "Modernise": ["Wave assigned", "Migration agent", "Equivalence proven", "p-sand"], "Operate": ["Advisory received", "Fleet agent", "Wave plan approved", "p-steel"], "Run": ["Incident raised", "SRE agent", "Commander approves", "p-field"], "Assess": ["Scope confirmed", "Assessor agent", "Backlog reviewed", "p-amber"]};
const TG=[["Build", "Forward engineering", "code", "Reviewed pull request", "Pull request, test results", [["Full stack feature development", "Takes a ready story through every layer it touches and returns one tested pull request.", "workflows-full-stack-feature-development.html"], ["Mobile app development", "Builds a mobile feature and checks it on every device and OS version you support.", "workflows-mobile-app-development.html"], ["API and integration development", "Changes an interface and verifies every known consumer before the change can merge.", "workflows-api-and-integration-development.html"], ["Data pipeline development", "Changes a dbt model or pipeline and checks who really reads the columns it touches.", "workflows-data-pipeline-development.html"], ["Pipeline optimization", "Finds what slows CI in each repository and raises the changes that win the time back.", "workflows-pipeline-optimisation.html"]]], ["Assure", "Quality engineering", "flask-conical", "QE lead approves batches", "Test set, coverage delta", [["Regression test automation", "Writes or repairs tests for changed code, keeping only tests that catch a real failure.", "workflows-regression-test-automation.html"], ["Accessibility testing", "Tests interfaces against WCAG and fixes what fails, leaving a short list for manual audit.", "workflows-accessibility-testing.html"], ["Flaky test triage", "Separates real failures from noise, repairs unstable tests or parks them with a named owner and an end date.", "workflows-flaky-test-triage.html"], ["Test case migration", "Moves tests to a new framework in batches, proving each one asserts the same behaviour.", "workflows-test-case-migration.html"], ["Test case rationalization", "Removes duplicate and dead tests with evidence, without touching the only test that covers a risk.", "workflows-test-case-rationalisation.html"]]], ["Secure", "Non-functional assurance", "shield-check", "Approval where the workflow sets one", "Evidence pack", [["Performance testing", "Load-tests a release candidate against your profile and traces any slowdown to the component behind it.", "workflows-performance-testing.html"], ["Security testing and remediation", "Takes scanner findings to fixes, and closes each one only when a re-scan comes back clean.", "workflows-security-testing-and-remediation.html"], ["VAPT testing and remediation", "Maps pen-test findings to code, fixes them and packages the evidence for your retest.", "workflows-vapt-testing-and-remediation.html"], ["Resilience testing", "Injects failure against your recovery objectives, only in windows you have approved.", "workflows-resilience-testing.html"], ["SOC 2 evidence capture", "Builds an audit evidence pack for a control set from your delivery record, listing every gap.", "workflows-soc-2-evidence-capture.html"], ["Open-source compliance", "Generates an SBOM per release and blocks licences your policy does not allow.", "workflows-open-source-compliance.html"]]], ["Modernise", "Modernisation and migration", "refresh-cw", "Approval where the workflow sets one", "Equivalence evidence", [["Framework upgrades", "Upgrades a service to a new framework or runtime, proven by your existing tests running unchanged.", "workflows-framework-upgrades.html"], ["Legacy code migration", "Translates COBOL, PL/I or RPG programs and proves equivalence field by field.", "workflows-legacy-code-migration.html"], ["Database migration", "Moves schemas and stored logic to a new engine, reconciling every batch before it is accepted.", "workflows-database-migration.html"]]], ["Operate", "Fleet operations", "layers", "Wave plan approved before patching", "Closure report per repository", [["Vulnerability remediation", "Maps an advisory to each affected repository, rolls out patches wave by wave and verifies every one.", "workflows-vulnerability-remediation.html"], ["SBOM maintenance", "Keeps bills of materials current across repositories, so exposure is known before the next advisory.", "workflows-sbom-maintenance.html"], ["Documentation refresh", "Finds where documentation no longer matches the code and raises the corrections.", "workflows-documentation-refresh.html"], ["Cloud resource FinOps", "Finds waste and right-sizing, applies the change on approval and measures the real saving.", "workflows-cloud-resource-finops.html"], ["Snowflake cost optimization", "Tunes warehouses, auto-suspend and costly queries, then measures the credit saving.", "workflows-snowflake-cost-optimisation.html"]]], ["Run", "Run and operate", "siren", "Incident commander approves every action", "Cause analysis, runbook", [["Incident management", "Narrows an incident to its likely cause and readies a fix, with a human commander approving every action.", "workflows-incident-management.html"], ["Automated production support", "Investigates L2 and L3 tickets against the live system, then resolves or escalates with context.", "workflows-automated-production-support.html"], ["Production support runbook generation", "Keeps runbooks true to the live system, with every step executed before it is published.", "workflows-production-support-runbook-generation.html"], ["Release notes generation", "Assembles release notes by audience, approval evidence and a rollback plan for the change record.", "workflows-release-notes-generation.html"]]], ["Plan", "Plan and specify", "list-tree", "Architect selects the option", "Story set, options paper", [["Requirement grooming and decomposition", "Turns an epic into stories and acceptance criteria grounded in the code that exists today.", "workflows-requirement-grooming-and-decomposition.html"], ["Solution blueprint", "Compares two or three ways to build a change, scored on cost, blast radius and risk, with diagrams.", "workflows-solution-blueprint.html"]]], ["Assess", "One-off assessments", "scan-search", "Approval where the workflow sets one", "Ranked remediation backlog", [["AWS Well-Architected review", "Reviews AWS accounts against the pillars and returns a ranked backlog tied to workloads.", "workflows-aws-well-architected-review.html"], ["Vendor code assessment", "Checks a supplier's handover for quality, security, licences and whether it builds at all.", "workflows-vendor-code-assessment.html"]]]];
(function(){const f=$('#tgf'),g=$('#tgg'),cnt=$('#tgcount');if(!f)return;const AR2='<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 7h10v10" /> <path d="M7 17 17 7" /></svg>';
g.classList.add('tg3');
const TT={};$$('i',document.getElementById('tgtools').content).forEach(i=>TT[i.dataset.k]=i.innerHTML);
const TS={Build:['jira','github','figma'],Assure:['github','jira','gitlab'],Secure:['github','sentry'],Modernise:['github','docker','kubernetes'],Operate:['kubernetes','terraform','datadog'],Run:['sentry','datadog','grafana'],Plan:['jira','figma','linear'],Assess:['github','jira']};
const tools=k=>(TS[k]||[]).map(n=>`<b title="">${TT[n]||''}</b>`).join('');
const card=(st,t,n,ix)=>{const tall=n<=3,wide=n===2||n===4||(n===5&&ix>2);return `<a class="tcard tpx${tall?' tall':''}${wide?' wide':''}" href="${t[2]}"><div class="tch"><span class="tico">${TGI[st[2]]||TGI['zap']}</span><span class="tarr" aria-hidden="true">${AR2}</span></div><div class="tcb"><h3>${t[0]}</h3><p>${t[1]}</p><div class="tmeta"><div class="tflow"><span class="tf"><b>Trigger</b>${PV[st[0]][0]}</span><span class="tf"><b>Agent</b>${PV[st[0]][1]}</span><span class="tf"><b>Gate</b>${PV[st[0]][2]}</span><s></s></div><div class="tout"><b>Output</b>${st[4]}</div></div><span class="ttools">${tools(st[0])}</span></div></a>`};
const m=document.createElement('span');m.className='tgm';const pb=document.createElement('span');pb.className='tgp';pb.innerHTML='<i></i>';
TG.forEach((st,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('role','tab');b.innerHTML=`<span>${st[1]}</span><em>${st[5].length}</em>`;b.addEventListener('click',()=>{if(i!==cur)show(i);hold()});f.appendChild(b)});
f.appendChild(m);f.appendChild(pb);
const G=window.gsap,anim=!!(G&&!reduce);let cur=-1,busy=null,ptw=null,vis=false,held=0;const DWELL=4.6;
function place(i,first){const b=$$('button',f)[i];if(!b)return;const y=b.offsetTop+b.offsetHeight/2-3,py=b.offsetTop+b.offsetHeight-4,w=b.querySelector('span').offsetWidth;
 if(!anim||first){if(G)G.set(m,{y});else m.style.transform=`translateY(${y}px)`}
 else{const d=Math.abs(y-(G.getProperty(m,'y')||0));
  G.timeline().to(m,{y,duration:.55,ease:'power3.inOut'},0).to(m,{scaleY:1+Math.min(d/14,6),scaleX:.7,duration:.27,ease:'power2.in'},0).to(m,{scaleY:1,scaleX:1,duration:.5,ease:'elastic.out(1,.45)'},.27)}
 pb.style.top=py+'px';pb.style.width=w+'px';pb.style.left=(b.offsetLeft+b.querySelector('span').offsetLeft)+'px'}
function render(i){const st=TG[i],items=st[5].slice(0,6),n=items.length;g.dataset.n=n;g.innerHTML=items.map((t,ix)=>card(st,t,n,ix)).join('');
 cnt.textContent=`${n} templates in ${st[1]}`}
function intro(){if(!anim)return;const cs=$$('.tcard',g);
 G.fromTo(cs,{y:22,opacity:0,scale:.96,filter:'blur(8px)'},{y:0,opacity:1,scale:1,filter:'blur(0px)',duration:.6,stagger:.06,ease:'power3.out',clearProps:'transform,filter,opacity'});
 G.fromTo($$('.tico',g),{scale:.4,rotate:-20},{scale:1,rotate:0,duration:.7,stagger:.06,delay:.12,ease:'back.out(2.2)',clearProps:'transform'});
 G.fromTo($$('.tflow .tf,.tout',g),{x:-10,opacity:0},{x:0,opacity:1,duration:.4,stagger:.05,delay:.35,ease:'power2.out',clearProps:'transform,opacity'})}
function show(i,first){cur=i;$$('button',f).forEach((b,k)=>b.setAttribute('aria-selected',k===i));place(i,first);progress();
 if(busy)busy.kill();const old=$$('.tcard',g);
 if(!anim||first||!old.length){render(i);if(!first)intro();return}
 busy=G.to(old,{y:-12,opacity:0,scale:.98,filter:'blur(6px)',duration:.24,stagger:.025,ease:'power2.in',onComplete(){render(i);intro()}})}
function progress(){if(!anim)return;const bar=pb.querySelector('i');if(ptw)ptw.kill();G.set(bar,{scaleX:0});
 if(Date.now()<held||!vis)return;ptw=G.to(bar,{scaleX:1,duration:DWELL,ease:'none',onComplete(){if(vis&&!document.hidden&&Date.now()>=held)show((cur+1)%TG.length)}})}
function hold(){held=Date.now()+12000;if(ptw)ptw.kill();if(G)G.set(pb.querySelector('i'),{scaleX:0});clearTimeout(hold.t);hold.t=setTimeout(progress,12050)}
const tgx=g.closest('.tgx')||g;tgx.addEventListener('mouseenter',()=>{held=Date.now()+1e9;if(ptw)ptw.pause()});tgx.addEventListener('mouseleave',()=>{held=0;progress()});
render(0);show(0,true);addEventListener('resize',()=>place(cur,true));
if(document.fonts)document.fonts.ready.then(()=>place(cur,true));
if(anim)new IntersectionObserver(es=>es.forEach(e=>{const was=vis;vis=e.isIntersecting;if(vis&&!was)progress();if(!vis&&ptw)ptw.pause()}),{threshold:.3}).observe(g);
})();
let autoTw=null,auto=false,inView=false;function runAuto(){}
/* ---------- bars */
$$('.bars .b,.spark .b').forEach(b=>{b.dataset.h.split(',').forEach(h=>{const i=document.createElement('i');i.style.height=h+'px';b.appendChild(i)})});

/* ---------- orbit lines */
function drawLines(){const o=$('#orbit');if(!o)return;const s=$('svg.lines',o);const r=o.getBoundingClientRect();s.setAttribute('viewBox',`0 0 ${r.width} ${r.height}`);s.innerHTML=$$('.orb',o).map(e=>`<line x1="${r.width/2}" y1="${r.height/2}" x2="${parseFloat(e.style.left)/100*r.width}" y2="${parseFloat(e.style.top)/100*r.height}"/>`).join('')}
drawLines();addEventListener('resize',drawLines);

function fitFlow(){const w=document.querySelector('#run .wrap'),cs=getComputedStyle(w),iw=w.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);document.documentElement.style.setProperty('--fs',innerWidth>760?Math.min(1,(iw-2)/1374):1)}fitFlow();addEventListener('resize',fitFlow);

/* ---------- faq */
$$('.q').forEach((q,i)=>{const b=$('button',q),a=$('.a',q);const set=(open,instant)=>{q.classList.toggle('open',open);b.setAttribute('aria-expanded',open);if(window.gsap&&!reduce&&!instant)gsap.to(a,{height:open?'auto':0,duration:.45,ease:'power3.inOut'});else a.style.height=open?'auto':'0'};b.addEventListener('click',()=>{const o=!q.classList.contains('open');$$('.q.open').forEach(x=>{if(x!==q){x.classList.remove('open');$('button',x).setAttribute('aria-expanded',false);if(window.gsap&&!reduce)gsap.to($('.a',x),{height:0,duration:.4,ease:'power3.inOut'});else $('.a',x).style.height='0'}});set(o)});if(i===0)set(true,true)});

/* ---------- doors */
const doors=$$('.door');
function openDoor(d){if(d.classList.contains('open'))return;const prev=$('.door.open');
  if(!window.gsap||reduce||innerWidth<=760){doors.forEach(x=>{x.classList.toggle('open',x===d);x.setAttribute('aria-expanded',x===d)});return}
  const tl=gsap.timeline({defaults:{ease:'power3.inOut',duration:.7}});
  tl.to(prev.querySelector('.opened'),{autoAlpha:0,duration:.2},0).to(d.querySelector('.closed'),{autoAlpha:0,duration:.2},0)
    .to(prev,{flexGrow:1},0).to(d,{flexGrow:3.45},0)
    .add(()=>{prev.classList.remove('open');d.classList.add('open');prev.setAttribute('aria-expanded',false);d.setAttribute('aria-expanded',true);gsap.set([prev,d],{clearProps:'flexGrow'});gsap.set($$('.closed,.opened',prev).concat($$('.closed,.opened',d)),{clearProps:'all'})},.7)
    .fromTo(d.querySelector('.opened'),{autoAlpha:0,y:16},{autoAlpha:1,y:0,duration:.5,ease:'power3.out',clearProps:'all'},.7)
    .fromTo(prev.querySelector('.closed'),{autoAlpha:0,y:10},{autoAlpha:1,y:0,duration:.4,ease:'power3.out',clearProps:'all'},.7)}
doors.forEach(d=>{d.addEventListener('click',e=>{if(e.target.closest('a'))return;openDoor(d)});d.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();openDoor(d)}})});

/* ---------- prompt typing */
const typed=$('#typed');const PROMPTS=['Fix the webhook retries dropping on 429 and open a pull request','Take ENG-2291 from Jira story to pull request, with QA','Migrate the checkout test suite and keep coverage mapped to risk','Remediate the open CVE across every repository'];
let typeTl=null;
function typeLoopOld(list){if(typeTl)typeTl.kill();if(reduce||!window.gsap){typed.textContent=list[0];return}typeTl=gsap.timeline({repeat:-1});list.forEach(p=>{const o={n:0};typeTl.to(o,{n:p.length,duration:p.length*.035,ease:'none',onUpdate:()=>typed.textContent=p.slice(0,Math.round(o.n))}).to({}, {duration:1.8}).to(o,{n:0,duration:.5,ease:'power1.in',onUpdate:()=>typed.textContent=p.slice(0,Math.round(o.n))})})}
const pin=$('#pin');function typeLoop(){}
$$('.chip').forEach(c=>c.addEventListener('click',()=>{pin.value=c.dataset.p;pin.focus({preventScroll:true});pin.setSelectionRange(pin.value.length,pin.value.length);$('#prompt').classList.add('has');if(window.gsap&&!reduce)gsap.fromTo('#prompt',{scale:.99},{scale:1,duration:.5,ease:'back.out(3)'})}));
pin.addEventListener('input',()=>$('#prompt').classList.toggle('has',pin.value.trim().length>0));
pin.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();$('#prompt .btn-red').click()}});
if(matchMedia('(hover:hover) and (min-width:900px)').matches)setTimeout(()=>{if(scrollY<40)pin.focus({preventScroll:true})},1700);
$$('.cchips button').forEach(c=>c.addEventListener('click',()=>{const i=$('#cin');i.value=c.dataset.p;i.focus()}));

/* ---------- essays carousel */
(function(){const l=$('#povlist');if(!l)return;const L=$('#povL'),R=$('#povR'),step=()=>l.querySelector('.thesis').offsetWidth+24,upd=()=>{L.disabled=l.scrollLeft<4;R.disabled=l.scrollLeft>l.scrollWidth-l.clientWidth-4};L.addEventListener('click',()=>l.scrollBy({left:-step(),behavior:'smooth'}));R.addEventListener('click',()=>l.scrollBy({left:step(),behavior:'smooth'}));l.addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()})();
/* ---------- operating model */
(function(){const root=$('#om');if(!root)return;const tabs=$$('.omx-tabs button',root),cards=$$('.omx-card',root),sts=$$('.omx-line .st',root),bar=$('.omx-line i',root),cap=$('#omcap');
const CAP=['You set the goal, the constraints and the risk you will accept.','Long-running agents work the task in a sandbox, grounded in your context.','A run closes on a re-scan, a parity check or a red-then-green test. Not on a claim.'];
const POS=sts.map(s=>parseFloat(s.style.left));let cur=0;
function card(i){if(i===cur)return;const prev=cards[cur],next=cards[i];tabs.forEach((t,k)=>{t.classList.toggle('on',k===i);t.setAttribute('aria-selected',k===i)});cap.textContent=CAP[i];
 if(window.gsap&&!reduce){gsap.to(prev,{y:-18,autoAlpha:0,scale:.97,duration:.35,ease:'power2.in',onComplete:()=>prev.classList.remove('on')});gsap.fromTo(next,{y:26,autoAlpha:0,scale:.96},{y:0,autoAlpha:1,scale:1,duration:.55,delay:.15,ease:'power3.out',onStart:()=>next.classList.add('on')});gsap.fromTo(cap,{opacity:0,y:8},{opacity:1,y:0,duration:.5,delay:.15})}
 else cards.forEach((c,k)=>c.classList.toggle('on',k===i));cur=i}
function lit(w){sts.forEach((s,k)=>s.classList.toggle('on',w>=POS[k]-.5))}
if(!window.gsap||reduce){bar.style.width='100%';sts.forEach(s=>s.classList.add('on'));tabs.forEach((t,i)=>t.addEventListener('click',()=>card(i)));return}
const o={w:0},upd=()=>{bar.style.width=o.w+'%';lit(o.w)};
/* r170: timed loop again (not scroll-linked), same pace throughout */
const SP=.085;
const tl=gsap.timeline({paused:true,repeat:-1,onRepeat:()=>{}})
 .set(o,{w:0,onComplete:upd}).to(bar,{opacity:1,duration:.3}).call(()=>card(0))
 .addLabel('p0').to(o,{w:POS[1],duration:(POS[1]-0)*SP,ease:'none',onUpdate:upd})
 .addLabel('p1').call(()=>card(1)).to(o,{w:POS[2],duration:(POS[2]-POS[1])*SP,ease:'none',onUpdate:upd})
 .addLabel('p2').call(()=>card(2)).to(o,{w:POS[3],duration:(POS[3]-POS[2])*SP,ease:'none',onUpdate:upd})
 .to(o,{w:100,duration:(100-POS[3])*SP,ease:'none',onUpdate:upd}).to(bar,{opacity:0,duration:.45,ease:'power1.in'}).call(()=>sts.forEach(x=>x.classList.remove('on'))).to({},{duration:.15});
gsap.set(sts,{autoAlpha:0,y:10});upd();
let started=false,vis=false,resume=null;
ScrollTrigger.create({trigger:root,start:'top 70%',once:true,onEnter:()=>{started=true;gsap.to(sts,{autoAlpha:1,y:0,duration:.6,stagger:.18,ease:'power3.out'});if(vis)tl.play()}});
new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(!started)return;if(vis&&!resume&&!root._hov)tl.play();else if(!vis)tl.pause()},{threshold:.35}).observe(root);
/* r173: no pause on hover */
tabs.forEach((t,i)=>t.addEventListener('click',()=>{tl.pause();clearTimeout(resume);tl.seek('p'+i,false);gsap.set(bar,{opacity:1});o.w=i?POS[i]:POS[0];upd();card(i);tl.seek('p'+i,false);resume=setTimeout(()=>{resume=null;if(vis&&!root._hov)tl.play()},4000)}));
})();
/* ---------- platform variations */
(function(){const root=$('#pfa');if(!root)return;const tabs=$$('.pt',root).sort((a,b)=>a.dataset.i-b.dataset.i),panes=$$('.pane',root),DUR=5;let cur=0,tw=null,vis=false;
function run(){if(tw)tw.kill();const b=tabs[cur].querySelector('.pg b');if(!window.gsap||reduce||matchMedia('(max-width:760px)').matches){b.style.transform='scaleX(1)';return}tw=gsap.fromTo(b,{scaleX:0},{scaleX:1,duration:DUR,ease:'none',paused:!vis||root._hov,onComplete:()=>go((cur+1)%tabs.length)})}
function go(i){const prev=panes[cur],next=panes[i];tabs.forEach((t,k)=>{t.classList.toggle('on',k===i);t.setAttribute('aria-pressed',k===i)});
 if(prev!==next){if(window.gsap&&!reduce){gsap.to(prev,{autoAlpha:0,duration:.22,ease:'power1.in',onComplete:()=>prev.classList.remove('on')});gsap.fromTo(next,{autoAlpha:0},{autoAlpha:1,duration:.3,delay:.14,ease:'power1.out',onStart:()=>next.classList.add('on')});gsap.from(next.querySelectorAll('.mb>*,.wcanvas>*,.log p,.lib .r,.chk p,.kpis>div'),{opacity:0,y:10,duration:.4,stagger:.06,delay:.3,ease:'power2.out',clearProps:'opacity,transform'})}else{panes.forEach((p,k)=>p.classList.toggle('on',k===i))}}
 cur=i;run();window.pxShow&&window.pxShow(i)}
tabs.forEach((t,i)=>t.addEventListener('click',()=>go(i)));
const stg=root.querySelector('.stage')||root;/* r184: no pause on hover */stg.addEventListener('mouseleave',()=>{root._hov=false;root.classList.remove('paused');if(tw&&vis)tw.play();window.pxPause&&window.pxPause(false)});
if('IntersectionObserver' in window){new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting;if(tw)(vis&&!root._hov)?tw.play():tw.pause()}),{threshold:.25}).observe(root)}else vis=true;
run();
const pfb=$('#pfb');if(pfb&&window.gsap&&!reduce){gsap.registerPlugin(ScrollTrigger);
 gsap.from('#pfb .gov,#pfb .brow,#pfb .bcard,#pfb .bfoot',{y:30,opacity:0,filter:'blur(10px)',duration:.8,stagger:.09,ease:'power3.out',scrollTrigger:{trigger:pfb,start:'top 80%'}});
 const sp=$$('.btrack span',pfb),tl=gsap.timeline({repeat:-1,repeatDelay:1.2,scrollTrigger:{trigger:'.btrack',start:'top 88%',toggleActions:'play pause resume pause'}});
 tl.set(sp,{className:''}).set(sp[4],{className:'end'}).set(sp[0],{className:'on'}).fromTo('.btrack i',{scaleX:0},{scaleX:1,duration:3.2,ease:'none'},0);
 [1,2,3].forEach(n=>tl.set(sp[n],{className:'on'},n*.8));tl.set(sp[4],{className:'end on'},3.2);
 const rs=$$('.runs span',pfb);let r=2;setInterval(()=>{rs[r].classList.remove('on');r=(r+1)%rs.length;rs[r].classList.add('on')},1800)}
})();
/* ---------- product panel v2 animation */
(function(){const root=document.getElementById('pfa');if(!root)return;const W=root.querySelector('.pxw');if(!W)return;
const st=root.querySelector('.stage');
function fit(){const k=Math.min(1,(st.clientWidth-24)/420,(st.clientHeight-24)/504);W.style.transform=`scale(${k})`;W.style.margin=`${-(504*(1-k))/2}px ${-(420*(1-k))/2}px`}
fit();addEventListener('resize',fit);
const G=window.gsap,red=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;let tl=null;
function along(path,dot,dur,opt={}){const L=path.getTotalLength(),o={p:0};return G.to(o,Object.assign({p:1,duration:dur,ease:'power1.inOut',onUpdate(){const pt=path.getPointAtLength(o.p*L);dot.setAttribute('cx',pt.x);dot.setAttribute('cy',pt.y)}},opt))}
function count(el,to,dur,fmt){const o={v:0};return G.to(o,{v:to,duration:dur,ease:'power2.out',onUpdate(){el.textContent=fmt(o.v)}})}
const A={
0(p){const t=G.timeline();const ns=p.querySelectorAll('.pxn'),ws=p.querySelectorAll('.pxwire .w'),pk=p.querySelector('.pk');
 ws.forEach(w=>{const L=w.getTotalLength();w.style.strokeDasharray=w.classList.contains('loop')?'':L;w.style.strokeDashoffset=w.classList.contains('loop')?0:L});
 t.from(p.querySelectorAll('.pxmain>*'),{opacity:0,duration:.35,ease:'power1.out'})
  .from(ns,{scale:.85,opacity:0,duration:.38,stagger:.14,ease:'back.out(1.6)'},.2)
  .to([...ws].filter(w=>!w.classList.contains('loop')),{strokeDashoffset:0,duration:.35,stagger:.1,ease:'power1.inOut'},.35)
  .from(p.querySelector('.loop'),{opacity:0,duration:.4},1.1).from(p.querySelector('.pxtagl'),{opacity:0,duration:.3},1.2)
  .from(p.querySelector('.pxsat'),{x:24,opacity:0,duration:.55,ease:'power3.out'},1.0)
  .from(p.querySelector('.pxchip'),{y:-10,opacity:0,duration:.45,ease:'power3.out'},.6)
  .set(pk,{opacity:1},1.3);
 const path=[ws[0],ws[1],ws[3],ws[5]];let at=1.3;path.forEach(w=>{t.add(along(w,pk,.42,{ease:'none'}),at);at+=.42});t.to(pk,{opacity:0,duration:.2},at);
 return t},
1(p){const t=G.timeline();const rows=p.querySelectorAll('.pxst'),clk=p.querySelector('.pxclock');
 t.from(p.querySelectorAll('.pxmain>*'),{opacity:0,duration:.35,ease:'power1.out'}).from(p.querySelectorAll('.pxg'),{y:10,opacity:0,duration:.4,stagger:.08,ease:'power2.out'},.2)
  .from(p.querySelectorAll('.pxg .v'),{strokeDasharray:'0 100',duration:1,ease:'power2.out'},.35);
 rows.forEach((r,i)=>{t.from(r,{opacity:0,x:-8,duration:.3,ease:'power2.out'},.45+i*.32).from(r.querySelector('.pxok'),{scale:0,duration:.3,ease:'back.out(2)'},.62+i*.32)});
 t.add(count(clk,57,2.4,v=>'00:'+String(Math.round(v)).padStart(2,'0')),.3).from(p.querySelector('.pxsat'),{x:20,opacity:0,duration:.5,ease:'power3.out'},1.4);return t},
2(p){const t=G.timeline();const es=p.querySelectorAll('.pxedges .e:not(.hot)'),hot=p.querySelector('.e.hot'),pk=p.querySelector('.pk2');
 t.from(p.querySelectorAll('.pxmain>*'),{opacity:0,duration:.35,ease:'power1.out'}).from(p.querySelector('.pxhub'),{scale:.7,opacity:0,duration:.5,ease:'back.out(1.7)'},.2)
  .fromTo(es,{strokeDasharray:'0 100'},{strokeDasharray:'100 100',duration:.45,stagger:.07,ease:'power2.out'},.45)
  .from(p.querySelectorAll('.pxgn'),{scale:.6,opacity:0,duration:.4,stagger:.07,ease:'back.out(1.8)'},.55)
  .from(p.querySelector('.pxfind'),{y:24,opacity:0,duration:.55,ease:'power3.out'},1.3)
  .fromTo(hot,{strokeDasharray:'0 100',opacity:1},{strokeDasharray:'100 100',duration:.6,ease:'power2.inOut'},1.8).set(pk,{opacity:1},1.8);
 t.add(along(hot,pk,.6),1.8);t.to(pk,{attr:{r:9},opacity:0,duration:.5},2.4);return t},
3(p){const t=G.timeline();const b=p.querySelector('.pxkpis b[data-to]');
 t.from(p.querySelectorAll('.pxmain>*'),{opacity:0,duration:.35,ease:'power1.out'}).from(p.querySelectorAll('.pxkpis>div'),{y:10,opacity:0,duration:.4,stagger:.08},.2)
  .add(count(b,1284,1.4,v=>Math.round(v).toLocaleString('en-US')),.3)
  .fromTo(p.querySelectorAll('.pxspk path'),{strokeDasharray:'0 100'},{strokeDasharray:'100 100',duration:.9,stagger:.1,ease:'power2.out'},.4)
  .fromTo(p.querySelectorAll('.pxarea .la,.pxarea .lb'),{strokeDasharray:'0 100'},{strokeDasharray:'100 100',duration:1.3,ease:'power2.inOut'},.6)
  .from(p.querySelectorAll('.pxarea .fa,.pxarea .fb'),{opacity:0,duration:.8},1.1)
  .from(p.querySelectorAll('.pxarea .cur,.pxarea .cd,.pxtip'),{opacity:0,duration:.35},1.8).from(p.querySelector('.pxtip'),{y:6,duration:.35},1.8)
  .from(p.querySelector('.pxsat'),{x:22,opacity:0,duration:.5,ease:'power3.out'},1.2)
  .from(p.querySelectorAll('.pxbar u'),{scaleX:0,duration:.7,stagger:.08,ease:'power2.out'},1.45);return t},
4(p){const t=G.timeline();const ty=p.querySelector('.pxtype'),txt='ENG-2291',cur=p.querySelector('.pxcursor'),go=p.querySelector('.pxmodal .go');
 t.from(p.querySelectorAll('.pxmain>*'),{opacity:0,duration:.35,ease:'power1.out'}).from(p.querySelectorAll('.pxwf'),{y:12,opacity:0,duration:.4,stagger:.08,ease:'power2.out'},.2)
  .from(p.querySelector('.pxmodal'),{y:30,scale:.96,opacity:0,duration:.5,ease:'power3.out'},.9);
 const o={n:0};t.to(o,{n:txt.length,duration:.8,ease:'none',onUpdate(){ty.textContent=txt.slice(0,Math.round(o.n))}},1.4)
  .fromTo(cur,{x:-120,y:-60,opacity:0},{x:0,y:0,opacity:1,duration:.7,ease:'power2.inOut'},2.2)
  .to(go,{scale:.92,duration:.1,yoyo:true,repeat:1},2.95).set(go,{background:'#3DD68C',textContent:'Running'},3.1);
 t.eventCallback('onStart',()=>{ty.textContent='';go.style.background='';go.textContent='Start run'});return t},
5(p){const t=G.timeline();const w=p.querySelector('.pxgt.wait'),n=p.querySelector('.pxgn5'),s=p.querySelector('.pxst5'),ring=p.querySelector('.pxring .v'),ap=p.querySelector('.pxappr .go'),last=p.querySelector('.pxlast');
 t.eventCallback('onStart',()=>{w.classList.remove('done');n.textContent='0';s.textContent='Waiting';ap.style.background='';ap.textContent='Approve';G.set(ring,{strokeDasharray:'0 100'})});
 t.from(p.querySelectorAll('.pxmain>.pxh,.pxmain>.pxpr,.pxmain>.pxgov'),{opacity:0,duration:.35,ease:'power1.out'}).from(p.querySelectorAll('.pxgt'),{x:-8,opacity:0,duration:.3,stagger:.12},.3)
  .add(count(n,3,1,v=>Math.round(v)),.4).to(ring,{strokeDasharray:'75 100',duration:1,ease:'power2.out'},.4)
  .from(p.querySelector('.pxappr'),{y:10,opacity:0,duration:.4},.9).from(p.querySelector('.pxaudit'),{opacity:0,duration:.4},1.0)
  .from(p.querySelectorAll('.pxaudit p:not(.pxlast)'),{opacity:0,duration:.3,stagger:.15},1.3).set(last,{opacity:0},0)
  .to(ap,{scale:.92,duration:.1,yoyo:true,repeat:1},2.4)
  .add(()=>{w.classList.add('done');s.textContent='Approved';n.textContent='4';ap.style.background='#3DD68C';ap.textContent='Approved'},2.6)
  .to(ring,{strokeDasharray:'100 100',duration:.6,ease:'power2.out'},2.6).to(last,{opacity:1,duration:.4},2.9);return t}
};
window.pxPause=function(v){};window.pxShow=function(i){if(!G||red)return;if(tl){tl.progress(1).kill()}const p=W.querySelector(`[data-px="${i}"]`);if(!p)return;G.set(p.querySelectorAll('*'),{clearProps:'opacity,transform,x,y,scale'});tl=A[i](p)};
if('IntersectionObserver' in window){let done=false;new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!done){done=true;const on=W.querySelector('.pane.on');window.pxShow(on?+on.dataset.px:0)}}),{threshold:.3}).observe(root)}
})();
/* ---------- nav state */
$$('#nav a[href="#"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));$$('#nav .mi').forEach(m=>{const t=m.querySelector('.top'),set=v=>t.setAttribute('aria-expanded',v);m.addEventListener('mouseenter',()=>set(true));m.addEventListener('mouseleave',()=>set(false));m.addEventListener('focusin',()=>set(true));m.addEventListener('focusout',()=>set(false))});
const nav=$('#nav'),darks=$$('.hero,.dark,.omx,.close,.pov');let lastY=scrollY;const onS=()=>{const y=scrollY;nav.classList.toggle('scrolled',y>24);nav.classList.toggle('ondark',darks.some(d=>{const r=d.getBoundingClientRect();return r.top<=30&&r.bottom>30}));if(y>lastY+6&&y>400)nav.classList.add('away');else if(y<lastY-6||y<=400)nav.classList.remove('away');lastY=y};onS();addEventListener('scroll',onS,{passive:true});

if(!window.gsap||reduce){document.documentElement.classList.remove('pre');typeLoop(PROMPTS);$('#x8').textContent='8';return}
gsap.registerPlugin(ScrollTrigger);

/* hero intro */
const h1=$('#h1');h1.innerHTML=h1.textContent.split(' ').map(w=>`<span class="w"><i>${w}</i></span>`).join(' ');
const introSel='.hero .bg,.nav .wrap,#h1,#prompt,.hero .chip,.hero .trust>*';
gsap.set(introSel,{opacity:0});
document.documentElement.classList.remove('pre');
let introDone=false;
function startIntro(){if(introDone)return;introDone=true;
 gsap.timeline({defaults:{ease:'power3.out'},delay:.25})
 .to('.hero .bg',{opacity:1,duration:1.8,ease:'power1.out'},0)
 .fromTo('.nav .wrap',{y:-14,opacity:0,filter:'blur(12px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.9},.25)
 .fromTo('#h1',{y:26,opacity:0,filter:'blur(12px)'},{y:0,opacity:1,filter:'blur(0px)',duration:1},.6)
 .fromTo('#prompt',{y:30,opacity:0,filter:'blur(12px)'},{y:0,opacity:1,filter:'blur(0px)',duration:1},.8)
 .fromTo('.hero .chip',{y:16,opacity:0,filter:'blur(12px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.7,stagger:.06},1.05)
 .fromTo('.hero .trust>*',{y:14,opacity:0,filter:'blur(12px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.7,stagger:.06},1.3)
 .add(()=>typeLoop(PROMPTS),1.3)}
function introWhenVisible(){if(document.hidden){document.addEventListener('visibilitychange',function f(){if(!document.hidden){document.removeEventListener('visibilitychange',f);startIntro()}})}else startIntro()}
if(document.readyState==='complete')introWhenVisible();else{addEventListener('load',introWhenVisible);setTimeout(introWhenVisible,3500)}
gsap.to('.hero .bg',{yPercent:14,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});

/* generic reveals */
$$('.rv').forEach(el=>gsap.from(el,{y:32,opacity:0,filter:'blur(10px)',duration:.9,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 86%'}}));

/* film grows into frame */
gsap.fromTo('#film',{scale:.86,borderRadius:8},{scale:1,borderRadius:6,ease:'none',scrollTrigger:{trigger:'#film',start:'top 95%',end:'top 25%',scrub:.6}});
gsap.to('.play',{scale:1.06,duration:1.2,yoyo:true,repeat:-1,ease:'sine.inOut'});

/* definition: words light up as you read */
gsap.from('.metrics .m',{y:28,opacity:0,filter:'blur(10px)',duration:.8,stagger:.08,ease:'power3.out',scrollTrigger:{trigger:'.metrics',start:'top 86%'}});
$$('.metrics i[data-n]').forEach(el=>{const o={v:0},n=+el.dataset.n;el.textContent='0';gsap.to(o,{v:n,duration:1.4,ease:'power2.out',onUpdate:()=>el.textContent=Math.round(o.v),scrollTrigger:{trigger:'.metrics',start:'top 86%'}})});
const def=$('#def');def.innerHTML=def.textContent.split(' ').map(w=>`<span>${w}</span>`).join(' ');
gsap.to('#def span',{opacity:1,stagger:.1,ease:'none',scrollTrigger:{trigger:def,start:'top 82%',end:'bottom 45%',scrub:.4}});

/* operating model */


gsap.from('.gates .gate,.gates .cn',{opacity:0,x:-14,duration:.45,stagger:.14,scrollTrigger:{trigger:'.gates',start:'top 86%'}});
gsap.from('.lgs span',{scale:0,duration:.45,stagger:.06,ease:'back.out(2)',scrollTrigger:{trigger:'.lgs',start:'top 88%'}});

/* use case auto-advance only while visible */


/* run: wipe the real workflow in, then the notes */
(function(){const svg=document.querySelector('#flow svg');if(!svg||!window.gsap)return;
 const NS='http://www.w3.org/2000/svg';const red='#E34234';
 const kids=[...svg.children];const nodes=kids.filter(e=>e.tagName==='g').slice(0,5);
 const links=kids.filter(e=>e.tagName!=='g');const loop=kids.find(e=>e.tagName==='path'&&e.getAttribute('stroke-dasharray'));
 const borders=nodes.map(g=>g.querySelectorAll(':scope>rect')[1]);
 if(loop)loop.classList.add('fl-loop');
 const defs=document.createElementNS(NS,'defs');defs.innerHTML='<filter id="flglow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3"/></filter>';svg.prepend(defs);
 const dot=document.createElementNS(NS,'g');dot.innerHTML=`<circle r="7" fill="${red}" opacity=".55" filter="url(#flglow)"/><circle r="3.2" fill="${red}"/>`;dot.style.opacity=0;svg.appendChild(dot);
 const segs=[[262.8,313.2],[547.2,597.6],[831.6,882],[1116,1166.4]];const Y=94.5;
 gsap.set(dot,{x:segs[0][0],y:Y});
 if(reduce)return;
 const intro=gsap.timeline({paused:true});
 /* r143: all cards and connectors appear together */
 intro.from([...nodes,...links],{opacity:0,duration:.6,ease:'sine.out'});
 const tl=gsap.timeline({repeat:-1,paused:true,repeatDelay:.4,defaults:{overwrite:'auto'}});
 const notes=[...document.querySelectorAll('#notes .note')];const on=i=>notes.forEach((n,k)=>n.classList.toggle('act',k===i));
 const base=borders.map(r=>+(r.getAttribute('stroke-opacity')||.1));
 /* card i receives the run: soft brighten, short hold, slow settle */
 const arrive=i=>{tl.addLabel('a'+tl.getChildren().length,'>');
  tl.to(dot,{opacity:0,duration:.22,ease:'sine.in'},'>-.06')
    .call(()=>{on(i);document.getElementById('notes').classList.add('flrun')},null,'<')
    .to(borders[i],{attr:{'stroke-opacity':.5},duration:.35,ease:'sine.out'},'<')
    .to(borders[i],{attr:{'stroke-opacity':base[i]},duration:1.1,ease:'sine.inOut'},'>+.25')};
 /* dot leaves a card and glides along the connector */
 const travel=(x0,x1)=>{tl.set(dot,{x:x0,y:Y},'-=1.05')
    .to(dot,{opacity:1,duration:.22,ease:'sine.out'},'<')
    .to(dot,{x:x1,duration:.75,ease:'sine.inOut'},'<')};
 tl.set(dot,{x:segs[0][0],y:Y,opacity:0});
 tl.call(()=>{on(0);document.getElementById('notes').classList.add('flrun')}).to(borders[0],{attr:{'stroke-opacity':.5},duration:.35,ease:'sine.out'}).to(borders[0],{attr:{'stroke-opacity':base[0]},duration:1.1,ease:'sine.inOut'},'>+.25');
 travel(...segs[0]);arrive(1);
 travel(...segs[1]);arrive(2);
 travel(...segs[2]);arrive(3);
 if(loop){const L=loop.getTotalLength();const o={t:1};const st=loop.getPointAtLength(L);
  tl.set(o,{t:1},'-=1.05').set(dot,{x:st.x,y:st.y},'<').to(dot,{opacity:1,duration:.22,ease:'sine.out'},'<')
    .to(o,{t:0,duration:1.8,ease:'sine.inOut',onUpdate:()=>{const p=loop.getPointAtLength(L*o.t);gsap.set(dot,{x:p.x,y:p.y})}},'<');
  arrive(1);travel(...segs[1]);arrive(2);travel(...segs[2]);arrive(3)}
 travel(...segs[3]);arrive(4);
 ScrollTrigger.create({trigger:'#flow',start:'top 85%',once:true,onEnter:()=>{intro.eventCallback('onComplete',()=>tl.play());intro.play()}});
 ScrollTrigger.create({trigger:'#flow',start:'top bottom',end:'bottom top',onLeave:()=>tl.pause(),onLeaveBack:()=>tl.pause(),onEnter:()=>intro.progress()>0&&tl.play(),onEnterBack:()=>tl.play()});
})();


/* where to start: photos resolve from motion blur */
if(window.gsap&&!reduce){gsap.fromTo('#pdoors .pimg',{filter:'blur(16px) saturate(.8)',scale:1.14,xPercent:-4},{filter:'blur(0px) saturate(.92)',scale:1.02,xPercent:0,duration:1.4,stagger:.15,ease:'power3.out',clearProps:'filter,transform',scrollTrigger:{trigger:'#pdoors',start:'top 80%'}});}

/* where to start: expanding photo doors */
(function(){const ds=$$('#pdoors .pdoor');if(!ds.length)return;const open=d=>ds.forEach(x=>x.classList.toggle('open',x===d));
ds.forEach(d=>{d.addEventListener('mouseenter',()=>open(d));d.addEventListener('focusin',()=>open(d));d.addEventListener('click',()=>open(d))})})();

/* product film: play when in view, pause when out, manual toggle */
(function(){const v=document.getElementById('fvideo'),b=document.getElementById('fvbtn');if(!v)return;let user=false;
const set=()=>{b.classList.toggle('paused',v.paused);b.setAttribute('aria-label',v.paused?'Play the product film':'Pause the product film')};
v.addEventListener('play',set);v.addEventListener('pause',set);
b.addEventListener('click',()=>{user=!v.paused;v.paused?v.play():v.pause()});
new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!user){v.play().catch(()=>{})}else if(!e.isIntersecting){v.pause()}}),{threshold:.35}).observe(v);
if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){user=true}})();
gsap.from('#notes .note',{y:26,opacity:0,filter:'blur(10px)',duration:.7,stagger:.14,ease:'power3.out',clearProps:'opacity,filter,transform',scrollTrigger:{trigger:'#notes',start:'top 88%'}});
gsap.to('.run',{backgroundPosition:'24px 48px',ease:'none',scrollTrigger:{trigger:'.run',start:'top bottom',end:'bottom top',scrub:true}});

/* steps */
if(document.getElementById('steps')){const stl=gsap.timeline({scrollTrigger:{trigger:'#steps',start:'top 75%'}});
$$('#steps .step').forEach((s,i)=>{stl.from(s.querySelector('.n'),{scale:0,duration:.4,ease:'back.out(2)'},i*.55).to(s.querySelector('.ln i'),{scaleX:1,duration:.55,ease:'power2.inOut'},i*.55+.1).from(s.querySelectorAll('h3,p'),{y:16,opacity:0,filter:'blur(10px)',duration:.5,stagger:.06},i*.55+.05).from(s.querySelectorAll('.art>*'),{y:14,opacity:0,filter:'blur(10px)',duration:.45,stagger:.1,ease:'power3.out',clearProps:'transform,filter,opacity'},i*.55+.2)});
stl.from('.art .ap',{scale:.6,opacity:0,duration:.5,ease:'back.out(2.4)',clearProps:'transform,opacity'},1.9).add(()=>$('#steps').classList.add('anim'));}

/* trust */
gsap.from('.ent-t',{opacity:0,filter:'blur(10px)',duration:.7,stagger:.1,ease:'power3.out',clearProps:'transform,filter,opacity',scrollTrigger:{trigger:'.ent',start:'top 78%',once:true}});

/* r146: outcome = headline and logos only */
(function(){const box=document.getElementById('proof');if(!box||!window.gsap)return;if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const tl=gsap.timeline({paused:true});
 tl.from(box.querySelectorAll('.oxt'),{y:28,opacity:0,filter:'blur(10px)',duration:.8,stagger:.1,ease:'power3.out',clearProps:'filter,transform'}).from(box.querySelector('.oxt-stat b'),{yPercent:18,opacity:0,filter:'blur(14px)',duration:1,ease:'power3.out',clearProps:'filter'},.15);
 (function(){const b=box.querySelector('.oxt-stat b'),o={v:1};b.setAttribute('aria-label','8x');tl.fromTo(o,{v:1},{v:8,duration:1.4,ease:'power2.out',onStart:()=>{b.textContent='1x'},onUpdate:()=>{b.textContent=Math.round(o.v)+'x'},onComplete:()=>{b.textContent='8x'}},.25)})();
 ScrollTrigger.create({trigger:box,start:'top 75%',once:true,onEnter:()=>tl.play()});
})();

/* essays */
$$('.thesis').forEach((t,i)=>{gsap.timeline({scrollTrigger:{trigger:t,start:'top 84%'}}).from(t.querySelector('.thumb'),{y:40,opacity:0,filter:'blur(10px)',duration:1,ease:'power3.out'}).from(t.querySelectorAll('.mono,.side>*'),{y:14,opacity:0,filter:'blur(10px)',duration:.5,stagger:.06},.2)});

/* orbit */
if($('#orbit'))gsap.timeline({scrollTrigger:{trigger:'#orbit',start:'top 80%'}}).from('#orbit .hub',{scale:0,duration:.6,ease:'back.out(1.8)'}).from('#orbit .lines line',{opacity:0,duration:.5,stagger:.04},.2).from('#orbit .orb',{scale:0,duration:.6,stagger:.06,ease:'back.out(1.8)'},.25);
$$('#orbit .orb').forEach((o,i)=>gsap.to(o,{y:'+='+(6+(i%3)*4),x:'+='+((i%2?1:-1)*4),duration:2.4+i*.23,yoyo:true,repeat:-1,ease:'sine.inOut',delay:1+i*.1}));
if($('#orbit'))gsap.to('#orbit .lines line',{strokeDashoffset:-14,duration:1.2,repeat:-1,ease:'none'});
gsap.from('.cats .cat',{y:18,opacity:0,filter:'blur(10px)',duration:.5,stagger:.07,scrollTrigger:{trigger:'.cats',start:'top 90%'}});

/* faq + footer */
gsap.from('#qs .q',{y:20,opacity:0,filter:'blur(10px)',duration:.6,stagger:.07,ease:'power3.out',scrollTrigger:{trigger:'#qs',start:'top 84%'}});
gsap.from('.fbrand,.fc',{y:20,opacity:0,filter:'blur(10px)',duration:.6,stagger:.06,scrollTrigger:{trigger:'footer',start:'top 88%'}});

/* button press feedback */
$$('.btn-red').forEach(b=>{b.addEventListener('mouseenter',()=>gsap.to(b,{scale:1.03,duration:.25,ease:'power2.out'}));b.addEventListener('mouseleave',()=>gsap.to(b,{scale:1,duration:.3,ease:'power2.out'}))});
addEventListener('load',()=>ScrollTrigger.refresh());
})();
/* Book a demo popup + contact links, site wide */
(function(){var s=document.createElement('script');s.src='js/demo.js';s.defer=true;document.head.appendChild(s)})();
/* v674 (Partha: the prompt must pull people in): after the intro, put the caret in the prompt on desktop, and click anywhere on the box to type */
(function(){var pr=document.getElementById('prompt'),pi=document.getElementById('pin');if(!pr||!pi)return;
 pr.addEventListener('mousedown',function(e){if(e.target.closest('a,button'))return;if(e.target!==pi){e.preventDefault();pi.focus({preventScroll:true})}});
 if(matchMedia('(pointer:fine)').matches)setTimeout(function(){if(scrollY<120&&document.activeElement===document.body)pi.focus({preventScroll:true})},2300)})();
