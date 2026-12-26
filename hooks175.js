// Day 175, test: sticker only
(window.HK=window.HK||{})[175]=k=>{const{K,sk,at,gas,lens}=k;
const mot=(x,y,q,r)=>at(x,y,q,`<path d="M-30-22H30V22H-30z" fill="#fff" ${sk}/><path d="M-20-8q5-8 9 0t9 0 9 0 9 0M-20 8q5-8 9 0t9 0 9 0" fill="none" stroke="#2D5FB5" stroke-width="3.500" stroke-linecap="round"/>`,0,r);
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#8A63C9" stroke="#fff" stroke-width="8"/><g class="ch">${mot(30,40,.8,-14)}${mot(28,112,.7,10)}${at(76,86,.9,gas({e:"smug",b:"up"}))}${mot(132,118,.8,12)}</g>`,words:{}}};
