import os
os.environ["WEBHOOK_DEMO_TOKEN"]="local-demo"
from fastapi.testclient import TestClient
from main import app
c=TestClient(app);h={"x-demo-token":"local-demo"};data={"event_id":"test","question":"hours"}
assert c.post("/webhook",headers=h,json=data).json()["status"]=="accepted"
assert c.post("/webhook",headers=h,json=data).json()["status"]=="duplicate"
print("pass")
