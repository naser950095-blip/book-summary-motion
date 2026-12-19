# الأرشيف: مهارات لا تُقرأ في الإنتاج الحالي

هذه الملفات لا يقرؤها الوكيل في أي مهمة الآن، ولا يحيل إليها أي ملف عامل. بقيت في المستودع
لسببين: قرار صاحب المشروع (2026-12-16) إبقاء مهارات التعليق الصوتي للمرحلة اللاحقة
(`project/STATUS.md`)، وأن ما فيها من فائدة للإنتاج الحالي صار مكتوبًا في ملفات المشروع.

| الملف | المصدر | لماذا في الأرشيف | النافع منه وأين صار الآن |
|---|---|---|---|
| `hyperframes-media-use.md` | `heygen-com/hyperframes` | مبني على التعليق الصوتي الآلي وتوليد الموسيقى والمؤثرات، وهذا ممنوع الآن (`stages/09-sound/SOUND.md`)، ويطلب إرسال «ملاحظة استخدام» إلى HeyGen | مزامنة المؤثر مع الحدث البصري: `stages/09-sound/SOUND.md` |
| `hyperframes-style-sampling.md` | `heygen-com/hyperframes` | كل أساليبه مبنية على صوت مقدم أو وجهه، ويطلب «ملاحظة الاستخدام» نفسها | لا شيء للمرحلة الحالية |
| `video-explainer-pipeline.md` | `petergyang/video-explainer` | خط إنتاج HTML بديل لفيديو دقيقة واحدة، بصوت مولّد وجلب وسائط آلي | فحص «عين جديدة» ولوحة اللقطات: `rules/QUALITY-STANDARDS.md` §4–5؛ فحوصات الجمود والتباين: `skills/core/pillow-frame-qa/SKILL.md` |
| `stick-figure-narrated-explainer.md` | `artemnovitckii/claude-animation-skills` | مبني كله على تعليق صوتي آلي، بصيغة 9:16 | لا شيء للمرحلة الحالية |

## متى يُفتح

- عند بدء مرحلة التعليق الصوتي فقط: يُقرأ الملف المعني، ويُنقل ما يخدم إلى `skills/references/`
  مع ملاحظة مشروع في أوله، ويُحدَّث `skills/README.md`.
- لا تُشغَّل أوامرها ولا يُرسل أي «ملاحظة استخدام» إلى أي جهة.

## التراخيص

- `hyperframes-media-use.md` و`hyperframes-style-sampling.md`: Apache-2.0، نصها في
  `skills/references/LICENSE-hyperframes-Apache-2.0.txt`.
- الباقي: لم يُتحقق من رخصته بعد.
