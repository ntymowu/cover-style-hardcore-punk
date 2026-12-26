# GitHub 发布说明（给第一次发布的你）

这份文件不属于“风格库”本身；它只是解释 GitHub 是什么、这个 repo 会被人看到什么，以及怎样从本地文件夹发到 GitHub。**不用会写代码也能发布。**

> GitHub 不接受中文仓库名（会被删掉变 `cover-style--`），所以仓库 slug 用 `cover-style-hardcore-punk`；展示名写 **硬核且朋克**。

## 先把 GitHub 想成什么

- **Repository（仓库）**：就是一个带“修改历史”的文件夹。我们的仓库就是这个 `cover-style-hardcore-punk/` 文件夹。
- **README.md**：仓库的“封面 / 首页”。别人点进链接后，最先看到的就是 `README.md` 渲染出来的页面，而不是这些 Markdown 的代码。**README 做得好，展示就成功了一半。**
- **文件树（Code 标签）**：README 上方能看到文件夹：`references/`（66 份 AI 指南）、`previews/`（66 张图）、`overview.png` 等。点文件夹可以看里面的文件。
- **Commits / 历史**：每次改动像一个存档。你以后还能回看或改回来。
- **Star / Fork / Issues / Discussions**：Star 像收藏/点赞；Fork 是复制别人仓库；Issues 是让人提问题和建议；Discussions 是更长的讨论区。**第一版不需要打开 Discussions。**
- **Releases**：可以给 v1.0.0 打个“正式版本”标记，但不是必需。
- **GitHub Pages**：把仓库变成网站的功能。**这份文档不需要它**——README 本身已经是一个能滚动、能看图、能点链接的展示页。以后想做交互式画廊再开（`Settings → Pages`），现在不用折腾。

## 别人点开链接，从上到下看到什么

1. 仓库名字 `cover-style-hardcore-punk`；右边的 **About**（描述 / 主题标签 / License）。
2. `Code`、`Issues` 等标签。
3. 文件列表（`README.md`、`SKILL.md`、`references`、`previews`、`overview.png` …）。
4. 接着是 **README 的渲染**：
   - 大标题 “Cover Style Atlas”
   - 一句话说明
   - **`overview.png`：66 张按风格化程度排序的总览图**（点击可放大）
   - “What is in here” 的 5 行文件说明表（人读这份表就知道每个文件干吗）
   - “Start in 30 seconds”
   - “For an AI assistant”
   - 为什么所有预览同一份内容、来源、许可
5. 点 `references/00-index.md` 可以看 66 条排名目录；点任意编号进入一份指南。
6. 点 `previews/01-brutalism.jpg` 看某一张完整 1200px 预览。

> 我们采用的核心展示逻辑：**先给一张过目不忘的 66 宫格图 → 5 行讲清文件 → 3 步上手 → 再给指南**。README 不要写成几千字长文；难的内容都在各风格指南里。

## 发布前最后检查

- [ ] `python3 tools/validate.py` 输出 `OK`。
- [ ] `README.md` 顶部的 `overview.png` 在 GitHub 上显示，且点击能打开大图。
- [ ] `references/00-index.md` 里 66 个指南链接都能点；随便点两个 preview。
- [ ] 右侧 About 有短描述和 Topics。
- [ ] 其他人（或无痕窗口）看不到“未登录”挡住的图。
- [ ] 没有个人隐私、没有未授权素材。来源和许可见 `CREDITS.md` / `licenses/`。
- [ ] 想保留私密测试：先建 Private repo，检查完再改 Public。

## 最简单：浏览器上传（不用命令行）

1. 登录 GitHub → 右上角 **+** → **New repository**。
2. Repository name 填 **`cover-style-hardcore-punk`**；Description 建议：
   > 66 AI-readable design styles — one-page guide and a full-page preview for each.
3. 选 **Public**。**不要勾** Add a README / .gitignore（我们已经有文件）。Create repository。
4. 在新仓库页面选 **Add file → Upload files**，把 `cover-style-hardcore-punk/` 文件夹里的**全部内容**拖进去（不是把外层文件夹拖成一个嵌套目录；要保证 `README.md` 在仓库根目录）。
5. Commit message 写：`Add Cover Style Atlas: 66 styles, guides and previews`，点 **Commit changes**。
6. 等 README 加载：看 overview、点里面的指南和预览，检查链接。必要时点 `README.md` 后再点预览。
7. 点右侧 **⚙️ About**：
   - Description：`66 AI-readable design styles — one-page guide + full-page preview for each.`
   - Topics（用逗号分隔）：`design-system`, `ui-design`, `design-reference`, `cover-design`, `style-guide`, `ai-agents`, `agent-skills`, `design-inspiration`
   - 保存。
8. 可选：`Releases → Draft a new release`，Tag `v1.0.0`，Title `Cover Style Atlas 1.0`，发布。

> 如果浏览器拖拽失败：用 GitHub Desktop 的 “Add local repository”（选这个文件夹），Commit、Publish；或按下一节的命令行。上传限制是单文件 100 MB，这里最大文件约 3.3 MB，图片总共约 15 MB，没问题。

## 命令行上传（备选）

先在 GitHub 建**空**仓库（同样不要初始化 README）；然后：

```bash
cd "/Users/mowuyu/Documents/deepseek-harness/default-workspace/视觉设计指标/封面设计/cover-style-hardcore-punk"
git init -b main
git add .
git commit -m "Add Cover Style Atlas: 66 styles, guides and previews"
git remote add origin https://github.com/<你的用户名>/cover-style-hardcore-punk.git
git push -u origin main
```

如果第一次用 `git`，它会提示设置姓名/邮箱，用能公开关联你 GitHub 账号的邮箱即可。以后改完再 `git add . && git commit -m "说明" && git push`。

## 这一版的展示为什么更直观

- **第一屏只有一句话 + 一张图**：README 顶部直接放 66 张总览，不先讲八卦。
- **总览图有编号 + 名字 + 强度**：从 01 到 66，左→右、上→下。图例说明“强风格化 → 克制”，而且明确标注**这是编辑判断，不是质量/官方排名**。
- **每个文件都有用途表**：人类不需要猜 `SKILL.md` 是给谁看的。
- **标准 Agent Skills 入口**：`SKILL.md` 有 YAML frontmatter，AI 可以直接从风格名或场景找到一份指南；每份指南底部有“复制给 AI 的提示词”。
- **同一份演示内容做对照**：所有风格都重排「工程清单首页 × 叙事作坊」，所以差异来自设计系统，不是来自内容不同。
- **预览和指南一一对应**：`01-brutalism.md` ↔ `01-brutalism.jpg` ↔ `catalog.json` 里的 rank 01。图片文件按编号前缀排序，下载后天然按排名排好。
- **来源和许可能被查**：有 `CREDITS.md` 和 9 份上游许可证原文，避免“来源不明的 AI 拼贴感”。

## 第一次发布后怎么维护

- 收到错漏反馈：让对方去 **Issues → New issue**，写指南文件名 + 问题 + 截图。
- 改一个指南：在 GitHub 页面点对应 `.md` 文件 → 铅笔图标 → 修改 → Commit。
- 加一个风格：按 `CONTRIBUTING.md` 的六步；新增后跑 `python3 tools/validate.py`，再按要求重新生成 `overview.png`。
- 如果想放个人网站/作品集：用仓库地址就行；真的想要可点击筛选的站点再开 GitHub Pages，本版不需要。
- 这一版唯一的“软”内容是 **风格化排名**。有人不同意很正常；请把它当讨论起点，不是权威榜单——README、overview、catalog 里都写清楚了。
