# Step 1 · 跨平台办公底座体检装机与飞书扫码连接（Windows & macOS）

> **核心原则**：装 Git、Python、Node.js 和飞书工具是为了让 AI 拥有「精准批处理 Excel/PDF/Word + 本地防误删后悔药 + 一键升级 + 直连飞书」的满血能力；**全部安装动作由 AI 在后台完成，用户只需在必要时点「允许」和手机扫二维码**。

---

## 一、先做 10 秒只读体检（不改任何东西）

先检测当前操作系统以及 4 项工具是否已就位：

### Windows（PowerShell）
```powershell
$os = "Windows"
foreach ($cmd in @("git", "python", "node", "npm", "lark-cli", "winget")) {
  $found = Get-Command $cmd -ErrorAction SilentlyContinue
  if ($found) { "$cmd = OK ($($found.Source))" } else { "$cmd = MISSING" }
}
```
> **注意**：Windows 上有时存在微软商店的 `python.exe` 空壳占位符（位于 `WindowsApps`）。判断 Python 真正可用，请补跑一次 `python --version`（确认能正常输出 `Python 3.x`）。

### macOS（zsh/bash）
```bash
for cmd in git python3 node npm lark-cli brew; do
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "$cmd = OK ($(command -v "$cmd"))"
  else
    echo "$cmd = MISSING"
  fi
done
```

向用户用 1 句大白话汇报体检结果，例如：
> “体检完成：你电脑上还缺【表格批处理引擎 Python、版本备份工具 Git、飞书连接底座 Node.js】。我现在自动帮你装齐，全程约 3 分钟，等下如果屏幕弹出系统的「允许更改」确认框，点一下【是】就行。”

---

## 二、一键补齐办公三件套（Git + Python + Node.js）

### A. Windows 路径（优先用系统自带 `winget`）

1. **安装缺失项**（只装体检报 `MISSING` 的项，不要重复装）：
   ```powershell
   winget install --id Git.Git -e --accept-package-agreements --accept-source-agreements
   winget install --id Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements
   winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
   ```
2. **关键防坑：装完必须刷新当前会话的 PATH 再验真！**
   Windows 装完工具后，当前 PowerShell 往往读不到最新 PATH。每次安装结束后，在复检命令前务必执行：
   ```powershell
   $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
   git --version; python --version; node --version; npm --version
   ```
3. **异常平滑降级（绝不卡死主流程）**：
   - 若 `winget` 不可用（旧版 Windows）或网络超时、用户没有管理员权限：
     - **最多重试 1 次**；仍受阻则如实告知缺少哪一项、给出对应官网官方下载链接以便有空再装，同时**继续往下建个人工作台**（核心建站与日常防失忆完全不依赖装机成功）。

### B. macOS 路径
- 优先使用 `brew install git python node`；若未装 Homebrew，可引导用户执行一次 `xcode-select --install`（补齐 `git` 与 `python3`）或安装官方 Node LTS 安装包。

---

## 三、安装并连接飞书（个人自建应用 · 手机扫码登录）

只要用户选择了连接飞书且 `node`/`npm` 已可用，按以下 4 步走通官方飞书连接（参考 `@larksuite/cli` 官方 AI Agent 流程）：

### 第 1 步：安装官方飞书 CLI 与飞书技能包
```bash
npx -y @larksuite/cli@latest install
```
装完后检查 `lark-cli --version`（Windows 若刚装完找不到，先刷新 `$env:Path` 再试）。
接着检查 `~/.agents/skills/`（Windows 为 `%USERPROFILE%\.agents\skills\`）是否已包含 `lark-shared`、`lark-doc` 等飞书技能；如未自动安装，补跑：
```bash
npx -y skills add larksuite/cli -y -g
```

### 第 2 步：首次建个人应用（仅首次需要）
以**后台任务**方式运行（该命令会等待用户扫码完成）：
```bash
lark-cli config init --new
```
- 从输出中提取授权链接（`verification_url` / `verification_uri_complete` 等，**原样保留，严禁修改任何字符**）；
- 优先用 `lark-cli auth qrcode` 生成二维码图片展示给用户（或同时附上原始链接），用大白话提示：
  > “请打开手机飞书扫这个码（或点链接），按页面提示点确认，帮你的个人 AI 开通连接权限。点完告诉我一声，我马上帮你登录。”

### 第 3 步：扫码登录本人身份
应用配置完成后，以**后台任务**方式发起推荐权限登录：
```bash
lark-cli auth login --recommend
```
- 同样提取原始链接并配二维码发给用户，提醒在飞书里点「允许授权」。
- 全程以用户本人身份（`--as user`）运行——AI 只能看到用户自己本来就有权访问的飞书文档、表格、日程和待办，安全隔离。

### 第 4 步：验证连通
```bash
lark-cli auth status
```
看到登录有效即大功告成！顺手拉一次 `lark-cli calendar +agenda` 或 `lark-cli task +get-my-tasks` 给用户看一眼，让用户立刻体验到“AI 真的已经连上我的飞书了”。

### 飞书接入常见卡点预案（遇到立刻透明说明，不死循环）
1. **提示“无权创建应用”或“等待企业管理员审批”**：如实告诉用户“公司飞书限制了普通成员自建应用，需要联系飞书管理员帮你通过审批，或由管理员统一建一个团队办公应用”。先跳过飞书，继续建好本地工作台。
2. **提示 `refresh_token_issued: false`（约 2 小时过期）**：如实把提示里的原因和飞书开放平台设置页链接转告用户，提醒打开「刷新 `user_access_token`」并发布新版本后重登即可长期免扫码。
3. **跨平台路径注意**：`lark-cli` 的 `--file`、`--output` 等参数只接受当前目录下的相对路径，切勿传绝对路径。

---

## 四、生成个人工作台（Step 2 落地）

底座体检（与可选飞书连接）完成后，立即把 Step 0 聊好的角色与工作线落盘：

1. **优先调用跨平台初始化脚本**（如果 `python` / `python3` 已就位）：
   ```bash
   python "<本技能目录>/scripts/init_workbench.py" \
     --target "<用户确认的工作台路径>" \
     --owner "<用户称呼>" \
     --role "<岗位角色>" \
     --lines "<工作线1>,<工作线2>,<工作线3>" \
     --init-git
   ```
   （Windows 上使用 `python`，macOS 上使用 `python3`；若 `git` 未装则去掉 `--init-git`。）
2. **若电脑暂未装 Python**：直接参照本技能目录下的 `templates/`，用 Antigravity 内置文件写入工具把目录和文件逐一建好，效果完全一致。
3. **写入个性化内容**：
   - 把 Step 0 访谈得到的真实岗位、最耗时任务、成果交付去向、个人红线和常用顺手口令，填进 `<工作台>/constitution/profile.md` 和 `<工作台>/AGENTS.md`（`AGENTS.md` 严格控制在 60 行内）。
   - 如果用户指定了常用的本地资料文件夹（如 `D:\教学资料`）或飞书核心表链接，写进 `<工作台>/AGENTS.md` 的「常用资料地图」里。
4. **验证并陪跑第 1 单**：
   - 跑一次 `看全局` 验证状态总表正常；
   - 主动问用户：“工作台已经建好了！你现在手头有没有 1 件正要处理的小事，我带着你直接跑通第一单？”
