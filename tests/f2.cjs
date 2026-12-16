// Run with Node 20+ and the original I6 HTML as the first argument.
// The --jsc option emits the same checks for standalone JavaScriptCore.
const fs=require('node:fs'),assert=require('node:assert/strict');
const {boot,script,doubles}=require('./f1.cjs');
function regression(){
 const click=action=>handlers.click({target:{hasAttribute:()=>false,closest:s=>s==='button'?{dataset:{action}}:null}});
 const submit=()=>handlers.submit({preventDefault(){},target:node('form')});
 const reset=()=>{state=fresh();go('home')};
 const restore=()=>{state=validate(JSON.parse(readSave()));render()};
 const find=(v,n=0)=>available(v.slice(0,3)).filter(a=>a.variants.includes(v))[n];
 const fill=values=>{current().answers=values;submit();assert(current().order)};
 const finish=(v,values,n=0)=>{start(find(v,n),2);fill(values)};
 const seal=()=>{go('mock');click('submitMock');click('seal');restore()};
 const hints=(n=3)=>{for(let i=0;i<n;i++)click('help')};
 const pass=id=>console.log('PASS F2-'+id);
 const reject=copy=>{let rejected=false;try{validate(copy)}catch{rejected=true}assert(rejected)};
 const copy=()=>JSON.parse(JSON.stringify(state));
 const conversion=['3','9','x'];
 for(const h of [0,1,2,3,'error','other']){
   reset();click('newMock');click('exam');click('home');
   const a=find('1.3.logExp',h==='other'?1:0);
   start(a,2);
   if(h==='error'){current().answers=['4','9','x'];submit();assert(current().error)}
   else hints(h==='other'?3:h);
   restore();state.prep.draft.answers[10]=conversion.slice();seal();
   const p=state.prep.history[0],blocked=[2,3,'error'].includes(h);
   assert.equal(paperReport(p).total,0.5);
   assert.equal(events()[0].independent,!blocked);
   assert.equal(p.assisted.includes(10),blocked);
   for(const malformed of [[15],[10,10],[2],['10'],false]){
     const bad=copy();bad.prep.history[0].assisted=malformed;reject(bad);
   }
   if(h===0){
     start(a,2);hints();restore();
     assert(events()[0].independent);
   }
 }
 pass('01 points, hint chronology, wrong answer, different data and invalid imports');
 reset();
 finish('3.4.known',['2','3','1','1.9030']);
 finish('3.4.repair',['1','product','mul','·','3/1','1/2']);
 const level=()=>progress(skills['3.4']).level;
 assert.equal(level(),1);
 click('newMock');
 const p=state.prep.draft;
 p.answers[6]=['split','3','2','5'];p.answers[7]=['merge','10','1000','3'];p.answers[8]=['divide','3','9','2'];
 seal();assert.equal(level(),2);assert.equal(paperReport(state.prep.history[0]).total,1.5);
 const next=choose('3.4',2,null,'3.4.separate');
 start(next,2);fill(next.inputs.map(f=>String(f.expected)));restore();assert.equal(level(),3);
 const rows=events().filter(e=>e.skill==='3.4');
 assert.equal(mastery(skills['3.4'].required,rows.slice(0,4).concat({...rows[4],paper:2})).level,3);
 pass('02 one promotion per delivery, subsequent proof consolidates');
 for(const lang of ['es','en'])for(const v of ['1.4.base','1.4.arg']){
   reset();state.lang=lang;
   const a=find(v);start(a,2);click('skill/1.4');
   const listing=main.innerHTML.split('class="stack reviews"')[1].split('</div>')[0];
   assert(listing.includes(a.prompt(a.params))&&!/Base inválida|Argumento inválido|Invalid base|Invalid argument/.test(listing));
   assert(!main.innerHTML.includes('value="1.4.arg"'));
   click('work/'+a.key);fill([v.split('.')[2]]);
   assert(events()[0].independent);
   assert.notEqual(choose('1.4',2,null,'1.4.base').variants[0],v);
 }
 pass('03 neutral draft and mixed classification ES/EN');
 reset();click('newMock');state.prep.draft.answers[10]=conversion.slice();seal();
 const original=find('1.3.logExp');
 assert.notEqual(choose('1.3',2,null,'1.3.logExp').key,original.key);
 start(original,2);fill(conversion.slice());restore();
 assert.equal(progress(skills['1.3']).independent,1);
 assert(main.innerHTML.includes('Ya habías visto estos datos'));
 click('language');assert(main.innerHTML.includes('You had already seen'));
 pass('04 unseen practice and accurate repeated-work message');
 for(const version of [7,8]){
   reset();start(find('1.1.positive'),2);current().answers=['999'];submit();
   const legacy=copy();legacy.version=version;
   if(version===7)delete legacy.prep;else legacy.prep.misses=[];
   state=validate(legacy);
   assert.equal(state.prep.misses.length,1);beginRun('review','exam',5);
   assert.equal(current().key,'exponent:2/1:32/1:');fill(['5']);restore();
   assert(!timeline().pending.has('1.1.positive'));
   assert.equal(awards(events()).filter(a=>a.achievement==='eff_repair').length,1);
 }
 pass('05 old unfinished errors repaired once after v7/v8 migration');
 for(const lang of ['es','en'])for(const [v,x,y] of [['fraction',64,49],['positive',6,5],['zero',12,11]]){
   reset();state.lang=lang;
   const f=families.find(f=>f.variants[0]==='1.1.'+v);
   const a=reserveInstance(f,{fraction:8,positive:10,zero:12}[v]);
   const text=a.theory(a.params);
   assert.equal(a.params[0],x);
   assert(!text.includes('<mn>'+x+'</mn>')&&text.includes('<mn>'+y+'</mn>'));
 }
 pass('06 distinct worked examples on all three reserve collisions');
 reset();beginRun('review','exam',5);
 for(let i=0;i<5;i++){
   const k=current().key;
   hints();assert(main.innerHTML.includes('data-action="similar"'));click('similar');
   const other=current().key;
   assert.notEqual(practiceKey(bank.get(other)),practiceKey(bank.get(k)));
   assert.equal(bank.get(k).variants[0],bank.get(other).variants[0]);
   assert.equal(state.prep.run.keys.length,i+1);assert.equal(state.prep.run.plan.length,5);
   click('exam');restore();click('resumeRun');assert.equal(current().key,other);
   assert.equal(record(k).help,3);assert.equal(current().help,0);
   hints();click('next');
 }
 assert(!state.prep.run);assert.equal(events().length,0);
 pass('07 optional analogous retries including final slot and resume');
 reset();beginRun('review','exam',10);
 let decimal=false;
 for(let i=0;i<10;i++){
   const a=bank.get(current().key);
   assert(a.tags.includes('E')&&main.innerHTML.includes('Examen'));
   if(a.id==='precision.ten')decimal=true;
   hints();click('next');
 }
 assert(decimal);assert(!find('2.3.tenRoot').tags.includes('E'));
 const ten=families.find(f=>f.id==='precision.ten');
 assert(!reserveInstance(ten,12).tags.includes('E'));
 pass('08 ten exam activities labelled, advanced decimal powers excluded');
 reset();go('tools');
 const calculateTest=(i,x,y)=>{
   for(const [j,value] of [x,y].entries()){
     const target=node(j?'#calcB':'#calcA');target.dataset.calc=String(j);target.value=value;
     handlers.input({target});
   }
   click('calc/'+i);return node('#calculation').textContent;
 };
 assert(main.innerHTML.includes('id="calcA"'));
 for(const [i,x,y,answer] of [[0,'100','',2],[1,'e','',1],[2,'2','3',8],[3,'8','2',3],[4,'8','2',3],[0,'1e-4','',-4]])
   assert.equal(Number(calculateTest(i,x,y)),answer);
 assert(calculateTest(3,'10','1').includes('dominio'));
 assert(!state.records.length);click('newMock');assert(!main.innerHTML.includes('id="calcA"'));
 click('exam');go('tools');assert(!main.innerHTML.includes('id="calcA"'));
 reset();start(find('2.1.positive'),2);assert(!main.innerHTML.includes('id="calcA"'));
 pass('09 calculator operations, domain and exam restrictions');
 reset();beginRun('global','core',6);
 for(let i=0;i<5;i++){hints();click('next')}
 assert(bank.get(current().key).transfer&&main.innerHTML.includes('Transferencia'));
 hints();click('similar');assert(bank.get(current().key).transfer);restore();
 pass('10 transfer and fresh transfer in global challenge');
 reset();go('exam');
 // Simulate the replacement of the three controls by innerHTML on each render.
 const renderOriginal=render;
 render=()=>{renderOriginal();node('#scope6').value='exam';node('#count6').value='5';node('#extra6').checked=false};
 node('#scope6').value='plus';node('#count6').value='10';node('#extra6').checked=true;
 for(let i=0;i<2;i++){
   click('language');
   assert.equal(node('#scope6').value,'plus');assert.equal(node('#count6').value,'10');assert(node('#extra6').checked);
 }
 render=renderOriginal;click('startReview');
 assert.equal(state.prep.run.scope,'plus');assert.equal(state.prep.run.plan.length,10);
 pass('11 selection retained through ES/EN/ES');
 const luminance=hex=>hex.match(/../g).reduce((sum,c,i)=>{
   const x=parseInt(c,16)/255;
   return sum+[.2126,.7152,.0722][i]*(x<=.04045?x/12.92:((x+.055)/1.055)**2.4);
 },0);
 for(const bg of ['ffffff','f4f0ff']){
   const ratio=(luminance(bg)+.05)/(luminance(border)+.05);
   assert(ratio>=3);pass('12 border on #'+bg+' = '+ratio.toFixed(2));
 }
}
const html=fs.readFileSync(require('node:path').join(__dirname,'../logaritmosMYP5.html'),'utf8');
const colors=['input,select','.world textarea','.paper6 textarea'].map(selector=>html.split('\n'+selector+'{')[1].match(/border:[^;]+#([\da-f]{6})/)[1]);
assert.equal(new Set(colors).size,1);
const tests='const border='+JSON.stringify(colors[0])+';('+regression.toString()+')()';
if(process.argv[2]==='--jsc'){
 process.stdout.write('Object.assign(globalThis,('+doubles.toString()+')());\n'+script+'\n'+tests);
}else{
 boot()(tests);
 if(process.argv[2]){
   const old=fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0];
   const raw=boot(null,old)(`(()=>{
     const p=newPaper();p.answers[10]=['3','9','x'];state.prep.draft=p;submitPaper();
     state.prep.draft=newPaper();state.prep.draft.answers[0][1]='2/';
     beginRun('review','exam',5);current().answers=['999'];handlers.submit({preventDefault(){},target:node('form')});
     return JSON.stringify(state);
   })()`);
   const prior=JSON.parse(raw);assert.equal(prior.version,8);
   const migrated=boot(raw);assert(!migrated('issue'));
   prior.version=9;prior.prep.history[0].assisted=[];
   assert.deepEqual(JSON.parse(migrated('JSON.stringify(state)')),prior);
   assert.equal(migrated('paperReport(state.prep.history[0]).total'),.5);
   console.log('PASS authentic I6 migration including history, partial paper, active session and error');
 }
}
