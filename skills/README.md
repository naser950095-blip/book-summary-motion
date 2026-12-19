# فهرس المهارات

هذا الملف هو الفهرس الوحيد لكل مهارات المستودع. نقطة الدخول للوكيل هي `AGENTS.md` في جذر المستودع،
وهو يحيل إلى هنا عندما تحتاج مهارة لا تذكرها خريطة المهام فيه.

خط الإنتاج وتوزيع العمل بين Pillow وRemotion وEffectCraft في `rules/PIPELINE.md` وحده، ولا يُعاد هنا.
الأدوات الثلاث تعمل معًا في كل مشهد، كل أداة بأقصى ما عندها، ومهاراتها كلها أساسية وفعّالة.

## 1. الطبقات

| المجلد | ما فيه | متى يُقرأ |
|---|---|---|
| `skills/core/` | ثماني مهارات كتبها المشروع: الاسكربت ووصف المشاهد، والأسلوب، وكل أداة من الثلاث، وتحريك الأجزاء في AniCraft، والتسليم بينها، والفحص | عند المرحلة التي تسمّيها بطاقتها في `stages/`، أو كما في فهرس الموضوعات في `AGENTS.md` |
| `skills/tools/` | مراجع الأدوات من مستودعاتها: أوامر EffectCraft ووصفاته، قواعد Remotion العامة، تعبيرات After Effects، مبادئ الحركة | عند البحث عن أمر أو باراميتر أو قاعدة عامة لأداة |
| `skills/references/` | مراجع أسلوب خارجية، في أول كل ملف «Project note» تقول ما يُؤخذ منه وما يُترك | فقط عندما يحيل إليها هذا الفهرس أو مهارة من `core` |
| `skills/archive/` | مهارات لا تُقرأ في الإنتاج الحالي، أُبقيت لمرحلة التعليق الصوتي | لا تُقرأ. السبب والبديل في `skills/archive/README.md` |

كل مجلد في `core/` و`tools/` مهارة بصيغة `SKILL.md`، واسمها في رأس الملف يطابق اسم المجلد،
فيمكن نسخها كما هي إلى مجلد مهارات أي وكيل.

عند التعارض: `WORKFLOW.md` وملفات `rules/` وبطاقات `stages/` أولًا، ثم `skills/core/`، ثم `skills/tools/` و`skills/references/`.

كل بند في مهارات `core/` موسوم **verified** (جُرّب في المشروع) أو **practice** (من التوثيق أو العرف، لم يُجرَّب هنا).

## 2. مهارات المشروع: `skills/core/`

| المهارة | الأداة | متى تُفتح | الحالة |
|---|---|---|---|
| `skills/core/script-and-scenes/SKILL.md` | الكتابة | المرحلة 01: الاسكربت الجديد من ملخص الكتاب، ووصف المشاهد بلحظاتها الدرامية ونصها، وخريطة الفيديو، بحدود ملزمة تقيسها `tools/script_check.py` | جديدة (2026-12-19)، لم تُجرَّب على كتاب حقيقي بعد |
| `skills/core/antidote-explainer-video/SKILL.md` | الأسلوب | قبل تخطيط أي مشهد. جدول «Project adaptation» في أوله يُقرأ في كل مهمة مشهد، والباقي عند الحاجة: البنية السردية، المكونات التسعة، الإيقاع، بوابة الجودة | مستخرجة من تحليل فيديو *Essentialism* لقناة Antidote |
| `skills/core/pillow-asset-factory/SKILL.md` | Pillow | قبل صنع خلفية أو بطاقة أو أيقونة أو صورة مقصوصة أو نص عربي داخل صورة، وقبل كتابة بيان الطبقات | كُتبت من تجربة فعلية على Pillow 13.0.0 مع libraqm 0.11.0 |
| `skills/core/remotion-arabic-motion/SKILL.md` | Remotion | قبل أي نص عربي متحرك أو رقم أو عدّاد أو قالب متكرر، وقبل تصدير مستوى لـEffectCraft أو تجميع الفيديو | كُتبت من تجربة فعلية على Remotion 4.0.550 مع Chromium 158 |
| `skills/core/book-summary-25d-playbook/SKILL.md` | EffectCraft | قبل تركيب أي مشهد في 2.5D: الكاميرا والعمق والإضاءة والتشطيب والتصدير | مكتوبة من بناء المشهد الأول على 0.26.0 |
| `skills/core/anicraft-part-animation/SKILL.md` | AniCraft | قبل تحريك أجزاء عنصر مرسوم من داخله: التقسيم الإلزامي بالفحص، واختيار الهيكل (ربط الطبقات أو العظام)، و41 قاعدة للتخطيط والتنفيذ والمراجعة والإصلاح (الحركة الساكنة، الإيماءة، المشي)، وتصدير تسلسل PNG شفاف وفحصه، وقيد الحركة في السجل | جزء منها من اختبار رافت عبر MCP (2026-12-17)، والباقي من توثيق AniCraft وAdobe ومراجع التحريك، وكل قاعدة موسومة: مُجرَّب أو موثق أو مستنتج. **ألفا مبكر**: ما لم يُختبر مكتوب فيها صراحة |
| `skills/core/effectcraft-handoff/SKILL.md` | الثلاث | عند كل انتقال بين الأدوات: إدخال أصول Pillow ومستويات Remotion إلى EffectCraft، ومزامنة الإطارات والألفا والعمق مع بيان الطبقات، وتسلسلات AniCraft، وأجزاء الرسم المخصص بديلًا (§3.1) | **يحتاج تجربة فعلية** على 0.26.0 |
| `skills/core/pillow-frame-qa/SKILL.md` | Pillow | في كل جولة على إطارات المسودة، وقبل أي تصدير نهائي | كُتبت من تجربة فعلية على Pillow 13.0.0 مع libraqm 0.11.0 |

