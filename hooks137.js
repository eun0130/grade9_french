// Day 137: memory pictures and sticker
(window.HK=window.HK||{})[137]=k=>{const{K,sk,limb,at,kid,gas,max,cat,rays,sfx,box,gr,apl,chz}=k;
const bg=c=>`<rect width="360" height="225" fill="${c}"/>`,ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`,
 sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`,ci=(x,y,r,c="#fff")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${sk}/>`,el=(x,y,a,b,c="#fff")=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${sk}/>`;
// the same things as in comic137
const stri=(x,y,w,n,h,c)=>Array.from({length:n},(_,i)=>sh(`M${x+i*w} ${y}h${w}v${h}q${-w/2} ${w*.6} ${-w} 0z`,i%2?"#fff":c)).join(""),
 pois=(x,y,q=1,r=0,m=0,c="#5E9BE0")=>at(x,y,q,sh("M-22 0L-48-20V20z",c)+sh("M-30 0Q-8-28 22-20 42-10 44 0 40 14 22 20-8 28-30 0z",c)+ci(24,-5,6)+`<circle cx="25" cy="-5" r="2.500" fill="${K}"/>`+ln("M2-12Q-6 0 2 12",K,3),m,r),
 gato=(x,y,q=1)=>at(x,y,q,sh("M-28 6H28L20 36H-20z","#8A63C9")+sh("M-36 6Q-38-14-18-14-14-34 4-30 20-28 20-12 38-10 34 6z","#FFE0EA")+ci(4,-36,8,"#D9432B")),
 osm=(x,y,q=1,r=0)=>at(x,y,q,sh("M-22-7H22Q24-22 35-19 46-14 39-3 48 8 38 16 25 20 22 7H-22Q-25 20-38 16-48 8-39-3-46-14-35-19-24-22-22-7z","#FFF6DC"),0,r),
 steak=(x,y,q=1,r=0)=>at(x,y,q,sh("M-16 30Q-44 10-30-16-14-38 14-30 40-20 34 6 26 26 4 24z","#E8604A")+ci(4,-4,10),0,r),
 lait=(x,y,q=1)=>at(x,y,q,sh("M-20-18L-12-40H12L20-18V38H-20z")+sh("M-20-18H20V-6H-20z","#4A90D9")+sh("M0 4q11 13 0 19-11-6 0-19z","#4A90D9")),
 // a shop seen from the front, open: awning a, goods s behind the big window
 vitr=(w,a,s)=>bg("#BFE8F7")+gr(172,"#C9CFD8")+sh("M36 20H284V176H36z",w)+sh("M52 74H268V160H52z","#EAF6FB")+s+stri(30,30,43.4,6,26,a);
const gren=(x,y,q=1,r=0)=>at(x,y,q,sh("M-40 24Q-66 24-58 2-46-12-32 0zM40 24Q66 24 58 2 46-12 32 0z","#5FAF4E")+sh("M-44 12Q-46-26 0-28T44 12Q40 32 0 32T-44 12z","#7DBE4E")+ci(-20,-26,14,"#7DBE4E")+ci(20,-26,14,"#7DBE4E")+ci(-20,-27,8)+ci(20,-27,8)+`<circle cx="-18" cy="-26" r="3.500" fill="${K}"/><circle cx="22" cy="-26" r="3.500" fill="${K}"/>`+sh("M-20 2Q0 8 20 2 16 22 0 22T-20 2z","#8E2A1C"),0,r);
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#E87FA3" stroke="#fff" stroke-width="8"/><g class="ch">${at(50,138,1.02,gas({head:1,e:"wow",b:"up",d:5}))}${gato(122,88,.94)}${coeurs(k)}</g>`,words:{
boucherie:{a:"une",g:"f",ipa:"bu.ʃə.ʁi",say:"boosh-ree",en:"butcher shop",key:"Boo, Sherry!",hook:"Sherry the dog walks past the butcher shop. A steak jumps out in a white sheet, just for fun. Boo, Sherry! Boosh-ree, boucherie.",
 art:()=>box(rays(210,110,"#8A63C9","#9876D3",225),gr(174,"#5F4396")+at(84,132,.96,max({e:"wow"}))+at(224,104,1.1,sh("M-46 62V-6Q-46-56 0-56T46-6V62l-15-12-15 12-16-12-16 12-15-12z")+at(0,18,.7,steak(0,0,1))+ci(-14,-26,8,K)+ci(14,-26,8,K))+sfx(142,48,38,"BOO !","#FFC52E",-8)),
 pic:()=>box(vitr("#FBDCE2","#D9432B",steak(98,122,1)+osm(164,130,.8,-10)+steak(226,122,1)),"")},
poissonnerie:{a:"une",g:"f",ipa:"pwa.sɔn.ʁi",say:"pwah-son-ree",en:"fish shop",key:"Paw, sun, Ree!",hook:"Ree the cat lies in the sun in front of the fish shop. He holds up one paw and waits for a fish. Paw, sun, Ree! Pwah-son-ree, poissonnerie.",
 art:()=>box(rays(260,40,"#8CD3F5","#A6DDF7",225),gr(168,"#F2C879")+ci(270,42,24,"#FFE34D")+ln("M270 6V-2M306 42H316M296 68l8 8M244 68l-8 8M296 16l8-8M244 16l-8-8","#FFE34D",6)+at(140,122,1.24,cat({e:"norm",front:limb("M22 24Q56 10 62-22","#8B95A5",13)+ci(62,-26,9,"#8B95A5")}))+pois(250,112,.8,-60,1)+ln("M224 92l-8-6M222 108h-10","#fff",5)),
 pic:()=>box(vitr("#CDEBF7","#2D5FB5",pois(104,102,.8)+pois(196,102,.8)+pois(148,136,.8)+pois(236,136,.8)),"")},
"pâtisserie":{a:"une",g:"f",ipa:"pa.ti.sʁi",say:"pah-tee-sree",en:"pastry shop, pastry",key:"Pa! Tea! Three!",hook:"Pa sits down for tea and wants a cake with it. Only one, Pa? No: three! Pa! Tea! Three! Pah-tee-sree, pâtisserie.",
 art:()=>box(rays(110,100,"#FF9C85","#FFB7A5",225),at(84,106,.98,kid("dad",{half:1,e:"joy",m:"open",a:[-34,40,48,26]}))+sh("M-6 170H326V208H-6z","#fff")+ln("M0 184H320","#E87FA3",5)+at(148,148,.8,sh("M-24-20H24V6Q24 24 0 24T-24 6z","#2F8F8A")+ln("M24-12q18-2 16 10-4 10-18 8",K,5)+ln("M-8-32q-6-8 0-16M8-32q-6-8 0-16","#fff",5))+gato(204,142,.76)+gato(256,142,.76)+gato(230,94,.76)+sfx(286,58,44,"3 !","#FFC52E",8)),
 pic:()=>box(vitr("#FFE39A","#E87FA3",gato(96,122,.9)+gato(224,122,.9)+at(160,124,.7,k.cake(0,0,1,0))),"")},
"épicerie":{a:"une",g:"f",ipa:"e.pis.ʁi",say:"ay-pee-sree",en:"grocery store",key:"A pea, free!",hook:"The grocery store has a surprise for every customer today: one giant green pea. A pea, free! Ay-pee-sree, épicerie.",
 art:()=>box(rays(200,100,"#FFC52E","#FFD96F",225),gr(176,"#D98E2B")+at(74,116,.7,kid("seller",{half:0,e:"joy",m:"open",a:[-34,62,56,20]}))+ci(200,110,64,"#7DBE4E")+`<ellipse cx="178" cy="84" rx="18" ry="11" fill="#fff" opacity=".6"/>`+at(286,152,.5,gas({e:"wow",b:"up",open:1}),1)+sfx(200,124,34,"0 $","#fff",-6)),
 pic:()=>box(vitr("#D9F0DC","#3EA35F",at(88,128,.7,apl)+at(124,128,.7,apl)+lait(166,122,.7)+at(204,126,.66,chz)+at(244,122,.9,sh("M-16-26H16V28H-16z","#D9432B")+sh("M-16-10H16V12H-16z")+el(0,-26,16,5,"#C9CFD8"))),"")},
fromagerie:{a:"une",g:"f",ipa:"fʁɔ.maʒ.ʁi",say:"froh-mazh-ree",en:"cheese shop, cheese dairy",key:"Frog Marge… whee!",hook:"Marge the frog slides down the biggest cheese in the shop, again and again. Frog Marge… whee! Froh-mazh-ree, fromagerie.",
 art:()=>box(rays(120,120,"#4FB3E8","#67BFEE",225),gr(182,"#2D5FB5")+sh("M36 44L286 150V186H36z","#FFC52E")+ln("M36 44L286 150","#FFE98A",7)+ci(74,96,14,"#E09A1E")+ci(116,142,16,"#E09A1E")+ci(62,152,10,"#E09A1E")+ci(196,162,11,"#E09A1E")+gren(178,72,.84,23)+ln("M112 34l-20-9M108 54l-20-9M126 18l-18-8","#fff",6)+sfx(262,62,30,"WHEE !","#FFC52E",8)),
 pic:()=>box(vitr("#F3E3C6","#FFC52E",at(98,126,.86,chz)+at(222,126,.86,chz)+at(160,126,.9,ci(0,0,28,"#D9432B")+sh("M0 0L26-10A28 28 0 0 1 20 20z","#FFE08A"))),"")}}};
function coeurs(){return at(136,36,.6,sh("M0 17Q-23 1-23-11-19-25 0-13 19-25 23-11 23 1 0 17z","#fff"))}};
