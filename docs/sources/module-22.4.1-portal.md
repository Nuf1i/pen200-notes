# Module 22.4 intro + 22.4.1 · Collecting data with SharpHound (ملخص بصياغة الوكيل)

ملخص معاد الصياغة لمحتوى البوابة (ليس نسخًا حرفيًا). لا كلمات مرور في هذا القسم. أسئلة اللاب لم تُحل ولم تُنشر.

## 22.4 Automated enumeration
- التعداد اليدوي يستغرق وقتًا وينتج معلومات كثيرة يصعب تنظيمها؛ الأدوات الآلية تسرّع وتكشف مسارات هجوم في البيئات الكبيرة. الأفضل الجمع بينهما.
- `PingCastle` تقاريره ممتازة لكنه غالبًا مدفوع تجاريًا؛ نركز على `BloodHound` المجاني.
- الأدوات الآلية تولّد حركة شبكة ملحوظة.

## 22.4.1 Collecting data with SharpHound
- `SharpHound` (C#) = الجامع، `BloodHound` = المحلّل.
- يستخدم نفس `Windows API`/`LDAP` اليدوية (`NetWkstaUserEnum`، `NetSessionEnum`، `Remote Registry`) → أتمتة لا تقنية جديدة.
- صيغ: compile ذاتي، exe جاهز، سكربت `PowerShell` (`Sharphound.ps1`).
- `powershell -ep bypass` ثم `Import-Module .\Sharphound.ps1`؛ التشغيل بـ `Invoke-BloodHound`.
- `-CollectionMethod All` = كل الطرق ما عدا سياسات القروبات المحلية.
- الناتج: ملفات `JSON` مضغوطة في `zip`؛ مثال 309 كائن. ملف `.bin` = cache يُحذف بأمان.
- `Loop` مع `-LoopDuration`/`-LoopInterval`: تكرار الجمع لالتقاط تغيرات مثل جلسة أدمن بدأت بعد اللقطة.
- `-ZipPassword` حماية للملف؛ `-Stealth` يقلل بعض الجمع وليس خفيًا تمامًا.
- من `Kali`: `bloodhound-python -d ... -u ... -p ... -c all` (يحتاج كريدنشالز + `LDAP` 389/636 + `DNS`).

## النشر
- المراسي: `#m22-g4` (h2)، `#m22-g4-1` (h3). مفاتيح `m22.g4_*` و`m22.g4_1_*`. تعليقات الأوامر `cmt.560`–`cmt.567`.
- اختبار ذاتي: 5 أسئلة وإجاباتها منشورة في الصفحة.
