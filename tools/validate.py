#!/usr/bin/env python3
"""Check the Cover Style Atlas catalogue, guides, previews, links and overview.

Run from anywhere: python3 tools/validate.py
No third-party packages required.
"""
from __future__ import annotations
import json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
def check(ok, msg):
    if not ok: errors.append(msg)

def markdown_links_iter(text):
    """Yield image/link targets; ignores comments and bare code blocks."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text):
        target = m.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        target = target.split()[0]
        yield target

def check_links(md_path):
    text = md_path.read_text(encoding="utf-8")
    for target in markdown_links_iter(text):
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target = target.split("#", 1)[0]
        p = (md_path.parent / target).resolve()
        check(p.exists(), f"{md_path.relative_to(ROOT)}: broken relative link -> {target}")

def jpeg_size(p):
    b = p.read_bytes()
    i = 2
    while i < len(b):
        if b[i] != 0xFF:
            i += 1; continue
        while i < len(b) and b[i] == 0xFF: i += 1
        if i >= len(b): break
        marker = b[i]; i += 1
        if marker in (0xD8, 0xD9): continue
        if i + 2 > len(b): break
        length = int.from_bytes(b[i:i+2], "big")
        if marker in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
            h = int.from_bytes(b[i+3:i+5], "big"); w = int.from_bytes(b[i+5:i+7], "big")
            return w, h
        i += length
    return None

def main():
    c = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    styles = c["styles"]
    n = c.get("style_count")
    check(isinstance(n, int) and n >= 1 and len(styles) == n, "catalog style_count must equal len(styles)")
    if not isinstance(n, int) or n < 1: print("FAILED — catalog style_count invalid"); sys.exit(1)
    check([x["rank"] for x in styles] == list(range(1, n + 1)), "ranks must be 1..N in order")
    check(len({x["id"] for x in styles}) == n, "ids must be unique")
    check(len({x["name"] for x in styles}) == n, "names must be unique")
    check(len(list((ROOT / "previews").glob("*.jpg"))) == n, "previews/ must contain exactly N jpgs")
    check(len([p for p in (ROOT / "references").glob("[0-9][0-9]-*.md") if p.name != "00-index.md"]) == n, "references/ must contain exactly N numbered guides")
    check((ROOT / "README.md").exists(), "README.md missing")
    check((ROOT / "SKILL.md").exists(), "SKILL.md missing")
    check((ROOT / "overview.png").exists(), "overview.png missing")
    check(all(x["style_strength"] in (2,3,4,5) for x in styles), "style_strength must be 2, 3, 4 or 5")

    deleted = {"ux-vercel","ux-supabase","ux-framer","editable-atlas","editable-letter","editable-program"}
    check(not (set(x["id"] for x in styles) & deleted), "a previously deleted style leaked into the atlas")

    index_text = (ROOT / "references/00-index.md").read_text(encoding="utf-8")
    index_ids = set()
    for s in styles:
        r = s["rank"]; i = s["id"]
        exp_guide = f"references/{r:02d}-{i}.md"
        exp_preview = f"previews/{r:02d}-{i}.jpg"
        check(s["guide"] == exp_guide, f"guide path mismatch for {i}")
        check(s["preview"] == exp_preview, f"preview path mismatch for {i}")
        gp = ROOT / exp_guide; pp = ROOT / exp_preview
        check(gp.exists(), f"missing guide {exp_guide}")
        check(pp.exists(), f"missing preview {exp_preview}")
        if not gp.exists() or not pp.exists(): continue
        gtext = gp.read_text(encoding="utf-8")
        fm = gtext.split("---", 2)[1] if gtext.startswith("---") else ""
        m = re.search(r"^rank:\s*(\d+)", fm, re.M)
        check(m and int(m.group(1)) == r, f"{exp_guide}: frontmatter rank mismatch")
        m = re.search(r"^id:\s*[\"']?(.+?)[\"']?\s*$", fm, re.M)
        check(m and m.group(1) == i, f"{exp_guide}: frontmatter id mismatch")
        check(f"previews/{r:02d}-{i}.jpg" in gtext, f"{exp_guide}: guide does not point to its preview")
        check(f"]({Path(exp_guide).name})" in index_text, f"index missing link for {i}")
        check(f"[{r:02d}" in index_text, f"index missing rank {r:02d}")
        size = jpeg_size(pp)
        check(size and size[0] == 1200, f"{exp_preview}: expected width 1200, got {size}")
        check(size and (size[0], size[1]) == (s["preview_width"], s["preview_height"]), f"{exp_preview}: dimensions disagree with catalog")
        # All references are expected to contain the core guide sections.
        for heading in ("## 适合的场景", "## 视觉 DNA", "## 交互契约", "## 避免", "## AI 实作规则", "## 复制给 AI 的提示词", "## 来源与许可"):
            check(heading in gtext, f"{exp_guide}: missing section {heading}")
        check("../catalog.json" not in gtext and "../SKILL.md" not in gtext, f"{exp_guide}: unexpected relative root docs link")

    check(f"**{n} design styles." in (ROOT / "README.md").read_text(encoding="utf-8"), "README lead sentence missing")
    check("overview.png" in (ROOT / "README.md").read_text(encoding="utf-8"), "README does not show the overview")
    check("editorial judgement" in (ROOT / "README.md").read_text(encoding="utf-8").lower(), "README ranking disclaimer missing")
    for name in ("README.md", "SKILL.md", "CREDITS.md", "CONTRIBUTING.md", "GITHUB.md", "references/00-index.md", "references/01-brutalism.md"):
        p = ROOT / name
        check(p.exists(), f"missing {name}")
        if p.exists(): check_links(p)
    # Overview HTML must reference every preview and not a missing one.
    oh = (ROOT / "tools/overview.html").read_text(encoding="utf-8")
    srcs = re.findall(r'<img src="([^"]+)"', oh)
    check(len(srcs) == n, "overview.html should reference N previews")
    for src in srcs:
        check((ROOT / "tools" / src).resolve().exists(), f"overview.html image missing: {src}")
    # PNG header: width x height.
    b = (ROOT / "overview.png").read_bytes()
    check(b[:8] == b"\x89PNG\r\n\x1a\n", "overview.png is not a PNG")
    if len(b) >= 24:
        w, h = struct.unpack(">II", b[16:24])
        check(w == 2048 and h > 1000, f"overview.png unexpected size {w}x{h}")
        print(f"overview.png: {w} x {h}")

    if errors:
        print(f"FAILED ({len(errors)} issues)")
        for e in errors[:80]: print(" -", e)
        if len(errors) > 80: print(" ...", len(errors) - 80, "more")
        sys.exit(1)
    print(f"OK — {n} styles, {n} guides, {n} previews; all catalog entries, links and overview checks pass.")
    split = [sum(1 for x in styles if x["style_strength"] == v) for v in (5,4,3,2)]
    print("Strength split (5/4/3/2):", " / ".join(str(v) for v in split))

if __name__ == "__main__":
    main()
