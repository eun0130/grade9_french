/* Course data. mark(): {c:claim} {e:evidence} {x:explanation}. g: grades that see the skill. */
const SK=[
{id:'claim',n:'Make a claim',g:[9,12],test:'Find your main claim. Could a classmate disagree with it?',how:'If everyone would just say "yes, true", it is a fact, not a claim.',
 rule:'Say something a reader could argue with.',weak:'This story is about Maya and her lunch.',good:'{c:Maya laughs along to protect herself, not because she finds it funny.}',why:'The first names a topic. The second takes a side, so the essay has something to prove.'},
{id:'para',n:'Build a paragraph',g:[9,12],test:'Pick one body paragraph. Does it prove only one idea?',how:'Write its idea in five words. If you need "and", it may be two paragraphs.',
 rule:'One paragraph proves one idea.',weak:'Maya is shy. Ben is mean. The school is big.',good:'{c:Maya hides her feelings.} {e:She "laughed too."} {x:Copying the group keeps her pain unseen.}',why:'Three separate facts prove nothing. Claim, evidence and explanation work as a team.'},
{id:'evid',n:'Choose evidence',g:[9,12],test:'Look at one quote. Does it prove your point, not just mention the topic?',how:'Cover the quote. If the paragraph still works without it, find a better one.',
 rule:'Quote the few words that do the work.',weak:'Maya is at lunch with the others.',good:'She {e:"folded the lid back over the box."}',why:'The first only sets the scene. The second is an action we can explain.'},
{id:'expl',n:'Explain evidence',g:[9,12],full:1,test:'Read the sentence after a quote. Does it say more than the quote says?',how:'If it starts "This shows that..." and repeats the quote, answer Not yet.'},
{id:'counter',n:'Answer the other side',g:[12],test:'Do you state a fair opposing view, then answer it?',how:'Would someone who holds that view say, "Yes, that is what I mean"?',
 rule:'Give the other side its best reason. Then answer it.',weak:'Some people disagree, but they are wrong.',good:'The last line does sound proud. {x:Yet "difference" never says that life became better.}',why:'The first dismisses. The second admits what is true, then shows its limit.'},
{id:'source',n:'Use sources honestly',g:[12],test:'Can a reader see where every quote and borrowed idea came from?',how:'Point at each one. Your own words still need a source if the idea is borrowed.',
 rule:'Credit words and ideas, not only quotes.',weak:'Experts say the poem is ironic.',good:'{e:Name the writer, then give the source} in the style your teacher asks for.',why:'"Experts say" cannot be checked. A named source can.'},
{id:'order',n:'Connect ideas',g:[9,12],test:'Read only the first sentence of each paragraph. Do they tell your argument?',how:'Swap two paragraphs. If nothing breaks, the order has no reason yet.',
 rule:'Each paragraph should grow from the last one.',weak:'Secondly, Maya leaves the box.',good:'{x:Hiding the hurt is not enough,} so Maya also leaves the box behind.',why:'"Secondly" only counts. The better link says how the ideas connect.'},
{id:'ends',n:'Open and close',g:[9,12],test:'Does your ending say more than your opening?',how:'Put them side by side. The same idea in new words means Not yet.',
 rule:'Open with the question. Close with why the answer matters.',weak:'In conclusion, Maya hides her feelings.',good:'{x:Maya\'s laugh warns us that a joke can look harmless to everyone except one person.}',why:'The first repeats. The second shows what the reader now understands.'},
{id:'sent',n:'Clean sentences',g:[9,12],test:'Read one paragraph aloud, slowly. Did you fix every place you stumbled?',how:'Check three things: a / the, verb tense, and plural -s.',
 rule:'Check one kind of mistake at a time.',weak:'Maya close lid of box and she laughed.',good:'Maya closes {e:the} lid of {e:the} box and laughs.',why:'Korean has no a / the, so your eye may skip them. Hunt for them in a separate read.'},
{id:'story',n:'University personal writing',g:[12],
 rule:'Show one real moment, then what it changed in you.',weak:'I am a hard-working leader.',good:'{e:One moment only you could describe,} {x:then what you do differently now.}',why:'Anyone can claim a quality. A true, specific moment lets the reader see it.'}
];
const EX={
9:{src:'"Everyone laughed at Ben\'s joke about her lunch. Maya laughed too. Under the table, she folded the lid back over the box."',from:'Story written for this lesson',
 c:'Maya hides that she is hurt.',e:'As she laughs, she "folded the lid back over the box."',weak:'This shows that Maya is sad.',
 so:['She covers the food they joked about.','She does it under the table, so her hurt stays secret.'],
 good:'She covers the very food they joked about, and she does it under the table. Her laugh is for the group, but her hands show the hurt she keeps secret.',
 q:[{q:'Which sentence explains the evidence?',s:'Evidence: "Maya laughed too."',ok:1,o:[['Maya laughed at the joke as well.','That repeats the quote. Ask: why would she laugh?'],['She copies the group so nobody sees she is hurt.','Right. It gives a reason the quote does not say.'],['Many students are teased at school.','That leaves the story. Stay with Maya\'s action.']]},
  {q:'Which one goes all the way to the claim?',s:'Claim: Maya hides that she is hurt.',ok:2,o:[['She closes her lunch box.','That retells the action. No "So what?" yet.'],['She closes it because she is embarrassed.','Good first "So what?". Ask once more: how does it prove she hides?'],['She closes it secretly, so nobody learns the joke hurt.','Right. "Secretly" and "nobody learns" lead back to "hides".']]}],
 w:{src:'"When the bell rang, Maya left the box on the bench and walked to class without looking back."',c:'Maya wants to leave the moment behind.'},
 s:['This shows that she left her lunch box.','She leaves the box because she is embarrassed about it.','The box holds the food they laughed at, so leaving it is like leaving the joke behind. Not looking back suggests that forgetting takes effort.']},
12:{src:'"Though as for that the passing there / Had worn them really about the same"',from:'Robert Frost, "The Road Not Taken"',
 c:'The speaker invents the importance of the choice.',e:'The two paths were worn "really about the same."',weak:'This quote shows that the roads were similar.',
 so:['Then neither road was truly "less traveled."','So that difference was added later, in the retelling.'],
 good:'If both paths were equally worn, neither was truly "less traveled." The speaker adds that difference later, so the poem shows how memory turns chance into meaning.',
 q:[{q:'Which sentence explains the evidence?',s:'Evidence: "I shall be telling this with a sigh"',ok:1,o:[['The speaker will sigh in the future.','That repeats the quote. Ask: why plan the sigh now?'],['The speaker is already planning how the story will sound.','Right. It reads "shall be telling" as a choice, not a fact.'],['Everyone regrets some choices in life.','That leaves the poem. Stay with the words in the quote.']]},
  {q:'Which one goes all the way to the claim?',s:'Claim: The speaker invents the importance of the choice.',ok:2,o:[['The two roads look alike.','That retells the line. No "So what?" yet.'],['The roads look alike, so choosing was hard.','A first "So what?", but it proves difficulty, not invention.'],['The roads look alike, so "less traveled" was added later.','Right. "Added later" leads back to "invents".']]}],
 w:{src:'"I took the one less traveled by, / And that has made all the difference."',c:'The ending is less certain than it sounds.'},
 s:['This means the choice changed everything.','The word "difference" does not say if the change was good or bad.','"Difference" never says whether life became better or worse. The speaker cannot know where the other road led, so the confident ending covers a doubt.']}
};
/* self-check after writing: line, where to go when the answer is Not yet */
const CK=[['I say more than the quote says.','expl-1','See the "So what?" steps'],['I use a word or detail from the quote.','evid','Choose evidence'],['My last sentence returns to the claim.','expl-2','Compare weak and strong'],['I read it aloud and fixed a / the, tense and -s.','sent','Clean sentences']];
