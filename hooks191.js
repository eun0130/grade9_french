// Day 191: memory pictures and sticker
(window.HK=window.HK||{})[191]=k=>{const{soup,tree,K,sk,limb,at,kid,gas,rays,sfx,G,box,gr}=k;
// ---- week 39: things that come back (same text in every day of the week)
const ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`;
const ci=(x,y,r,c="#fff")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${sk}/>`;
const el=(x,y,a,b,c="#fff")=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${sk}/>`;
const rod=(d,c,w=8)=>ln(d,K,w+8)+ln(d,c,w);
const goutte=(x,y,q=1)=>at(x,y,q,sh("M0-12q11 13 0 20-11-7 0-20z","#4FB3E8"));
const yx=(x,y,q=1,e="norm",d=0)=>at(x,y,q,e==="shut"?ln("M-19 0q8 8 16 0M3 0q8 8 16 0",K,4):e==="joy"?ln("M-19 4q8-13 16 0M3 4q8-13 16 0",K,4):[-12,12].map(X=>`<circle cx="${X}" r="${e==="wow"?12:10}" fill="#fff" ${sk}/><circle cx="${X+d}" cy="1" r="4.500" fill="${K}"/>`).join(""));
// people on the floor line f; H = without legs, x, y = middle of the head; O = Gaston on the floor line f
const P=(w,x,f,q,o={},m=0)=>at(x,f-112*q,q,kid(w,o),m);
const H=(w,x,y,q,o={},r=0)=>at(x,y,q,kid(w,{half:1,...o}),0,r);
// the red phone of the agency: comb = handset, tele = phone (o.off = handset taken)
const comb=(x,y,k=1,r=0)=>at(x,y,k,sh("M-46-8Q0-36 46-8L50 12H26L22-2Q0-12-22-2L-26 12H-50z","#D9432B")+ln("M-24-14Q0-24 20-16","#FF9C85",4),0,r);
const tele=(x,y,k=1,o={},r=0)=>at(x,y,k,sh("M-16-12H-8V2H-16zM8-12H16V2H8z","#3B4658")+sh("M-44 42V22Q-34-6-18-6H18Q34-6 44 22V42z","#D9432B")+ci(0,18,17)+Array.from({length:8},(_,i)=>`<circle cx="${(Math.cos(i*.785)*11).toFixed(1)}" cy="${(18+Math.sin(i*.785)*11).toFixed(1)}" r="2.200" fill="${K}"/>`).join("")+(o.off?"":comb(0,-20,.94)),0,r);
// a cedar canoe, 220 wide; o.f = face; paddle
const cano=(x,y,k=1,o={},r=0)=>at(x,y,k,sh("M-108-36Q-88-8 0-8T108-36Q116 32 62 34H-62Q-116 32-108-36z","#C2703A")+ln("M-100-20Q-80 4 0 4T100-20","#F2C08A",5)+[-60,-20,20,60].map(a=>ln(`M${a} 8V26`,"#9A5226",4)).join("")+(o.f||""),0,r);
const paga=(x,y,k=1,r=0)=>at(x,y,k,rod("M0-70V30","#E3B07C",6)+sh("M-12 24H12Q18 60 0 76-18 60-12 24z","#E3B07C")+sh("M-12-78H12V-68H-12z","#E3B07C"),0,r);
// drum of the school band, 100 wide, and a drum stick
const tamb=(x,y,k=1,o={},r=0)=>at(x,y,k,sh("M-50-18V24Q-46 40 0 40T50 24V-18z",o.c||"#D9432B")+ln("M-46-2L-30 32-14 6 0 36 14 6 30 32 46-2","#FFC52E",4)+el(0,-18,50,16,"#FFF6DC")+(o.f||""),0,r);
const bagt=(x,y,k=1,r=0)=>at(x,y,k,rod("M0 0V-52","#E3B07C",4)+ci(0,-56,7,"#E3B07C"),0,r);
const g=(s,fr,en)=>[G("",s),fr,en];
const cheval=(x,y,q=1,f=0)=>at(x,y,q,limb("M-44 26V72","#B07A4A",15)+limb("M22 26V72","#B07A4A",15)+`<path d="M-62-6Q-92 8-82 46-70 40-66 14z" fill="#5A3A22" ${sk}/><path d="M-64 8Q-62-22-20-20H16L30-62 62-60 52-14Q48 38 10 40H-34Q-64 38-64 8z" fill="#B07A4A" ${sk}/><path d="M36-88L42-108 54-90M24-20Q12-60 38-92L48-84Q30-54 36-20z" fill="#5A3A22" ${sk}/><path d="M36-90Q64-98 74-76L104-54Q112-36 92-34L58-44Q34-52 36-90z" fill="#B07A4A" ${sk}/><path d="M82-66L104-54Q112-36 92-34L78-39z" fill="#F3D9B8" ${sk}/><circle cx="58" cy="-74" r="9" fill="#fff" ${sk}/><circle cx="61" cy="-73" r="4" fill="${K}"/><circle cx="98" cy="-50" r="2.500" fill="${K}"/><path d="M84-40q8-2 14-1" ${sk} fill="none"/>`,f);
const eau=(y,c="#4FB3E8",h=300)=>`<path d="M-4 ${y}q23-12 46 0t46 0 46 0 46 0 46 0 46 0 46 0 46 0V${h+4}H-4z" fill="${c}" ${sk}/>`+ln(`M30 ${y+26}h40M150 ${y+34}h52M270 ${y+24}h40M90 ${y+52}h34M230 ${y+56}h40`,"#CDEBF7",4);
// ---- this episode
const bg=c=>`<rect width="360" height="225" fill="${c}"/>`,
 foin=(x,y,q=1)=>at(x,y,q,sh("M-30 20Q-40-10-20-24 0-34 20-24 40-10 30 20z","#FFD95A")+ln("M-20 14L-26-16M-6 16L-8-24M8 16L10-24M20 14L28-14","#D9A02B",4)),
 // a tan boar with a drum
 sang=(x,y,q=1)=>at(x,y,q,sh("M-30-20L-44-52-10-36zM30-20L44-52 10-36z","#C9955E")+el(0,46,46,40,"#D9AE7A")+sh("M-34-36L-22-54-14-40-4-60 4-42 16-58 22-42 36-50 34-34z","#8A5A2B")+el(0,-10,42,36,"#D9AE7A")+el(0,8,20,14,"#E9A9A0")+`<circle cx="-7" cy="8" r="3.500" fill="${K}"/><circle cx="7" cy="8" r="3.500" fill="${K}"/>`+sh("M-24 16Q-30 2-24-4L-16 14zM24 16Q30 2 24-4L16 14z")+yx(0,-18,.8,"joy")+limb("M-40 34Q-66 30-58 4","#D9AE7A",11)+limb("M40 34Q66 30 58 4","#D9AE7A",11)),
 parl=(x,y,s,f=0)=>at(x,y,1,sh(f?"M-44-26H44V22H28L32 40 10 22H-44z":"M-44-26H44V22H-10L-32 40-28 22H-44z")+s),
 vis2=at(-20,-2,.5,ln("M-16 16L8-8",K,14)+ln("M-16 16L8-8","#8B95A5",7)+`<path d="M4-20a14 14 0 1 0 18 18l-10-2-4-6z" fill="#8B95A5" ${sk}/>`),
 roue2=at(20,-2,.5,ci(0,0,22,"#FFC52E")+ci(0,0,8)+ln("M0-22V-30M0 22V30M-22 0H-30M22 0H30",K,8));
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#33406A" stroke="#fff" stroke-width="8"/><g class="ch">${ci(122,34,11,"#FFE39A")}${[[34,44],[52,26],[98,24]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="3" fill="#fff"/>`).join("")}${at(66,86,.74,gas({e:"wow",b:"up",open:1}),0,-6)}${tele(118,108,.56,{},10)}${ln("M94 84l-6-8M146 84l8-8M152 104h9","#FFC52E",5)}</g>`,words:{
"aîné":{a:"un",g:"m",ipa:"e.ne",say:"ay-nay",en:"Elder, oldest child",key:"Hay? Neigh!",hook:"The oldest brother feeds the horse. He asks: Hay? The horse answers: Neigh! Ay-nay, aîné.",
 art:()=>box(bg("#FFE39A"),gr(174,"#7DBE4E")+cheval(236,108,.98,1)+H("malik",76,92,.96,{e:"joy",d:6,m:"open",a:[-30,60,54,30]})+foin(142,124,.9)+sfx(238,184,30,"HIII !","#fff",-4)+H("noah",24,146,.5,{e:"joy",m:"open"})),
 pic:()=>box(bg("#CDEBF7"),gr(176,"#7DBE4E")+P("malik",96,186,1.1,{e:"joy",a:[-34,62,40,20]})+P("lea",176,186,.8,{e:"norm"})+P("zoe",244,186,.6,{e:"norm"})+ln("M40 176V36M28 50L40 34 52 50","#D9432B",9))},
jargon:{a:"un",g:"m",ipa:"ʒaʁ.ɡɔ̃",say:"zhar-gohn",en:"jargon, trade language",key:"Jar gone!",hook:"The mechanic keeps all her strange words in a jar. This morning, the shelf is empty: Jar gone! Zhar-gohn, jargon.",
 art:()=>box(rays(210,90,"#FF9C85","#FFB7A5",225),sh("M160 118H316V132H160z","#8A5A2B")+[[186,"#7DBE4E"],[290,"#4A90D9"]].map(([x,c])=>at(x,92,.8,sh("M-20-24H20V32H-20z","#DFF1FA")+sh("M-24-36H24V-24H-24z",c)+ln("M-10-8h8M4-8h6M-10 6h20M-6 18h12","#8A63C9",4))).join("")+`<ellipse cx="238" cy="92" rx="22" ry="28" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="8 8"/>`+at(84,112,1,kid("garag",{half:1,e:"wow",d:6,m:"open",b:"up",a:[-26,-14,60,10]}))),
 pic:()=>box(bg("#D9F0DC"),H("garag",52,128,.84,{e:"norm",d:4,m:"open"})+H("cousin",268,128,.84,{e:"wow",d:-4,m:"flat",b:"worry"})+at(118,58,1.1,parl(0,0,vis2+roue2))+sfx(232,64,54,"?","#D9432B",8))},
nation:{a:"une",g:"f",ipa:"na.sjɔ̃",say:"nah-syohn",en:"nation",key:"Nah! See? Own!",hook:"Somebody offers the people the wrong flag. They smile and show another one: Nah! See? Our own! Nah-syohn, nation.",
 art:()=>box(bg("#FFE39A"),gr(178,"#C98A74")+H("trav",56,112,.84,{e:"wow",d:6,m:"o",a:[-30,60,46,16]})+at(96,96,.8,rod("M0 50V-40","#C98A54",4)+sh("M2-40H62V4H2z","#D9432B")+ci(32,-18,10))+H("artist",186,118,.8,{e:"joy",m:"open",a:[-20,-10,40,20]})+H("server",264,118,.8,{e:"joy",m:"open",a:[-40,20,30,60]})+at(226,92,.9,rod("M0 60V-60","#C98A54",4)+sh("M2-60H78V-6H2z","#2F8F8A")+ci(40,-33,12,"#FFE39A"))),
 pic:()=>box(bg("#CDEBF7"),gr(176,"#7DBE4E")+at(160,92,1,rod("M0 70V-76","#C98A54",5)+sh("M3-76H93V-16H3z","#2F8F8A")+ci(48,-46,14,"#FFE39A"))+["conte","lea","artist","server","mamie"].map((w,i)=>H(w,40+i*60,142+i%2*8,.52,{e:"joy"})).join(""))},
canot:{a:"un",g:"m",ipa:"ka.no",say:"kah-noh",en:"canoe",key:"Can? No!",hook:"Gaston wants to cross the lake in a big soup can. Can? No! Kah-noh, canot.",
 art:()=>box(bg("#BFE8F7"),at(150,98,1,gas({e:"wow",b:"worry",open:1}))+at(150,142,1,sh("M-56-20V56H56V-20Q0 0-56-20z","#C9D0DA")+sh("M-56 0Q0 18 56 0V40Q0 58-56 40z","#D9432B")+ci(0,28,12,"#FFC52E"),0,6)+paga(222,112,.9,24)+eau(172,"#4FB3E8",200)+goutte(76,150,1.2)+goutte(248,154,1.1)),
 pic:()=>box(bg("#FFE39A"),`<path d="M-4 90L60 40 120 86 200 30 280 88 324 60V140H-4z" fill="#8FB3C9" ${sk}/>`+eau(120,"#4FB3E8",200)+cano(160,132,1.2)+paga(236,96,.8,30))},
tambour:{a:"un",g:"m",ipa:"tɑ̃.buʁ",say:"tahn-boor",en:"drum",key:"Tan boar!",hook:"Who makes so much noise in the forest? A light brown pig with a drum. Tan boar! Tahn-boor, tambour.",
 art:()=>box(bg("#D9F0DC"),gr(176,"#7DBE4E")+tree(44,92,.9)+tree(286,92,.9)+sang(164,92,1.06)+tamb(164,164,.98)+bagt(104,100,.7,30)+bagt(224,100,.7,-30)+sfx(76,44,28,"BOUM !","#FFC52E",-10)+sfx(250,40,28,"BOUM !","#FFC52E",10)),
 pic:()=>box(bg("#FBDCE2"),tamb(160,112,1.7)+bagt(120,80,1.1,58)+bagt(200,80,1.1,-58))}}}};
