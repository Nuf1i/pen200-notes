# PEN-200 Module 22 · 22.2.3 Adding search functionality to our script

الموقع المنشور: [#m22-g2-3](https://nuf1i.github.io/pen200-notes/#m22-g2-3)

مصدر القراءة: بوابة OffSec، الوحدة 22.2، القسم 22.2.3.
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه، ولم تُعرض تمارين لهذا القسم في النسخة الملتقطة.

## ملخص القسم (صياغة الوكيل)

- السكربت في `22.2.2` يبني مسار `LDAP` فقط. هنا تُضاف فئتان من `System.DirectoryServices`: `DirectoryEntry` (تغلف كائنًا في تسلسل `AD`، ونعطيها المسار لتكون نقطة البداية في القمة) و`DirectorySearcher` (تنفّذ استعلامات `LDAP`، وتأخذ `DirectoryEntry` جذرًا للبحث `SearchRoot`). يمكن تمرير كريدنشالز إلى `DirectoryEntry`، لكن لا حاجة لأننا مسجّلون الدخول.
- `FindAll()` ترجع كل النتائج. بلا فلتر يرجع كل كائنات الدومين (كثير وغير مفيد، لكنه يثبت عمل السكربت).
- الفلتر بخاصية `samAccountType`: القيمة `0x30000000` (عشري `805306368`) لحسابات المستخدمين العادية. تُضاف بـ `$dirsearcher.filter="samAccountType=805306368"`.
- الخصائص في الحقل `Properties`. حلقتا `Foreach` متداخلتان تطبعان كل خاصية في سطر. من خصائص `jeffadmin`: `memberof` (فيه `Domain Admins` و`Administrators`)، `admincount {1}`، `primarygroupid {513}`، `useraccountcontrol`، `pwdlastset`، `lastlogon`.
- فلتر `name=jeffadmin` مع `$prop.memberof` يعرض قروبات `jeffadmin` فقط.
- دالة `LDAPSearch` تأخذ `[string]$LDAPQuery`، وتبني المسار ديناميكيًا، وتمرّره إلى `DirectorySearcher` مع الفلتر، وترجع `FindAll()`. تُحمَّل بـ `Import-Module .\function.ps1`. أمثلة: `LDAPSearch -LDAPQuery "(samAccountType=805306368)"` و`"(objectclass=group)"`. السكربت يعرض قروبات أكثر من `net.exe` لأنه يشمل قروبات `Domain Local`.
- القروبات المتداخلة: حلقة `foreach` تعرض `cn` و`member` لكل قروب. `Sales Department` يحتوي `Development Department` (قروب)، و`Development Department` يحتوي `Management Department`، و`Management Department` يحتوي `jen`. إذن `jen` عضو غير مباشر في الثلاثة. `net.exe` فوّت ذلك لأنه يعرض كائنات المستخدمين فقط ولا يعرض خصائص محددة. التتبع قروبًا قروبًا: `$sales = LDAPSearch -LDAPQuery "(&(objectCategory=group)(cn=Sales Department))"` ثم `$sales.properties.member`، ثم نفس الشيء لـ `Development Department*` و`Management Department*` (النجمة حرف بدل).
- القروبات المتداخلة شائعة في `AD` وتوسّع بمرونة، لكن سوء الإعداد قد يعطي مستخدمين صلاحيات أكثر من المقصود.
- خاتمة البوابة: هذا الأسلوب أقوى من `net.exe`، والقسم التالي ينتقل إلى سكربت جاهز يسرّع العمل (`PowerView`).

## ما أُضيف على الموقع من خارج البوابة

- من `nufe.app`: أمرا `ldapsearch` من `Kali` بنفس الفلاتر (`(&(objectCategory=person)(objectClass=user))` و`(&(objectCategory=user)(adminCount=1))`)، و`$pass` عنصر نائب.
- جدول خطوات التأكد من وجود قروب متداخل (قراءة `member`، تأكيد بـ `objectCategory=group`، تكرار إلى الأسفل) مع ناتج موجود/غير موجود والقرار. صياغة الوكيل.
- تلميحان من أسئلة 22.2.3: فلتر قروب واحد `(&(objectCategory=group)(cn=IT Admins))` مع حرف بدل إذا كان الناتج فارغًا، و`memberof` لا يعرض القروب الأساسي (`primarygroupid`).
- ملاحظة حسابات الخدمة مثل `iis_service` وأهميتها لاحقًا في `Kerberoasting`.

## مفاتيح i18n

- أقسام: `m22.g2_3`، `m22.g2_3_obj`، `m22.g2_3_core`، `m22.g2_3_gold`، `m22.g2_3_s1_lead`، `m22.g2_3_s1_focus`، `m22.g2_3_s2_lead`، `m22.g2_3_s2_focus`، `m22.g2_3_s3_lead`، `m22.g2_3_s3_focus`، `m22.g2_3_s3b_lead`، `m22.g2_3_s3b_focus`، `m22.g2_3_s4_lead`، `m22.g2_3_s4_imp`، `m22.g2_3_s4_use`، `m22.g2_3_s4_focus`، `m22.g2_3_s5_lead`، `m22.g2_3_s5_focus`، `m22.g2_3_s5b_lead`، `m22.g2_3_s5b_focus`، `m22.g2_3_gold2`، `m22.g2_3_chk_*` (جدول)، `m22.g2_3_nufe_lead`، `m22.g2_3_nufe_focus`، `m22.g2_3_t1`، `m22.g2_3_t2`، `m22.g2_3_next`.
- تعليقات الأوامر: `cmt.486` إلى `cmt.499` (المفتاح التالي المتاح `cmt.500`).
