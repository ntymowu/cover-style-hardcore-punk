---
rank: 32
style_strength: 4
id: "theme-factory-sunset-boulevard"
name: "Sunset Boulevard"
source: "theme-factory"
source_license: "Apache-2.0"
preview: "../previews/32-theme-factory-sunset-boulevard.jpg"
---

# 32 · Sunset Boulevard

**风格化程度**：4/5 · 鲜明　｜　**来源**：`theme-factory`　｜　**许可**：Apache-2.0

**先看预览**：[previews/32-theme-factory-sunset-boulevard.jpg](../previews/32-theme-factory-sunset-boulevard.jpg)

## 适合的场景

Creative pitches, marketing presentations, lifestyle brands, event promotions, inspirational content.

## 视觉 DNA（必须保留）

A warm and vibrant theme inspired by golden hour sunsets, perfect for energetic and creative presentations.

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：官方 theme-showcase.pdf · 第 2 / 10 页
- **原参考**：anthropics/skills · theme-factory
- **字体**：标题：DejaVu Serif Bold · 正文：DejaVu Sans
- **配色**：`#e76f51` · `#f4a261` · `#e9c46a` · `#264653`
- **原样式条目**：`Sunset Boulevard`

## 交互契约

横向滑页 + 圆点导航；hover 卡片上浮 3px；按钮用日落的亮度加深，300ms 暖过渡。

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
用「Sunset Boulevard」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：A warm and vibrant theme inspired by golden hour sunsets, perfect for energetic and creative presentations。字体：标题：DejaVu Serif Bold · 正文：DejaVu Sans；配色：#e76f51, #f4a261, #e9c46a, #264653。交互契约：横向滑页 + 圆点导航；hover 卡片上浮 3px；按钮用日落的亮度加深，300ms 暖过渡。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/anthropics/skills/tree/main/skills/theme-factory
- 原始参考：https://github.com/anthropics/skills/blob/main/skills/theme-factory/themes/sunset-boulevard.md
- 上游许可：Apache-2.0；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
