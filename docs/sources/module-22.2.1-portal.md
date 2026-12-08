# PEN-200 Module 22 · 22.2 intro + 22.2.1 legacy Windows tools

الموقع المنشور: [#m22-g2](https://nuf1i.github.io/pen200-notes/#m22-g2) · [#m22-g2-1](https://nuf1i.github.io/pen200-notes/#m22-g2-1)

مصدر القراءة: بوابة OffSec، الوحدة 22.2 `Active Directory - manual enumeration` والقسم 22.2.1.
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه.

## ملخص 22.2 (مقدمة الوحدة)

- هدفان تعليميان: تعداد `AD` بتطبيقات ويندوز القديمة، ثم استخدام `PowerShell` و`.NET` لتعداد إضافي.
- البداية بأدوات مثبّتة أصلًا و«الثمرة القريبة» (معلومات سريعة وسهلة)، ثم لاحقًا استدعاء فئات `.NET` عبر `PowerShell` للتخاطب مع `AD` بـ `LDAP`.

## ملخص 22.2.1

- السيناريو `assumed breach` مع كريدنشالز `stephanie`. الدخول بـ `RDP` عبر `xfreerdp` إلى `CLIENT75` (`Windows 11` منضم للدومين، `192.168.50.75`). الأعلام: `/u` المستخدم، `/d` الدومين، `/v` الهدف. كلمة المرور تُدخل عند الطلب ولا تُنسخ في الملاحظات.
- تحذير في البوابة: مع كريدنشالز `AD` يُفضّل `RDP` قدر الإمكان، لأن `PowerShell Remoting` و`winrm` قد يعطّلان أدوات تعداد الدومين بسبب مشكلة `Kerberos Double Hop`. (تفاصيلها في مادة PEN-300.)
- `net.exe` مثبّت افتراضيًا في ويندوز. `net user /domain` يسرد مستخدمي الدومين (الطلب يُعالج في `DC1.corp.com`). الأسماء بسوابق أو لواحق وظيفية تستحق الفحص، ومنها `jeffadmin`.
- `net user jeffadmin /domain` يظهر: `Account active Yes`، `Local Group Memberships *Administrators`، `Global Group memberships *Domain Users *Domain Admins`. العضوية في `Domain Admins` تعني أن السيطرة على الحساب ترفعنا عمليًا إلى `Domain Admin`.
- `net group /domain` يسرد مجموعات افتراضية وأخرى مخصّصة (`Debug`، `Development Department`، `Management Department`، `Sales Department`).
- `net group "Sales Department" /domain` يظهر العضوين `pete` و`stephanie`. كل معلومة قد تفيد، وفي تقييم حقيقي تُعدَّد المجموعات وتُوثَّق النتائج بتنظيم. بدائل `net.exe` الأكثر مرونة في القسم التالي.
- تمارين البوابة (مطالبات فقط، **غير محلولة هنا ولا منشورة**): نوع الخادم الذي يمثل مركز الدومين، وعضو مجموعة `Management Department`، وتعداد دومين معدّل للحصول على علم.

## ما أُضيف على الموقع من خارج البوابة (من جلسة التدريس)

- أمر `nufe.app` للدخول: `xfreerdp /u:$user /p:$pass /d:$domain /v:$ip /size:1800x924`.
- أمر مباشر لأعضاء `Domain Admins`: `net group "Domain Admins" /domain` مع عينة ناتج توضيحية (`Administrator`، `jeffadmin`).
- تلميحات `nxc`: `Pwn3d!` تعني أدمن محلي على ذلك الجهاز لا `Domain Admin`، والفرق بين وجود `--local-auth` وغيابه، و`Pwn3d!` على الـ `DC` علامة قوية.
- أمثلة الناتج في الصفحة عينات توضيحية مختصرة لشكل الناتج، لا نسخة حرفية من البوابة.

## مفاتيح i18n

- أقسام (20): `m22.g2`، `m22.g2_obj`، `m22.g2_1`، `m22.g2_1_core`، `m22.g2_1_gold`، `m22.g2_1_rdp_lead`، `m22.g2_1_rdp_ex`، `m22.g2_1_rdp_focus`، `m22.g2_1_users_lead`، `m22.g2_1_users_focus`، `m22.g2_1_user_lead`، `m22.g2_1_user_focus`، `m22.g2_1_groups_lead`، `m22.g2_1_groups_focus`، `m22.g2_1_grp_lead`، `m22.g2_1_grp_focus`، `m22.g2_1_da_lead`، `m22.g2_1_da_focus`، `m22.g2_1_tip`، `m22.g2_1_warn`.
- تعليقات الأوامر: `cmt.474` إلى `cmt.480` (آخر تعليق الآن `cmt.480`).
