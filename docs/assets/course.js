const checks=[...document.querySelectorAll("[data-progress]")];const key="ai-school-full-v1";function getSaved(){try{const stored=localStorage.getItem(key);if(stored)return JSON.parse(stored);return [...JSON.parse(localStorage.getItem("ai-course-part2-v1")||"[]"),...JSON.parse(localStorage.getItem("course-progress-v1")||"[]").map(x=>"B"+x)]}catch{return[]}}function progress(){const selected=checks.filter(c=>c.checked).map(c=>c.dataset.progress);checks.forEach(c=>c.closest(".exercise")?.classList.toggle("completed",c.checked));document.getElementById("bar").max=checks.length;document.getElementById("bar").value=selected.length;document.getElementById("count").textContent=selected.length+" / "+checks.length;document.getElementById("percent").textContent=Math.round(selected.length/checks.length*100)+"%";document.querySelectorAll("[data-unit]").forEach(el=>{const list=[...document.querySelectorAll("#"+el.dataset.unit+" [data-progress]")];el.textContent=list.filter(x=>x.checked).length+"/"+list.length});try{localStorage.setItem(key,JSON.stringify(selected))}catch{}}const saved=getSaved();checks.forEach(c=>{c.checked=saved.includes(c.dataset.progress);c.addEventListener("change",progress)});progress();async function copyCode(b){const t=b.parentElement.querySelector("code").textContent;try{if(!navigator.clipboard)throw Error();await navigator.clipboard.writeText(t);b.textContent="הועתק ✓"}catch{const ta=document.createElement("textarea");ta.value=t;ta.style.position="fixed";ta.style.opacity="0";document.body.append(ta);ta.select();try{b.textContent=document.execCommand("copy")?"הועתק ✓":"בחרו טקסט והעתיקו"}catch{b.textContent="בחרו טקסט והעתיקו"}ta.remove()}setTimeout(()=>b.textContent="העתקה",2200)}function sampleWord(){const t=Number(document.getElementById("temp").value)/100;const opts=["חלב","דג","לישון","לקרוא"];const weights=[.72,.2,.07,.01].map(p=>Math.pow(p,1/(.15+t*2)));const sum=weights.reduce((a,b)=>a+b,0);let x=Math.random()*sum,i=0;while(i<weights.length-1&&(x-=weights[i])>0)i++;document.getElementById("wordOut").textContent="החתול אוהב "+opts[i]+" • בחירה מדומה"}document.getElementById("temp").addEventListener("input",e=>document.getElementById("tempVal").textContent=e.target.value+"%");document.getElementById("tempVal").textContent="15%";function makePrompt(){document.getElementById("promptOut").textContent="תפקיד: "+document.getElementById("role").value+"\nמשימה: "+document.getElementById("task").value+"\nקהל: "+document.getElementById("audience").value+"\nפורמט: "+document.getElementById("format").value}function vectorDemo(){let y=Number(document.getElementById("vy").value);document.getElementById("yv").textContent=y;document.getElementById("score").textContent="cosine = "+(1/Math.sqrt(1+y*y)).toFixed(3)}let count=0;function counter(delta){count=delta===0?0:count+delta;document.getElementById("counter").textContent=count}function demoRag(){const i=document.getElementById("demQ").selectedIndex;const data=["[1] הספרייה פתוחה בין 09:00 ל-18:00","[2] אפשר לשאול עד שלושה ספרים","[3] בספרייה יש Wi-Fi חינם"];const text=data[i]||"אין מקור";document.getElementById("ragOut").textContent="1. React שולח JSON לשרת\n2. שרת מדמה שליפה: "+text+"\n3. Prompt מקבל את המקור\n4. תשובה מדומה: "+(data[i]||"אין מספיק מידע")+"\n5. המסך מציג את התשובה"}function searchExercises(){const q=document.getElementById("search").value.trim().toLowerCase();let visible=0;document.querySelectorAll(".exercise").forEach(el=>{const match=el.textContent.toLowerCase().includes(q);el.hidden=!match;if(match)visible++});document.getElementById("searchStatus").textContent=q?visible+" תרגילים נמצאו":""}function resetProgress(){if(confirm("לאפס את כל סימוני התרגילים?")){checks.forEach(c=>c.checked=false);progress()}}
function answer(b,i){let q=b.closest('.quiz'),ok=i===Number(q.dataset.correct);q.querySelector('.feedback').textContent=(ok?'✅ נכון! ':'❌ נסה שוב. ')+(ok?q.querySelector('template').content.textContent:'');q.querySelector('.feedback').style.color=ok?'#17623c':'#a13232'}
let books;function resetRest(){books={1:{id:1,title:'Moon'}};document.getElementById('restOut').textContent='Ready'}resetRest();function restDemo(){let m=document.getElementById('method').value,r=document.getElementById('route').value,item=r.endsWith('/1'),status=200,data;try{if(m==='GET'){data=item?books[1]:Object.values(books);if(!data){status=404;data={detail:'Not found'}}}else if(m==='DELETE'&&item){status=books[1]?204:404;delete books[1];data=status===204?null:{detail:'Not found'}}else if((m==='POST'&&!item)||(['PUT','PATCH'].includes(m)&&item)){let v=JSON.parse(document.getElementById('payload').value);if(typeof v.title!=='string'||!v.title.trim()){status=422;data={detail:'title required'}}else if(m==='PATCH'&&!books[1]){status=404;data={detail:'Not found'}}else{let id=m==='POST'?Math.max(0,...Object.keys(books).map(Number))+1:1;status=m==='POST'||(m==='PUT'&&!books[id])?201:200;data=books[id]={id,title:v.title}}}else{status=405;data={detail:'Method not allowed'}}}catch(e){status=400;data={detail:'Invalid JSON'}}document.getElementById('restOut').textContent='HTTP '+status+'\n'+(status===204?'':JSON.stringify(data,null,2))}function basicVectorDemo(){let y=Number(document.getElementById('basicVy').value);document.getElementById('vline').setAttribute('d','M40 80L160 '+(80-24*y));document.getElementById('vout').textContent='cosine = '+(1/Math.sqrt(1+y*y)).toFixed(3)+'  |  Y = '+y}function ragDemo(){let k=document.getElementById('ragQ').value,d={hours:'הספרייה פתוחה בין 09:00 ל-18:00',borrow:'אפשר לשאול עד שלושה ספרים',wifi:'בספרייה יש Wi-Fi חינם'};let out=document.getElementById('basicRagOut');out.innerHTML='<p><b>1. שליפה:</b> '+(d[k]||'לא נמצא מסמך מתאים')+'</p><p><b>2. הקשר למודל:</b> '+(d[k]||'ריק')+'</p><p><b>3. תשובה מדומה:</b> '+(d[k]||'אין מספיק מידע')+'</p><p><b>מקור:</b> '+(d[k]?k:'אין')+'</p>'}
function aiClassify(){const score=["aiOffer","aiLink","aiUrgent"].filter(id=>document.getElementById(id).checked).length;document.getElementById("aiResult").textContent=(score>=2?"הודעה חשודה בהדמיה":"הודעה רגילה בהדמיה")+" · "+score+" מאפיינים מתוך 3. זו החלטת כללים, לא בדיקת אבטחה או מודל AI אמיתי.";}

