// ---- the ear: a real speech recogniser (Vosk, French) that runs on this device. No sound leaves the phone.
// It listens while the child speaks, so the answer is ready the moment the last word is heard.
const VC=(()=>{let md=null,last=null;const X={ready:0};
const wait=(p,ms,why)=>Promise.race([p,new Promise((_,no)=>setTimeout(()=>no(Object.assign(new Error(why),{name:why})),ms))]);
X.load=()=>md||(md=wait(new Promise((ok,no)=>{const s=document.createElement("script");s.src="ear/vosk.js";s.onload=()=>Vosk.createModel(new URL("ear/ear-fr-1.tar.gz",location.href.split("#")[0]).href).then(m=>{X.ready=1;ok(m)},no);s.onerror=()=>no(Object.assign(new Error(),{name:"no download"}));document.head.append(s)}),120000,"slow download").catch(e=>{md=null;throw e}));
// text -> [[shown word, [recogniser words]]]. window.EARW (comicN.d.js) has only the words this rule gets wrong
const wk1=w=>w.toLowerCase().replace(/’/g,"'").replace(/[^\p{L}\d'-]/gu,"").replace(/^-+|-+$/g,""),parts=t=>t.split(/\s+/).filter(w=>/[\p{L}\d]/u.test(w)).map(w=>{const k=wk1(w),x=(window.EARW||{})[k];return[w.replace(/[^\p{L}\d’-]/gu,""),x||[k.replace(/^(?:l|d|m|t|s|n|qu)'(?!est$|il|elle|on$|accord)/,"")].filter(Boolean)]});
const pass=(m,list,rate,seen)=>{const r=new m.KaldiRecognizer(rate,JSON.stringify(list));let sent=0,got=0,W=[],fin=null;const ev=(p)=>{got++;if(fin&&got>=fin.n)fin.ok(W);else seen&&seen([...W,...p])},cut=s=>(s||"").split(" ").filter(Boolean);
 r.on("result",e=>{W.push(...cut(e.result.text));ev([])});r.on("partialresult",e=>ev(cut(e.result.partial)));
 return{feed:x=>{sent++;r.acceptWaveformFloat(x.slice(),rate)},end:()=>new Promise(ok=>{fin={n:sent+1,ok};r.retrieveFinalResult();setTimeout(()=>ok(W),6000)}).then(w=>{r.remove();return w}),drop:()=>r.remove()}};
