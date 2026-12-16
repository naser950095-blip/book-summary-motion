# Effect Skills — دليل المجلد

مهارات مختارة بعناية لمحتوانا: ملخصات كتب عربية بموشن جرافيك مسطّح (أسلوب Antidote)،
نص حركي وبطاقات وشخصية، ومرحلة تشطيب 2.5D بكاميرا ومؤثرات في EffectCraft.
جُمعت ورُوجعت في 2026-12-16. لم نأخذ كل ما وُجد؛ استبعدنا المكرر والقديم
وما يحمل سكربتات غير موثوقة.

## الملفات

| الملف | ما هو | متى يُستخدم |
|---|---|---|
| `01-effectcraft-motion.SKILL.md` | تشغيل EffectCraft عبر MCP أو CLI: تركيبات، طبقات، كي فريمز، مؤثرات، كاميرا 3D، تصدير | المهارة الأساسية لبناء أي مشهد في EffectCraft |
| `01a-effectcraft-command-catalog.md` | فهرس أوامر EffectCraft حسب المجال | عند البحث عن أمر أو باراميتر محدد |
| `01b-effectcraft-recipes.md` | وصفات جاهزة: بطاقة عنوان، نص حركي، توهج، تصدير بشفافية | كنقطة بداية سريعة لمشهد جديد |
| `02-after-effects-automation.SKILL.md` | أتمتة After Effects: تعبيرات Expressions وExtendScript وaerender وقوالب MOGRT | التعبيرات تنتقل كما هي تقريبًا إلى EffectCraft (نفس محرك جافاسكربت)، ومفيد إن عملنا على AE نفسه لاحقًا |
| `03-after-effects-animation-principles.SKILL.md` | مبادئ ديزني الاثنا عشر مطبقة على الموشن: توقّع، تجاوز وارتداد، متابعة، إيقاع | لرفع جودة الحركة نفسها في أي أداة |
| `04-book-summary-25d-playbook.SKILL.md` | دليلنا الخاص المكتوب من تجربة المشهد الأول الفعلية | اقرأه أولًا قبل أي مشهد ملخص كتاب جديد |

## المصادر والتراخيص

- `01*` من مستودع `dnviti/artcraft-skills` — رخصة MIT (`LICENSE-effectcraft-motion-MIT.txt`)
- `02*` من مستودع `TerminalSkills/skills` — رخصة Apache-2.0 (`LICENSE-after-effects-automation-Apache-2.0.txt`)
- `03*` من مستودع `dylantarre/animation-principles` — رخصة MIT (`LICENSE-animation-principles-MIT.txt`)
- `04*` و`00*` من كتابتنا الخاصة لهذا المشروع.

## ملاحظات مهمة

- EffectCraft ما زال Alpha ويتحدث بسرعة؛ المهارات كُتبت على إصدارات 0.17–0.18
  ونحن على 0.26.0، فتأكد من الأوامر بـ`effectcraft-cli commands --filter ...`
  قبل الاعتماد عليها حرفيًا.
- التصدير على المعالج فقط بطيء (نحو 2.7 إطار/ثانية عند 720p Draft).
  عند توفر وحدات GPU عبر Colab CLI نصدّر المشاهد النهائية هناك بـ`--gpu`،
  وتبقى المسودات والمراجعة محليًا.
- النص العربي يبقى طبقات PNG شفافة جاهزة من خط إنتاجنا حتى نتحقق من
  تشكيل RTL داخل EffectCraft نفسه.
