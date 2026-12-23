/* <html data-grade data-home data-site> locks the page to one grade inside another course; without them both grades show.
   Routes: #9 home, #9-check, #9-result, #9-claim-3 (lesson, step 1-5). Everything is saved on this phone only. */
const $=s=>document.querySelector(s),P='essay-',FIX=document.documentElement.dataset;
const get=(k,d)=>{try{return JSON.parse(localStorage.getItem(P+k))??d}catch{return d}},set=(k,v)=>{try{localStorage.setItem(P+k,JSON.stringify(v))}catch{}};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const mk=s=>esc(s).replace(/\{([cex]):([^}]*)\}/g,'<mark class="$1">$2</mark>');
const words=t=>t.trim().split(/\s+/).filter(Boolean).length;
/* an answer is ready when it has 6 words and no blank of the frame is left */
const ready=t=>!/__/.test(t)&&words(t)>=6,wait=t=>/__/.test(t)?'Fill the blanks first':'Write 6 words first';
const STEP=['Learn','Examples','Spot','Try','Check'];
let G,R,N,ret=null,i=0,ui={},UI={};
const path=()=>SK.filter(s=>s.g.includes(G)),tests=()=>path().filter(s=>s.test),les=id=>L[id]&&L[id][G];
const st=()=>get('st'+G,{}),mark=(id,v)=>set('st'+G,{...st(),[id]:v});
const today=()=>path().find(s=>les(s.id)&&st()[s.id]!=='ok')||path().find(s=>st()[s.id]!=='ok')||path()[0];
const num=s=>path().indexOf(s)+1;
const badge=s=>({fix:'<small class="fix">Fix</small>',ok:'<small class="ok">Done</small>'})[st()[s.id]]||(les(s.id)?'<small>5 steps</small>':'<small>Soon</small>');
const row=s=>`<a href="#${G}-${s.id}" class="${s===today()?'now':''}"><i>${st()[s.id]==='ok'?'✓':num(s)}</i><span>${s.n}</span>${badge(s)}</a>`;
const page=(top,main,foot='')=>{$('#app').innerHTML=`${top}<main>${main}</main>${foot&&`<footer>${foot}</footer>`}`;$('main').scrollTop=0};
const head=t=>`<header><a class="btn" href="#${G}">Contents</a><b>${t}</b>${ret&&ret!==location.hash?`<a class="btn" data-back href="${ret}">Return</a>`:''}</header>`;
const box=(t,b,c='')=>`<div class="box ${c}"><b>${t}</b>${b}</div>`;
/* plain meaning of a hard quote: a small button in the line, the meaning below it */
const mb=m=>m?` <button class="meanb" data-mean aria-expanded="${!!ui.mean}">What it means</button>`:'',mt=m=>m&&ui.mean?`<p class="meant">${esc(m)}</p>`:'';
const LV=['Starting','Getting there','Strong'];
const chips=(a,on,k)=>`<div class="chip" role="group">${a.map((t,j)=>`<button data-${k}="${j}" aria-pressed="${j===on}">${t}</button>`).join('')}</div>`;

function home(){
 const t=today(),done=path().filter(s=>st()[s.id]==='ok').length;
 page(FIX.grade?`<header><a class="btn" href="${FIX.home}">${FIX.site}</a><b>Grade ${G} Essay</b><a class="btn" data-new href="#${G}-check">Check my essay</a></header>`:`<header><nav class="seg" aria-label="Grade">${[9,12].map(g=>`<a href="#${g}" class="${g===G?'on':''}" ${g===G?'aria-current="page"':''}>Grade ${g}</a>`).join('')}</nav></header>`,
 `<div class="today"><small>Today · lesson ${num(t)} of ${path().length} · 20 min · ${done} done</small><h1>${t.n}</h1></div><nav class="list path">${path().map(row).join('')}</nav>`,
 `<a class="btn go" href="#${G}-${t.id}">${done?'Continue':'Start'}: lesson ${num(t)}</a>`)}
function check(){
 const t=tests(),s=t[i];
 page(head(`${i+1} of ${t.length}`),`<p class="dim">Have your essay beside you.</p><h1>${s.test}</h1>${box('How to tell',s.how)}`,`<button data-a="fix" class="go">Not yet</button><button data-a="ok" class="go">Yes</button>`)}
