---
rank: 64
style_strength: 2
id: "bento-box-grid"
name: "Bento Box Grid"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/64-bento-box-grid.jpg"
---

# 64 · Bento Box Grid

**风格化程度**：2/5 · 克制　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/64-bento-box-grid.jpg](../previews/64-bento-box-grid.jpg)

## 适合的场景

Dashboards, product pages, portfolios, Apple-style marketing, feature showcases, SaaS

## 视觉 DNA（必须保留）

关键词：Modular cards, asymmetric grid, varied sizes, Apple-style, dashboard tiles, negative space, clean hierarchy, cards。主色：Neutral base + brand accent, #FFFFFF, #F5F5F5, brand primary。副色：Subtle gradients, shadow variations, accent highlights for interactive cards。动效：grid-template with varied spans, rounded-xl (16px), subtle shadows, hover scale (1.02), smooth transitions。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：display: grid, grid-template-columns: repeat(4, 1fr), grid-auto-rows: 200px, gap: 16px, border-radius: 24px, background: #FFFFFF, box-shadow: 0 4px 6px rgba(0,0,0,0.05)
- **原参考**：ui-ux-pro-max · styles.csv · #39 · 2020s Apple · Low
- **字体**：-apple-system / SF Pro Display / PingFang SC
- **配色**：`#ffffff` · `#f5f5f5`
- **原样式条目**：`Bento Box Grid`

## 交互契约

hover：整张 tile 抬 4px、阴影加深；点开：tile 内展开；键盘 focus 必须可见，grid 不跳。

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
用「Bento Box Grid」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Modular cards, asymmetric grid, varied sizes, Apple-style, dashboard tiles, negative space, clean hierarchy, cards。主色：Neutral base + brand accent, #FFFFFF, #F5F5F5, brand primary。副色：Subtle gradients, shadow variations, accent highlights for interactive cards。动效：grid-template with varied spans, rounded-xl (16px), subtle shadows, hover scale (1.02), smooth transitions。字体：-apple-system / SF Pro Display / PingFang SC；配色：#ffffff, #f5f5f5。交互契约：hover：整张 tile 抬 4px、阴影加深；点开：tile 内展开；键盘 focus 必须可见，grid 不跳。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
