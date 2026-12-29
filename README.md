# مشكاة وسراج الروايات — بدائل عرض حرة

> ⚠️ **تحذير تجريبي — Experimental warning (2026-12-29):** هذه الخطوط تجريبية إجرائية، حكم خبراء متخصصون أنها **غير صالحة الآن لأي استعمال إنتاجي** (لا متن ولا واجهة ولا عنوان ولا نص قرآني)، ودرجات العينات المفحوصة 0.5–3/10. لا تستعملها إلا للتجريب والتطوير حتى تجتاز بوابات قراءة عمياء ≥95% و7.5/10 عند كل متخصص (و8.5/10 قبل أي وصف قرآني). المتن على Noto Naskh والمشكول على Amiri/Scheherazade.
> These are experimental procedural fonts, judged **not fit for production use** yet (not body, UI, headings, or Qur'anic text). Use only for experimentation/development until they pass blind-reading ≥95% and 7.5/10 from every specialist (8.5/10 before any Qur'anic description).


<!-- downloads:start -->
## ⬇️ التحميل | Download

- [⬇️ `mishkat-riwayat-fonts-v0.1.0.zip`](https://github.com/owlsfiles-ai/mishkat-riwayat-fonts/releases/download/v0.1.0/mishkat-riwayat-fonts-v0.1.0.zip)
- [صفحة الإصدارات | Releases](https://github.com/owlsfiles-ai/mishkat-riwayat-fonts/releases)
<!-- downloads:end -->

أربعون خطًا عربيًا حرًّا برخصة SIL OFL 1.1: الروايات العشرون للقراءات
العشر، كل رواية بخطّين بصريين مختلفين ظاهرًا، بأسماء بديلة مستقلة لا
تنتحل أحدًا، **دون نسخ أي خط ملكي أو اسمه أو رسومه**.

![مشكاة الروايات](specimen/specimen.png)
![سراج الروايات](specimen/siraj.png)

## الروايات والخطّان

| الرواية | القارئ | مشكاة (من Amiri الحر) | سراج (من Noto Naskh الحر) |
|---|---|---|---|
| قالون | نافع | `MishkatRiwayaQalun-Regular` | `SirajRiwayaQalun-Regular` |
| ورش | نافع | `MishkatRiwayaWarsh-Regular` | `SirajRiwayaWarsh-Regular` |
| البزي | ابن كثير المكي | `MishkatRiwayaAlBazzi-Regular` | `SirajRiwayaAlBazzi-Regular` |
| قنبل | ابن كثير المكي | `MishkatRiwayaQunbul-Regular` | `SirajRiwayaQunbul-Regular` |
| الدوري | أبو عمرو البصري | `MishkatRiwayaAlDuriAbuAmr-Regular` | `SirajRiwayaAlDuriAbuAmr-Regular` |
| السوسي | أبو عمرو البصري | `MishkatRiwayaAlSusi-Regular` | `SirajRiwayaAlSusi-Regular` |
| هشام | ابن عامر الشامي | `MishkatRiwayaHisham-Regular` | `SirajRiwayaHisham-Regular` |
| ابن ذكوان | ابن عامر الشامي | `MishkatRiwayaIbnDhakwan-Regular` | `SirajRiwayaIbnDhakwan-Regular` |
| شعبة | عاصم الكوفي | `MishkatRiwayaShuba-Regular` | `SirajRiwayaShuba-Regular` |
| حفص | عاصم الكوفي | `MishkatRiwayaHafs-Regular` | `SirajRiwayaHafs-Regular` |
| خلف | حمزة الكوفي | `MishkatRiwayaKhalaf-Regular` | `SirajRiwayaKhalaf-Regular` |
| خلاد | حمزة الكوفي | `MishkatRiwayaKhallad-Regular` | `SirajRiwayaKhallad-Regular` |
| أبو الحارث | الكسائي | `MishkatRiwayaAbuAlHarith-Regular` | `SirajRiwayaAbuAlHarith-Regular` |
| الدوري | الكسائي | `MishkatRiwayaAlDuriAlKisai-Regular` | `SirajRiwayaAlDuriAlKisai-Regular` |
| ابن وردان | أبو جعفر المدني | `MishkatRiwayaIbnWardan-Regular` | `SirajRiwayaIbnWardan-Regular` |
| ابن جماز | أبو جعفر المدني | `MishkatRiwayaIbnJammaz-Regular` | `SirajRiwayaIbnJammaz-Regular` |
| رويس | يعقوب الحضرمي | `MishkatRiwayaRuways-Regular` | `SirajRiwayaRuways-Regular` |
| روح | يعقوب الحضرمي | `MishkatRiwayaRawh-Regular` | `SirajRiwayaRawh-Regular` |
| إسحاق | خلف العاشر | `MishkatRiwayaIshaq-Regular` | `SirajRiwayaIshaq-Regular` |
| إدريس | خلف العاشر | `MishkatRiwayaIdris-Regular` | `SirajRiwayaIdris-Regular` |

كل خط بصيغتي `ttf` و`woff2` في مجلد `fonts/`، وعينة ويب قابلة للتحرير
في `specimen/index.html`. لكل رواية هوية بصرية مميزة (وزن وتناسب صواعد
ونزلات وتضييق وميل مختلف لكل خط)، والخطّان مختلفان أصلًا: مشكاة تباين
كلاسيكي، وسراج رسم حديث نظيف بأوزان 400–650.

![مقارنة الخطين والتنقيط المغربي](specimen/comparison.png)

## التنقيط المغربي في ورش وقالون

في خطوط ورش وقالون الأربعة طُبّق عرف المغرب في التنقيط: الفاء بنقطة
تحتها والقاف بنقطة واحدة فوقها، بأخذ أشكال U+06A2/U+06A7 الموضعية من
الأصل الحر نفسه ووضعها على الفاء والقاف العاديتين، فتظهر بمجرد كتابة
«فوق قفص» دون ترميز خاص. هذا عرف عرض مغربي، لا ضبط مصحفي.

## الاستعمال على الويب

```css
@font-face { font-family: "Mishkat Riwaya Warsh";
  src: url("fonts/MishkatRiwayaWarsh-Regular.woff2") format("woff2"); }
.riwaya { font-family: "Mishkat Riwaya Warsh", serif; line-height: 2.0; }
```

## البناء والتحقق

```sh
pip install -r requirements.txt
python3 src/build_font.py   # ينزّل الأصول الحرة ويتحقق من بصماتها SHA-256
python3 src/verify.py       # التغطية والأسماء والاتصال والتنقيط المغربي
python3 src/specimen.py     # العينات (يحتاج Pillow مع libraqm)
```

## الحدود بصدق — اقرأها قبل الاستعمال

- **بدائل عرض حرة مسماة بالرواية التي تعرضها، لا خطوط ضبط**: ليست
  خطوط مجمع الملك فهد لطباعة المصحف الشريف، ولا منسوخة منها رسمًا أو
  ملفًا، ولا تابعة للمجمع ولا معتمدة منه.
- **لا ادعاء ضبط مصحفي لأي رواية**: لم يُتحقق من رسم أو علامات ضبط أو
  وقف خاصة بكل رواية، والفروق بين الخطوط فروق هوية بصرية (عدا تنقيط
  الفاء والقاف المغربي في ورش وقالون)، والنص المشكول الذي تكتبه
  مسؤوليتك وحدك. لا تستعملها لطباعة مصحف أو تعليم الضبط أو الإقراء
  دون مراجعة مختص في القراءات واعتماد الجهة المختصة.
- إصدار أول 0.1.0 بُني بوكيل ذكاء اصطناعي (owlsfiles-ai) بمراجعة بشرية.
- التغطية مقلّصة عمدًا إلى العربية والعلامات القرآنية واللاتينية
  الأساسية مع ميزات الاتصال والتشكيل والرباطات الأساسية؛ لغات الأصول
  الأخرى غير مضمنة. التلميح (hinting) محذوف، فالأحجام الصغيرة جدًا
  أقل حدة؛ ارتفاع سطر منصوح `line-height: 2.0`.
- خطوط النسخ والجليل العامة (عادي/سميك/منقط/مفرغ/جليل) في المستودع
  الشقيق
  [mishkat-naskh-jalil-fonts](https://github.com/owlsfiles-ai/mishkat-naskh-jalil-fonts).

## الترخيص

SIL Open Font License 1.1 — انظر [OFL.txt](OFL.txt). حقوق الأصول
لأصحاب Amiri وNoto Naskh Arabic، والتعديلات لحمزة (owlsfiles-ai).
يجوز الاستعمال التجاري والتضمين والتعديل وإعادة التوزيع بشروط OFL،
ولا يجوز بيع الخط وحده.

هذه الخطوط مشتقة من أصول OFL، فتبقى OFL بشرط مصدرها؛ قاعدة GPL-3.0-or-later مع استثناء تضمين الخطوط تخص الخطوط الأصلية المرسومة من الصفر لا المشتقة.

---

**English summary:** Forty free Arabic fonts under SIL OFL 1.1 — all
twenty riwayat of the ten qira'at, each in two visibly different
lines, *Mishkat* (derived from Amiri) and *Siraj* (derived from Noto
Naskh Arabic at per-riwaya weights) — in TTF and woff2 with specimens.
Warsh and Qalun use the Maghrebi fa/qaf dot convention. These are
display alternatives named for the riwaya being presented: not King
Fahd Complex fonts, not copied from, affiliated with or approved by
it, and **no claim of mushaf ضبط for any riwaya is made**. See the
limits above.

## الأرقام واللاتينية / Digits & Latin

- اللاتينية الأساسية (U+0020–U+007E) كاملة في كل خط، فالنص المختلط لا يتأثر.
- الأرقام الغربية 0123456789 والشرقية ٠١٢٣٤٥٦٧٨٩ والفارسية ۰۱۲۳۴۵۶۷۸۹ موجودة كلها.
- التبديل بينها بميزات OpenType: `ss20` شرقي، `ss21` فارسي، `ss22` غربي.
  مثال CSS: `font-feature-settings: "ss20" 1;`
