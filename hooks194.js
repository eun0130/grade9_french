// Day 194, final test part 1: sticker only
(window.HK=window.HK||{})[194]=k=>{const{sk,at,gas,sfx,G}=k;
// ---- week 39: things that come back (same text in every day of the week)
const ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`;
// the parcel with its twenty stamps, 200 x 130; o.s = 0 no string
const coli=(x,y,k=1,o={},r=0)=>at(x,y,k,sh("M-100-64H100V66H-100z","#C98F5A")+ln("M-92-56H92","#E3B07C",5)+(o.s===0?"":ln("M-20-62V64M-98 22H98","#fff",7)+ln("M-20 22q-24-22-26-2t26 2q24-22 26-2t-26 2","#fff",6))+Array.from({length:20},(_,i)=>`<path d="M${8+i%5*18}-${54-Math.floor(i/5)*17}h13v13h-13z" fill="${["#D9432B","#4A90D9","#FFC52E","#3EA35F","#8A63C9"][(i*3+Math.floor(i/5))%5]}" stroke="#fff" stroke-width="3"/>`).join("")+`<path d="M-86-44h50M-86-30h38" stroke="#5E7FA8" stroke-width="5" stroke-linecap="round" opacity=".7"/><path d="M-70-40q8 14 2 20M-48-42q10 12 4 24" stroke="#5E7FA8" stroke-width="4" fill="none" opacity=".6"/>`,0,r);
const g=(s,fr,en)=>[G("",s),fr,en];
// ---- this episode
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#D9694F" stroke="#fff" stroke-width="8"/><g class="ch">${coli(82,106,.6)}${at(74,48,.5,gas({e:"wow",b:"up"}))}${sfx(130,48,32,"?","#FFC52E",8)}</g>`,words:{}}};
