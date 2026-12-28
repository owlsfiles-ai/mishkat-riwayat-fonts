#!/usr/bin/env python3
"""Shared build core for the Mishkat / Siraj free Arabic font families.

Every font built with this module is an original OFL derivation:
letterforms come only from OFL sources (Amiri, Scheherazade New,
Noto Naskh Arabic) downloaded from google/fonts and verified by
SHA-256.  No glyph, file or drawing from the King Fahd Glorious
Qur'an Printing Complex (KFGQPC) or any other proprietary font is
used, copied or traced.  Family names are original alternatives and
do not impersonate any existing font.

Transforms implemented here, all geometric and reproducible:
  * Warp        -- non-linear re-proportioning (ascenders, descender
                   bowls, condensing, ascender lean).  GPOS/GDEF
                   anchors are warped with the same function and
                   composite glyphs are expanded first, so joining
                   and mark attachment are preserved.
  * dotted      -- contours replaced by dots sampled along the
                   outline (tracing / "manqut" style).
  * outline     -- hollow ("mufarragh") frame: shape minus its
                   erosion, computed with shapely polygon offsetting.
  * maghrebi    -- fa/qaf dot convention of the Maghreb (fa dot
                   below, qaf single dot above) by copying the
                   OFL source's own U+06A2/U+06A7 positional forms
                   onto U+0641/U+0642.
Old hinting is removed (invalid after outline changes).
"""
import copy
import hashlib
import math
import os
import urllib.request

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CACHE = os.path.join(ROOT, "src", ".cache")
OUT = os.path.join(ROOT, "fonts")
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

SOURCES = {
    "Amiri-Regular.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/amiri/Amiri-Regular.ttf",
        "ab391c4147d054c48976e98322ad0eefe1427aa0e0502a12a4c75d80a70cfcd7"),
    "Amiri-Bold.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/amiri/Amiri-Bold.ttf",
        "cfccb794268e7d573d857e6d6a67f89cf8a053e8ffd85dfa0c8ec1bb36fc4827"),
    "ScheherazadeNew-Regular.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/scheherazadenew/ScheherazadeNew-Regular.ttf",
        "794bac8dc9e83d1d620bc471ea694f5f31d0965ce8006490a79dfc51a2d283b3"),
    "ScheherazadeNew-Medium.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/scheherazadenew/ScheherazadeNew-Medium.ttf",
        "060b801307ec55d996d635578fffba0d95169f63e1d0f6061402185eaf4fa6af"),
    "ScheherazadeNew-Bold.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/scheherazadenew/ScheherazadeNew-Bold.ttf",
        "91363517a63dbc7448b5814226d33d845b26b32a461cd159ea0b3f23c7effd2d"),
    "NotoNaskhArabic-wght.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/notonaskharabic/NotoNaskhArabic%5Bwght%5D.ttf",
        "67b5a525a661b607971fbd3f96a81b89d3a768e74534fca84f18ac97e6fab72f"),
}

COPYRIGHTS = {
    "amiri": "Copyright 2010-2022 The Amiri Project Authors (https://github.com/aliftype/amiri).",
    "scheherazade": ('Copyright (c) 1994-2026, SIL Global (https://www.sil.org/), '
                     'with Reserved Font Names "Scheherazade" and "SIL".'),
    "noto": "Copyright 2022 The Noto Project Authors (https://github.com/notofonts/arabic).",
}

# Arabic + Qur'anic marks + presentation forms + basic Latin coverage
# kept when subsetting (dotted/outline/riwayat builds).
UNICODES = (list(range(0x20, 0x250)) + list(range(0x600, 0x700))
            + list(range(0x750, 0x780)) + list(range(0x8A0, 0x900))
            + list(range(0x2000, 0x2070))
            + [0xFB50, 0xFDF2, 0xFDFA, 0xFDFD]
            + list(range(0xFE70, 0x10000)))


def source(name):
    path = os.path.join(CACHE, name)
    url, want = SOURCES[name]
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
    got = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if got != want:
        raise SystemExit(f"SHA-256 mismatch for {name}: {got} != {want}")
    return path


