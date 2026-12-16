// Run node tests/f3b.cjs /tmp/logaritmos-f3.html with the original F3 HTML.
const fs=require('node:fs'),assert=require('node:assert/strict');
const {boot}=require('./f1.cjs');
const {init,raw,allRewards}=require('./f3.cjs');
const previous=fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0];
const previousRunner=boot(null,previous);
const clean=previousRunner(init+'profile(true)');
const before=boot(raw,previous);
const codes=before(`publicId='stu_F3b';Object.fromEntries(achievementIds.map(id=>[id,rewardCode(id)]))`);
const current=boot(clean);
assert.equal(current('JSON.stringify(state)'),clean);
function paths(){
 const check=assert.ok,click=action=>handlers.click({target:{hasAttribute:()=>false,closest:s=>s==='button'?{dataset:{action}}:null}});
 const restore=()=>{state=validate(JSON.parse(readSave()));render()};
 const has=id=>awards(events()).some(a=>a.achievement===id);
 const calc=()=>milestones(events());
 const cleanState=JSON.stringify(state);
 assert(!issue&&coreFinished()&&!has('eff_repair')&&!has('eff_growth')&&!has('eff_extra'));
 assert.equal(awards(events()).filter(a=>a.achievement.startsWith('master_')).length,7);
 const school=events();
 for(const n of [1,2,3,4,5,6]){
   const seal=achievementIds[5+n];
   const block=school.filter(e=>+e.skill[0]===n);
   const get=rows=>awards(rows).filter(a=>a.achievement.startsWith('master_')).map(a=>a.achievement).join();
   assert.equal(get(block),seal);
   assert.equal(get(block.filter(e=>e.skill!==block[0].skill)),'');
   const missing=school.filter(e=>e.skill!==block[0].skill);
   assert.equal(get(missing).split(',').length,5);
   assert(!get(missing).includes('master_all'));
 }
 console.log('PASS six separate seals, no extras required, global seal only with all 23 core skills');
 state=fresh();go('progress');
 click('goal/1.1');assert.equal(state.route,'skill/1.1');
 go('progress');click('visit/1');assert.equal(state.route,'space/1');
 go('progress');click('bonus/2.2');assert.equal(bank.get(current().key).tags,'X');
 state=fresh();start(available('1.1')[0],2);current().answers=['999'];
 handlers.submit({preventDefault(){},target:node('form')});
 const failedKey=current().key;
 go('progress');assert(main.innerHTML.includes('data-action="weak/1.1.positive"'));
 click('weak/1.1.positive');assert.notEqual(current().key,failedKey);
 assert.equal(bank.get(current().key).variants[0],'1.1.positive');
 console.log('PASS progress links to next skill, missing space, extra and fresh practice after error');
 state=JSON.parse(cleanState);
 state.records=state.records.filter(r=>bank.get(r.key).skill!=='6.4');
 go('home');assert.equal(count(core,2),22);
 for(const page of ['home','progress']){
   go(page);assert(!main.innerHTML.includes('data-action="detective"'));click('detective');click('caseIndex/3');
   assert.equal(state.route,page);assert(!state.detective);
 }
 const reject=obj=>{let failed=false;try{validate(obj)}catch{failed=true}assert(failed)};
 reject({...state,version:10,detective:newDesk()});reject({...state,route:'detective'});
 state=JSON.parse(cleanState);go('progress');
 assert.equal((main.innerHTML.match(/data-badge=/g)||[]).length,13);
 assert.equal((main.innerHTML.match(/<meter /g)||[]).length,13);
 check(main.innerHTML.includes('data-action="detective"'));
 go('home');check(main.innerHTML.includes('data-action="detective"'));click('detective');
 assert.equal(state.route,'detective');assert.equal(state.version,10);
 check(!has('eff_repair'));assert.equal(solvedCases(state.detective),0);
 const submit=value=>{
   handlers.input({target:{dataset:{case:''},value:String(value)}});
   handlers.submit({preventDefault(){},target:{id:'caseForm'}});
 };
 const file=()=>state.detective.items[state.detective.index];
 // Independent answers to the six types, including fractions and rejected negative roots.
 function expected(i){
   const round=Math.floor(i/6),b=2+round,k=3+round%2,p=b**k;
   const line=[1,2,1,2,2,4][i%6]+Number(round%2===1&&i%6!==5);
   const answers=[[p-b,p],[k+1,b*p],[p*b*b,p],[p,p*p],['2/'+(2*b*b),b*b],[round+4,6*round+15]];
   const reason=['suma como si','divide entre la base','cociente es una diferencia','2 multiplica','exponente negativo','acepta una raíz'][i%6];
   const option=mystery(i).options.findIndex(x=>x.includes(reason));assert(option>=0);
   return [line,option,...answers[i%6]];
 }
 for(let i=0;i<24;i++){
   click('caseIndex/'+i);const values=expected(i);
   for(let j=0;j<4;j++){
     assert.equal(file().step,j);
     submit(j===0?values[j]===1?2:1:j===1?(values[1]+1)%3:'999999');
     assert(file().wrong&&file().step===j);
     assert.equal(solvedCases(state.detective),i);
     click('language');assert(main.innerHTML.includes('Error detectives'));click('language');
     if(i===0){assert(!has('eff_repair'));restore();assert(file().wrong)}
     if(i===0&&j===2){
       handlers.input({target:{dataset:{case:''},value:'3/'}});
       restore();assert.equal(file().values[2],'3/');
     }
     submit(values[j]);assert.equal(file().step,j+1);assert(!file().wrong);
   }
   assert.equal(solvedCases(state.detective),i+1);
   if(!i){assert(has('eff_repair'));restore();assert(has('eff_repair'))}
 }
 assert.equal(awards(events()).filter(a=>a.achievement==='eff_repair').length,1);
 assert.equal(JSON.stringify(events()),JSON.stringify(school));
 assert.equal(count(core,2),23);assert.equal(count(core,3),0);
 click('caseRepeat');restore();assert.equal(file().step,0);assert.equal(solvedCases(state.detective),24);
 const snapshot=JSON.stringify(state);
 click('newMock');assert.equal(state.route,'mock');click('detective');assert.equal(state.route,'mock');
 state.prep.draft.answers[10]=['3','9','x'];submitPaper();restore();
 assert(coreFinished()&&state.detective.items[0].proof);
 state=JSON.parse(snapshot);
 for(const mutate of [s=>s.detective.index=24,s=>s.detective.items.pop(),s=>s.detective.items[2].proof[3]='7',s=>s.detective.items[0].values[1]='',s=>s.detective.items[5].step=30,s=>s.detective.earned=true]){
   const invalid=JSON.parse(snapshot);mutate(invalid);reject(invalid);
 }
 console.log('PASS 22 locked, 23 unlocked, 24 cases x 4 steps ES/EN, wrong answers, partial input, replay, imports and H03 once');
 state=JSON.parse(cleanState);
 const consolidate=s=>complete(available(s.id).find(a=>a.tags!=='X'&&!record(a.key)));
 for(const s of core.slice(0,11))consolidate(s);
 assert(!has('eff_growth'));assert.equal(calc().solid,11);
 consolidate(core[11]);assert(has('eff_growth'));assert.equal(calc().solid,12);
 const bonus=(skill,h)=>complete(available(skill).find(a=>a.tags==='X'&&!record(a.key)),h);
 bonus('2.2',2);bonus('2.2',2);bonus('2.2',2);
 assert(!has('eff_extra'));bonus('2.3',2);assert(!has('eff_extra'));
 bonus('2.4',0);assert(has('eff_extra'));assert.equal(count(core,3),12);
 state=JSON.parse(cleanState);
 bonus('2.2',0);bonus('2.2',2);assert(!has('eff_extra'));bonus('2.2',2);assert(!has('eff_extra'));
 bonus('2.3',2);assert(has('eff_extra'));
 state=JSON.parse(cleanState);
 bonus('2.2',2);bonus('2.3',2);assert(!has('eff_extra'));bonus('2.2',0);assert(has('eff_extra'));
 console.log('PASS no-error growth 11/12 then 12/12, extras require three distinct completions, two skills and one independent');
 state=JSON.parse(snapshot);publicId='stu_F3b';
 assert.equal(rewardCode('eff_repair'),oldCodes.eff_repair);
 return snapshot;
}
const oldKeys=JSON.stringify(codes);
const snapshot=current(init+'const oldCodes='+oldKeys+';('+paths.toString()+')()');
const reloaded=boot(snapshot);
assert(!reloaded('issue'));assert(reloaded("state.route==='detective'&&solvedCases(state.detective)===24&&coreFinished()"));
const mixed=boot(raw);
mixed(init+`(()=>{
 assert.equal(milestones(events()).recovered,1);
 for(const s of core.slice(1,11))complete(available(s.id).find(a=>a.tags!=='X'&&!record(a.key)));
 assert.equal(milestones(events()).solid,10);assert(!awards(events()).some(a=>a.achievement==='eff_growth'));
 complete(available('3.4').find(a=>a.tags!=='X'&&!record(a.key)));
 assert.equal(milestones(events()).progressList[3].now,12);
 assert(awards(events()).some(a=>a.achievement==='eff_growth'));
 complete(available('1.1').find(a=>!record(a.key)));
 const result=milestones(events());
 assert.equal(result.recovered,0);assert.equal(result.solid,12);assert.equal(result.progressList[3].now,12);
})()`);
console.log('PASS v10 cold start, 11 consolidated + 1 recovered, no double count when consolidating the recovered skill');
const full=boot(raw);
full(init+'('+allRewards.toString()+')()');
full(`publicId='stu_F3b';for(const [id,code] of Object.entries(${oldKeys})){assert(code);assert.equal(rewardCode(id),code)}
 enterDesk(0);assert.equal(state.route,'detective');assert.equal(awards(events()).length,13);
 for(const v of ['1','0','6','8']){
   const f=state.detective.items[0];f.values[f.step]=v;detectiveCheck();
 }
 assert.equal(state.detective.items[0].step,4);
 assert.equal(awards(events()).length,13);assert.equal(rewardCode('eff_repair'),'${codes.eff_repair}');
`);
console.log('PASS ten existing codes unchanged, detective space remains playable at 13/13 without a new code or seal');
if(process.argv[3])fs.writeFileSync(process.argv[3],clean);
