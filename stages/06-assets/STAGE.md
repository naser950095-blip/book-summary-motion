# المرحلة 06: العناصر وتحريك الأجزاء

مدخلها ومخرجها ومعيار إنجازها وبوابتها ومكان حفظها في جدول `WORKFLOW.md` §3؛ هذا الملف يقول كيف تُنجز وماذا يُقرأ لها.
قائمة المهارات الإلزامية كانت في `AGENTS.md` §3.2، وخطوات الأدوات في `rules/PIPELINE.md` §4، حتى 2026-12-19.

- **النطاق:** كل فصل، بعد اعتماد أنيماتيكه (البوابة 3).
- **المنفذ:** وكيل بأدوات (`WORKFLOW.md` §6.2). مهمة Gemini web لا تنفذها، وتكتب سطر التسليم (`WORKFLOW.md` §4).
- **اقرأ قبل البدء (إلزامي، ولو لم يسمّها الطلب):** `rules/STYLE-GUIDE.md`، و`stages/06-assets/ASSET-LEVELS.md` §5 (VectorCraft) و§6 (مكتبة الأصول على Drive)، و`skills/core/pillow-asset-factory/SKILL.md`؛ ولتحريك الأجزاء `skills/core/anicraft-part-animation/SKILL.md`.
- **مراجع عند الحاجة:** `stages/06-assets/ASSET-SELECTION.md`، و`stages/06-assets/VISUAL-ASSETS.md`، و`assets/identity/`، و`rules/DESIGN-SYSTEM.md` §2.1، والقالبان `stages/06-assets/identity-card.md` و`stages/06-assets/character-sheet.md`.
- **الجولات:** جولتان على الأقل لكل عنصر ولكل حركة (`rules/ROUNDS.md` §2؛ وجولات P وE وR وF في مهارة AniCraft هي هذه الجولات).
- **مجلد العمل:** `~/bsm/books/<video-id>/` في بيئتك بعد فحصه أول المحادثة (`WORKFLOW.md` §2.1)، ومخرجات هذه المرحلة في `scenes/scene_XX/elements/` و`planes/` داخله، والعنصر المعتمد يُحفظ في `~/bsm/library/` لا في مجلد الكتاب. لا ملف للكتاب خارجه.
- **الأدوات المطلوبة** (تُفحص بنداء فعلي قبل أي عمل، ويُتوقف إن غابت واحدة؛ `WORKFLOW.md` §3.1): VectorCraft عبر MCP، و`tools/vector_rig_check.py`، وAniCraft عبر MCP، و`tools/motion_check.py`، و`tools/asset_registry.py`، و`tools/icons/` (Node) لأيقونات المكتبات.
- **ملفات الإثبات** (في جدول الأدوات عند التسليم): لكل رسم: `.vectorcraft` وSVG وتقرير `vector_rig_check.py`؛ ولكل حركة: `.anicraft` وتقرير `motion_check.py` ولوحتاه؛ ولكل أيقونة: ورقة معاينة `find_icons.js`؛ وناتج `asset_registry.py validate`.

## 1. الخطوات

1. من بطاقات مشاهد الفصل §4، وأصلها قائمة «العناصر» في وصف المشاهد المعتمد (المرحلة 01): كل عنصر بمستواه
   (`stages/06-assets/ASSET-LEVELS.md` §1) ومصدره المبدئي وسطر حاجته.
   **المصدر المبدئي يُؤكَّد بالبحث هنا.** إن غيّره البحث (أيقونة مكتبة تكفي ما ظُن أنه يحتاج رسمًا مخصصًا، أو العكس)، يُكتب التحويل
   بسببه في ملف الحالة، قسم «قرارات العناصر» (`stages/00-setup/state-template.md`). والداعم لا يتحول إلى رسم مخصص أبدًا:
   إن لم يوجد يُحذف أو يُستبدل بنص (`ASSET-LEVELS.md` §4). وعنصر هوية جديد أو متغير لم يُعتمد في البوابة 1 يُعرض على رافت قبل رسمه.
2. **السجل أولًا**: `tools/asset_registry.py lookup`. عنصر معتمد يُنسخ قيده ويُنسخ ملفه من `BSM-library/` وتُطابق بصمته (`stages/06-assets/ASSET-LEVELS.md` §6.4).
3. غير الموجود يُختار بطريقة `stages/06-assets/ASSET-SELECTION.md`: مرشحون من مصادر متعددة، ومعاينة فعلية، وقرار مكتوب في السجل.
4. **الرسم المخصص بأجزاء**: VectorCraft عبر MCP، ثم `tools/vector_rig_check.py --split`، ثم AniCraft عبر MCP، ثم تسلسل PNG شفاف في
   `scenes/scene_XX/planes/`، ثم `tools/motion_check.py` (`stages/06-assets/ASSET-LEVELS.md` §5، ومهارة AniCraft).
5. **المعتمد** يُحفظ في `BSM-library/<النوع>/<الموضوع>/<registry-id>/v<N>/` بملفاته الثلاثة، وحركته المعتمدة في `motions/`، ويُقيد في
   `assets/registry.jsonl`، ويمر `tools/asset_registry.py validate` (`stages/06-assets/ASSET-LEVELS.md` §6.5). غير المعتمد يبقى في `scenes/scene_XX/elements/`.

## 2. قائمة الفحص

- [ ] كل عنصر في بطاقات الفصل له قيد في السجل وحالته، والمعتمد منها في المكتبة ببصمة مطابقة.
- [ ] كل رسم بأجزاء مر بـ`vector_rig_check.py --split`، وكل حركة بـ`motion_check.py` بلا فشل.
- [ ] `asset_registry.py validate` بلا مشاكل.
- [ ] كل عنصر بلغة أشكال `flat-v1` وألوان لوحة الكتاب، ومعروض على السطحين الداكن والفاتح بحجمه في الإطار.