def load(name, wght=None):
    """Load an OFL source; instantiate the Noto variable font if asked."""
    font = TTFont(source(name))
    if wght is not None:
        from fontTools.varLib.instancer import instantiateVariableFont
        instantiateVariableFont(font, {"wght": wght}, inplace=True)
    return font


def subset_font(font, features="*"):
    opts = subset.Options(layout_features=features, name_IDs="*",
                          notdef_outline=True, recommended_glyphs=True)
    ss = subset.Subsetter(options=opts)
    ss.populate(unicodes=UNICODES)
    ss.subset(font)
    return font


class Warp:
    """Piecewise vertical warp + condensing + ascender lean (UPM-relative)."""

    def __init__(self, asc=1.0, desc=1.0, cond=1.0, lean=0.0,
                 pivot_ratio=0.28, body=1.0):
        self.asc, self.desc, self.cond, self.lean = asc, desc, cond, lean
        self.pivot_ratio, self.body = pivot_ratio, body
        self.pivot = 280  # set from UPM in bind()

    def bind(self, upm):
        self.pivot = self.pivot_ratio * upm
        return self

    def y(self, y):
        if y < 0:
            return y * self.desc
        if y <= self.pivot:
            return y * self.body
        return self.pivot * self.body + (y - self.pivot) * self.asc

    def x(self, x, y):
        return x * self.cond + max(0.0, y - self.pivot) * self.lean

    def pt(self, x, y):
        return (round(self.x(x, y)), round(self.y(y)))


def _walk_anchors(font, warp):
    seen = set()

    def walk(o):
        if id(o) in seen:
            return
        seen.add(id(o))
        tn = type(o).__name__
        if tn == "Anchor" and o.XCoordinate is not None:
            o.XCoordinate, o.YCoordinate = warp.pt(o.XCoordinate, o.YCoordinate)
        elif tn == "ValueRecord":
            for attr, factor in (("XPlacement", warp.cond), ("XAdvance", warp.cond),
                                 ("YPlacement", warp.asc), ("YAdvance", warp.asc)):
                v = getattr(o, attr, 0)
                if v:
                    setattr(o, attr, round(v * factor))
        elif tn == "CaretValue" and getattr(o, "Coordinate", None) is not None:
            o.Coordinate = round(o.Coordinate * warp.cond)
        if hasattr(o, "__dict__"):
            for v in list(vars(o).values()):
                walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o:
                walk(v)

    for tag in ("GPOS", "GDEF"):
        if tag in font:
            walk(font[tag].table)


def expand_and_warp(font, warp):
    warp.bind(font["head"].unitsPerEm)
    glyf, hmtx = font["glyf"], font["hmtx"]
    data = {}
    for name in font.getGlyphOrder():
        gl = glyf[name]
        if gl.numberOfContours != 0:
            coords, end, flags = gl.getCoordinates(glyf)  # expands composites
            data[name] = (list(coords), list(end), list(flags))
    for name, (coords, end, flags) in data.items():
        gl = Glyph()
        gl.coordinates = GlyphCoordinates([warp.pt(x, y) for x, y in coords])
        gl.endPtsOfContours = end
        gl.flags = bytearray(flags)
        gl.numberOfContours = len(end)
        gl.program = Program()
        gl.program.fromBytecode(b"")
        glyf[name] = gl
        gl.recalcBounds(glyf)
    for name in font.getGlyphOrder():
        aw, lsb = hmtx[name]
        hmtx[name] = (round(aw * warp.cond), round(lsb * warp.cond))
    _walk_anchors(font, warp)
    for tag in ("fpgm", "prep", "cvt ", "DSIG"):
        if tag in font:
            del font[tag]
    font["maxp"].maxZones = 1
    return font


# --- contour geometry -------------------------------------------------------

def glyph_contours(font, name):
    """[(x, y, on_curve), ...] per contour, composites expanded."""
    glyf = font["glyf"]
    gl = glyf[name]
    if gl.numberOfContours == 0:
        return []
    coords, end, flags = gl.getCoordinates(glyf)
    out, start = [], 0
    for e in end:
        out.append([(coords[i][0], coords[i][1], flags[i] & 1)
                    for i in range(start, e + 1)])
        start = e + 1
    return out


