// Day 2: Who bought the ticket? Format: docs/comic-writer-brief.md
const CX=k=>{const{K,sk,at,kid,gas,max,rays,dots,flakes,sfx,bigbus,town,tick,plume,pack,room,sweat,G,fl,fam,tab,sand,nite,PIL,bed,inb,door}=k;
const EP=[
{h:300,al:"Gaston leaves town on a yellow bus",art:()=>`<rect width="360" height="300" fill="#9FD8F0"/>${dots("d1","#8CCBE6",300)}<circle cx="190" cy="66" r="30" fill="#FFE39A" ${sk}/>${town}<path d="M0 166q180-20 360 0v134H0z" fill="#fff" ${sk}/><path d="M0 236h360v64H0z" fill="#7F8A9C"/><path d="M0 268h50M90 268h60M190 268h60M290 268h60" stroke="#fff" stroke-width="6"/>${at(168,206,1,bigbus+`<g transform="translate(-52 -18) scale(.72)">${gas({head:1,open:1,b:"up"})}</g><path d="M-76-26h60" ${sk}/>`)}<path d="M2 196h-14M0 214h20M-4 180h22" ${sk}/>${sfx(286,270,44,"VROUM!")}${flakes(160)}`,b:[["cap",4,4,42,"Ce matin…","This morning…"],["gaston",50,16,46,"Au revoir, l’école !","Goodbye, school!",12]]},
{half:1,al:"The driver is shocked",art:()=>`<g transform="scale(1)">${rays(170,130,"#FF9C85","#FFB7A5",300)}</g>${at(180,178,1.5,kid("driver",{e:"wow",m:"o",half:1,a:[-46,20,46,20]}))}`,b:[["driver",8,5,72,"Une oie ?!","A goose?!",56]]},
{half:1,al:"Gaston shows a bus ticket",art:()=>`<rect width="360" height="300" fill="#FFE39A"/>${dots("d2","#FFD469",300)}${at(132,232,1.22,gas({e:"smug"}))}${tick(252,176,1,-14)}${sfx(236,284,46,"TA-DAA!","#fff",-7)}`,b:[["driver",10,5,82,"Avec un billet ?!","With a ticket?!",8]]},
{h:250,al:"Léa shouts at Gaston, who looks away",art:()=>`${rays(110,150,"#CDEBF7","#E4F4FB",250)}<path d="M0 206h360v44H0z" fill="#fff" ${sk}/>${at(92,142,.98,kid("lea",{m:"open",b:"mad",a:[-40,20,58,34]}))}${at(272,176,.92,gas({e:"smug",d:5}),0)}${sfx(326,96,26,"♪","#fff",12)}`,b:[["lea",30,4,66,"Gaston ! Qui a acheté ton billet ?","Gaston! Who bought your ticket?",8]]},
{h:250,al:"Inspector Roy looks at Léa through a magnifying glass",art:()=>`${room("#E6DCF5","#C79A64",250)}${at(110,150,1.05,kid("roy",{a:[-36,64,52,18],front:`<circle cx="20" cy="4" r="22" fill="#fff" ${sk}/><circle cx="20" cy="4" r="22" fill="#CDEBF7" opacity=".5"/><circle cx="21" cy="5" r="11" fill="${K}"/><circle cx="25" cy="1" r="4" fill="#fff"/><path d="M36 19L50 34" stroke="${K}" stroke-width="9" stroke-linecap="round"/>`}))}${at(280,158,.92,kid("lea",{e:"wow",m:"o",b:"up"}))}`,b:[["roy",3,3,52,"C’est ta *famille* !","It’s your family!",50],["lea",58,18,39,"Ma *famille* ?!","My family?!",60]]},
{sus:1},
{half:1,al:"Max the dog has a black feather",art:()=>`<rect width="360" height="300" fill="#BFE6C8"/>${dots("d3","#A9D9B5",300)}<path d="M0 252h360v48H0z" fill="#7DBE8E" ${sk}/>${at(168,226,1.3,max({e:"wow"}))}${plume(246,236,1.1,64)}`,b:[["lea",6,5,88,"Le *chien* a une plume !","The dog has a feather!",20]]},
{half:1,al:"Zoé holds a wiggling backpack behind her",art:()=>`${rays(180,170,"#E0D2F5","#EDE4FA",300)}<path d="M0 258h360v42H0z" fill="#B79BE0" ${sk}/>${at(172,204,1.12,kid("zoe",{e:"norm",d:4,m:"grin",b:"worry",back:at(0,0,1.25,pack),front:sweat}))}${sfx(272,282,42,"HONK!","#FFC52E",-8)}<path d="M96 190q-14 10-8 26M74 184q-18 16-10 40" fill="none" ${sk}/>`,b:[["zoe",4,5,80,"C’est… mon lunch.","It’s… my lunch.",50]]}];
const LAST={h:300,al:"Zoé confesses and Gaston pops out of her backpack",art:()=>`${rays(180,170,"#FFC52E","#FFD96F",300)}<path d="M0 262h360v38H0z" fill="#fff" ${sk}/>${at(214,150,1.08,`<g transform="translate(-6 14) scale(.86)">${gas({head:1,open:1,e:"wow",b:"up"})}</g>`)}${at(150,176,1.12,kid("zoe",{e:"joy",m:"open",a:[-56,-4,40,64],back:at(26,-4,1.15,pack)}))}${tick(76,160,.9,-18)}${sfx(290,222,40,"HONK!")}`,b:[["zoe",3,3,62,"J’ai acheté le billet !","I bought the ticket!",30]]};
const NEXT=`<svg viewBox="0 0 360 170" aria-hidden="true"><rect width="360" height="170" fill="#1B2748"/>${flakes(120,18)}<path d="M0 134q180-20 360 0v36H0z" fill="#33406A"/><path d="M96 134V74l84-50 84 50v60z" fill="#0F1730"/><path d="M200 84h34v30h-34z" fill="#FFE39A"/><path d="M212 114V98q0-10 8-10t6 8l8 4-9 2v12z" fill="#0F1730"/></svg>`;
const FACE={mère:["mum",{m:"flat",b:"up"}],père:["dad",{e:"norm",d:5,m:"smile"}],sœur:["zoe",{m:"grin",b:"worry"}],chien:["max",{}]};
const face=w=>w==="chien"?at(72,94,.98,max()):at(80,72,1.02,kid(FACE[w][0],{...FACE[w][1],half:1}));
const GAG=[[
[G("#CDEBF7",fl("#A9D6B2")+fam({e:"joy"})),"Voici ma famille.","Here’s my family."],
[G("#FFF1C9",fl("#F2C879")+fam({d:4})+at(50,112,.42,max())),"Le chien est dans la famille.","The dog is in the family."],
[G("#FBDCE2",fl("#E79BAA")+fam({e:"wow",m:"o"})+at(96,112,.6,gas({open:1,b:"up"}))),"Une oie dans ma famille ?!","A goose in my family?!"],
[G("#E6DCF5",`<g transform="rotate(-4 90 70)"><path d="M14 12h152v112H14z" fill="#fff" ${sk}/><path d="M24 22h132v82H24z" fill="#9FD8F0" ${sk}/><svg x="26" y="24" width="128" height="78" viewBox="0 0 128 78">${at(20,120,1.5,gas({head:1,open:1,e:"wow"}))}</svg></g>`),"La photo de famille…","The family photo…"]],[
[G("#CDEBF7",at(90,68,.95,kid("mum",{e:"shut",half:1,a:[-14,60,14,60],front:""}))+at(90,126,.5,`<path d="M-26-26h52L20 14h-40z" fill="#fff" ${sk}/>`)),"Ma mère est calme.","My mother is calm."],
[G("#FFF1C9",at(76,68,.95,kid("mum",{e:"norm",d:6,m:"flat",b:"up",half:1,a:[-34,66,56,22]}))+plume(146,70,.8,20)),"Ma mère trouve une plume.","My mother finds a feather."],
[G("#FBDCE2",at(44,68,.8,kid("mum",{e:"wow",m:"o",half:1}))+at(142,108,.7,gas({e:"wow",d:-4}),1)),"Ma mère trouve une oie.","My mother finds a goose."],
[`<svg viewBox="0 0 180 150" aria-hidden="true"><svg viewBox="0 0 360 300">${rays(180,150,"#FF7A5C","#FF9C85",300)}</svg>${at(90,78,1,kid("mum",{m:"grin",b:"mad",half:1,a:[-50,18,50,18]}))}${sfx(150,30,24,"GRRR!","#fff",8)}</svg>`,"Ma mère n’est pas calme !","My mother is not calm!"]],[
[G("#CDEBF7",at(70,66,.78,kid("dad",{e:"joy",m:"open",half:1,a:[-30,62,48,46]}))+tab+sand(126,96)),"Mon père a un sandwich.","My father has a sandwich."],
[G("#FFF1C9",at(52,66,.78,kid("dad",{d:-6,m:"smile",half:1}))+tab+sand(118,96)+at(168,96,.6,gas({head:1,e:"norm",d:-4}),1)),"Mon père regarde dehors.","My father looks outside."],
[G("#D9F0DC",at(76,112,.98,gas({e:"shut",front:`<path d="M66-54q10-10 18 2l6 12-26-2z" fill="#E3A85C" ${sk}/>`}))+sfx(138,34,24,"MIAM!")),"Miam !","Yum!"],
[G("#FBDCE2",at(90,70,.9,kid("dad",{e:"wow",m:"o",b:"worry",half:1,a:[-52,46,52,46]}))+tab+`<path d="M78 98l8-4 4 6zM98 100l8-5 2 6z" fill="#E3A85C"/>`),"Mon père n’a pas de sandwich.","My father has no sandwich."]],[
[G("#E6DCF5",fl("#C9B3E8")+at(90,72,.62,kid("zoe",{m:"open",a:[-34,60,46,34],front:""}))+at(122,92,.4,`<path d="M0-14q-30-18-28 16 6 30 28 20 22 10 28-20Q30-32 0-14z" fill="#D9432B" ${sk}/>`)),"Ma sœur a une pomme.","My sister has an apple."],
[G("#FFF1C9",fl("#F2C879")+at(42,78,.56,kid("zoe",{d:5,m:"flat",b:"up"}))+at(140,100,.7,gas({e:"wow",d:-5}),1)),"Une oie regarde ma sœur.","A goose looks at my sister."],
[G("#CDEBF7",fl("#fff")+at(50,78,.56,kid("zoe",{e:"joy",a:[-34,66,62,34]}))+at(94,92,.32,`<path d="M0-14q-30-18-28 16 6 30 28 20 22 10 28-20Q30-32 0-14z" fill="#D9432B" ${sk}/>`)+at(140,100,.7,gas({open:1,d:-4}),1)),"Ma sœur donne la pomme.","My sister gives the apple away."],
[G("#FBDCE2",fl("#E79BAA")+at(62,78,.56,kid("zoe",{e:"joy",m:"open",a:[-34,66,46,42]}))+at(118,100,.7,gas({e:"shut"}),1)+at(92,28,.5,`<path d="M0 26C-48-6-24-44 0-18 24-44 48-6 0 26z" fill="#D9432B" ${sk}/>`)),"Ma sœur a un ami.","My sister has a friend."]],[
[G("#FFF1C9",fl("#D9432B")+at(86,98,.78,max({e:"shut"}))+sfx(146,38,26,"zZz","#fff",0)),"Le chien dort.","The dog is sleeping."],
[G("#E6DCF5",fl("#D9432B")+at(78,102,.78,max({e:"wow",sad:1}))+at(66,68,.52,gas({e:"smug"}))),"Une oie est sur le chien.","A goose is on the dog."],
[G("#CDEBF7",fl("#D9432B")+at(56,96,.8,gas({e:"shut",open:1}))+at(134,102,.6,max({e:"wow",sad:1}))+sfx(116,36,30,"RRRON!","#fff",-6)),"L’oie dort. Le chien ne dort pas.","The goose sleeps. The dog doesn’t."],
[G("#2B3A63",flakes(110,14)+fl("#fff")+at(84,98,.78,max({sad:1}))),"Le chien est dehors.","The dog is outside."]]];
const WHOB={chien:["#FFE39A",()=>at(168,190,1.05,max({e:"wow",sad:1}))],sœur:["#E6DCF5",()=>at(180,150,.86,kid("zoe",{e:"wow",m:"o",b:"worry"}))],mère:["#FBDCE2",()=>at(180,142,.94,kid("mum",{e:"wow",m:"o",b:"worry"}))],père:["#CDEBF7",()=>at(180,142,.94,kid("dad",{e:"wow",m:"o",b:"worry"}))],Gaston:["#D9F0DC",()=>at(160,184,1.1,gas({open:1,b:"up",e:"wow"}))]};
const full=e=>inb("max",82,.56,e)+inb("mum",132,.66,e)+inb("dad",188,.68,e)+inb("lea",240,.6,e)+inb("zoe",286,.52,e);
const floor=`${at(60,238,.5,max({e:"shut"}))}${at(120,226,.52,kid("mum",{half:1,e:"shut"}))}${at(182,224,.54,kid("dad",{half:1,e:"shut",m:"o"}))}${at(244,228,.5,kid("lea",{half:1,e:"shut"}))}${at(300,236,.44,kid("zoe",{half:1,e:"shut"}))}<path d="M22 256Q180 236 340 256V304H22z" fill="#8A63C9" ${sk}/><path d="M22 274Q180 254 340 274" fill="none" stroke="#FFC52E" stroke-width="6"/>`;
const BK=[{al:"Léa in her bed at night",art:()=>nite+bed(PIL(150,176)+inb("lea",150,.86,{})),L:[{fr:"C’est la nuit.",en:"It’s night."},{fr:"Je suis dans mon lit.",en:"I am in my bed."}]},
{who:"chien",o:["mère","chien","sœur"],L:[{fr:"Toc, toc, toc !",en:"Knock, knock, knock!"},{fr:"C’est le chien. Il a peur.",en:"It’s the dog. He is scared."}]},
{who:"sœur",o:["sœur","père","mère"],L:[{fr:"Toc, toc, toc !",en:"Knock, knock, knock!"},{fr:"C’est ma sœur. Elle a peur.",en:"It’s my sister. She is scared."}]},
{who:"mère",o:["père","chien","mère"],L:[{fr:"Toc, toc, toc !",en:"Knock, knock, knock!"},{fr:"C’est ma mère. Elle a peur aussi.",en:"It’s my mother. She is scared too."}]},
{who:"père",o:["mère","père","sœur"],L:[{fr:"Toc, toc, toc !",en:"Knock, knock, knock!"},{fr:"Mon père aussi !",en:"My father too!"}]},
{al:"Five in one bed: the dog, Mum, Dad, Léa and Zoé",art:()=>nite+bed(full({e:"wow"})),L:[{fr:"Toute la famille est dans mon lit !",en:"The whole family is in my bed!"}]},
{who:"Gaston",o:["chien","Gaston","père"],L:[{fr:"Toc, toc, toc !",en:"Knock, knock, knock!"},{fr:"C’est une oie ! Elle a un billet.",en:"It’s a goose! It has a ticket."}]},
{al:"The bed breaks and everyone jumps",fx:"gaston",art:()=>nite+`<g transform="rotate(7 180 230)">${bed(full({e:"wow",m:"open"})+at(262,84,.62,gas({open:1,e:"wow",b:"up"})))}</g><path d="M150 262l12-22 10 18 14-24 8 30" fill="#FFF1C9" ${sk}/>${sfx(112,62,60,"CRAC!")}`,L:[{fr:"Crac ! Mon lit est cassé.",en:"Crack! My bed is broken."}]},
{al:"The family sleeps on the floor and Gaston sleeps in the bed",art:()=>nite+`<g transform="translate(18 -46) rotate(-4 180 200) scale(.92)">${bed(PIL(140,172)+at(132,176,.8,gas({e:"shut"})))}</g>${floor}${sfx(222,72,28,"zZz","#fff",-6)}`,L:[{fr:"La famille dort par terre.",en:"The family sleeps on the floor."},{fr:"Et l’oie dort dans mon lit !",en:"And the goose sleeps in my bed!"}]}];
const WHOEN={mère:"mother",chien:"dog",sœur:"sister",père:"father",Gaston:"goose"},pic=w=>w==="Gaston"?at(64,130,1.1,gas({head:1})):face(w);
return{
cover:()=>`${rays(200,210,"#FF7A5C","#FF9C85",372,26)}${dots("dc","#00000014",372)}<path d="M0 322q180-26 360 0v50H0z" fill="#fff" ${sk}/>${at(94,226,1.1,kid("lea",{m:"open",b:"mad",a:[-48,10,62,14]}))}${at(266,238,1.16,gas({e:"wow",open:1,b:"up",d:-5}),0,-6)}${tick(326,212,1,14)}${sfx(268,344,52,"HONK!")}`,coverAlt:"Léa chases Gaston, who flies away with a bus ticket",
scene:()=>`<g transform="scale(1.12)">${rays(180,180,"#BDE2F2","#CFEBF7",400)}</g><path d="M52 84h296v262H52z" fill="#B9774A" ${sk}/><path d="M70 102h260v226H70z" fill="#FFF1C9" ${sk}/>${at(118,254,.86,kid("mum",{a:[-34,60,30,64]}))}${at(208,238,.98,kid("dad",{e:"joy",m:"open"}))}${at(292,288,.72,kid("zoe",{e:"joy",m:"grin",a:[-46,20,46,20]}))}<path d="M-4 352q200-26 408 0v92H-4z" fill="#fff" ${sk}/>${at(84,322,.72,max())}${tick(250,386,.9,-8)}${plume(346,394,.9,40)}`,
EP,LAST,
SUS:{title:"Who bought the ticket?",opts:["mère","père","sœur","chien"].map((w,i)=>({fr:["une mère","un père","une sœur","un chien"][i],en:"a "+WHOEN[w],bg:["#FBDCE2","#CDEBF7","#E6DCF5","#FFE39A"][i],art:()=>face(w)})),ok:2,right:"You were right, inspector!",wrong:"Surprise! It was the little sister."},
NEXT:{art:()=>NEXT.replace(/^<svg[^>]*>|<\/svg>$/g,""),text:"Where is Zoé hiding him?"},
TF:[{fr:"L’oie est dans l’autobus.",en:"The goose is on the bus.",ok:1,p:0,why:"He left on the bus this morning."},{fr:"Le chien a un sandwich.",en:"The dog has a sandwich.",ok:0,p:6,why:"Max has a feather."},{fr:"Gaston a un billet.",en:"Gaston has a ticket.",ok:1,p:2,why:"He showed it to the driver."}],
BK:{title:"Toc, toc, toc !",en:"Knock, knock, knock! Who is at the door?",order:[1,2,5,7],pages:BK.map(p=>p.who?{al:"A closed door. Somebody knocks",al2:"The door is open",art:()=>door(""),open:()=>door(WHOB[p.who][1]()),fx:"toc",q:"Who is at the door?",mark:p.who,o:p.o.map(w=>({en:WHOEN[w],bg:WHOB[w][0],art:()=>pic(w)})),a:p.o.indexOf(p.who),L:p.L}:p)},
WD:[{mean:"The people you live with or come from. One word for the whole group, so the verb is singular.",title:"The family photo",gag:GAG[0]},{mean:"The polite word for a mother. At home, children say maman, like mom.",title:"Calm down, Mum",gag:GAG[1]},{mean:"The polite word for a father. At home, children say papa.",title:"Dad’s sandwich",gag:GAG[2]},{mean:"A girl with the same parents as you. The opposite is un frère.",title:"The apple",gag:GAG[3]},{mean:"Any dog, big or small. Two dogs are deux chiens: nobody hears the s.",title:"Bedtime for Max",gag:GAG[4]}],
DUB:[{p:3,who:"lea",fr:"Gaston ! Qui a acheté ton billet ?",en:"Gaston! Who bought your ticket?"},{p:4,who:"lea",fr:"Ma famille ?!",en:"My family?!",before:["roy","C’est ta famille !"]},{p:7,who:"zoe",fr:"C’est… mon lunch.",en:"It’s… my lunch.",before:["fx","gaston"]}],
FUN:[["mangé une oie","HONK?! You ate WHO?"],["cherché une oie","HONK! Here I am!"],["une oie","HONK! That’s me!"],["Mon chien parle","Max speaks French? Woof!"]],
BX:{"letters":[
 {"w":"mère","g":"m_re","o":["e","è","é"],"why":"Hear the open “eh”? That is è. The accent leans back."},
 {"w":"sœur","g":"s_ur","o":["o","œ","e"],"why":"o and e hold hands: œ."},
 {"w":"famille","g":"fami__e","o":["ll","l","y"],"why":"Two l’s after an i often sound like y."},
 {"w":"chien","g":"_____","o":["ch","i","en"],"why":"ch sounds like sh."}],
"write":[
 {"t":"Say what you have","why":"J’ai stays the same. Only the green block changes.","x":[[0,3],[0,2]],"p":[
  {"r":"who","o":[["J’ai","I have"]]},
  {"r":"what","o":[["une petite famille","a small family"],["une grande famille","a big family"],["une sœur","a sister"],["un chien","a dog"]]}]},
 {"t":"Describe someone","why":"Ma mère, but mon père: the small word copies its partner.","x":[[0,0,0],[1,0,0]],"p":[
  {"r":"who","o":[["Ma mère","My mother"],["Mon père","My father"],["Mon chien","My dog"]]},
  {"r":"does","o":[["est","is"]]},
  {"r":"what","o":[["calme","calm"],["sympa","nice"],["drôle","funny"]]}]},
 {"t":"Say what they do","why":"One person, one action. The verb ends in e: parle, joue, mange.","x":[[0,0],[0,2]],"p":[
  {"r":"who","o":[["Ma mère","My mother"],["Mon père","My father"],["Mon chien","My dog"]]},
  {"r":"does","o":[["parle français","speaks French"],["joue au soccer","plays soccer"],["mange un sandwich","eats a sandwich"]]}]},
 {"t":"Yesterday","why":"Hier = it is over. So: j’ai + a word that ends in é.","x":[[0,1,1],[0,0,1]],"p":[
  {"r":"when","o":[["Hier,","Yesterday,"]]},
  {"r":"does","o":[["j’ai mangé","I ate"],["j’ai acheté","I bought"],["j’ai cherché","I looked for"]]},
  {"r":"what","o":[["une pomme","an apple"],["un sandwich","a sandwich"],["une oie","a goose"]]}]},
 {"t":"Tomorrow","why":"Demain = not yet. So: je vais + the whole verb.","x":[[0,0,0,0],[0,0,1,0]],"p":[
  {"r":"when","o":[["Demain,","Tomorrow,"]]},
  {"r":"who","o":[["je vais","I’m going to"]]},
  {"r":"does","o":[["jouer avec","play with"],["parler à","talk to"],["chercher","look for"]]},
  {"r":"what","o":[["ma sœur","my sister"],["mon chien","my dog"],["mon père","my father"]]}]}],
"talk":[
 {"k":1,"a":0,"c":[["As-tu","do you have"],["un chien ?","a dog?"]],"m":["Do I have a dog?","Where is my dog?","Do I like dogs?"],"x":[0],"p":[
  {"r":"what","o":[["Oui, j’ai un chien","Yes, I have a dog"],["Non, je n’ai pas de chien","No, I don’t have a dog"],["Non, j’ai une oie","No, I have a goose"]]}]},
 {"k":2,"a":1,"c":[["Où","where"],["habites-tu ?","do you live?"]],"m":["Who do I live with?","Where do I live?","What time is it?"],"x":[0,1],"p":[
  {"r":"who","o":[["J’habite","I live"]]},
  {"r":"what","o":[["à Vancouver","in Vancouver"],["près de l’école","near the school"],["dans un autobus","in a bus"]]}]},
 {"k":0,"a":2,"c":[["Combien de personnes","how many people"],["y a-t-il","are there"],["dans ta famille ?","in your family?"]],"m":["Who is my mother?","Is my family nice?","How many people are in my family?"],"x":[0,2,0],"p":[
  {"r":"who","o":[["Nous sommes","There are"]]},
  {"r":"what","o":[["deux","two of us"],["trois","three of us"],["quatre","four of us"],["cinq","five of us"]]},
  {"r":"when","n":"where","o":[["dans ma famille","in my family"]]}]},
 {"k":3,"a":0,"c":[["Qu’est-ce que","what"],["tu as acheté","did you buy"],["hier ?","yesterday?"]],"m":["What did I buy yesterday?","What will I buy tomorrow?","Where is the shop?"],"x":[0,0,1],"p":[
  {"r":"when","o":[["Hier,","Yesterday,"]]},
  {"r":"who","o":[["j’ai acheté","I bought"]]},
  {"r":"what","o":[["une pomme","an apple"],["un sandwich","a sandwich"],["une oie","a goose"]]}]}]}
}};
