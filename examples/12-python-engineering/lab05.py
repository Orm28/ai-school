def validate(q: str) -> str:
    if not q.strip(): raise ValueError("empty")
    return q.strip()
try: print(validate(" "))
except ValueError as e: print(e)