## 3. مراجع الأدوات: `skills/tools/`

| المرجع | متى يُفتح | المصدر والرخصة |
|---|---|---|
| `skills/tools/effectcraft-motion/SKILL.md` | المرجع العام لتشغيل EffectCraft عبر MCP أو CLI. عند التعارض يُقدَّم `skills/core/book-summary-25d-playbook/SKILL.md` لأنه جُرّب على 0.26.0 | `dnviti/artcraft-skills`، MIT (`LICENSE.txt` بجانبه) |
| `skills/tools/effectcraft-motion/references/command-catalog.md` | عند البحث عن أمر أو باراميتر محدد | كالسابق |
| `skills/tools/effectcraft-motion/references/recipes.md` | نقطة بداية لتوهج الشعار والتصدير والمستويات الشفافة والقوالب. وصفتا النص (1 و3) لا تُستخدمان للعربي، كما تقول الملاحظة في أوله | كالسابق |
| `skills/tools/remotion-best-practices/SKILL.md` | قواعد Remotion العامة: التحريك والانتقالات والقوالب والوسائط. تطبيقها على العربي في `skills/core/remotion-arabic-motion/SKILL.md` | `remotion-dev/skills` 4.0.550، الموجّه فقط بلا ملفاته الفرعية. الرخصة لم يُتحقق منها |
| `skills/tools/after-effects-automation/SKILL.md` | التعبيرات (Expressions) تنتقل تقريبًا كما هي إلى EffectCraft لأنه بمحرك جافاسكربت نفسه. ومفيد إن عملنا على After Effects لاحقًا | `TerminalSkills/skills`، Apache-2.0 (`LICENSE.txt` بجانبه). اسمه في رأس الملف صار `after-effects-automation` ليطابق المجلد |
| `skills/tools/after-effects-animation-principles/SKILL.md` | لرفع جودة الحركة في أي أداة: التوقّع، التجاوز والارتداد، المتابعة، الإيقاع. التجاوز والارتداد للشارات والأغراض فقط، لا للنص (`rules/ARABIC-TYPOGRAPHY.md` §7) | `dylantarre/animation-principles`، MIT (`LICENSE.txt` بجانبه). اسمه الداخلي غُيّر لأنه كان يكرر اسم المرجع السابق |

### ملاحظات EffectCraft

- EffectCraft ما زال Alpha ويتحدث بسرعة. المراجع كُتبت على 0.17–0.18 ونحن على 0.26.0، فتأكد من كل أمر قبل
  الاعتماد عليه حرفيًا: عبر MCP بأداة `command_list`. الأمر المقابل في CLI (`effectcraft-cli commands --filter ...`)
  اسمه **لم يُتحقق منه** على 0.26.0، فراجع `effectcraft-cli --help` أولًا.
