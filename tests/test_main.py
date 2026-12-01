import unittest
from main import parse_cards,dedupe,render
class Tests(unittest.TestCase):
 def test_unfold(self):
  c=parse_cards("BEGIN:VCARD\nFN:Matin\n NOTE\nEND:VCARD")
  self.assertEqual(c[0][1],"FN:MatinNOTE")
 def test_merge_email(self):
  s="BEGIN:VCARD\nFN:A\nEMAIL:a@x.test\nEND:VCARD\nBEGIN:VCARD\nFN:B\nEMAIL:A@x.test\nTEL:1234567890\nEND:VCARD"
  out,n=dedupe(parse_cards(s));self.assertEqual(n,1);self.assertEqual(len(out),1);self.assertTrue(any(x.startswith("TEL:") for x in out[0]))
 def test_render(self):self.assertIn("END:VCARD",render([["BEGIN:VCARD","END:VCARD"]]))
