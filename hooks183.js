// Day 183: memory pictures and sticker
(window.HK=window.HK||{})[183]=k=>{const{K,sk,limb,at,kid,gas,pie,house,rays,sfx,box,gr}=k;
const bg=c=>`<rect width="360" height="225" fill="${c}"/>`,
 ln=(d,c="#fff",w=6)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`,
 sh=(d,c="#fff")=>`<path d="${d}" fill="${c}" ${sk}/>`, ci=(x,y,r,c="#fff")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${sk}/>`,
 rod=(d,c,w=8)=>ln(d,K,w+8)+ln(d,c,w),
 yx=(x,y,q=1,d=0)=>at(x,y,q,[-12,12].map(X=>`<circle cx="${X}" r="11" fill="#fff" ${sk}/><circle cx="${X+d}" cy="1" r="4.500" fill="${K}"/>`).join("")),
 // the same things as in comic183
 etoi=(x,y,q=1,c="#FFC52E",r=0)=>at(x,y,q,sh("M0-20l6 13 14 2-10 10 2 14-12-7-12 7 2-14-10-10 14-2z",c),0,r),
 chap=(x,f,k=1,o={})=>at(x,f,k,ln("M0-148V-176",K,5)+sh("M2-176L34-166 2-156z","#2D5FB5")+[-90,-60,-30,0,30,60].map((a,i)=>sh(`M${a}-76h30V0h-30z`,i%2?"#FFC52E":"#D9432B")).join("")+sh("M-24 0Q-22-44 0-62 22-44 24 0z",o.d||"#3B2A4F")+[-105,-63,-21,21,63].map((a,i)=>sh(`M0-150L${a}-76H${a+42}z`,i%2?"#FFC52E":"#D9432B")+sh(`M${a}-78h42q-21 24-42 0z`,i%2?"#D9432B":"#FFC52E")).join("")+(o.s||"")),
 trap=(x,y,L=90,k=1,r=0)=>at(x,y,k,ln(`M-30 ${-L}V0M30 ${-L}V0`,K,8)+ln(`M-30 ${-L}V0M30 ${-L}V0`,"#F3E3C6",3)+rod("M-42 0H42","#FFC52E",7),0,r),
 noti=(x,y,q=1,c="#FFC52E")=>at(x,y,q,rod("M-4 12V-24L20-30V6",c,5)+ci(-11,13,10,c)+ci(13,7,10,c)),
 acr=(o={})=>kid("capit",{...o,mid:sh("M-19 33Q0 27 19 33L27 80Q0 87-27 80z","#8A63C9")+etoi(0,58,.8)}).replaceAll("#D9432B","#8A63C9"),
 cirq=`<rect width="360" height="225" fill="#D9432B"/>${[0,1,2,3,4,5].map(i=>`<path d="M180-40L${-150+i*120} 225h60z" fill="#FFC52E"/>`).join("")}`;
return{stick:()=>`<circle cx="80" cy="75" r="68" fill="#D9432B" stroke="#fff" stroke-width="8"/><g class="ch">${trap(80,58,64,.9)}${at(50,104,.76,gas({e:"wow",b:"worry"}),0,-12)}</g>`,words:{
acrobate:{a:"un",g:"m",ipa:"a.kʁɔ.bat",say:"ah-kroh-bat",en:"acrobat",key:"A crow! Bat!",hook:"High up in the circus, a crow holds a bat by the feet, and they both swing upside down. A crow! Bat! Ah-kroh-bat, acrobate.",
 art:()=>box(cirq,rod("M20 34H300","#C98A54",8)+at(160,62,.9,pie({gray:1}),0,180)+yx(140,92,.8)+at(160,146,1,sh("M-14-14Q-54-40-92-6-70-8-62 8-44-2-36 12-20 6-10 18zM14-14Q54-40 92-6 70-8 62 8 44-2 36 12 20 6 10 18z","#5E4B7A")+sh("M-16-18Q0-30 16-18V14Q0 30-16 14z","#7A6399")+sh("M-16 20L-20 44-4 34H4L20 44 16 20Q0 8-16 20z","#7A6399")+yx(0,24,.7))+sfx(56,96,26,"HOP !","#fff",-10)),
 pic:()=>box(bg("#CDEBF7"),rod("M-6 150H326","#C98A54",6)+at(160,64,.78,acr({e:"norm",m:"smile",a:[-70,40,70,40]}))+rod("M60 96H260","#FFC52E",5)+rod("M20 150V200M300 150V200","#8B95A5",7))},
"trapèze":{a:"un",g:"m",ipa:"tʁa.pɛz",say:"trah-pez",en:"trapeze",key:"Tra-la! Peas!",hook:"Five green peas sit on a swing under the circus roof and sing. Tra-la! Peas! Trah-pez, trapèze.",
 art:()=>box(cirq,ln("M70-6V130M250-6V130",K,10)+ln("M70-6V130M250-6V130","#F3E3C6",4)+rod("M46 136H274","#FFC52E",9)+[84,122,160,198,236].map((x,i)=>ci(x,108-i%2*3,20,i%2?"#92CB67":"#7DBE4E")+yx(x,102-i%2*3,.62)+`<ellipse cx="${x}" cy="${117-i%2*3}" rx="5" ry="6" fill="#8E2A1C" ${sk}/>`).join("")+noti(36,60,.8,"#fff")+noti(286,56,.8,"#fff")+noti(160,54,.7,"#fff")),
 pic:()=>box(bg("#D9F0DC"),trap(160,146,170,1.6))},
chapiteau:{a:"un",g:"m",ipa:"ʃa.pi.to",say:"shah-pee-toh",en:"big top, circus tent",key:"Shabby toe!",hook:"A giant sleeps in the circus tent, but it is a little short. One big toe looks out of his shabby old sock. Shabby toe! Shah-pee-toh, chapiteau.",
 art:()=>box(bg("#5C6BA8"),gr(176,"#3E7A5A")+chap(108,182,1)+sh("M108 190V150Q160 138 214 150V196H108z","#8A63C9")+ln("M136 146V194M166 144V194","#6B47A8",7)+[[250,106,13],[270,110,12],[288,118,11]].map(([x,y,r])=>ci(x,y,r,"#8A63C9")).join("")+sh("M208 198L200 128Q200 104 226 106H282Q300 110 296 132L276 198z","#8A63C9")+sh("M206 108Q198 72 222 70 244 72 238 108 222 120 206 108z","#F2BE96")+sh("M213 82Q221 74 231 82V92Q222 97 213 92z","#FBDCE2")+sh("M244 142H268V166H244z","#FFC52E")+ln("M239 150h9M264 158h9M252 137v9M260 162v9",K,3)+sfx(288,50,28,"ZZZ","#fff",8)),
 pic:()=>box(bg("#BFE8F7"),gr(176,"#7DBE4E")+chap(160,186,1.02))}}}};
