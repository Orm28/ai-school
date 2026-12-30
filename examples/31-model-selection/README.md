# בחירת מודל AI: OpenAI, Gemini, Claude ומודלים מקומיים
## התחלה ללא מפתח
פתחו את התיקייה ב-VS Code. Terminal → New Terminal. התקינו Python אם טרם התקנתם (פרק 0).
הריצו python lab01.py עד lab07.py. אין צורך בחבילות או בתשלום.
## חיבור אמיתי (רשות)
1. python -m venv .venv
2. Windows PowerShell: .venv\Scripts\Activate.ps1 (אם חסום, השתמשו ב-.venv\Scripts\python.exe במקום python).
   macOS/Linux: source .venv/bin/activate
3. python -m pip install -r requirements.txt
4. צרו מפתח רק אצל ספק מורשה: OpenAI platform, Google AI Studio, Claude Console.
   בדקו מכסות, מחיר וזמינות. מנוי צ'אט אינו בהכרח זיכוי API.
5. הגדירו משתני סביבה בטרמינל, לא בקוד. PowerShell: $env:OPENAI_API_KEY="YOUR_KEY",
   $env:OPENAI_MODEL="gpt-6.2-sol". macOS/Linux: export OPENAI_API_KEY="YOUR_KEY"
   ואז export OPENAI_MODEL="gpt-6.2-sol". ל-Gemini: GEMINI_API_KEY, GEMINI_MODEL;
   ל-Claude: ANTHROPIC_API_KEY, ANTHROPIC_MODEL. ראו .env.example לשמות דוגמה.
   הקובץ .env.example הוא תיעוד בלבד; live.py קורא משתני סביבה ולא טוען אותו.
6. python live.py openai (או gemini / claude). בחרו רק ספק אחד. אל תשלחו מידע רגיש.
7. סגרו את הטרמינל לאחר הניסוי; אל תעלו מפתחות ל-Git. 
## בחינת מודל מקומי (אופציונלי)
התקינו Ollama מ-https://ollama.com/download; בדקו זיכרון פנוי, דיסק ורישיון.
לדוגמה ollama run llama3.2:1b (הורדה נדרשת; לאחר מכן אפשר לעבוד מקומית אם אין חיבור ענן).
מודל קטן אינו בהכרח איכותי בעברית. נסו רק נתוני דמה.
## מקורות רשמיים — נבדקו 30.12.2026
- https://developers.openai.com/api/docs/models
- https://ai.google.dev/gemini-api/docs/models
- https://ai.google.dev/gemini-api/docs/quickstart
- https://platform.claude.com/docs/en/models/overview
- https://ollama.com/library
- https://docs.mistral.ai/models
