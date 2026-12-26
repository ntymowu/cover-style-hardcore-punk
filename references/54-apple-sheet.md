---
rank: 54
style_strength: 3
id: "apple-sheet"
name: "Bottom Sheet"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/54-apple-sheet.jpg"
---

# 54 · Bottom Sheet

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/54-apple-sheet.jpg](../previews/54-apple-sheet.jpg)

## 适合的场景

单任务底部弹出层（筛选、编辑、详情）。

## 视觉 DNA（必须保留）

430px 手机 + 暗背景，底部 22px 圆角 sheet，顶部 grabber；sheet 里只放一个项目任务。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：暗背景上只留 `.project`；浅色 sheet `border-radius:22px 22px 0 0`，`::before` 画 grabber；否则内容隐藏。
- **原参考**：apple-design-skill · Bottom Sheet
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#2c2c2e` · `#f2f2f7` · `#1d1d1f` · `#007aff` · `#c7c7cc`
- **原样式条目**：`Bottom Sheet`

## 交互契约

底部上拉，带 grabber；下拉关闭、点背景取消；支持 medium/large detents；打开时底层不可点，Esc 退出。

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
用「Bottom Sheet」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：430px 手机 + 暗背景，底部 22px 圆角 sheet，顶部 grabber；sheet 里只放一个项目任务。字体：SF Pro / system-ui / PingFang SC；配色：#2c2c2e, #f2f2f7, #1d1d1f, #007aff, #c7c7cc。交互契约：底部上拉，带 grabber；下拉关闭、点背景取消；支持 medium/large detents；打开时底层不可点，Esc 退出。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
