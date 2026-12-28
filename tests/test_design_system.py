"""Verify senior standards integration without running a live UI or AI model."""
import json
import subprocess
import sys
import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent

class SeniorDesignSystem(unittest.TestCase):
    def test_shared_reference_links(self):
        base=ROOT/"references"/"design-system"
        skill=ROOT/"skills"/"ui-design-system"/"references"
        for p in base.iterdir():
            self.assertTrue((skill/p.name).is_symlink(),p)
            self.assertEqual((skill/p.name).resolve(),p.resolve())
    def test_manifest_and_review(self):
        catalog=json.loads((ROOT/"references"/"designing-interfaces"/"pattern-catalog.json").read_text())
        standards=[p for p in catalog["patterns"] if p["reference"].startswith("references/design-system/")]
        self.assertEqual(len(standards),12)
        self.assertEqual(len(catalog["patterns"]),122)
        result=subprocess.run([sys.executable,str(ROOT/"scripts"/"ux-ui-review.py"),"--skill","ui-design-system","--phase","before","--task","tái sử dụng component, color variable và text style","--format","json"],capture_output=True,text=True,check=True)
        data=json.loads(result.stdout)
        self.assertTrue(any(x["reference"].startswith("references/design-system/") for x in data["candidate_patterns"]))
        self.assertIn("Reuse-first component decision framework",[x["pattern"] for x in data["candidate_patterns"]])
        self.assertTrue(any("Reuse" in s or "reuse" in s for s in data["acceptance_checklist"]))
    def test_example_token_aliases(self):
        text=(ROOT/"references"/"design-system"/"tokens.example.css").read_text()
        keys=set(re.findall(r"(--[\w-]+)\s*:",text))
        refs=set(re.findall(r"var\((--[\w-]+)\)",text))
        self.assertFalse(refs-keys,"Unresolved sample token aliases")
    def test_example_palette_text_contrast(self):
        def lum(hexcode):
            v=[int(hexcode[i:i+2],16)/255 for i in (1,3,5)]
            v=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in v]
            return sum(a*b for a,b in zip(v,(0.2126,0.7152,0.0722)))
        # Illustrative text color pairs only; not a rendered accessibility audit.
        for a,b in [("#ffffff","#2563eb"),("#ffffff","#1d4ed8"),("#ffffff","#1e40af"),("#0f172a","#f8fafc"),("#334155","#ffffff"),("#991b1b","#fee2e2"),("#ffffff","#0f172a"),("#e2e8f0","#334155"),("#fca5a5","#450a0a")]:
            lo,hi=sorted((lum(a),lum(b)))
            self.assertGreaterEqual((hi+.05)/(lo+.05),4.5,(a,b))
if __name__=="__main__":unittest.main()