function result(){
 const f=tests().filter(s=>st()[s.id]==='fix');
 page(head('My result'),f.length?`<h1>Start with: ${f[0].n}</h1><p class="dim">Fix one, rewrite, then check again.</p><nav class="list">${f.map(row).join('')}</nav>`:'<h1>No weak spots found.</h1><p>Wait a day, read it aloud, then check again. Or ask a classmate to answer the questions.</p>',
 f.length?`<a class="btn go" data-keep href="#${G}-${f[0].id}">Fix this first</a>`:`<a class="btn go" href="#${G}">Contents</a>`)}
function short(s){
 page(head(`${num(s)}. ${s.n}`),`<h1>${s.rule}</h1>${box('Weak',esc(s.weak))}${box('Strong',mk(s.good),'good')}<p>${s.why}</p><p class="dim">Examples and practice: soon.</p>`,
 st()[s.id]==='fix'?`<button class="go" data-done="${s.id}">I fixed this in my essay</button>`:`<a class="btn go" href="#${G}-${today().id}">Go to today's lesson</a>`)}
function lesson(s){
 const d=les(s.id),nx=t=>`<a class="btn go" href="#${G}-${s.id}-${N+1}">${t}</a>`;let m,f;
 if(N===1){const l=d.learn;m=`<h1>${l.rule}</h1>${l.src?`<div class="box">${esc(l.src)}${l.from?`<div class="dim">${l.from||''}${mb(l.mean)}</div>`:''}${mt(l.mean)}</div>`:''}${l.lines.map(([a,b])=>`<div><b>${a}</b><br>${mk(b)}</div>`).join('')}<p class="tip">${l.why}</p>`;f=nx('See 3 examples')}
 if(N===2){const k=ui.ex|0,e=d.ex[k];m=`${chips(d.ex.map((e,j)=>`${j+1}. ${e.t}`),k,'ex')}<p class="dim">${esc(e.src)}${mb(e.mean)}</p>${mt(e.mean)}${box('Weak',mk(e.weak))}${box('Strong',mk(e.strong),'good')}<p class="tip"><b>What changed:</b> ${e.change}</p>`;
  f=k<d.ex.length-1?`<button class="go" data-ex="${k+1}">Next example</button>`:nx('Spot the strong one')}
 if(N===3){const k=ui.k|0,q=d.q[k],a=ui['a'+k],r=a===q.ok;m=`<p class="dim">Question ${k+1} of ${d.q.length}</p><h1>${q.q}</h1><p>${esc(q.s)}${mb(q.m)}</p>${mt(q.m)}<div class="opts">${q.o.map((o,j)=>`<button data-o="${j}" class="${a===j?(r?'ok':'no'):''}">${esc(o[0])}</button>`).join('')}</div><p role="status">${a==null?'':esc(q.o[a][1])}</p>`;
  f=r?(k<d.q.length-1?'<button class="go" data-q>Next question</button>':nx('Try it yourself')):'<button class="go" disabled>Choose the best one</button>'}
 if(N===4){const p=ui.p|0,q=d.tr.pr[p],w=get(`w${G}${s.id}${p}`,'');
  m=`${chips(d.tr.pr.map(q=>q.t),p,'p')}${box('Read'+mb(q.mean),esc(q.src)+mt(q.mean))}<p><b>${esc(q.task)}</b></p><div class="frame"><span>Frame: ${esc(d.tr.frame)}</span><button data-frame>Use it</button></div><textarea aria-label="Your answer" placeholder="Write here. Use the frame if you are stuck.">${esc(w)}</textarea>`;
  f=`<button class="go" data-w ${ready(w)?'':'disabled'}>${ready(w)?'Compare with samples':wait(w)}</button>`}
 if(N===5){const p=ui.p|0,q=d.tr.pr[p],w=get(`w${G}${s.id}${p}`,'');if(!ready(w))return location.replace(`#${G}-${s.id}-4`);
  const fb=feedback(w,q,d.ck),lv=level(fb),miss=fb.filter(c=>c.tip),sm=ui.sm??-1,nxt=path()[num(s)];mark(s.id,lv===2?'ok':'fix');
  m=`<h1>${miss.length?`Fix ${miss.length===1?'this one':`these ${miss.length}`}, then rewrite.`:'All checks passed.'}</h1><ul class="fb">${miss.map(c=>`<li><b>✗ ${c.ok}</b>${esc(c.tip)} <a data-keep href="#${G}-${c.link}">${c.label}</a></li>`).join('')}${fb.length>miss.length?`<li class="ok">${fb.filter(c=>!c.tip).map(c=>`✓ ${c.ok}`).join(' · ')}</li>`:''}</ul><p class="dim">Yours is like <b>${LV[lv]}</b>. Compare:</p>${chips(['Mine',...LV],sm+1,'sm')}${sm<0?box('Mine',esc(w)):box(LV[sm],esc(q.s[sm]),sm===2?'good':'')}<button class="more" data-ai>Copy for an AI tutor</button>`;
  f=miss.length?`<a class="btn go" href="#${G}-${s.id}-4">Rewrite</a>`:nxt?`<a class="btn go" href="#${G}-${nxt.id}">Next: lesson ${num(nxt)}, ${nxt.n}</a>`:`<a class="btn go" href="#${G}">Contents</a>`}
 page(head(`${num(s)}. ${s.n}`)+`<nav class="steps">${STEP.map((t,j)=>`<a href="#${G}-${s.id}-${j+1}" class="${j+1===N?'on':''}" ${j+1===N?'aria-current="step"':''}>${t}</a>`).join('')}</nav>`,m,f)}
