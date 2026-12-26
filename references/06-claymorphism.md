---
rank: 6
style_strength: 5
id: "claymorphism"
name: "Claymorphism"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/06-claymorphism.jpg"
---

# 06 · Claymorphism

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/06-claymorphism.jpg](../previews/06-claymorphism.jpg)

## 适合的场景

Educational apps, children's apps, SaaS platforms, creative tools, fun-focused, onboarding, casual games

## 视觉 DNA（必须保留）

关键词：Soft 3D, chunky, playful, toy-like, bubbly, thick borders (3-4px), double shadows, rounded (16-24px)。主色：Pastel: Soft Peach #FDBCB4, Baby Blue #ADD8E6, Mint #98FF98, Lilac #E6E6FA, light BG。副色：Soft gradients (pastel-to-pastel), light/dark variations (20-30%), gradient subtle。动效：Inner+outer shadows (subtle, no hard lines), soft press (200ms ease-out), fluffy elements, smooth transitions。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：border-radius: 16-24px, border: 3-4px solid, box-shadow: inset -2px -2px 8px, 4px 4px 8px, background: pastel-gradient, animation: soft bounce (cubic-bezier 0.34, 1.56)
- **原参考**：ui-ux-pro-max · styles.csv · #9 · 2020s Modern · Medium
- **字体**：Avenir Next / Arial Rounded MT Bold / PingFang SC
- **配色**：`#fdbcb4` · `#add8e6` · `#98ff98` · `#e6e6fa`
- **原样式条目**：`Claymorphism`

## 交互契约

hover：弹性上浮、卡片抬 3px；press：阴影压扁；focus：白色厚边；300–500ms 一点回弹。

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
用「Claymorphism」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Soft 3D, chunky, playful, toy-like, bubbly, thick borders (3-4px), double shadows, rounded (16-24px)。主色：Pastel: Soft Peach #FDBCB4, Baby Blue #ADD8E6, Mint #98FF98, Lilac #E6E6FA, light BG。副色：Soft gradients (pastel-to-pastel), light/dark variations (20-30%), gradient subtle。动效：Inner+outer shadows (subtle, no hard lines), soft press (200ms ease-out), fluffy elements, smooth transitions。字体：Avenir Next / Arial Rounded MT Bold / PingFang SC；配色：#fdbcb4, #add8e6, #98ff98, #e6e6fa。交互契约：hover：弹性上浮、卡片抬 3px；press：阴影压扁；focus：白色厚边；300–500ms 一点回弹。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
