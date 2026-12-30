# פרק 5 · Node.js — משימות ופתרונות

נסו בעצמכם לפני פתיחת הפתרון.

## N1 — שלום עולם

המשימה: הדפיסו משפט אחד.

מה עושים: בתיקיית lab צרו את הקובץ n1.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n1.mjs.

console.log מדפיס לטרמינל.

מה אמור לקרות? Hello, AI!

פתרון לבדיקה:

```
console.log("Hello, AI!");
```

## N2 — משתנים

המשימה: שמרו שם וגיל והדפיסו אותם.

מה עושים: בתיקיית lab צרו את הקובץ n2.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n2.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? Dana 5

פתרון לבדיקה:

```
const name = "Dana";
const age = 5;
console.log(name, age);
```

## N3 — חשבון

המשימה: חברו שני מספרים.

מה עושים: בתיקיית lab צרו את הקובץ n3.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n3.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 7

פתרון לבדיקה:

```
const a = 3;
const b = 4;
console.log(a + b);
```

## N4 — רשימת ספרים

המשימה: הדפיסו את הספר השני ואת אורך הרשימה.

מה עושים: בתיקיית lab צרו את הקובץ n4.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n4.mjs.

אינדקס מתחיל מ-0.

מה אמור לקרות? Sun 3

פתרון לבדיקה:

```
const books = ["Moon","Sun","Star"];
console.log(books[1], books.length);
```

## N5 — כרטיס מידע

המשימה: צרו אובייקט ספר והפכו אותו ל-JSON.

מה עושים: בתיקיית lab צרו את הקובץ n5.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n5.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? {"id":1,"title":"Moon"}

פתרון לבדיקה:

```
const book = {id:1,title:"Moon"};
console.log(JSON.stringify(book));
```

## N6 — פונקציה

המשימה: כתבו פונקציה שמכפילה מספר.

מה עושים: בתיקיית lab צרו את הקובץ n6.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n6.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 12

פתרון לבדיקה:

```
function double(n) { return n * 2; }
console.log(double(6));
```

## N7 — החלטה

המשימה: בדקו האם ספר זמין.

מה עושים: בתיקיית lab צרו את הקובץ n7.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n7.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? Available

פתרון לבדיקה:

```
const available = true;
if (available) console.log("Available");
else console.log("Unavailable");
```

## N8 — מפה וסינון

המשימה: השאירו רק מספרים גדולים מ-2 והכפילו אותם.

מה עושים: בתיקיית lab צרו את הקובץ n8.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n8.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? [6, 8]

פתרון לבדיקה:

```
const result = [1,2,3,4].filter(n => n > 2).map(n => n*2);
console.log(result);
```

## N9 — קובץ ואסינכרוניות

המשימה: שמרו טקסט וקראו אותו אחרי שהכתיבה הסתיימה.

מה עושים: בתיקיית lab צרו את הקובץ n9.mjs, שמרו (Ctrl+S / Cmd+S) והריצו בטרמינל node n9.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? Hello file

פתרון לבדיקה:

```
import {writeFile, readFile} from "node:fs/promises";
await writeFile("note.txt","Hello file","utf8");
console.log(await readFile("note.txt","utf8"));
```

## N10 — לקוח ושרת

המשימה: שלחו JSON לשרת שהכנתם בשיעור.

מה עושים: הריצו node server-demo.mjs בטרמינל ראשון. פתחו Terminal → New Terminal, ודאו שאתם ב-lab (cd lab רק אם אתם בתיקיית ai-school), צרו n10.mjs והפעילו node n10.mjs.

fetch שולח בקשת HTTP.

מה אמור לקרות? { received: { name: 'Dana' } }

פתרון לבדיקה:

```
const r = await fetch("http://127.0.0.1:3000/echo",{
  method:"POST", headers:{"Content-Type":"application/json"},
  body:JSON.stringify({name:"Dana"})
});
console.log(await r.json());
```
