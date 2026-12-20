// day1 data builder: merges the French/IPA rows with English text and TCF verb forms, writes data.js
const fs=require('fs');const out='data.js';
let W;
if(fs.existsSync(out)&&!process.argv[2]){W=JSON.parse(fs.readFileSync(out,'utf8').replace(/^const D=/,'').replace(/;\s*$/,'')).W}
else{const h=fs.readFileSync(process.argv[2],'utf8');const a=h.indexOf('const W=['),b=h.indexOf('const Q=[');W=new Function(h.slice(a,b)+';return W')()}
const O=['pqp','pa','ps','imp','pc','pres','fa','fut','fp'];
const EN=[
["school","to go",["The schoolyard is big.","Do you walk to school?","There’s no uniform at our school.","My school is bigger than your school.","I think my school is cool."],
["Léa was tired: she had walked to school.","As soon as Léa had gone to school, the snow fell.","That morning, Léa went to school.","Léa used to walk to school.","Yesterday, Léa went to school.","Today, Léa is going to school.","By noon, Léa will already have gone to school.","Tomorrow, Léa will go to school.","Tomorrow, Léa is going to go to school."]],
["class, lesson","to start",["I have French class on Mondays.","Do you have class tomorrow?","There’s no class today.","Math class is longer than English class.","My math class is hard."],
["When Léa arrived, class had already started.","When class had started, Léa opened her notebook.","Class began in silence.","Last year, class used to start at eight.","Yesterday, class started late.","Class starts at eight.","By noon, class will already have started.","Tomorrow, class will start at ten.","Tomorrow, class is going to start at ten."]],
["student","to play",["There are twenty students in the class.","How many students are there?","The students aren’t in class.","There are fewer students than last year.","She’s a very good student."],
["The students were tired: they had played hockey.","When the students had played, they went home.","That day, the students played in the snow.","The students used to play in the yard.","Yesterday, the students played soccer.","The students are playing in the yard.","By noon, the students will have played two games.","Tomorrow, the students will play hockey.","Tomorrow, the students are going to play hockey."]],
["homework","to finish",["After school, I do my homework.","Did you finish your homework?","I don’t have homework tonight.","I have as much homework as you.","I think homework is useful."],
["I had already finished my homework when Léa arrived.","When I had finished my homework, I went out.","That evening, I finished my homework very late.","Last year, I used to finish my homework at school.","Yesterday, I finished my homework at six.","I finish my homework before supper.","When I’ve finished my homework, I’ll play outside.","Tomorrow, I will finish my homework at noon.","Tomorrow, I’m going to finish my homework at noon."]],
["bus","to take",["My brother takes the bus every day.","What time does the bus leave?","I’m not taking the bus today.","The bus is slower than the metro.","The bus is slow, but it’s free."],
["We were late: we had taken the wrong bus.","As soon as we had taken the bus, it snowed.","That morning, we took the bus.","We used to take the bus at seven.","Yesterday, we took the bus.","We take the bus to go to school.","By eight, we will already have taken the bus.","Tomorrow, we will take the bus.","Tomorrow, we are going to take the bus."]]];
const X=[
["The é is hiding an S","Centuries ago this word was escole. The S fell out and left its accent behind. Put it back: é-cole, s-cole, school. Same trick: étudiant = student.",
 ["Hier, Gaston était à l’école.","jɛʁ ɡas.tɔ̃ e.tɛ.t‿a le.kɔl","Yesterday, Gaston was at school.","Tomorrow, Gaston will be at school.","Gaston never goes to school."]],
["The S is asleep in class","cours ends in an S that never wakes up. Say koor. Picture an S snoring on a desk at the back of the class.",
 ["Le cours a commencé, et Gaston a disparu.","lə kuʁ a kɔ.mɑ̃.se e ɡas.tɔ̃ a dis.pa.ʁy","Class started, and Gaston vanished.","Class ended, and Gaston came back.","Gaston is teaching the class."]],
["Elevated by a balloon","élève comes from élever, to raise. Picture a student being e-lev-ated over the school by a red balloon.",
 ["Un élève a vu une plume dans la neige.","œ̃.n‿e.lɛv a vy yn plym dɑ̃ la nɛʒ","A student saw a feather in the snow.","A student lost a pen in the snow.","A student is going to feed the goose."]],
["Your have-tos","devoir also means to have to. So les devoirs are your have-tos. Nearly always plural, because there is always more.",
 ["Gaston a mangé mes devoirs !","ɡas.tɔ̃ a mɑ̃.ʒe me də.vwaʁ","Gaston ate my homework!","Gaston is doing my homework!","Gaston will find my homework!"]],
["This S honks","The S in cours sleeps, but a bus is loud. Honk the ending: oh-toh-bewSS. One S asleep, one S awake.",
 ["Il y a des plumes dans l’autobus.","i.lja de plym dɑ̃ lo.to.bys","There are feathers in the bus.","There are students on the roof.","The bus has no driver."]]];
