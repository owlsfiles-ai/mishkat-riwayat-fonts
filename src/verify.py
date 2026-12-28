#!/usr/bin/env python3
"""Verify coverage, names, joining, and the Maghrebi fa/qaf convention."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_font import RIWAYAT
from fontTools.ttLib import TTFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REQUIRED = (list(range(0x0621, 0x064B)) + list(range(0x064B, 0x0660))
            + [0x0670, 0x0671, 0x0640] + list(range(0x06D6, 0x06EE))
            + list(range(0x0660, 0x066A)) + list(range(0x06F0, 0x06FA))
            + [0xFDFA, 0xFDF2, 0xFDFD])
BANNED = ("kfgqpc", "king fahd", "uthmanic", "scheherazade", "amiri", "noto")


def glyph_points(font, cp):
    cmap = font.getBestCmap()
    gl = font["glyf"][cmap[cp]]
    if gl.numberOfContours == 0:
        return ()
    coords, _, _ = gl.getCoordinates(font["glyf"])
    return tuple(sorted((round(x), round(y)) for x, y in coords))


ok = True
for slug, ar, qari, mish, siraj, maghrebi in RIWAYAT:
    for line in ("Mishkat", "Siraj"):
        ps = f"{line}Riwaya{slug}-Regular"
        for ext in ("ttf", "woff2"):
            path = os.path.join(ROOT, "fonts", f"{ps}.{ext}")
            f = TTFont(path)
            cmap = f.getBestCmap()
            missing = [c for c in REQUIRED if c not in cmap]
            feats = [r.FeatureTag for r in f["GSUB"].table.FeatureList.FeatureRecord]
            family = f["name"].getDebugName(1) or ""
            banned = [b for b in BANNED if b in (family + ps).lower()]
            # Maghrebi fonts: fa outline must equal U+06A2 outline;
            # other fonts: fa must differ from U+06A2.
            fa_is_maghrebi = glyph_points(f, 0x0641) == glyph_points(f, 0x06A2)
            qaf_is_maghrebi = glyph_points(f, 0x0642) == glyph_points(f, 0x06A7)
            mag_ok = (fa_is_maghrebi and qaf_is_maghrebi) if maghrebi \
                else (not fa_is_maghrebi and not qaf_is_maghrebi)
            print(f"{ps}.{ext}: glyphs={f['maxp'].numGlyphs} cmap={len(cmap)} "
                  f"missing={[hex(c) for c in missing]} "
                  f"init/medi/fina={'init' in feats}/{'medi' in feats}/{'fina' in feats} "
                  f"maghrebi_fa_qaf={fa_is_maghrebi}/{qaf_is_maghrebi} "
                  f"(expected {maghrebi}) banned={banned} "
                  f"size={os.path.getsize(path)}")
            if missing or "init" not in feats or banned or not mag_ok:
                ok = False
print("OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