def flatten(pts):
    """Flatten one quadratic contour to a polygon [(x, y), ...]."""
    if pts[0][2]:
        start = (pts[0][0], pts[0][1])
        seq = pts[1:] + [pts[0]]
    elif pts[-1][2]:
        start = (pts[-1][0], pts[-1][1])
        seq = pts[:-1] + [pts[-1]]
    else:
        start = ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
        seq = pts + [(start[0], start[1], 1)]
    poly, cur, i = [start], start, 0
    while i < len(seq):
        x, y, on = seq[i]
        if on:
            poly.append((x, y))
            cur = (x, y)
            i += 1
        else:
            if i + 1 < len(seq):
                nx, ny, non = seq[i + 1]
                if non:
                    end, i = (nx, ny), i + 2
                else:
                    end, i = ((x + nx) / 2, (y + ny) / 2), i + 1
            else:
                end, i = start, i + 1
            steps = max(2, min(16, int(math.hypot(x - cur[0], y - cur[1]) / 18)))
            for s in range(1, steps + 1):
                t = s / steps
                poly.append(((1 - t) ** 2 * cur[0] + 2 * (1 - t) * t * x + t * t * end[0],
                             (1 - t) ** 2 * cur[1] + 2 * (1 - t) * t * y + t * t * end[1]))
            cur = end
    if len(poly) > 1 and poly[0] == poly[-1]:
        poly.pop()
    return poly


def _set_glyph(font, name, rings):
    """Replace glyph outlines with polygon rings (all on-curve points)."""
    glyf = font["glyf"]
    coords, end = [], []
    for ring in rings:
        if len(ring) < 3:
            continue
        coords.extend((round(x), round(y)) for x, y in ring)
        end.append(len(coords) - 1)
    gl = Glyph()
    if coords:
        gl.coordinates = GlyphCoordinates(coords)
        gl.endPtsOfContours = end
        gl.flags = bytearray([1] * len(coords))
        gl.numberOfContours = len(end)
    else:
        gl.numberOfContours = 0
    gl.program = Program()
    gl.program.fromBytecode(b"")
    glyf[name] = gl
    gl.recalcBounds(glyf)
    aw, _ = font["hmtx"][name]
    font["hmtx"][name] = (aw, coords and min(c[0] for c in coords) or 0)


def dotted(font, spacing=66, radius=14):
    """Replace every contour with dots sampled along its outline."""
    scale = font["head"].unitsPerEm / 1000.0
    spacing, radius = spacing * scale, radius * scale
    stats = {"glyphs": 0, "dots": 0}
    for name in font.getGlyphOrder():
        contours = glyph_contours(font, name)
        if not contours:
            continue
        rings = []
        for contour in contours:
            poly = flatten(contour)
            if len(poly) < 2:
                continue
            # arc-length resampling, closed loop
            pts = poly + [poly[0]]
            total = sum(math.hypot(pts[i + 1][0] - pts[i][0],
                                   pts[i + 1][1] - pts[i][1])
                        for i in range(len(pts) - 1))
            count = max(3, round(total / spacing))
            step, acc, target, idx = total / count, 0.0, 0.0, 0
            centres = []
            seg_start = pts[0]
            while len(centres) < count and idx < len(pts) - 1:
                seg_end = pts[idx + 1]
                seg_len = math.hypot(seg_end[0] - seg_start[0],
                                     seg_end[1] - seg_start[1])
                if acc + seg_len >= target:
                    t = 0 if seg_len == 0 else (target - acc) / seg_len
                    centres.append((seg_start[0] + t * (seg_end[0] - seg_start[0]),
                                    seg_start[1] + t * (seg_end[1] - seg_start[1])))
                    target += step
                else:
                    acc += seg_len
                    seg_start = seg_end
                    idx += 1
            for cx, cy in centres:
                rings.append([(cx + radius * math.cos(k * math.pi / 4),
                               cy + radius * math.sin(k * math.pi / 4))
                              for k in range(8)])
            stats["dots"] += len(centres)
        if rings:
            _set_glyph(font, name, rings)
            stats["glyphs"] += 1
    return stats


def _signed_area(ring):
    return sum(ring[i][0] * ring[(i + 1) % len(ring)][1]
               - ring[(i + 1) % len(ring)][0] * ring[i][1]
               for i in range(len(ring))) / 2


