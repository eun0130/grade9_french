// Day 195, final test part 2: sticker only
(window.HK=window.HK||{})[195]=k=>{const{K,sk,at,gas,G}=k;
// ---- week 39: things that come back (same text in every day of the week)
const ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`;
const ci=(x,y,r,c="#fff")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${sk}/>`;
const coeu=(x,y,k=1,c="#D9432B")=>at(x,y,k,sh("M0 17Q-23 1-23-11-19-25 0-13 19-25 23-11 23 1 0 17z",c));
// the red phone of the agency: comb = handset, tele = phone (o.off = handset taken)
const comb=(x,y,k=1,r=0)=>at(x,y,k,sh("M-46-8Q0-36 46-8L50 12H26L22-2Q0-12-22-2L-26 12H-50z","#D9432B")+ln("M-24-14Q0-24 20-16","#FF9C85",4),0,r);
const tele=(x,y,k=1,o={},r=0)=>at(x,y,k,sh("M-16-12H-8V2H-16zM8-12H16V2H8z","#3B4658")+sh("M-44 42V22Q-34-6-18-6H18Q34-6 44 22V42z","#D9432B")+ci(0,18,17)+Array.from({length:8},(_,i)=>`<circle cx="${(Math.cos(i*.785)*11).toFixed(1)}" cy="${(18+Math.sin(i*.785)*11).toFixed(1)}" r="2.200" fill="${K}"/>`).join("")+(o.off?"":comb(0,-20,.94)),0,r);
const g=(s,fr,en)=>[G("",s),fr,en];
// ---- this episode
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#FFC52E" stroke="#fff" stroke-width="8"/><g class="ch">${tele(106,108,.66,{},8)}${at(58,100,.64,gas({e:"shut",b:"up",open:1,front:`<path d="M12-84L30-128 52-86Q32-96 12-84z" fill="#8A63C9" ${sk}/><circle cx="30" cy="-130" r="8" fill="#fff" ${sk}/>`}))}${coeu(128,38,.6)}</g>`,words:{}}};
