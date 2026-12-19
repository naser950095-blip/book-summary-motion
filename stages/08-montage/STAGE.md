# المرحلة 08: مونتاج EffectCraft

مدخلها ومخرجها ومعيار إنجازها وبوابتها ومكان حفظها في جدول `WORKFLOW.md` §3؛ هذا الملف يقول كيف تُنجز وماذا يُقرأ لها.
قائمة المهارات الإلزامية كانت في `AGENTS.md` §3.2، وخطوات الأدوات في `rules/PIPELINE.md` §4، حتى 2026-12-19.

- **النطاق:** كل مشهد، بعد اعتماد أنيماتيك فصله.
- **المنفذ:** مهمة Gemini web في وضع Task إن نجح `tools/tools_check.py --stage 08` في بيئتها (`WORKFLOW.md` §6.1)، وإلا الوكيل بأدوات (§6.2). إن فشلت أداة يتوقف ويكتب سطر التسليم (`WORKFLOW.md` §4)، ولا بديل محليًا.
- **اقرأ قبل البدء (إلزامي، ولو لم يسمّها الطلب):** `rules/STYLE-GUIDE.md`، و`skills/core/book-summary-25d-playbook/SKILL.md`، و`skills/core/effectcraft-handoff/SKILL.md`، و`skills/core/pillow-frame-qa/SKILL.md`، و`rules/DESIGN-SYSTEM.md` §4، وبطاقة المشهد.
- **مراجع عند الحاجة:** `skills/tools/effectcraft-motion/SKILL.md` للأوامر، و`rules/VISUAL-EDITING.md`، و`rules/QUALITY-STANDARDS.md` §2–§4.
- **الجولات:** جولتان على الأقل (`rules/ROUNDS.md` §2)، ولقطة كل إيقاع وكل انتقال في كل جولة.
- **مراجعة المشاهد** في كل جولة (`rules/ROUNDS.md` §1.1، و`WORKFLOW.md` §3.1 حد 7): ينظر إلى لقطة كل إيقاع وانتقال والمسودة، ويقارنها بالأنيماتيك المعتمد وإطار الأسلوب والمرجع، ويكتب ملاحظاته في `review/round-<n>/viewer-notes.md` ويصلحها حتى لا يجد ما يُصلح. أدوات القياس لازمة ولا تكفي.
- **مجلد العمل:** `~/bsm/books/<video-id>/` في بيئتك بعد فحصه أول المحادثة (`WORKFLOW.md` §2.1)، ومخرجات هذه المرحلة في `scenes/scene_XX/drafts/` و`qa/` داخله. لا ملف للكتاب خارجه.
- **الأدوات المطلوبة** (تُفحص بنداء فعلي قبل أي عمل، ويُتوقف إن غابت واحدة؛ `WORKFLOW.md` §3.1): EffectCraft عبر MCP، بأوامر يكتبها النموذج (`WORKFLOW.md` §3.1 حد 5)، و`tools/text_clarity_check.py`.
- **ملفات الإثبات** (في جدول الأدوات عند التسليم): مشروع EffectCraft `.ecproj` وسجل نداءاته، ولقطات `render_frame` لكل إيقاع وانتقال، وتقرير `text_clarity_check.py`، والمسودة، في `scenes/scene_XX/drafts/`.

## 1. الخطوات

1. **EffectCraft عبر MCP**: يستورد أصول Pillow ومستويات Remotion وتسلسلات AniCraft، ويرتبها بقيم z، ويضيف الكاميرا والضوء والتشطيب
   (`skills/core/effectcraft-handoff/SKILL.md`، و`skills/core/book-summary-25d-playbook/SKILL.md`).
2. **المسودة 720p** محليًا إلى `drafts/`، و`render_frame` لكل إيقاع وكل انتقال، وكل نص عليه مؤثر يُفحص بـ`tools/text_clarity_check.py`.
3. **البوابة 4**: تُعرض المسودة ولوحة لقطاتها بجانب أقرب إطار أسلوب، ونتائج الفحص، على رافت. لا تصدير نهائي للمشهد قبل موافقته
   (`rules/QUALITY-STANDARDS.md` §5). بعدها الماستر إلى `renders/`.

## 2. قائمة الفحص

- [ ] جولات مراجعة المشاهد موجودة: لكل مخرج `review/round-<n>/` بلقطاته و`viewer-notes.md`، وآخر جولة لم تجد ما يُصلح، وصورة قبل وبعد للمخرج المرئي (`rules/ROUNDS.md` §1.1). نجاح أدوات القياس وحده لا يكفي.
- [ ] `rules/QUALITY-STANDARDS.md` §2–§4 بلا فشل، وحدود وضوح النص (`rules/DESIGN-SYSTEM.md` §4) مقيسة.
- [ ] الإيقاعات مطابقة للأنيماتيك المعتمد، وكل فرق أكثر من 0.5 ث مكتوب السبب في البطاقة.
- [ ] رافت وافق على المسودة، والموافقة في ملف الحالة بتاريخها.
