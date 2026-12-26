---
rank: 49
style_strength: 3
id: "apple-macos-sidebar"
name: "macOS Sidebar"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/49-apple-macos-sidebar.jpg"
---

# 49 · macOS Sidebar

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/49-apple-macos-sidebar.jpg](../previews/49-apple-macos-sidebar.jpg)

## 适合的场景

macOS 桌面管理台、项目浏览器、分栏式工具。很多项目要左侧切换，右侧持续查看。

## 视觉 DNA（必须保留）

macOS 原生窗口：三色窗控 + 工具列，左侧 236px 项目侧栏，右侧内容。系统字体、系统蓝 #007aff、#f5f5f7 底、白面板、1px 细线；按钮 8px 圆角。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：Mac 窗口原型：`::before` 画窗体标题条；`.workspace` 236px sidebar + main；主/副按钮、侧栏 active 行。
- **原参考**：apple-design-skill · macOS window/sidebar
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#f5f5f7` · `#ffffff` · `#1d1d1f` · `#007aff` · `#8e8e93`
- **原样式条目**：`macOS Sidebar`

## 交互契约

左栏切项目，⌘1–⌘9；Return 进入；工具栏与主菜单都能到同一命令；hover 只做浅灰底，focus 3px 蓝环。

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
用「macOS Sidebar」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：macOS 原生窗口：三色窗控 + 工具列，左侧 236px 项目侧栏，右侧内容。系统字体、系统蓝 #007aff、#f5f5f7 底、白面板、1px 细线；按钮 8px 圆角。字体：SF Pro / system-ui / PingFang SC；配色：#f5f5f7, #ffffff, #1d1d1f, #007aff, #8e8e93。交互契约：左栏切项目，⌘1–⌘9；Return 进入；工具栏与主菜单都能到同一命令；hover 只做浅灰底，focus 3px 蓝环。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
