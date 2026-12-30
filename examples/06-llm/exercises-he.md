# פרק 6 · LLM — משימות ופתרונות

נסו בעצמכם לפני פתיחת הפתרון.

## L1 — פירוק טקסט

המשימה: ספור מילים כתחליף גס, לא טוקנים אמיתיים.

מה עושים: צרו l1.mjs ב-lab ושמרו. הריצו node l1.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 3 מילים (מספר טוקנים אמיתי יכול להיות שונה).

פתרון לבדיקה:

```
const text = "AI loves books";
console.log(text.split(/\s+/).length);
```

## L2 — הסתברויות

המשימה: בחרו את ההמשך בעל ההסתברות הגבוהה ביותר.

מה עושים: צרו l2.mjs ב-lab ושמרו. הריצו node l2.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? milk

פתרון לבדיקה:

```
const choices = [{word:"milk",p:.7},{word:"fish",p:.3}];
console.log(choices.sort((a,b)=>b.p-a.p)[0].word);
```

## L3 — מגבלת הקשר מדומה

המשימה: חתכו רשימת הודעות ל-2 האחרונות.

מה עושים: צרו l3.mjs ב-lab ושמרו. הריצו node l3.mjs.

זו הגבלה על הודעות, לא טוקנים.

מה אמור לקרות? second, third

פתרון לבדיקה:

```
const messages = ["first","second","third"];
console.log(messages.slice(-2));
```

## L4 — תפקידי הודעות

המשימה: בנו מערך system/user תקין.

מה עושים: צרו l4.mjs ב-lab ושמרו. הריצו node l4.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? שתי הודעות עם role ו-content.

פתרון לבדיקה:

```
const messages = [{role:"system",content:"Answer briefly"},{role:"user",content:"What is RAG?"}];
console.log(JSON.stringify(messages,null,2));
```

## L5 — עלות מדומה

המשימה: חשבו עלות לפי מחירים מומצאים בלבד.

מה עושים: צרו l5.mjs ב-lab ושמרו. הריצו node l5.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? 0.012 דולר במחירי דמה; לא תמחור אמיתי.

פתרון לבדיקה:

```
const input=2000, output=1000;
const estimate=input/1e6*2 + output/1e6*8;
console.log(estimate.toFixed(3));
```

## L6 — קריאה אמיתית למודל · API

המשימה: בקשו ברכה בעברית.

מה עושים: צרו l6.mjs ב-lab ושמרו. הריצו node --env-file=.env l6.mjs. דרוש API פעיל. ללא מפתח, בצעו את החלופה: כתבו על דף מה הייתה הבקשה ומה מצופה מהתשובה, ובדקו מול הדוגמה המודמה בפרק.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? ברכה, הניסוח משתנה.

פתרון לבדיקה:

```
import OpenAI from "openai";
const client = new OpenAI();
const model = process.env.OPENAI_MODEL;
const r=await client.chat.completions.create({model,messages:[{role:"user",content:"Say hello in Hebrew"}]});
console.log(r.choices[0].message.content);
```

## L7 — הקשר בשיחה · API

המשימה: תנו למודל שם ואז שאלו מהו.

מה עושים: צרו l7.mjs ב-lab ושמרו. הריצו node --env-file=.env l7.mjs. דרוש API פעיל. ללא מפתח, בצעו את החלופה: כתבו על דף מה הייתה הבקשה ומה מצופה מהתשובה, ובדקו מול הדוגמה המודמה בפרק.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? בדרך כלל Dana.

פתרון לבדיקה:

```
import OpenAI from "openai";
const client = new OpenAI();
const model = process.env.OPENAI_MODEL;
const r=await client.chat.completions.create({model,messages:[{role:"user",content:"My name is Dana"},{role:"assistant",content:"Hello Dana"},{role:"user",content:"What is my name?"}]});
console.log(r.choices[0].message.content);
```

## L8 — מדידת שימוש · API

המשימה: הדפיסו נתוני usage במקום לנחש מספר טוקנים.

מה עושים: צרו l8.mjs ב-lab ושמרו. הריצו node --env-file=.env l8.mjs. דרוש API פעיל. ללא מפתח, בצעו את החלופה: כתבו על דף מה הייתה הבקשה ומה מצופה מהתשובה, ובדקו מול הדוגמה המודמה בפרק.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? אובייקט שימוש, אם מוחזר על ידי הספק.

פתרון לבדיקה:

```
import OpenAI from "openai";
const client = new OpenAI();
const model = process.env.OPENAI_MODEL;
const r=await client.chat.completions.create({model,messages:[{role:"user",content:"Define API briefly"}]});
console.log(r.usage);
```

## L9 — טיפול בתקלה

המשימה: צרו תקלה מדומה והציגו הודעה ידידותית.

מה עושים: צרו l9.mjs ב-lab ושמרו. הריצו node l9.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? Try again later: Simulated timeout

פתרון לבדיקה:

```
try { throw new Error("Simulated timeout"); }
catch (error) { console.log("Try again later:",error.message); }
```

## L10 — בודקים תשובה

המשימה: השוו טענה מדומה למקור אמין.

מה עושים: צרו l10.mjs ב-lab ושמרו. הריצו node l10.mjs.

השוואה מילולית פשוטה, לא שופט סמנטי.

מה אמור לקרות? review needed

פתרון לבדיקה:

```
const source="Library closes at 18:00";
const claim="Library closes at 20:00";
console.log(source===claim ? "match" : "review needed");
```
