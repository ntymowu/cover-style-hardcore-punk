---
rank: 58
style_strength: 2
id: "ux-linear"
name: "Linear"
source: "ux-ui-agent-skills"
source_license: "MIT"
preview: "../previews/58-ux-linear.jpg"
---

# 58 · Linear

**风格化程度**：2/5 · 克制　｜　**来源**：`ux-ui-agent-skills`　｜　**许可**：MIT

**先看预览**：[previews/58-ux-linear.jpg](../previews/58-ux-linear.jpg)

## 适合的场景

键盘驱动的项目管理、issue tracker、开发者工具。

## 视觉 DNA（必须保留）

近黑 #08090a 画布 + #0f1011 面板；Inter 510 紧字距大标题；浅色 pill CTA；1px 透明白 hairline；indigo #7170ff 只做 focus/accent。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：实测 token：画布 #08090a、面板 #0f1011、字重 510、卡片 radius 9px、primary 为浅色 pill。
- **原参考**：ux-ui-agent-skills · linear-app/DESIGN.md
- **字体**：Inter Variable / SF Pro Display / system-ui
- **配色**：`#08090a` · `#0f1011` · `#f7f8f8` · `#8a8f98` · `#7170ff`
- **原样式条目**：`Linear`

## 交互契约

⌘K 搜索、↑↓ 选择；hover 亮面板，focus 蓝紫环；primary 是浅色 pill；9px 小圆角，大字用 510 字重。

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
用「Linear」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：近黑 #08090a 画布 + #0f1011 面板；Inter 510 紧字距大标题；浅色 pill CTA；1px 透明白 hairline；indigo #7170ff 只做 focus/accent。字体：Inter Variable / SF Pro Display / system-ui；配色：#08090a, #0f1011, #f7f8f8, #8a8f98, #7170ff。交互契约：⌘K 搜索、↑↓ 选择；hover 亮面板，focus 蓝紫环；primary 是浅色 pill；9px 小圆角，大字用 510 字重。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/plugin87/ux-ui-agent-skills
- 原始参考：https://github.com/plugin87/ux-ui-agent-skills
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
