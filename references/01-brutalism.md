---
rank: 1
style_strength: 5
id: "brutalism"
name: "Brutalism"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/01-brutalism.jpg"
---

# 01 · Brutalism

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/01-brutalism.jpg](../previews/01-brutalism.jpg)

## 适合的场景

Design portfolios, artistic projects, counter-culture brands, editorial/media sites, tech blogs

## 视觉 DNA（必须保留）

关键词：Raw, unpolished, stark, high contrast, plain text, default fonts, visible borders, asymmetric, anti-design。主色：Primary: Red #FF0000, Blue #0000FF, Yellow #FFFF00, Black #000000, White #FFFFFF。副色：Limited: Neon Green #00FF00, Hot Pink #FF00FF, minimal secondary。动效：No smooth transitions (instant), sharp corners (0px), bold typography (700+), visible grid, large blocks。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：border-radius: 0px, transition: none or 0s, font-family: system-ui or monospace, font-weight: 700+, border: visible 2-4px, colors: #FF0000, #0000FF, #FFFF00, #000000, #FFFFFF
- **原参考**：ui-ux-pro-max · styles.csv · #4 · 1950s Brutalist · Low
- **字体**：font-family: system-ui or monospace
- **配色**：`#ff0000` · `#0000ff` · `#ffff00` · `#000000` · `#ffffff` · `#00ff00` · `#ff00ff`
- **原样式条目**：`Brutalism`

## 交互契约

hover：硬阴影位移、按钮跟着顶出；press：阴影被压扁；focus：3px 粗黑框；转场要硬切。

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
用「Brutalism」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Raw, unpolished, stark, high contrast, plain text, default fonts, visible borders, asymmetric, anti-design。主色：Primary: Red #FF0000, Blue #0000FF, Yellow #FFFF00, Black #000000, White #FFFFFF。副色：Limited: Neon Green #00FF00, Hot Pink #FF00FF, minimal secondary。动效：No smooth transitions (instant), sharp corners (0px), bold typography (700+), visible grid, large blocks。字体：font-family: system-ui or monospace；配色：#ff0000, #0000ff, #ffff00, #000000, #ffffff, #00ff00, #ff00ff。交互契约：hover：硬阴影位移、按钮跟着顶出；press：阴影被压扁；focus：3px 粗黑框；转场要硬切。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
