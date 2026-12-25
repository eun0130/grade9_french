// Day 75, weekly test: sticker only
(window.HK=window.HK||{})[75]=k=>{const{K,sk,at,skey,padlock}=k;
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#FFC52E" stroke="#fff" stroke-width="8"/><g class="ch">${skey(120,56,.8,24,"#fff")}${at(66,88,1.36,padlock(0,0,1).replace(/<circle cy="8"[^>]*>|<path d="M0 8v14"[^>]*>/g,"")+`<circle cx="-11" cy="6" r="7.500" fill="#fff" ${sk}/><circle cx="11" cy="6" r="7.500" fill="#fff" ${sk}/><circle cx="-8" cy="5" r="3" fill="${K}"/><circle cx="14" cy="5" r="3" fill="${K}"/><path d="M-7 21q7 7 14 0" fill="none" ${sk}/>`)}</g>`,words:{}}};
