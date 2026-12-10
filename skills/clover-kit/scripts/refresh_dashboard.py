#!/usr/bin/env python3
"""
跨平台（Windows & macOS）工作台总览表自动刷新脚本。
- 读取 .agents/state/ 下的全部 line_*.md、decisions.md 与 pending_changes.md；
- 自动生成干净的 README.md，避免多窗口手改总表造成滞后或覆盖；
- 自动检测单线状态卡 > 60 行或拍板 > 8 条并输出温和瘦身提示。
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path


def extract_field(text: str, prefixes: tuple[str, ...], default: str = "—") -> str:
    for raw_line in text.splitlines():
        line = raw_line.strip()
        for prefix in prefixes:
            if line.startswith(prefix):
                val = line[len(prefix):].strip()
                if val:
                    return val
    return default


def parse_line_card(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = path.stem
    for line in lines:
        if line.startswith("# "):
            title = line[2:].replace("工作线：", "").strip()
            break
    updated = "—"
    m = re.search(r"最后更新[：:]\s*([0-9]{4}-[0-9]{2}-[0-9]{2})", text)
    if m:
        updated = m.group(1)

    status = extract_field(text, ("- **当前状态**：", "- **当前状态**:", "**当前状态**：", "**当前状态**:"))
    blocker = extract_field(
        text,
        ("- **当前卡点（谁在等谁）**：", "- **当前卡点（谁在等谁）**:", "- **当前卡点**：", "- **当前卡点**:"),
    )
    next_step = extract_field(text, ("- **下一步动作**：", "- **下一步动作**:", "- **下一步**：", "- **下一步**:"))
    return {
        "file": path.name,
        "title": title,
        "updated": updated,
        "status": status.replace("|", "｜"),
        "blocker": blocker.replace("|", "｜"),
        "next_step": next_step.replace("|", "｜"),
        "line_count": len(lines),
    }


def parse_bullets(path: Path) -> list[str]:
    if not path.exists():
        return []
    items: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s.startswith("- "):
            body = s[2:].strip()
            if body and "暂无" not in body:
                items.append(body)
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh workbench README.md from .agents/state/.")
    parser.add_argument("--root", default=".", help="Workbench root directory.")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    state_dir = root / ".agents" / "state"
    if not state_dir.exists():
        print(f"[ERR] State directory not found: {state_dir}")
        return 1

    now_str = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    line_files = sorted(state_dir.glob("line_*.md"))
    cards = [parse_line_card(p) for p in line_files]
    decisions = parse_bullets(state_dir / "decisions.md")
    pending = parse_bullets(state_dir / "pending_changes.md")

    warnings: list[str] = []
    for c in cards:
        if int(c["line_count"]) > 60:
            warnings.append(f"状态卡 `.agents/state/{c['file']}` 已有 {c['line_count']} 行（建议 ≤ 40–60 行，可做一次瘦身归档）。")
    if len(decisions) > 8:
        warnings.append(f"`.agents/state/decisions.md` 已有 {len(decisions)} 条（建议只留最近 5–8 条，其余移入 `archive/decisions_archive.md`）。")

    out: list[str] = [
        "# 四叶草 Kit · 个人 AI 办公工作台总览",
        "",
        f"> **自动刷新时间**：{now_str} ｜ **日常三口令**：`看全局` · `派活` · `换班`",
        "> 本文件由 `refresh_dashboard.py` 自动汇总生成，请勿手改；更新进度请改 `.agents/state/` 下的对应卡片。",
        "",
        "## 一、各条工作线最新态势",
        "",
        "| 工作线 | 当前状态 | 当前卡点（谁在等谁） | 下一步动作 | 更新日期 |",
        "|---|---|---|---|---|",
    ]

    if cards:
        for c in cards:
            out.append(
                f"| **{c['title']}** | {c['status']} | {c['blocker']} | {c['next_step']} | {c['updated']} |"
            )
    else:
        out.append("| （暂无工作线卡片） | — | — | — | — |")

    out.extend(["", "## 二、待合入定稿修改建议（Pending Changes）", ""])
    if pending:
        for item in pending:
            out.append(f"- [ ] {item}")
    else:
        out.append("- 当前无待合入项。")

    out.extend(["", "## 三、近期关键拍板（最多显示最近 8 条）", ""])
    if decisions:
        for item in decisions[-8:]:
            out.append(f"- {item}")
    else:
        out.append("- 暂无拍板记录。")

    if warnings:
        out.extend(["", "## 四、防上下文膨胀提醒", ""])
        for w in warnings:
            out.append(f"- ⚠️ {w}")

    out.extend(
        [
            "",
            "---",
            "",
            "- **个人角色与工作档案**：[constitution/profile.md](./constitution/profile.md)",
            "- **总控规则与防呆红线**：[AGENTS.md](./AGENTS.md)",
            "- **专场重活任务单模板**：[dispatch/TEMPLATE_TASK.md](./dispatch/TEMPLATE_TASK.md)",
        ]
    )

    readme_path = root / "README.md"
    readme_path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"[OK] Refreshed {readme_path} ({len(cards)} lines, {len(pending)} pending, {len(decisions)} decisions)")
    for w in warnings:
        print(f"[WARN] {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
