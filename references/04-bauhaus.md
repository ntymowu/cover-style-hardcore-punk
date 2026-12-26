---
rank: 4
style_strength: 5
id: "bauhaus"
name: "Bauhaus (包豪斯)"
source: "ui-ux-pro-max"
source_license: "MIT"
preview: "../previews/04-bauhaus.jpg"
---

# 04 · Bauhaus (包豪斯)

**风格化程度**：5/5 · 强风格化　｜　**来源**：`ui-ux-pro-max`　｜　**许可**：MIT

**先看预览**：[previews/04-bauhaus.jpg](../previews/04-bauhaus.jpg)

## 适合的场景

Mobile-first apps needing high personality, onboarding flows, branding-forward product screens, artisan/design brands, editorial mobile experiences

## 视觉 DNA（必须保留）

关键词：bauhaus, geometric, constructivist, primary colors, hard shadow, bold, tactile, functional, poster, mechanical, architectural。主色：Primary Red #D02020, Primary Blue #1040C0, Primary Yellow #F0C020。副色：Background #F0F0F0 (Off-white), Foreground #121212 (Stark Black), Muted #E0E0E0。动效：Hard offset shadows (4px 4px 0px black), mechanical press active:translate, no smooth hover — instant 0ms transitions, dot grid pattern on sections, slide-over transitions。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：border-radius: 0px (cards/inputs) or 9999px (buttons/FAB), box-shadow: 4px 4px 0px 0px #121212, active:translate-x-[2px] active:translate-y-[2px] active:shadow-none, border: 2px solid #121212, font-family: Outfit, font-weight: 900 uppercase tracking-tighter (headlines)
- **原参考**：ui-ux-pro-max · styles.csv · #69 · 1919 Bauhaus Movement · Medium
- **字体**：font-family: Outfit
- **配色**：`#d02020` · `#1040c0` · `#f0c020` · `#f0f0f0` · `#121212` · `#e0e0e0`
- **原样式条目**：`Bauhaus (包豪斯)`

## 交互契约

hover：整块色块/圆块换色；press：硬位移；focus：粗方线，不用软阴影。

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
用「Bauhaus (包豪斯)」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：关键词：bauhaus, geometric, constructivist, primary colors, hard shadow, bold, tactile, functional, poster, mechanical, architectural。主色：Primary Red #D02020, Primary Blue #1040C0, Primary Yellow #F0C020。副色：Background #F0F0F0 (Off-white), Foreground #121212 (Stark Black), Muted #E0E0E0。动效：Hard offset shadows (4px 4px 0px black), mechanical press active:translate, no smooth hover — instant 0ms transitions, dot grid pattern on sections, slide-over transitions。字体：font-family: Outfit；配色：#d02020, #1040c0, #f0c020, #f0f0f0, #121212, #e0e0e0。交互契约：hover：整块色块/圆块换色；press：硬位移；focus：粗方线，不用软阴影。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 原始参考：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
