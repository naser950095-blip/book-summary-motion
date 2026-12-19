# المرحلة 07: طبقات Pillow ونصوص Remotion

مدخلها ومخرجها ومعيار إنجازها وبوابتها ومكان حفظها في جدول `WORKFLOW.md` §3؛ هذا الملف يقول كيف تُنجز وماذا يُقرأ لها.
قائمة المهارات الإلزامية كانت في `AGENTS.md` §3.2، وخطوات الأدوات في `rules/PIPELINE.md` §4، حتى 2026-12-19.

- **النطاق:** كل مشهد.
- **المنفذ:** مهمة Gemini web في وضع Task إن نجح `tools/tools_check.py --stage 07` في بيئتها (`WORKFLOW.md` §6.1)، وإلا الوكيل بأدوات (§6.2). إن فشلت أداة يتوقف ويكتب سطر التسليم (`WORKFLOW.md` §4)، ولا بديل محليًا.
- **اقرأ قبل البدء (إلزامي، ولو لم يسمّها الطلب):** `skills/core/pillow-asset-factory/SKILL.md`، و`skills/core/remotion-arabic-motion/SKILL.md`، و`skills/core/pillow-frame-qa/SKILL.md`، و`rules/DESIGN-SYSTEM.md` §4 (حدود وضوح النص)، وبطاقة المشهد.
- **مراجع عند الحاجة:** `rules/ARABIC-TYPOGRAPHY.md`، و`skills/tools/remotion-best-practices/SKILL.md`، و`rules/PIPELINE.md` §3 و§5، ومثال البيان `stages/07-layers-text/layer-manifest.example.json`.
- **الجولات:** جولتان على الأقل (`rules/ROUNDS.md` §2).
- **مجلد العمل:** `~/bsm/books/<video-id>/` في بيئتك بعد فحصه أول المحادثة (`WORKFLOW.md` §2.1)، ومخرجات هذه المرحلة في `scenes/scene_XX/plates/` و`planes/` و`qa/` داخله. لا ملف للكتاب خارجه.
- **الأدوات المطلوبة** (تُفحص بنداء فعلي قبل أي عمل، ويُتوقف إن غابت واحدة؛ `WORKFLOW.md` §3.1): Pillow مع libraqm والخطين المقفلين، وRemotion، وفحوص `skills/core/pillow-frame-qa/SKILL.md`.
- **ملفات الإثبات** (في جدول الأدوات عند التسليم): سكربت Pillow للوحات، ومصدر تركيبة Remotion، وإطارات `npx remotion still`، وتقارير الفحص في `qa/`.

## 1. الخطوات

1. **Pillow**: يصنع الأصول الثابتة ويكتب بيان الطبقات `scenes/scene_XX/manifest.json` على مثال `stages/07-layers-text/layer-manifest.example.json`.
2. **Remotion**: يقرأ البيان نفسه، ويصنع النص المتحرك والعدّادات، ويصدّر مستويات العمق الشفافة إلى `planes/`، ومسودة 2D سريعة للتوقيت.
   المستويات النهائية تُبنى من تركيبة أنيماتيك الفصل نفسها بعد استبدال العناصر المؤقتة، فلا يُعاد حساب التوقيت (`stages/05-animatic/STAGE.md` §4).
3. **فحص Pillow** على مسودة Remotion: تباين النص، وزمن القراءة، والأرقام، ومطابقة التشكيل، وتقاريره في `qa/`.

## 2. قائمة الفحص

- [ ] كل سطر من بطاقة المشهد §2 بنصه المعتمد ورمز حجمه وزمن ثباته من لحظة اكتماله.
- [ ] فحوص `skills/core/pillow-frame-qa/SKILL.md` §3–§8 بلا فشل، وتقاريرها في `qa/`.
- [ ] المستويات بألفا مستقيمة وبأسماء البيان، والتوقيت مطابق للأنيماتيك المعتمد (فرق ≤ 0.5 ث مكتوب السبب).
