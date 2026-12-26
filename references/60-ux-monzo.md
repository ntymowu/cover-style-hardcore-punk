---
rank: 60
style_strength: 2
id: "ux-monzo"
name: "Monzo"
source: "ux-ui-agent-skills"
source_license: "MIT"
preview: "../previews/60-ux-monzo.jpg"
---

# 60 · Monzo

**风格化程度**：2/5 · 克制　｜　**来源**：`ux-ui-agent-skills`　｜　**许可**：MIT

**先看预览**：[previews/60-ux-monzo.jpg](../previews/60-ux-monzo.jpg)

## 适合的场景

消费者金融 / 银行 App / 友好的理财品牌。

## 视觉 DNA（必须保留）

mint-white #f2f8f3、navy #091723；hot coral #ff4f40 是对象色；32px 圆角卡；pill CTA 用 navy；800 字重 display。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：token：canvas #f2f8f3、primary #091723；rounded-large 32px；coral 只给 span/对象，CTA navy pill。
- **原参考**：ux-ui-agent-skills · monzo/DESIGN.md
- **字体**：Avenir Next / Helvetica Neue / sans-serif
- **配色**：`#f2f8f3` · `#091723` · `#ff4f40` · `#d9ff6f` · `#3b4c54`
- **原样式条目**：`Monzo`

## 交互契约

32px 大圆角；主 CTA 用深海军蓝 pill，coral 只作对象色；hover 变灰蓝；focus 3px 蓝环。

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
用「Monzo」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：mint-white #f2f8f3、navy #091723；hot coral #ff4f40 是对象色；32px 圆角卡；pill CTA 用 navy；800 字重 display。字体：Avenir Next / Helvetica Neue / sans-serif；配色：#f2f8f3, #091723, #ff4f40, #d9ff6f, #3b4c54。交互契约：32px 大圆角；主 CTA 用深海军蓝 pill，coral 只作对象色；hover 变灰蓝；focus 3px 蓝环。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/plugin87/ux-ui-agent-skills
- 原始参考：https://github.com/plugin87/ux-ui-agent-skills
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
