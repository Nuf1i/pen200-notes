# Quick summaries · Module 18 (ملخص بصياغة الوكيل)

ملخص قرار سريع للوحدة 18 · تصعيد صلاحيات لينكس (`Linux Privilege Escalation`) ضمن قسم `#summaries`، بلهجة نجدية مطابقة لـ `#sum-m17` و`#sum-m22`.

## ترتيب الأقسام
1. الخلاصة (`#sum-m18-sum`)
2. المفاهيم الأساسية (`#sum-m18-concepts`) — ثلاث مجموعات: التعداد والهوية (ترقيم `UID`، `id`/`sudo -l`، يدوي مقابل آلي)؛ أهداف التصعيد (كريدنشال مكشوفة، ملف/مجلد قابل للكتابة، `cron`، `/etc/passwd`، `SUID`/`SGID`، `sudo`، `capabilities`، اختطاف `PATH`)؛ أدوات ومراجع (`linPEAS`/`unix-privesc-check`/`pspy`، `GTFOBins`/`getcap`، ثغرة النواة)
3. الشروط الذهبية (`#sum-m18-gold`) — 9 بطاقات قرار، من `sudo -l` والكريدنشال إلى الكيرنل آخرًا
4. طريقة التفكير في اللاب (`#sum-m18-mind`) — 8 خطوات
5. الأوامر المختارة (`#sum-m18-cmds`) — 8 أوامر مع نواتج و«ركّز على»
6. الفخوخ (`#sum-m18-traps`) — 5
7. روابط (`#sum-m18-links`) — دروس الوحدة + سيناريوهات 5 و6 و7

## مفاتيح
`sum.m18*` · `sum.m18_cx_*` · `m18.sum_link` · `cmt.618`–`cmt.625` · `SUMMARIES_SUBS_I18N` (مفاتيح `sum-m18*` بين `sum-m17*` و`sum-m22*`).

## البنية
- داخل `<article class="sum-module" data-sum-module="18">` بين فاصلين `.sum-mod-sep`: الترتيب `m16 ← m17 ← m18 ← m22`.
- رابط آخر الوحدة `m18.sum_link` / `.sum-jump` قبل تذييل الوحدة 18.

## مصادر الصياغة
- محتوى الوحدة 18 في `index.html` (`#m18` … `#m18-g5`)
- أوامر من `nufe.app`: `/workspace/arsenal_by_section/Linux.md` و`arsenal_live.md`
- قالب المهارة `.cursor/skills/write-pen200-notes-summaries/SKILL.md` ومرجع `#sum-m17`/`#sum-m22`
