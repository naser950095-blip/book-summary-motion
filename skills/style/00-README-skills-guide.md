# دليل مهارات الأسلوب

هذا المجلد فيه مهارة أسلوب أساسية واحدة يعمل بها المشروع، ومهارات خارجية محفوظة
**مرجعًا فقط**. خط إنتاج السلسلة واحد ولا يتغير بحسب المهارة المحمّلة:

> اسكربت عربي معتمد ← بطاقة المشهد ← طبقات PNG من Python/Pillow مع بيان الطبقات ←
> تجميع وتشطيب في EffectCraft بكاميرا 2.5D ← موسيقى ومؤثرات (اختيارية) ← فحص الجودة ←
> تصدير 1920×1080.

## 1. ما يُحمَّل لكل مشهد

| الملف | الدور |
|---|---|
| `01-antidote-explainer-video.SKILL.md` | الأسلوب: البنية السردية، المكونات التسعة، الإيقاع. اقرأ جدول «Project adaptation» في أوله أولًا |
| `../effect/04-book-summary-25d-playbook.SKILL.md` | التنفيذ في EffectCraft |
| `../../docs/DESIGN-SYSTEM.md` | القيم المعتمدة للألوان والحركة والعمق |
| `../../docs/ARABIC-TYPOGRAPHY.md` | قواعد النص العربي وزمن القراءة |
| `../../docs/SCENE-TEMPLATES.md` | قوالب المشاهد وبيان الطبقات |
| `../../docs/VISUAL-EDITING.md` | قواعد المونتاج البصري التي تتجاوز المراجع |
| `../../docs/VISUAL-ASSETS.md` | مصادر الأيقونات والصور والرسوم |
| `../../docs/SOUND.md` | الموسيقى والمؤثرات |
| `../../docs/QUALITY-STANDARDS.md` | الفحص قبل التصدير |
| `../../docs/SCENE-WORKFLOW.md` | قاعدة العمل الملزمة على المشهد: جولات متكررة حتى الاحترافية القصوى |

`01-antidote-explainer-video.SKILL.md` من كتابة المشروع، مستخرجة من تحليل فيديو
*Essentialism* لقناة Antidote.

## 2. المهارات الخارجية (مرجع فقط)

هذه الملفات نسخ من ملف `SKILL.md` الرئيسي لكل مهارة، **بلا مجلداتها المساعدة**
(`references/`، `scripts/`، `assets/`). الروابط الداخلية فيها تشير إلى ملفات في مستودعاتها
الأصلية لا في هذا المستودع، والأوامر فيها لا تعمل من هنا. تُقرأ لأخذ أفكار الحركة
والتكوين، ولا تُتبع خطواتها كما هي.

