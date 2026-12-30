import os
os.environ["DEMO_API_KEY"]="local-demo"
from fastapi.testclient import TestClient
from main import app
c=TestClient(app)
assert c.get("/health").json()["ok"]
assert c.post("/ask",json={"question":"hello"}).status_code==401
assert c.post("/ask",json={"question":"hello"},headers={"x-api-key":"local-demo"}).status_code==200
print("3 checks passed")
