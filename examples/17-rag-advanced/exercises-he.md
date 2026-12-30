# RAG מתקדם, Retrieval ופרומפטים מודולריים — 10 תרגילים

## PRO17-1 — Chunk עם overlap

חלקו טקסט לקטעים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: קטעים עם חפיפה

רמז: 

פתרון:

```
from raglib import chunks
print(chunks("one two three four five six",3,1))
```

## PRO17-2 — Metadata

בדקו מזהה ומקור.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: A,B ציבוריים; C פרטי

רמז: 

פתרון:

```
from raglib import DOCS
print([(d["id"],d["team"]) for d in DOCS])
```

## PRO17-3 — ACL

מנעו גישה למסמך פרטי.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: []

רמז: 

פתרון:

```
from raglib import retrieve
print(retrieve("employee",team="public"))
```

## PRO17-4 — שליפה חיובית

מצאו תשובת שעות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: מקור A

רמז: 

פתרון:

```
from raglib import answer
print(answer("library opens"))
```

## PRO17-5 — אין מקור

בדקו שאלה חסרה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: insufficient information

רמז: 

פתרון:

```
from raglib import answer
print(answer("coffee"))
```

## PRO17-6 — Hybrid RRF

אחדו שני דירוגים לפי RRF.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: A ו-B לפני C/D (יתכנו תיקו)

רמז: 

פתרון:

```
rankings=[["A","B","C"],["B","A","D"]]
scores={}
for ranking in rankings:
    for i,key in enumerate(ranking,1):scores[key]=scores.get(key,0)+1/(60+i)
print(sorted(scores,key=scores.get,reverse=True))
```

## PRO17-7 — Rerank מדומה

דרגו לפי מספר מונחים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: B; אינו מודל reranker אמיתי

רמז: 

פתרון:

```
from raglib import DOCS,words
q=set(words("borrow books"))
print(sorted(DOCS[:2],key=lambda d:len(q & set(words(d["text"]))),reverse=True)[0]["id"])
```

## PRO17-8 — Recall@K

מדדו אם מקור צפוי נשלף.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: 1.0

רמז: 

פתרון:

```
from raglib import retrieve
expected={"A","B"}
hits={d["id"] for d in retrieve("library books")}
print(len(expected & hits)/len(expected))
```

## PRO17-9 — בדיקת מקורות

וודאו שכל id שצוטט הוחזר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: False; יש לחסום/לתקן ציטוט C

רמז: 

פתרון:

```
allowed={"A","B"}
cited=["A","C"]
print(all(x in allowed for x in cited))
```

## PRO17-10 — תכנון ingestion

תכננו עדכון PDF וחיפוש בטוח.

כתבו תרשים עם source_id, version, page, hash, ACL ו-eval.

תוצאה: ניתן לעדכן גרסה ולמנוע דליפה.

רמז: 

פתרון:

```
Load → extract/OCR → validate → chunk → embed → ACL metadata → upsert → evaluate
```