| الملف | المصدر | ما يفيدنا منه | ما يتعارض مع قواعد المشروع |
|---|---|---|---|
| `02-hyperframes-core.SKILL.md` | `heygen-com/hyperframes` | مبادئ البناء الحتمي إطارًا بإطار | محرك HTML ليس محركنا؛ يطلب إرسال «ملاحظة استخدام» إلى HeyGen قبل التشغيل |
| `03-hyperframes-cli.SKILL.md` | `heygen-com/hyperframes` | فكرة الفحص الآلي للتباين والجمود | يتضمن أوامر تعليق صوتي آلي (`tts`) وتوليد وسائط |
| `04-hyperframes-registry.SKILL.md` | `heygen-com/hyperframes` | أسماء أنماط انتقالات وحركات كاميرا | قوالب HTML لا تُنقل إلى EffectCraft مباشرة |
| `05-hyperframes-media-use.SKILL.md` | `heygen-com/hyperframes` | فكرة مزامنة المؤثر مع الحدث البصري | التعليق الصوتي الآلي ليس الآن؛ توليد الموسيقى والمؤثرات **ممنوع** (`docs/SOUND.md`)؛ الصور والأيقونات حسب `docs/VISUAL-ASSETS.md` |
| `06-hyperframes-explainer-and-motion-ref.md` | `heygen-com/hyperframes` | الأهم بين المراجع: قواعد الحركة، الانتقالات ذات السبب، منع التحريك حرفًا حرفًا للعربي، ثبات العنوان بعد استقراره | أجزاء «Narrated» لا تنطبق حتى يُضاف التعليق الصوتي |
| `07-hyperframes-reverse-any-video.SKILL.md` | `heygen-com/hyperframes` | منهج قياس فيديو مرجعي إطارًا بإطار | إعادة صنع فيديو شخص آخر كما هو ليست هدفنا |
| `08-hyperframes-style-sampling.SKILL.md` | `heygen-com/hyperframes` | لا شيء أساسي | كل الأساليب فيه مبنية على صوت أو وجه مقدم |
| `09-hyperframes-vox-explainer.SKILL.md` | `heygen-com/hyperframes-community-skills` | لوحة اللقطات (Contact Sheet) وبوابات الجودة | مبني على تعليق صوتي |
| `10-video-explainer-pipeline.SKILL.md` | `petergyang/video-explainer` | وضع `Voice: none` وفحوصات الجودة العشرة | جلب الوسائط وتوليد الصور فيه يخضع لـ`docs/VISUAL-ASSETS.md` |
| `11-kurzgesagt-flat-vector.SKILL.md` | `artemnovitckii/claude-animation-skills` | أسلوب الإضاءة المسطحة من جهة واحدة | مشهد فضاء محدد بصيغة 9:16 |
| `12-dan-koe-minimal-line-art.SKILL.md` | `artemnovitckii/claude-animation-skills` | فكرة الخط الواحد الذي ينمو | أبيض وأسود، 9:16، أسلوب مختلف |
| `13-stick-figure-narrated-explainer.SKILL.md` | `artemnovitckii/claude-animation-skills` | لا شيء الآن | مبني بالكامل على تعليق صوتي آلي |
| `14-reference-to-motion.SKILL.md` | `charlie947/motion-graphics-skills` | فصل مرجع الحركة (MOVES) عن مرجع الشكل (LOOK) | يكتب أوامر لأداة أخرى |
| `15-educational-video-creator-remotion.SKILL.md` | `skindhu/skind-skills` | ترتيب المراحل: اسكربت ← لوحة قصة ← مكونات ← فحص، وبنية الفيديو الطويل | Remotion وتعليق صوتي بـ edge-tts |
| `16-remotion-best-practices.SKILL.md` | `remotion-dev/skills` | مهارة أساسية لشق Remotion من خط الإنتاج: التحريك والانتقالات والقوالب | — |

### قواعد ثابتة عند الأخذ من أي مرجع

- لا تعليق صوتي الآن (يُضاف لاحقًا). الموسيقى والمؤثرات حسب `docs/SOUND.md`.
- الأيقونات والصور والرسوم والشخصيات حسب `docs/VISUAL-ASSETS.md`.
- العمل على أي مشهد حسب `docs/SCENE-WORKFLOW.md`، أيًّا كانت المهارة أو الأداة.
- خط الإنتاج الأداتان معًا بأقصى ما عندهما: Pillow للنص العربي والطبقات، وRemotion للتحريك والانتقالات والقوالب، ثم EffectCraft للتشطيب. مهارات الأداتين أساسية وفعّالة، لا مرجع جانبي.
- إذا تعارض مرجع مع مهارة المشروع أو ملفات `docs/`، فالمشروع هو المعتمد.
- المراجع خط أساس لا هدف: لا يُنسخ أسلوب قناة أو حلقة كما هو، بل يُقاس عليه ويُتجاوز (`docs/VISUAL-EDITING.md`).

لم يُحذف أي ملف. المهارات المبنية على التعليق الصوتي (`08`، `09`، `13`، و`15` جزئيًا) أُبقيت
بقرار صاحب المشروع (2026-12-16)، لأن التعليق الصوتي مخطط لمرحلة لاحقة. لا تُستخدم الآن.

## 3. التراخيص

- HyperFrames (`02`–`08`): رخصة Apache-2.0 حسب المستودع الأصلي.
  نص الرخصة **غير محفوظ في هذا المجلد** بعد؛ يجب إضافته (مع ملف NOTICE إن وجد) لأن
  Apache-2.0 تشترطه عند إعادة التوزيع.
- `09`–`16`: رخصها **لم يُتحقق منها** ولم تُحفظ هنا. يُتحقق من رخصة كل مستودع قبل إبقاء النسخة.
- رخص مجلد `effect` محفوظة في المجلد نفسه، ورخص الأيقونات في `icons/`.
