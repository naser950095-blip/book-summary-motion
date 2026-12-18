# AGENTS.md: ابدأ من هنا

هذا الملف نقطة الدخول الوحيدة لأي وكيل يعمل في المستودع. المستودع هو المرجع الأساسي لمشروع ملخصات الكتب
العربية بموشن جرافيك (أسلوب Antidote): توثيق وقواعد ومهارات فقط، وكود المشاهد خارجه.
الأدوات Pillow وRemotion وEffectCraft تعمل معًا في كل مشهد، كل أداة بأقصى ما عندها (`docs/PIPELINE.md`).
والرسم المخصص بأجزاء يُصمَّم في VectorCraft، ويُحرَّك من داخله في AniCraft عبر MCP، ثم يدخل EffectCraft تسلسلَ PNG شفافًا
(`docs/ASSET-LEVELS.md` §5).

اقرأ بالترتيب أدناه، وتوقف عند ما تحتاجه مهمتك. لا تقرأ المستودع كله.

## 1. اقرأ دائمًا، في أي مهمة

1. هذا الملف.
2. `docs/STATUS.md`: القرارات السارية، وحالة المشاهد، وما يحتاج تحققًا.

## 2. أضف في أي مهمة على مشهد

1. `docs/SCENE-WORKFLOW.md`: قاعدة الجولات الملزمة (ملف قصير).
2. `docs/PIPELINE.md`: من يصنع ماذا (§3)، والتدفق لكل مشهد (§4)، وعقود التسليم بين الأدوات (§5).
3. جدول «Project adaptation» في أول `skills/core/antidote-explainer-video/SKILL.md`: ما يتجاوزه المشروع في الأسلوب.
4. `docs/templates/scene-brief.md`: بطاقة المشهد التي تُملأ قبل البناء.

## 3. ثم افتح ما تخصه مهمتك فقط

| المهمة | افتح |
|---|---|
| بناء خريطة الفيديو (أي قالب لكل مشهد) قبل بطاقات المشاهد | `docs/SCENE-TEMPLATES.md` §1–§2، و`docs/templates/video-map.md` |
| تخطيط مشهد أو فصل وكتابة بطاقته | `docs/SCENE-TEMPLATES.md`، و`docs/VISUAL-EDITING.md`، وأقسام §1–§3 من `skills/core/antidote-explainer-video/SKILL.md` |
| الألوان والتعتيم والحركة والعمق | `docs/DESIGN-SYSTEM.md` |
| أي نص عربي على الشاشة | `docs/ARABIC-TYPOGRAPHY.md` |
| الأصول الثابتة: خلفيات، بطاقات، أيقونات، صور، نص داخل صورة، بيان الطبقات | `skills/core/pillow-asset-factory/SKILL.md`، و`docs/VISUAL-ASSETS.md`، و`icons/` |
| اختيار أي عنصر (أيقونة، صورة، رسم، موسيقى، مؤثر): السجل، والمعاينة، والمعايير | `docs/ASSET-SELECTION.md`، و`assets/` |
| مستوى العنصر (هوية، بطل، داعم، أجواء) ومصدره وأداته، والرسم المخصص بأجزاء في VectorCraft حتى EffectCraft، وعناصر الهوية المحفوظة، وما يُفعل حين لا يوجد عنصر | `docs/ASSET-LEVELS.md`، و`assets/identity/` |
| تحريك أجزاء عنصر من داخله (ذراع، رأس، عقرب، شخصية تمشي): التقسيم الإلزامي، واختيار الهيكل (ربط الطبقات للإيماءة والحركة الساكنة، والعظام للمشي)، وقواعد التخطيط والتنفيذ والمراجعة والإصلاح، AniCraft عبر MCP، تصدير تسلسل PNG شفاف يُفحص بـ`assets/motion_check.py`، وقيد الحركة في السجل | `skills/core/anicraft-part-animation/SKILL.md`، و`docs/ASSET-LEVELS.md` §5.4 و§5.7، وقيم الحركة في `docs/DESIGN-SYSTEM.md` §2.1 |
| النص العربي المتحرك، العدّادات، الرسوم البيانية، القوالب، المستويات الشفافة، التجميع | `skills/core/remotion-arabic-motion/SKILL.md`، وللقواعد العامة `skills/tools/remotion-best-practices/SKILL.md` |
| التركيب 2.5D: الكاميرا، العمق، الإضاءة، الانتقالات، التشطيب، التصدير | `skills/core/book-summary-25d-playbook/SKILL.md`، وللأوامر `skills/tools/effectcraft-motion/SKILL.md` |
| نقل الأصول والمستويات بين الأدوات | `skills/core/effectcraft-handoff/SKILL.md` |
| الموسيقى والمؤثرات | `docs/SOUND.md`، والاختيار بينها `docs/ASSET-SELECTION.md` |
| فحص الإطارات في كل جولة وقبل التصدير | `skills/core/pillow-frame-qa/SKILL.md`، و`docs/QUALITY-STANDARDS.md` |
| رافت يعطيك فيديو أو موقعًا مرجعيًا | `skills/references/reference-to-motion.md`، و`skills/references/hyperframes-reverse-any-video.md` |
| أي مهارة أو مرجع آخر | `skills/README.md`، الفهرس الكامل للمهارات |

