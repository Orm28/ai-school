import unittest
def answer(q): return "known" if q=="hours" else "unknown"
class Tests(unittest.TestCase):
    def test_known(self): self.assertEqual(answer("hours"),"known")
    def test_missing(self): self.assertEqual(answer("coffee"),"unknown")
if __name__=="__main__": unittest.main()
