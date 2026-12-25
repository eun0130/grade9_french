// Day 60, weekly test: sticker only
(window.HK=window.HK||{})[60]=k=>{const{K,sk,at,gas,mask,candle}=k;
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#8CD3F5" stroke="#fff" stroke-width="8"/><g class="ch">${at(48,130,.92,gas({head:1,front:at(33,-66,.76,mask("#D9432B"))+candle(30,-112,.8,"#8A63C9")+`<path d="M4-80Q6-100 30-102 56-100 58-80 52-68 46-80 38-70 30-82 22-68 16-80 8-70 4-80z" fill="#FFE0EA" ${sk}/>`}))}</g>`,words:{}}};
