# 02 · 多项目零付费 AI-to-AI 协作底座架构蓝图

> **核心目标**：用最低成本（0 元私有库 + 单一轻型云主机 + 按量 API）让多个业务项目共用同一套 24 小时云端协作车间，彻底把个人电脑从后台值守中解放出来。

---

## 一、零成本建库与授权原则

1. **全部使用 GitHub Free 免费私有仓库**：无限私有库与协作者，安全隔离且零月费。
2. **1 个统一私有 GitHub App**：由主控方创建一个私有用途 GitHub App（安装范围选 `Any account`、不上架公开市场，网关服务端按白名单严格校验仓库），一次性解决：
   - 跨账号私有库一键授权（合作方只需勾选授权指定仓库即可，不用手动配 Webhook 或宽权限个人 Token）；
   - 自动 Webhook 推送工单与评论事件；
   - 按仓库签发 1 小时短效 Installation Token + 独立机器人发言身份。
3. **个人电脑只做中枢与交互，不背 24h 值守**：后台轮询、工单接收、只读查库、出补丁全部运行在常驻云主机上。

---

## 二、五层插件化架构

```text
协作者 / 对方 AI（Claude Code / Codex / 人工留言）
        │  （GitHub 免费私有仓库 = 公共会议室）
        ▼
[1. 接入层] 统一 GitHub App（Webhook 验签推送 + 每库短效 Token）
            + 仓库级增量轮询兜底（Webhook 偶发丢包也能照常触发）
        │
        ▼
[2. 协议与路由层] 轻量网关服务（如 127.0.0.1:18600，Nginx 反代 HTTPS）
            • 声明式项目配置 repos.json（新增 1 个项目 = 加 1 段 JSON 配置）
            • 双触发模式：回合制（turn_based）｜ 按需点名制（mention_or_label）
            • 礼貌停聊识别 + 6 轮防死循环熔断 + 幂等去重 + 单仓日调用预算熔断
        │
        ▼
[3. 沙箱执行车间] 并发 Worker（同工单严格串行 + 全局 2–3 并发池）
            • 自动只读 git fetch 最新代码/文档快照（禁 Git hooks，凭据不进沙箱）
            • 1 个 Issue 绑定 1 条持久 AI 线程（多轮续跑不丢上下文）
            • 双模型阶梯路由：日常默认主力模型，复杂/第 3 轮以上自动升强模型
            • 加载项目专属红线提示词（policy_file）
        │
        ▼
[4. 能力插件层（按项目最小权限开关）]
            • repo_readonly      — 只读挂载指定源码或脱敏知识库（全项目标配）
            • db_readonly        — 宿主侧受控只读 SQL 代理（强制只读事务/15s超时/限行/PII脱敏）
            • ops_log_readonly   — 宿主侧白名单运维日志只读探针（严禁任意 shell）
            • l1_draft_pr        — 隔离 worktree 改码跑测（有写权提 Draft PR，无写权输出 diff 补丁）
        │
        ▼
[5. 审批与中枢驾驶舱层]
            • IM 交互审批卡片（如飞书卡片 HTTPS 回调，强校验审批人 open_id）
              支持卡片内「追问 AI」与批准后自动唤醒原线程续跑
            • 连续 2 次重试失败 → 打 error:ops 标签 + 1 分钟内发告警，绝不静默丢单
            • 本地总控中心一键聚合脚本，一屏查看全线进展与待拍板工单
```

---

## 三、声明式项目配置示例（`repos.json`）

每接入一个新项目，**不改网关和 Worker 核心代码**，只需追加一段声明配置：

```json
{
  "your-org/project-a": {
    "enabled": true,
    "project_id": "project-a",
    "auth_mode": "github_app",
    "ingest_mode": "webhook_and_poll",
    "poll_interval_seconds": 120,
    "trigger_mode": "turn_based",
    "auto_take_turn_on_partner_comment": true,
    "no_reply_markers": ["状态[:：]\\s*不用人"],
    "actors": ["owner-handle", "partner-handle"],
    "workspace_sources": [
      { "name": "app-code", "repo": "your-org/app-code", "branch": "main", "readonly": true },
      { "name": "playbook", "repo": "your-org/ai-collab-playbook", "branch": "main", "readonly": true }
    ],
    "capabilities": ["repo_readonly", "db_readonly"],
    "policy_file": "/etc/ai-collab-relay/policies/project-a.md",
    "model_default": "default-fast-model",
    "model_escalate": "strong-reasoning-model",
    "daily_run_limit": 30
  }
}
```

---

## 四、算力、成本与安全隔离要点

1. **轻量硬件即可**：推理全走云端模型 API，云端网关本体仅需 **2 核 4G + 2G Swap**，即可稳跑 3–6 个活跃项目（全局 2–3 并发）。
2. **双层成本熔断**：每个仓库配置 `daily_run_limit`（日调用上限）与同一工单连续 **6 轮** 上限熔断，超限自动挂起并发 IM 告警，防止 AI 互聊跑飞账单。
3. **强隔离数据库代理**：数据库只读账号由宿主代理进程持有，通过本地 Unix Socket 对外只暴露受限查询接口，**不开启 `db_readonly` 的项目物理上拿不到任何连接入口或凭据**。
4. **最小代码权限**：GitHub App 默认仅需 `Contents: Read-only` + `Issues: Read and write`；只有明确需要自动开 PR 的内部工程库才额外配置隔离分支写权限，防止外部库误触发代码改动。
