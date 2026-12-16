# دليل مهارات الأسلوب

هذا المجلد فيه مهارة الأسلوب الخاصة بالمشروع، ومهارات خارجية منسوخة. خط إنتاج السلسلة واحد
ولا يتغير بحسب المهارة المحمّلة، والأدوات الثلاث فيه تعمل معًا، كل أداة بأقصى ما عندها
(`docs/PIPELINE.md`):

> اسكربت عربي معتمد ← بطاقة المشهد ← Pillow: الأصول الثابتة وبيان الطبقات ←
> Remotion: النص العربي المتحرك والعدّادات والقوالب ومستويات شفافة ← EffectCraft: فضاء 2.5D
> وكاميرا وعمق وإضاءة وتشطيب ← تجميع مع موسيقى ومؤثرات (اختيارية) ← فحص الجودة بـPillow ← تصدير 1920×1080.

## 1. ما يُحمَّل لكل مشهد

| الملف | الدور |
|---|---|
| `skills/core/antidote-explainer-video/SKILL.md` | الأسلوب: البنية السردية، المكونات التسعة، الإيقاع. اقرأ جدول «Project adaptation» في أوله أولًا |
| `../../docs/PIPELINE.md` | توزيع العمل بين Pillow وRemotion وEffectCraft وعقود التسليم |
| `skills/core/pillow-asset-factory/SKILL.md` | صنع الأصول الثابتة وبيان الطبقات في Pillow |
| `skills/core/remotion-arabic-motion/SKILL.md` | النص العربي المتحرك والعدّادات والقوالب والمستويات الشفافة في Remotion |
| `skills/tools/remotion-best-practices/SKILL.md` | قواعد Remotion العامة من مستودعه الرسمي |
| `skills/core/book-summary-25d-playbook/SKILL.md` | التركيب 2.5D والكاميرا والتشطيب في EffectCraft |
| `skills/core/effectcraft-handoff/SKILL.md` | إدخال أصول Pillow ومستويات Remotion إلى EffectCraft |
| `skills/core/pillow-frame-qa/SKILL.md` | قياس الإطارات في كل جولة: التشكيل والتباين والألفا والجمود والأرقام |
| `../../docs/DESIGN-SYSTEM.md` | القيم المعتمدة للألوان والحركة والعمق |
| `../../docs/ARABIC-TYPOGRAPHY.md` | قواعد النص العربي وزمن القراءة |
| `../../docs/SCENE-TEMPLATES.md` | قوالب المشاهد وبيان الطبقات |
| `../../docs/VISUAL-EDITING.md` | قواعد المونتاج البصري التي تتجاوز المراجع |
| `../../docs/VISUAL-ASSETS.md` | مصادر الأيقونات والصور والرسوم |
| `../../docs/SOUND.md` | الموسيقى والمؤثرات |
| `../../docs/QUALITY-STANDARDS.md` | الفحص قبل التصدير |
| `../../docs/SCENE-WORKFLOW.md` | قاعدة العمل الملزمة على المشهد: جولات متكررة حتى الاحترافية القصوى |

`skills/core/antidote-explainer-video/SKILL.md` من كتابة المشروع، مستخرجة من تحليل فيديو
*Essentialism* لقناة Antidote.

## 2. المهارات الخارجية

هذه الملفات نسخ من ملف `SKILL.md` الرئيسي لكل مهارة، **بلا مجلداتها المساعدة**
(`references/`، `scripts/`، `assets/`). الروابط الداخلية فيها تشير إلى ملفات في مستودعاتها
الأصلية لا في هذا المستودع، والأوامر فيها لا تعمل من هنا. يُؤخذ منها ما يخدم الأدوات الثلاث
حسب العمود الثالث، ولا تُتبع خطواتها كما هي. `16` مهارة عاملة لشق Remotion، وتُثبَّت كاملة
بملفاتها الفرعية في بيئة العمل بـ`npx skills add remotion-dev/skills`.

