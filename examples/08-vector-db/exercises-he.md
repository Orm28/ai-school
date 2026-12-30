# פרק 8 · Vector Database ו-Qdrant — משימות ופתרונות

נסו בעצמכם לפני פתיחת הפתרון.

## V1 — וקטור ראשון

המשימה: שמרו שלושה מספרים ובדקו את הממד.

מה עושים: צרו v1.mjs ב-lab ושמרו. הריצו node v1.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 3

פתרון לבדיקה:

```
const v=[0.1,0.8,0.2];
console.log(v.length);
```

## V2 — מכפלה פנימית

המשימה: חשבו dot product.

מה עושים: צרו v2.mjs ב-lab ושמרו. הריצו node v2.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 11

פתרון לבדיקה:

```
const a=[1,2],b=[3,4];
console.log(a.reduce((sum,x,i)=>sum+x*b[i],0));
```

## V3 — דמיון קוסינוס

המשימה: השוו כיוון זהה ומאונך.

מה עושים: צרו v3.mjs ב-lab ושמרו. הריצו node v3.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 1 ואז 0

פתרון לבדיקה:

```
function cosine(a,b){
  if(a.length!==b.length) throw new Error("dimension mismatch");
  const denom=Math.hypot(...a)*Math.hypot(...b);
  return denom ? a.reduce((sum,x,i)=>sum+x*b[i],0)/denom : 0;
}
console.log(cosine([1,0],[1,0]));
console.log(cosine([1,0],[0,1]));
```

## V4 — מרחק אוקלידי

המשימה: מדדו מרחק בין שתי נקודות.

מה עושים: צרו v4.mjs ב-lab ושמרו. הריצו node v4.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 5

פתרון לבדיקה:

```
const a=[0,0],b=[3,4];
console.log(Math.hypot(...a.map((x,i)=>x-b[i])));
```

## V5 — Top-K

המשימה: דרגו שלושה וקטורים וקחו את שני המובילים.

מה עושים: צרו v5.mjs ב-lab ושמרו. הריצו node v5.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? cat, dog

פתרון לבדיקה:

```
function cosine(a,b){
  if(a.length!==b.length) throw new Error("dimension mismatch");
  const denom=Math.hypot(...a)*Math.hypot(...b);
  return denom ? a.reduce((sum,x,i)=>sum+x*b[i],0)/denom : 0;
}
const docs=[{id:"cat",v:[1,0]},{id:"dog",v:[.9,.1]},{id:"car",v:[0,1]}];
const q=[1,0];
console.log(docs.map(d=>({...d,score:cosine(q,d.v)})).sort((a,b)=>b.score-a.score).slice(0,2).map(d=>d.id));
```

## V6 — מסנן הרשאה

המשימה: סננו מסמכים לפני דירוג.

מה עושים: צרו v6.mjs ב-lab ושמרו. הריצו node v6.mjs.

אין לסמוך על team שנשלח מהמשתמש; בשרת אמיתי מגיע מהאימות.

מה אמור לקרות? [1,3]

פתרון לבדיקה:

```
const docs=[{id:1,team:"public"},{id:2,team:"private"},{id:3,team:"public"}];
console.log(docs.filter(d=>d.team==="public").map(d=>d.id));
```

## V7 — יצירת Collection

המשימה: צרו collection בשם course_books. הריצו פעם אחת; אם כבר קיימת, דלגו ל-V8.

מה עושים: צרו v7.mjs ב-lab ושמרו. הריצו node v7.mjs. ודאו ש-Qdrant רץ. אם אין Docker, קראו את ה-JSON ואת ה-endpoint והשוו לתוצאה המצופה.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? result true; רואים את האוסף ב-Dashboard.

פתרון לבדיקה:

```
const base="http://127.0.0.1:6333";
async function req(path,method="GET",body){
 const r=await fetch(base+path,{method,headers:{"Content-Type":"application/json"},...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok) throw new Error(await r.text());
 return r.json();
}
console.log(await req("/collections/course_books","PUT",{vectors:{size:2,distance:"Cosine"}}));
```

## V8 — הכנסת Points

המשימה: הכניסו שלושה וקטורים עם payload לאוסף מ-V7.

מה עושים: צרו v8.mjs ב-lab ושמרו. הריצו node v8.mjs. ודאו ש-Qdrant רץ. אם אין Docker, קראו את ה-JSON ואת ה-endpoint והשוו לתוצאה המצופה.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? status completed; שלוש נקודות באוסף.

פתרון לבדיקה:

```
const base="http://127.0.0.1:6333";
async function req(path,method="GET",body){
 const r=await fetch(base+path,{method,headers:{"Content-Type":"application/json"},...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok) throw new Error(await r.text());
 return r.json();
}
console.log(await req("/collections/course_books/points?wait=true","PUT",{points:[
 {id:1,vector:[1,0],payload:{text:"cat",team:"public"}},
 {id:2,vector:[.9,.1],payload:{text:"dog",team:"public"}},
 {id:3,vector:[0,1],payload:{text:"car",team:"private"}}
]}));
```

## V9 — חיפוש במסד

המשימה: חפשו שתי נקודות ציבוריות קרובות ל-[1,0].

מה עושים: צרו v9.mjs ב-lab ושמרו. הריצו node v9.mjs. ודאו ש-Qdrant רץ. אם אין Docker, קראו את ה-JSON ואת ה-endpoint והשוו לתוצאה המצופה.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? cat, dog עם ציוני דמיון. הרכב הפרטי לא חוזר.

פתרון לבדיקה:

```
const base="http://127.0.0.1:6333";
async function req(path,method="GET",body){
 const r=await fetch(base+path,{method,headers:{"Content-Type":"application/json"},...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok) throw new Error(await r.text());
 return r.json();
}
const r=await req("/collections/course_books/points/query","POST",{query:[1,0],limit:2,with_payload:true,filter:{must:[{key:"team",match:{value:"public"}}]}});
console.log(r.result.points.map(p=>({id:p.id,text:p.payload.text,score:p.score})));
```

## V10 — Embedding אמיתי · API

המשימה: הפיקו וקטור לטקסט עברי עם מודל embedding, ובדקו אורך.

מה עושים: צרו v10.mjs ב-lab ושמרו. הריצו node --env-file=.env v10.mjs. דורש API; ללא מפתח, השתמשו בוקטורים צעצוע מתרגיל 5.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? אורך חיובי, לדוגמה 1536 ב-text-embedding-3-small עם ברירת מחדל. אין להכניס וקטור זה לאוסף בגודל 2; יש להקים collection חדש באותו גודל של המודל.

פתרון לבדיקה:

```
import OpenAI from "openai";
const client=new OpenAI();
const r=await client.embeddings.create({model:process.env.OPENAI_EMBED_MODEL,input:"ספרייה חכמה"});
console.log(r.data[0].embedding.length);
```
