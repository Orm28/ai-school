import unittest
from guard import safe_run,tool_call
class TestGuard(unittest.TestCase):
    def test_allow(self):self.assertEqual(safe_run([("read_hours",{})])["status"],"done")
    def test_block(self):self.assertEqual(safe_run([("delete_all",{})])["status"],"blocked")
    def test_budget(self):self.assertEqual(safe_run([("read_hours",{})]*4)["status"],"limit")
    def test_identity(self):self.assertFalse(tool_call("read_hours",{},identity="unknown")["ok"])
if __name__=="__main__":unittest.main()
