/* <html data-grade data-home data-site> locks the page to one grade inside another course; without them both grades show.
   Routes: #9 contents, #9-check, #9-result, #9-expl-3 (skill, step). Everything is saved on this phone only. */
const $=s=>document.querySelector(s),P='essay-';
const get=(k,d)=>{try{return JSON.parse(localStorage.getItem(P+k))??d}catch{return d}},set=(k,v)=>{try{localStorage.setItem(P+k,JSON.stringify(v))}catch{}};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const mk=s=>esc(s).replace(/\{([cex]):([^}]*)\}/g,'<mark class="$1">$2</mark>');
const STEP=['Idea','Compare','Spot','Write','Check'];
const FIX=document.documentElement.dataset;
let G,R,N,ret=null,i=0,pick={},ck={};
const skills=()=>SK.filter(s=>s.g.includes(G)),tests=()=>skills().filter(s=>s.test);
const st=()=>get('st'+G,{}),mark=(id,v)=>set('st'+G,{...st(),[id]:v});
const badge=s=>({fix:'<small class="fix">Fix</small>',ok:'<small class="ok">Done</small>'})[st()[s.id]]||(s.full?'<small>5 steps</small>':'<small>Key idea</small>');
const row=s=>`<a href="#${G}-${s.id}"><span>${s.n}</span>${badge(s)}</a>`;
const page=(top,main,foot='')=>{$('#app').innerHTML=`${top}<main>${main}</main>${foot&&`<footer>${foot}</footer>`}`};
const head=t=>`<header><a class="btn" href="#${G}">Contents</a><b>${t}</b>${ret&&ret!==location.hash?`<a class="btn" data-back href="${ret}">Return</a>`:''}</header>`;
const box=(t,b)=>`<div class="box"><b>${t}</b>${b}</div>`;

function home(){
 page(FIX.grade?`<header><a class="btn" href="${FIX.home}">${FIX.site}</a><b>Grade ${G} Essay</b></header>`:`<header><nav class="seg" aria-label="Grade">${[9,12].map(g=>`<a href="#${g}" class="${g===G?'on':''}" ${g===G?'aria-current="page"':''}>Grade ${g}</a>`).join('')}</nav></header>`,
 `<h1>Find it. Fix it.</h1><nav class="list">${skills().map(row).join('')}</nav>`,`<a class="btn go" data-new href="#${G}-check">Check my essay</a>`)}
function check(){
 const t=tests(),s=t[i];
 page(head(`${i+1} of ${t.length}`),`<p class="dim">Have your essay beside you.</p><h1>${s.test}</h1>${box('How to tell',s.how)}`,`<button data-a="fix" class="go">Not yet</button><button data-a="ok" class="go">Yes</button>`)}
function result(){
 const f=tests().filter(s=>st()[s.id]==='fix');
 page(head('My result'),f.length?`<h1>Start with: ${f[0].n}</h1><p class="dim">Fix one, rewrite, then check again.</p><nav class="list">${f.map(row).join('')}</nav>`:'<h1>No weak spots found.</h1><p>Wait a day, read it aloud, then check again. Or ask a classmate to answer the questions.</p>',
 f.length?`<a class="btn go" data-keep href="#${G}-${f[0].id}">Fix this first</a>`:`<a class="btn go" href="#${G}">Contents</a>`)}
function short(s){
 page(head(s.n),`<h1>${s.rule}</h1>${box('Weak',esc(s.weak))}${box('Strong',mk(s.good))}<p>${s.why}</p><p class="dim">Practice steps: soon</p>`,
 st()[s.id]==='fix'?`<button class="go" data-done="${s.id}">I fixed this in my essay</button>`:`<a class="btn go" href="#${G}-expl">Try a full lesson</a>`)}
