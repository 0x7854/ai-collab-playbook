# 开箱即用极简模板包（Starter Kit）

> 这套模板直接对应 [05-solo-quickstart.md](../05-solo-quickstart.md) 与 [06-context-hygiene-and-project-mgmt.md](../06-context-hygiene-and-project-mgmt.md)。  
> 目标是**防止 AI 自由发挥建出又长又乱的流水账文件**，复制到你的工作目录把 `<>` 占位符替换成自己的内容即可开跑。

---

## 一、推荐目录结构（极简 4 块）

```text
~/我的AI工作中心/
├── AGENTS.md                       ← L1 常驻总控规则（限 60 行以内）
├── README.md                       ← 全局态势一页纸总表（由「看全局 / 换班」刷新）
├── .agents/
│   ├── state/
│   │   ├── decisions.md            ← L2 近期关键拍板（只留最近 5–8 条）
│   │   ├── pending_changes.md      ← L2 专场待合入定稿队列（防多窗口踩脚）
│   │   ├── line_main.md            ← L2 主线 1 状态卡（每条线 1 份，限 40 行）
│   │   └── line_delivery.md        ← L2 主线 2 状态卡
│   └── skills/
│       ├── global-radar/SKILL.md   ← 口令「看全局」技能
│       ├── task-dispatch/SKILL.md  ← 口令「派活 / 验收」技能
│       └── shift-handoff/SKILL.md  ← 口令「换班 / 收尾」技能
├── dispatch/
│   └── TEMPLATE_TASK.md            ← 派发专场重活的标准任务单模板
└── archive/                        ← L3 冷归档（过期拍板与旧任务单，平时不读）
```

---

## 二、文件清单与使用说明

| 模板文件 | 放到你本地的路径 | 用途 |
|---|---|---|
| [AGENTS.md](./AGENTS.md) | `AGENTS.md` | 每次新开窗口自动加载的总控边界与 4 个换班红灯 |
| [decisions.md](./decisions.md) | `.agents/state/decisions.md` | 全局级关键拍板（严控只留 5–8 条，旧的移入 `archive/`） |
| [line_state.md](./line_state.md) | `.agents/state/line_<线名>.md` | 单条工作线当前结论、卡点与下一步（只写净结论，不写流水账） |
| [pending_changes.md](./pending_changes.md) | `.agents/state/pending_changes.md` | 专场窗建议修改定稿主文档时的缓冲区（总控审核合入后清空） |
| [task_card.md](./task_card.md) | `dispatch/TEMPLATE_TASK.md` | 开专场窗前落的任务单模板 |
| [skills/global-radar.md](./skills/global-radar.md) | `.agents/skills/global-radar/SKILL.md` | 「看全局」执行步骤 |
| [skills/task-dispatch.md](./skills/task-dispatch.md) | `.agents/skills/task-dispatch/SKILL.md` | 「派活 / 验收」执行步骤 |
| [skills/shift-handoff.md](./skills/shift-handoff.md) | `.agents/skills/shift-handoff/SKILL.md` | 「换班 / 收尾」执行步骤 |

> **3 分钟启用提示**：把这套目录建好后，先在总控窗发一次 **`看全局`** 验证能正常汇总状态；之后所有日常推进只用 **`看全局` / `派活` / `换班`** 三个口令即可。