// a cleaned copy of the recording: high-pass at 140 Hz (fans, traffic), then the loudest tenth at the same level
const clean=(B,rate)=>{const k=Math.exp(-2*Math.PI*140/rate);let y1=0,x1=0,y2=0,x2=0;const O=B.map(b=>b.map(x=>{const a=k*(y1+x-x1);x1=x;y1=a;const c=k*(y2+a-x2);x2=a;y2=c;return c})),L=O.map(b=>Math.sqrt(b.reduce((s,v)=>s+v*v,0)/b.length)).sort((a,b)=>a-b),g=Math.min(12,.12/((L[Math.floor(L.length*.9)]||0)+1e-6));return O.map(b=>b.map(x=>Math.max(-1,Math.min(1,x*g))))};
const TINY=new Set("le la les un une de du des à a et".split(" "));
// which words of the line were heard, in order (longest common run)
const hits=(a,b)=>{const n=a.length,m=b.length,D=Array.from({length:n+1},()=>Array(m+1).fill(0));for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)D[i][j]=a[i]===b[j]?D[i+1][j+1]+1:Math.max(D[i+1][j],D[i][j+1]);const ok=Array(n).fill(false);let i=0,j=0;while(i<n&&j<m){if(a[i]===b[j]){ok[i]=true;i++;j++}else if(D[i+1][j]>=D[i][j+1])i++;else j++}return ok};
// has the speaker finished? fed with the level (dB) every 40 ms; more = the start of the line was heard but not its end: a learner who stops to think gets time; none = the ear has made out no word yet: a breath or a rustle before the first word is not the end; model = length of the line in ms. A safety net: hearing every word ends it sooner
const ender=(model=700,one=true)=>{let P=-99,said=0,quiet=0,t=0;return(db,more,none)=>{t+=40;if(t<=160)return 0;if(db>P){if(db>P+8)said=0;P=db}else P-=.02;if(P<-46)return t>6000?2:0;if(db>P-13){said+=40;quiet=0}else quiet+=40;if(said<(one?80:160))return t>8000?2:0;const full=said>=Math.max(160,(model-180)*.6);return quiet>=(none?2000:one?full?520:900:more?2000:full?900:1500)?1:0}};
X.ender=ender;X.ms=t=>Math.max(500,t.replace(/[^\p{L}]/gu,"").length*70);
// others: words this one could be mixed up with
X.listen=(t,st,ac,others,alive)=>{const P0=parts(t),P=P0.filter(p=>p[1].length),dumb=!P.length||(P0.length-P.length)*3>=P0.length,T=P.flatMap(p=>p[1]),one=T.length===1,rate=ac.sampleRate,buf=[],lv=[],S={t};let ps=null,off=0,full=0,end=0,left=0,more=0,any=0,tell;S.on=new Promise(ok=>{tell=ok;setTimeout(ok,900)});
 const en=ender(X.ms(t),one),list=one?[T[0],...others.filter(w=>w!==T[0]),"[unk]"]:[T.join(" "),"[unk]"];
 const done=()=>{if(!end){end=1;S.done&&S.done()}},seen=w=>{const h=hits(T,w),n=h.filter(Boolean).length;full=!dumb&&n===T.length;any=any||w.length>0;more=!one&&!dumb&&!full&&n>=Math.min(2,T.length/2)&&!h[T.length-1]};
 const go=X.load().then(m=>{if(off===2)return;ps=pass(m,list,rate,seen);buf.forEach(x=>ps.feed(x))});go.catch(()=>{});
 const src=ac.createMediaStreamSource(st),pr=S.keep=ac.createScriptProcessor(2048,1,1),ms=2048/rate*1000;let acc=0,since=0,top=-99,low=0;
 pr.onaudioprocess=e=>{if(off)return;if(!alive()){S.halt();off=2;ps&&ps.drop();return}tell();const x=e.inputBuffer.getChannelData(0).slice();buf.push(x);ps&&ps.feed(x);let q=0;for(const v of x)q+=v*v;const db=10*Math.log10(q/x.length+1e-10);lv.push(db);
  // every word heard: end as soon as the voice drops, so the last sound is not cut from "My voice"
  since=full?since+ms:0;top=Math.max(top,db);low=db<top-14?low+1:0;if(since>=170&&(low>=3||since>=900))return done();for(acc+=ms;acc>=40;acc-=40)if(en(db,more,!any&&ps))return done()};src.connect(pr);pr.connect(ac.destination);
 S.halt=()=>{if(off)return;off=1;src.disconnect();pr.disconnect();pr.onaudioprocess=null};
 // -> {v:0 right,1 close,2 not yet,3 nothing heard,4 too noisy, words:[[word,heard]], like}
 S.result=async()=>{S.halt();if(dumb)return{v:6};const m=await X.load();await go;const tail=new Float32Array(Math.round(rate*.3));ps.feed(tail);const W=await ps.end(),so=[...lv].sort((a,b)=>a-b),top=so[Math.max(Math.floor(so.length*.95),so.length-3)]??-99,low=so[Math.floor(so.length*.15)]??-99,ok=hits(T,W);let i=0;const words=P.map(p=>[p[0],p[1].map(()=>ok[i++]).every(Boolean)]);let n=ok.filter(Boolean).length;
  if(n===T.length)return{v:0,words};if(top<-55||!lv.length)return{v:3,words};
  // most of the line was heard: listen once more to a cleaned copy (rumble cut, even level); what either pass heard counts
  if(!one&&n>=T.length/2){const q=pass(m,list,rate);clean([...buf,tail],rate).forEach(x=>q.feed(x));const o2=hits(T,await q.end());ok.forEach((x,k)=>{ok[k]=x||o2[k]});i=0;words.forEach((w,k)=>{w[1]=P[k][1].map(()=>ok[i++]).every(Boolean)});n=ok.filter(Boolean).length;
   // one tiny word that slips by (le, de, un ...) does not spoil a long line: right, and the card shows which one
   const miss=T.filter((_,k)=>!ok[k]);if(!miss.length)return{v:0,words};if(miss.length===1&&T.length>=4&&TINY.has(miss[0]))return{v:0,words,tiny:words.find(w=>!w[1])[0]}}
  // one word and the ear made nothing of it: listen once more to the cleaned copy, with the same words to choose from
  if(one&&!W.some(w=>w!=="[unk]")){const q=pass(m,list,rate);clean([...buf,tail],rate).forEach(x=>q.feed(x));W.push(...(await q.end()).filter(w=>w!=="[unk]"));if(W.includes(T[0])&&!W.some(w=>w!=="[unk]"&&w!==T[0])){words[0][1]=true;return{v:0,words}}}
  const like=one&&W.find(w=>w!=="[unk]")||"";if(like)return{v:2,words,like};
  if(one){const q=pass(m,[T[0],"[unk]"],rate);buf.forEach(x=>q.feed(x));q.feed(tail);if((await q.end()).includes(T[0]))return{v:1,words}}
  else if(n>=T.length/2)return{v:1,words};
  return{v:!W.length?top-low<9?4:3:top-low<9&&!n?4:2,words}};
 return last=S};
X.last=()=>last;return X})();
