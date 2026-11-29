<div align="center">

# 🎯 AI Job Hunter

**把你的 AI 智能体变成全自动本地求职助手（Antigravity / Claude Code / Codex / Cursor 通用）**

*Turn your AI coding agent into a local, privacy-first job hunting assistant — real Chrome CDP isolation, multi-source JD scraping, JD-tailored human-like outreach, and 9-layer safe resume-request handling.*

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-10B981?style=flat-square" alt="MIT License">
  <img src="https://img.shields.io/badge/Agents-Antigravity%20%7C%20Claude%20Code%20%7C%20Codex-6366F1?style=flat-square" alt="AI Agents">
  <img src="https://img.shields.io/badge/Browser-Isolated%20Chrome%20CDP-4285F4?style=flat-square&logo=googlechrome&logoColor=white" alt="Chrome CDP">
  <img src="https://img.shields.io/badge/Tests-62%20Passing-22C55E?style=flat-square" alt="62 Tests Passing">
</p>

<p>
  <a href="#-效果预览">效果预览</a> ·
  <a href="#-导入到你的-ai-智能体推荐">导入 AI 智能体</a> ·
  <a href="#-极速上手指南">极速安装</a> ·
  <a href="#-核心能力与安全设计">核心安全特性</a> ·
  <a href="#-常见问题-faq">FAQ</a>
</p>

</div>

---

> 💡 **100% 本地独立运行 · 零云端依赖 · 隐私完全隔离**  
> 本项目**不需要任何中心服务器，不强依赖付费大模型 API**。每个使用者在自己电脑上运行完全独立的实例，拥有独立的隔离 Chrome 会话、本地配置文件、SQLite 岗位库和简历资料（位于操作系统用户数据目录，绝不与源码混杂，绝不上传任何个人账号或 Cookie）。

---

## 📸 效果预览

### 本地中文 WebUI 求职管理面板
![AI Job Hunter WebUI 管理面板](docs/assets/webui-overview.png)

### 智能体全自动求职闭环
```mermaid
flowchart LR
    A["1. 抓取岗位<br/>BOSS直聘 / 腾讯 / 百度 / 远程站"] --> B["2. 补抓完整 JD<br/>jobagent detail"]
    B --> C["3. 证据分级打分与拆解<br/>jobagent rank & analyze"]
    C --> D["4. 按 JD 现写去 AI 味话术<br/>智能体读取 JD + profile.json"]
    D --> E["5. 安全发送 & 防重入库<br/>先演练不误触，确认后 --send"]
    E --> F["6. 9 重防误触后台监听<br/>自动识别并安全同意简历附件请求"]
```

---

## 🤖 导入到你的 AI 智能体（推荐）

本仓库内置标准 `plugin.json`、`skills/ai-job-hunter/SKILL.md`、`AGENTS.md` 与 `GEMINI.md`，导入后你的 AI 智能体可以直接替你完成 **抓岗位 → 读 JD → 结合你的真实简历现写专属话术 → 安全发送** 全流程：

### Antigravity
```bash
agy plugin install https://github.com/tomybelovedxin-pixel/ai-job-hunter.git
```
> 或克隆仓库后，在 Antigravity 中直接打开本项目目录，自动识别 `GEMINI.md` 与 `skills/ai-job-hunter/SKILL.md`。

### Claude Code / Codex / Cursor（通用 Agent Skill）
```bash
npx skills add tomybelovedxin-pixel/ai-job-hunter
```
> 或直接打开本仓库目录，智能体会自动读取根目录的 `AGENTS.md`。

导入并完成下方环境初始化后，直接对你的智能体说：
- *“帮我启动求职隔离 Chrome，抓 10 个 Python / AI Agent 远程岗位，补全 JD 后按我的简历打分”*
- *“把前 3 个高匹配岗位按各自 JD 现写一条自然口语化的打招呼语，先演练确认再发送”*

---

## ⚡ 核心能力与安全设计

| 模块 | 核心特性 |
| :--- | :--- |
| **隔离 Chrome 原生 CDP** | 原生 Python 实现 CDP 客户端，免 WebDriver 驱动特征；锁定 `127.0.0.1` 环回端口，自动避让冲突端口，与日常个人浏览器物理隔离，**严禁调用 Microsoft Edge** |
| **11 个岗位数据源** | 支持 BOSS 直聘（登录只读）、腾讯/百度社招公开接口、电鸭、RemoteOK、Jobicy、Remotive、HN、Working Nomads、Himalayas 及手工导入 JD |
| **按 JD 现写去 AI 味话术** | 支持智能体直接调用 `jobagent send --job <ID> --text "<定制话术>"` 发送逐岗定制的 50～95 字口语化消息；演练模式零点击、零误触 |
| **9 重防误触简历附件监听** | 后台监听 HR 会话时，通过会话归属核验、卡片指纹、按钮文本强校验（绝不误点拒绝按钮）、点击回读与防重持久化，安全处理简历附件请求 |
| **本地数据物理隔离** | 配置、简历、SQLite 库全部存放在用户数据目录（Windows `%LOCALAPPDATA%\AIJobHunter` / macOS `~/Library/Application Support/AIJobHunter` / Linux `~/.local/share/ai-job-hunter`），代码与个人隐私彻底分离 |
| **安全加固 WebUI** | 仅本机 `127.0.0.1` 可访问，内置 CSRF Origin/Referer 校验、路径穿越防护与请求体大小限制 |

