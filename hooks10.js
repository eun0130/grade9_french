// Day 10, weekly test: sticker only
(window.HK=window.HK||{})[10]=k=>{const{K,sk,at,gas,shades}=k;
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#FFC52E" stroke="#fff" stroke-width="8"/><g class="ch">${at(54,118,.8,gas({head:1,front:at(33,-70,.68,shades.replaceAll(`stroke="${K}"`,`stroke="#fff"`))+`<path d="M10-88L26-128 50-90Q30-80 10-88z" fill="#8A63C9" ${sk}/><circle cx="26" cy="-128" r="7" fill="#fff" ${sk}/>`}))}</g>`,words:{}}};