- التصدير على المعالج بطيء (نحو 2.7 إطار/ثانية عند 720p Draft). التصدير النهائي على Colab GPU بـ`--gpu`
  **مخطط ولم يُجرَّب بعد**؛ حتى يُجرَّب، البديل تصدير 1080p محليًا.
- النص العربي لا يُكتب بطبقات نص EffectCraft حتى ينجح اختبار التشكيل داخله (`rules/ARABIC-TYPOGRAPHY.md` §10).
  يدخل EffectCraft مستويات شفافة من Remotion، أو صورًا من Pillow للنص الثابت داخل صورة.
- EffectCraft يصدّر الصورة بلا صوت (`--audio off`)؛ الموسيقى والمؤثرات تُمزج عند التجميع (`stages/09-sound/SOUND.md`).

- مهارة `vectorcraft-illustration` التي يذكرها `skills/tools/effectcraft-motion/SKILL.md` ليست في المستودع.
  الرسم المخصص بأجزاء قابلة للتحريك واتفاقية تسميته وتصديره وفحصه في `stages/06-assets/ASSET-LEVELS.md` §5،
  وأوامر VectorCraft من وثائقه نفسها (`vectorcraft-cli commands`).

### ملاحظات Remotion وPillow

- المنحنيات في Remotion تُكتب مباشرة بـ`Easing.bezier` (`rules/DESIGN-SYSTEM.md` §2).
- لتثبيت مهارات Remotion الرسمية كاملة بملفاتها الفرعية في بيئة العمل: `npx skills add remotion-dev/skills`.
- مكتبة Remotion مجانية للأفراد والشركات حتى 3 موظفين، وما فوق ذلك يحتاج Company License (`rules/PIPELINE.md`).
- سكربتات Pillow لإنتاج المشاهد ومشروع Remotion وكود المشاهد تبقى خارج المستودع (قرار رافت)؛ المقتطفات في المهارات أمثلة عامة لا مشاهد.
  أدوات الفحص العامة التي لا تحمل شيئًا من مشهد مكانها `tools/` داخل المستودع (`project/STATUS.md`).

## 4. مراجع الأسلوب: `skills/references/`

هذه نسخ من ملف المهارة الرئيسي فقط، **بلا مجلداتها المساعدة**، فالروابط الداخلية فيها تشير إلى مستودعاتها الأصلية
والأوامر فيها لا تعمل من هنا. لا تُتبع خطواتها كما هي.

| المرجع | افتحه عندما | ما يُؤخذ منه | ما يُترك | المصدر |
|---|---|---|---|---|
| `skills/references/hyperframes-explainer-and-motion.md` | تخطط حركة مشهد أو انتقالاته. الأهم بين المراجع | قواعد الحركة، الانتقالات ذات السبب، النوابض والضبابية، الإيقاع، منع التحريك حرفًا حرفًا للعربي | الثبات عندنا 0.5 + 0.45 ث للكلمة (`rules/ARABIC-TYPOGRAPHY.md` §8) لا 0.3؛ أجزاء «Narrated» حتى يُضاف التعليق الصوتي؛ تفاصيل HTML وGSAP | `heygen-com/hyperframes` |
| `skills/references/hyperframes-vox-explainer.md` | تخطط حركات الكاميرا وتخطيطات الفصل في بطاقة المشهد | قسما «Technique floor» (بوابة ضد شكل الشرائح) و«The zoom-in contract» | خطوات البحث والصوت وسكربتات npm وألوانه وخطوطه | `heygen-com/hyperframes-community-skills` |
| `skills/references/hyperframes-reverse-any-video.md` | تقيس فيديو مرجعيًا إطارًا بإطار | منهج تفكيك المرجع إلى لقطات ونبضات وتوقيتات | إعادة صنع فيديو شخص آخر كما هو؛ أوامره وخطوة «ملاحظة الاستخدام» | `heygen-com/hyperframes` |
| `skills/references/reference-to-motion.md` | يعطيك رافت مرجعًا ويقول «مثل هذا» | فصل مرجع الحركة (MOVES) عن مرجع الشكل (LOOK)، وتفكيك المشهد بتوقيتاته | الناتج يُكتب في `stages/04-storyboard/scene-brief.md` لا موجّهًا لأداة أخرى | `charlie947/motion-graphics-skills` |
| `skills/references/educational-video-creator-remotion.md` | تنظم مشروع Remotion لفيديو طويل أو لوحة قصة | ترتيب المراحل: اسكربت ← لوحة قصة ← مكونات ← فحص، وبنية الفيديو الطويل | edge-tts والتعليق المولّد | `skindhu/skind-skills` |
| `skills/references/kurzgesagt-flat-vector.md` | تبني لقطة رسم مسطح بإضاءة | إضاءة من جهة واحدة، هلال داكن، هالة ناعمة، وسوم مدورة، والتحقق من كل رقم | مشهد فضاء محدد بصيغة 9:16؛ ألوانه وخطوطه | `artemnovitckii/claude-animation-skills` |
| `skills/references/dan-koe-minimal-line-art.md` | تبحث عن لقطة هادئة بفكرة «واحد يصير كثيرًا» | الخط الواحد الذي ينمو، والبساطة | الأبيض والأسود الصرف، 9:16، وقواعد الحروف اللاتينية الصغيرة | `artemnovitckii/claude-animation-skills` |

