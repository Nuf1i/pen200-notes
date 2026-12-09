# PEN-200 Module 22 · 22.3 intro + 22.3.1 Enumerating operating systems

الموقع المنشور: [#m22-g3](https://nuf1i.github.io/pen200-notes/#m22-g3) · [#m22-g3-1](https://nuf1i.github.io/pen200-notes/#m22-g3-1)

مصدر القراءة: بوابة OffSec، الوحدة 22.3 (صفحة مستقلة فيها المقدمة و22.3.1).
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه. تمارين اللاب مذكورة كمطالبات فقط و**لم تُحلّ ولم تُنشر**.

## ملخص 22.3 (مقدمة الوحدة)

- الأهداف التعليمية الخمسة: تعداد أنظمة التشغيل، تعداد الصلاحيات والمستخدمين المسجّلين، التعداد عبر `SPN`، تعداد صلاحيات الكائنات، استكشاف مشاركات الدومين.
- بعد إتقان `LDAP` ووجود أدوات، نستكشف الدومين أعمق. الهدف استخدام المعلومات لبناء خريطة ذهنية للدومين: تصوّر إعداده وفهم العلاقات بين الكائنات، وهذا يسهّل إيجاد مسارات هجوم محتملة.

## ملخص 22.3.1

- في الاختبار المعتاد نستخدم أدوات استطلاع لمعرفة نظام التشغيل، لكن يمكن تعداده من `AD`.
- `Get-NetComputer` (من `PowerView`) يعدّد كائنات الأجهزة. من عينة `DC1`: `distinguishedname CN=DC1,OU=Domain Controllers,DC=corp,DC=com`، `operatingsystem Windows Server 2022 Standard`، `operatingsystemversion 10.0 (20348)`، `dnshostname DC1.corp.com`، `samaccountname DC1$`، `samaccounttype MACHINE_ACCOUNT`، `serviceprincipalname`، `useraccountcontrol SERVER_TRUST_ACCOUNT, TRUSTED_FOR_DELEGATION`.
- `Get-NetComputer | select operatingsystem,dnshostname` يعطي قائمة نظيفة: ستة أجهزة، ثلاثة خوادم (منها `DC` واحد) وثلاثة عملاء: `DC1`، `web04`، `FILES04` (خوادم 2022)، `client74`، `client75` (Windows 11 Pro)، `CLIENT76` (Windows 10 Pro).
- يُنصح بجمع هذه المعلومات مبكرًا لتقدير عمر الأنظمة وتحديد الأهداف الضعيفة. أقدم نظام هنا `Windows 10`. ويبدو أن هناك خادم ويب وخادم ملفات يستحقان الاهتمام لاحقًا.
- خاتمة البوابة: جمعنا قائمة الكائنات وخصائصها، والقسم التالي يستخدمها لتحديد العلاقات بحثًا عن مسارات هجوم.

## تمارين اللاب (مطالبات فقط، غير محلولة)

1. `DistinguishedName` لجهاز `WEB04`.
2. نسخة نظام التشغيل الدقيقة لـ `FILES04` (صيغة `xx.x (xxxxx)`).
3. تعداد أنظمة التشغيل في دومين معدّل للحصول على علم.
لم تُدرج إجاباتها في الموقع.

## ما أُضيف على الموقع من خارج البوابة

- جدول خطوات التأكد أن أمر الأجهزة موجود: `Get-Command Get-NetComputer` ثم `Get-Command Get-DomainComputer` ثم بديل `LDAP` بفلتر `(objectCategory=computer)` (تنفيذًا لتفضيل المستخدم).
- أمر `nufe.app`: `Get-DomainComputer -Unconstrained` (مفيد لاحقًا).
- أمر النسخة الدقيقة: `select operatingsystem,operatingsystemversion,dnshostname`.
- ثلاثة تلميحات من تصحيحات أسئلة 22.3.1: علامة `$` و`MACHINE_ACCOUNT`، اختيار الهدف الأقدم مع مقارنة أرقام النسخ، وتجربة `Get-DomainComputer` قبل الرجوع إلى `ldapsearch`، مع أن `net` لا يعرض نظام التشغيل.

## مفاتيح i18n

- أقسام: `m22.g3`، `m22.g3_obj`، `m22.g3_core`، `m22.g3_1`، `m22.g3_1_core`، `m22.g3_1_gold`، `m22.g3_1_chk_*`، `m22.g3_1_s1_*`، `m22.g3_1_s2_*`، `m22.g3_1_ver`، `m22.g3_1_nufe`، `m22.g3_1_nufe_p`، `m22.g3_1_t1`، `m22.g3_1_t2`، `m22.g3_1_t3`، `m22.g3_1_next`.
- تعليقات الأوامر: `cmt.514` إلى `cmt.520` (المفتاح التالي المتاح `cmt.521`).
