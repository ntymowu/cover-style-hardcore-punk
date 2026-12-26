---
rank: 47
style_strength: 3
id: "apple-health-dashboard"
name: "Health Dashboard"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/47-apple-health-dashboard.jpg"
---

# 47 · Health Dashboard

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/47-apple-health-dashboard.jpg](../previews/47-apple-health-dashboard.jpg)

## 适合的场景

健康 / 数据摘要仪表盘：一眼看总量，再下钻指标。

## 视觉 DNA（必须保留）

f2f2f7 底；右上 330px 多色活动环包着 11；白色/浅色 22px 圆角卡；红橙绿蓝紫做分类；大数字紧凑。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：`.mast-art` 用 conic-gradient 画 5 段 activity ring；项目索引 4 列白卡；模块/工具为浅色指标卡。
- **原参考**：apple-design-skill · Health Dashboard
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#f2f2f7` · `#ffffff` · `#fa114f` · `#ff9f0a` · `#30d158` · `#0a84ff` · `#bf5af2`
- **原样式条目**：`Health Dashboard`

## 交互契约

卡片可下钻；范围 segmented control 实时改数字；图表 hover 显示点；不只靠颜色编码，Reduce Motion 关动画。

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
用「Health Dashboard」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：f2f2f7 底；右上 330px 多色活动环包着 11；白色/浅色 22px 圆角卡；红橙绿蓝紫做分类；大数字紧凑。字体：SF Pro / system-ui / PingFang SC；配色：#f2f2f7, #ffffff, #fa114f, #ff9f0a, #30d158, #0a84ff, #bf5af2。交互契约：卡片可下钻；范围 segmented control 实时改数字；图表 hover 显示点；不只靠颜色编码，Reduce Motion 关动画。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
