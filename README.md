# Book Summary Motion — ملخصات كتب بموشن جرافيك

هذا المستودع هو **المرجع الأساسي** لمشروع ملخصات الكتب العربية بموشن جرافيك
(أسلوب Antidote)، بدل مجلد Google Drive. فيه المهارات والتوثيق وقواعد الإنتاج؛
سكربتات بناء المشاهد (Python/Pillow) وملفات المشاهد نفسها **ليست** فيه بعد.

## خط الإنتاج

1. اسكربت عربي معتمد.
2. بطاقة لكل مشهد (`docs/templates/scene-brief.md`) على قالب من `docs/SCENE-TEMPLATES.md`.
3. الأداتان معًا بأقصى ما عندهما: Python/Pillow مع libraqm يبني النص العربي والعناصر طبقات PNG شفافة ويكتب بيان الطبقات، وRemotion يحرّك المشهد والانتقالات والقوالب المتكررة فوق الطبقات نفسها.
4. EffectCraft 0.26.0 يجمع الطبقات ويضيف كاميرا 2.5D والانتقالات والمؤثرات.
5. موسيقى ومؤثرات صوتية (اختيارية) تُمزج خارج EffectCraft.
6. فحص الجودة ثم التصدير 1920×1080 بـ30 إطارًا.

الخطوات 3–6 تتكرر في جولات لكل مشهد حتى أقصى احترافية ممكنة قبل التصدير (`docs/SCENE-WORKFLOW.md`).

## بنية المستودع

```
README.md                         هذا الملف
docs/
  STATUS.md                       حالة المشروع والقرارات والأسئلة المفتوحة
  SCENE-WORKFLOW.md               قاعدة العمل الملزمة على المشهد: جولات متكررة والأسئلة الثلاثة
  DESIGN-SYSTEM.md                المصدر الوحيد للألوان والتعتيم والحركة والعمق
  ARABIC-TYPOGRAPHY.md            قواعد النص العربي وزمن القراءة
  SCENE-TEMPLATES.md              قوالب المشاهد T1–T6 وخريطة الفيديو وبيان الطبقات
  SOUND.md                        الموسيقى والمؤثرات، والاستعداد للتعليق الصوتي لاحقًا
  VISUAL-ASSETS.md                مصادر الأيقونات والصور والرسوم: ترتيب البحث وشرط المصدر
  VISUAL-EDITING.md               قواعد المونتاج البصري التي تتجاوز المراجع: القطع، الكاميرا، العمق، الإيقاع
  QUALITY-STANDARDS.md            مواصفات التسليم وقوائم الفحص قبل التصدير
  EXTERNAL-REVIEW-PROMPT.md       موجّه لمراجعة خارجية للمستودع
  templates/
    scene-brief.md                بطاقة المشهد (تُنسخ لكل مشهد)
    layer-manifest.example.json   مثال مقترح لبيان الطبقات
skills/
  style/                          مهارة الأسلوب (Antidote) ومراجع خارجية، انظر 00-README
  effect/                         مهارات EffectCraft ودليل 2.5D، انظر 00-README
icons/
  build_icons.js                  تحويل أيقونات SVG من المكتبات الأربع إلى PNG ملونة
  package.json                    اعتماديات npm (lucide-static وTabler وPhosphor وHeroicons وresvg)
  *-LICENSE.txt                   رخص مكتبات الأيقونات
```

## ترتيب القراءة قبل أي مشهد جديد

1. `docs/STATUS.md` ثم `docs/SCENE-WORKFLOW.md`
2. `skills/style/01-antidote-explainer-video.SKILL.md` (جدول «Project adaptation» أولًا)
3. `docs/SCENE-TEMPLATES.md` و`docs/VISUAL-EDITING.md` و`docs/VISUAL-ASSETS.md`، ثم `docs/DESIGN-SYSTEM.md` و`docs/ARABIC-TYPOGRAPHY.md`
4. `skills/effect/04-book-summary-25d-playbook.SKILL.md`
5. `docs/SOUND.md` إن كان في المشهد صوت
6. `docs/QUALITY-STANDARDS.md` قبل أي تصدير

عند التعارض: ملفات `docs/` أولًا، ثم مهارات المشروع (`01-antidote` و`04-playbook`)، ثم المراجع الخارجية.

## قواعد المشروع

- قناة Antidote والقنوات المشابهة خط أساس لا هدف: نأخذ وضوحها ونتفوق عليها في المونتاج البصري
  (`docs/VISUAL-EDITING.md`).
- **لا تعليق صوتي الآن** (مخطط لاحقًا). الموسيقى والمؤثرات مسموحة حسب `docs/SOUND.md`،
  وليست مولّدة بالذكاء الاصطناعي.
  النص على الشاشة يحمل المعنى، والفيديو يُفهم والصوت مغلق.
- مدة الفيديو 8–18 دقيقة.
- العمل على أي مشهد في جولات متكررة، ولا تصدير قبل الاحترافية القصوى الممكنة (`docs/SCENE-WORKFLOW.md`).
- الأيقونات والصور والرسوم والشخصيات: ترتيب البحث وشرط المصدر في `docs/VISUAL-ASSETS.md`.
- الأرقام على الشاشة غربية (0–9).
- النص العربي يُشكَّل في Pillow مع libraqm ويدخل EffectCraft طبقات PNG،
  حتى ينجح اختبار التشكيل داخل EffectCraft (`docs/ARABIC-TYPOGRAPHY.md`).
- اتجاه التكوين من اليمين إلى اليسار (RTL).
- المسودات محليًا بـ720p. التصدير النهائي 1080p: Colab GPU مخطط ولم يُجرَّب بعد،
  والبديل تصدير محلي.

## ما لا يُحفظ في Git

الفيديوهات المصدرة وطبقات PNG وملفات EffectCraft وملفات الصوت (`.gitignore`).
تُحفظ خارج المستودع. سكربتات Pillow وكود المشاهد تبقى خارج المستودع أيضًا بقرار صاحب المشروع،
وطبقات PNG تُعاد منها هناك.
