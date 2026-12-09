# PEN-200 Module 22 · 22.2.2 Enumerating Active Directory using PowerShell and .NET classes

الموقع المنشور: [#m22-g2-2](https://nuf1i.github.io/pen200-notes/#m22-g2-2)

مصدر القراءة: بوابة OffSec، الوحدة 22.2، القسم 22.2.2.
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه، ولم تُعرض تمارين لهذا القسم في النسخة الملتقطة.

## ملخص القسم (صياغة الوكيل)

- `Get-ADUser` وأمثاله تأتي مع `RSAT` المثبّت افتراضيًا على الـ `DC`، ونادرًا على العملاء، وتثبيته يحتاج أدمن. البديل: بناء أداة بصلاحيات أساسية بـ `PowerShell` وفئات `.NET`.
- التعداد يعتمد على بروتوكول `LDAP`. الوصول إليه عبر `ADSI` (واجهات مبنية على `COM`) كمزوّد `LDAP`.
- صيغة المسار: `LDAP://HostName[:PortNumber][/DistinguishedName]`. المنفذ اختياري.
- `HostName` قد يكون اسم دومين، لكن الدومين قد يملك عدة `DCs` فيحل لأي منها. الأصح الـ `PDC`: واحد لكل دومين، وعنده أحدث البيانات، ونعرفه بخاصية `PdcRoleOwner`.
- الـ `DN` اسم فريد للكائن. مثال: `CN=Stephanie,CN=Users,DC=corp,DC=com`. `CN` = `Common Name`، و`DC` في الـ `DN` = `Domain Component` (لا Domain Controller). القراءة من اليمين: مكوّنات الدومين، ثم الحاوية الأب، ثم الكائن. لقاعدة البحث نستخدم `DC=corp,DC=com`، وإضافة `CN=Users` تحصر البحث.
- `[System.DirectoryServices.ActiveDirectory.Domain]::GetCurrentDomain()` يعرض `Forest`، و`DomainControllers {DC1.corp.com}`، و`PdcRoleOwner DC1.corp.com`، و`Name corp.com`.
- `powershell -ep bypass` لتجاوز سياسة التنفيذ عند تشغيل السكربتات.
- السكربت يتطور على مراحل: تخزين كائن الدومين في `$domainObj`، ثم `$PDC = $domainObj.PdcRoleOwner.Name`، ثم `$DN = ([adsi]'').distinguishedName`، ثم دمج `$LDAP = "LDAP://$PDC/$DN"`. الشكل النهائي المختصر يجلب `PdcRoleOwner.Name` مباشرة في السطر الأول، وناتجه `LDAP://DC1.corp.com/DC=corp,DC=com`. السكربت ديناميكي وقابل لإعادة الاستخدام.

## ما أُضيف على الموقع من خارج البوابة

- من `nufe.app`: `powershell -ep bypass`، وملاحظة أنه يتجاوز سياسة التنفيذ فقط لا `AMSI` ولا `AV`. وأمر علاقات الثقة: `([System.DirectoryServices.ActiveDirectory.Forest]::GetCurrentForest()).GetAllTrustRelationships()`.
- أربعة صناديق تلميح من تصحيحات أسئلة 22.2.2 في الجلسة: الـ `OU` حاوية لا قروب، و`DC` في الـ `DN` = `Domain Component`، و`PdcRoleOwner` واحد دائمًا حتى مع ثلاثة `DCs`، ومسار `LDAP:///DC=...` يعني أن `$PDC` فارغ (أسباب على عميل ويندوز: حساب محلي، عدم الوصول للـ `DC`، `DNS` العميل).

## مفاتيح i18n

- أقسام (23): `m22.g2_2`، `m22.g2_2_obj`، `m22.g2_2_core`، `m22.g2_2_gold`، `m22.g2_2_ldap`، `m22.g2_2_path_p`، `m22.g2_2_pdc`، `m22.g2_2_dn`، `m22.g2_2_dn_parts`، `m22.g2_2_gd_lead`، `m22.g2_2_gd_focus`، `m22.g2_2_ep_lead`، `m22.g2_2_ep_note`، `m22.g2_2_dn_lead`، `m22.g2_2_dn_focus`، `m22.g2_2_sc_lead`، `m22.g2_2_sc_focus`، `m22.g2_2_ft_lead`، `m22.g2_2_ft_note`، `m22.g2_2_t1`، `m22.g2_2_t2`، `m22.g2_2_t3`، `m22.g2_2_t4`.
- تعليقات الأوامر: `cmt.481` إلى `cmt.485` (آخر تعليق الآن `cmt.485`، والمفتاح التالي المتاح `cmt.486`).
