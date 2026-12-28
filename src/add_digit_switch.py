#!/usr/bin/env python3
"""Latin protection + digit-system switching for the KFGQPC-alternative fonts.

- Verifies Basic Latin (U+0020..U+007E) is fully present, so mixed
  Latin/Arabic text is never harmed by these fonts.
- Ensures Western (0-9), Eastern Arabic-Indic (٠-٩) and Extended
  Arabic-Indic / Persian (۰-۹) digits all exist in cmap. Where the
  Persian set is absent it is aliased to the Eastern glyphs of the
  same font, preserving design coherence.
- Adds OpenType stylistic sets to switch digit systems regardless of
  the typed codepoints:
    ss20  -> Eastern Arabic-Indic ٠١٢٣٤٥٦٧٨٩
    ss21  -> Extended Arabic-Indic ۰۱۲۳۴۵۶۷۸۹
    ss22  -> Western 0123456789
  e.g. CSS: font-feature-settings: "ss20" 1;
"""
import glob
import os
import sys

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont

WEST = list(range(0x30, 0x3A))
EAST = list(range(0x660, 0x66A))
PERS = list(range(0x6F0, 0x6FA))


def process(path):
    font = TTFont(path)
    cmap = font.getBestCmap()

    missing_latin = [c for c in range(0x20, 0x7F) if c not in cmap]
    if missing_latin:
        raise SystemExit(f"{path}: missing Latin {missing_latin}")

    # Alias any missing Persian digits to the Eastern glyphs.
    for p, e in zip(PERS, EAST):
        if p not in cmap:
            for table in font["cmap"].tables:
                if table.isUnicode():
                    table.cmap[p] = cmap[e]
            cmap[p] = cmap[e]

    west = [cmap[c] for c in WEST]
    east = [cmap[c] for c in EAST]
    pers = [cmap[c] for c in PERS]

    def subs(sources, targets):
        lines = []
        for src_list in sources:
            for s, t in zip(src_list, targets):
                if s != t:
                    lines.append(f"    sub {s} by {t};")
        return "\n".join(lines)

    fea = f"""
feature ss20 {{
{subs([west, pers], east)}
}} ss20;
feature ss21 {{
{subs([west, east], pers)}
}} ss21;
feature ss22 {{
{subs([east, pers], west)}
}} ss22;
"""
    # Drop any previous ss20-ss22 so re-running is idempotent.
    if "GSUB" in font:
        gsub = font["GSUB"].table
        if gsub.FeatureList:
            keep = [r for r in gsub.FeatureList.FeatureRecord
                    if r.FeatureTag not in ("ss20", "ss21", "ss22")]
            gsub.FeatureList.FeatureRecord = keep
            gsub.FeatureList.FeatureCount = len(keep)
    addOpenTypeFeaturesFromString(font, fea)
    font.save(path)

    woff2 = path.replace("/ttf/", "/woff2/")[:-4] + ".woff2"
    if os.path.exists(woff2):
        font.flavor = "woff2"
        font.save(woff2)
    font.close()
    return path


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    files = sorted(glob.glob(os.path.join(root, "fonts", "**", "*.ttf"),
                             recursive=True))
    for f in files:
        process(f)
        print("ok", f)
    print(len(files), "fonts processed")
