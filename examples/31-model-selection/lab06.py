from router import mock_ask
for p in ["openai","gemini","claude"]:
    print(mock_ask(p,"מתי פתוח?"))