## 4. ما لا يُقرأ افتراضيًا

- `skills/references/`: مراجع أسلوب خارجية. تُفتح فقط حين يحيل إليها الجدول أعلاه أو `skills/README.md`،
  ويُقرأ أولًا «Project note» في أول كل ملف.
- `skills/archive/`: لا يُقرأ في الإنتاج الحالي (`skills/archive/README.md` يشرح السبب).
- `docs/EXTERNAL-REVIEW-PROMPT.md`: موجّه لمراجعة خارجية، لا يخص العمل على المشاهد.

## 5. عند التعارض

ملفات `docs/` أولًا، ثم مهارات المشروع في `skills/core/`، ثم `skills/tools/` و`skills/references/`.
القيم (ألوان، توقيت، عمق) مصدرها الوحيد `docs/DESIGN-SYSTEM.md`، والتوليفة وعقود التسليم مصدرها الوحيد `docs/PIPELINE.md`.

## 6. قواعد المشروع

- قناة Antidote والقنوات المشابهة خط أساس لا هدف: نأخذ وضوحها ونتفوق عليها في المونتاج البصري
  (`docs/VISUAL-EDITING.md`).
- **لا تعليق صوتي الآن** (مخطط لاحقًا). الموسيقى والمؤثرات مسموحة حسب `docs/SOUND.md`،
  وليست مولّدة بالذكاء الاصطناعي.
  النص على الشاشة يحمل المعنى، والفيديو يُفهم والصوت مغلق.
- مدة الفيديو 8–18 دقيقة.
- العمل على أي مشهد في جولات متكررة، ولا تصدير قبل الاحترافية القصوى الممكنة (`docs/SCENE-WORKFLOW.md`).
- لا تكرار لقالب مشهد بصري في المشهد الذي يليه: كل مشهد فكرة بصرية مختلفة،
  وإن تشابهت البنية الدرامية (قرار رافت 2026-12-16 بعد تشابه المشهدين 4 و5).
  يُضمن ذلك بخريطة الفيديو قبل بناء أي مشهد (`docs/SCENE-TEMPLATES.md` §2، و`docs/templates/video-map.md`).
- الأيقونات والصور والرسوم والشخصيات: ترتيب البحث وشرط المصدر في `docs/VISUAL-ASSETS.md`.
- الأرقام على الشاشة غربية (0–9).
- لا تشكيل للنص على الشاشة أبدًا، إلا شدّة انتقائية تميّز معنى ملتبسًا، والتنوين نادرًا جدًا لسبب واضح (`docs/ARABIC-TYPOGRAPHY.md`).
- النص العربي المتحرك يُشكَّل في Remotion، والنص داخل الصور في Pillow مع libraqm، وتطابقت الأداتان في اختبار
  التشكيل. لا يُستخدم نص EffectCraft للعربي حتى ينجح الاختبار داخله (`docs/ARABIC-TYPOGRAPHY.md`).
- اتجاه التكوين من اليمين إلى اليسار (RTL).
- المسودات محليًا بـ720p. التصدير النهائي 1080p على Colab بكرت T4 دائمًا (قرار رافت 2026-12-16)، ومسموح دائمًا
  دون انتظار موافقة رافت كل مرة (قراره 2026-12-16)، مع إيقاف الجلسة فور انتهاء الرندر.
