// Offline audit of the actual inline script. UI and storage are test doubles.
// Run via python tests/f1.py, never against untrusted HTML.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const assert=require('node:assert/strict');
const source=fs.readFileSync(path.resolve(__dirname,'../logaritmosMYP5.html'),'utf8');
const script=source.split('<script>')[1].split('</script>')[0];
function doubles(raw=null){
 const handlers={},elements={};
 function node(id){
   return elements[id]??={id,innerHTML:'',value:'',classList:{toggle(){}},dataset:{},
     querySelector:s=>s==='[data-place]'||s==='[data-coordinate]'?null:node(s),
     querySelectorAll:()=>[],addEventListener:(k,fn)=>handlers[k]=fn,scrollIntoView(){},
     showModal(){this.open=true},close(){this.open=false},focus(){},hasAttribute:()=>false};
 }
 return {document:Object.assign(node('doc'),{body:node('body'),documentElement:{},activeElement:null}),
   localStorage:{getItem:k=>raw,setItem:(k,v)=>{assert.equal(k,'levelup.logarithms');raw=v}},
   addEventListener(){},scrollTo(){},handlers,node,readSave:()=>raw};
}
function boot(raw=null,code=script){
 const ctx=vm.createContext({console,assert,structuredClone,...doubles(raw)});
 vm.runInContext(code,ctx);
 return text=>vm.runInContext(text,ctx);
}
function catalogue(){
 const rows=[];
 for(const f of families.filter(f=>!f.legacy)){
   const space=+f.skill[0],initial=f.params.length;
   const reserve=[0,0,3,['expand','reduce','roots','fractions','simplify','repair'].includes(f.id.split('.')[1])?40:7][space]??(f.limit-2);
   for(let j=0;j<initial+reserve;j++){
     const a=j<initial?instance(f,f.params[j]):reserveInstance(f,j-initial+3);
     bank.set(a.key,a);
     if(!collect)continue;
     const r={step:2,answers:a.inputs.map(()=>''),selected:{},order:0};
     const prompt=a.prompt(a.params);
     const fields=a.layout?structuredFields(a,r,a.inputs.map(()=>'ok')):'';
     const graph=a.case?a.graphPair(r):a.visual?a.visual(r):'';
     rows.push({key:a.key,id:a.id,skill:a.skill,variant:a.variants[0],initial:j<initial,params:a.params,
       kind:a.kind,data:a.content,n:a.params,labels:a.inputs.map(f=>tr(f.label)),captions:a.inputs.map(f=>f.caption?.()),
       prompt,fields,instruction:space===4?a.instruction():'',graph,transfer:a.transfer,extra:a.tags==='X',
       gap:a.gap,model:a.case?a.model():'',readings:a.case?Object.fromEntries(a.inputs[6].options.map(([k,text])=>[text(),k])):null,
       options:space===5?Object.fromEntries((a.inputs[2]?.options||[]).map(([v,f])=>[f(),v])):null});
   }
 }
 return rows;
}
function audit(){
 const submit=()=>handlers.submit({preventDefault(){},target:node('form')});
 const reset=()=>{state=fresh();go('home')};

 for(const x of ['−1/2','-0.5','-0,5','-2/4','1 / -2'])assert.equal(rational(x).key,'-1/2');
 for(const x of ['','1/0','0,5.3','1/','Infinity','NaN','3+2','--3'])assert.equal(rational(x),null);
 assert.equal(rational('0.000000000001').key,'1/1000000000000');
 console.log('PASS rational equivalents, invalid input and exact small number');
 const stats={};
 for(const [key,values] of Object.entries(answers)){
   const a=bank.get(key),n=a.skill[0];
   const group=stats[n]??={questions:0,fields:0,accepted:0,wrong:0};
   group.questions++;group.fields+=values.length;
   assert.equal(a.inputs.length,values.length);
   for(const lang of ['es','en']){
     state.lang=lang;
     const result=assess(a,values);
     assert(correct(result),[lang,key,values,result].join(' • '));
     group.accepted++;
     a.inputs.forEach((f,i)=>{
       const bad=values.slice();
       if(f.options&&i===0&&a.labels)return; // alternative methods can be valid
       bad[i]=f.options?f.options.find(([v])=>v!==values[i])[0]:'-987654321';
       assert(!correct(assess(a,bad)),[key,i,bad[i]].join(' • '));
       group.wrong++;
     });
   }
 }
 console.log('Six spaces',JSON.stringify(stats));
 const diag=new Set();
 for(const a of bank.values()){
   if(!answers[a.key]||a.source)continue;
   const good=answers[a.key];
   for(const [i,f] of a.inputs.entries()){
     const alternatives=f.options?f.options.map(([key])=>key):
       ['0','1','-1','2','-2','3','-3','0.75','28','80','-8','999','1.9031',...good];
     for(const value of alternatives){
       if(value===good[i])continue;
       const ans=good.slice();ans[i]=value;
       for(const code of assess(a,ans))if(/^E\d\d$/.test(code))diag.add(code);
     }
   }
 }
 console.log('Diagnostics',diag.size,'missing',Object.keys(messages).filter(k=>/^E\d\d$/.test(k)&&!diag.has(k)));
 assert.equal(diag.size,32);
 for(const lang of ['es','en']){
   state.lang=lang;
   for(const c of diag)assert(tr(messages[c])?.length>5,c);
 }
 for(const lang of ['es','en'])for(const page of routes){
   reset();state.lang=lang;go(page);validate(structuredClone(state));
   assert(!/NaN|undefined|\[object Object\]/.test(main.innerHTML),page);
 }
 console.log('Static routes ES+EN',routes.length*2);

 reset();
 function finish(a,help=0){
   start(a,2);const r=current(),v=answers[a.key];r.help=help;
   for(const [i,end] of (a.steps||[]).entries()){
     const from=a.steps[i-1]||0;
     r.answers.splice(from,end-from,...v.slice(from,end));
     submit();assert.equal(r.step,i+1,a.key);
   }
   if(a.case){
     assert(!r.order);r.reflection.draft='Modelo de prueba';submit();
     assert(!r.order&&r.reflection.seen);r.reflection.checks.fill(true);
   }else r.answers=v.slice();
   submit();assert(r.order,a.key);
 }
 for(const s of core){
   const list=available(s.id).filter(a=>!a.source&&a.tags!=='X');
   const variants=s.id==='6.4'?topics6.slice(0,2):s.required;
   for(const v of variants)finish(list.find(a=>a.variants.includes(v)));
   assert.equal(progress(s).level,2,s.id);
   finish(s.id==='6.4'?list.find(a=>a.variants.includes(topics6[2])):list.find(a=>!record(a.key)));
   assert.equal(progress(s).level,3,s.id);
   state=validate(structuredClone(state));
 }
 assert.equal(count(core,3),23);
 assert.equal(awards(events()).filter(a=>a.achievement.startsWith('master_')).length,7);
 assert.equal(progress(skills['4.3']).level,0);
 for(const id of ['eff_first','eff_explorer','eff_curious'])assert(awards(events()).some(a=>a.achievement===id));
 console.log('Full core',state.records.length,'completed, 23 consolidated, all seven seals, no extras');
 for(const s of all.filter(s=>s.tags==='X'||extraVariants[s.id])){
   const list=available(s.id).filter(a=>!a.source&&a.tags==='X');
   for(const a of list)finish(a);
   assert.equal(progress(s,true).level,3,s.id);
 }
 state=validate(structuredClone(state));
 console.log('Extra tracks completed, total records',state.records.length);
}
// Observations document the I6 baseline. The status is not a regression assertion.
function scenarios(){
 const click=action=>handlers.click({target:{hasAttribute:()=>false,closest:s=>s==='button'?{dataset:{action}}:null}});
 const submit=()=>handlers.submit({preventDefault(){},target:node('form')});
 const reset=()=>{state=fresh();go('home')};
 const task=(v,i=0)=>available(v.slice(0,3)).filter(a=>a.variants.includes(v))[i];
 const finish=a=>{start(a,2);current().answers=answers[a.key].slice();submit();assert(current().order)};
 const seal=p=>{state.prep.draft=p;go('mock');click('submitMock');click('seal');state=validate(structuredClone(state))};
 const observe=(id,found,...details)=>console.log('F1-'+id,found?'REPRODUCED':'NOT REPRODUCED',...details);
 reset();
 for(const help of [0,1,2,3]){
   reset();
   const a=task('1.1.positive');start(a,2);
   for(let i=0;i<help;i++)click('help');
   state=validate(JSON.parse(readSave()));
   assert.equal(current().help,help);
   current().answers=answers[a.key].slice();submit();
   assert.equal(events()[0].independent,help<2);
 }
 reset();
 start(task('1.1.positive'),2);
 for(const bad of ['','1/0','3+2']){
   current().answers=[bad];submit();assert(!current().error&&!current().order);
 }
 current().answers=['999'];submit();assert(current().error);
 current().answers=['3'];submit();assert(current().order&&!events()[0].independent);
 finish(task('1.1.positive',1));
 assert(awards(events()).some(a=>a.achievement==='eff_repair'));
 console.log('PASS persisted help levels, invalid input, supported correction, independent repair');
 reset();
 const draft=newPaper();state.prep.draft=draft;go('mock');click('exam');click('home');
 const direct=choose('1.3',2,null,'1.3.logExp');
 start(direct,2);click('help');click('help');click('help');
 assert.equal(current().help,3);assert(!current().order);
 const key=paperItems(draft)[10].key;
 draft.answers[10]=['3','9','x'];seal(draft);
 observe('01',practiceKey(direct)===key&&events().some(e=>e.key===key&&e.independent),direct.key,key,paperReport(draft).total);
 reset();
 finish(task('3.4.known'));finish(task('3.4.repair'));
 const p=newPaper();p.answers[6]=['split','3','2','5'];p.answers[7]=['merge','10','1000','3'];p.answers[8]=['divide','3','9','2'];
 const before=progress(skills['3.4']).level;
 seal(p);
 const after=progress(skills['3.4']).level;
 observe('02',before===1&&after===3,before,'->',after,paperReport(p).total);
 reset();
 const a=task('1.4.base');
 start(a,2);click('skill/1.4');
 const hint=main.innerHTML.includes('Base inválida · '+a.prompt(a.params));
 click('work/'+a.key);current().answers=['base'];submit();
 observe('03',hint&&events()[0]?.independent,a.key);
 reset();
 const original=newPaper();original.answers[10]=['3','9','x'];seal(original);
 const q=paperItems(original)[10];
 const next=choose('1.3',2,null,'1.3.logExp');
 finish(next);
 const credits=events().filter(e=>e.skill==='1.3').map(e=>e.independent);
 observe('04',q.key===next.key&&credits[1]===false&&feedback(current(),['ok','ok','ok']).includes('Evidencia independiente registrada'),credits,progress(skills['1.3']).independent);
 reset();
 start(task('1.1.positive'),2);current().answers=['999'];submit();
 const old=structuredClone(state);old.version=7;delete old.prep;
 state=validate(old);
 assert(timeline().pending.has('1.1.positive'));
 beginRun('review','exam',5);
 const freshKey=current().key;
 current().answers=answers[freshKey].slice();submit();assert(current().order);
 observe('05',timeline().pending.has('1.1.positive')&&!awards(events()).some(a=>a.achievement==='eff_repair'),freshKey,Array.from(timeline().pending));
 for(const [kind,count,signature] of [['fraction',10,'82=64→6412=64=8'],['positive',14,'62=6·6=36'],['zero',11,'120=1212=1']]){
   reset();
   for(let i=1;i<=count;i++){
     const a=choose('1.1',0,null,'1.1.'+kind);start(a,0);
     if(i<count){click('help');click('help');click('help');continue}
     const theory=a.theory(a.params).replace(/<[^>]*>|\s/g,'');
     observe('06',theory.includes(signature)&&a.params[0]===({fraction:64,positive:6,zero:12})[kind],kind,count,a.params,theory.slice(-22));
   }
 }
 reset();
 beginRun('review','exam',5);const first=current();click('help');click('help');click('help');
 const offered=main.innerHTML.includes('data-action="similar"');
 click('next');const from=bank.get(first.key).variants[0],to=bank.get(current().key).variants[0];
 observe('07',!offered&&from!==to,'analogous option',offered,from,'->',to);
 reset();
 const variant='2.3.ten',tags=task(variant).tags;
 observe('08',reviewPlan('review','exam',10).includes(variant)&&!tags.includes('E'),variant,tags);
 reset();go('tools');
 observe('09',!main.innerHTML.includes('id="calcA"'),'Tools actions',Array.from(main.innerHTML.matchAll(/data-action="([^"]+)"/g),m=>m[1]));
 reset();beginRun('global','core',6);
 for(let i=0;i<5;i++){click('help');click('help');click('help');click('next')}
 const last=bank.get(current().key);
 observe('10',!last.transfer&&main.innerHTML.includes('Demostrar lo que sabes · Autónoma'),last.id,last.params,last.transfer);
}

if(require.main!==module)module.exports={boot,script,doubles};
else if(process.argv[2]==='views'){
 boot()(`for(const lang of ['es','en'])for(const a of bank.values())if(!a.legacy){
   state=fresh();state.lang=lang;start(a,0);
   console.log(JSON.stringify([lang,a.key,main.innerHTML]));
 }`);
}else{
 const run=boot(),collect=process.argv[2]==='catalogue';
 const rows=run('const collect='+collect+';('+catalogue.toString()+')()');
 if(collect)process.stdout.write(JSON.stringify(rows));
 else{
   const data=JSON.parse(fs.readFileSync(0,'utf8'));
   run('const answers='+JSON.stringify(data)+';('+audit.toString()+')()');
   const live=boot();live('const answers='+JSON.stringify(data)+';('+scenarios.toString()+')()');
   boot('{')("assert.equal(issue,'corrupt');go('progress');assert.equal(readSave(),'{')");
   boot()("localStorage.setItem(STORAGE,'second tab');go('progress');assert.equal(issue,'conflict');assert.equal(readSave(),'second tab')");
   boot()("localStorage.setItem=()=>{throw Error('quota')};go('home');assert.equal(issue,'storage')");
   console.log('PASS simulated corruption, conflicting write and quota');
 }
}
