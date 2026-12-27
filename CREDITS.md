# Credits, sources & licences

Cover Style Atlas is an independent, unofficial curation. **We do not claim the upstream styles as our own**, and nothing here is endorsed by the upstream authors.

The **page builds**, **66 guides**, **ranking**, **README**, and **re-rendered previews** are original work. The style names, design rules and token systems were derived from the open projects below. Licences are kept in [`licenses/`](licenses/).

## Upstream sources

| Source | Used here | Project | Licence | Licence file |
|---|---:|---|---|---|
| **ui-ux-pro-max** | 12 styles | <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill> | MIT | [`ui-ux-pro-max-MIT.txt`](licenses/ui-ux-pro-max-MIT.txt) |
| **huashu-design** | 10 styles | <https://github.com/alchaincyf/huashu-design> | MIT | [`huashu-design-MIT.txt`](licenses/huashu-design-MIT.txt) |
| **hallmark** | 10 themes | <https://github.com/Nutlope/hallmark> | MIT | [`hallmark-MIT.txt`](licenses/hallmark-MIT.txt) |
| **theme-factory** (Anthropic skills) | 10 themes | <https://github.com/anthropics/skills/tree/main/skills/theme-factory> | Apache-2.0 | [`theme-factory-Apache-2.0.txt`](licenses/theme-factory-Apache-2.0.txt) |
| **apple-design-skill** | 10 page patterns | <https://github.com/dickwu/apple-design-skill> | MIT | [`apple-design-skill-MIT.txt`](licenses/apple-design-skill-MIT.txt) |
| **ux-ui-agent-skills** | 7 design-system token sets | <https://github.com/plugin87/ux-ui-agent-skills> | MIT | [`ux-ui-agent-skills-MIT.txt`](licenses/ux-ui-agent-skills-MIT.txt) |
| **Editable-Design** | 7 fixed-canvas posters | <https://github.com/yejy53/Editable-Design/tree/main/skills/editable-design> | Apache-2.0 | [`Editable-Design-Apache-2.0.txt`](licenses/Editable-Design-Apache-2.0.txt) |

We started from a 72-card review set and retained 66 after the owner deleted six (Vercel, Supabase, Framer, Work Atlas, Text-led Letter, Programme). Those six are not in this repository.

## What is our work

- All 66 preview JPGs in [`previews/`](previews/) are **re-rendered 1200 px full-page builds** made for this project. They use the same demo page (“工程清单首页 × 叙事作坊”) so styles can be compared. They are not the upstream authors' official screenshots.
- The 66 one-page guides in [`references/`](references/) were written for this repo, using the style rules and measured tokens attributed to the projects above.
- The ranking in [`catalog.json`](catalog.json) and [`overview.png`](overview.png) is an editorial judgement of visual identity, not an official score or a quality rating.
- The sample content (“工程清单 / 叙事作坊”) is our own. It is illustrative only; do not reuse it as the visitor's product copy.

## Design names & brands

Some style names refer to public design languages or companies (e.g. Airbnb, GitHub, Linear, Stripe, Notion, Monzo, Wikipedia, Apple). They are used here descriptively to name a visual language. This project is **not affiliated, sponsored, or endorsed** by those companies, and includes no logos, brand illustrations, or confidential assets.

## unslop audit

The build directions were self-reviewed with the method from [heydamir/unslop](https://github.com/heydamir/unslop) (CC BY 4.0; licence copy: [`unslop-CC-BY-4.0.txt`](licenses/unslop-CC-BY-4.0.txt)) to catch generic AI “slop” choices. The audit note lives in the parent project; its conclusion: 27 of 30 new samples passed as-is, 3 needed light-slop cleanup (Stripe hue gradient/purple shadow, GitHub green glow, Framer radial wash/blue glow). We kept Apple Health's five-ring data encoding, Editable's contour map lines and Campaign's hard-shadow print offset for documented reasons.

## A note on the licences

MIT and Apache-2.0 permit reuse with attribution. Their original licence texts are included verbatim in `licenses/`.

Our original content — guides, README composition, curation, page builds and re-rendered previews — is licensed under the **[Declaude Project License 1.2 (DPL 1.2)](LICENSE)**; the [Release Schedule](RELEASE-SCHEDULE.md) identifies the release, included material, acceptance process and private notice contact.

DPL 1.2 is **source-available, not OSI-approved open source**. It excludes Anthropic, PBC, its Group, certain related owners and parties acting for them, and it prohibits using Claude, Claude Code or other Restricted Tools for Project work. Eligible recipients must accept the terms through the Release Schedule. **No separate CLA is required.** The licence text is copied unchanged from [a764506248/declaude-license](https://github.com/a764506248/declaude-license/tree/main).

The upstream style definitions and sample material remain under the licences listed above. If you reuse them, keep their attribution and follow their terms in addition to our licence.

— Curated 2026-12-26. DPL adopted 2026-12-27.
