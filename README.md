<p align="center">
  <img src="./assets/logo.svg" width="96" height="96" alt="四叶草 Kit Logo" />
</p>

<h1 align="center">四叶草 Kit（Clover Kit · v2.0.1）</h1>

<p align="center">
  <strong>懂岗位 · 连办公 · 防失忆 · 稳协同</strong><br/>
  面向非技术办公与业务团队的一站式 AI 办公工具箱（Antigravity 插件 & 跨工具标准 Skill，Windows / macOS 通用）
</p>

---

> 全程不需要懂命令行（CLI），不需要懂 Git 或写代码——你只负责用大白话聊清自己的岗位和日常活，剩下的装工具、连飞书、建工作台和防翻车护栏，全部由 AI 替你搞定。

## 一、1 分钟零命令行安装（直接复制发给 Antigravity）

打开 Antigravity（Windows / Mac 均可），在任意对话框里直接粘贴下面这段话发给 AI：

> 请帮我把 `https://github.com/0x7854/ai-collab-playbook` 安装为我本机的 Antigravity 插件（放到全局目录 `~/.gemini/config/plugins/clover-kit`，Windows 下放到 `%USERPROFILE%\.gemini\config\plugins\clover-kit`；如果我电脑还没装 Git，请直接下载仓库 ZIP 解压过去；若目录已存在则更新为最新版）。装完后请立刻读取里面的 `skills/clover-kit/SKILL.md`，从「第 0 步角色访谈」开始带我搭建个人四叶草 Kit 工作台。

*(如果你使用的是 Cursor / Claude Code / Codex 等其他支持开放 Skill 标准的工具，只需将本仓库里的 `skills/clover-kit/` 文件夹复制到你的 `~/.agents/skills/` 或项目 `.agents/skills/` 目录即可。)*

---

## 二、四片叶子，解决 5 个核心办公难题

| 痛点 | 四叶草 Kit 的解法 |
|---|---|
| **装不上、不会连办公工具** | AI 自动体检并静默补齐办公三件套（Python 表格/PDF 精算引擎 + Git 本地防误删后悔药 + Node.js/官方飞书工具），弹二维码手机扫一下即连飞书 |
| **不知怎么跟自己工作挂钩** | **第 0 步先聊岗位与日常活**，由 AI 自动把你的工作翻译成专属角色档案、2–4 条工作线和顺手口令 |
| **聊久了变笨、开新窗就失忆** | 结论全落盘进轻量卡片；平时只记 **「看全局 / 派活 / 换班」** 3 个口令，聊久了 AI 主动提醒换班并吐 1 句无缝接棒话 |
| **怕改乱定稿、怕删同事评论** | 一窗一事、改飞书云文档严禁整篇覆写和删评论、高风险写入必停下确认、本地自带 Git 随时回退 |
| **团队协同难、不可能全员学 Git** | 普通办公岗走飞书协同；教研/内容共创岗走「隐身 Git」——只需说 **「同步最新资料」** 和 **「交稿审核」**，后台全由 AI 代跑 |

---

## 三、装完后每天怎么用？（全程只说人话）

1. **首次建站（5–8 分钟，仅做 1 次）**：跟 AI 聊 3 分钟你的岗位和日常活 → AI 自动帮装工具箱并弹二维码连飞书 → 自动建好个人工作台并陪你跑完第一件真活。
2. **每天开工说 `看全局`**：AI 现场重读全部最新状态卡（连了飞书可顺带查今日日程和待办），30 秒报出今天最该先抓的 3–5 件事和谁在等谁。
3. **干复杂重活说 `派活`**：写长稿、批处理大表等重活由 AI 出任务单另开干净专场窗干，绝不改乱正式原件；干完回来 AI 亲自核验记账。
4. **聊久了或收工说 `换班`**：AI 把今天新定论落盘、刷新总览表、存一版防丢快照，再给你 **1 句接棒开场白**，明天开新窗贴进去 10 秒零失忆接上。
5. **共创岗团队交稿 / 升级**：说 **`同步最新资料`** / **`交稿审核`** / **`升级四叶草 Kit`**，后台操作全交给 AI。

---

## 四、仓库结构一览

```text
ai-collab-playbook/
├── assets/logo.svg                          # 四叶草 Kit 矢量 Logo（适配浅色/深色主题）
├── plugin.json                              # Antigravity 原生插件清单（含 Logo 与 3 个中文快捷入口）
├── rules/AGENTS.md                          # 极简人话防翻车红线（启用插件后自动生效）
├── skills/clover-kit/                       # 核心标准 Skill（渐进加载，不污染上下文）
│   ├── SKILL.md                             # 技能主入口与意图路由
│   ├── scripts/
│   │   ├── init_workbench.py                # Windows/Mac 双通工作台初始化脚本（纯标准库 UTF-8）
│   │   └── refresh_dashboard.py             # 自动汇总状态卡刷新总览表（防手改滞后）
│   ├── templates/                           # 7 份极简工作台模板（无 Python 也可直接落地）
│   └── references/                          # 按需加载的场景手册
│       ├── 00-role-discovery.md             # Step 0：3 分钟角色摸底与岗位启发菜单
│       ├── 01-env-and-feishu.md             # Step 1：Windows/Mac 三件套自动装机与飞书扫码连接
│       ├── 02-daily-rhythm.md               # 日常：看全局 / 派活 / 换班 + 4 红灯 + 三层瘦身
│       ├── 03-office-workflows.md           # 办公场景：飞书防覆写 + Python 精算表格/PDF + 网页红线
│       └── 04-team-sync.md                  # 团队无感协同（隐身 Git）与技能一键升级
├── docs/advanced/                           # 进阶参考：24h 云端 AI-to-AI 协作网关与工程架构文档
└── CHANGELOG.md                             # 版本更新日志
```

---

## 五、进阶技术参考（面向工程负责人 / 技术伙伴）

如果你想了解我们是如何用 **0 元 GitHub 私有库 + 轻型云主机 + 统一 GitHub App + 飞书彩色事件雷达卡片** 搭建跨公司 24 小时 AI-to-AI 协作底座的，全部完整技术方法论已保留在进阶目录：

- **[docs/advanced/README.md](./docs/advanced/README.md)**（含通用铁律、五层云端架构蓝图、单边自适应接球协议、新项目 10 分钟接入清单、纯单机原理与防上下文腐烂专题）
- **[CHANGELOG.md](./CHANGELOG.md)**（从 `v1.0` 到 `v2.0.1` 的完整演进记录）
