// Run with Node 20+. Execute the distributed script, with small DOM and storage
// doubles for event dispatch. This suite does not measure layout or browser focus.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const assert=require('node:assert/strict');
const html=fs.readFileSync(path.resolve(__dirname,'../logaritmosMYP5.html'),'utf8');
assert(!/<(?:script|img|link)\b[^>]+(?:src|href)=|\bfetch\(|XMLHttpRequest/.test(html));
const script=html.split('<script>')[1].split('</script>')[0];
function boot(raw=null,code=script){
 const handlers={},elements={};
 function node(id){
   return elements[id]??={id,innerHTML:'',value:'',classList:{toggle(){}},dataset:{},
     querySelector:s=>s==='[data-place]'||s==='[data-coordinate]'?null:node(s),
     querySelectorAll:()=>[],addEventListener:(k,fn)=>handlers[k]=fn,scrollIntoView(){},
     showModal(){this.open=true},close(){this.open=false},focus(){},hasAttribute:()=>false};
 }
 const ctx=vm.createContext({console,assert,structuredClone,document:Object.assign(node('doc'),{body:node('body'),documentElement:{},activeElement:null}),
   localStorage:{getItem:k=>raw,setItem:(k,v)=>{assert.equal(k,'levelup.logarithms');raw=v}},
   addEventListener(){},scrollTo(){},handlers,node,readSave:()=>raw});
 vm.runInContext(code,ctx);
 return text=>vm.runInContext(text,ctx);
}
function exercise(){
 const check=assert.ok;
 const sameJSON=(a,b)=>assert.equal(JSON.stringify(a),JSON.stringify(b));
 const click=action=>handlers.click({target:{hasAttribute:()=>false,closest:s=>s==='button'?{dataset:{action}}:null}});
 const input=(j,value)=>handlers.input({target:{value,dataset:{paper:String(j)}}});
 const submit=()=>handlers.submit({preventDefault(){},target:node('form')});
 const copy=()=>JSON.parse(JSON.stringify(state));
 const restore=()=>{const old=copy();state=validate(JSON.parse(readSave()));sameJSON(old,state);render()};
 const expectFail=change=>{
   const s=copy(),before=JSON.stringify(state);change(s);
   assert.throws(()=>validate(s));assert.equal(JSON.stringify(state),before);
 };
 const number=x=>{const [a,b=1]=String(x).split('/').map(Number);return a/b};
 const logValue=(b,x)=>Math.log(number(x))/Math.log(number(b));
 const exact=x=>String(Math.round(x*2)/2);
 function oracle({i,values:v}){
   if(i<6)return ['power',exact(logValue(v[0],v[1]))];
   if(i<10){
     const [a,x,b,y,minus]=v;
     const l=logValue(a,x),r=logValue(b,y),result=exact(l+(minus?-r:r));
     if(a!==b)return ['split',exact(l),exact(r),result];
     const target=minus?number(x)/number(y):number(x)*number(y);
     return [minus?'divide':'merge',String(a),String(Math.round(target)),result];
   }
   if(i<13)return [...v.map(String),...(i===11?['base']:[])];
   if(i===13)return [-1,0,1].flatMap(k=>[k<0?'1/'+v[0]:String(v[0]**k),String(v[1]**(v[2]-k))]);
   return [(10*Math.log10(2)).toFixed(2),String(v[0]*2),String(10**(v[0]/10)),'factor','<b>Mi argumento</b>'];
 }
 const solved=()=>{const p=newPaper();p.answers=paperItems(p).map(oracle);return p};
 const complete=p=>{state.prep.draft=p;go('mock');click('submitMock');click('seal')};
 for(const lang of ['es','en']){
   state=fresh();state.lang=lang;
   for(let i=0;i<15;i++){
     const keys=new Set();
     for(let n=0;n<paperPeriods[i];n++){
       const q=paperItem(i,n),good=oracle(q),grade=ans=>gradeItem(q,ans);
       check(!keys.has(q.key),q.key);keys.add(q.key);
       assert.equal(grade(good).score,[.5,.5,.5,1.5,2][sectionOf(i)],q.key);
       assert.equal(grade(good.map(()=>'' )).score,0);
       assert.equal(grade(good.map(()=>'1/0')).score,0);
       if(i<10){
         assert.equal(grade([...good.slice(0,-1),'']).score,.25);
         assert.equal(grade(good.map((x,j)=>j===good.length-1?x:'')).score,.25);
       }
       if(i<6){
         const options=stepsPaper(q);
         check(options.length>=3&&options.some(([k])=>k==='reverse'));
         assert.equal(grade(['reverse',good[1].replace('-','−').replace('.',',')]).score,.5);
         assert.equal(grade([options.find(([k])=>!['power','reverse'].includes(k))[0],good[1]]).score,.25);
       }
       if(i===8||i===9){
         const [b,x,c,y]=q.values;
         assert.equal(grade(['split',exact(logValue(b,x)),exact(logValue(c,y)),good[3]]).score,.5);
       }
       if(i===11)assert.equal(grade([...good.slice(0,3),'pos']).score,0);
       if(i===13){
         assert.equal(grade([...good.slice(0,4),'2/2',good[3]+',0']).score,1);
         assert.equal(grade(['-1','1','0','1',...good.slice(4)]).score,.5);
       }
       if(i===14)for(let k=0;k<4;k++)assert.equal(grade(good.map((x,j)=>j===k?'':x)).score,1.5);
       const draft=state.prep.draft=newPaper();draft.index=i;draft.seeds[i]=n;draft.answers[i]=good;
       const view=mockPage();check(!/undefined|NaN|data-action="help"|id="calcA"|class="good"/.test(view),q.key);
       validate(copy());
     }
   }
   console.log('PASS',lang,paperPeriods.reduce((a,b)=>a+b),'variants, independent oracle, alternatives, blanks, partial scores, duplicates');
 }
 state=fresh();click('exam');check(!main.innerHTML.includes(pending()));click('newMock');
 check(!header().includes('data-action="tools"'));input(0,'power');input(1,'3/');click('question/11');input(0,'x');
 click('language');restore();assert.equal(state.prep.draft.index,11);assert.equal(state.lang,'en');
 click('question/0');sameJSON(state.prep.draft.answers[0],['power','3/']);
 click('clearQuestion');click('exam');click('home');check(main.innerHTML.includes('data-action="mock"'));click('mock');
 click('submitMock');click('cancel');check(state.prep.draft);assert.equal(events().length,0);
 expectFail(s=>s.prep.draft.seeds[3]=300);
 expectFail(s=>s.prep.draft.answers[0][0]='evil');
 expectFail(s=>s.prep.draft.answers[4]=[]);
 expectFail(s=>s.prep.draft.index=-1);
 click('submitMock');click('seal');restore();assert.equal(events().length,0);
 assert.equal(paperReport(state.prep.history[0]).total,0);
 console.log('PASS navigation, draft, ES/EN, response clearing, cancel, blank submission and malformed imports');
 state=fresh();
 const perfect=solved();complete(perfect);
 sameJSON(paperReport(perfect).totals,[3,2,1.5,1.5,2]);assert.equal(events().length,15);
 check(!main.innerHTML.includes('<b>Mi argumento</b>')&&main.innerHTML.includes('&lt;b>Mi argumento'));
 const original=JSON.stringify(state.prep.history[0].answers);
 handlers.input({target:{id:'reviewNote',dataset:{},value:'<b>review</b>'}});
 handlers.input({target:{id:'selfCheck',dataset:{},checked:true}});
 click('language');restore();click('exam');click('report/0');
 check(main.innerHTML.includes('&lt;b>review'));assert.equal(JSON.stringify(state.prep.history[0].answers),original);
 check(progress(skills['1.3']).covered.size===3&&!progress(skills['4.1']).level);
 check(progress(skills['4.4']).covered.has('4.4.different')&&!progress(skills['4.4']).covered.has('4.4.same'));
 check(!progress(skills['3.2']).level&&progress(skills['6.1']).covered.has('6.1.double'));
 complete(structuredClone(perfect));assert.equal(events().length,15);restore();
 expectFail(s=>s.prep.history[0].score=10);
 expectFail(s=>s.prep.history[0].review.checked='true');
 expectFail(s=>s.prep.history[0].after=1);
 expectFail(s=>s.route='report/300');
 console.log('PASS exact 10, original submission, reflection, coverage by skill and duplicate suppression');
 state=fresh();const imperfect=solved();imperfect.answers[0][1]='999';imperfect.answers[13].fill('');
 complete(imperfect);assert.equal(paperReport(imperfect).total,8.25);
 assert.equal(events().length,13);assert.equal(reviewPlan('review','exam',5)[0],'2.1.positive');
 click('weak/2.1.positive');check(current()&&practiceKey(bank.get(current().key))!==paperItems(imperfect)[0].key);
 restore();assert.equal(state.prep.history.length,1);
 for(const scope of ['exam','core','plus'])for(let n=5;n<=10;n++){
   const list=reviewPlan('review',scope,n);assert.equal(list.length,n);
   const chosen=list.map(v=>families.find(f=>f.variants[0]===v&&!f.legacy));
   if(scope==='exam')check(chosen.every(f=>f.tags.includes('E')));
   assert.equal(chosen.some(f=>f.tags==='X'),scope==='plus');
 }
 console.log('PASS partial 8.25, targeted practice, priority, scope and length 5–10');
 for(const scope of ['core','plus']){
   state=fresh();const length=scope==='plus'?7:6;
   beginRun('global',scope,length);const run=state.prep.run;
   assert.equal(run.plan.length,length);
   expectFail(s=>s.prep.run.keys[0]='invalid');
   expectFail(s=>s.prep.run.plan[2]='1.2.parts');
   for(let n=0;n<length;n++){
     const r=current(),a=bank.get(r.key);check(n===6?a.tags==='X':challengeGroups[n].includes(a.skill));
     click('help');click('help');click('help');restore();click('exam');click('resumeRun');assert.equal(current().help,3);click('next');
   }
   assert.equal(state.prep.run,null);assert.equal(events().length,0);assert.equal(awards(events()).length,0);
 }
 console.log('PASS global challenge, optional extra, resume, hints without credit, end session');
 state=fresh();beginRun('review','exam',5);
 const active=current();active.answers=['100'];submit();check(active.error);restore();
 current().answers=['3'];submit();check(current().order);check(!events()[0].independent);
 click('finishRun');check(!state.prep.run);restore();
 beginRun('review','exam',5);const freshA=bank.get(current().key);assert.equal(freshA.variants[0],'1.1.positive');
 current().answers=[String(freshA.params[2])];submit();check(events().at(-1).independent);
 check(awards(events()).some(a=>a.achievement==='eff_repair'));
 expectFail(s=>s.prep.misses[0][1]=100);
 click('finishRun');restore();complete(solved());restore();
 const next=available('1.1').find(a=>a.id==='power.positive'&&!record(a.key));
 start(next,2);current().answers=[String(next.params[2])];submit();restore();
 assert.equal(current().order,3);check(events().length>3);
 console.log('PASS real error, successful repair, second session, chronology and contiguous practice orders');
 state=fresh();
 const simulated=core.flatMap(s=>(s.id==='6.4'?topics6.slice(0,2):s.required).map((v,i)=>({key:v+':test',skill:s.id,variants:[v],extra:false,independent:true,complete:true})));
 const earned=awards(simulated).map(a=>a.achievement);
 for(const id of ['eff_first','eff_explorer','eff_curious',...achievementIds.filter(id=>id.startsWith('master_'))])check(earned.includes(id),id);
 check(!awards(simulated.filter(e=>e.skill!=='6.4')).some(a=>a.achievement==='master_all'));
 const sample=simulated.filter(e=>e.skill==='1.3');
 assert.equal(mastery(skills['1.3'].required,sample).level,2);
 assert.equal(mastery(skills['1.3'].required,[...sample,sample[0]]).level,2);
 assert.equal(mastery(skills['1.3'].required,[...sample,{...sample[0],key:'later'}]).level,3);
 console.log('PASS simulated 23 core skills, 6.4, badges, independence, consolidation and no extra required');
 state=fresh();click('newMock');input(1,'2/');click('question/13');input(0,'−1/2');save();
}
const run=boot();run('('+exercise.toString()+')()');
const again=boot(run('readSave()'));
assert(again("!issue&&state.route==='mock'&&state.prep.draft.answers[13][0]==='−1/2'"));
console.log('PASS cold start with a pending exam');
if(process.argv[2]){
 const prior=fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0];
 const v7=boot(null,prior);
 const original=v7(`(()=>{
   state=fresh();state.lang='en';state.large=true;
   const tasks=[...available('1.1'),...available('6.4').slice(0,22),available('6.1')[0]];
   for(const a of tasks){
     start(a,1);const r=current();
     if(a.skill==='1.1'){
       r.answers=[String(a.params[2])];r.checked=true;r.order=events().length+1;
       if(r.order===1)r.error=true;
     }else{r.help=2;r.open=true}
   }
   current().answers[1]='3,';
   validate(structuredClone(state));
   return JSON.stringify([state,events()]);
 })()`);
 const [old,rows]=JSON.parse(original);assert.equal(old.version,7);assert.equal(old.records.length,72);
 const now=boot(JSON.stringify(old));
 assert(!now('issue'));assert.deepEqual(JSON.parse(now('JSON.stringify(state)')),{...old,version:9,prep:{draft:null,history:[],run:null,misses:[]}});
 assert.deepEqual(JSON.parse(now('JSON.stringify(events())')),rows);
 assert(!now("awards(events()).some(a=>a.achievement==='eff_growth')"));
 assert(now("progress(skills['1.1']).level===3&&current().answers[1]==='3,'"));
 console.log('PASS I5 v7 → v9, generated 72-record profile, 49 results, 23 drafts, settings, mastery, below growth threshold');
}
boot()(`(()=>{
 const used=new Set();
 for(let n=0;n<8;n++){
   const p=newPaper();
   for(const q of paperItems(p)){
     assert(!used.has(q.key));used.add(q.key);
   }
   state.prep.history.push({assisted:[],after:0,review:{note:'',checked:false},answers:p.answers,seeds:p.seeds});
 }
 assert.equal(used.size,120);
 assert.equal(events().length,0);
 assert.equal(timeline().pending.size,0);
 validate(structuredClone(state));
 console.log('PASS 8 consecutive papers with 120 unique questions, blank answers give no evidence or error awards');
})()`);
