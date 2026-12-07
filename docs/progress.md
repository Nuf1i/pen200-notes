# تقدّم موديول 18 والسيناريوهات

قائمة حيّة: ما نُشر على `index.html` مقابل ما بقي. حدّث هذا الملف بعد كل نشر أو قراءة جديدة من البوابة.

الموقع: [nuf1i.github.io/pen200-notes](https://nuf1i.github.io/pen200-notes/)  
الريبو: `Nuf1i/pen200-notes` · الفرع `main` (دفع مباشر، بلا PR)

---

## تم · منشور على الموقع

### موديول 18 — الملاحظات

- [x] **18.1 كامل** (18.1.1–18.1.3) من نص البوابة الرسمي  
  - الكومِت: [`3c6ced1`](https://github.com/Nuf1i/pen200-notes/commit/3c6ced162be6bdbe7da5c1aaf69fd8b6f541e2b1)  
  - الروابط: [#m18-g1](https://nuf1i.github.io/pen200-notes/#m18-g1) · [#m18-g1-1](https://nuf1i.github.io/pen200-notes/#m18-g1-1) · [#m18-g1-2](https://nuf1i.github.io/pen200-notes/#m18-g1-2) · [#m18-g1-3](https://nuf1i.github.io/pen200-notes/#m18-g1-3)

- [x] **18.2 كامل** (18.2.1–18.2.2) من نص البوابة الرسمي  
  - الكومِت: [`96d4be8`](https://github.com/Nuf1i/pen200-notes/commit/96d4be81dbcf3aab8cc8b74d2f55b7c2b5536161)  
  - الروابط: [#m18-g2](https://nuf1i.github.io/pen200-notes/#m18-g2) · [#m18-g2-1](https://nuf1i.github.io/pen200-notes/#m18-g2-1) · [#m18-g2-2](https://nuf1i.github.io/pen200-notes/#m18-g2-2)

- [x] **18.3 (مادة cron والملفات القابلة للكتابة)** — من جلسات المذاكرة، قبل قراءة البوابة  
  - الكومِتات: [`c84317e`](https://github.com/Nuf1i/pen200-notes/commit/c84317ecc9cf71fee132bac19e97800b11674563) · توسيع نظام الـ UID داخل القسم: [`c4ce8c9`](https://github.com/Nuf1i/pen200-notes/commit/c4ce8c9fd9556ff78637b1e6cbb301c58b82f1d7)  
  - الرابط: [#m18-g3](https://nuf1i.github.io/pen200-notes/#m18-g3)  
  - يشمل: الكتابة مقابل الملكية، cron + pspy، `/etc/passwd` القابل للكتابة (UID 0 والـ salt)، مثال المجلد مقابل الملف، PATH hijacking.  
  - **لم يُراجع بعد مقابل درس 18.3.2 الرسمي.**

- [x] **18.4.1 SUID + capabilities** — من جلسات المذاكرة، مع توسيع لاحق لقسم القدرات  
  - الكومِتات: [`bf1c700`](https://github.com/Nuf1i/pen200-notes/commit/bf1c700391023837178cc664c0f14f324484184b) · توسيع capabilities: [`73a5069`](https://github.com/Nuf1i/pen200-notes/commit/73a5069ee0e9017ff57519e70a452d5027fcc125)  
  - الروابط: [#m18-g4](https://nuf1i.github.io/pen200-notes/#m18-g4) · [#m18-g4-cap](https://nuf1i.github.io/pen200-notes/#m18-g4-cap)  
  - ملاحظة: يوجد على الصفحة أيضاً مختصر لـ `sudo -l` وثغرات نسخ sudo، لكنه **ليس الدرس الكامل 18.4.2** من البوابة.

### سيناريوهات الاختبار الذاتي

ترقيم الموقع يختلف عن ترقيم الشات: سيناريوهات الشات 1–3 لموديول 18 صارت على الموقع **4–6** لأن sc-s1…s3 ويندوز (موديولان 16 و17).

- [x] **سيناريو 4** · من web shell إلى مستخدم حقيقي (تعداد + كريدنشال + `su`)  
  - الكومِت: [`64ae02b`](https://github.com/Nuf1i/pen200-notes/commit/64ae02b8d1f02c0773223eea1a81804740bec592)  
  - الرابط: [#sc-s4](https://nuf1i.github.io/pen200-notes/#sc-s4)

- [x] **سيناريو 5** · cron ومجلد قابل للكتابة  
  - الكومِت: [`31dd077`](https://github.com/Nuf1i/pen200-notes/commit/31dd0775080522fd44425f1c87846c7e642ccfdb)  
  - الرابط: [#sc-s5](https://nuf1i.github.io/pen200-notes/#sc-s5)

- [x] **سيناريو 6** · SUID و sudo و capabilities  
  - الكومِت: [`3f8cb91`](https://github.com/Nuf1i/pen200-notes/commit/3f8cb913d7eef5f29dd5294bf07d96d368229737)  
  - الرابط: [#sc-s6](https://nuf1i.github.io/pen200-notes/#sc-s6)

### أدوات النشر

- [x] سكربت فحص التطابق: `scripts/check-i18n.mjs`  
  - الأمر: `node scripts/check-i18n.mjs` (من جذر الريبو)  
  - الكومِت: [`b821994`](https://github.com/Nuf1i/pen200-notes/commit/b82199438a8aac4aae8e825613e2952e26cf579e)

- [x] توثيق المشروع في `docs/` (المصادر، التقدّم، دليل الأسلوب) — هذا المجلد.

---

## متبقٍّ

### قراءة البوابة ثم مطابقة الموقع

هذه الصفحات **لم تُقرأ من البوابة** (توقف القارئ الآلي بفلتر أمان). بعد قراءتها: قارن مع ما نُشر، وأضف الناقص فقط، ولا تكرّر.

- [ ] **18.3.2** مصادقة كلمات المرور (كتابة `/etc/passwd`، توليد هاش بـ `openssl passwd`، وأمثلة الدرس الرسمية)
- [ ] **18.4.2** sudo — الدرس الكامل من البوابة (مقارنةً بالمختصر الموجود في `#m18-g4`)
- [ ] **18.4.3** استغلال ثغرات النواة (`searchsploit` والتصريف، مع تحذير مطابقة الإصدار)
- [ ] **18.5** خلاصة الموديول

### sequential نشر بعد المطابقة

- [ ] توسيع أو تصحيح 18.3 على الموقع إن وُجد نقص مقابل 18.3.2 الرسمي
- [ ] توسيع قسم sudo في 18.4 إن وُجد نقص مقابل 18.4.2
- [ ] إضافة 18.4.3 (نواة) كقسم فرعي إن لم يكن موجوداً
- [ ] إضافة 18.5 إلى الموقع والتنقّل

---

## ملاحظات للتحديث القادم

1. اقرأ المصدر أولاً (`docs/sources/`) وحدّثه إذا قُرئ درس جديد من البوابة.
2. أضف الناقص فقط في `index.html`، بنفس الأسلوب في [style-guide.md](./style-guide.md).
3. شغّل `node scripts/check-i18n.mjs` قبل الكومِت.
4. حدّث هذه القائمة: علّم المربع، وأضف الكومِت والرابط.
