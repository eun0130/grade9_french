// Day 65, final test of Grade 9: sticker only
(window.HK=window.HK||{})[65]=k=>{const{K,sk,at,gas,badge}=k;
const FED=`<path d="M-27-14Q-32-54-10-50 0-44 10-50 32-54 27-14z" fill="#8A5A2B" ${sk}/><path d="M-52-10Q0-30 52-10 40 0 0-5-40 0-52-10z" fill="#8A5A2B" ${sk}/><path d="M-27-21q27-8 54 0" stroke="#B23F28" stroke-width="7" fill="none"/>`;
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#8A63C9" stroke="#fff" stroke-width="8"/><g class="ch">${at(56,122,.86,gas({head:1,e:"smug",front:at(28,-80,.78,FED,0,-6)}))}${badge(112,112,.62,10)}</g>`,words:{}}};
