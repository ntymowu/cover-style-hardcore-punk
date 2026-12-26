---
rank: 53
style_strength: 3
id: "apple-notes"
name: "Notes Editor"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/53-apple-notes.jpg"
---

# 53 · Notes Editor

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/53-apple-notes.jpg](../previews/53-apple-notes.jpg)

## 适合的场景

笔记 / 文档阅读编辑；轻量项目页。

## 视觉 DNA（必须保留）

纸张米白 #fbf9ef + 淡黄高亮；左侧 235px index；标题 52px 带黄色高亮；轻量列表文本；系统字体。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：`.sample` 1210px 记事本：浅米纸 + 左侧 index；`.mast h1 span` 像黄色荧光笔；模块/工具去边框，像笔记段落。
- **原参考**：apple-design-skill · Notes Editor
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#fbf9ef` · `#f3efdf` · `#1d1d1f` · `#ffe66d` · `#8a8171`
- **原样式条目**：`Notes Editor`

## 交互契约

左选条右改文；自动保存；工具条按需出现；点链接/勾选清单，Undo 可挽回；不需要保存按钮。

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
用「Notes Editor」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：纸张米白 #fbf9ef + 淡黄高亮；左侧 235px index；标题 52px 带黄色高亮；轻量列表文本；系统字体。字体：SF Pro / system-ui / PingFang SC；配色：#fbf9ef, #f3efdf, #1d1d1f, #ffe66d, #8a8171。交互契约：左选条右改文；自动保存；工具条按需出现；点链接/勾选清单，Undo 可挽回；不需要保存按钮。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
