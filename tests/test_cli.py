import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class Reports(unittest.TestCase):
    def test_examples(self):
        for i, (text, expected) in enumerate(json.loads((ROOT / "tests/cases.json").read_text())):
            with self.subTest(case=i):
                p = subprocess.run([sys.executable, str(ROOT / "src/main.py")],
                                   input=text, text=True, capture_output=True, timeout=5)
                if expected is None:
                    self.assertEqual(p.returncode, 2)
                    self.assertFalse(p.stdout)
                else:
                    self.assertEqual(p.returncode, 0, p.stderr[:160])
                    self.assertEqual(json.dumps(json.loads(p.stdout), sort_keys=True),
                                     json.dumps(expected, sort_keys=True))
