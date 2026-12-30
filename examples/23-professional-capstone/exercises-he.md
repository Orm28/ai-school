# אבטחת AI, System Design, תיק עבודות והכנה למשרה — 10 תרגילים

## PRO23-1 — דרישות מוצר

הגדירו מי משתמש ומה מטרת העוזר.

מלאו project-plan.md.

תוצאה: 3 use cases, 2 non-goals, מקור מורשה.

רמז: 

פתרון:

```
Users: employees
Tasks: policy Q&A
Non-goals: execute transactions; private data leakage
```

## PRO23-2 — תרשים ארכיטקטורה

ציירו זרימה עד התוצאה.

כתבו תרשים קצר ב-README וציינו גבולות אמון.

תוצאה: כל רכיב ותפקיד מוגדר.

רמז: 

פתרון:

```
UI → API/auth → ACL retrieval → LLM → validated answer + sources
```

## PRO23-3 — Threat model

מנו סיכונים מרכזיים ופתרונות.

בחרו prompt injection, דליפה ופעולה לא מורשית.

תוצאה: מנגנון מניעה לכל אחד.

רמז: 

פתרון:

```
Untrusted documents; tenant ACL; allowlisted read-only tools; approval for writes
```

## PRO23-4 — נתוני בדיקה

צרו 10 שאלות עם ציפייה.

פתחו eval_template.jsonl והוסיפו דוגמאות נתמכות, חסרות וסותרות.

תוצאה: 10 מקרים עם expected/source.

רמז: 

פתרון:

```
{"q":"hours","expected":"18:00","source":"hours"}
```

## PRO23-5 — Regression gate

תעדו תוצאות baseline ושינוי.

בדקו אותה רשימת שאלות בשתי גרסאות.

תוצאה: תוצאה וחריגות לכל מקרה, לא רק ממוצע.

רמז: 

פתרון:

```
Run A vs B; accuracy; citation; latency; security violations
```

## PRO23-6 — API contract

הגדירו קלט/פלט ושגיאות.

כתבו סכמה, מגבלת אורך, מקור וקודי סטטוס.

תוצאה: קלט לא מאומת מקבל 4xx.

רמז: 

פתרון:

```
POST /api/ask
{"question":"..."}
{"answer":"...","sources":[]}
```

## PRO23-7 — Tools מוגבלים

בחרו כלי read-only אחד.

הגדירו schema, allowlist, timeout ו-max steps.

תוצאה: הכלי אינו יכול לבצע כתיבה.

רמז: 

פתרון:

```
lookup_policy(id: string) → read only; max_steps=3; timeout=5s
```

## PRO23-8 — Production checklist

תכננו CI ופריסה פרטית.

בדקו .gitignore, tests, secrets, IAM, max instances ו-rollback.

תוצאה: קודם בדיקות, אחר כך deploy מורשה.

רמז: 

פתרון:

```
Tests → image → staging → review → private deploy → monitor → rollback
```

## PRO23-9 — Portfolio README

כתבו מסמך שמסביר בחירות.

פתחו README לגמר והוסיפו הוראות הרצה, תרשים, מגבלות ודוח בדיקות.

תוצאה: אדם אחר יכול להפעיל mock ללא מפתח.

רמז: 

פתרון:

```
Problem → Architecture → Setup → Tests → Results → Limitations
```

## PRO23-10 — ראיון ותרגול המשך

הסבירו מערכת בדקה אחת ואז שני כשלי אפשריים.

הציגו לחבר, תקנו את החלק שאינו מובן, רשמו נושאים לשיפור.

תוצאה: הסבר עצמאי בלי להקריא, כולל פשרות.

רמז: 

פתרון:

```
I built a grounded Q&A app. I evaluated retrieval and answers. I enforce ACLs and measure latency. Failure: missing source → abstain.
```
