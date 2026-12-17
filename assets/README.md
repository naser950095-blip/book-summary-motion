# سجل العناصر وأدوات المعاينة

الطريقة في `docs/ASSET-SELECTION.md`. هذا الملف مرجع الحقول فقط.

| الملف | ما هو |
|---|---|
| `registry.jsonl` | سجل القرارات: سطر JSON واحد لكل عنصر. يُقرأ قبل أي بحث، ويُكتب بعد كل اختيار |
| `asset_registry.py` | `lookup` و`show` و`validate` (مكتبة بايثون القياسية فقط) |
| `image_candidates.py` | معاينة الصور والقصاصات المرشحة (Pillow) |
| `audio_candidates.py` | صفحة استماع للموسيقى والمؤثرات بعلوّ متساوٍ (ffmpeg وnumpy وPillow) |

الملفات نفسها (صور، صوت، PNG) لا تُحفظ هنا ولا في Git: السجل يحفظ ما يكفي لإعادة بنائها أو تنزيلها.
`registry.jsonl` يُكتب سطرًا لكل قيد، وأي سطر يبدأ بـ`//` يُتجاهل.

## الحقول المشتركة

| الحقل | إلزامي | المعنى |
|---|---|---|
| `id` | نعم | فريد، ويبدأ بنوعه: `icon.clock`، `photo.einstein`، `music.calm-reflective-1`، `sfx.badge-pop` |
| `type` | نعم | `icon`، `photo`، `drawn`، `generated`، `music`، `sfx` |
| `status` | نعم | `approved`، `provisional`، `legacy`، `rejected` (`docs/ASSET-SELECTION.md` §1) |
| `concept` | نعم | المعنى بالعربية: ما يجب أن يقوله العنصر |
| `aliases` | نعم | الكلمات التي سيبحث بها أحد لاحقًا، بالعربية والإنجليزية |
| `chosen` | إلا للمرفوض | المختار بكل ما يعيد بناءه (حسب النوع أدناه) |
| `searched` | لـapproved وprovisional | `{"terms": [...3 على الأقل], "sources": [...], "empty": ["ما لم يجد شيئًا"]}` |
| `candidates` | لـapproved وprovisional | مرشحان على الأقل: `[{"ref": "tabler:hourglass", "score": 14, "why_not": "..."}]` |
| `decided` | نعم | `{"date": "YYYY-MM-DD", "by": "rafat أو agent", "preview": "مسار الورقة أو صفحة الاستماع"}` |
| `used_in` | لا | `[{"book": "...", "scene": "1-2"}]` |
| `reason` | للمرفوض | لماذا رُفض، حتى لا يُقترح مرة أخرى |
| `listened_by` | للصوت approved | من استمع وفي أي يوم: الوكيل لا يسمع |
| `note` | لا | أي شيء يحتاجه من يعيد القرار |

## `chosen` حسب النوع

| النوع | الحقول |
|---|---|
| `icon` | `kind` (اسم ملف PNG، فريد بين الأيقونات)، `source` (`lucide`/`tabler`/`phosphor`/`heroicons`)، `name`، `color` (`#RRGGBB`)، `stroke` (القيمة التي ظهرت في ورقة المعاينة، أو `null` لقيمة المكتبة)، `license` |
| `photo`، `drawn`، `generated` | `source_ref` (الرابط، أو ملف الرسم، أو المولّد ونص الطلب)، `license`، `author` إن وُجد، `no_watermark_or_logo: true` |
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
