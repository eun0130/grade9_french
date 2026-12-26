// Day 192: memory pictures and sticker
(window.HK=window.HK||{})[192]=k=>{const{tree,K,sk,limb,at,kid,clock,lens,gas,rays,sfx,plume,G,box,gr,loaf}=k;
// ---- week 39: things that come back (same text in every day of the week)
const ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`;
const ci=(x,y,r,c="#fff")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${sk}/>`;
const el=(x,y,a,b,c="#fff")=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${sk}/>`;
const rod=(d,c,w=8)=>ln(d,K,w+8)+ln(d,c,w);
const goutte=(x,y,q=1)=>at(x,y,q,sh("M0-12q11 13 0 20-11-7 0-20z","#4FB3E8"));
const yx=(x,y,q=1,e="norm",d=0)=>at(x,y,q,e==="shut"?ln("M-19 0q8 8 16 0M3 0q8 8 16 0",K,4):e==="joy"?ln("M-19 4q8-13 16 0M3 4q8-13 16 0",K,4):[-12,12].map(X=>`<circle cx="${X}" r="${e==="wow"?12:10}" fill="#fff" ${sk}/><circle cx="${X+d}" cy="1" r="4.500" fill="${K}"/>`).join(""));
const H=(w,x,y,q,o={},r=0)=>at(x,y,q,kid(w,{half:1,...o}),0,r);
// the baobab, 180 wide, 170 high, foot at y; o.f = face
const baob=(x,y,k=1,o={})=>at(x,y,k,rod("M-16-104Q-36-130-66-134M-10-108Q-20-140-34-156M8-108Q14-140 26-160M16-104Q36-130 66-138M-22-98Q-50-104-84-104M22-98Q50-104 82-108","#A9794F",7)+[[-72,-138,19,12],[-36,-160,20,12],[28,-164,21,12],[72,-142,19,12],[-88,-106,17,11],[88,-110,17,11],[-4,-142,15,9]].map(([a,b,c,d])=>el(a,b,c,d,"#5DAE55")).join("")+sh("M-46 0Q-34-26-40-62-40-104-20-110H20Q42-104 40-62 34-26 46 0z","#A9794F")+ln("M-22-20Q-16-48-22-78M22-22Q18-40 21-60","#7E5535",4)+(o.f||""));
// the pirogue, 230 wide, the water line at y+20; o.p = small feather, o.f = own face instead of the eye
const piro=(x,y,k=1,o={},f=0,r=0)=>at(x,y,k,sh("M-116-40Q-70-4 0-4T116-40Q104 34 44 34H-44Q-104 34-116-40z","#2D8FC4")+sh("M-108-20Q-64 10 0 10T108-20L103-6Q62 24 0 24T-103-6z","#FFC52E")+ln("M-78 8l10 10 10-7 10 11 10-9 10 11 10-10 10 10 10-10 10 9","#D9432B",4)+(o.f||ci(80,-6,9)+`<circle cx="82" cy="-6" r="4" fill="${K}"/>`)+(o.p?plume(-84,-8,.4,20):""),f,r);
const g=(s,fr,en)=>[G("",s),fr,en];
const mout=(x,y,q=1,e="norm")=>at(x,y,q,ln("M-18 24V42M14 24V42",K,7)+sh("M-40 10Q-54-6-36-16-30-36-12-28 4-42 18-26 38-28 34-8 46 8 28 18 18 34 0 26-20 36-28 22-42 24-40 10z")+el(38,-8,17,14,"#3B4658")+`<circle cx="42" cy="-11" r="4" fill="#fff"/><circle cx="43" cy="-11" r="2" fill="${K}"/>`);
const eau=(y,c="#4FB3E8",h=300)=>`<path d="M-4 ${y}q23-12 46 0t46 0 46 0 46 0 46 0 46 0 46 0 46 0V${h+4}H-4z" fill="${c}" ${sk}/>`+ln(`M30 ${y+26}h40M150 ${y+34}h52M270 ${y+24}h40M90 ${y+52}h34M230 ${y+56}h40`,"#CDEBF7",4);
// ---- this episode
const bg=c=>`<rect width="360" height="225" fill="${c}"/>`,
 glac=(x,y,q=1,r=0)=>at(x,y,q,sh("M-22 0H22L0 56z","#E3A85C")+ln("M-12 8L6 38M12 8L-6 38","#B5742F",3)+ci(0,-14,24,"#FF9DB8"),0,r),
 bulle=(x,y,s,f=0)=>at(x,y,1,sh(f?"M-52-34H52V26H34L38 46 12 26H-52z":"M-52-34H52V26H-12L-38 46-34 26H-52z")+s),
 pois=(x,y,q=1)=>at(x,y,q,ci(0,0,34,"#7DBE4E")+yx(0,-4,.9,"norm",4)+ln("M-10 16Q4 26 14 12",K,4)+sh("M-32-14Q-30-40 0-40T32-14Q0-26-32-14z","#D9432B")+limb("M34 6Q50 8 56-8","#7DBE4E",7)),
 roul=(x,y,q=1)=>at(x,y,q,sh("M-40-54H76V52Q56 64 40 52T4 52-40 52z","#2D6FC4")+ln("M-34-28l18 14 18-14 18 14 18-14 18 14 18-14M-34 24l18-14 18 14 18-14 18 14 18-14 18 14","#FFC52E",8)+sh("M-62-62H-34V64H-62z","#2458A0")+el(-48,-62,14,6,"#FFC52E")+ci(-48,-62,3,K)),
 terre=(x,y,q=1,s="")=>at(x,y,q,ci(0,0,70,"#4FB3E8")+sh("M-40-44Q-10-60 4-36-6-18 0 0-22 14-32-4-54-18-40-44zM-20 22Q0 18 6 34-4 56-18 50zM20-34Q44-44 56-22 52 0 32 0 14-12 20-34z","#7DBE4E")+s);
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#E8873A" stroke="#fff" stroke-width="8"/><g class="ch">${clock(50,50,.5,4,0)}${clock(112,50,.5,11,0,{c:"#FFC52E"})}${at(74,98,.6,gas({e:"wow",b:"up",d:0,dy:-5}))}${sfx(132,104,30,"?","#fff",8)}</g>`,words:{
dialecte:{a:"un",g:"m",ipa:"dja.lɛkt",say:"dya-lekt",en:"dialect",key:"Dee, ya licked!",hook:"Dee tries to talk with her tongue on the ice cream, and nobody understands. Dee, ya licked! Dya-lekt, dialecte.",
 art:()=>box(rays(110,100,"#FF9C85","#FFB7A5",225),at(108,112,1.16,kid("ines",{half:1,e:"wow",d:6,m:"open",b:"up",a:[-30,60,56,32]}))+glac(172,136,1,14)+ln("M118 142Q140 150 152 132",K,14)+ln("M118 142Q140 150 152 132","#FF8A80",8)+bulle(260,56,ln("M-34-14q8-10 14 0t14 0 14 0M-34 6q8-10 14 0t14 0 14 0 14 0","#8A63C9",6))),
 pic:()=>box(bg("#D9F0DC"),H("mum",56,136,.84,{e:"joy",m:"open"})+H("server",264,136,.84,{e:"joy",m:"open"})+bulle(96,44,at(-24,-4,.4,loaf)+ln("M6-10h30M6 6h18","#D9432B",6))+bulle(224,44,at(-24,-4,.4,loaf)+ln("M6-10q6-8 10 0t10 0 10 0M6 8q6-8 10 0t10 0","#2D5FB5",6),1))},
tissu:{a:"un",g:"m",ipa:"ti.sy",say:"tee-sew",en:"fabric, cloth",key:"Tea! Sue!",hook:"Sue drops her cup on the beautiful new cloth. Everybody shouts: Tea! Sue! Tee-sew, tissu.",
 art:()=>box(bg("#FBDCE2"),H("salma",70,92,1,{e:"wow",dy:4,d:5,m:"o",b:"worry",a:[-30,-10,56,20]})+sh("M-6 146H326V206H-6z","#2D6FC4")+ln("M0 166l20 14 20-14 20 14 20-14 20 14 20-14 20 14 20-14 20 14 20-14 20 14 20-14 20 14 20-14 20 14 20-14","#FFC52E",8)+`<path d="M170 156Q210 138 262 150 300 152 292 172 270 190 226 184 176 184 170 156z" fill="#A8662C" ${sk}/>`+at(172,112,.9,sh("M-26-18H26V6Q24 24 0 24T-26 6z")+ln("M26-10q16 0 12 14-4 8-14 8",K,5),0,64)+goutte(206,128,1.1).replaceAll("#4FB3E8","#A8662C")),
 pic:()=>box(bg("#FFE39A"),roul(150,104,1.24)+at(272,120,1,sh("M-4 4L10-52Q18-34 8 6z","#DDE3EC")+sh("M4 4L-10-52Q-18-34-8 6z","#DDE3EC")+[-13,13].map(a=>`<circle cx="${a}" cy="20" r="11" fill="none" stroke="${K}" stroke-width="13"/><circle cx="${a}" cy="20" r="11" fill="none" stroke="#D9432B" stroke-width="6"/>`).join("")))},
"fuseau horaire":{a:"un",g:"m",ipa:"fy.zo ɔ.ʁɛʁ",say:"few-zoh oh-rair",en:"time zone",key:"Few? So… oh, rare!",hook:"A collector finds a clock with thirteen hours. Are there many? Few? So… oh, rare! Few-zoh oh-rair, fuseau horaire.",
 art:()=>box(rays(210,90,"#8A63C9","#9876D3",225),gr(166,"#5F4396")+H("conte",84,104,1,{e:"wow",d:6,m:"open",b:"up",a:[-30,60,48,20]})+lens(142,104,.9,40)+clock(226,94,1.2,1,0,{c:"#FFC52E",face:1})+ln("M156 40l-10-10M296 40l10-10M300 96h14","#fff",6)),
 pic:()=>box(bg("#CDEBF7"),terre(160,104,1.14,`<path d="M0-70Q-34 0 0 70 34 0 0-70z" fill="#FF9B2E" fill-opacity=".75" ${sk}/>`)+clock(46,104,.64,4,0)+clock(274,104,.64,11,0,{c:"#FFC52E"}))},
baobab:{a:"un",g:"m",ipa:"ba.ɔ.bab",say:"ba-oh-bab",en:"baobab",key:"Baa! Oh, Bob!",hook:"A sheep plays hide-and-seek and finds her friend Bob behind the thickest tree in the world. Baa! Oh, Bob! Ba-oh-bab, baobab.",
 art:()=>box(bg("#BFE8F7"),gr(170,"#EBCB94")+baob(170,178,1.02)+mout(76,146,1.05)+H("cousin",246,136,.72,{e:"joy",m:"open",a:[-30,50,40,10]})+sfx(64,70,30,"BÊÊÊ !","#fff",-8)),
 pic:()=>box(bg("#FFE39A"),gr(170,"#EBCB94")+baob(160,180,1.06))},
pirogue:{a:"une",g:"f",ipa:"pi.ʁɔɡ",say:"pee-rog",en:"pirogue, long wooden boat",key:"Pea? Rogue!",hook:"One little green pea has taken the long boat and sails away with a grin. Pea? Rogue! Pee-rog, pirogue.",
 art:()=>box(bg("#FFE39A"),`<path d="M-4 90Q80 60 324 88V140H-4z" fill="#F2DDA8" ${sk}/>`+pois(150,92,1)+piro(156,142,1.24)+eau(166,"#4FB3E8",200)+H("server",290,70,.42,{e:"wow",m:"open",a:[-36,-10,36,-10]})),
 pic:()=>box(bg("#CDEBF7"),ci(270,44,20,"#FFE34D")+piro(160,120,1.34)+eau(154,"#4FB3E8",200))}}}};