W.forEach((w,i)=>{const[ko,vk,ex,ts]=EN[i];w.en=ko;w.ven=vk;delete w.ko;delete w.vk;delete w.kp;delete w.mem;w.ipa=w.ipa.replace(/\//g,'');
 const row=(s,e)=>[s[0],s[1],e,(s.length>4?s[4]:s[3]===1?1:0)?1:0];
 w.ex=w.ex.map((s,j)=>row(s,ex[j]));const t={};O.forEach((k,j)=>t[k]=row(w.t[k],ts[j]));w.t=t;w.trick=X[i].slice(0,2);w.clue=X[i][2]});
const C={},P=['je','tu','il','nous','vous','ils'],A=['vais','vas','va','allons','allez','vont'];
for(const w of W){const d=JSON.parse(fs.readFileSync(`D:/0.study/tcf-french/site/forms/${w.v[0]}.json`,'utf8'))[w.v].T;C[w.v]={};for(const k of O)C[w.v][k]=k==='fp'?P.map((p,i)=>`${p} ${A[i]} ${w.v}`):d[k].map(x=>x[0])}
const TALK=[
["Bonjour ! Tu es élève ici ?","bɔ̃.ʒuʁ ty ɛ e.lɛv i.si","Hello! Are you a student here?","Oui, je suis élève ici. Je m’appelle Sam.","wi ʒə sɥi e.lɛv i.si ʒə ma.pɛl sam","Yes, I’m a student here. My name is Sam.","je suis … · je m’appelle …"],
["À quelle heure commence ton cours ?","a kɛ.l‿œʁ kɔ.mɑ̃s tɔ̃ kuʁ","What time does your class start?","Mon cours commence à huit heures.","mɔ̃ kuʁ kɔ.mɑ̃s a ɥi.t‿œʁ","My class starts at eight.","mon cours commence à …"],
["Comment vas-tu à l’école ?","kɔ.mɑ̃ va ty a le.kɔl","How do you get to school?","Je prends l’autobus avec mon amie Léa.","ʒə pʁɑ̃ lo.to.bys a.vɛk mɔ̃.n‿a.mi le.a","I take the bus with my friend Léa.","je prends … · je vais à pied"],
["Qu’est-ce que tu as fait hier, après l’école ?","kɛs kə ty a fɛ jɛʁ a.pʁɛ le.kɔl","What did you do yesterday after school?","Hier, j’ai fini mes devoirs et j’ai joué au hockey.","jɛʁ ʒe fi.ni me də.vwaʁ e ʒe ʒwe o ɔ.kɛ","Yesterday, I finished my homework and I played hockey.","hier, j’ai fini … · j’ai joué …"],
["Qu’est-ce que tu vas faire demain ?","kɛs kə ty va fɛʁ də.mɛ̃","What are you going to do tomorrow?","Demain, je vais chercher Gaston !","də.mɛ̃ ʒə vɛ ʃɛʁ.ʃe ɡas.tɔ̃","Tomorrow, I’m going to look for Gaston!","demain, je vais + verb"]];
const MODEL=[["Solid","Hier, j’ai pris l’autobus à huit heures. D’abord, le cours de maths a commencé. Ensuite, j’ai vu Gaston dans la cour. Il a mangé mes devoirs ! Demain, je vais chercher Gaston.","Yesterday, I took the bus at eight. First, math class started. Then I saw Gaston in the yard. He ate my homework! Tomorrow, I’m going to look for Gaston."],
["Stretch","Je suis élève à l’école Rivière. Hier, la cour était calme. D’abord, j’ai fini mes devoirs avant le cours d’anglais. Ensuite, j’ai vu une grande plume près de l’autobus. Je pense que Gaston avait faim, parce que mon sandwich a disparu. Demain, je vais prendre le même autobus.","I’m a student at École Rivière. Yesterday, the yard was quiet. First, I finished my homework before English class. Then I saw a big feather near the bus. I think Gaston was hungry, because my sandwich disappeared. Tomorrow, I’m going to take the same bus."]];
const END=["Gaston a pris l’autobus !","ɡas.tɔ̃ a pʁi lo.to.bys","Gaston took the bus!"];
const LEX=fs.existsSync('lexicon.json')?JSON.parse(fs.readFileSync('lexicon.json','utf8')):[];
const TIP=fs.existsSync('tutor.json')?JSON.parse(fs.readFileSync('tutor.json','utf8')):[];
fs.writeFileSync(out,'const D='+JSON.stringify({W,C,TALK,MODEL,END,LEX,TIP,...JSON.parse(fs.readFileSync('basics.json','utf8'))},null,0).replace(/\},\{/g,'},\n{')+';\n');
console.log('ok',W.length);
