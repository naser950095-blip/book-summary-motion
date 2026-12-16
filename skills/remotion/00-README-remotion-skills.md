# دليل مهارات Remotion

Remotion إحدى الأدوات الثلاث في خط الإنتاج، تعمل مع Pillow وEffectCraft معًا،
كل أداة بأقصى ما عندها (`docs/PIPELINE.md`). دور Remotion: **خط الزمن المكتوب بالكود**:
التايبوغرافي العربي المتحرك، الأرقام والعدّادات والرسوم البيانية، القوالب المبنية من البيانات،
الانتقالات المسطحة، المسودات السريعة، مستويات العمق الشفافة لـEffectCraft، وتجميع الفيديو الطويل.

| الملف | متى يُقرأ |
|---|---|
| `skills/core/remotion-arabic-motion/SKILL.md` | قبل أي نص عربي متحرك أو رقم أو عدّاد أو قالب متكرر، وقبل تصدير أي مستوى لـEffectCraft |
| `skills/tools/remotion-best-practices/SKILL.md` | قواعد Remotion العامة من مستودعه الرسمي `remotion-dev/skills` (نسخة الموجّه فقط، بلا ملفاته الفرعية) |

`01-remotion-arabic-motion` من كتابة المشروع (2026-12-16)، وكُتبت من تجربة فعلية على Remotion 4.0.550
مع Chromium 158: التشكيل العربي طابق Pillow مع libraqm، والمستويات الشفافة صُدّرت بقناة ألفا حقيقية.
كل بند موسوم **verified** (جُرّب) أو **practice** (من التوثيق، لم يُجرَّب هنا).

مشروع Remotion وكود المشاهد يبقيان خارج المستودع (قرار رافت). لتثبيت مهارات Remotion الرسمية كاملة
في بيئة العمل: `npx skills add remotion-dev/skills`.

اقرأ معها: `docs/DESIGN-SYSTEM.md` §2 (المنحنيات تُكتب مباشرة بـ`Easing.bezier`)، `docs/ARABIC-TYPOGRAPHY.md`،
و`skills/core/effectcraft-handoff/SKILL.md` لتسليم المستويات.
