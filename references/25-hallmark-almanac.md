---
rank: 25
style_strength: 4
id: "hallmark-almanac"
name: "Almanac"
source: "hallmark"
source_license: "MIT"
preview: "../previews/25-hallmark-almanac.jpg"
---

# 25 · Almanac

**风格化程度**：4/5 · 鲜明　｜　**来源**：`hallmark`　｜　**许可**：MIT

**先看预览**：[previews/25-hallmark-almanac.jpg](../previews/25-hallmark-almanac.jpg)

## 适合的场景

内容出版 / 长文 / 品牌官网

## 视觉 DNA（必须保留）

材质：A reference book on slate paper, exact to the decimal.。气质：Editorial。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：Hallmark 官方主题页 · 1200×750 截图
- **原参考**：hallmark · Editorial
- **字体**：标题："Hanken Grotesk", ui-sans-serif, system-ui, sans-serif · 正文：Newsreader, ui-serif, Georgia, serif
- **配色**：`oklch(84% 0.012 245)` · `oklch(16% 0.020 245)` · `oklch(45% 0.180 350)`
- **原样式条目**：`Almanac`

## 交互契约

hover：行底色只淡粉一次；focus：2px 洋红；表格行像查书，不弹跳；键盘表格式移动。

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
用「Almanac」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：材质：A reference book on slate paper, exact to the decimal.。气质：Editorial。字体：标题："Hanken Grotesk", ui-sans-serif, system-ui, sans-serif · 正文：Newsreader, ui-serif, Georgia, serif；配色：oklch(84% 0.012 245), oklch(16% 0.020 245), oklch(45% 0.180 350)。交互契约：hover：行底色只淡粉一次；focus：2px 洋红；表格行像查书，不弹跳；键盘表格式移动。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/Nutlope/hallmark
- 原始参考：https://www.usehallmark.com/themes/almanac/
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
