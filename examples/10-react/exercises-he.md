# פרק 10 · React — משימות ופתרונות

נסו בעצמכם לפני פתיחת הפתרון.

## R1 — מסך ראשון

המשימה: הציגו כותרת ופסקה.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? כותרת הספרייה שלי ופסקת ברכה.

פתרון לבדיקה:

```
export default function App(){return <main dir="rtl"><h1>הספרייה שלי</h1><p>ברוכים הבאים</p></main>}
```

## R2 — רכיב חוזר

המשימה: צרו רכיב Book והציגו אותו פעמיים עם props.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? שני ספרים.

פתרון לבדיקה:

```
function Book({title}){return <p>📚 {title}</p>}
export default function App(){return <main><Book title="Moon"/><Book title="Sun"/></main>}
```

## R3 — רשימה

המשימה: הציגו שלושה ספרים ממערך.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? שלושה פריטים.

פתרון לבדיקה:

```
export default function App(){const books=[{id:1,title:"Moon"},{id:2,title:"Sun"},{id:3,title:"Star"}];return <ul>{books.map(b=><li key={b.id}>{b.title}</li>)}</ul>}
```

## R4 — לחיצה

המשימה: הציגו מונה שעולה ב-1.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? כל לחיצה מעלה את המספר.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){const [n,setN]=useState(0);return <><p>{n}</p><button onClick={()=>setN(x=>x+1)}>+</button></>}
```

## R5 — תיבת קלט

המשימה: הציגו טקסט בזמן הקלדה.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? הטקסט מתעדכן מיד.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){const [name,setName]=useState("");return <><label htmlFor="name">שם</label><input id="name" value={name} onChange={e=>setName(e.target.value)}/><p>שלום {name}</p></>}
```

## R6 — תצוגה מותנית

המשימה: הציגו הודעה רק אם checkbox מסומן.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? טקסט מופיע ונעלם.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){const [show,setShow]=useState(false);return <><label><input type="checkbox" checked={show} onChange={e=>setShow(e.target.checked)}/> הצג תשובה</label>{show&&<p>הספרייה פתוחה</p>}</>}
```

## R7 — טופס

המשימה: שלחו שאלה בלי לרענן דף.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? הקלדה ולחיצה מציגות שאלה.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){const [q,setQ]=useState("");const [sent,setSent]=useState("");return <form onSubmit={e=>{e.preventDefault();setSent(q)}}><label htmlFor="q">שאלה</label><input id="q" value={q} onChange={e=>setQ(e.target.value)} required/><button>שלח</button><p>{sent}</p></form>}
```

## R8 — חיפוש ברשימה

המשימה: סננו פריטים בזמן הקלדה.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? הקלדה s משאירה Sun ו-Star.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){const [q,setQ]=useState("");const books=["Moon","Sun","Star"];return <><label htmlFor="filter">חיפוש</label><input id="filter" value={q} onChange={e=>setQ(e.target.value)}/><ul>{books.filter(b=>b.toLowerCase().includes(q.toLowerCase())).map(b=><li key={b}>{b}</li>)}</ul></>}
```

## R9 — טעינה מדומה

המשימה: הציגו loading עד לסיום המתנה אסינכרונית.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? הכפתור מושבת לרגע ואז מופיעה תשובה.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){const [loading,setLoading]=useState(false);const [answer,setAnswer]=useState("");async function ask(){setLoading(true);await new Promise(r=>setTimeout(r,600));setAnswer("תשובה מדומה");setLoading(false)}return <><button onClick={ask} disabled={loading}>{loading?"טוען...":"שאל"}</button><p role="status">{answer}</p></>}
```

## R10 — חיבור REST API אמיתי

המשימה: חברו את המסך לשרת המקומי של פרויקט הסיום במצב הדגמה.

מה עושים: פתחו web/src/App.jsx, החליפו את התוכן, שמרו ובדקו בדפדפן בכתובת Vite. השלימו קודם את הקמת server.mjs בפרויקט הסיום והפעילו אותו בטרמינל נפרד. ודאו שה-proxy של Vite הוגדר כפי שמופיע בשיעור.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? שאלה על שעות מחזירה את שעות הספרייה; אם השרת כבוי, הודעת שגיאה.

פתרון לבדיקה:

```
import {useState} from "react";
export default function App(){
 const [q,setQ]=useState("");const [answer,setAnswer]=useState("");const [busy,setBusy]=useState(false);
 async function ask(e){e.preventDefault();setBusy(true);setAnswer("");
  try{const r=await fetch("/api/ask",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q})});
   if(!r.ok)throw new Error("HTTP "+r.status);
   const data=await r.json();setAnswer(data.answer);
  }catch(e){setAnswer("תקלה: "+e.message)}finally{setBusy(false)}
 }
 return <main dir="rtl"><h1>שאל את הספרייה</h1><form onSubmit={ask}><label htmlFor="q">שאלה</label><input id="q" value={q} onChange={e=>setQ(e.target.value)} required/><button disabled={busy}>{busy?"טוען...":"שלח"}</button></form><p role="status">{answer}</p></main>
}
```