def outline(font, depth=30):
    """Hollow frame: filled shape minus its erosion (shapely offset)."""
    try:
        from shapely.geometry import Polygon
    except ImportError:
        raise SystemExit("outline build needs shapely: pip install shapely")
    scale = font["head"].unitsPerEm / 1000.0
    depth = depth * scale
    stats = {"glyphs": 0, "thin_kept_solid": 0}
    for name in font.getGlyphOrder():
        contours = glyph_contours(font, name)
        if not contours:
            continue
        shape, holes = None, []
        for contour in contours:
            poly = flatten(contour)
            if len(poly) < 3:
                continue
            p = Polygon(poly)
            if not p.is_valid:
                p = p.buffer(0)
            if p.is_empty:
                continue
            # TrueType: outer contours clockwise (negative area, y-up)
            if _signed_area(poly) < 0:
                shape = p if shape is None else shape.union(p)
            else:
                holes.append(p)
        if shape is None or shape.is_empty:
            continue
        for h in holes:
            shape = shape.difference(h)
        eroded = shape.buffer(-depth, join_style=2, mitre_limit=2.0)
        if eroded.is_empty or eroded.area < shape.area * 0.04:
            stats["thin_kept_solid"] += 1  # diacritics/thin strokes stay solid
            continue
        hollow = shape.difference(eroded).simplify(1.2 * scale,
                                                   preserve_topology=True)
        geoms = list(hollow.geoms) if hasattr(hollow, "geoms") else [hollow]
        rings = []
        for g in geoms:
            if g.is_empty or g.geom_type != "Polygon":
                continue
            ext = list(g.exterior.coords)[:-1]
            if _signed_area(ext) > 0:
                ext.reverse()  # outer: clockwise
            rings.append(ext)
            for interior in g.interiors:
                ring = list(interior.coords)[:-1]
                if _signed_area(ring) < 0:
                    ring.reverse()  # hole: counter-clockwise
                rings.append(ring)
        if rings:
            _set_glyph(font, name, rings)
            stats["glyphs"] += 1
    return stats


def maghrebi_fa_qaf(font):
    """Maghrebi dot convention: fa dot below, qaf single dot above.

    Copies the source font's own U+06A2/U+06A7 glyphs (isolated and
    init/medi/fina forms, found through GSUB) onto U+0641/U+0642, so
    ordinary fa/qaf text renders with Maghrebi dots.  Display
    convention only -- not a claim of mushaf ضبط.
    """
    cmap = font.getBestCmap()
    pairs = [(0x0641, 0x06A2), (0x0642, 0x06A7)]
    copies = []
    for target_cp, src_cp in pairs:
        if target_cp in cmap and src_cp in cmap:
            copies.append((cmap[src_cp], cmap[target_cp]))
    # positional forms via init/medi/fina/isol features
    gsub = font["GSUB"].table
    lookup_ids = {}
    for rec in gsub.FeatureList.FeatureRecord:
        if rec.FeatureTag in ("init", "medi", "fina", "isol"):
            lookup_ids.setdefault(rec.FeatureTag, []).extend(
                rec.Feature.LookupListIndex)
    # positional forms (init/medi/fina/isol): single-subst or
    # multiple-subst with one glyph (Amiri style)
    for tag, ids in lookup_ids.items():
        for lid in ids:
            for st in gsub.LookupList.Lookup[lid].SubTable:
                mapping = getattr(st, "mapping", None)
                if not isinstance(mapping, dict):
                    continue
                for target_cp, src_cp in pairs:
                    t, s = cmap.get(target_cp), cmap.get(src_cp)
                    if t in mapping and s in mapping:
                        tv, sv = mapping[t], mapping[s]
                        if isinstance(tv, list) and len(tv) == 1:
                            tv = tv[0]
                        if isinstance(sv, list) and len(sv) == 1:
                            sv = sv[0]
                        if isinstance(tv, str) and isinstance(sv, str):
                            copies.append((sv, tv))
    notes = []
    # decomposition style (Noto): fa = dotless body + dot mark in ccmp;
    # point the ordinary letter at the Maghrebi decomposition instead
    for lookup in gsub.LookupList.Lookup:
        for st in lookup.SubTable:
            mapping = getattr(st, "mapping", None)
            if not isinstance(mapping, dict):
                continue
            for target_cp, src_cp in pairs:
                t, s = cmap.get(target_cp), cmap.get(src_cp)
                if t in mapping and s in mapping:
                    tv, sv = mapping[t], mapping[s]
                    if (isinstance(tv, list) and isinstance(sv, list)
                            and len(tv) > 1 and len(sv) > 1):
                        mapping[t] = list(sv)
                        notes.append(t + " (ccmp decomposition)")
    done = set()
    for src_name, target_name in copies:
        if target_name in done or src_name == target_name:
            continue
        done.add(target_name)
        font["glyf"][target_name] = copy.deepcopy(font["glyf"][src_name])
        font["hmtx"][target_name] = font["hmtx"][src_name]
    return sorted(done) + notes


