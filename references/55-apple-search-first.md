---
rank: 55
style_strength: 3
id: "apple-search-first"
name: "Search-First"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/55-apple-search-first.jpg"
---

# 55 · Search-First

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/55-apple-search-first.jpg](../previews/55-apple-search-first.jpg)

## 适合的场景

搜索或命令是主要入口的应用。

## 视觉 DNA（必须保留）

搜索优先：顶部 68px 标题，中心 710px 白色搜索框（14px 圆角、浅阴影），下方快速筛选；内容作为结果列表。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：`.mast` 居中；`.lede` 改 710px 搜索框；`.mast-art` 不显示；`workspace` 250/1fr 的结果区。
- **原参考**：apple-design-skill · Search-First
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#f2f2f7` · `#ffffff` · `#1d1d1f` · `#007aff` · `#8e8e93`
- **原样式条目**：`Search-First`

## 交互契约

聚焦即展开建议；↑↓ 选择，Return 执行，Esc 清空/退出；搜索字段常在，取消按钮只在有输入时出现。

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
用「Search-First」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：搜索优先：顶部 68px 标题，中心 710px 白色搜索框（14px 圆角、浅阴影），下方快速筛选；内容作为结果列表。字体：SF Pro / system-ui / PingFang SC；配色：#f2f2f7, #ffffff, #1d1d1f, #007aff, #8e8e93。交互契约：聚焦即展开建议；↑↓ 选择，Return 执行，Esc 清空/退出；搜索字段常在，取消按钮只在有输入时出现。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
