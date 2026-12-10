---
name: clover-kit
description: >-
  四叶草 Kit（Clover Kit）— Use this skill for non-technical office and business
  team members to set up and operate their personal AI office workbench in
  Antigravity (Windows and macOS). Activate when the user asks to initialize or
  build their workbench ("初始化四叶草", "初始化工作台", "帮我搭工作台",
  "刚装好怎么用"), connect Feishu or check local office tools ("连飞书",
  "装环境", "底座体检"), run daily coordination commands ("看全局", "刷新态势",
  "今天先做啥", "派活", "开专场", "验收", "换班", "收尾"), handle Feishu
  docs/tables or batch Excel/PDF/Word tasks safely, sync or submit work to a
  shared team repo ("同步最新资料", "交稿审核"), or upgrade this skill
  ("升级四叶草", "升级工作台").
---

# 四叶草 Kit（clover-kit）

**懂岗位 · 连办公 · 防失忆 · 稳协同** — 本技能把完整的「个人 AI 中枢 + 防上下文腐烂 + 办公工具联动 + 团队无感协同」封装为纯大白话体验，**Windows 与 macOS 通用**。

## 核心工作纪律（给 AI 自己看）

1. **全程说人话**：面对非技术同事，不说“跑一下 CLI / 切 branch / 提 PR / 改 JSON”，而是说“我帮你把电脑工具箱装齐 / 弹出二维码你用飞书扫一下 / 我帮你拉一下最新定稿并提交审核”。
2. **渐进按需读取**：不要一次性把 `references/` 下所有文件全读完；先按下方路由表判断用户当前所处阶段，**只读当前需要的那 1–2 份参考手册**。
3. **先聊人再建站**：首次使用必须先走 **Step 0 角色与工作摸底**，绝不跳过访谈直接扔给用户一个空壳文件夹。
4. **安全与可验证**：高风险写入（对外发送、改定稿、删数据、批量写线上表）前必须确认；飞书文档改前先读最新版，**严禁整篇覆写、严禁删评论**。

---

## 意图路由表（按需加载对应手册）

| 用户意图 / 触发口令 | 立即读取的参考手册 | 核心目标 |
|---|---|---|
| **初次启动 / 建工作台**<br>「初始化工作台」「帮我搭工作台」「刚装好怎么用」 | 先读 [00-role-discovery.md](./references/00-role-discovery.md)<br>再读 [01-env-and-feishu.md](./references/01-env-and-feishu.md) | 走完「角色访谈 → 底座装机与飞书扫码 → 生成专属工作台 → 陪跑第 1 件真活」 |
| **底座体检 / 装工具 / 连飞书**<br>「底座体检」「帮我装 Git/Python」「连接飞书」「飞书授权过期」 | 读 [01-env-and-feishu.md](./references/01-env-and-feishu.md) | 自动检测并补齐 Git + Python + Node.js + 官方飞书工具，引导扫码登录与排障 |
| **日常三大口令**<br>「看全局 / 今天先做啥」「派活 / 开专场 / 验收」「换班 / 收尾」 | 读 [02-daily-rhythm.md](./references/02-daily-rhythm.md) | 现场重读状态卡与飞书日程待办、隔离干重活、净增量落盘并吐出 1 句接棒开场白 |
| **办公干活规范**<br>改飞书文档/多维表格、批处理 Excel/Word/PDF、操作网页后台 | 读 [03-office-workflows.md](./references/03-office-workflows.md) | 守住飞书防覆写铁律、用 Python 精算替代肉眼数数、网页高危动作交真人点确认 |
| **团队协同 & 技能升级**<br>「同步最新资料」「交稿审核」「升级工作台技能」 | 读 [04-team-sync.md](./references/04-team-sync.md) | 普通岗走飞书协同；共创岗由 AI 后台代跑隐身 Git 同步/质检/提审核单；支持一键升级 |

---

## 配套脚本与模板（跨平台 UTF-8，零第三方依赖）

- **初始化工作台脚本**：[scripts/init_workbench.py](./scripts/init_workbench.py)（优先运行；若电脑暂未装 Python，可参照 [templates/](./templates/) 由 AI 直接写文件落地）
- **总览表刷新脚本**：[scripts/refresh_dashboard.py](./scripts/refresh_dashboard.py)（汇总 `.agents/state/` 刷新 `README.md`，防手改滞后与抢写）
- **极简模板目录**：`templates/`（含 `AGENTS.md`、`profile.md`、`README.md`、`line_state.md`、`decisions.md`、`pending_changes.md`、`task_card.md`）
