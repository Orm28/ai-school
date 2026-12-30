# פרק 2 · FastAPI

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

- first-api: התרגילים הראשונים ונתיבי GET.
- books-api: יצירה, קריאה, אימות קלט ושגיאות.
- smart-library: תרגיל בדיקות 10. בתוך התיקייה התקינו requirements-dev.txt והריצו python -m pytest.
- exercises-he.md: תרגילים ופתרונות.
