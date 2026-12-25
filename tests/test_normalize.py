import unittest
from normalize import normalize
class Tests(unittest.TestCase):
 def test_capitalizes_and_adds_period(self): self.assertEqual(normalize("hello there")["normalized"],"Hello there.")
 def test_preserves_filler(self): self.assertIn("uh",normalize("we uh agree")["normalized"])
 def test_flags_ambiguous_date(self): self.assertIn("ambiguous_date_format_review",normalize("date 12/03/2026")["flags"])
if __name__=="__main__": unittest.main()
