---
rank: 2
style_strength: 5
id: "cyberpunk-ui"
name: "Cyberpunk UI"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/02-cyberpunk-ui.jpg"
---

# 02 · Cyberpunk UI

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/02-cyberpunk-ui.jpg](../previews/02-cyberpunk-ui.jpg)

## 适合的场景

Gaming platforms, tech products, crypto apps, sci-fi applications, developer tools, entertainment

## 视觉 DNA（必须保留）

关键词：Neon, dark mode, terminal, HUD, sci-fi, glitch, dystopian, futuristic, matrix, tech noir。主色：#00FF00 (Matrix Green), #FF00FF (Magenta), #00FFFF (Cyan), #0D0D0D (Dark)。副色：Neon gradients, scanline overlays, glitch colors, terminal green accents。动效：Neon glow (text-shadow), glitch animations (skew/offset), scanlines (::before overlay), terminal fonts。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：background: #0D0D0D, color: #00FF00 or #FF00FF, font-family: monospace, text-shadow: 0 0 10px neon, animation: glitch (transform skew), ::before scanlines (repeating-linear-gradient)
- **原参考**：ui-ux-pro-max · styles.csv · #41 · 2020s Cyberpunk · Medium
- **字体**：font-family: monospace
- **配色**：`#00ff00` · `#ff00ff` · `#00ffff` · `#0d0d0d`
- **原样式条目**：`Cyberpunk UI`

## 交互契约

hover：霓虹描边 + 扫描线轻闪；focus：青绿 outline；press 像终端键，快到没延迟。

## 避免

- 不要把风格简化成只换一套颜色、字体或圆角；版式、层级和组件必须跟着变。
- 不要把两个主风格平均混搭；一个页面只选一个方向。
- 不要照抄示例中的「工程清单 / 叙事作坊」文案、来源品牌 logo，或把示例冒充成你的项目。
- 不要只做静态一帧而忽略上面的交互契约。

## AI 实作规则

- 先读预览与上面的 DNA；先写版式骨架，再上色，再补细节。
- 至少改两件不只是颜色的东西：版式/栅格、字级、圆角、描边、阴影、密度或交互之一。
- 一个页面只用这一种主风格；别把两种风格平均掺在一起。
- 示例里的「工程清单 / 叙事作坊」是统一试穿内容，不能当成你的产品文案，也不要照抄品牌名。
- 完成后对照「交互契约」检查 hover、focus、press、disabled 的真实状态；桌面 + 手机各看一次。

## 复制给 AI 的提示词

```text
用「Cyberpunk UI」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Neon, dark mode, terminal, HUD, sci-fi, glitch, dystopian, futuristic, matrix, tech noir。主色：#00FF00 (Matrix Green), #FF00FF (Magenta), #00FFFF (Cyan), #0D0D0D (Dark)。副色：Neon gradients, scanline overlays, glitch colors, terminal green accents。动效：Neon glow (text-shadow), glitch animations (skew/offset), scanlines (::before overlay), terminal fonts。字体：font-family: monospace；配色：#00ff00, #ff00ff, #00ffff, #0d0d0d。交互契约：hover：霓虹描边 + 扫描线轻闪；focus：青绿 outline；press 像终端键，快到没延迟。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
