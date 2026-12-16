# دليل مهارات إنتاج ملخصات الكتب والفيديوهات الشارحة بالكود (Book Summary & Explainer Video Skills)

تجمع هذه الحزمة ملفات المهارات (`SKILL.md`) المصممة لوكلاء البرمجة بالذكاء الاصطناعي (Claude Code, Gemini CLI, Codex, Cursor, أو خطوط الإنتاج المخصصة مثل HTML/SVG + Playwright و HyperFrames و Remotion) لإنتاج فيديوهات ملخصات الكتب والشروحات البصرية بالكود بالكامل.

## 1. المهارة الأساسية المخصصة لأسلوب Antidote

- **`01-antidote-explainer-video.SKILL.md`**: المهارة المستخرجة من تحليل فيديو *Essentialism* لقناة **Antidote**. تحدد البنية السردية ذات الفصول، الخريطة المكانية الدائرية (`SpatialHubRing`)، الأسطح اللونية الأربعة المتبدلة، تقنية تعتيم الخلفية للتركيز النصي (`DimBehindScrim`)، المكونات البرمجية التسعة، ساعة الإيقاع البصري (`2.5s-4.5s`)، وقواعد التعريب الكامل (`RTL`).

## 2. حزمة مهارات HyperFrames الرسمية (HTML إلى MP4 بدون React)

المستودع الرسمي: `https://github.com/heygen-com/hyperframes` (رخصة Apache-2.0)
أمر التثبيت المباشر في المشاريع: `npx skills add heygen-com/hyperframes`

- **`02-hyperframes-core.SKILL.md`**: العقد البرمجي الأساسي لتحويل HTML/CSS/SVG/GSAP إلى فيديو MP4 حتمي (Deterministic frame-by-frame timeline seeking).
- **`03-hyperframes-cli.SKILL.md`**: دليل أوامر سطر الأوامر (`init`, `lint`, `check --json` لفحص التباين والتخطيط والجمود البصري، `snapshot`، وتحرير الخط الزمني، والتصدير `render`).
- **`04-hyperframes-registry.SKILL.md`**: البحث في مكتبة تضم ~450 قالباً ومكوناً حركياً مفتوح المصدر (انتقالات، حركات كاميرا، نصوص حركية، رسوم بيانية).
- **`05-hyperframes-media-use.SKILL.md`**: توليد الصوت والمؤثرات والموسيقى ومزامنة النصوص مع الكلمات محلياً مجاناً عبر `Kokoro TTS` و `Parakeet / Whisper` أو سحابياً.
- **`06-hyperframes-explainer-and-motion-ref.md`**: المرجع الهندسي المدمج من HyperFrames لبناء الفيديوهات الشارحة (`explainer.md`)، وضبط الهوية البصرية (`look.md`)، وفيزياء الحركة والتمويه الحركي (`motion.md`).
- **`07-hyperframes-reverse-any-video.SKILL.md`**: تفكيك أي فيديو مرجعي إطاراً بإطار (`measure cuts`, `measure frames`, `diff`) وإعادة بنائه كمشروع كود قابل للتعديل.
- **`08-hyperframes-style-sampling.SKILL.md`**: إنتاج حلقات جديدة على غرار قوالب الشروحات المعتمدة (Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Explainer).
- **`09-hyperframes-vox-explainer.SKILL.md`**: مهارة مجتمع HyperFrames الرسمية (`heygen-com/hyperframes-community-skills`) لتحويل الوثائق والكتب إلى فيديو كولاج شارح مع فحص لوحة اللقطات (`Contact Sheet`) وبوابات جودة رقمية صارمة.

## 3. مهارات مفتوحة المصدر لأنماط ملخصات الكتب والأنيميشن الشارح

- **`10-video-explainer-pipeline.SKILL.md`** (`petergyang/video-explainer`): خط إنتاج متكامل يحول أي موضوع أو مقال أو ملخص إلى فيديو شارح (أسلوب Illustrated أو Motion) مبني فوق HyperFrames مع 10 فحوصات جودة آلية.
- **`11-kurzgesagt-flat-vector.SKILL.md`** (`artemnovitckii/claude-animation-skills`): أسلوب الرسوم المتجهة المسطحة (Flat-Vector) على غرار Kurzgesagt باستخدام GSAP + HyperFrames.
- **`12-dan-koe-minimal-line-art.SKILL.md`** (`artemnovitckii/claude-animation-skills`): أسلوب الرسوم الخطية البسيطة (أبيض وأسود عالي التباين) المثالي لشرح الأفكار الفلسفية والعادات وملخصات تطوير الذات على غرار Dan Koe.
- **`13-stick-figure-narrated-explainer.SKILL.md`** (`artemnovitckii/claude-animation-skills`): إنتاج فيديو شارح كامل بشخصيات كرتونية مبسطة مع تعليق صوتي آلي ومزامنة كلمة بكلمة وحركة كاميرا مستمرة.
- **`14-reference-to-motion.SKILL.md`** (`charlie947/motion-graphics-skills`): فصل مرجع الحركة والإيقاع (MOVES) عن مرجع الألوان والخطوط (LOOK) لتحويل أي فيديو يعجبك إلى موجه مشاهد برمجي دقيق بالتوقيت.
- **`15-educational-video-creator-remotion.SKILL.md`** (`skindhu/skind-skills`): خط إنتاج من 6 مراحل لبناء الفيديوهات التعليمية الطويلة عبر React/Remotion (كتابة السكربت -> القصة المصورة -> مكونات SVG -> مزامنة الصوت وإعادة بناء الخط الزمني آلياً -> فحص الجودة).
- **`16-remotion-best-practices.SKILL.md`** (`remotion-dev/skills`): المهارة الرسمية لأفضل ممارسات إطار عمل Remotion.

## كيف تدمج هذه المهارات معاً عملياً؟

1. **التصميم والأسلوب السردي:** حمّل `01-antidote-explainer-video.SKILL.md` (أو `12-dan-koe` / `09-vox-explainer` حسب السلسلة) لضبط هيكل الفصول، الألوان، الكاميرا، وقواعد العربية `RTL`.
2. **محرك الرندر والتحقق (اختر مساراً واحداً):**
   - **مسار HTML/GSAP المباشر (الأخف والأسرع على Linux):** حمّل `02-hyperframes-core` + `03-hyperframes-cli` + `05-hyperframes-media-use`.
   - **مسار React/TypeScript:** حمّل `15-educational-video-creator-remotion` + `16-remotion-best-practices`.
