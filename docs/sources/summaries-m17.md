# Quick summaries · Module 17 (ملخص بصياغة الوكيل)

ملخص قرار سريع للوحدة 17 · تصعيد صلاحيات ويندوز (`Windows Privilege Escalation`) ضمن قسم `#summaries`، بلهجة نجدية مطابقة لملخص `#sum-m22`.

## ترتيب الأقسام
1. الخلاصة (`#sum-m17-sum`)
2. المفاهيم الأساسية (`#sum-m17-concepts`) — ثلاث مجموعات: التحكم بالوصول (`SID`/`RID`، `access token`، النزاهة/`UAC`)؛ أهداف التصعيد (`SeImpersonate`، اختطاف الخدمة، اختطاف `DLL`، المسار غير المقتبس، المهام المجدولة، `AlwaysInstallElevated`)؛ أدوات أساسية (`whoami`/`icacls`/`accesschk`، `winPEAS`/`PowerUp`، عائلة `Potato`/`wesng`)
3. الشروط الذهبية (`#sum-m17-gold`) — 10 بطاقات قرار، مرتّبة من الأنظف للأخطر، والكيرنل آخرًا
4. طريقة التفكير في اللاب (`#sum-m17-mind`) — 8 خطوات
5. الأوامر المختارة (`#sum-m17-cmds`) — 8 أوامر مع نواتج و«ركّز على»
6. الفخوخ (`#sum-m17-traps`) — 5
7. روابط (`#sum-m17-links`) — دروس الوحدة + سيناريو 1 وسيناريو 2

## مفاتيح
`sum.m17*` · `sum.m17_cx_*` · `m17.sum_link` · `cmt.610`–`cmt.617` · `SUMMARIES_SUBS_I18N` (مفاتيح `sum-m17*` بين `sum-m16*` و`sum-m22*`).

## البنية
- داخل `<article class="sum-module" data-sum-module="17">` بين فاصلين `.sum-mod-sep`: `m16 ← فاصل ← m17 ← فاصل ← m22`.
- رابط آخر الوحدة `m17.sum_link` / `.sum-jump` بعد جدول قرار 17.4 وقبل تذييل الوحدة.

## مصادر الصياغة
- محتوى الوحدة 17 في `index.html` (`#m17` … `#m17-g4`) + إضافتا `#m17-x-potato` و`#m17-x-aie`
- أوامر من `nufe.app`: `/workspace/arsenal_by_section/Windows.md` (`accesschk`، `icacls`، `schtasks`، `PrivescCheck`) و`arsenal_live.md`
- قالب المهارة `.cursor/skills/write-pen200-notes-summaries/SKILL.md` ومرجع `#sum-m22`
