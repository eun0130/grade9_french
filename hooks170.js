// Day 170, test: sticker only
(window.HK=window.HK||{})[170]=k=>{const{K,sk,limb,at,kid,gas}=k;
const bg=c=>`<rect width="360" height="225" fill="${c}"/>`;
const ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
// the same things as in comic170
const PERR=`<path d="M-38 22Q-52-34-14-42 0-54 16-42 52-34 38 22 30 8 24-10 0-20-24-10-30 8-38 22z" fill="#fff" ${sk}/><path d="M-22-28q9 8 18-2M4-32q9 10 20 4" fill="none" stroke="#C9CFD8" stroke-width="4" stroke-linecap="round"/>${[-1,1].map(s=>[6,24].map(y=>`<ellipse cx="${s*42}" cy="${y}" rx="15" ry="10" fill="#fff" ${sk}/><path d="M${s*42-6} ${y}q6-6 11 0" fill="none" stroke="#C9CFD8" stroke-width="3.500" stroke-linecap="round"/>`).join("")).join("")}<path d="M42 36L30 48 34 58 44 48 54 58 58 48z" fill="${K}" ${sk}/>`;
const perG=at(26,-86,.76,PERR,1);
const plaq=(x,y,k=1,t="rue du Lac",r=0,o={})=>at(x,y,k,`${o.m?`<path d="M-44 16V30q4 6 8 0V16M14 16V36q4 6 8 0V16M40 16V26q4 6 8 0V16" fill="#2D5FB5" ${sk}/>`:""}<rect x="-66" y="-20" width="132" height="40" rx="6" fill="#2D5FB5" ${sk}/><rect x="-60" y="-14" width="120" height="28" rx="3" fill="none" stroke="#fff" stroke-width="2.500"/><text y="7" text-anchor="middle" font-family="Bangers,Impact,sans-serif" font-size="${t.length>13?16:19}" letter-spacing="1" fill="#fff">${t}</text>`,0,r);
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#3EA35F" stroke="#fff" stroke-width="8"/><g class="ch">${at(56,112,.86,gas({e:"smug",b:"up",front:perG}))}${plaq(112,124,.62,"rue du Lac",-8)}</g>`,words:{}}};
