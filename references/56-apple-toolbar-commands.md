---
rank: 56
style_strength: 3
id: "apple-toolbar-commands"
name: "Toolbar Commands"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/56-apple-toolbar-commands.jpg"
---

# 56 · Toolbar Commands

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/56-apple-toolbar-commands.jpg](../previews/56-apple-toolbar-commands.jpg)

## 适合的场景

菜单栏和键盘命令很丰富的 macOS 工具。

## 视觉 DNA（必须保留）

1360px macOS 窗口；顶部菜单栏文本 + 快捷键 keycap pills（⌘）；4 列项目索引；紧凑大标题 54px；更少纵向空间、更多按键提示。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：`.sample::before` 菜单栏；`.pills` 改成键盘键帽；项目索引 4 列；上方 hero 较矮、工具条感强。
- **原参考**：apple-design-skill · Toolbar Commands
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#f5f5f7` · `#ffffff` · `#1d1d1f` · `#007aff` · `#3a3a3c`
- **原样式条目**：`Toolbar Commands`

## 交互契约

工具栏和菜单栏双路径，每条命令都能从菜单找到；用系统标准 ⌘ 快捷键；segmented 有选中态，Esc 取消。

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
用「Toolbar Commands」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：1360px macOS 窗口；顶部菜单栏文本 + 快捷键 keycap pills（⌘）；4 列项目索引；紧凑大标题 54px；更少纵向空间、更多按键提示。字体：SF Pro / system-ui / PingFang SC；配色：#f5f5f7, #ffffff, #1d1d1f, #007aff, #3a3a3c。交互契约：工具栏和菜单栏双路径，每条命令都能从菜单找到；用系统标准 ⌘ 快捷键；segmented 有选中态，Esc 取消。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
