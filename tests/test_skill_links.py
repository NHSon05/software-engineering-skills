"""Every skill must exist, be registered for both CLIs, and have working links."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
BASES=("skills",".claude/skills",".agents/skills")

class SkillLinks(unittest.TestCase):
    def test_every_skill_is_registered(self):
        catalog=json.loads((ROOT/"references/designing-interfaces/pattern-catalog.json").read_text(encoding="utf-8"))
        for name in {*catalog["skills"],*(p.name for p in (ROOT/"skills").iterdir() if p.is_dir())}:
            for base in BASES:
                with self.subTest(skill=name,base=base):
                    self.assertTrue((ROOT/base/name/"SKILL.md").is_file())
    def test_no_broken_symlinks(self):
        broken=[str(p.relative_to(ROOT)) for base in BASES for p in (ROOT/base).rglob("*") if p.is_symlink() and not p.exists()]
        self.assertEqual(broken,[])
if __name__=="__main__":unittest.main()
