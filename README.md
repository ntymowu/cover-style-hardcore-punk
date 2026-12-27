# Cover Style Atlas · 硬核且朋克

**66 design styles. One page each. Every preview uses the same demo content, so you can see what a style really changes.**  
**66 种设计风格，一份指南 + 一张全页预览。所有预览都套用同一份「工程清单首页 × 叙事作坊」样板。**

[ntymowu/cover-style-hardcore-punk](https://github.com/ntymowu/cover-style-hardcore-punk) · A design reference for humans and AI builders: pick a direction, open its one-page guide, and apply its layout, type, material and interaction rules to your own page — not just its colours.

[![66 cover design styles ranked from strongest to quietest](overview-thumb.jpg)](overview.png)

*[Open the full 2048 × 4961 overview](overview.png). Read left → right, top → bottom: **01 = most visually stylised, 66 = most restrained**. This is an editorial judgement about visual identity, **not a quality score or an official ranking**.*

## What is in here

| Path | What it is — for a human |
|---|---|
| [`SKILL.md`](SKILL.md) | The entry point for an AI agent (Claude Code / Codex / other Agent Skills readers). It explains how to pick and apply a style. |
| [`references/00-index.md`](references/00-index.md) | Human-readable index of all 66 styles in ranked order. |
| [`references/`](references/) | **66 one-page guides** — one per style. Each says when to use it, its visual DNA, layout / font / palette, interaction contract, what to avoid and a copy-paste prompt. |
| [`previews/`](previews/) | **66 full-page previews**, 1200 px wide, numbered to match the guides. The file name is the rank + id. |
| [`overview.png`](overview.png) · [`overview-thumb.jpg`](overview-thumb.jpg) | **One contact sheet of all 66, ranked by how strong the styling reads.** The image at the top of this page. |
| [`catalog.json`](catalog.json) | Machine-readable index: rank, id, name, source, licence, strength, guide path, preview path, interaction. |
| [`CREDITS.md`](CREDITS.md) · [`licenses/`](licenses/) | Upstream sources, their licences and attribution. |
| [`LICENSE`](LICENSE) · [`RELEASE-SCHEDULE.md`](RELEASE-SCHEDULE.md) | **Declaude Project License 1.2 (DPL 1.2)** for our original writing and previews — source-available, not OSI-approved open source; excludes Anthropic, PBC and defined related parties. Eligible recipients must accept via the schedule and keep Claude / Claude Code out of Project work. No separate CLA. |
| [`GITHUB.md`](GITHUB.md) | Plain-Chinese guide to how GitHub displays this repo and how to publish it. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to add a 67th style without breaking the layout. |

## Start in 30 seconds

1. Look at the [overview](overview.png) and pick a number.
2. Open that guide, e.g. **[01 · Brutalism](references/01-brutalism.md)** or **[09 · Editorial Grid / Magazine](references/09-editorial-grid-magazine.md)**.
3. Read → use the prompt at the bottom with an AI, or give the guide + preview to your designer.

Want the most distinctive first? Start with [01 Brutalism](references/01-brutalism.md), [02 Cyberpunk UI](references/02-cyberpunk-ui.md), [03 Y2K Aesthetic](references/03-y2k-aesthetic.md), [04 Bauhaus](references/04-bauhaus.md), [05 Neubrutalism](references/05-neubrutalism.md), [06 Claymorphism](references/06-claymorphism.md), [07 Glassmorphism](references/07-glassmorphism.md), [08 Neumorphism](references/08-neumorphism.md).

## For an AI assistant

Read [`SKILL.md`](SKILL.md) first. Then:

- select 1–2 candidate styles from [`references/00-index.md`](references/00-index.md);
- read the chosen 1-page guide **and** look at its preview;
- implement its layout skeleton and interaction contract before styling details;
- keep the user's content — do **not** copy the demo's “工程清单 / 叙事作坊” text.

`catalog.json` is the fastest machine-readable way to filter by source, strength or use case.

## Why all previews look similar

That is the point: every preview has the **same content and same page structure**, and only the design system changes. It is a controlled comparison of layout, type hierarchy, borders, radius, material, density and interaction. The previews are our re-creations, not official samples. See [`CREDITS.md`](CREDITS.md).

## Sources

Built with reference to seven open skill collections: **ui-ux-pro-max**, **huashu-design**, **hallmark**, **theme-factory**, **apple-design-skill**, **ux-ui-agent-skills**, and **Editable-Design**. The screen names and rules come from those projects; the page builds, 66 guides, curation and this repo are original work. Their licences are preserved in [`CREDITS.md`](CREDITS.md) and [`licenses/`](licenses/). Our unslop audit follows [heydamir/unslop](https://github.com/heydamir/unslop) (CC BY 4.0).

## Licence

Original guides, README compositions, curation and the re-rendered preview images are licensed under the **[Declaude Project License 1.2 (DPL 1.2)](LICENSE)**, with its [Release Schedule](RELEASE-SCHEDULE.md).

DPL 1.2 is **source-available, not OSI-approved open source**. It excludes Anthropic, PBC, its Group, certain related owners, and parties acting for them. Eligible recipients must accept the licence through the process in the Release Schedule and keep Claude, Claude Code and other Restricted Tools out of Project work. No separate CLA is required.

Upstream style definitions and sample material remain under their own licences (MIT / Apache-2.0); see [`CREDITS.md`](CREDITS.md). The DPL 1.2 text is copied unchanged from [a764506248/declaude-license](https://github.com/a764506248/declaude-license/tree/main).

**Version 1.0.0 · 2026-12-26**