function full(s){
 const d=EX[G],w=get('w'+G,''),nx=(t,o='')=>`<a class="btn go" href="#${G}-expl-${N+1}" ${o}>${t}</a>`;
 const src=`<div class="box">${esc(d.src)}<div class="dim">${d.from}</div></div>`;let m,f;
 if(N===1){m=`<h1>After a quote, ask "So what?" twice.</h1>${src}<p><mark class="e">${esc(d.e)}</mark></p>${d.so.map(x=>`<div><b>So what?</b><br><mark class="x">${esc(x)}</mark></div>`).join('')}`;f=nx('Compare')}
 if(N===2){m=`<div class="key"><mark class="c">Claim</mark><mark class="e">Evidence</mark><mark class="x">Explanation</mark></div>${box('Weak',`<mark class="c">${esc(d.c)}</mark> <mark class="e">${esc(d.e)}</mark> ${esc(d.weak)}`)}${box('Strong',`<mark class="c">${esc(d.c)}</mark> <mark class="e">${esc(d.e)}</mark> <mark class="x">${esc(d.good)}</mark>`)}<p>The weak one stops at the quote. No green, no proof.</p>`;f=nx('Spot it')}
 if(N===3){const k=pick.k||0,q=d.q[k],a=pick[k],r=a===q.ok;m=`<h1>${q.q}</h1><p>${esc(q.s)}</p><div class="opts">${q.o.map((o,j)=>`<button data-o="${j}" class="${a===j?(r?'ok':'no'):''}">${esc(o[0])}</button>`).join('')}</div><p role="status">${a==null?'':esc(q.o[a][1])}</p>`;
  f=r?(k<d.q.length-1?'<button class="go" data-q>Next question</button>':nx('Write my own')):'<button class="go" disabled>Choose the best one</button>'}
 if(N===4){m=`<h1>Explain this quote.</h1>${box('Quote',esc(d.w.src))}<p><mark class="c">${esc(d.w.c)}</mark></p><textarea aria-label="Your explanation" placeholder="2 or 3 sentences. Ask So what? twice.">${esc(w)}</textarea>`;f=`<button class="go" data-w ${words(w)<10?'disabled':''}>${words(w)<10?'Write 10 words first':'Compare with samples'}</button>`}
 if(N===5){if(words(w)<10)return location.replace(`#${G}-expl-4`);
  if(!pick.see){m=`${box('Mine',esc(w))}${['Starting','Getting there','Strong'].map((n,j)=>box(n,esc(d.s[j]))).join('')}<p>Which one is yours closest to?</p>`;f='<button class="go" data-see>Check mine</button>'}
  else{const all=CK.every((_,j)=>ck[j]!=null),miss=CK.filter((_,j)=>ck[j]===0);
   m=`<h1>${!all?'Check your sentences.':miss.length?'Fix these, then rewrite.':'You can explain evidence.'}</h1>${CK.map((c,j)=>`<div class="yn"><span>${c[0]}</span><button data-c="${j}" data-v="0" class="${ck[j]===0?'on':''}" aria-pressed="${ck[j]===0}">Not yet</button><button data-c="${j}" data-v="1" class="${ck[j]===1?'on':''}" aria-pressed="${ck[j]===1}">Yes</button></div>`).join('')}${all&&miss.length?`<nav class="list">${miss.map(c=>`<a data-keep href="#${G}-${c[1]}"><span>${c[2]}</span><small class="fix">Go</small></a>`).join('')}</nav>`:''}`;
   f=!all?'<button class="go" disabled>Answer all four</button>':miss.length?`<a class="btn go" href="#${G}-expl-4">Rewrite</a>`:`<a class="btn go" data-new href="#${G}-check">Check my essay again</a>`;}}
 page(head(s.n)+`<nav class="steps">${STEP.map((t,j)=>`<a href="#${G}-expl-${j+1}" class="${j+1===N?'on':''}" ${j+1===N?'aria-current="step"':''}>${t}</a>`).join('')}</nav>`,m,f)}
const words=t=>t.trim().split(/\s+/).filter(Boolean).length;
function draw(){
 const [g,r,n]=location.hash.slice(1).split('-');const ng=FIX.grade?+FIX.grade:+g===12?12:+g===9?9:get('g',9);
 if(ng!==G){pick={};ck={};ret=null;i=0}
 G=ng;R=r;N=Math.min(5,Math.max(1,+n||1));set('g',G);
 const s=skills().find(s=>s.id===r);
 r==='check'?check():r==='result'?result():s?(s.full?full(s):short(s)):home()}
document.addEventListener('click',e=>{
 const b=e.target.closest('button,a');if(!b)return;const d=b.dataset;
 if('keep' in d)ret=location.hash;
 if('back' in d)ret=null;
 if('new' in d){i=0;ret=null}
 if(d.a){const t=tests();mark(t[i].id,d.a);if(++i<t.length)check();else{i=0;ret=null;location.hash=`${G}-result`}}
 if(d.o){pick[pick.k||0]=+d.o;draw()}
 if('q' in d){pick.k=1;draw()}
 if('w' in d){pick.see=0;ck={};location.hash=`${G}-expl-5`}
 if('see' in d){pick.see=1;draw()}
 if(d.c){ck[d.c]=+d.v;if(CK.every((_,j)=>ck[j]!=null))mark('expl',CK.every((_,j)=>ck[j])?'ok':'fix');draw()}
 if(d.done){mark(d.done,'ok');location.hash=ret?ret.slice(1):`${G}`;ret=null}
});
document.addEventListener('input',e=>{if(e.target.matches('textarea')){set('w'+G,e.target.value);const n=words(e.target.value),b=$('[data-w]');b.disabled=n<10;b.textContent=n<10?'Write 10 words first':'Compare with samples'}});
addEventListener('hashchange',()=>{if(R==='result'&&/-(expl|claim|para|evid|counter|source|order|ends|sent)$/.test(location.hash))ret=`#${G}-result`;draw()});
draw();