# --- finishing --------------------------------------------------------------

OFL_TEXT = ("This Font Software is licensed under the SIL Open Font License, "
            "Version 1.1. This Font Software is distributed on an \"AS IS\" "
            "BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either "
            "express or implied. See the SIL Open Font License for the "
            "specific language, permissions and limitations governing your "
            "use of this Font Software.")


def finish(font, warp, *, family, family_ar, style, ps, weight, copyright,
           desc, repo_url, ascent=None, descent=None):
    glyf = font["glyf"]
    bounds = [glyf[n] for n in font.getGlyphOrder() if glyf[n].numberOfContours]
    ymax = max(g.yMax for g in bounds)
    ymin = min(g.yMin for g in bounds)
    if ascent is None:
        ascent = round(warp.y(font["OS/2"].sTypoAscender))
    if descent is None:
        descent = round(warp.y(font["OS/2"].sTypoDescender))
    hhea = font["hhea"]
    hhea.ascent, hhea.descent, hhea.lineGap = ascent, descent, 120
    os2 = font["OS/2"]
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = ascent, descent, 120
    os2.usWinAscent = max(ascent, ymax)
    os2.usWinDescent = max(-descent, -ymin)
    if os2.version < 4:
        os2.version = 4
    os2.fsSelection |= 1 << 7  # USE_TYPO_METRICS
    os2.usWeightClass = weight
    if weight >= 700:
        os2.fsSelection |= 1 << 5
        os2.fsSelection &= ~(1 << 6)
        font["head"].macStyle |= 1
    else:
        os2.fsSelection &= ~(1 << 5)
        if style == "Regular":
            os2.fsSelection |= 1 << 6
        font["head"].macStyle &= ~1
    if os2.sCapHeight:
        os2.sCapHeight = round(warp.y(os2.sCapHeight))
    if getattr(os2, "sxHeight", 0):
        os2.sxHeight = round(warp.y(os2.sxHeight))
    font["head"].fontRevision = 0.1
    full = f"{family} {style}" if style != "Regular" else family
    names = {
        0: copyright, 1: family, 2: style,
        3: f"0.1.0;OWLS;{ps}", 4: full, 5: "Version 0.1.0", 6: ps,
        7: f"{family} is a trademark of its authors.",
        8: "Hamza (owlsfiles-ai)", 9: "Hamza (owlsfiles-ai)",
        10: desc, 11: repo_url, 12: repo_url, 13: OFL_TEXT,
        14: "https://openfontlicense.org",
        16: family, 17: style, 19: "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ",
    }
    font["name"].names = [n for n in font["name"].names if n.nameID not in names]
    for nid, val in names.items():
        font["name"].setName(val, nid, 3, 1, 0x409)
        if all(ord(c) < 128 for c in val):
            font["name"].setName(val, nid, 1, 0, 0)
    font["name"].setName(family_ar, 1, 3, 1, 0x401)
    font["name"].setName(family_ar, 16, 3, 1, 0x401)
    font["name"].setName(f"{family_ar} — {style}", 4, 3, 1, 0x401)
    ttf = os.path.join(OUT, ps + ".ttf")
    font.save(ttf)
    font.flavor = "woff2"
    font.save(os.path.join(OUT, ps + ".woff2"))
    print(f"{ps}: ttf={os.path.getsize(ttf)} glyphs={font['maxp'].numGlyphs} "
          f"cmap={len(font.getBestCmap())} ymax={ymax} ymin={ymin}")
    return ttf
