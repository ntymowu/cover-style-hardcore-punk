---
name: cover-style-hardcore-punk
description: Choose and apply one of 66 art-directed cover/interface styles. Use when a user wants a distinctive visual direction for a webpage, app screen, poster, slide or cover, or asks for a style library. Read the chosen style guide and its preview before changing layout, typography, colour and interaction.
---

# Cover Style Atlas

66 design directions for pages, covers, slides and interfaces. The library is a **style selector plus build contract**; do not treat the previews as moodboards or copy the demo's content.

## Workflow

1. **Read the task.** Decide the medium, audience, content density, device, and any brand constraint.
2. **Pick a candidate.** Open `references/00-index.md` (ranked by how strongly the style reads) or filter `catalog.json` by `tags`, `fit`, `style_strength` and `source`. If the user named a style, honour it.
3. **Read before drawing.** Open exactly one matching `references/NN-id.md` and look at its `previews/NN-id.jpg`. Do not design from the style's name alone.
4. **Write a 3-line style contract** from the guide: three signature moves, two layout constraints, one interaction rule. If any is vague, re-read the preview.
5. **Build the skeleton first.** Reproduce the preview's composition and hierarchy; next type and spacing; then surface, colour and components. At least two non-colour decisions (layout, type scale, radius, border, shadow, density, interaction) must change from a generic template.
6. **Test with the preview beside it.** Turn the style name off: can someone still recognise the style? Check hover / focus / press / disabled and a mobile width.
7. **Return a short note** naming the chosen style, its rank and the signature moves you kept.

## Guardrails

- One dominant style per page; do not blend two styles unless the user explicitly asks for a mash-up.
- Use the **style's rules**, not the source brand's logos, copy, or protected assets. “GitHub” or “Airbnb” here means the published design language.
- Do not copy “工程清单 / 叙事作坊” or the sample's project names into the user's content. It is shared demo copy only.
- "Stronger" (low rank number) is not automatically better. Match `fit` to the task; restrained styles are often the right choice for data-heavy products.
- Never silently use a lower-quality style because it is easier. Prefer the one that fits the content and keep its constraints.

## Strength scale

`style_strength`: **5 强风格化** (ranks 1–16) · **4 鲜明** (17–42) · **3 中等** (43–57) · **2 克制** (58–66). This is an editorial visual-identity scale, **not quality**. You may cross-reference `fit` for the right fit.

## Files

- `references/00-index.md` — all 66, in ranked order.
- `references/NN-id.md` — one-page guide: use case, visual DNA, layout / type / palette, interaction contract, “copy to AI” prompt, source.
- `previews/NN-id.jpg` — the complete demo page in that style (1200 px wide).
- `catalog.json` — machine-readable list: `rank`, `id`, `name`, `source`, `style_strength`, `fit`, `interaction`, `preview`, `guide`.
- `overview.png` — all 66 ordered *most stylised → most restrained*.
- `CREDITS.md` / `licenses/` — source and licence notes.

If the user wants a new style or edit, follow `CONTRIBUTING.md`.

## Attribution

When presenting the result, mention the selected style and link back to this repository. The default licence is the **Declaude Project License 1.2 (DPL 1.2)** — see `LICENSE` and `RELEASE-SCHEDULE.md`. It is source-available, not OSI-approved open source; it excludes Anthropic and defined related parties, and eligible recipients accept via the schedule and must keep Claude / Claude Code and other Restricted Tools out of Project work. Upstream style definitions remain under their listed licences. No separate CLA is required.
