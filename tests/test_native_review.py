"""Synthetic native hook payload tests; no API, model, or live CLI access."""
import json
import subprocess
import sys
import unittest
import uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SCRIPT=ROOT/"hooks"/"native-review.py"

class NativeReview(unittest.TestCase):
    def setUp(self):
        self.session=uuid.uuid4().hex
    def call(self,host,event,**data):
        base={"session_id":self.session,"cwd":str(ROOT),"hook_event_name":event}
        base.update(data)
        p=subprocess.run([sys.executable,str(SCRIPT),"--host",host],input=json.dumps(base),text=True,capture_output=True,check=True)
        result=json.loads(p.stdout)
        self.assertNotIn("systemMessage",result)
        return result
    def tearDown(self):
        for host in ("codex","claude"):self.call(host,"SessionEnd")
    def test_codex_explicit_and_once_only(self):
        before=self.call("codex","UserPromptSubmit",prompt="$ui-layout design a dashboard",turn_id="t1")
        self.assertIn("BEFORE",before["hookSpecificOutput"]["additionalContext"])
        stop=self.call("codex","Stop",turn_id="t1",stop_hook_active=False)
        self.assertEqual(stop["decision"],"block")
        self.assertEqual(self.call("codex","UserPromptSubmit",prompt=stop["reason"],turn_id="t2"),{})
        self.assertEqual(self.call("codex","Stop",turn_id="t2",stop_hook_active=True),{})
    def test_codex_implicit_read(self):
        self.assertEqual(self.call("codex","UserPromptSubmit",prompt="Improve layout"),{})
        self.assertEqual(self.call("codex","PostToolUse",tool_name="Bash",tool_input={"command":"echo skills/ui-layout/SKILL.md"},tool_response="skills/ui-layout/SKILL.md"),{})
        signal=dict(tool_name="Bash",tool_input={"command":"cat .agents/skills/ui-layout/SKILL.md"},tool_response="---\nname: ui-layout\ndescription: foo\n---")
        self.assertIn("BEFORE",self.call("codex","PostToolUse",**signal)["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(self.call("codex","PostToolUse",**signal),{})
        self.assertEqual(self.call("codex","Stop",stop_hook_active=False)["decision"],"block")
    def test_claude_slash_and_skill_tool(self):
        self.call("claude","UserPromptSubmit",prompt="Design interaction")
        direct=self.call("claude","UserPromptExpansion",command_name="ui-layout",command_args="design dashboard")
        self.assertIn("ui-layout",direct["hookSpecificOutput"]["additionalContext"])
        implicit=self.call("claude","PostToolUse",tool_name="Skill",tool_input={"skill":"ui-forms-and-controls"},tool_response="loaded")
        self.assertIn("ui-forms-and-controls",implicit["hookSpecificOutput"]["additionalContext"])
        stop=self.call("claude","Stop",stop_hook_active=False)
        self.assertIn("ui-layout, ui-forms-and-controls",stop["reason"])
        self.assertEqual(self.call("claude","Stop",stop_hook_active=True),{})
    def test_no_skill_no_gate(self):
        self.assertEqual(self.call("codex","UserPromptSubmit",prompt="Fix a backend bug"),{})
        self.assertEqual(self.call("codex","Stop",stop_hook_active=False),{})
    def test_manual_fallback_registration(self):
        self.call("codex","UserPromptSubmit",prompt="Improve navigation")
        result=self.call("codex","PostToolUse",tool_name="Bash",tool_input={"command":"python3 skills/ux-navigation/scripts/review.py --skill ux-navigation --phase before --task 'Improve navigation'"},tool_response="**State:** review_plan")
        self.assertEqual(result,{})
        self.assertEqual(self.call("codex","Stop",stop_hook_active=False)["decision"],"block")
    def test_other_hook_already_continued(self):
        self.call("claude","UserPromptSubmit",prompt="/ui-layout design page")
        self.assertEqual(self.call("claude","Stop",stop_hook_active=True),{})
    def test_new_turn_does_not_inherit_activation(self):
        self.call("codex","UserPromptSubmit",prompt="$ui-layout first task")
        self.call("codex","UserPromptSubmit",prompt="Unrelated new task")
        self.assertEqual(self.call("codex","Stop",stop_hook_active=False),{})
if __name__=="__main__":unittest.main()
