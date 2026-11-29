"""验证 CLI 关键子命令（含 run）、打包元数据与多智能体导入入口的完整性。"""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from unittest import mock

from jobagent import cli, outreach

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestCLIAndPackaging(unittest.TestCase):
    def test_cli_run_subcommand_registered_and_dispatches(self):
        parser = cli.build_parser()
        args = parser.parse_args(["run"])
        self.assertEqual(args.command, "run")
        self.assertIs(args.func, cli.cmd_run)

        with mock.patch("jobagent.scheduler.control", return_value={"ok": True, "found": 0}) as mocked:
            rc = cli.cmd_run(args)
        self.assertEqual(rc, 0)
        mocked.assert_called_once_with("run")

    def test_outreach_statement_endings_have_no_hardcoded_author_city(self):
        for ending in outreach.STATEMENT_ENDINGS:
            self.assertNotIn("泉州", ending)

    def test_greeter_and_materials_have_no_personal_author_project_numbers(self):
        greeter_src = (REPO_ROOT / "jobagent/greeter.py").read_text(encoding="utf-8")
        materials_src = (REPO_ROOT / "jobagent/materials.py").read_text(encoding="utf-8")
        for forbidden in ("35 项", "20 条用例", "七个页面", "七页面", "六十多项", "财务对账"):
            self.assertNotIn(forbidden, greeter_src, f"greeter.py 仍含作者个人细节: {forbidden}")
        self.assertNotIn("岗位匹配与材料生成这条流水线", materials_src)

    def test_boss_send_greeting_dry_run_never_clicks_start_chat(self):
        from jobagent.adapters.boss import BossAdapter

        fake_session = mock.MagicMock()
        fake_session.evaluate.return_value = "a.btn-startchat"
        adapter = BossAdapter(fake_session, verbose=False)
        with mock.patch.object(adapter, "check_block", return_value=None):
            res = adapter.send_greeting(
                {"external_id": "123", "url": "https://www.zhipin.com/job_detail/123.html", "company": "测试公司"},
                "测试话术",
                dry_run=True,
            )
        self.assertEqual(res["status"], "dry-run")
        # 确保演练模式只查询按钮，不执行 el.click()
        eval_calls = [str(c.args[0]) for c in fake_session.evaluate.call_args_list if c.args]
        self.assertTrue(eval_calls)
        self.assertFalse(any("el.click()" in js for js in eval_calls))

    def test_cli_send_supports_custom_job_and_text(self):
        parser = cli.build_parser()
        args = parser.parse_args(["send", "--job", "42", "--text", "按JD定制的话术"])
        self.assertEqual(args.command, "send")
        self.assertEqual(args.job, 42)
        self.assertEqual(args.text, "按JD定制的话术")
        self.assertFalse(args.send)

    def test_open_source_and_agent_import_files_exist_and_valid(self):
        for rel in ("LICENSE", "pyproject.toml", "AGENTS.md", "GEMINI.md", "plugin.json", "skills/ai-job-hunter/SKILL.md"):
            self.assertTrue((REPO_ROOT / rel).is_file(), f"缺少文件: {rel}")

        plugin = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin.get("name"), "ai-job-hunter")
        self.assertTrue(plugin.get("description"))

        skill_text = (REPO_ROOT / "skills/ai-job-hunter/SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill_text.startswith("---"))
        self.assertIn("name: ai-job-hunter", skill_text)
        self.assertIn("description:", skill_text)


if __name__ == "__main__":
    unittest.main()
