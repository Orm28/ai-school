# פרק 9 · LangChain — משימות ופתרונות

נסו בעצמכם לפני פתיחת הפתרון.

## C1 — יצירת Document

המשימה: צרו מסמך עם מקור ומעמד.

מה עושים: בתיקיית lab צרו את c1.mjs, שמרו והריצו node c1.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? Library closes at 18:00 A

פתרון לבדיקה:

```
import {Document} from "@langchain/core/documents";
const d=new Document({pageContent:"Library closes at 18:00",metadata:{source:"A",page:1}});
console.log(d.pageContent,d.metadata.source);
```

## C2 — פיצול מסמך

המשימה: חלקו טקסט לקטעים קטנים עם חפיפה.

מה עושים: בתיקיית lab צרו את c2.mjs, שמרו והריצו node c2.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? כמה קטעים קצרים; מספרם תלוי ב-separators.

פתרון לבדיקה:

```
import {RecursiveCharacterTextSplitter} from "@langchain/textsplitters";
const splitter=new RecursiveCharacterTextSplitter({chunkSize:25,chunkOverlap:5});
console.log(await splitter.splitText("Dogs are friendly. Cats like sleep. Libraries have books."));
```

## C3 — תבנית פרומפט

המשימה: החליפו משתנה topic בלי לשנות תבנית.

מה עושים: בתיקיית lab צרו את c3.mjs, שמרו והריצו node c3.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? הודעות הכוללות Explain REST

פתרון לבדיקה:

```
import {ChatPromptTemplate} from "@langchain/core/prompts";
const prompt=ChatPromptTemplate.fromMessages([["system","Answer briefly"],["human","Explain {topic}"]]);
const value=await prompt.invoke({topic:"REST"});
console.log(value.toString());
```

## C4 — Runnable

המשימה: המירו מחרוזת לאותיות גדולות.

מה עושים: בתיקיית lab צרו את c4.mjs, שמרו והריצו node c4.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? RAG

פתרון לבדיקה:

```
import {RunnableLambda} from "@langchain/core/runnables";
const upper=RunnableLambda.from(x=>x.toUpperCase());
console.log(await upper.invoke("rag"));
```

## C5 — pipe

המשימה: חברו שתי פעולות פשוטות.

מה עושים: בתיקיית lab צרו את c5.mjs, שמרו והריצו node c5.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? [RAG]

פתרון לבדיקה:

```
import {RunnableLambda} from "@langchain/core/runnables";
const upper=RunnableLambda.from(x=>x.toUpperCase());
const wrap=RunnableLambda.from(x=>"["+x+"]");
console.log(await upper.pipe(wrap).invoke("rag"));
```

## C6 — חיפוש מדומה

המשימה: צרו retriever קטן שמחזיר מסמך מתאים לפי מילה.

מה עושים: בתיקיית lab צרו את c6.mjs, שמרו והריצו node c6.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? מסמך A

פתרון לבדיקה:

```
import {RunnableLambda} from "@langchain/core/runnables";
const docs=[{pageContent:"Books",metadata:{id:"A"}},{pageContent:"Wi-Fi",metadata:{id:"B"}}];
const retriever=RunnableLambda.from(q=>docs.filter(d=>d.pageContent.toLowerCase().includes(q.toLowerCase())));
console.log(await retriever.invoke("books"));
```

## C7 — בניית הקשר

המשימה: צרו chain שמרכיב טקסט מקור לתוך prompt.

מה עושים: בתיקיית lab צרו את c7.mjs, שמרו והריצו node c7.mjs.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? הבקשה מכילה שאלה ומקור A.

פתרון לבדיקה:

```
import {ChatPromptTemplate} from "@langchain/core/prompts";
import {RunnableLambda} from "@langchain/core/runnables";
const format=RunnableLambda.from(q=>({question:q,context:"[A] Library closes at 18:00"}));
const prompt=ChatPromptTemplate.fromMessages([["system","Answer only from sources"],["human","Question: {question}\nSources: {context}"]]);
console.log((await format.pipe(prompt).invoke("When does it close?")).toString());
```

## C8 — מודל LangChain · API

המשימה: שלחו שאלה וקראו את תוכן ההודעה.

מה עושים: בתיקיית lab צרו את c8.mjs, שמרו והריצו node --env-file=.env c8.mjs. API פעיל נדרש. ללא מפתח, עשו C3–C7 וכתבו את הקלט והפלט הצפוי.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? טקסט הסבר, משתנה בכל קריאה.

פתרון לבדיקה:

```
import {ChatOpenAI} from "@langchain/openai";
const model=new ChatOpenAI({model:process.env.OPENAI_MODEL});
const result=await model.invoke("Explain RAG in simple Hebrew");
console.log(result.content);
```

## C9 — Parser · API

המשימה: חברו template, מודל ו-parser.

מה עושים: בתיקיית lab צרו את c9.mjs, שמרו והריצו node --env-file=.env c9.mjs. API פעיל נדרש. ללא מפתח, עשו C3–C7 וכתבו את הקלט והפלט הצפוי.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? string ואחריו משפט.

פתרון לבדיקה:

```
import {ChatPromptTemplate} from "@langchain/core/prompts";
import {ChatOpenAI} from "@langchain/openai";
import {StringOutputParser} from "@langchain/core/output_parsers";
const prompt=ChatPromptTemplate.fromMessages([["system","Answer in Hebrew"],["human","Explain {topic} in one sentence"]]);
const chain=prompt.pipe(new ChatOpenAI({model:process.env.OPENAI_MODEL})).pipe(new StringOutputParser());
const result=await chain.invoke({topic:"API"});
console.log(typeof result,result);
```

## C10 — Embeddings דרך LangChain · API

המשימה: הפיקו וקטור של מסמך ושאלה באותו מודל.

מה עושים: בתיקיית lab צרו את c10.mjs, שמרו והריצו node --env-file=.env c10.mjs. API פעיל נדרש. ללא מפתח, עשו C3–C7 וכתבו את הקלט והפלט הצפוי.

קראו את הדוגמה בשיעור. נסו שינוי קטן בכל פעם.

מה אמור לקרות? שני ממדים זהים ו-true.

פתרון לבדיקה:

```
import {OpenAIEmbeddings} from "@langchain/openai";
const e=new OpenAIEmbeddings({model:process.env.OPENAI_EMBED_MODEL});
const [doc]=await e.embedDocuments(["ספרייה פתוחה בשמונה"]);
const q=await e.embedQuery("מתי נפתחת הספרייה?");
console.log(doc.length,q.length,doc.length===q.length);
```
