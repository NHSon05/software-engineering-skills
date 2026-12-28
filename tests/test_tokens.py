"""The shipped palette must pass contrast, and the checker must catch a bad one."""
import importlib.util
import unittest
from pathlib import Path
SKILL=Path(__file__).resolve().parent.parent/"skills"/"ui-component-builder"
spec=importlib.util.spec_from_file_location("check_tokens",SKILL/"scripts"/"check_tokens.py")
check=importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
CSS=(SKILL/"assets"/"tokens.css").read_text(encoding="utf-8")

class Tokens(unittest.TestCase):
    def test_known_ratios(self):
        self.assertAlmostEqual(check.contrast((0,0,0),(1,1,1)),21)
        self.assertAlmostEqual(check.contrast((0x76/255,)*3,(1,1,1)),4.54,places=2)
    def test_shipped_palette_passes(self):
        self.assertEqual(check.failures(CSS),[])
    def test_low_contrast_is_reported_per_theme(self):
        bad=check.failures(CSS.replace("--danger: var(--palette-danger-700)","--danger: var(--palette-danger-300)"))
        self.assertTrue(bad)
        self.assertTrue(all(x.startswith("light: danger") for x in bad),bad)
    def test_missing_token_is_an_error(self):
        with self.assertRaises(ValueError): check.failures(CSS.replace("--ring:","--rong:"))
if __name__=="__main__":unittest.main()
