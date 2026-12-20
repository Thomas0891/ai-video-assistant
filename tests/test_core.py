import unittest, sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent))
from core import analyse, answer_question, parse_transcript, SAMPLE
class T(unittest.TestCase):
 def test_parse_srt(self): self.assertEqual(len(parse_transcript(SAMPLE)),4)
 def test_summary(self):
  d=analyse(SAMPLE); self.assertTrue(d["summary"]); self.assertGreater(d["word_count"],20)
 def test_qa_grounded(self):
  d=analyse(SAMPLE); a=answer_question("How is evaluation done precision recall?",d["chunks"])
  self.assertIn("precision",a["answer"].lower()); self.assertIsNotNone(a["timestamp"])
 def test_qa_unknown(self):
  d=analyse(SAMPLE); a=answer_question("quantum cooking recipe",d["chunks"]); self.assertEqual(a["confidence"],0)
if __name__=="__main__": unittest.main()
