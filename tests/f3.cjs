// node tests/f3.cjs <F2 HTML> [<Pokematicos rewardCodeUtils.js> <rewardCodeService.js>]
// All test IDs, classroom records and balances are synthetic. No network or SDK.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const {boot}=require('./f1.cjs');
const rows=require('../catalogo-pokematicos-logaritmos.json');
const [priorPath,utilsPath,servicePath]=process.argv.slice(2);
assert(priorPath,'Supply the F2 HTML to test the upgrade');
const old=fs.readFileSync(priorPath,'utf8').split('<script>')[1].split('</script>')[0];
const f2=boot(null,old);
const oracle=execFileSync('python',['-c',`
import json,subprocess
from f1 import solve
from fractions import Fraction
rows=json.loads(subprocess.check_output(['node','f1.cjs','catalogue']))
print(json.dumps({row['key']:[str(float(v)) if row['skill'][0]=='6' and isinstance(v,Fraction) else str(v)
                             for v in solve(row)] for row in rows if row['initial']}))
`],{cwd:__dirname,encoding:'utf8',maxBuffer:4e6});
function complete(a,help=0){
 const submit=()=>handlers.submit({preventDefault(){},target:node('form')});
   start(a,2);
   const r=current(),v=answers[a.key];r.help=help;
   for(const [i,end] of (a.steps||[]).entries()){
     const from=a.steps[i-1]||0;
     r.answers.splice(from,end-from,...v.slice(from,end));
     submit();assert.equal(r.step,i+1);
   }
   if(a.case){
     r.reflection.draft='Prueba de integración';submit();r.reflection.checks.fill(true);
   }else r.answers=v.slice();
   submit();assert(r.order);
 }
