---
rank: 63
style_strength: 2
id: "ux-wikipedia"
name: "Wikipedia"
source: "ux-ui-agent-skills"
source_license: "MIT"
preview: "../previews/63-ux-wikipedia.jpg"
---

# 63 · Wikipedia

**风格化程度**：2/5 · 克制　｜　**来源**：`ux-ui-agent-skills`　｜　**许可**：MIT

**先看预览**：[previews/63-ux-wikipedia.jpg](../previews/63-ux-wikipedia.jpg)

## 适合的场景

百科 / 参考资料 / 知识页面。

## 视觉 DNA（必须保留）

白底；14px 系统 sans + Linux Libertine 的 serif 标题；#3366cc 链接；2px 圆角；密排正文；标题底边线。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：token：radius 2px、primary #3366cc、body 14px；`.mast h1` 用 serif；链接、列表更密。
- **原参考**：ux-ui-agent-skills · wikipedia/DESIGN.md
- **字体**：Linux Libertine / Hoefler Text / Georgia + system sans
- **配色**：`#ffffff` · `#202122` · `#54595d` · `#3366cc` · `#a2a9b1`
- **原样式条目**：`Wikipedia`

## 交互契约

蓝链可点；hover 加 #eaecf0 底与下划线；tab focus 留 outline；2px 圆角；正文 14px，滚动就是阅读。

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
用「Wikipedia」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：白底；14px 系统 sans + Linux Libertine 的 serif 标题；#3366cc 链接；2px 圆角；密排正文；标题底边线。字体：Linux Libertine / Hoefler Text / Georgia + system sans；配色：#ffffff, #202122, #54595d, #3366cc, #a2a9b1。交互契约：蓝链可点；hover 加 #eaecf0 底与下划线；tab focus 留 outline；2px 圆角；正文 14px，滚动就是阅读。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/plugin87/ux-ui-agent-skills
- 原始参考：https://github.com/plugin87/ux-ui-agent-skills
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