---

## 🚀 极速上手指南

### 1. 环境要求
- **Python 3.10+**
- **Google Chrome** 浏览器

### 2. 克隆与安装

```bash
git clone https://github.com/tomybelovedxin-pixel/ai-job-hunter.git
cd ai-job-hunter
```

- **Windows 一键安装（推荐）**：
  ```powershell
  .\setup_windows.ps1
  ```
  自动检查 Python 与 Chrome、创建 `.venv`、安装依赖、初始化独立数据目录并运行全量单元测试。

- **macOS / Linux / 通用 pip 安装**：
  ```bash
  python -m venv .venv
  # Windows: .venv\Scripts\activate
  # Linux/macOS: source .venv/bin/activate
  pip install -e .
  ```
  或直接从 GitHub 安装 CLI：
  ```bash
  pip install "git+https://github.com/tomybelovedxin-pixel/ai-job-hunter.git"
  ```

### 3. 初始化个人资料

```bash
python -m jobagent init
```
命令会在你的独立用户数据目录下生成 3 份模板文件（二次运行绝不覆盖已有修改）：
- **`config.toml`**：目标关键词、城市、薪资底线、CDP 端口、扫描间隔
- **`profile.json`**：你的技术栈、真实交付案例与公司/岗位黑名单
- **`master_resume.json`**：主简历数据（可按不同 JD 动态裁剪生成单页 DOCX/PDF）

### 4. 启动与使用

#### 方式 A：Windows 一键菜单（最省事）
双击项目根目录的 **`run_windows.bat`**：
```text
  [1] 启动专属求职 Chrome 浏览器 (独立隔离配置)
  [2] 启动本地 WebUI 求职管理面板 (http://127.0.0.1:8765)
  [3] 启动后台 HR 聊天与简历请求自动同意守护 (Daemon)
  [4] 运行一轮职位抓取与匹配分析 (Pipeline)
  [5] 查看当前运行配置与本地数据目录路径
```

#### 方式 B：命令行 / 智能体驱动全链路
```bash
# 1. 启动隔离 Chrome 并在弹出的窗口中扫码登录
python -m jobagent browser

# 2. 抓取岗位 → 补抓完整 JD → 打分 → 拆解匹配
python -m jobagent scan --query "AI Agent" --city "全国"
python -m jobagent detail --limit 10
python -m jobagent rank
python -m jobagent analyze --limit 10

# 3. 按 JD 生成定制材料，或由智能体现写话术演练/发送
python -m jobagent materials --job 1
python -m jobagent send --job 1 --text "你好，看到你们在招..."          # 默认演练（不点击、不真发）
python -m jobagent send --job 1 --text "你好，看到你们在招..." --send   # 确认后真实发出并记防重

# 4. 启动本地 WebUI 或后台 HR 消息监听守护
python -m jobagent ui
python -m jobagent listen --interval 6
```

---

## 🛡️ 常见问题 (FAQ)

**Q：会把我自己的隐私简历或聊天记录上传到 GitHub 吗？**  
A：不会。所有个人数据默认隔离在操作系统用户数据目录（如 `%LOCALAPPDATA%\AIJobHunter`），且 `.gitignore` 已屏蔽所有个人配置、数据库、简历产物和临时脚本。

**Q：默认运行 `jobagent send` 会不会误发消息打扰 HR？**  
A：不会。不加 `--send` 时为纯演练模式，仅校验岗位页面与沟通按钮存在，**不会点击“立即沟通”按钮**，也不会触发平台默认打招呼语。

**Q：多台电脑或多人使用会冲突吗？**  
A：完全不会。项目无中心服务端，无硬编码开发者路径（单元测试内置全仓 0 硬编码扫描）。

---

## ⚖️ 免责声明与开源协议

本项目采用 **[MIT License](LICENSE)** 开源，仅供个人求职辅助、自动化测试与效率提升研究使用。请合理控制检索与沟通频次，遵守各招聘平台服务协议，严禁用于高频骚扰或商业滥用。
