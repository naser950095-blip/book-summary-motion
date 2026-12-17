# بطاقات عناصر الهوية

بطاقة واحدة لكل عنصر هوية (`level: identity` في `assets/registry.jsonl`)، باسم `<registry-id>.md`،
من القالب `docs/templates/identity-card.md`. الطريقة كلها في `docs/ASSET-LEVELS.md` §6.

- الملفات نفسها (`.vectorcraft`، SVG، PNG، `rig.json`) خارج المستودع، في مكتبة السلسلة
  `series-library/identity/<registry-id>/v<N>/`. هنا البطاقات فقط.
- قبل استخدام العنصر: البطاقة، ثم القيد، ثم مطابقة بصمة SVG بـ`chosen.sha256`.
- لا يُعدَّل عنصر معتمد في مكانه: إصدار جديد بسبب مكتوب في البطاقة، يعتمده رافت.

لا بطاقات بعد: أول عنصر هوية يُنشأ مع أول استعارة بطلة تُرسم بأجزاء.