/* for when an AI app is allowed: the student pastes this, and the AI gives tips instead of an answer */
function copyAI(b){const s=path().find(s=>s.id===R),q=les(R).tr.pr[ui.p|0],w=get(`w${G}${R}${ui.p|0}`,'');
 const t=`I am a Grade ${G} student in BC, Canada, practising "${s.n}".\nText: ${q.src}\nTask: ${q.task}\nMy answer: ${w}\nGive me up to 3 short tips in easy English, most important first. Do not rewrite my answer for me.`;
 const done=()=>{b.textContent='Copied. Paste it into the AI app.'};
 navigator.clipboard?navigator.clipboard.writeText(t).then(done,()=>prompt('Copy this:',t)):prompt('Copy this:',t)}
function draw(){
 const [g,r,n]=location.hash.slice(1).split('-');const ng=FIX.grade?+FIX.grade:+g===12?12:+g===9?9:get('g',9);
 /* each lesson keeps its own screen state, so a fix link and Return bring the same answers back */
 if(ng!==G){UI={};ret=null;i=0}
 ui=UI[r]=UI[r]||{};
 G=ng;R=r;N=Math.min(5,Math.max(1,+n||1));set('g',G);
 const s=path().find(s=>s.id===r);
 r==='check'?check():r==='result'?result():s?(les(s.id)?lesson(s):short(s)):home()}
document.addEventListener('click',e=>{
 const b=e.target.closest('button,a');if(!b)return;const d=b.dataset;
 if('keep' in d)ret=location.hash;
 if('back' in d)ret=null;
 if('new' in d){i=0;ret=null}
 if(d.a){const t=tests();mark(t[i].id,d.a);if(++i<t.length)check();else{i=0;ret=null;location.hash=`${G}-result`}}
 if(d.ex){ui.ex=+d.ex;draw()}
 if(d.o){ui['a'+(ui.k|0)]=+d.o;draw()}
 if('q' in d){ui.k=(ui.k|0)+1;draw()}
 if(d.p){ui.p=+d.p;draw()}
 if('frame' in d){const t=$('textarea');if(!t.value.trim()){t.value=les(R).tr.frame;t.dispatchEvent(new Event('input',{bubbles:true}))}t.focus()}
 if('w' in d){delete ui.sm;location.hash=`${G}-${R}-5`}
 if(d.sm){ui.sm=d.sm-1;draw()}
 if('mean' in d){ui.mean=!ui.mean;draw()}
 if('ai' in d)copyAI(b);
 if(d.done){mark(d.done,'ok');location.hash=ret?ret.slice(1):`${G}`;ret=null}
});
document.addEventListener('input',e=>{if(e.target.matches('textarea')){set(`w${G}${R}${ui.p|0}`,e.target.value);const v=e.target.value,b=$('[data-w]');b.disabled=!ready(v);b.textContent=ready(v)?'Compare with samples':wait(v)}});
addEventListener('hashchange',()=>{if(R==='result'&&/-[a-z]+$/.test(location.hash)&&!/-(check|result)$/.test(location.hash))ret=`#${G}-result`;draw()});
draw();