### قواعد ثابتة عند الأخذ من أي مرجع

- لا تعليق صوتي الآن (يُضاف لاحقًا). الموسيقى والمؤثرات حسب `stages/09-sound/SOUND.md`.
- الأيقونات والصور والرسوم والشخصيات حسب `stages/06-assets/VISUAL-ASSETS.md`.
- العمل على أي مشهد حسب `rules/ROUNDS.md`، أيًّا كانت المهارة أو الأداة.
- إذا تعارض مرجع مع مهارة المشروع أو ملفات `rules/` و`stages/`، فالمشروع هو المعتمد.
- المراجع خط أساس لا هدف: لا يُنسخ أسلوب قناة أو حلقة كما هو، بل يُقاس عليه ويُتجاوز (`rules/VISUAL-EDITING.md`).
- لا تُشغَّل أوامر المراجع، ولا يُرسل أي «ملاحظة استخدام» إلى أي جهة.

## 5. الأرشيف

`skills/archive/` فيه أربع مهارات مبنية على التعليق الصوتي أو على خط إنتاج HTML بديل، أُبقيت بقرار صاحب المشروع
(2026-12-16) لمرحلة التعليق الصوتي. ما كان نافعًا منها للإنتاج الحالي صار في `rules/` و`stages/` و`skills/core/`.
التفاصيل في `skills/archive/README.md`.

## 6. التراخيص

- HyperFrames (`heygen-com/hyperframes`): Apache-2.0، نصها في `skills/references/LICENSE-hyperframes-Apache-2.0.txt`.
  ملف NOTICE الأصلي، إن وُجد، لم يُتحقق منه.
- مراجع `skills/tools/`: رخصة كل مرجع محفوظة في مجلده، عدا `remotion-best-practices` فرخصته لم يُتحقق منها
  (لم تظهر رخصة على صفحة مستودع `remotion-dev/skills` عند مراجعة 2026-12-16).
- باقي المراجع والأرشيف: رخصها **لم يُتحقق منها** ولم تُحفظ هنا. يُتحقق من رخصة كل مستودع قبل إبقاء النسخة.
- رخص الأيقونات في `tools/icons/`.

## 7. إضافة مهارة جديدة

1. مهارة يكتبها المشروع من تجربة فعلية: مجلد في `skills/core/<الاسم>/SKILL.md`، واسمها في رأس الملف يطابق المجلد،
   وكل بند موسوم verified أو practice.
2. مرجع أداة من مستودع خارجي: مجلد في `skills/tools/<الاسم>/` مع ملف الرخصة.
3. مرجع أسلوب: ملف واحد في `skills/references/` يبدأ بـ«Project note» تقول ما يُؤخذ وما يُترك.
4. أضف سطرًا في هذا الفهرس، وفي خريطة المهام في `AGENTS.md` إن كانت المهارة من `core/`.
