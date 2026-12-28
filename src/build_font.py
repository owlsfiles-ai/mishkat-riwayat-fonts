#!/usr/bin/env python3
"""Build Mishkat + Siraj Riwayat free display alternatives (40 fonts).

All twenty riwayat of the ten qira'at, each in two visibly different
design lines:

  Mishkat Riwaya <name> -- Amiri (OFL) re-proportioned per riwaya.
  Siraj   Riwaya <name> -- Noto Naskh Arabic (OFL) instanced at a
                           per-riwaya weight and re-proportioned.

IMPORTANT LIMIT: these are free *display* alternatives named for the
riwaya a user is presenting.  They are NOT King Fahd Complex fonts,
are not copied from, affiliated with or approved by it, and make NO
claim of mushaf ضبط: no riwaya-specific rasm, dabt signs or waqf
marks have been verified per riwaya, and the vocalised text a user
types remains the user's responsibility.  The only riwaya-linked
typographic convention implemented is the Maghrebi fa/qaf dot
convention (fa dot below, qaf single dot above) in the Warsh and
Qalun fonts, as a display convention of the Maghreb.  Do not use
these fonts to print a mushaf or teach ضبط without review by a
qira'at specialist and approval of the competent authority.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontcore import (COPYRIGHTS, Warp, expand_and_warp, finish, load,
                      maghrebi_fa_qaf, subset_font)

FEATURES = ["init", "medi", "fina", "isol", "ccmp", "locl", "mark",
            "mkmk", "kern", "dist", "abvm", "blwm", "rlig", "liga", "calt"]
REPO = "https://github.com/owlsfiles-ai/mishkat-riwayat-fonts"
DISCLAIMER = ("Free OFL display alternative built by an AI agent "
              "(owlsfiles-ai) with human review. Not a King Fahd Complex "
              "font, not copied from it, not affiliated with or approved "
              "by it, and NO claim of mushaf dabt/ضبط for this riwaya is "
              "made; the typed vocalisation is the user's responsibility. "
              "Do not use for printing a mushaf without specialist review. ")

# slug, riwaya_ar, qari_ar, mishkat(bold?, asc, desc, cond, lean),
# siraj(noto wght, asc, desc, cond, lean), maghrebi dots?
RIWAYAT = [
    ("Qalun", "قالون", "نافع", (False, 1.05, 1.07, 1.00, 0.008),
     (450, 1.03, 1.05, 1.00, 0.004), True),
    ("Warsh", "ورش", "نافع", (True, 1.08, 1.10, 0.98, 0.012),
     (550, 1.05, 1.07, 0.99, 0.006), True),
    ("AlBazzi", "البزي", "ابن كثير المكي", (False, 1.10, 1.06, 0.99, 0.014),
     (500, 1.07, 1.04, 0.99, 0.008), False),
    ("Qunbul", "قنبل", "ابن كثير المكي", (False, 1.03, 1.09, 1.01, 0.006),
     (400, 1.02, 1.06, 1.01, 0.003), False),
    ("AlDuriAbuAmr", "الدوري", "أبو عمرو البصري", (False, 1.06, 1.12, 0.98, 0.010),
     (500, 1.04, 1.09, 0.98, 0.005), False),
    ("AlSusi", "السوسي", "أبو عمرو البصري", (True, 1.04, 1.08, 1.00, 0.008),
     (600, 1.03, 1.06, 1.00, 0.004), False),
    ("Hisham", "هشام", "ابن عامر الشامي", (False, 1.09, 1.05, 0.97, 0.016),
     (450, 1.06, 1.03, 0.98, 0.009), False),
    ("IbnDhakwan", "ابن ذكوان", "ابن عامر الشامي", (False, 1.02, 1.10, 1.00, 0.005),
     (400, 1.01, 1.08, 1.00, 0.002), False),
    ("Shuba", "شعبة", "عاصم الكوفي", (True, 1.07, 1.09, 0.99, 0.011),
     (600, 1.05, 1.07, 0.99, 0.006), False),
    ("Hafs", "حفص", "عاصم الكوفي", (False, 1.06, 1.08, 0.99, 0.010),
     (500, 1.04, 1.06, 0.99, 0.005), False),
    ("Khalaf", "خلف", "حمزة الكوفي", (True, 1.12, 1.11, 0.96, 0.018),
     (650, 1.08, 1.09, 0.97, 0.010), False),
    ("Khallad", "خلاد", "حمزة الكوفي", (False, 1.08, 1.13, 0.97, 0.013),
     (500, 1.05, 1.10, 0.98, 0.007), False),
    ("AbuAlHarith", "أبو الحارث", "الكسائي", (False, 1.05, 1.06, 1.01, 0.007),
     (450, 1.03, 1.04, 1.01, 0.003), False),
    ("AlDuriAlKisai", "الدوري", "الكسائي", (True, 1.06, 1.10, 0.98, 0.009),
     (600, 1.04, 1.08, 0.99, 0.005), False),
    ("IbnWardan", "ابن وردان", "أبو جعفر المدني", (False, 1.04, 1.07, 1.00, 0.009),
     (500, 1.03, 1.05, 1.00, 0.005), False),
    ("IbnJammaz", "ابن جماز", "أبو جعفر المدني", (False, 1.07, 1.05, 0.99, 0.012),
     (450, 1.05, 1.03, 0.99, 0.006), False),
    ("Ruways", "رويس", "يعقوب الحضرمي", (True, 1.09, 1.12, 0.97, 0.015),
     (650, 1.06, 1.09, 0.98, 0.008), False),
    ("Rawh", "روح", "يعقوب الحضرمي", (False, 1.03, 1.08, 1.00, 0.006),
     (400, 1.02, 1.06, 1.00, 0.003), False),
    ("Ishaq", "إسحاق", "خلف العاشر", (False, 1.08, 1.09, 0.98, 0.013),
     (550, 1.05, 1.07, 0.98, 0.007), False),
    ("Idris", "إدريس", "خلف العاشر", (True, 1.05, 1.07, 1.00, 0.008),
     (600, 1.03, 1.05, 1.00, 0.004), False),
]


def main():
    wanted = sys.argv[1:]
    for slug, ar, qari, mish, siraj, maghrebi in RIWAYAT:
        if wanted and slug not in wanted:
            continue
        bold, asc, desc, cond, lean = mish
        warp = Warp(asc=asc, desc=desc, cond=cond, lean=lean, body=1.02)
        font = load("Amiri-Bold.ttf" if bold else "Amiri-Regular.ttf")
        subset_font(font, FEATURES)
        if maghrebi:
            print(slug, "maghrebi fa/qaf forms:", maghrebi_fa_qaf(font))
        expand_and_warp(font, warp)
        family = f"Mishkat Riwaya {slug}"
        finish(font, warp, family=family,
               family_ar=f"مشكاة رواية {ar} عن {qari}", style="Regular",
               ps=f"MishkatRiwaya{slug}-Regular", weight=700 if bold else 400,
               copyright=(COPYRIGHTS["amiri"] + " Copyright 2026 Hamza "
                          f"(owlsfiles-ai) for the {family} modifications."),
               desc=DISCLAIMER + f"Display identity for riwaya {ar} "
                    f"({slug}) of {qari}; classical-contrast line"
                    + ("; Maghrebi fa/qaf dot convention applied."
                       if maghrebi else "."),
               repo_url=REPO)

        wght, asc, desc, cond, lean = siraj
        warp = Warp(asc=asc, desc=desc, cond=cond, lean=lean, body=1.00)
        font = load("NotoNaskhArabic-wght.ttf", wght=wght)
        subset_font(font, FEATURES)
        if maghrebi:
            print(slug, "siraj maghrebi fa/qaf forms:", maghrebi_fa_qaf(font))
        expand_and_warp(font, warp)
        family = f"Siraj Riwaya {slug}"
        finish(font, warp, family=family,
               family_ar=f"سراج رواية {ar} عن {qari}", style="Regular",
               ps=f"SirajRiwaya{slug}-Regular", weight=wght,
               copyright=(COPYRIGHTS["noto"] + " Copyright 2026 Hamza "
                          f"(owlsfiles-ai) for the {family} modifications."),
               desc=DISCLAIMER + f"Display identity for riwaya {ar} "
                    f"({slug}) of {qari}; clean modern line, weight {wght}"
                    + ("; Maghrebi fa/qaf dot convention applied."
                       if maghrebi else "."),
               repo_url=REPO)


if __name__ == "__main__":
    main()
