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
