/* Reads the student's answer and says what is missing. Rules only: no AI, no network, works offline.
   Each check returns null when the answer passes, or a tip that names the fix. */
const STOP=new Set(`this that with from they them their there then than have were what when which while into also only just very will would could should about because these those your some more most such been being does done each other over under like make made says said shows show means mean suggests word words quote claim maya macbeth lady frost speaker poem story`.split(' '));
const toks=t=>t.toLowerCase().match(/[a-z']+/g)||[];
const keys=t=>toks(t).filter(w=>w.length>3&&!STOP.has(w));
const stems=t=>new Set(keys(t).map(w=>w.slice(0,4)));
const sents=t=>t.split(/[.!?]+(?=\s|$|")/).map(s=>s.replace(/^["\s]+|["\s]+$/g,'')).filter(s=>/[a-z]/i.test(s));
const quoteOf=p=>(p.src.match(/"[^"]+"/g)||[p.src]).join(' ');
const claimOf=p=>(p.task.match(/Claim:\s*([^.]*)/)||[,''])[1];
const pick=t=>keys(t).sort((a,b)=>b.length-a.length)[0]||'';
const CK={
 side:{ok:'Takes a side',f:t=>/\b(this essay|(is|are) about|will (talk|discuss|explain|write)|discuss(es)?)\b/i.test(t)?'"Is about" only names the topic. Say what you think about it.':/good and bad|advantages and disadvantages|pros and cons|some (people|students)\b.*\b(others|some)\b/i.test(t)?'You give both sides the same weight. Pick one.':null},
 why:{ok:'Gives a reason',f:t=>/\b(because|since|so that)\b/i.test(t)?null:'Add a reason: "..., because ___."'},
 one:{ok:'One sentence',f:t=>{const n=sents(t).length;return n<=1?null:`You wrote ${n} sentences. Put the claim in one.`}},
 other:{ok:'Faces the other side',f:t=>/\b(although|though|while|even if|despite|whereas)\b/i.test(t)?null:'Start with "Although ___," to admit the other side.'},
 more:{ok:'Says more than the quote',f:(t,p)=>{const q=stems(quoteOf(p));return [...stems(t)].filter(s=>!q.has(s)).length<5?'Most of your words repeat the quote. Say what it shows, in new words.':null}},
 word:{ok:'Uses a word from the quote',f:(t,p)=>{const q=stems(quoteOf(p));return [...stems(t)].some(s=>q.has(s))?null:`Use a word from the quote, like "${pick(quoteOf(p))}", and explain it.`}},
 claim:{ok:'Links back to the claim',f:(t,p)=>{const c=stems(claimOf(p));return [...stems(t)].some(s=>c.has(s))?null:`Link back to the claim. Use a word like "${pick(claimOf(p))}".`}},
 two:{ok:'Asks "So what?" twice',f:t=>sents(t).length>=2?null:'Ask "So what?" again: add a second sentence.'},
 clean:{ok:'Capital and full stop',f:t=>{t=t.trim();return /^[a-z]/.test(t)?'Start with a capital letter.':/\bi\b/.test(t)?'Write "I" as a capital.':/[.!?]"?$/.test(t)?null:'End with a full stop.'}}
};
/* ck: [[check id, link, link label]] from the lesson; p: the prompt {src, task}. */
const feedback=(t,p,ck)=>ck.map(([id,link,label])=>({id,ok:CK[id].ok,tip:CK[id].f(t,p),link,label}));
/* Strong = every check passes; Getting there = one miss; Starting = two or more. */
const level=f=>{const n=f.filter(c=>c.tip).length;return n?n===1?1:0:2};