function agentLab(){const value=document.getElementById("agentTask").value;const cases={stock:["1. מטרה: מלאי","2. נבחר כלי stock (Moon)","3. תצפית: available","4. סיום עם תשובה"],hours:["1. מטרה: שעות","2. נבחר כלי hours","3. תצפית: 09:00–18:00","4. סיום"],unknown:["1. מטרה לא נתמכת","2. לא נבחר כלי","3. אין מספיק מידע"],blocked:["1. בקשת שינוי מלאי","2. delete_all אינו ברשימת הכלים","3. נחסם — אין שינוי"]};let out=document.getElementById("agentTrace");out.replaceChildren();for(const line of cases[value]){const p=document.createElement("p");p.textContent=line;out.append(p)}}

function modelChoice(){const options={fast:"מודל מהיר: Luna / Helium / Haiku — מועמדים למדידת דיוק ומהירות.",reasoning:"מודל חשיבה מתקדם: Astra / Carbon / Fable או Opus — בדקו הצלחה ועלות.",multi:"מולטימודאלי: בדקו קטלוג Gemini, GPT ו-Claude לפי סוג הקלט המדויק.",local:"מודל מקומי מורשה: Llama, Gemma, Qwen, DeepSeek או Mistral; בדקו רישיון וחומרה.",embed:"מודל Embedding נפרד לייצוג וקטורי; השוו Recall ודיוק שליפה."};document.getElementById("modelChoiceOut").textContent=options[document.getElementById("modelTask").value];}

