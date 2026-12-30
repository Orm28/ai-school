# פרויקט הגמר · ספרייה חכמה

חבילה זו כוללת את קבצי השרת והלקוח הדרושים לפרויקט הסיום בלבד. אין צורך להוריד מחדש את שאר התרגילים.
1. פתחו את lab, הריצו npm install ואז node server.mjs. ברירת מחדל mock (ללא מפתח).
2. פתחו טרמינל חדש מתוך web, הריצו npm install ואז npm run dev. פתחו את הכתובת שהופיעה.
3. שאלו "מתי הספרייה פתוחה?" ובדקו תשובה ומקור.
4. לשימוש אמיתי: הפעילו Qdrant כפי שמוסבר בפרק Vector DB; הגדירו AI_MODE=real, OPENAI_API_KEY, OPENAI_MODEL ו-OPENAI_EMBED_MODEL בקובץ lab/.env לפי .env.example. הריצו node --env-file=.env server.mjs. הדבר דורש חשבון מורשה ועלול לעלות כסף.
5. אל תפרסמו את השרת המקומי, Qdrant או מפתחות API. עצרו עם Ctrl+C.
