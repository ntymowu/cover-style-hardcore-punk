---
rank: 51
style_strength: 3
id: "apple-ios-grouped"
name: "iOS Inset Grouped"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/51-apple-ios-grouped.jpg"
---

# 51 · iOS Inset Grouped

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/51-apple-ios-grouped.jpg](../previews/51-apple-ios-grouped.jpg)

## 适合的场景

设置 / 偏好 / 分组明细这类 iOS 表单。

## 视觉 DNA（必须保留）

iOS inset grouped：f2f2f7 底、白色 16px 圆角列表、1px 分隔、右 chevron；行高 44pt；大标题 36px。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：整个页面是分组 list：`.cards` 改白底列表，行右侧 `›`，行高 44pt；项目索引同款 inset list。
- **原参考**：apple-design-skill · iOS Inset Grouped
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#f2f2f7` · `#ffffff` · `#1d1d1f` · `#6e6e73` · `#007aff`
- **原样式条目**：`iOS Inset Grouped`

## 交互契约

行点击进详情、右侧 chevron；左滑置顶/删除，长按出 context menu；行高固定，目标 ≥44pt。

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
用「iOS Inset Grouped」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：iOS inset grouped：f2f2f7 底、白色 16px 圆角列表、1px 分隔、右 chevron；行高 44pt；大标题 36px。字体：SF Pro / system-ui / PingFang SC；配色：#f2f2f7, #ffffff, #1d1d1f, #6e6e73, #007aff。交互契约：行点击进详情、右侧 chevron；左滑置顶/删除，长按出 context menu；行高固定，目标 ≥44pt。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
