---
name: ai-job-hunter
description: 本地独立运行的 AI 自动求职与企业联络智能体工作流。当用户要求初始化求职环境、启动隔离求职 Chrome、扫描或导入招聘 JD、按能力证据匹配岗位、定制单页简历、起草去 AI 味打招呼话术、发送求职消息或监听 HR 简历附件请求时使用。
---

# AI Job Hunter — 自动求职智能体技能

本技能驱动本地开源工具 `jobagent`，帮助用户在自己电脑的独立数据空间（Windows: `%LOCALAPPDATA%\AIJobHunter`，macOS: `~/Library/Application Support/AIJobHunter`，Linux: `~/.local/share/ai-job-hunter`）完成全流程求职辅助。

## 核心硬规则

1. **浏览器隔离**：只使用 **Google Chrome** 受托管独立实例（`python -m jobagent browser`），严禁调用 Microsoft Edge 或接管用户日常主浏览器。
2. **禁止编造经历**：对外沟通和简历定制严格基于用户真实能力证据（`profile.json` / `master_resume.json` 中的 A/B 级证据），不夸大、不虚构。
3. **去 AI 味自然沟通**：打招呼控制在 50～95 字，一条消息只讲一件真实做成的事，不透露 AI 或脚本身份。
4. **先防重、先演练**：联络前必须核查联系历史数据库；`jobagent send` 默认演练模式，只有在用户明确确认发送时才加 `--send`。
5. **隐私安全**：绝不读取或提交个人配置文件、简历 PDF/DOCX、Cookie 或 SQLite 数据库到公开仓库。

## 常用指令映射

| 用户意图 | 执行命令 |
| :--- | :--- |
| 首次初始化本地数据目录 | `python -m jobagent init` |
| 启动专属隔离 Chrome（供用户登录招聘平台） | `python -m jobagent browser` |
| 检查浏览器连接与风控状态 | `python -m jobagent probe` |
| 一键运行全量抓取、去重与匹配管线 | `python -m jobagent run` |
| 按关键词与城市扫描岗位 | `python -m jobagent scan --query "<关键词>" --city "<城市>"` |
| 补抓 JD 正文并打分排序 | `python -m jobagent detail` / `python -m jobagent rank` |
| 拆解岗位要求 / 定制简历 | `python -m jobagent analyze --job <ID>` / `python -m jobagent resume --job <ID>` |
| 生成打招呼草稿 / 演练或发送 | `python -m jobagent draft --show 5` / `python -m jobagent send` |
| 启动本地 WebUI 管理面板 | `python -m jobagent ui` |
| 监听 HR 消息与安全处理简历附件请求 | `python -m jobagent listen --interval 6` |
| 查看当前数据库与进度概况 | `python -m jobagent status` |

## 首次运行检查清单

1. 若 `python -m jobagent status` 报错缺少依赖，先引导用户安装：`pip install -e .` 或 `pip install -r requirements.txt`（Windows 可运行 `.\setup_windows.ps1`）。
2. 若尚未初始化个人资料，先运行 `python -m jobagent init`，提示用户编辑本地数据目录中的 `config.toml`、`profile.json` 和 `master_resume.json`。
3. 所有涉及真实发消息、同意简历附件的操作，先确认用户本机 Chrome 已登录对应招聘账号，并在高风险动作前向用户明确说明。
