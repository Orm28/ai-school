# Tool Calling, LangChain ו-MCP — 10 תרגילים

## PRO25-1 — כלי read-only

קראו את כמות ספר Moon.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: 2

רמז: 

פתרון:

```
from tools_demo import lookup_book
print(lookup_book("moon"))
```

## PRO25-2 — Schema לפי חתימת פונקציה

הציגו חתימה ותיאור.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: book: str ומסמך תיאור

רמז: 

פתרון:

```
import inspect
from tools_demo import lookup_book
print(inspect.signature(lookup_book),lookup_book.__doc__)
```

## PRO25-3 — JSON Tool Call

המירו תוכנית JSON לקריאה מאומתת.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: ToolResult(ok=True, value=2)

רמז: 

פתרון:

```
import json
from tools_demo import call_tool
x=json.loads('{"name":"lookup_book","args":{"book":"moon"}}')
print(call_tool(x["name"],x["args"]))
```

## PRO25-4 — תוספת פרמטר אסור

נסו שיועבר פרמטר admin.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: ok=False

רמז: 

פתרון:

```
from tools_demo import call_tool
print(call_tool("lookup_book",{"book":"moon","admin":True}))
```

## PRO25-5 — טיפוס שגוי

נסו מספר במקום מחרוזת.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: ok=False

רמז: 

פתרון:

```
from tools_demo import call_tool
print(call_tool("lookup_book",{"book":42}))
```

## PRO25-6 — כלי לא קיים

וודאו allowlist.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: ok=False

רמז: 

פתרון:

```
from tools_demo import call_tool
print(call_tool("send_email",{}))
```

## PRO25-7 — תוצאה לא מוכרת

הבדילו בין stock אפס ל-unknown.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: 0 unknown

רמז: 

פתרון:

```
from tools_demo import lookup_book
print(lookup_book("sun"),lookup_book("unlisted"))
```

## PRO25-8 — Tool Calling אמיתי · אופציונלי

הריצו את real_agent.py עם ספק מורשה.

התקינו langchain/langchain-openai, הגדירו משתני סביבה לפי השיעור והריצו python real_agent.py. בלי מפתח, הריצו תרגיל JSON 3.

תוצאה: תשובת מודל משתנה, רצוי 2 לאחר שימוש בכלי.

רמז: 

פתרון:

```
python -m pip install langchain langchain-openai
python real_agent.py
```

## PRO25-9 — MCP Server + Client · אופציונלי

הריצו לקוח שמגלה כלי MCP.

התקינו mcp[cli] ואז python mcp_client.py. הקוד מפעיל את השרת בעצמו.

תוצאה: רשימת get_stock ותוצאה 2, אם SDK תואם.

רמז: 

פתרון:

```
python -m pip install "mcp[cli]"
python mcp_client.py
```

## PRO25-10 — כלים ותיחום

תכננו חיבור API חיצוני לקריאה בלבד.

כתבו schema, allowlist, timeout, הרשאות ודרך לשגיאת כלי. אין לחבר חשבון או לפרסם webhook.

תוצאה: גבול ברור בין המודל לשרת.

רמז: 

פתרון:

```
Tool name: read_public_policy
Args: policy_id (string)
Server: auth + validation + timeout
Result: text + source
No writes
```
