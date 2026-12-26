---
rank: 50
style_strength: 3
id: "apple-ios-tabbar"
name: "iOS Tab Bar"
source: "apple-design-skill"
source_license: "MIT"
preview: "../previews/50-apple-ios-tabbar.jpg"
---

# 50 · iOS Tab Bar

**风格化程度**：3/5 · 中等　｜　**来源**：`apple-design-skill`　｜　**许可**：MIT

**先看预览**：[previews/50-apple-ios-tabbar.jpg](../previews/50-apple-ios-tabbar.jpg)

## 适合的场景

iOS phone app 的 4 个一等分区，需要始终可见的底部导航。

## 视觉 DNA（必须保留）

430px phone；44px 大标题；底部 4 项 Tab Bar；白色 20px 圆角卡；系统蓝 #007aff；44pt 触控；1px hairline。

## 版式 / 组件 / 字体 / 配色

- **版式与实现参考**：`.sample` 430px 手机壳；`::after` 画 62px tab bar；项目索引两列胶囊；列表行用 1px hairline。
- **原参考**：apple-design-skill · iOS Tab Bar
- **字体**：SF Pro / system-ui / PingFang SC
- **配色**：`#f2f2f7` · `#ffffff` · `#1d1d1f` · `#007aff` · `#8e8e93`
- **原样式条目**：`iOS Tab Bar`

## 交互契约

底部 4 个 tab 只切视图；边缘右滑返回；点按目标 ≥44pt、按下有压暗；tab 不隐藏不滚动。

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
用「iOS Tab Bar」这个设计风格来做：［写你的页面 / 封面 / 任务］。按这些规则执行：430px phone；44px 大标题；底部 4 项 Tab Bar；白色 20px 圆角卡；系统蓝 #007aff；44pt 触控；1px hairline。字体：SF Pro / system-ui / PingFang SC；配色：#f2f2f7, #ffffff, #1d1d1f, #007aff, #8e8e93。交互契约：底部 4 个 tab 只切视图；边缘右滑返回；点按目标 ≥44pt、按下有压暗；tab 不隐藏不滚动。先重排版式、字级、组件和状态，再检查一眼是否还认得出这个风格；不要只换颜色，也不要照抄示例里的工程清单 / 叙事作坊文案。
```

## 来源与许可

- 上游项目：https://github.com/dickwu/apple-design-skill
- 原始参考：https://github.com/dickwu/apple-design-skill
- 上游许可：MIT；本指南与试穿预览的许可见仓库根目录 `LICENSE` / `CREDITS.md`。
