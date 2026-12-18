# سجل العناصر وأدوات المعاينة

الطريقة في `docs/ASSET-SELECTION.md`. هذا الملف مرجع الحقول فقط.

| الملف | ما هو |
|---|---|
| `registry.jsonl` | سجل القرارات: سطر JSON واحد لكل عنصر. يُقرأ قبل أي بحث، ويُكتب بعد كل اختيار |
| `asset_registry.py` | `lookup` و`show` و`validate` (مكتبة بايثون القياسية فقط) |
| `image_candidates.py` | معاينة الصور والقصاصات المرشحة (Pillow) |
| `audio_candidates.py` | صفحة استماع للموسيقى والمؤثرات بعلوّ متساوٍ (ffmpeg وnumpy وPillow) |
| `vector_rig_check.py` | فحص العنصر المخصص من VectorCraft قبل التحريك: الأجزاء والمحاور التشريحية (يرفض المحاور المتماثلة الموضع أو الخارجة عن جزئها) والألوان والسُّمك، ولوحة أوضاع وPNG لكل جزء، و`--split` يقسّمه إلى ملف SVG نظيف لكل جزء لـAniCraft، ويحذّر من مفصل لا يقع داخل الجزأين، و`--walk` من جذر ليس الورك (`docs/ASSET-LEVELS.md` §5.3 و§5.4.1) |
| `motion_check.py` | فحص تسلسل PNG الخارج من AniCraft قبل EffectCraft (Pillow): التجمد، وقفزة الحلقة، وفجوة الألفا عند المفاصل، وانزلاق القدم ونقاط الورك في المشي (`--walk`)، ولوحتا onion والمفاتيح. التسلسل والمخرجات خارج المستودع (`skills/core/anicraft-part-animation/SKILL.md` §8) |
| `text_clarity_check.py` | فحص حدّة النص بعد المؤثرات (Pillow وnumpy): يقارن إطارًا بالمؤثرات بالإطار نفسه بدون مؤثرات النص، ويقيس الحدة والهالة بين الحروف ونمو صندوق الحبر، ضد حدود `docs/DESIGN-SYSTEM.md` §4. الإطارات والمخرجات خارج المستودع (`skills/core/pillow-frame-qa/SKILL.md` §4.1) |
| `identity/` | بطاقة لكل عنصر هوية (`docs/ASSET-LEVELS.md` §6.4) |

الملفات نفسها (صور، صوت، PNG) لا تُحفظ هنا ولا في Git: السجل يحفظ ما يكفي لإعادة بنائها أو تنزيلها.
`registry.jsonl` يُكتب سطرًا لكل قيد، وأي سطر يبدأ بـ`//` يُتجاهل.

## الحقول المشتركة

| الحقل | إلزامي | المعنى |
|---|---|---|
| `id` | نعم | فريد، ويبدأ بنوعه: `icon.clock`، `photo.einstein`، `music.calm-reflective-1`، `sfx.badge-pop` |
| `type` | نعم | `icon`، `photo`، `drawn`، `generated`، `music`، `sfx` |
| `status` | نعم | `approved`، `provisional`، `legacy`، `rejected` (`docs/ASSET-SELECTION.md` §1) |
| `level` | للعناصر البصرية approved وprovisional | `identity`، `key`، `supporting`، `ambient` (`docs/ASSET-LEVELS.md` §1.1). القيود القديمة legacy بلا مستوى حتى تُقارن |
| `scope` | لـ`identity` | `series` أو `book` (`docs/ASSET-LEVELS.md` §1.2). غيرها نطاقه المشهد ضمنًا |
| `concept` | نعم | المعنى بالعربية: ما يجب أن يقوله العنصر |
| `aliases` | نعم | وسوم البحث: الكلمات التي سيبحث بها أحد لاحقًا، بالعربية والإنجليزية |
| `category`، `topic`، `style` | لكل عنصر في R2 | النوع والموضوع (مجلدا R2) والأسلوب (`docs/ASSET-LEVELS.md` §6.2 و§6.3). `lookup` يبحث فيها أيضًا |
| `chosen` | إلا للمرفوض | المختار بكل ما يعيد بناءه (حسب النوع أدناه) |
| `searched` | لـapproved وprovisional | `{"terms": [...3 على الأقل], "sources": [...], "empty": ["ما لم يجد شيئًا"]}` |
| `candidates` | لـapproved وprovisional | مرشحان على الأقل: `[{"ref": "tabler:hourglass", "score": 14, "why_not": "..."}]` |
| `decided` | نعم | `{"date": "YYYY-MM-DD", "by": "rafat أو agent", "preview": "مسار الورقة أو صفحة الاستماع"}` |
| `used_in` | لا | `[{"book": "...", "scene": "1-2"}]` |
| `reason` | للمرفوض | لماذا رُفض، حتى لا يُقترح مرة أخرى |
| `listened_by` | للصوت approved | من استمع وفي أي يوم: الوكيل لا يسمع |
| `motions` | لا، ولـ`drawn` فقط | حركات العنصر من AniCraft: الاسم، و`kind` (`idle`/`gesture`/`walk`)، و`rig` (`parenting`/`armature`)، والإطارات والمفاتيح لكل جزء والحالة؛ وللمشي `stride_px` و`frames_per_step` و`travel_px_per_frame` و`contacts`، وللمعتمدة `file` (مفتاح `.anicraft` في R2: `<chosen.master>motions/<name>.anicraft`) و`sha256` (`docs/ASSET-LEVELS.md` §5.7). `validate` يفحصها |
| `note` | لا | أي شيء يحتاجه من يعيد القرار |

