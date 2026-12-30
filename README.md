# AI School · הקורס המלא
קורס בעברית למתחילים ללא רקע בתכנות: 31 פרקי לימוד, 310 תרגילים, כולל הקדמה לבינה מלאכותית ולמבנה האתר, וכן מסלול סוכני AI ופרויקט גמר תחת אותו מאגר.

## פתיחה מקומית
פתחו index.html שבשורש המאגר, או ישירות docs/index.html בדפדפן. כל פרק מציג כפתור הורדת ZIP עצמאי. אין ZIP כולל של תרגילי התלמידים להורדה באתר.
אם מעדיפים שרת מקומי: `python -m http.server 8080 --directory docs` ופתיחת http://localhost:8080.

## מבנה
```
ai-school/
├── index.html (כניסה לאתר)
├── README.md
├── .gitignore
├── docs/
│   ├── index.html
│   ├── .nojekyll
│   ├── assets/
│   │   ├── course.css
│   │   └── course.js
│   └── downloads/
│       ├── 00-introduction.zip
│       ├── 01-rest-api.zip
│       ├── 02-fastapi.zip
│       ├── 03-rag.zip
│       ├── 04-gcp.zip
│       ├── 05-nodejs.zip
│       ├── 06-llm.zip
│       ├── 07-prompts.zip
│       ├── 08-vector-db.zip
│       ├── 09-langchain.zip
│       ├── 10-react.zip
│       ├── 11-final-project.zip
│       ├── 12–23: פרקי מסלול AI Engineer (ZIP נפרד לכל פרק)
│       └── 24–30: פרקי סוכני AI ופרויקט הגמר
└── examples/
    ├── 00-introduction/
    ├── 01-rest-api/
    ├── ... (תיקייה נפרדת עבור כל פרק)
    ├── 11-final-project/
    ├── 24-agent-from-scratch/
    ├── ... (פרקי הסוכנים)
    └── 30-agent-capstone/ (פרויקט הגמר עם סוכן AI)
```
docs/downloads מכילה את קבצי ההורדה הנפרדים; examples מכילה את המקור של כל קובץ ZIP לעריכה. לאחר שינוי קוד של פרק, ארזו מחדש ZIP מאותה תיקייה וודאו ששמו תואם לקישור ב-HTML.

## Git/GitHub Pages
צרו מאגר ריק ב-GitHub בשם ai-school והריצו בטרמינל מתוך התיקייה שחילצתם:
```sh
git init
git branch -M main
git add .
git status --short
git commit -m "Publish AI School course"
git remote add origin https://github.com/YOUR_USER/ai-school.git
git push -u origin main
```
החליפו YOUR_USER בשם המשתמש שלכם. ב-GitHub: Settings → Pages → Deploy from a branch → main → /docs → Save. כתובת האתר תוצג לאחר הפרסום. הקבצים היחסיים ב-docs/downloads יוגשו עם האתר.
GitHub Pages הוא אירוח סטטי, לא מפעיל Python, Node.js, Qdrant או מודל AI. הקריאות האמיתיות ל-API והפריסה לענן דורשות סביבת עבודה, הרשאות ולפעמים תשלום.
לעולם אל תעלו .env, מפתחות API או מסמכים פרטיים. הפעילו בדיקת git status לפני קומיט. קבצי .env.example מכילים ערכי דמה בלבד.

## מסלול מקצועי והצלבת סילבוס
באתר יש טבלת כיסוי מול עמוד הקורס הפומבי של חשיפה באוניברסיטה הפתוחה. זו תוכנית לימוד עצמאית ולא תעודה רשמית. כלי SaaS, מודלים חיים וענן אופציונליים ולא נבדקו בחשבונות פעילים. AWS מוצג ברמת היכרות ותכנון.

פרקים מקצועיים: Python/OOP/TDD, FastAPI מתקדם, SQL/NoSQL, ML, DL, RAG מתקדם, Evaluation, Agents, AI-assisted UI, Automation, DevOps ו-System Design.

## התמחות AI Agents
פרקים 24–30: סוכן ראשון ללא חבילות, Tool Calling/MCP, Memory/State/LangGraph, Agentic RAG, Multi-Agent, בדיקות/Guardrails ופרויקט API + UI. 70 תרגילים נוספים. לכל פרק ZIP עצמאי תחת docs/downloads, וקוד המקור נמצא ב-examples. פרויקט הסיום החדש הוא מקומי, במצב mock ללא מפתח; מודל חי אופציונלי.

## פרויקט אחד, כל שלבי הלמידה
אין צורך ליצור מאגר נפרד לסוכני AI. כל מסלולי הלימוד וקוד הסוכן נמצאים כאן. בתפריט האתר בחרו ״כל פרויקטי הלימוד״. פרק 30 מדגים גרסה עצמאית של ספרייה חכמה עם סוכן; הוא אינו שרת שמופעל אוטומטית ב-GitHub Pages.

## בחירת מודל (פרק 31, מופיע אחרי LLM)
OpenAI, Gemini, Claude ומודלים מקומיים; קוד, 10 תרגילים, הערכה והשוואה. נמצא ב-examples/31-model-selection וב-ZIP ייעודי באתר.