function profile(perfect=false){
 const submit=()=>handlers.submit({preventDefault(){},target:node('form')});
 if(!perfect){ start(available('1.1')[0],2);current().answers=['999'];submit();assert(current().error)}
 for(const s of core){
   const list=available(s.id).filter(a=>!a.source&&a.tags!=='X');
   const variants=s.id==='6.4'?topics6.slice(0,2):s.required;
   for(const v of variants)complete(list.find(a=>!record(a.key)&&a.variants.includes(v)));
   assert.equal(progress(s).level,2);
 }
 go('progress');assert.equal(awards(events()).length,perfect?8:10);assert.equal(count(core,2),23);
 return JSON.stringify(validate(JSON.parse(readSave())));
}
const init='const answers='+oracle+';'+complete.toString()+';'+profile.toString()+';';
const raw=f2(init+'profile()');
function allRewards(){
 assert.equal(awards(events()).length,11);
 assert(!awards(events()).some(x=>x.achievement==='eff_growth'));
 for(const s of core.slice(0,12))complete(available(s.id).find(a=>a.tags!=='X'&&!record(a.key)));
 for(const s of ['2.2','2.3','2.4'])complete(available(s).find(a=>a.tags==='X'));
 go('progress');assert.equal(awards(events()).length,13);
}
const testId='stu_Sample-02';
async function ui(){
 const click=action=>handlers.click({target:{hasAttribute:()=>false,closest:s=>s==='button'?{dataset:{action}}:null}});
 const enter=value=>{
   const el=node('#rewardId');el.value=value;el.setAttribute=(k,v)=>el[k]=v;
   dialog.onsubmit({target:{id:'rewardForm'},preventDefault(){}});
 };
 assert.equal(state.version,9);assert.equal(document.documentElement.lang,'es');
 assert.equal(awards(events()).length,13);
 assert.equal((main.innerHTML.match(/data-action="reward\//g)||[]).length,13);
 const before=JSON.stringify(state);
 click('reward/eff_first');assert(dialog.open&&dialog.innerHTML.includes('rewardForm'));
 for(const invalid of [' ','Name Surname','a@b.c','<x>','x'.repeat(129)]){
   enter(invalid);assert(!publicId&&node('#rewardError').textContent);assert(!rewardCode('eff_first'));
 }
 enter('  '+testId+'  ');
 assert.equal(publicId,testId);assert(dialog.innerHTML.includes('rewardValue'));
 const first=rewardCode('eff_first');
 assert(dialog.innerHTML.includes(first)&&!dialog.innerHTML.includes(testId));
 const input=node('#rewardValue');input.value=first;
 let selected=false,copied='';
 input.select=()=>{selected=true};
 await click('copyReward');assert(selected&&node('#rewardStatus').textContent.includes('Ctrl+C'));
 globalThis.navigator={clipboard:{writeText:async text=>{copied=text}}};
 await click('copyReward');assert.equal(copied,first);
 click('editReward');enter('stu_Other');assert.notEqual(rewardCode('eff_first'),first);
 click('closeReward');click('setPublicId');enter(testId);
 assert(!dialog.open&&rewardCode('eff_first')===first);
 const codes=achievementIds.map((id,i)=>({id,activity:rewardIds.get(id),code:rewardCode(id),name:tr(badges6[i][0])}));
 assert.equal(new Set(codes.map(c=>c.code)).size,13);
 for(const lang of ['es','en']){
   if(state.lang!==lang)click('language');
   for(const {id,code} of codes){
     click('reward/'+id);assert(dialog.open&&dialog.innerHTML.includes(code));
     assert(dialog.innerHTML.includes(lang==='es'?'Copiar código':'Copy code'));
     click('closeReward');
   }
 }
 click('language');assert.equal(JSON.stringify(state),before);
 assert(!readSave().includes(testId)&&!readSave().includes(first));
 click('forgetId');assert(!publicId&&!rewardCode('eff_first'));
 click('setPublicId');enter(testId);
 candidate=validate(JSON.parse(before));click('confirm');assert(!publicId&&JSON.stringify(state)===before);
 state=fresh();go('progress');click('setPublicId');enter(testId);
 assert(!main.innerHTML.includes('data-action="reward/'));
 for(const id of [...achievementIds,'invalid']){click('reward/'+id);assert(!dialog.open&&!rewardCode(id))}
 start(available('1.1')[0],2);current().answers=['3'];handlers.submit({target:node('form'),preventDefault(){}});
 go('progress');assert.equal((main.innerHTML.match(/data-action="reward\//g)||[]).length,1);
 assert.equal(rewardCode('eff_first'),first);
 return {codes,source:rewardSource};
}
async function checkPokematicos(codes){
 const utils=fs.readFileSync(utilsPath,'utf8').replace(/^export /gm,'');
 const service=fs.readFileSync(servicePath,'utf8').replace(/^import [\s\S]*?;$/gm,'').replace(/^export /gm,'');
 const db=new Map(),classId='DEMO',student='classes/DEMO/students/'+testId;
 db.set(student,{currentPoints:0,rewardsHistory:[],cards:[]});
 const stubs={console,doc:(_,k)=>k,serverTimestamp:()=>0,todayISODate:()=>'2026-12-16',
   round2:x=>Math.round(x*100)/100,computeEffectiveMultiplier:()=>1,
   getDoc:async k=>({exists:()=>db.has(k),data:()=>structuredClone(db.get(k))}),
   writeBatch:()=>{const ops=[];
     return {set:(k,v)=>ops.push(()=>db.set(k,v)),update:(k,v)=>ops.push(()=>Object.assign(db.get(k),v)),
       commit:async()=>ops.forEach(f=>f())};
   }};
 const functions=vm.runInNewContext(utils+'\n'+service+
   '\n;({generateRewardCode,decodeRewardCode,getStudentHash,bulkAddActivitiesToCatalogue,redeemRewardCode})',stubs);
 const {generateRewardCode,decodeRewardCode,getStudentHash,bulkAddActivitiesToCatalogue,redeemRewardCode}=functions;
 const redeem=(codeString,studentId=testId)=>redeemRewardCode({db,classId,studentId,codeString,allCards:[]});
 const first=codes[0].code;
 assert.match((await redeem(first)).message,/not registered/);
 assert.equal((await bulkAddActivitiesToCatalogue({db,classId,activities:rows})).count,13);
 const row=db.get('classes/DEMO/activityCatalogue/'+rows[0].sourceId+'_'+rows[0].activityId);
 row.isActive=false;assert.match((await redeem(first)).message,/no longer available/);row.isActive=true;
 assert.match((await redeem(first,'stu_Other')).message,/another student/);
 const broken=first.slice(0,-1)+(first.endsWith('0')?'1':'0');
 assert(!decodeRewardCode(broken).success);assert(!(await redeem(broken)).success);
 assert.equal(db.get(student).currentPoints,0);
 for(const [i,{activity,code}] of codes.entries()){
   const {sourceId,pointsAwarded}=rows[i];
   assert.equal(code,generateRewardCode(testId,sourceId,activity));
   const decoded=decodeRewardCode(code.toLowerCase().replaceAll('-',' '));
   assert(decoded.success&&decoded.version===1&&decoded.studentHash===getStudentHash(testId));
   assert.equal(decoded.sourceId,sourceId);assert.equal(decoded.activityId,activity);
   const result=await redeem(code);assert(result.success,result.message);
   assert.equal(result.achievement.pointsAwarded,pointsAwarded);
   assert.match((await redeem(code)).message,/already completed/);
 }
 assert.equal(db.get(student).rewardsHistory.length,13);
 assert.equal(db.get(student).currentPoints,rows.reduce((n,r)=>n+r.pointsAwarded,0));
 console.log('PASS Pokematicos generator + decoder 13/13, bulk import and redemptions in memory with x1 multiplier');
 console.log('PASS 13 duplicate attempts blocked, wrong student, missing entry, inactive activity, altered code');
 console.log('Simulated points',db.get(student).currentPoints);
}
module.exports={init,raw,allRewards};
if(require.main===module)(async()=>{
 const current=boot(raw);assert(!current('issue'));assert.equal(current('JSON.stringify(state)'),raw);
 current(init+'('+allRewards.toString()+')()');
 const {codes,source}=await current('const testId='+JSON.stringify(testId)+';('+ui.toString()+')()');
 assert.equal(rows.length,13);
 for(const [i,{activity,code,name}] of codes.entries()){
   assert.match(code,/^[A-Z0-9]{4}(-[A-Z0-9]{4}){6}$/);
   assert.equal(rows[i].sourceId,source);assert.equal(rows[i].activityId,activity);
   assert(rows[i].name.endsWith(name));assert(rows[i].isActive&&rows[i].rewardType==='points');
 }
 assert(!boot(raw)('publicId'));
 console.log('PASS F2 v9 profile (23 independent skills, ten achievements), identical progress, no ID on reload or import');
 console.log('PASS locked badges, first award, 13 codes ES/EN, ID changes, copy and manual fallback, catalogue');
 if(utilsPath&&servicePath)await checkPokematicos(codes);
 else console.log('SKIP Pokematicos interoperability: supply official utility and service paths');
})().catch(err=>{console.error(err);process.exitCode=1});
