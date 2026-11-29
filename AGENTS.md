# AI Job Hunter — 通用智能体工作区规范

本项目支持 Antigravity、Claude Code、Codex、Cursor 等主流 AI 编程智能体直接打开或导入使用。详细命令与触发流程见 `skills/ai-job-hunter/SKILL.md`。

## 核心硬规则

1. **回复语言**：默认使用简体中文（跟随用户语言）。
2. **浏览器规范**：所有页面抓取、登录态保持与消息操作必须使用受托管的 **Google Chrome** 独立实例（`127.0.0.1` 动态端口），严禁启动或接管 Microsoft Edge。
3. **沟通纪律**：
   - 不暴露 AI / 脚本身份；
   - 不编造简历或交付经历，只引用用户 `profile.json` / `master_resume.json` 中的真实证据；
   - 首条打招呼控制在 50～95 字，口语自然，一条消息只讲一件真实做成的事；
   - 发送前必须查重，默认走演练模式，经用户明确确认后才执行真实发送。
4. **独立本地数据隔离**：
   - 个人配置、简历、数据库与浏览器配置均存于操作系统标准数据目录（Windows: `%LOCALAPPDATA%\AIJobHunter`，macOS: `~/Library/Application Support/AIJobHunter`，Linux: `~/.local/share/ai-job-hunter`），绝不写入或提交至代码仓库。
