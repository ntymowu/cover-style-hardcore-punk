# Contributing

Thanks for helping this small library stay useful. It is intentionally **a curated set, not an infinite auto-generated list**: 66 strong, inspectable directions beats 6,000 shallow labels.

## Add a style (the simple path)

1. **Pick a rank.** Ranks go from *most visually stylised* (01) to *most restrained*. If your style is not more distinctive than another, put it at the bottom. Do not renumber existing guides unless needed — append it as 67 and adjust the instruction text if you think different.
2. **Add a preview** to `previews/` as `NN-id.jpg` (e.g. `67-my-style.jpg`), 1200 px wide, same aspect as the whole page (do not crop to make a beauty shot).
3. **Add the guide** to `references/` as `NN-id.md`. Start from [`docs/style-guide-template.md`](docs/style-guide-template.md). It must say: what it is good for, visual DNA, layout / type / palette, interaction contract, what not to do, and a copy-paste prompt.
4. **Add a row** to `references/00-index.md` and one object to `catalog.json` (rank, id, name, source, source_license, style_strength, preview, guide, fit, interaction, tags, preview width/height, project_url, reference_url).
5. **Add attribution** to `CREDITS.md` and a licence copy to `licenses/` if it is a new source. Do not upload a whole copyrighted page or someone's private screenshots.
6. **Run the checker**:

   ```bash
   python3 tools/validate.py
   ```

   It must report `OK` before opening a PR. If you changed the total, update the counts in `README.md`, `SKILL.md`, `catalog.json`, and the overview.

## Regenerate the ranked overview

The HTML source used to produce `overview.png` is [`tools/overview.html`](tools/overview.html). It is generated from `catalog.json` and uses `previews/*.jpg`. Re-render it at **2048 px wide**, full page, with all images loaded. The HTML is intentionally simple; do not add a build system that asks visitors to run Node.

## Review checklist

- [ ] `python3 tools/validate.py` passes.
- [ ] Opening the guide from the index works; the preview renders at 1200 px and matches the stated aspect ratio.
- [ ] The style does not just change colour — layout / type / component / interaction changed.
- [ ] No logos, no copied brand copy, no “工程清单 / 叙事作坊” text as user copy.
- [ ] Attribution is complete and the new source's licence is included.
- [ ] Rank note wherever the ranking appears: **editorial visual-identity judgement, not a quality score**.

## Ranking philosophy

Rank measures *how much of the page's visual identity comes from the style*: a 0/1 brutalist or Y2K page reads before you read its copy; a quiet system UI is useful because it does not. This is not “best”. Explain your placement in the PR instead of arguing only about taste.

## Reporting problems

Open an issue with: the guide file, what looks wrong (missing preview, broken link, inaccurate token, etc.) and a screenshot if possible. Do not include personal data. For content changes see “Add a style”.
