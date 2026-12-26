---
rank: 40
style_strength: 4
id: "editable-campaign"
name: "Campaign Poster"
source: "Editable-Design"
source_license: "Apache-2.0"
preview: "../previews/40-editable-campaign.jpg"
---

# 40 · Campaign Poster

**风格化程度**：4/5 · 鲜明　｜　**来源**：`Editable-Design`　｜　**许可**：Apache-2.0

**先看预览**：[previews/40-editable-campaign.jpg](../previews/40-editable-campaign.jpg)

## 适合的场景

活动主视觉 / 大标语 campaign / 社媒海报。

## 视觉 DNA（必须保留）

朱红 #d63c27 整版；黑色 Impact 大标题 175px；芥末黄 #ffd45f 巨型 3；粗 3-5px 黑边 + 6px 硬阴影；奶油模块卡。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：1080 宽固定画布；`.sample::after` 叠巨大 3；黑色粗边 + 硬阴影；把模块读成广告条。
- **原参考**：Editable-Design · 固定画布 Campaign Poster
- **字体**：Impact / Arial Black / sans-serif
- **配色**：`#d63c27` · `#ffd45f` · `#17140d` · `#f7ecd4` · `#f4a451`
- **原样式条目**：`Campaign Poster`

## 交互契约

先看 3 再扫模块；按钮 hover 反相，press 位移 4px；海报纸张不让悬停放大。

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
用「Campaign Poster」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：朱红 #d63c27 整版；黑色 Impact 大标题 175px；芥末黄 #ffd45f 巨型 3；粗 3-5px 黑边 + 6px 硬阴影；奶油模块卡。字体：Impact / Arial Black / sans-serif；配色：#d63c27, #ffd45f, #17140d, #f7ecd4, #f4a451。交互契约：先看 3 再扫模块；按钮 hover 反相，press 位移 4px；海报纸张不让悬停放大。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/yejy53/Editable-Design/tree/main/skills/editable-design
- 原始参考：https://github.com/yejy53/Editable-Design/tree/main/skills/editable-design
- 上游许可：Apache-2.0；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
