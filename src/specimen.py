#!/usr/bin/env python3
"""Render specimen images + index.html (needs Pillow with libraqm)."""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_font import RIWAYAT

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FONTS = os.path.join(ROOT, "fonts")
SPEC = os.path.join(ROOT, "specimen")
os.makedirs(SPEC, exist_ok=True)
PAPER, INK, GOLD, BG, FG = (250, 247, 238), (22, 42, 40), (160, 120, 30), (10, 42, 40), (245, 239, 220)
SAMPLE = "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"


def font(ps, size):
    return ImageFont.truetype(os.path.join(FONTS, ps + ".ttf"), size)


def sheet(line, filename, sample_size):
    img = Image.new("RGB", (1800, 170 + len(RIWAYAT) * 215), PAPER)
    d = ImageDraw.Draw(img)
    title = ("مشكاة الروايات — بدائل عرض حرة" if line == "Mishkat"
             else "سراج الروايات — بدائل عرض حرة")
    d.text((900, 85), title, font=font("MishkatRiwayaHafs-Regular", 66),
           fill=INK, anchor="mm", direction="rtl", language="ar")
    y = 205
    for slug, ar, qari, *_ in RIWAYAT:
        ps = f"{line}Riwaya{slug}-Regular"
        d.text((1740, y + 62), f"{ar} عن {qari}",
               font=font("MishkatRiwayaHafs-Regular", 38), fill=GOLD,
               anchor="rm", direction="rtl", language="ar")
        d.text((820, y + 62), SAMPLE, font=font(ps, sample_size), fill=INK,
               anchor="mm", direction="rtl", language="ar")
        y += 215
    img.save(os.path.join(SPEC, filename))


sheet("Mishkat", "specimen.png", 84)
sheet("Siraj", "siraj.png", 78)

# --- comparison: two lines + Maghrebi fa/qaf ---
img = Image.new("RGB", (1800, 1350), BG)
d = ImageDraw.Draw(img)
rows = [
    ("MishkatRiwayaHafs-Regular", "مشكاة حفص", SAMPLE, 120),
    ("SirajRiwayaHafs-Regular", "سراج حفص", SAMPLE, 112),
    ("MishkatRiwayaWarsh-Regular", "مشكاة ورش — فاء بنقطة تحتها وقاف بنقطة فوقها",
     "فَوْقَ قَفَصٍ فِقْهٌ وَقَفَ", 110),
    ("SirajRiwayaQalun-Regular", "سراج قالون — التنقيط المغربي",
     "فَوْقَ قَفَصٍ فِقْهٌ وَقَفَ", 104),
    ("MishkatRiwayaAlBazzi-Regular", "مشكاة البزي", SAMPLE, 120),
]
y = 150
for ps, label, text, size in rows:
    d.text((900, y), text, font=font(ps, size), fill=FG, anchor="mm",
           direction="rtl", language="ar")
    d.text((900, y + 115), label, font=font("MishkatRiwayaHafs-Regular", 40),
           fill=GOLD, anchor="mm", direction="rtl", language="ar")
    y += 260
img.save(os.path.join(SPEC, "comparison.png"))

# --- web specimen ---
faces, sections = [], []
for slug, ar, qari, *_ in RIWAYAT:
    for line, line_ar in (("Mishkat", "مشكاة"), ("Siraj", "سراج")):
        ps = f"{line}Riwaya{slug}-Regular"
        faces.append(f'@font-face{{font-family:"{ps}";'
                     f'src:url("../fonts/{ps}.woff2") format("woff2");}}')
        sections.append(
            f'<section><h2>{line_ar} رواية {ar} عن {qari}</h2>'
            f'<p class="s" style="font-family:\'{ps}\'" '
            f'contenteditable="true">{SAMPLE}</p></section>')
html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>مشكاة وسراج الروايات — عينة بدائل العرض الحرة</title>
<style>{chr(10).join(faces)}
body{{background:#faf7ee;color:#162a28;font-family:sans-serif;margin:2rem}}
.s{{font-size:3rem;line-height:2.1}}
h2{{color:#a0781e;font-size:1.1rem}}
.note{{background:#fff3cd;border:1px solid #a0781e;padding:1rem}}
</style></head><body>
<h1>مشكاة وسراج الروايات — بدائل عرض حرة (OFL)</h1>
<p class="note">ليست خطوط مجمع الملك فهد ولا منسوخة منه ولا معتمدة منه،
ولا ادعاء ضبط مصحفي لأي رواية فيها؛ النص المشكول مسؤولية كاتبه.
انقر أي سطر لتحريره وتجربة الخط.</p>
{chr(10).join(sections)}
</body></html>"""
open(os.path.join(SPEC, "index.html"), "w", encoding="utf-8").write(html)
print("ok")
