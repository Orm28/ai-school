import os,unittest
os.environ["AGENT_MODE"]="mock"
from fastapi.testclient import TestClient
from main import app
class TestAgentAPI(unittest.TestCase):
    def setUp(self):self.c=TestClient(app)
    def ask(self,q):return self.c.post("/api/ask",json={"question":q})
    def test_hours(self):
        r=self.ask("מתי הספרייה פתוחה?")
        self.assertEqual(r.status_code,200);self.assertEqual(r.json()["sources"][0]["id"],"hours")
    def test_loans(self):self.assertEqual(self.ask("כמה ספרים?").json()["sources"][0]["id"],"loans")
    def test_unknown(self):self.assertEqual(self.ask("מחיר קפה").json()["status"],"unknown")
    def test_draft(self):self.assertEqual(self.ask("פתח פנייה").json()["status"],"needs_review")
    def test_invalid(self):self.assertEqual(self.ask("a").status_code,422)
    def test_home(self):self.assertEqual(self.c.get("/").status_code,200)
if __name__=="__main__":unittest.main()
