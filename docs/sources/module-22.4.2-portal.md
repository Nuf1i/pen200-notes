# Module 22.4.2 · Analysing data using BloodHound (ملخص بصياغة الوكيل)

ملخص معاد الصياغة لمحتوى البوابة (ليس نسخًا حرفيًا). كلمة مرور أدمن `BloodHound` المولّدة مخفية: `****`. لا يوجد قسم لاب في هذا القسم عند الالتقاط.

- `BloodHound` يحلّل ملف `zip` الناتج من `SharpHound`. يحتاج خدمة `Neo4j`: قاعدة بيانات رسومية (`NoSQL`) بعقد وحواف وخصائص بدل الصفوف والأعمدة.
- التثبيت بـ `bloodhound-cli` و`Docker Compose`: `apt install docker-compose docker.io`، `wget` ملف `amd64` (على `ARM` ملف `arm64`)، `gunzip`، `tar`، `sudo ./bloodhound-cli install`. الدخول بـ `admin` وكلمة مرور مولّدة؛ استرجاعها بـ `bloodhound-cli config get default_password`. الواجهة على `http://127.0.0.1:8080/ui/login`؛ `sudo ./bloodhound-cli up` إذا لم تبدأ.
- الرفع: نقل الـ `zip` إلى `Kali`، ثم `Upload Data` أو السحب والإفلات. التحقق: `Administration` → `Data Quality` (مثال: 5 جلسات، 11 مستخدمًا، 64 مجموعة).
- `Explore` → `Cypher` → `Saved Queries`: `All Domain Admins`، `Find Shortest Paths to Domain Admins`، `Shortest Paths from Owned to Domain`.
- مسار اللاب: `stephanie` ← `AdminTo` ← `CLIENT74` ← جلسة `jeffadmin` ← `jeffadmin` عضو في `Domain Admins`. النقر على الحافة يعرض لوحات `General` و`Abuse` و`Opsec`.
- الكائنات المملوكة: بحث ← كليك يمين ← `Add to Owned` / `Mark Computer as Owned` (أيقونة جمجمة). في اللاب: `stephanie` و`CLIENT75`. يُنصح بتعليم كل ما لدينا وصول إليه. بدون `owned` يظهر `No results match your criteria`.
- الختام: `SharpHound` صاخب لكنه يستحق التشغيل في البيئات الكبيرة للنظرة البصرية.

## النشر
- المرساة: `#m22-g4-2`. مفاتيح `m22.g4_2_*`. تعليقات الأوامر `cmt.568`–`cmt.576`.
- اختبار ذاتي: 5 أسئلة وإجاباتها منشورة في الصفحة.
