# PEN-200 Module 22 · 22.2.4 AD enumeration with PowerView

الموقع المنشور: [#m22-g2-4](https://nuf1i.github.io/pen200-notes/#m22-g2-4)

مصدر القراءة: بوابة OffSec، الوحدة 22.2، القسم 22.2.4.
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه، ولا تمارين خاصة بهذا القسم في النسخة الملتقطة.

## ملخص القسم (صياغة الوكيل)

- باحثون آخرون كتبوا أدوات أشمل للتعداد، ومنها `PowerView` (سكربت `PowerShell` فيه دوال كثيرة). القسم يعيد به خطوات التعداد من القسم السابق.
- `PowerView.ps1` موجود في `C:\Tools` على `CLIENT75`، ويُحمَّل بـ `Import-Module .\PowerView.ps1`.
- `PowerView` يستخدم فئات `.NET` لبناء مسار `LDAP` والتواصل مع `AD`، مثل سكربتنا.
- `Get-NetDomain`: معلومات أساسية عن الدومين (`Forest`، `DomainControllers {DC1.corp.com}`، `PdcRoleOwner DC1.corp.com`، `Name corp.com`)، مقابل `GetCurrentDomain()`.
- `Get-NetUser`: يعدّد كل الخصائص تلقائيًا فالناتج كبير. من خصائص `Administrator`: `admincount : 1`، و`memberof` فيه `Group Policy Creator Owners` و`Domain Admins` و`Enterprise Admins` و`Schema Admins`، و`lastlogontimestamp`، و`lastlogon`.
- `Get-NetUser | select cn`: قائمة أسماء مختصرة. `select` بديل لحلقات سكربتنا.
- الحسابات الخاملة: الحساب الذي لم يغير كلمة مروره أو لم يدخل منذ مدة يثير انتباهًا أقل، وكلمة مرور لم تتغير بعد تشديد السياسة قد تكون أضعف. `Get-NetUser | select cn,pwdlastset,lastlogon` يعرض آخر تغيير لكلمة المرور وآخر دخول.
- `Get-NetGroup | select cn` لسرد القروبات، و`Get-NetGroup "Sales Department" | select member` يعرض الأعضاء، وفيهم `CN=Development Department` (قروب متداخل). البوابة لا تفك التداخل هنا.

## ما أُضيف على الموقع من خارج البوابة

- خطوات التأكد أن `PowerView` محمّل: `powershell -ep bypass`، `Import-Module .\PowerView.ps1`، `Get-Command Get-NetUser`، مع جدول النتائج الثلاثة (`Function Get-NetUser`، `is not recognized`، `malicious content ... blocked`) والقرار لكل منها. وفحصان إضافيان `Test-Path .\PowerView.ps1` و`Get-Command -Module PowerView | select Name`. (تنفيذًا لتفضيل المستخدم: كل شرط «يجب أن يكون موجودًا» معه خطوات التأكد.)
- ملاحظة أسماء الدوال: القديمة `Get-NetUser` / `Get-NetGroup` / `Get-NetDomain` مقابل الجديدة `Get-DomainUser` / `Get-DomainGroup` / `Get-Domain` (أوامر `nufe.app` بالأسماء الجديدة).
- من `nufe.app`: `Get-DomainGroupMember -Identity "Domain Admins" -Recurse | select MemberName,MemberObjectClass` و`Get-DomainUser -SPN -Domain $domain | select name,samaccountname,serviceprincipalname`.
- بديل `LDAP` الصِرف لفك العضوية المتداخلة بقاعدة المطابقة `1.2.840.113556.1.4.1941` عبر `LDAPSearch` (إضافة الوكيل).
- تنبيه: `lastlogon` لا يُنسخ بين الـ `DCs`، فيُقارن بـ `lastlogontimestamp` (إضافة الوكيل).
- صندوق مقارنة ذهبي (PowerView / سكربت LDAPSearch / net.exe) وثلاثة تلميحات من تصحيحات أسئلة 22.2.4.

## مفاتيح i18n

- أقسام: `m22.g2_4`، `m22.g2_4_obj`، `m22.g2_4_core`، `m22.g2_4_gold`، `m22.g2_4_chk_*`، `m22.g2_4_names`، `m22.g2_4_s1_*` إلى `m22.g2_4_s4_*`، `m22.g2_4_nufe_*`، `m22.g2_4_ldap_*`، `m22.g2_4_cmp_gold`، `m22.g2_4_t1`، `m22.g2_4_t2`، `m22.g2_4_t3`.
- تعليقات الأوامر: `cmt.500` إلى `cmt.513` (المفتاح التالي المتاح `cmt.514`).
