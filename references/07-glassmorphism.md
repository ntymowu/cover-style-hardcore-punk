---
rank: 7
style_strength: 5
id: "glassmorphism"
name: "Glassmorphism"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/07-glassmorphism.jpg"
---

# 07 · Glassmorphism

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/07-glassmorphism.jpg](../previews/07-glassmorphism.jpg)

## 适合的场景

Modern SaaS, financial dashboards, high-end corporate, lifestyle apps, modal overlays, navigation

## 视觉 DNA（必须保留）

关键词：Frosted glass, transparent, blurred background, layered, vibrant background, light source, depth, multi-layer。主色：Translucent white: rgba(255,255,255,0.1-0.3)。副色：Vibrant: Electric Blue #0080FF, Neon Purple #8B00FF, Vivid Pink #FF1493, Teal #20B2AA。动效：Backdrop blur (10-20px), subtle border (1px solid rgba white 0.2), light reflection, Z-depth。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：backdrop-filter: blur(15px), background: rgba(255, 255, 255, 0.15), border: 1px solid rgba(255,255,255,0.2), -webkit-backdrop-filter: blur(15px), z-index layering for depth
- **原参考**：ui-ux-pro-max · styles.csv · #3 · 2020s Modern · Medium
- **字体**：Helvetica Neue / Inter / system-ui（300–600 字重）
- **配色**：`#0080ff` · `#8b00ff` · `#ff1493` · `#20b2aa`
- **原样式条目**：`Glassmorphism`

## 交互契约

hover：白边与透光增强；press：内收 1px；focus：2px 浅光晕；控件悬浮在内容上，不是贴边条。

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
用「Glassmorphism」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Frosted glass, transparent, blurred background, layered, vibrant background, light source, depth, multi-layer。主色：Translucent white: rgba(255,255,255,0.1-0.3)。副色：Vibrant: Electric Blue #0080FF, Neon Purple #8B00FF, Vivid Pink #FF1493, Teal #20B2AA。动效：Backdrop blur (10-20px), subtle border (1px solid rgba white 0.2), light reflection, Z-depth。字体：Helvetica Neue / Inter / system-ui（300–600 字重）；配色：#0080ff, #8b00ff, #ff1493, #20b2aa。交互契约：hover：白边与透光增强；press：内收 1px；focus：2px 浅光晕；控件悬浮在内容上，不是贴边条。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