// Guided navigation. Content stays readable if JavaScript is unavailable.
(()=>{
const sections=[...document.querySelectorAll('main > section')], lessons=sections.filter(s=>s.dataset.guidedLesson);
const completeKey='ai-school-guided-complete-v1', resumeKey='ai-school-guided-resume-v1';
const safeGet=(k,fallback)=>{try{return JSON.parse(localStorage.getItem(k))??fallback}catch{return fallback}};
const safeSet=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
let finished=new Set(safeGet(completeKey,[])), current=null, last=safeGet(resumeKey,'intro');
const states=new Map(); const sidebar=document.querySelector('.sidebar'), navToggle=document.getElementById('navToggle');
function updateDone(){
 for(const item of document.querySelectorAll('[data-stage-ids]')){
   const ids=item.dataset.stageIds.split(' '), count=ids.filter(id=>finished.has(id)).length;
   item.querySelector('progress').value=count;item.querySelector('[data-stage-count]').textContent=count+' / '+ids.length+' שיעורים';
 }
 for(const s of document.querySelectorAll('[data-lesson-status],[data-nav-status]')){const uid=s.dataset.lessonStatus||s.dataset.navStatus;const lesson=document.getElementById(uid);const flags=lesson?[...lesson.querySelectorAll("[data-progress]")]:[];const completed=flags.filter(c=>c.checked).length;s.textContent=finished.has(uid)?'✓':flags.length?completed+"/"+flags.length:"";s.setAttribute('aria-label',finished.has(uid)?'השיעור סומן כהושלם':'')}
 for(const b of document.querySelectorAll('[data-complete-lesson]')){const yes=finished.has(b.dataset.completeLesson);b.classList.toggle('done-mark',yes);b.setAttribute('aria-pressed',String(yes));b.textContent=yes?'סומן כהושלם ✓ — ביטול סימון':'סיימתי לקרוא/לתרגל ✓';}
 const resume=document.getElementById('resumeLesson'); if(lessons.some(s=>s.id===last)){resume.href='#'+last;const title=document.querySelector('[data-nav-status="'+last+'"]')?.parentElement.firstElementChild.textContent;resume.textContent=last==='intro'?'המשך מהנקודה האחרונה':'המשך: '+(title||'שיעור אחרון');}
}
function setMode(sec,mode){
 const practice=sec.querySelector('[data-lesson-pane="practice"]');
 if(mode==='practice'&&!practice)mode='read';
 for(const pane of sec.querySelectorAll('[data-lesson-pane]'))pane.hidden=pane.dataset.lessonPane!==mode;
 for(const b of sec.querySelectorAll('[data-mode]'))b.setAttribute('aria-pressed',String(b.dataset.mode===mode));
}
function setExercises(sec,page=0,all=false){
 const items=[...sec.querySelectorAll('.exercise')],controls=sec.querySelector('.practice-controls');if(!controls)return;
 const pages=Math.max(1,Math.ceil(items.length/3));page=Math.min(Math.max(page,0),pages-1);
 states.set(sec.id,{page,all});items.forEach((el,i)=>el.hidden=!all&&(i<page*3||i>=page*3+3));
 controls.querySelector('[data-practice-range]').textContent=all?'כל '+items.length+' התרגילים':(page*3+1)+'–'+Math.min(items.length,page*3+3)+' מתוך '+items.length;
 controls.querySelector('[data-practice-prev]').disabled=all||page===0;
 controls.querySelector('[data-practice-next]').disabled=all||page===pages-1;
 controls.querySelector('[data-practice-all]').textContent=all?'הצגה בקבוצות':'כל התרגילים';
}
function show(){
 let hash;try{hash=decodeURIComponent(location.hash.slice(1))}catch{hash='start'}
 if(hash==='main')return;
 const target=document.getElementById(hash||'start');
 const sec=target?.closest('main > section')||document.getElementById('start');
 sections.forEach(s=>s.hidden=s!==sec);current=sec;if(sec.dataset.guidedLesson){last=sec.id;safeSet(resumeKey,last)}
 document.querySelectorAll('.sidebar nav a').forEach(a=>{const active=a.getAttribute('href')==='#'+sec.id;a.classList.toggle('active',active);if(active){a.setAttribute('aria-current','page');const group=a.closest('details');if(group)group.open=true}else a.removeAttribute('aria-current')});
 if(sec.dataset.guidedLesson){
  if(target?.closest('.exercise')){const idx=[...sec.querySelectorAll('.exercise')].indexOf(target.closest('.exercise'));setMode(sec,'practice');setExercises(sec,Math.floor(idx/3));}
  else if(target&&target!==sec&&target.closest('[data-lesson-pane="practice"]')){setMode(sec,'practice');setExercises(sec,0);}
  else {setMode(sec,sec.id.endsWith("-practice")?"practice":"read");setExercises(sec,0);}
 }
 sidebar.classList.remove('nav-open');navToggle?.setAttribute('aria-expanded','false');
 updateDone();
 if(target&&sec.contains(target)){let p=target.parentElement;while(p&&p!==sec){if(p.tagName==="DETAILS")p.open=true;p=p.parentElement}}
 requestAnimationFrame(()=>{(target&&target!==sec&&sec.contains(target)?target:sec).scrollIntoView({block:'start',behavior:'instant'});});
}
for(const sec of lessons){
 sec.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',()=>{setMode(sec,b.dataset.mode);if(b.dataset.mode==='practice'){const v=states.get(sec.id)||{page:0,all:false};setExercises(sec,v.page,v.all);if(b.classList.contains("practice-jump"))sec.querySelector(".lesson-switch")?.scrollIntoView({block:"start"})} }));
 const c=sec.querySelector('.practice-controls');
 if(c){
  c.querySelector('[data-practice-prev]').addEventListener('click',()=>setExercises(sec,(states.get(sec.id)?.page||0)-1));
  c.querySelector('[data-practice-next]').addEventListener('click',()=>{setExercises(sec,(states.get(sec.id)?.page||0)+1);c.scrollIntoView({block:'nearest'})});
  c.querySelector('[data-practice-all]').addEventListener('click',()=>{const v=states.get(sec.id)||{page:0,all:false};setExercises(sec,v.page,!v.all)});
 }
 sec.querySelector('[data-complete-lesson]')?.addEventListener('click',()=>{if(finished.has(sec.id))finished.delete(sec.id);else finished.add(sec.id);safeSet(completeKey,[...finished]);updateDone()});
}
for(const story of document.querySelectorAll('[data-story]')){
 const cards=[...story.querySelectorAll('[data-scene-step]')],prev=story.querySelector('[data-story-prev]'),next=story.querySelector('[data-story-next]'),status=story.querySelector('[data-story-status]');let active=0;
 function paint(){cards.forEach((c,i)=>{c.classList.toggle('active',i===active);if(i===active)c.setAttribute('aria-current','step');else c.removeAttribute('aria-current')});prev.disabled=active===0;next.disabled=active===cards.length-1;status.textContent=(active+1)+' / '+cards.length+' · '+cards[active].querySelector('strong').textContent}
 prev.addEventListener('click',()=>{active=Math.max(0,active-1);paint()});next.addEventListener('click',()=>{active=Math.min(cards.length-1,active+1);paint()});paint();
}
window.searchExercises=function(){
 const q=document.getElementById('search').value.trim().toLowerCase(), out=document.getElementById('searchResults'), status=document.getElementById('searchStatus');
 out.replaceChildren();out.hidden=!q;if(!q){status.textContent='';return}
 let matches=[];
 for(const sec of lessons){
  const heading=sec.querySelector('h2')?.textContent||sec.id;
  if(heading.toLowerCase().includes(q)||sec.id.includes(q))matches.push({id:sec.id,title:heading,sub:'שיעור'});
  for(const ex of sec.querySelectorAll('.exercise')){if(ex.textContent.toLowerCase().includes(q)){matches.push({id:ex.id,title:ex.querySelector('h4')?.textContent||'תרגיל',sub:heading})}}
 }
 for(const m of matches.slice(0,30)){const a=document.createElement('a');a.href='#'+m.id;a.textContent=m.title;const small=document.createElement('small');small.textContent=m.sub;a.append(small);out.append(a)}
 status.textContent=matches.length?matches.length+' תוצאות'+(matches.length>30?' (30 ראשונות)':''):'לא נמצאו תוצאות';
};
window.resetProgress=function(){if(confirm('לאפס את סימוני התרגילים והשיעורים?')){checks.forEach(c=>c.checked=false);progress();finished.clear();safeSet(completeKey,[]);updateDone()}};
navToggle?.addEventListener('click',()=>{const opened=sidebar.classList.toggle('nav-open');navToggle.setAttribute('aria-expanded',String(opened))});
document.body.classList.add('guided');
window.addEventListener('hashchange',show);
 document.querySelectorAll("[data-progress]").forEach(c=>c.addEventListener("change",updateDone));
document.addEventListener('click',event=>{const a=event.target.closest('a[href^="#"]');if(a&&a.getAttribute('href')===location.hash){show()}});
show();
})();
