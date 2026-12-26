---
rank: 8
style_strength: 5
id: "neumorphism"
name: "Neumorphism"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/08-neumorphism.jpg"
---

# 08 · Neumorphism

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/08-neumorphism.jpg](../previews/08-neumorphism.jpg)

## 适合的场景

Health/wellness apps, meditation platforms, fitness trackers, minimal interaction UIs

## 视觉 DNA（必须保留）

关键词：Soft UI, embossed, debossed, convex, concave, light source, subtle depth, rounded (12-16px), monochromatic。主色：Light pastels: Soft Blue #C8E0F4, Soft Pink #F5E0E8, Soft Grey #E8E8E8。副色：Tints/shades (±30%), gradient subtlety, color harmony。动效：Soft box-shadow (multiple: -5px -5px 15px, 5px 5px 15px), smooth press (150ms), inner subtle shadow。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：border-radius: 12-16px, box-shadow: -5px -5px 15px rgba(0,0,0,0.1), 5px 5px 15px rgba(255,255,255,0.8), background: linear-gradient(145deg, color1, color2), transform: scale on press
- **原参考**：ui-ux-pro-max · styles.csv · #2 · 2020s Modern · Medium
- **字体**：-apple-system / SF Pro / PingFang SC
- **配色**：`#c8e0f4` · `#f5e0e8` · `#e8e8e8`
- **原样式条目**：`Neumorphism`

## 交互契约

hover：凹凸减弱、轻轻浮起；press：整块沉下去；focus：只加一圈蓝色环；动效短而软。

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
用「Neumorphism」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Soft UI, embossed, debossed, convex, concave, light source, subtle depth, rounded (12-16px), monochromatic。主色：Light pastels: Soft Blue #C8E0F4, Soft Pink #F5E0E8, Soft Grey #E8E8E8。副色：Tints/shades (±30%), gradient subtlety, color harmony。动效：Soft box-shadow (multiple: -5px -5px 15px, 5px 5px 15px), smooth press (150ms), inner subtle shadow。字体：-apple-system / SF Pro / PingFang SC；配色：#c8e0f4, #f5e0e8, #e8e8e8。交互契约：hover：凹凸减弱、轻轻浮起；press：整块沉下去；focus：只加一圈蓝色环；动效短而软。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
