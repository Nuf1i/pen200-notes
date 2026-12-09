# PEN-200 Module 22 · 22.3.2 Getting an overview - permissions and logged on users

الموقع المنشور: [#m22-g3-2](https://nuf1i.github.io/pen200-notes/#m22-g3-2)

مصدر القراءة: بوابة OffSec، صفحة الوحدة 22.3، القسم 22.3.2.
ملاحظة: هذا الملف **ملخص بصياغة الوكيل** للاستخدام الداخلي، وليس نصًّا حرفيًّا. لا تقتبس منه للقارئ. لا توجد كلمات مرور فيه. لم يظهر قسم تمارين لهذا القسم عند الالتقاط.

## ملخص القسم (صياغة الوكيل)

- التركيز على العلاقات بين الكائنات لبناء خريطة الدومين. كريدنشالات المستخدم تُخزَّن في ذاكرة الجهاز الذي دخل منه، وسرقتها قد تفيد في المصادقة باسمه. لا نستعجل رفع الصلاحيات: المهم تثبيت موطئ قدم والحفاظ على الوصول (اختراق مستخدمين آخرين بصلاحيات مماثلة). لا يلزم الوصول إلى `Domain Admins` مباشرة: حسابات الخدمة قد تملك صلاحيات أعلى من المستخدم العادي (أدمن محلي على خوادم). «الجوهرة» قد تكون على قاعدة بيانات أو خادم ملفات. في مختبرات التحدي الهدف `Domain Admin`. مصطلح `chained compromise`.
- `Find-LocalAdminAccess`: يمسح الشبكة ليرى هل المستخدم الحالي أدمن على أجهزة. يعتمد على `OpenServiceW` للاتصال بـ `Service Control Manager` بصلاحية `SC_MANAGER_ALL_ACCESS`. الناتج: `client74.corp.com` أي أن `stephanie` أدمن على `CLIENT74`. يُنصح بالانضباط والالتزام بالخطة بدل القفز فورًا.
- الجلسات: `NetWkstaUserEnum` (تحتاج أدمن) و`NetSessionEnum` (لا تحتاج). `Get-NetSession` على `files04` و`web04` بلا ناتج، ومع `-Verbose` يظهر `Access is denied`، أي أن الاستعلام ممنوع بسبب الصلاحيات. على `client74` يظهر `CName \\192.168.50.75` (عنوان `CLIENT75`) و`UserName stephanie`: جلستنا نحن، فالنتائج مضللة.
- مستويات `NetSessionEnum`: `0`، `1`، `2`، `10`، `502`. `PowerView` يستخدم `10` افتراضيًا. الصلاحيات في مفتاح `SrvsvcSessionInfo` تحت `LanmanServer\DefaultSecurity`. `Get-Acl` على هذا المفتاح يُظهر: `BUILTIN\Users`، `BUILTIN\Administrators`، `NT AUTHORITY\SYSTEM`، `CREATOR OWNER`، `APPLICATION PACKAGE AUTHORITY`، و`capability SID`. لا شيء منها يمنح مستخدم دومين عادي وصولًا عن بُعد. في النسخ الأقدم كان `Authenticated Users` يصل.
- جدول النسخ: `DC1` و`web04` و`FILES04` بنظام `Windows Server 2022 Standard` إصدار `10.0 (20348)`، `client74` و`client75` بنظام `Windows 11 Pro` إصدار `10.0 (22000)`، `CLIENT76` بنظام `Windows 10 Pro` إصدار `10.0 (16299)` (البناء `1709`). التغيير يبدو قرابة هذا البناء ويشمل الخوادم منذ `Server 2019` بناء `1809`. يبقى `NetSessionEnum` في الأدوات للأنظمة القديمة.
- `PsLoggedOn` (من `Sysinternals`، في `C:\Tools\PSTools`): يقرأ `HKEY_USERS` لجلب `SID` المستخدمين المسجّلين ويحوّلها لأسماء، ويستخدم `NetSessionEnum` لجلسات المشاركات. شرطه خدمة `Remote Registry`: غير مفعّلة افتراضيًا على العملاء منذ `Windows 8`، ومفعّلة على الخوادم الأحدث (`2012 R2`، `2016`، `2019`، `2022`) وتتوقف بعد 10 دقائق خمول ثم تعمل تلقائيًا عند الاتصال.
- النتائج: `FILES04` → `CORP\jeff` محليًا و`Unable to query resource logons`. `WEB04` → `No one is logged on locally` (قد يكون خطأ إيجابيًا إذا كانت الخدمة متوقفة، لكن غياب الأخطاء يرجّح الدقة). `CLIENT74` → `CORP\jeffadmin` محليًا، و`CORP\stephanie` عبر المشاركات (فُعّلت الخدمة عليه لأغراض تعليمية).
- مسار محتمل: أدمن محلي على `CLIENT74` مع جلسة `jeffadmin` يعني احتمال سرقة كريدنشالاته، لكن الأفضل إكمال التعداد أولًا. القسم التالي عن حسابات الخدمة.

## ما أُضيف على الموقع من خارج البوابة

- جدول خطوات التأكد من معنى ناتج `Find-LocalAdminAccess` (اسم جهاز / فارغ / أخطاء `-Verbose`) مع `Find-LocalAdminAccess -Verbose`.
- فحص `sc.exe \\client74 query RemoteRegistry` مع عينة ناتج `STATE : 4 RUNNING` (عينة توضيحية من الوكيل) مقابل `STOPPED`.
- من `nufe.app`: `nxc smb $ip -u $user -p '$pass' --loggedon-users` (`$pass` عنصر نائب).
- تلميحات من أسئلة 22.3.2: معنى `Find-LocalAdminAccess`، و`Access is denied` لا يعني «لا أحد»، واستثناء `CLIENT76`، وشرط `Remote Registry`، ولماذا `CLIENT74` أهم من `FILES04` كقفزة.

## مفاتيح i18n

- أقسام: `m22.g3_2` وما يتفرع منه (`m22.g3_2_*`).
- تعليقات الأوامر: `cmt.521` إلى `cmt.532` (المفتاح التالي المتاح `cmt.533`).
