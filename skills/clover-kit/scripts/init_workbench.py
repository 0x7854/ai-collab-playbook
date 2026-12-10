#!/usr/bin/env python3
"""
跨平台（Windows & macOS）个人 AI 办公工作台初始化脚本。
- 仅使用 Python 标准库，零第三方依赖；
- 全程显式 UTF-8 读写，避免 Windows 默认编码乱码；
- 默认幂等安全：不覆盖已存在的用户档案与状态卡（除非显式传 --force）。
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path


def sanitize_slug(name: str, index: int) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|\s]+', "_", name.strip()).strip("_.")
    if not cleaned:
        cleaned = f"line_{index}"
    return cleaned[:32]


def write_safe(path: Path, content: str, force: bool, created: list[str], skipped: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        skipped.append(str(path))
        return
    path.write_text(content, encoding="utf-8", newline="\n")
    created.append(str(path))


def init_local_git(root: Path, owner: str) -> str:
    try:
        res = subprocess.run(["git", "--version"], capture_output=True, text=True)
        if res.returncode != 0:
            return "skipped (git not installed)"
    except FileNotFoundError:
        return "skipped (git not installed)"

    if not (root / ".git").exists():
        subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True, text=True)

    # 仅在未设置任何用户名/邮箱时写入仓库本地默认值，避免新装 Windows Git 提交失败
    name_check = subprocess.run(["git", "config", "user.name"], cwd=root, capture_output=True, text=True)
    if not name_check.stdout.strip():
        subprocess.run(["git", "config", "user.name", owner or "Workbench User"], cwd=root, check=True)
    email_check = subprocess.run(["git", "config", "user.email"], cwd=root, capture_output=True, text=True)
    if not email_check.stdout.strip():
        subprocess.run(["git", "config", "user.email", "workbench@local.invalid"], cwd=root, check=True)

    status = subprocess.run(["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True)
    if status.stdout.strip():
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
        subprocess.run(
            ["git", "commit", "-m", f"init: AI office workbench ({dt.date.today().isoformat()})"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        )
        return "initialized and committed initial snapshot"
    return "already initialized (working tree clean)"


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize personal AI office workbench.")
    parser.add_argument("--target", required=True, help="Target directory path for the workbench.")
    parser.add_argument("--owner", default="我", help="Display name or nickname of the user.")
    parser.add_argument("--role", default="日常办公与业务协同", help="User role/job title.")
    parser.add_argument(
        "--lines",
        default="核心主线,日常协同与整理",
        help="Comma-separated list of 2-4 workstream names.",
    )
    parser.add_argument("--data-dirs", default="待补充（你的常用本地资料目录）", help="Comma-separated local reference folders.")
    parser.add_argument("--init-git", action="store_true", help="Initialize a local Git repo as undo safety net.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files (use with caution).")
    args = parser.parse_args()

    root = Path(args.target).expanduser().resolve()
    today = dt.date.today().isoformat()
    raw_lines = [item.strip() for item in re.split(r"[,，、;；]+", args.lines) if item.strip()]
    if not raw_lines:
        raw_lines = ["核心主线", "日常协同与整理"]

    created: list[str] = []
    skipped: list[str] = []

    gitignore_content = (
        ".DS_Store\n"
        "Thumbs.db\n"
        "*.tmp\n"
        "~$*\n"
        "archive/exports_private/\n"
    )
    write_safe(root / ".gitignore", gitignore_content, args.force, created, skipped)

    profile_content = f"""# 个人角色与工作档案

> 最后更新：{today}

## 1. 基本角色
- **称呼**：{args.owner}
- **岗位与核心职责**：{args.role}
- **常用本地资料位置**：{args.data_dirs}

## 2. 每天/每周最耗时的核心工作
- （在初始化访谈后填入 2–3 件最希望 AI 帮手的具体活）

## 3. 常见协作对象与交付去向
- **交付位置**：飞书文档 / 多维表格 / 飞书群 / 本地成品目录（按实际调整）
- **沟通偏好**：先说结论再说细节，少用技术术语和缩写。

## 4. 常用顺手口令（可随时补充）
- `看全局`：汇总今天最该先抓的几件事与各线进度
- `派活`：给复杂重活出任务单，另开干净专场窗干
- `换班`：把新结论落盘并给我下一窗口 1 句接棒话

## 5. 绝对红线
- 修改正式定稿、对外发消息或批量改线上表格前，必须先给我确认清单。
- 修改任何飞书文档前先读最新版，严禁整篇覆写，严禁删除同事评论。
"""
    write_safe(root / "constitution" / "profile.md", profile_content, args.force, created, skipped)

    agents_content = f"""# {args.owner}的四叶草 Kit 工作台 · 总控规则

> 本文件每次开新窗口自动加载，请严控在 **60 行以内**；具体进度只写 `.agents/state/`，不堆在这里。

## 1. 工作台地图
- **角色档案**：`constitution/profile.md`（岗位、偏好与常用口令）
- **常用资料目录**：{args.data_dirs}
- **活状态目录**：`.agents/state/`（各工作线状态卡、近期拍板表、待合入队列）

