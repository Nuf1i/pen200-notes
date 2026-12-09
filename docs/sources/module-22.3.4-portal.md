# PEN-200 Module 22 · 22.3.4 Enumerating object permissions

الموقع المنشور: [#m22-g3-4](https://nuf1i.github.io/pen200-notes/#m22-g3-4)

مصدر القراءة: بوابة OffSec، صفحة الوحدة 22.3، القسم 22.3.4.
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه. لم يظهر قسم تمارين لهذا القسم عند الالتقاط. تجربة الإضافة والحذف (`net group ... /add` و`/del`) هي عرض الكورس نفسه في اللاب، ولم أنفذها.

## ملخص القسم (صياغة الوكيل)

- كائن `AD` قد تكون عليه صلاحيات مكوّنة من عدة `ACE`، وتكوّن معًا `ACL`. كل `ACE` يحدد السماح أو المنع. مثال: مستخدم يحاول الوصول إلى مشاركة؛ يرسل `access token` (هويته وصلاحياته)، ويقارنه الكائن الهدف بالـ `ACL`.
- صلاحيات تهم المهاجم: `GenericAll` (تحكم كامل)، `GenericWrite` (تعديل خصائص معيّنة)، `WriteOwner` (تغيير المالك)، `WriteDACL` (تعديل الـ `ACE`)، `AllExtendedRights` (تغيير أو إعادة تعيين كلمة المرور وغيرها)، `ForceChangePassword`، `Self (Self-Membership)` (إضافة أنفسنا مثلًا إلى قروب).
- `Get-ObjectAcl -Identity stephanie`: ناتج طويل. الحقول المهمة: `ObjectSID` (الكائن)، `ActiveDirectoryRights` (نوع الصلاحية، `ReadProperty`)، `SecurityIdentifier` (صاحب الصلاحية).
- `Convert-SidToName`: الـ `SID` المنتهي بـ `1104` هو `CORP\stephanie`، والمنتهي بـ `553` هو `CORP\RAS and IAS Servers` (قروب افتراضي، إعداد شائع وليس عادة مسار هجوم). الخلاصة: نهتم بـ `ActiveDirectoryRights` و`SecurityIdentifier`.
- أعلى صلاحية `GenericAll`. على `Management Department` مع فلتر `GenericAll`: خمسة `SID`، وبعد التحويل: `CORP\Domain Admins`، `CORP\stephanie`، `BUILTIN\Account Operators`، `Local System`، `CORP\Enterprise Admins`. وجود `stephanie` (مستخدمة عادية) مع `GenericAll` قد يكون سوء إعداد ويجعل الحساب قويًا.
- تجربة: `net group "Management Department" stephanie /add /domain` ثم `Get-NetGroup "Management Department" | select member` يُظهر `jen` و`stephanie`. ثم `/del` للتنظيف والتحقق أن `jen` العضو الوحيد. لم يرفع ذلك صلاحيات الدومين، لكنه يوضح اكتشاف الصلاحيات واستغلالها.
- الصلاحيات الضعيفة كثيرًا ما تكون مسارًا للمهاجمين للتصعيد داخل الدومين.

## ما أُضيف على الموقع من خارج البوابة

- شرط ذهبي ومن `nufe.app`: إذا كان عندك `GenericAll` (أو `WriteMembers`) على قروب، يكفي `net group "..." $user /add /domain` دون `dacledit`، والتحقق بـ `net group "..." /domain`.
- خطوات التأكد أن `PowerView` جاهز: `Get-Command Get-ObjectAcl,Convert-SidToName`، والأسماء الجديدة `Get-DomainObjectAcl` و`ConvertFrom-SID`.
- صندوق قرار ذهبي بأربع حالات، وإشارة إلى 22.3.5 (مشاركات الدومين).

## مفاتيح i18n

- أقسام: `m22.g3_4` وما يتفرع منه (`m22.g3_4_*`).
- تعليقات الأوامر: `cmt.539` إلى `cmt.548` (المفتاح التالي المتاح `cmt.549`).
