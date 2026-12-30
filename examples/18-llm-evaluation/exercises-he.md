# LLMOps, Evaluation, ניטור ואופטימיזציה — 10 תרגילים

## PRO18-1 — Golden dataset

כתבו רשימת מבחנים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: 2

רמז: 

פתרון:

```
cases=[{"q":"hours","expected":"18:00"},{"q":"coffee","expected":"unknown"}]
print(len(cases))
```

## PRO18-2 — Exact match

חשבו הצלחות של baseline.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: 0.666...

רמז: 

פתרון:

```
expected=["A","B","unknown"];observed=["A","C","unknown"]
print(sum(a==b for a,b in zip(expected,observed))/len(expected))
```

## PRO18-3 — Structured output

בדקו JSON ותווית.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: True, False

רמז: 

פתרון:

```
import json
for s in ['{"label":"ok"}','{"label":2}']:
    x=json.loads(s)
    print(isinstance(x.get("label"),str))
```

## PRO18-4 — Grounding

בדקו שהמקור מופיע במקורות שהועברו.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: False

רמז: 

פתרון:

```
provided={"A","B"}; output=["A","Z"];print(set(output)<=provided)
```

## PRO18-5 — Latency p95

חשבו אחוזון בשיטת nearest-rank.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: 200 ms

רמז: 

פתרון:

```
import math
ms=sorted([70,80,90,110,200]);print(ms[math.ceil(.95*len(ms))-1])
```

## PRO18-6 — Token budget

חשבו עלות לפי מחירי דמה בלבד.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: 0.008 דולר במחירים מומצאים

רמז: 

פתרון:

```
input_tokens=2000;output_tokens=500
print(input_tokens/1_000_000*2+output_tokens/1_000_000*8)
```

## PRO18-7 — Retry מוגבל

הדמו כשל זמני ואחר כך הצלחה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: retry ואז success 2

רמז: 

פתרון:

```
for attempt in range(3):
    transient=attempt<1
    if not transient:
        print("success",attempt+1);break
    print("retry later")
```

## PRO18-8 — Cache בטוח

הפרידו תשובות לפי tenant וגרסה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: None

רמז: 

פתרון:

```
cache={("tenantA","v1","hours"):"A"}
print(cache.get(("tenantB","v1","hours")))
```

## PRO18-9 — Trace ללא תוכן

הדפיסו אירוע ניטור ללא שאלה או מפתח.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: JSON ללא מידע פרטי

רמז: 

פתרון:

```
import json,uuid
print(json.dumps({"request_id":str(uuid.uuid4()),"duration_ms":83,"status":"ok","prompt_version":"v1"}))
```

## PRO18-10 — Release gate

הגדירו מתי לא משחררים גרסה.

כתבו מדדים ודרישות, כולל כשל ACL אחד.

תוצאה: גרסה לא עוברת אם יש דליפה, ועמידה בספים שנקבעו על בסיס נתונים.

רמז: 

פתרון:

```
Privacy violations = 0
Compare quality against baseline
Measure p95 and cost
Manual review of failures
```
