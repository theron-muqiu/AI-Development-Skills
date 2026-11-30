"""Guard the bug-handling bundle's resources and workflow contracts."""

import unittest

from ai_devlop.cli import REQUIRED_ASSETS, load_payload


class BugSkillTests(unittest.TestCase):
    def test_bug_templates_are_required_and_packaged(self):
        payload = load_payload()
        for name, filename in (("ai-bug-analyze", "Bug分析报告.md"),
                               ("ai-bug-fix", "Bug修复记录.md")):
            with self.subTest(skill=name):
                self.assertEqual(REQUIRED_ASSETS[name], (filename,))
                definition = payload[name]["SKILL.md"].decode("utf-8")
                template = payload[name]["assets/" + filename].decode("utf-8")
                self.assertIn("ai-dev-docs/bugs/", definition)
                self.assertIn(filename, definition)
                self.assertIn("BUGYYYYMMDD-XXX" if name == "ai-bug-analyze" else "Bug分析报告.md", definition)
                self.assertIn("Bug 编号", template)

    def test_bug_analyze_read_only_and_existence_verdict_contract(self):
        payload = load_payload()
        definition = payload["ai-bug-analyze"]["SKILL.md"].decode("utf-8")
        template = payload["ai-bug-analyze"]["assets/Bug分析报告.md"].decode("utf-8")
        for keyword in ("确认存在", "不存在", "待确认", "修复方案", "严禁修改任何业务代码"):
            self.assertIn(keyword, definition)
        for keyword in ("存在性判定", "根因分析", "修复方案", "验证建议"):
            self.assertIn(keyword, template)

    def test_bug_fix_requires_analyze_report_and_gates(self):
        payload = load_payload()
        definition = payload["ai-bug-fix"]["SKILL.md"].decode("utf-8")
        for keyword in ("ai-bug-analyze", "Bug分析报告.md", "Bug修复记录.md", "不存在", "待确认"):
            self.assertIn(keyword, definition)


if __name__ == "__main__":
    unittest.main()
