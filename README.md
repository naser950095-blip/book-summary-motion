# Book Summary Motion — ملخصات كتب بموشن جرافيك

هذا المستودع هو **المرجع الأساسي** لمشروع ملخصات الكتب العربية بموشن جرافيك
(أسلوب Antidote)، بدل مجلد Google Drive. فيه المهارات والتوثيق وقواعد الإنتاج؛
سكربتات بناء المشاهد (Python/Pillow) ومشروع Remotion وملفات المشاهد نفسها **ليست** فيه.

## خط الإنتاج

ثلاث أدوات تعمل معًا في كل مشهد، كل أداة بأقصى ما عندها، لا أداة أساسية وأخرى جانبية أو مرجع.
التوليفة وتبريرها وعقود التسليم في `docs/PIPELINE.md`.

1. اسكربت عربي معتمد.
2. بطاقة لكل مشهد (`docs/templates/scene-brief.md`) على قالب من `docs/SCENE-TEMPLATES.md`.
3. **Python/Pillow** مع libraqm: الأصول الثابتة (خلفيات بلا تشرّط، بطاقات، أيقونات، صور مقصوصة) وبيان الطبقات.
4. **Remotion**: النص العربي المتحرك، والعدّادات والرسوم البيانية، والقوالب المبنية من البيان، ومستويات شفافة
   لـEffectCraft، ومسودة توقيت سريعة.
5. **EffectCraft 0.26.0**: يركّب الأصول والمستويات في فضاء 2.5D ويضيف الكاميرا وعمق الميدان والإضاءة والانتقالات
   والمؤثرات، ويصدّر الماستر.
6. تجميع المشاهد مع موسيقى ومؤثرات (اختيارية، بحقوق عامة وغير مولّدة) في Remotion أو ffmpeg.
7. فحص الجودة بالقياس في Pillow وبالعين، ثم التصدير 1920×1080 بـ30 إطارًا.

الخطوات 3–7 تتكرر في جولات لكل مشهد حتى أقصى احترافية ممكنة قبل التصدير (`docs/SCENE-WORKFLOW.md`).

## بنية المستودع

```
README.md                         هذا الملف
docs/
  STATUS.md                       حالة المشروع والقرارات والأسئلة المفتوحة
  PIPELINE.md                     الأدوات الثلاث معًا: التوليفة وتبريرها وعقود التسليم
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
  style/                          مهارة الأسلوب (Antidote) ومهارات خارجية، انظر 00-README
  pillow/                         مصنع الأصول وفحص الإطارات في Pillow، انظر 00-README
  remotion/                       النص العربي المتحرك والقوالب والمستويات في Remotion، انظر 00-README
  effect/                         مهارات EffectCraft ودليل 2.5D والتسليم بين الأدوات، انظر 00-README
icons/
  build_icons.js                  تحويل أيقونات SVG من المكتبات الأربع إلى PNG ملونة
  package.json                    اعتماديات npm (lucide-static وTabler وPhosphor وHeroicons وresvg)
  *-LICENSE.txt                   رخص مكتبات الأيقونات
```

## ترتيب القراءة قبل أي مشهد جديد

1. `docs/STATUS.md` ثم `docs/PIPELINE.md` ثم `docs/SCENE-WORKFLOW.md`
2. `skills/style/01-antidote-explainer-video.SKILL.md` (جدول «Project adaptation» أولًا)
3. `docs/SCENE-TEMPLATES.md` و`docs/VISUAL-EDITING.md` و`docs/VISUAL-ASSETS.md`، ثم `docs/DESIGN-SYSTEM.md` و`docs/ARABIC-TYPOGRAPHY.md`
4. `skills/pillow/01-pillow-asset-factory.SKILL.md` و`skills/remotion/01-remotion-arabic-motion.SKILL.md`
   و`skills/effect/04-book-summary-25d-playbook.SKILL.md` و`skills/effect/05-effectcraft-handoff.SKILL.md`
5. `docs/SOUND.md` إن كان في المشهد صوت
6. `docs/QUALITY-STANDARDS.md` و`skills/pillow/02-pillow-frame-qa.SKILL.md` قبل أي تصدير

عند التعارض: ملفات `docs/` أولًا، ثم مهارات المشروع (`01-antidote` ومهارات `pillow/` و`remotion/` و`04-playbook`
و`05-handoff`)، ثم المهارات الخارجية.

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
- النص العربي المتحرك يُشكَّل في Remotion، والنص داخل الصور في Pillow مع libraqm، وتطابقت الأداتان في اختبار
  التشكيل. لا يُستخدم نص EffectCraft للعربي حتى ينجح الاختبار داخله (`docs/ARABIC-TYPOGRAPHY.md`).
- اتجاه التكوين من اليمين إلى اليسار (RTL).
- المسودات محليًا بـ720p. التصدير النهائي 1080p: Colab GPU مخطط ولم يُجرَّب بعد،
  والبديل تصدير محلي.

## ما لا يُحفظ في Git

الفيديوهات المصدرة وطبقات PNG ومستويات Remotion وملفات EffectCraft وملفات الصوت (`.gitignore`).
تُحفظ خارج المستودع. سكربتات Pillow ومشروع Remotion وكود المشاهد تبقى خارج المستودع أيضًا بقرار صاحب المشروع،
والطبقات والمستويات تُعاد منها هناك.