## `chosen` حسب النوع

| النوع | الحقول |
|---|---|
| `icon` | `kind` (اسم ملف PNG، فريد بين الأيقونات)، `source` (`lucide`/`tabler`/`phosphor`/`heroicons`)، `name`، `color` (`#RRGGBB`)، `stroke` (القيمة التي ظهرت في ورقة المعاينة، أو `null` لقيمة المكتبة)، `license` |
| `photo`، `drawn`، `generated` | `source_ref` (الرابط، أو ملف الرسم، أو المولّد ونص الطلب)، `license`، `author` إن وُجد، `no_watermark_or_logo: true` |
| `drawn` من VectorCraft، معتمد (في R2) | فوق ما سبق: `master` (مفتاح مجلد الإصدار في الحاوية كما هو: `<category>/<topic>/<id>/<version>/`؛ لا رابط ولا اسم حاوية ولا رمز ولا رابط موقّع، `docs/ASSET-LEVELS.md` §6.5)، و`version` (`v1`)، و`sha256` (بصمة SVG المعتمد من `rig.json`)، و`parts` (أسماء الأجزاء، `[]` للثابت)، و`colors` (`#RRGGBB`). وإن بدأ من أيقونة مكتبة: `based_on` (`tabler:scale`) ورخصتها في `license` |
| أي عنصر `identity` | فوق ما سبق: `category: identity`، و`card` (`assets/identity/<id>.md`، ويجب أن يوجد) |
| `music`، `sfx` | `title`، `library`، `url`، `license`، `license_proof` (أين حُفظ إثبات الرخصة خارج المستودع)، `ai_generated: false`، `attribution_required` و`attribution` (النص كما هو)، ولـ`music`: `vocals: false` |

## أمثلة

```json
{"id": "icon.deadline", "type": "icon", "status": "approved", "concept": "الوقت ينفد", "aliases": ["deadline", "hourglass", "مهلة"], "chosen": {"kind": "deadline", "source": "tabler", "name": "hourglass-high", "color": "#E84A7F", "stroke": 2, "license": "MIT"}, "searched": {"terms": ["time", "deadline", "hourglass", "timer"], "sources": ["lucide", "tabler", "phosphor", "heroicons"], "empty": ["heroicons: hourglass"]}, "candidates": [{"ref": "lucide:hourglass", "why_not": "رمل غير ظاهر في نصف الحجم"}, {"ref": "phosphor:timer", "why_not": "ساعة إيقاف: تقول قياس الوقت لا نفاده"}], "decided": {"date": "2026-12-20", "by": "rafat", "preview": "icons/candidates/time-deadline-hourglass/sheet.png"}, "used_in": [{"book": "...", "scene": "2-1"}]}
{"id": "sfx.badge-pop", "type": "sfx", "status": "provisional", "concept": "ظهور شارة", "aliases": ["pop", "badge", "شارة"], "chosen": {"title": "...", "library": "...", "url": "...", "license": "...", "license_proof": "...", "ai_generated": false}, "searched": {"terms": ["pop", "bubble", "click soft"], "sources": ["المكتبة المعتمدة"]}, "candidates": [{"ref": "...", "why_not": "هجوم حاد"}, {"ref": "...", "why_not": "أسطع من بقية المؤثرات بأوكتافين"}], "decided": {"date": "2026-12-20", "by": "agent", "preview": "..."}}
```

القيد الثاني provisional حتى يُكتب `listened_by`. والأمثلة للتوضيح وليست قيودًا في السجل.

## تغيير قرار

يبقى `id` كما هو، ويُضاف المختار القديم إلى `candidates` بسبب خسارته، ويُحدَّث `chosen` و`decided`.
ثم `python3 assets/asset_registry.py validate`، ولأيقونة: `node icons/build_icons.js`.

مثال عنصر هوية مرسوم بأجزاء (للتوضيح فقط):

```json
{"id": "drawn.hero-scale", "type": "drawn", "status": "approved", "level": "identity", "scope": "book", "category": "identity", "topic": "emotions", "style": "<اسم أسلوب السلسلة>", "concept": "الموازنة بين القيم", "aliases": ["ميزان", "scale", "balance"], "chosen": {"source_ref": "VectorCraft، من الصفر", "license": "own", "no_watermark_or_logo": true, "master": "identity/emotions/drawn.hero-scale/v1/", "version": "v1", "sha256": "<64 حرفًا من rig.json>", "parts": ["base", "beam", "pan-left", "pan-right"], "colors": ["#1C1421", "#F6C927"], "card": "assets/identity/drawn.hero-scale.md"}, "searched": {"terms": ["scale", "balance", "justice", "ميزان"], "sources": ["lucide", "tabler", "phosphor", "heroicons"], "empty": []}, "candidates": [{"ref": "tabler:scale", "why_not": "العاتق والكفتان شكل واحد: لا يميل من داخله"}, {"ref": "lucide:scale", "why_not": "مثله، وأرفع من خط السلسلة عند 900px"}], "decided": {"date": "...", "by": "rafat", "preview": "rig-sheet.png من أداة الفحص"}, "used_in": [{"book": "...", "scene": "2-1"}]}
```
