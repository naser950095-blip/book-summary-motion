# Effect Skills — دليل المجلد

مهارات مختارة بعناية لمحتوانا: ملخصات كتب عربية بموشن جرافيك مسطّح (أسلوب Antidote)،
نص حركي وبطاقات وشخصية، في 2.5D بكاميرا وعمق وإضاءة ومؤثرات في EffectCraft.
EffectCraft إحدى الأدوات الثلاث، يعمل مع Pillow وRemotion معًا، كل أداة بأقصى ما عندها:
Pillow يصنع الأصول الثابتة، وRemotion النص العربي المتحرك والعدّادات، وEffectCraft يركّبها
في فضاء ثلاثي ويضيف الكاميرا والتشطيب (`docs/PIPELINE.md`).
جُمعت ورُوجعت في 2026-12-16. لم نأخذ كل ما وُجد؛ استبعدنا المكرر والقديم
وما يحمل سكربتات غير موثوقة.

## الملفات

| الملف | ما هو | متى يُستخدم |
|---|---|---|
| `skills/tools/effectcraft-motion/SKILL.md` | تشغيل EffectCraft عبر MCP أو CLI: تركيبات، طبقات، كي فريمز، مؤثرات، كاميرا 3D، تصدير | المرجع العام للأوامر؛ عند التعارض يُقدَّم `04` لأنه جُرّب على 0.26.0 |
| `skills/tools/effectcraft-motion/references/command-catalog.md` | فهرس أوامر EffectCraft حسب المجال | عند البحث عن أمر أو باراميتر محدد |
| `skills/tools/effectcraft-motion/references/recipes.md` | وصفات جاهزة: بطاقة عنوان، نص حركي، توهج، تصدير بشفافية | كنقطة بداية سريعة لمشهد جديد |
| `skills/tools/after-effects-automation/SKILL.md` | أتمتة After Effects: تعبيرات Expressions وExtendScript وaerender وقوالب MOGRT | التعبيرات تنتقل كما هي تقريبًا إلى EffectCraft (نفس محرك جافاسكربت)، ومفيد إن عملنا على AE نفسه لاحقًا |
| `skills/tools/after-effects-animation-principles/SKILL.md` | مبادئ ديزني الاثنا عشر مطبقة على الموشن: توقّع، تجاوز وارتداد، متابعة، إيقاع | لرفع جودة الحركة نفسها في أي أداة. اسمه الداخلي صار `after-effects-animation-principles` لأنه كان يكرر اسم `02`. التجاوز والارتداد للشارات والأغراض فقط، لا للنص (`docs/ARABIC-TYPOGRAPHY.md` §7) |
| `skills/core/book-summary-25d-playbook/SKILL.md` | دليلنا الخاص المكتوب من تجربة المشهد الأول الفعلية | اقرأه أولًا قبل أي مشهد ملخص كتاب جديد |
| `skills/core/effectcraft-handoff/SKILL.md` | استيراد أصول Pillow ومستويات Remotion الشفافة طبقات 3D، ومزامنة الإطارات والألفا والعمق مع بيان الطبقات، وإخراج المشاهد للتجميع | عند كل انتقال بين الأدوات الثلاث. **يحتاج تجربة فعلية** على 0.26.0 |

القيم المعتمدة (ألوان، تعتيم، حركة، عمق الكاميرا) ليست في هذه المهارات بل في
`docs/DESIGN-SYSTEM.md`، وقواعد النص العربي في `docs/ARABIC-TYPOGRAPHY.md`،
والفحص قبل التصدير في `docs/QUALITY-STANDARDS.md`، وطريقة العمل على كل مشهد (جولات متكررة
لا تنتهي بالتصدير قبل الاحترافية القصوى) في `docs/SCENE-WORKFLOW.md`.

## المصادر والتراخيص

- `01*` من مستودع `dnviti/artcraft-skills` — رخصة MIT (`skills/tools/effectcraft-motion/LICENSE.txt`)
- `02*` من مستودع `TerminalSkills/skills` — رخصة Apache-2.0 (`skills/tools/after-effects-automation/LICENSE.txt`)
- `03*` من مستودع `dylantarre/animation-principles` — رخصة MIT (`skills/tools/after-effects-animation-principles/LICENSE.txt`)
- `04*` و`05*` و`00*` من كتابتنا الخاصة لهذا المشروع.

## ملاحظات مهمة

- EffectCraft ما زال Alpha ويتحدث بسرعة؛ المهارات كُتبت على إصدارات 0.17–0.18
  ونحن على 0.26.0، فتأكد من كل أمر قبل الاعتماد عليه حرفيًا: عبر MCP بأداة `command_list`،
  أما الأمر المقابل في CLI (`effectcraft-cli commands --filter ...`) فاسمه **لم يُتحقق منه**
  على 0.26.0، فراجع `effectcraft-cli --help` أولًا.
- التصدير على المعالج فقط بطيء (نحو 2.7 إطار/ثانية عند 720p Draft).
  التصدير النهائي على Colab GPU بـ`--gpu` **مخطط ولم يُجرَّب بعد**؛ حتى يُجرَّب،
  البديل تصدير 1080p محليًا. المسودات والمراجعة تبقى محليًا.
- النص العربي لا يُكتب بطبقات نص EffectCraft حتى نتحقق من تشكيل RTL داخله. يدخل EffectCraft
  مستويات شفافة من Remotion (نص متحرك، طابق تشكيله Pillow في تجربة 2026-12-16)، أو صورًا من Pillow
  للنص الثابت داخل صورة.
- EffectCraft يصدّر الصورة بلا صوت (`--audio off`)؛ الموسيقى والمؤثرات تُمزج عند التجميع في Remotion أو ffmpeg (`docs/SOUND.md`).