## 2. 分工与防改乱铁律
- **一窗一事**：总控窗负责看全局、拍板、验收与更新核心定稿；写长稿、批处理大表等重活先落 `dispatch/` 任务单，另开专场窗推进。
- **单一写入方**：专场窗对核心正式定稿**只读不写**；若需调整口径，写入 `.agents/state/pending_changes.md`，由总控审核合入。
- **飞书防覆写**：改飞书云文档前先拉最新版并列改动清单对齐，**严禁整篇覆写，严禁删除已有评论**。
- **表格/文档批处理**：涉及超过 20 行的数据汇总、核对或批量改文件，优先用 Python 脚本精算并留备份，不靠肉眼估算。

## 3. 真实性与表达习惯
- 严禁编造数据、文档原文或执行结果；区分「已验证事实 / 推断 / 待核实」。
- 全程说大白话，先给结论再给细节；报错、权限不足或未核实项必须明说。

## 4. 三大高频口令与 4 个主动换班红灯
- **看全局**：现场重读 `.agents/state/` 全量卡片（如连了飞书可顺带查今日日程待办），刷新 `README.md` 后汇报。
- **派活 / 验收**：落任务单吐 1 句专场开场白；完成后亲自核验产物再记账。
- **换班 / 收尾**：净增量落盘、刷新总表、存本地备份快照，吐出下一窗口 1 句接棒话。
- **见以下 4 种情况必须提醒我换窗/换班**：① 切换工作线或任务类型；② 单窗口聊超 20–30 轮、触发压缩或开始重复犯错；③ 刚拍板出独立重活；④ 一个大阶段刚刚验收完结。
"""
    write_safe(root / "AGENTS.md", agents_content, args.force, created, skipped)

    decisions_content = f"""# 近期关键拍板（只留最近 5–8 条）

> 超出 8 条时，将最早条目移入 `archive/decisions_archive.md`，保持清爽。

- **{today}｜启用四叶草 Kit 办公工作台**：完成岗位角色建档与工作线拆分，后续统一用「看全局 / 派活 / 换班」管理多线工作。
"""
    write_safe(root / ".agents" / "state" / "decisions.md", decisions_content, args.force, created, skipped)

    pending_content = """# 待合入定稿修改建议队列（Pending Changes）

> 专场窗口发现需要调整正式定稿或共享口径时，先记在这里（不直接改原件），由总控审核合入后及时清理。

- （当前暂无待合入项）
"""
    write_safe(root / ".agents" / "state" / "pending_changes.md", pending_content, args.force, created, skipped)

    for idx, line_name in enumerate(raw_lines, start=1):
        slug = sanitize_slug(line_name, idx)
        line_file = root / ".agents" / "state" / f"line_{idx:02d}_{slug}.md"
        line_content = f"""# 工作线：{line_name}

> 最后更新：{today} ｜ 严控 40 行以内，只写净结论，不写聊天流水账。

- **当前状态**：已初始化，待启动第一项具体任务
- **当前卡点（谁在等谁）**：无
- **下一步动作**：确定本周最优先推进的 1 件具体活并开干
- **关键文件 / 链接**：待补充
"""
        write_safe(line_file, line_content, args.force, created, skipped)

    task_template = """# 专场任务单：<一句话写清任务标题>

- **日期**：YYYY-MM-DD
- **所属工作线**：<线名>
- **唯一目标**：<只做这一件事，写清做成什么样算合格>

## 1. 必读参考文件 / 链接（只列真正需要的）
- `<路径或飞书链接>`

## 2. 边界与禁区
- 允许写入/输出位置：`<指定草案目录或新文件路径>`
- **严禁直接修改的原件**：`<正式定稿路径或飞书主文档>`（如需调整口径，请记入 `.agents/state/pending_changes.md`）
- 涉及对外发送、删数据或批量改线上表，必须先停下确认。

## 3. 交卷格式（3 项必填）
1. **3 行人话结论**：做成没有、有没有改动正式件、还需要我确认什么；
2. **产物精确路径与核验点**：新文件在哪、核对过哪些关键数字或出处；
3. **未完成或待核实项**：如有任何没做完或卡住的地方，如实列出。
"""
    write_safe(root / "dispatch" / "TEMPLATE_TASK.md", task_template, args.force, created, skipped)
    (root / "archive").mkdir(parents=True, exist_ok=True)
    write_safe(
        root / "archive" / "decisions_archive.md",
        "# 历史拍板冷归档\n\n> 平时不加载，仅在需要回查老决议时翻阅。\n",
        args.force,
        created,
        skipped,
    )

    # 调用同目录的 refresh_dashboard.py 生成首次 README.md
    refresh_script = Path(__file__).with_name("refresh_dashboard.py")
    if refresh_script.exists():
        subprocess.run([sys.executable, str(refresh_script), "--root", str(root)], check=True)

    git_result = "not requested"
    if args.init_git:
        git_result = init_local_git(root, args.owner)

    print(f"[OK] Workbench ready at: {root}")
    print(f"[OK] Created files: {len(created)} | Skipped existing: {len(skipped)}")
    print(f"[OK] Local Git safety net: {git_result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
