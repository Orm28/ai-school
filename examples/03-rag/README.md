# פרק 3 · RAG

פתחו תיקייה רלוונטית מתוך החבילה ב-VS Code. פתחו טרמינל באותה תיקייה.
```sh
python -m venv .venv
```
Windows Command Prompt: `.venv\Scripts\activate.bat`; macOS/Linux: `source .venv/bin/activate`.
```sh
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```
פתחו http://127.0.0.1:8000/docs. עצרו עם Ctrl+C לפני הפעלת שרת אחר.

פתחו smart-library והפעילו את השרת המקומי. POST /ask מחזיר מקור לפי התאמת טקסט, ללא מודל שפה. לגרסה גנרטיבית אופציונלית קראו שיעור 12 באתר: דרוש חשבון API פעיל; אל תכתבו סודות בקוד. התרגילים על חיפוש, Top-K והיעדר מידע מופיעים ב-exercises-he.md.

### שדרוג אופציונלי ל-Gemini
בתוך smart-library התקינו requirements-gemini.txt. הגדירו את GEMINI_API_KEY ואת GEMINI_MODEL בסביבת העבודה מחוץ לקוד, כמוסבר בשיעור 12, והפעילו python -m uvicorn main_gemini:app --reload. דרוש חשבון מורשה ועשוי להיות חיוב.
