---
rank: 9
style_strength: 5
id: "editorial-grid-magazine"
name: "Editorial Grid / Magazine"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/09-editorial-grid-magazine.jpg"
---

# 09 · Editorial Grid / Magazine

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/09-editorial-grid-magazine.jpg](../previews/09-editorial-grid-magazine.jpg)

## 适合的场景

News sites, blogs, magazines, editorial content, long-form articles, journalism, publishing

## 视觉 DNA（必须保留）

关键词：Magazine layout, asymmetric grid, editorial typography, pull quotes, drop caps, column layout, print-inspired。主色：High contrast: Black #000000, White #FFFFFF, accent brand color。副色：Muted supporting, pull quote highlights, byline colors, section dividers。动效：Smooth scroll, reveal on scroll, parallax images, text animations, page-flip transitions。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：display: grid with named areas, column-count for text, ::first-letter for drop caps, blockquote styling, figure/figcaption, gap variations, font: serif for body, variable widths
- **原参考**：ui-ux-pro-max · styles.csv · #66 · 2020s Editorial Digital · Low
- **字体**：Songti SC / Noto Serif CJK SC / Georgia
- **配色**：`#000000` · `#ffffff`
- **原样式条目**：`Editorial Grid / Magazine`

## 交互契约

hover：红下划线；章节滚入淡入；按钮不做 pill，链接用文字—图形关系；滚动节奏慢。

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
用「Editorial Grid / Magazine」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：Magazine layout, asymmetric grid, editorial typography, pull quotes, drop caps, column layout, print-inspired。主色：High contrast: Black #000000, White #FFFFFF, accent brand color。副色：Muted supporting, pull quote highlights, byline colors, section dividers。动效：Smooth scroll, reveal on scroll, parallax images, text animations, page-flip transitions。字体：Songti SC / Noto Serif CJK SC / Georgia；配色：#000000, #ffffff。交互契约：hover：红下划线；章节滚入淡入；按钮不做 pill，链接用文字—图形关系；滚动节奏慢。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
