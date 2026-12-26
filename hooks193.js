// Day 193: memory pictures and sticker
(window.HK=window.HK||{})[193]=k=>{const{K,sk,limb,at,kid,gift,gas,rays,sfx,G,sand,box,gr,apl}=k;
// ---- week 39: things that come back (same text in every day of the week)
const ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`;
const ci=(x,y,r,c="#fff")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${sk}/>`;
const el=(x,y,a,b,c="#fff")=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${sk}/>`;
const rod=(d,c,w=8)=>ln(d,K,w+8)+ln(d,c,w);
const H=(w,x,y,q,o={},r=0)=>at(x,y,q,kid(w,{half:1,...o}),0,r);
const g=(s,fr,en)=>[G("",s),fr,en];
const oise=(x,y,q=1,c="#FFD95A",f=0,e="norm")=>at(x,y,q,sh("M-26 8L-52-2-44 18z",c)+ln("M-4 24V38M8 24V38",K,4)+sh("M-30 6Q-26-14-6-12-2-34 18-32 38-30 36-10 34 26 2 28-26 26-30 6z",c)+sh("M34-18L52-12 34-6z","#FF9B2E")+(e==="shut"?ln("M14-16q6 6 12 0",K,4):`<circle cx="22" cy="-17" r="4.500" fill="${K}"/><circle cx="23.500" cy="-19" r="1.600" fill="#fff"/>`)+sh("M-20 4Q-4-4 8 6-4 20-20 4z","#fff"),f);
const ress=(x,y,k=1,r=0,h=56,c="#C9CFD8")=>{const n=5,p=h/n,d=`M-15 ${h/2}`+Array.from({length:n},(_,i)=>`C-20 ${h/2-p*i-p*.9} 20 ${h/2-p*i-p*.9} 15 ${h/2-p*i-p*.5}S-20 ${h/2-p*i-p*.4}-15 ${h/2-p*(i+1)}`).join("");return at(x,y,k,ln(d,K,11)+ln(d,c,5),0,r)};
// ---- this episode
const bg=c=>`<rect width="360" height="225" fill="${c}"/>`,
 env=(x,y,q=1,r=0)=>at(x,y,q,sh("M-46-30H46V32H-46z")+ln("M-46-30L0 8 46-30",K,4)+sh("M22-22H38V-4H22z","#D9432B"),0,r),
 bear=(x,y,q=1)=>at(x,y,q,limb("M-20 84V108","#9A6238",17)+limb("M20 84V108","#9A6238",17)+sh("M-32 28Q0 14 32 28L42 88Q0 104-42 88z","#9A6238")+el(0,64,24,24,"#E3BE8E")+limb("M-30 40Q-52 30-54-6","#9A6238",15)+limb("M30 40Q52 30 54-6","#9A6238",15)+ci(-30,-32,14,"#9A6238")+ci(30,-32,14,"#9A6238")+el(0,0,43,38,"#9A6238")+el(0,14,23,17,"#E3BE8E")+el(0,5,9,6,K)+sh("M-9 17q9 3 18 0 0 11-9 11t-9-11z","#8E2A1C")+ln("M-24-8q7-10 14 0M10-8q7-10 14 0",K,4)),
 cagev=(x,y,q=1)=>at(x,y,q,sh("M-50 50H50V62H-50z","#C98A54")+ln("M-46 50V-20Q-46-60 0-60T46-20V50M-24 50V-52M0 50V-60",K,5)+ci(0,-68,7,"#FFC52E")+ln("M46 46L84 30V-26L46-14M66 38V-20",K,5)),
 chaus=(x,y,q=1,r=0)=>at(x,y,q,sh("M-12-34H12V6L34 14Q40 30 26 32H-4Q-14 30-12 18z","#8A63C9")+ln("M-12-22H12","#fff",5),0,r);
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#2F8F8A" stroke="#fff" stroke-width="8"/><g class="ch">${env(98,102,1,-8)}${at(58,82,.7,gas({e:"wow",b:"up"}))}${sfx(128,54,34,"?","#FFC52E",8)}</g>`,words:{
correspondant:{a:"un",g:"m",ipa:"kɔ.ʁɛs.pɔ̃.dɑ̃",say:"koh-ress-pohn-dahn",en:"pen pal",key:"Cora’s pond, Don!",hook:"Don the duck lives on Cora’s pond, and he writes to a friend far away. His address: Cora’s pond, Don! Koh-ress-pohn-dahn, correspondant.",
 art:()=>box(bg("#BFE8F7"),gr(110,"#7DBE4E")+el(170,162,140,32,"#4FB3E8")+rod("M50 128V60","#8A5A2B",6)+sh("M16 34H92V66H16z","#FFF6DC")+`<text x="54" y="57" text-anchor="middle" font-family="Bangers" font-size="22" fill="${K}">CORA</text>`+oise(180,130,1.5,"#fff")+sh("M170 96Q186 76 214 94 196 100 170 96z","#D9432B")+env(262,116,.7,10)+ln("M232 128L248 122","#FF9B2E",6)),
 pic:()=>box(bg("#FFE39A"),H("lea",50,110,.96,{e:"joy",m:"open",a:[-26,60,42,40]})+H("server",270,110,.96,{e:"joy",m:"open",a:[-42,40,26,60]})+env(160,64,.8,-6)+env(160,144,.8,6)+ln("M120 40Q160 16 200 38M188 28L202 39 186 46M200 176Q160 196 120 178M132 170L118 178 134 188","#2D5FB5",6))},
"échange":{a:"un",g:"m",ipa:"e.ʃɑ̃ʒ",say:"ay-shahnzh",en:"exchange",key:"Hey, Shawn!",hook:"You hold out an old sock, and your friend gives you his sandwich. Hey, Shawn! Thanks! Ay-shahnzh, échange.",
 art:()=>box(rays(160,100,"#FF9C85","#FFB7A5",225),H("sam",58,112,1,{e:"joy",m:"open",a:[-30,60,56,30]})+H("goalie",264,112,1,{e:"wow",d:-5,m:"o",b:"up",a:[-56,30,30,60]})+chaus(126,120,.9,10)+at(198,128,1.1,sand(0,0))+sfx(160,54,30,"HÉ !","#FFC52E",-6)),
 pic:()=>box(bg("#CDEBF7"),gift(92,104,1.1,"#8A63C9")+at(228,104,1.5,apl)+ln("M110 34Q160 10 212 34M198 22L214 35 196 44M212 176Q160 200 110 176M124 166L108 175 126 188","#D9432B",7))},
"liberté":{a:"la",g:"f",ipa:"li.bɛʁ.te",say:"lee-bair-tay",en:"freedom",key:"Lee, bear! Hey!",hook:"Lee opens the gate of the zoo, and the bear dances out into the sun. Lee! Bear! Hey! Lee-bair-tay, liberté.",
 art:()=>box(bg("#BFE8F7"),gr(170,"#7DBE4E")+ci(284,34,20,"#FFE34D")+sh("M14 40H26V176H14zM106 40H118V176H106z","#8A5A2B")+ln("M34 50V170M52 50V170M70 50V170M88 50V170",K,5)+H("ines",74,122,.84,{e:"wow",d:6,m:"open",b:"up",a:[-26,56,40,20]})+bear(206,92,.9)+ln("M150 60l-10-8M262 66l12-8M260 150l14 4","#FFC52E",7)),
 pic:()=>box(bg("#FBDCE2"),cagev(98,112,1.14)+oise(246,66,1.2,"#FFD95A")+ln("M196 96l-12 10M206 118l-14 8M180 82l-12 6","#fff",6))}}}};