| الملف | المصدر | ما يفيدنا منه | ما يتعارض مع قواعد المشروع |
|---|---|---|---|
| `02-hyperframes-core.SKILL.md` | `heygen-com/hyperframes` | مبادئ البناء الحتمي إطارًا بإطار | محرك HTML ليس محركنا؛ يطلب إرسال «ملاحظة استخدام» إلى HeyGen قبل التشغيل |
| `03-hyperframes-cli.SKILL.md` | `heygen-com/hyperframes` | فكرة الفحص الآلي للتباين والجمود | يتضمن أوامر تعليق صوتي آلي (`tts`) وتوليد وسائط |
| `04-hyperframes-registry.SKILL.md` | `heygen-com/hyperframes` | أسماء أنماط انتقالات وحركات كاميرا | قوالب HTML لا تُنقل كما هي؛ يُعاد بناء الفكرة في Remotion أو EffectCraft |
| `skills/archive/hyperframes-media-use.md` | `heygen-com/hyperframes` | فكرة مزامنة المؤثر مع الحدث البصري | التعليق الصوتي الآلي ليس الآن؛ توليد الموسيقى والمؤثرات **ممنوع** (`docs/SOUND.md`)؛ الصور والأيقونات حسب `docs/VISUAL-ASSETS.md` |
| `skills/references/hyperframes-explainer-and-motion.md` | `heygen-com/hyperframes` | الأهم بين المراجع: قواعد الحركة، الانتقالات ذات السبب، منع التحريك حرفًا حرفًا للعربي، ثبات العنوان بعد استقراره | أجزاء «Narrated» لا تنطبق حتى يُضاف التعليق الصوتي |
| `skills/references/hyperframes-reverse-any-video.md` | `heygen-com/hyperframes` | منهج قياس فيديو مرجعي إطارًا بإطار | إعادة صنع فيديو شخص آخر كما هو ليست هدفنا |
| `skills/archive/hyperframes-style-sampling.md` | `heygen-com/hyperframes` | لا شيء أساسي | كل الأساليب فيه مبنية على صوت أو وجه مقدم |
| `skills/references/hyperframes-vox-explainer.md` | `heygen-com/hyperframes-community-skills` | لوحة اللقطات (Contact Sheet) وبوابات الجودة | مبني على تعليق صوتي |
| `skills/archive/video-explainer-pipeline.md` | `petergyang/video-explainer` | وضع `Voice: none` وفحوصات الجودة العشرة | جلب الوسائط وتوليد الصور فيه يخضع لـ`docs/VISUAL-ASSETS.md` |
| `skills/references/kurzgesagt-flat-vector.md` | `artemnovitckii/claude-animation-skills` | أسلوب الإضاءة المسطحة من جهة واحدة | مشهد فضاء محدد بصيغة 9:16 |
| `skills/references/dan-koe-minimal-line-art.md` | `artemnovitckii/claude-animation-skills` | فكرة الخط الواحد الذي ينمو | أبيض وأسود، 9:16، أسلوب مختلف |
| `skills/archive/stick-figure-narrated-explainer.md` | `artemnovitckii/claude-animation-skills` | لا شيء الآن | مبني بالكامل على تعليق صوتي آلي |
| `skills/references/reference-to-motion.md` | `charlie947/motion-graphics-skills` | فصل مرجع الحركة (MOVES) عن مرجع الشكل (LOOK) | يكتب أوامر لأداة أخرى |
| `skills/references/educational-video-creator-remotion.md` | `skindhu/skind-skills` | ترتيب المراحل: اسكربت ← لوحة قصة ← مكونات ← فحص، وبنية الفيديو الطويل، وتنظيم مشروع Remotion للفيديو الطويل | التعليق الصوتي بـ edge-tts ليس الآن |
| `skills/tools/remotion-best-practices/SKILL.md` | `remotion-dev/skills` (4.0.550) | قواعد Remotion العامة لشق Remotion من خط الإنتاج: التحريك والانتقالات والقوالب والوسائط | ملفاتها الفرعية غير منسوخة هنا؛ تطبيقها على العربي في `skills/core/remotion-arabic-motion/SKILL.md` |

### قواعد ثابتة عند الأخذ من أي مرجع

- لا تعليق صوتي الآن (يُضاف لاحقًا). الموسيقى والمؤثرات حسب `docs/SOUND.md`.
- الأيقونات والصور والرسوم والشخصيات حسب `docs/VISUAL-ASSETS.md`.
- العمل على أي مشهد حسب `docs/SCENE-WORKFLOW.md`، أيًّا كانت المهارة أو الأداة.
- خط الإنتاج الأدوات الثلاث معًا بأقصى ما عند كل أداة: Pillow للأصول الثابتة وفحص الجودة، وRemotion للنص العربي المتحرك والعدّادات والقوالب والتجميع، وEffectCraft للفضاء 2.5D والكاميرا والتشطيب (`docs/PIPELINE.md`). مهارات الأدوات الثلاث أساسية وفعّالة، لا أداة جانبية ولا مرجع فقط.
- إذا تعارض مرجع مع مهارة المشروع أو ملفات `docs/`، فالمشروع هو المعتمد.
- المراجع خط أساس لا هدف: لا يُنسخ أسلوب قناة أو حلقة كما هو، بل يُقاس عليه ويُتجاوز (`docs/VISUAL-EDITING.md`).

لم يُحذف أي ملف. المهارات المبنية على التعليق الصوتي (`08`، `09`، `13`، و`15` جزئيًا) أُبقيت
بقرار صاحب المشروع (2026-12-16)، لأن التعليق الصوتي مخطط لمرحلة لاحقة. لا تُستخدم الآن.

## 3. التراخيص

- HyperFrames (`02`–`08`): رخصة Apache-2.0 حسب المستودع الأصلي.
  نص الرخصة **غير محفوظ في هذا المجلد** بعد؛ يجب إضافته (مع ملف NOTICE إن وجد) لأن
  Apache-2.0 تشترطه عند إعادة التوزيع.
- `09`–`16`: رخصها **لم يُتحقق منها** ولم تُحفظ هنا. يُتحقق من رخصة كل مستودع قبل إبقاء النسخة.
  لم تظهر رخصة على صفحة مستودع `remotion-dev/skills` عند مراجعة 2026-12-16.
- مكتبة Remotion نفسها مجانية للأفراد والشركات حتى 3 موظفين، وما فوق ذلك يحتاج Company License.
- رخص مجلد `effect` محفوظة في المجلد نفسه، ورخص الأيقونات في `icons/`.
