# FONTLOG — مشكاة وسراج الروايات

## 0.1.0 — 2026-12-28

- إصدار أول: 40 خطًا (الروايات العشرون × مشكاة وسراج) بصيغتي TTF
  وwoff2 مع عينات صور وويب.
- الأصول الحرة: Amiri وNoto Naskh Arabic (OFL) من google/fonts ببصمات
  SHA-256 مثبتة في `src/fontcore.py`؛ لا رسم أو ملف من أي خط ملكي.
- تنقيط مغربي للفاء والقاف في ورش وقالون؛ بقية الفروق هوية بصرية.
- الحدود موثقة في README: بدائل عرض حرة، لا ادعاء ضبط مصحفي لأي رواية.

- 2026-12-28: Latin protection verified (Basic Latin complete); digit switching ss20 (Eastern), ss21 (Persian), ss22 (Western) added to every font; missing Persian digits aliased to Eastern glyphs where absent. See src/add_digit_switch.py.
