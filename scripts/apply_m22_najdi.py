#!/usr/bin/env python3
"""Apply Najdi (Riyadh) rewrites to Module 22 AR i18n + sync HTML inline text."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
NAJDI_JSON = Path(__file__).resolve().parent / "m22_najdi_ar.json"

# Full Najdi rewrites (same keys as /tmp/m22_ar_before.json + cmt.590–599)
REWRITES: dict[str, str] = {
    "m22.sum_link": '<span class="tag">ملخص سريع</span> قبل اللاب اقرأ <a href="#sum-m22">الملخص السريع للوحدة 22</a> (شروط ذهبية + ترتيب التفكير + أوامر مختارة).',
    "sum.m22": "الوحدة 22 · تعداد <code>Active Directory</code> (Quick summary)",
    "sum.m22_sum_h": "1 · الخلاصة (<code>Summary</code>)",
    "sum.m22_sum": 'الوحدة 22 تعلّمك <strong>كيف تعدّد دومين بعد ما تثبت بحساب ضعيف</strong> (مثل <code>stephanie</code> عن طريق <code>RDP</code>)، قبل ما تهجم على المصادقة أو تتحرك جانبيا. كل الطرق تمر على <code>LDAP</code> وكلاسات <code>.NET</code>؛ الفرق بالسرعة والعمق: <code>net.exe</code> سريع وسطحي، <code>PowerView</code> أعمق (ويفك التداخل)، و<code>SharpHound</code>/<code>BloodHound</code> يربطون العلاقات بصريا. هدفك في اللاب: تحوّل معلومات الدومين لـ <strong>مسار هجوم واضح</strong> نحو <code>Domain Admins</code>.',
    "sum.m22_concepts_h": "2 · المفاهيم الأساسية (<code>Key concepts</code>)",
    "sum.m22_concepts_lead": "بطاقات قصيرة لشو تحتاجه قبل الشروط الذهبية: وش يعني المصطلح، وليش يهمك كمهاجم. التفاصيل في دروس الوحدة.",
    "sum.m22_cg_struct": "البنية (<code>Structure</code>)",
    "sum.m22_cg_path": "المسار والكائنات (<code>Path &amp; objects</code>)",
    "sum.m22_cg_id": "الهوية والقروبات (<code>Identity &amp; groups</code>)",
    "sum.m22_cg_svc": "حسابات الخدمة (<code>Service accounts</code>)",
    "sum.m22_cg_perm": "الصلاحيات والجلسات والمشاركات (<code>Rights, sessions, shares</code>)",
    "sum.m22_cg_bh": "مصطلحات <code>BloodHound</code> (<code>BloodHound terms</code>)",
    "sum.m22_cwhy": "ليش يهمك",
    "sum.m22_cx_domain_t": "<strong>الدومين (<code>Domain</code>)</strong>",
    "sum.m22_cx_domain_d": "حدود إدارية لمستخدمين وأجهزة وقروبات تحت اسم واحد مثل <code>corp.com</code>.",
    "sum.m22_cx_domain_w": "كل تعدادك في الوحدة 22 يصير داخل دومين؛ أدوات <code>Kali</code> تبي اسم الدومين.",
    "sum.m22_cx_forest_t": "<strong>الغابة (<code>Forest</code>)</strong>",
    "sum.m22_cx_forest_d": "أعلى مستوى تنظيمي: دومين وحدة أو أكثر يتشاركون مخطط وثقة.",
    "sum.m22_cx_forest_w": "في هالوحدة نركز على دومين وحدة؛ الغابة خلفية بس.",
    "sum.m22_cx_dc_t": "<strong>متحكم الدومين (<code>Domain Controller</code> / <code>DC</code>)</strong>",
    "sum.m22_cx_dc_d": "سيرفر يخزّن قاعدة <code>AD</code> ويرد على استعلامات <code>LDAP</code> والمصادقة.",
    "sum.m22_cx_dc_w": "بدون وصول <code>LDAP</code> للـ <code>DC</code> يفشل الجمع من <code>Kali</code> و<code>BloodHound</code>.",
    "sum.m22_cx_pdc_t": "<strong>الـ <code>PDC</code> (<code>PdcRoleOwner</code>)</strong>",
    "sum.m22_cx_pdc_d": "الدور اللي يحمل أحدث بيانات الدومين؛ نطلّعه بـ <code>GetCurrentDomain().PdcRoleOwner</code>.",
    "sum.m22_cx_pdc_w": "نبني عليه مسار <code>LDAP</code> ديناميكي بدل ما تثبت اسم مضيف بيدك.",
    "sum.m22_cx_ldap_t": "<strong><code>LDAP</code> ومسار <code>LDAP</code> (<code>ADsPath</code>)</strong>",
    "sum.m22_cx_ldap_d": "بروتوكول الاستعلام عن كائنات <code>AD</code>. المسار بصيغة <code>LDAP://HostName[/DN]</code>.",
    "sum.m22_cx_ldap_w": "سكربتات <code>.NET</code> و<code>PowerView</code> و<code>SharpHound</code> كلها تكلم <code>LDAP</code> بالخلف.",
    "sum.m22_cx_dn_t": "<strong>الاسم المميّز (<code>Distinguished Name</code> / <code>DN</code>)</strong>",
    "sum.m22_cx_dn_d": "عنوان فريد للكائن تقراه من اليمين لليسار: <code>CN=...</code>، <code>OU=...</code>، <code>DC=corp,DC=com</code>. هنا <code>DC</code> = مكوّن دومين مو متحكم.",
    "sum.m22_cx_dn_w": "الجذر في <code>DirectoryEntry</code> وفلاتر البحث نبنيهم على الـ <code>DN</code>.",
    "sum.m22_cx_user_t": "<strong>كائن مستخدم (<code>User</code>)</strong>",
    "sum.m22_cx_user_d": "حساب شخص أو خدمة في الدومين، تعدّده بـ <code>net user /domain</code> أو <code>Get-NetUser</code>.",
    "sum.m22_cx_user_w": "هدفك تعرف عضوياته وصلاحياته وجلساته على الأجهزة.",
    "sum.m22_cx_computer_t": "<strong>كائن جهاز (<code>Computer</code>)</strong>",
    "sum.m22_cx_computer_d": "حساب الجهاز في <code>AD</code> (غالبا ينتهي بـ <code>$</code>)، وفيه خصائص مثل <code>operatingSystem</code>.",
    "sum.m22_cx_computer_w": "<code>Get-NetComputer</code> يكشف الأنظمة القديمة والجديدة ويوجّهك لأدوات الجلسات.",
    "sum.m22_cx_group_t": "<strong>كائن قروب (<code>Group</code>)</strong>",
    "sum.m22_cx_group_d": "قروب عضوية يعطي صلاحيات جماعية، مثل <code>Domain Admins</code> أو قروبات أقسام.",
    "sum.m22_cx_group_w": "عضويتك أو <code>GenericAll</code> على قروب يغيّر مسار الهجوم على طول.",
    "sum.m22_cx_ou_t": "<strong>وحدة تنظيمية (<code>OU</code>)</strong>",
    "sum.m22_cx_ou_d": "حاوية تنظّم الكائنات وتربط سياسات القروب (<code>GPO</code>) فيها.",
    "sum.m22_cx_ou_w": "تطلع في الـ <code>DN</code>؛ تفيدك تعرف وين تنطبق السياسات.",
    "sum.m22_cx_gpo_t": "<strong>سياسة قروب (<code>GPO</code>)</strong>",
    "sum.m22_cx_gpo_d": "حزمة إعدادات تنطبق على مستخدمين وأجهزة عن طريق الـ <code>OU</code>، وأجزاء منها تنخزن في <code>SYSVOL</code>.",
    "sum.m22_cx_gpo_w": "ملفات <code>GPP</code> القديمة داخل السياسات ممكن تحمل <code>cpassword</code>.",
    "sum.m22_cx_attrs_t": "<strong>الخصائص (<code>Attributes</code>)</strong>",
    "sum.m22_cx_attrs_d": "حقول على الكائن: <code>samAccountName</code>، <code>memberOf</code>، <code>operatingSystem</code>، <code>servicePrincipalName</code>، <code>pwdLastSet</code>، <code>lastLogon</code>.",
    "sum.m22_cx_attrs_w": "<code>PowerView</code>/<code>DirectorySearcher</code> تختار الخصائص؛ ركّز على اللي يفتح مسار.",
    "sum.m22_cx_sid_t": "<strong>المعرّف (<code>SID</code>) و<code>RID</code></strong>",
    "sum.m22_cx_sid_d": "<code>SID</code> الدومين + <code>RID</code> يميّزون الحساب. <code>Convert-SidToName</code> يحوّل الـ <code>SID</code> لاسم مقروء.",
    "sum.m22_cx_sid_w": "مخرجات <code>Get-ObjectAcl</code> تعرض <code>SID</code>؛ ما تستغل قبل ما تعرف الاسم.",
    "sum.m22_cx_da_t": "<strong><code>Domain Admins</code> و<code>Enterprise Admins</code></strong>",
    "sum.m22_cx_da_d": "قروبات صلاحية عالية في الدومين (والغابة لـ <code>Enterprise Admins</code>). الهدف النهائي الشائع في اللاب.",
    "sum.m22_cx_da_w": "<code>BloodHound</code>: أقصر مسار لهم؛ بيدك: عضوية مباشرة + متداخلة.",
    "sum.m22_cx_nested_t": "<strong>القروبات المتداخلة (<code>Nested groups</code>)</strong>",
    "sum.m22_cx_nested_d": "قروب داخل قروب؛ الصلاحية تتوارث بالسلسلة.",
    "sum.m22_cx_nested_w": "<code>net.exe</code> ما يفك التداخل؛ استخدم <code>Get-DomainGroupMember -Recurse</code>.",
    "sum.m22_cx_spn_t": "<strong>حساب خدمة و<code>SPN</code> (<code>ServicePrincipalName</code>)</strong>",
    "sum.m22_cx_spn_d": "<code>SPN</code> يربط خدمة بحساب. التعداد: <code>setspn -L</code> / <code>Get-NetUser -SPN</code> / <code>GetUserSPNs.py</code> بدون <code>-request</code>.",
    "sum.m22_cx_spn_w": "<code>-request</code> = <code>Kerberoasting</code> (وحدة لاحقة). <code>MSA</code>/<code>gMSA</code> حسابات خدمة مدارة؛ تعاملها خاص.",
    "sum.m22_cx_acl_t": "<strong><code>ACL</code> / <code>ACE</code> / <code>access token</code></strong>",
    "sum.m22_cx_acl_d": "<code>ACL</code> قائمة من <code>ACE</code> على الكائن؛ ويندوز يقارنها بتوكن الوصول. حقوق خطرة على المهاجم: <code>GenericAll</code>، <code>GenericWrite</code>، <code>WriteOwner</code>، <code>WriteDACL</code>، <code>AllExtendedRights</code>، <code>ForceChangePassword</code>، <code>Self</code>.",
    "sum.m22_cx_acl_w": "<code>Get-ObjectAcl</code> + <code>Convert-SidToName</code>؛ بعد التجربة نظّف (<code>/del</code>).",
    "sum.m22_cx_sess_t": "<strong>الجلسات (<code>Sessions</code> / <code>logged-on users</code>)</strong>",
    "sum.m22_cx_sess_d": "مين مسجّل على الجهاز الحين. تجمعها واجهات مثل <code>NetSessionEnum</code> و<code>NetWkstaUserEnum</code> و<code>Remote Registry</code>.",
    "sum.m22_cx_sess_w": "جلسة أدمن على جهاز تملك عليه <code>AdminTo</code> = مسار سرقة كريدنشالز. على ويندوز جديد ممكن يفشل <code>Get-NetSession</code>.",
    "sum.m22_cx_sysvol_t": "<strong><code>SYSVOL</code> و<code>GPP</code></strong>",
    "sum.m22_cx_sysvol_d": "مشاركة دومين كل مستخدمي الدومين يقرونها عادة. <code>GPP</code> القديم ممكن يخزّن <code>cpassword</code> بمفتاح <code>AES</code> منشور.",
    "sum.m22_cx_sysvol_w": '<code>findstr cpassword</code> ثم <code>gpp-decrypt "****"</code>؛ ما تلصق السر في الملاحظات.',
    "sum.m22_cx_bh_t": "<strong>عقدة وحافة و<code>owned</code> في <code>BloodHound</code></strong>",
    "sum.m22_cx_bh_d": "العقدة = مستخدم/جهاز/قروب. الحافة = علاقة مثل <code>AdminTo</code>، <code>HasSession</code>، <code>MemberOf</code>. <code>owned</code> = اللي تحت سيطرتك.",
    "sum.m22_cx_bh_w": "علّم <code>owned</code> قبل <code>Shortest Paths from Owned</code>؛ أكّد الحواف بيدك لو شاك.",
    "sum.m22_gold_h": "3 · الشروط الذهبية (<code>Golden conditions</code>)",
    "sum.m22_gold_lead": "قلب الملخص: لو تحقّق الشرط ← اختر الأداة. ما تحفظ الأوامر قبل ما تحفظ القرار.",
    "sum.m22_g_th1": "إذا عندك…",
    "sum.m22_g_th2": "استخدم…",
    "sum.m22_g_th3": "شرط حاجز / ملاحظة",
    "sum.m22_g1a": "جلسة مستخدم دومين بدون أدمن محلي، وتبي قائمة سريعة للمستخدمين والقروبات",
    "sum.m22_g1b": "<code>net user /domain</code> و<code>net group /domain</code> (بعدين قروب محدد)",
    "sum.m22_g1c": "<code>net.exe</code> ما يفك القروبات المتداخلة",
    "sum.m22_g2a": "تحتاج <code>PDC</code> أو <code>DN</code> تبني مسار <code>LDAP</code> ديناميكي",
    "sum.m22_g2b": "<code>[System.DirectoryServices.ActiveDirectory.Domain]::GetCurrentDomain()</code> → <code>PdcRoleOwner</code>، و<code>([adsi]'').distinguishedName</code>",
    "sum.m22_g2c": "أو حمّل <code>PowerView</code> واختصر الطريق",
    "sum.m22_g3a": "<code>PowerView</code> محمّل وتبي تعداد أعمق من <code>net.exe</code>",
    "sum.m22_g3b": "<code>Get-NetUser</code> / <code>Get-NetGroup</code> / <code>Get-NetComputer</code> (أو الأسماء الجديدة <code>Get-Domain*</code>)",
    "sum.m22_g3c": "للعضوية المتداخلة: <code>Get-DomainGroupMember -Recurse</code>",
    "sum.m22_g4a": "تبي تعرف وين حسابك أدمن محلي",
    "sum.m22_g4b": "<code>Find-LocalAdminAccess</code>، أو من <code>Kali</code>: <code>nxc smb</code> ودور على <code>Pwn3d!</code>",
    "sum.m22_g4c": "<code>Pwn3d!</code> = أدمن محلي على ذاك الجهاز، مو بالضرورة <code>Domain Admin</code>",
    "sum.m22_g5a": "<code>Get-NetSession</code> رجع فاضي على جهاز جديد (<code>Win10 ~1709+</code> / <code>Server 2019</code>)",
    "sum.m22_g5b": "<code>PsLoggedOn</code> أو <code>nxc smb $target -u $user -p '$pass' --loggedon-users</code>",
    "sum.m22_g5c": "الفراغ مو معناه ما في جلسات؛ <code>PsLoggedOn</code> يبي <code>Remote Registry</code> شغّال",
    "sum.m22_g6a": "تعرف اسم حساب وتبي <code>SPN</code> (تعداد بس)",
    "sum.m22_g6b": "<code>setspn -L &lt;account&gt;</code> أو <code>Get-NetUser -SPN</code>؛ من <code>Kali</code>: <code>GetUserSPNs.py</code> <strong>بدون</strong> <code>-request</code>",
    "sum.m22_g6c": "<code>-request</code> = <code>Kerberoasting</code> (وحدة لاحقة)، ما تخلطه مع التعداد",
    "sum.m22_g7a": "لقيت <code>GenericAll</code> / <code>GenericWrite</code> / <code>WriteDACL</code> / <code>WriteOwner</code> / <code>ForceChangePassword</code> / <code>Self</code> على كائن",
    "sum.m22_g7b": "<code>Get-ObjectAcl</code> + <code>Convert-SidToName</code>، وبعدين استغل حسب الحق (مثل <code>net group ... /add /domain</code> لو على قروب)",
    "sum.m22_g7c": "بعد التجربة: نظّف على طول (<code>/del /domain</code>)؛ ما تترك أثر عضوية",
    "sum.m22_g8a": "<code>SYSVOL</code> مقروء (عادة كل مستخدمي الدومين)",
    "sum.m22_g8b": '<code>findstr /S /I cpassword \\\\...\\sysvol\\...\\*.xml</code> ثم <code>gpp-decrypt "****"</code>',
    "sum.m22_g8c": "مفتاح <code>AES-256</code> لـ <code>GPP</code> منشور؛ تأكّد الحساب لسه شغّال بعد الفك",
    "sum.m22_g9a": "تبي مشاركات فيها ملفات أو كريدنشالز واضحة",
    "sum.m22_g9b": "<code>Find-DomainShare</code> (اختياري <code>-CheckShareAccess</code>) أو <code>nxc smb ... --shares</code>",
    "sum.m22_g9c": "اقرأ الملفات؛ ما تلصق كلمات المرور في الملاحظات العامة",
    "sum.m22_g10a": "جلسة على ويندوز منضم للدومين وتقدر تشغّل جامع",
    "sum.m22_g10b": "<code>Import-Module .\\Sharphound.ps1</code> ثم <code>Invoke-BloodHound -CollectionMethod All</code>",
    "sum.m22_g10c": "جلسات عابرة؟ أضف <code>-Loop</code> مع <code>-LoopDuration</code>/<code>-LoopInterval</code>؛ الضجيج عالي",
    "sum.m22_g11a": "على <code>Kali</code> بدون تشغيل على الهدف",
    "sum.m22_g11b": "<code>bloodhound-python -d $domain -u $user -p '$pass' -c all</code> (أو مع <code>-dc</code>/<code>-gc</code>)",
    "sum.m22_g11c": "يبي كريدنشالز صحيحة + <code>LDAP</code> <code>389</code>/<code>636</code> للـ <code>DC</code> + حل <code>DNS</code> (أو مرّر <code>-dc</code>/<code>-ns</code>)",
    "sum.m22_g12a": "رفعت <code>.zip</code> لـ <code>BloodHound</code> وتدور مسار",
    "sum.m22_g12b": "أول <code>Administration</code> → <code>Data Quality</code>؛ بعدين <code>Find Shortest Paths to Domain Admins</code> أو بعد ما تعلّم <code>owned</code>: <code>Shortest Paths from Owned to Domain</code>",
    "sum.m22_g12c": "بدون <code>owned</code> يطلع <code>No results match your criteria</code>؛ أكّد حواف مثل <code>AdminTo</code> بيدك بـ <code>Find-LocalAdminAccess</code>",
    "sum.m22_mind_h": "4 · طريقة التفكير في اللاب (<code>Lab mindset</code>)",
    "sum.m22_mind_lead": "اسأل بالترتيب. كل جواب يفتح الخطوة اللي بعدها أو يقفل مسار. لا تقفز لـ <code>BloodHound</code> قبل ما تعرف مين أنت ووين واقف.",
    "sum.m22_m_th1": "السؤال",
    "sum.m22_m_th2": "وش تجمع",
    "sum.m22_m_th3": "وش يعني الناتج",
    "sum.m22_m1t": "1 · مين أنا؟",
    "sum.m22_m1a": "قروباتك المباشرة والمتداخلة (<code>net user $user /domain</code>، وبعدين <code>Get-DomainGroupMember -Recurse</code> للقروبات القوية).",
    "sum.m22_m1n": "لو طلعت في قروب قوي بدري، صغّر هدف التعداد حول اللي يفتحه القروب.",
    "sum.m22_m2t": "2 · وش الدومين ومين الـ <code>DC</code>؟",
    "sum.m22_m2a": "<code>GetCurrentDomain</code> / <code>PdcRoleOwner</code> / <code>DN</code>، أو <code>Get-NetDomain</code>.",
    "sum.m22_m2n": "بدون اسم دومين و<code>DC</code> مضمون بتفشل أدوات <code>Kali</code> و<code>BloodHound</code> بعدين.",
    "sum.m22_m3t": "3 · مين المستخدمين والقروبات؟",
    "sum.m22_m3a": "<code>net.exe</code> للمسح السريع، وبعدين <code>PowerView</code> للخصائص (<code>admincount</code>، <code>pwdlastset</code>، <code>memberof</code>).",
    "sum.m22_m3n": "قائمة <code>Domain Admins</code> المباشرة القصيرة ما تنفي مسار؛ فك التداخل.",
    "sum.m22_m4t": "4 · وش الأجهزة وإصداراتها؟",
    "sum.m22_m4a": "<code>Get-NetComputer | select dnshostname,operatingsystem,operatingsystemversion</code>.",
    "sum.m22_m4n": "الأنظمة الأقدم غالبا أضعف دفاعا؛ الجديدة تكسر افتراضات <code>Get-NetSession</code>.",
    "sum.m22_m5t": "5 · وين أنا أدمن محلي؟",
    "sum.m22_m5a": "<code>Find-LocalAdminAccess</code> / <code>nxc</code> → <code>Pwn3d!</code>.",
    "sum.m22_m5n": "كل جهاز هنا مرشّح لسرقة جلسات أو تنفيذ كود؛ انتقل فورا للسؤال 6 عليه.",
    "sum.m22_m6t": "6 · مين مسجّل دخوله ووين؟",
    "sum.m22_m6a": "<code>Get-NetSession</code> إذا نفع؛ وإلا <code>PsLoggedOn</code> / <code>nxc --loggedon-users</code>.",
    "sum.m22_m6n": "جلسة أدمن على جهاز تملك عليه <code>AdminTo</code> = مسار ساخن لسرقة كريدنشالز.",
    "sum.m22_m7t": "7 · مين حسابات الخدمة (<code>SPN</code>)؟",
    "sum.m22_m7a": "<code>Get-NetUser -SPN</code> / <code>setspn -L</code> / <code>GetUserSPNs.py</code> بدون <code>-request</code>.",
    "sum.m22_m7n": "سجّلها للوحدات اللي بعد (<code>Kerberoasting</code>)؛ هنا تعداد بس.",
    "sum.m22_m8t": "8 · مين عنده حقوق خطرة على كائنات مهمة؟",
    "sum.m22_m8a": "<code>Get-ObjectAcl</code> + <code>Convert-SidToName</code> على قروبات ومستخدمين لافتين.",
    "sum.m22_m8n": "حق مثل <code>GenericAll</code> على قروب = عضوية تقدر تضيفها؛ جرّب ونظّف.",
    "sum.m22_m9t": "9 · وش في المشاركات و<code>SYSVOL</code>؟",
    "sum.m22_m9a": "<code>Find-DomainShare</code>، <code>findstr cpassword</code>، وقراءة الملفات المشتركة.",
    "sum.m22_m9n": "كريد جديد ← أعد السؤال 1 و5 و11 بهالحساب.",
    "sum.m22_m10t": "10 · كيف أربط كل هذا بصريا؟",
    "sum.m22_m10a": "<code>SharpHound</code> أو <code>bloodhound-python</code> → ارفع → <code>Data Quality</code> → أقصر المسارات.",
    "sum.m22_m10n": "علّم كل شي تحت يدك <code>owned</code> قبل <code>Shortest Paths from Owned</code>.",
    "sum.m22_m11t": "11 · بعد كل كريد جديد؟",
    "sum.m22_m11a": "أعد الجمع، علّم <code>owned</code>، أعد أقصر مسار، وركّز على <code>GenericAll</code> / <code>WriteMembers</code> / الجلسات.",
    "sum.m22_m11n": "اللاب يتغيّر مع كل حساب؛ ما تعتمد على لقطة وحدة قديمة.",
    "sum.m22_cmds_h": "5 · الأوامر المختارة (<code>Key commands</code>)",
    "sum.m22_cmds_lead": "ثمانية أوامر مهمة بس. الباقي في دروس الوحدة. المتغيرات عناصر وهمية.",
    "sum.m22_c1f": "<strong>ركّز على:</strong> أسماء المستخدمين والقروبات؛ عضوية <code>Domain Admins</code> المباشرة بس هنا.",
    "sum.m22_c2f": "<strong>ركّز على:</strong> <code>operatingsystemversion</code>؛ الأرقام العالية تعني إن <code>Get-NetSession</code> ممكن يفشل.",
    "sum.m22_c3f": "<strong>ركّز على:</strong> كل hostname يطلع هنا جهاز تملك عليه أدمن محلي الحين.",
    "sum.m22_c4f": "<strong>ركّز على:</strong> لو الناتج فاضي على جهاز جديد، انتقل فورا للبديل؛ ما تقفل مسار الجلسات.",
    "sum.m22_c5f": "<strong>ركّز على:</strong> <code>samaccountname</code> و<code>serviceprincipalname</code>؛ ما تستخدم <code>-request</code> هنا.",
    "sum.m22_c6f": "<strong>ركّز على:</strong> <code>ActiveDirectoryRights</code> + حوّل <code>SID</code> لاسم بشري قبل أي <code>/add</code>.",
    "sum.m22_c7f": "<strong>ركّز على:</strong> قيمة <code>cpassword</code> تتفك بمفتاح علني؛ جرّب المصادقة بعد الفك وما تلصق السر.",
    "sum.m22_c8f": "<strong>ركّز على:</strong> سطر <code>Enumeration finished</code> واسم ملف الـ <code>.zip</code>؛ لجلسات العابرة أضف <code>-Loop</code>.",
    "sum.m22_traps_h": "6 · الفخوخ (<code>Traps</code>)",
    "sum.m22_t1": "<strong>1 ·</strong> تحسب <code>Get-NetSession</code> الفاضي دليل إنه ما في جلسات على ويندوز جديد.",
    "sum.m22_t2": "<strong>2 ·</strong> تضيف نفسك لقروب بعد <code>GenericAll</code> وتنسى <code>net group ... /del /domain</code>.",
    "sum.m22_t3": "<strong>3 ·</strong> تشغّل <code>Shortest Paths from Owned</code> بدون ما تعلّم <code>owned</code> وبعدين تستبعد <code>BloodHound</code>.",
    "sum.m22_t4": "<strong>4 ·</strong> تعتمد على لقطة <code>SharpHound</code> وحدة بينما جلسات الأدمن تطلع وتختفي.",
    "sum.m22_t5": '<strong>5 ·</strong> تعتمد على <code>net group "Domain Admins" /domain</code> لوحده رغم إن التداخل مخفي عن <code>net.exe</code>.',
    "sum.m22_links_h": "7 · روابط (<code>Links</code>)",
    "sum.m22_links": 'الدروس: <a href="#m22-g1">22.1</a> · <a href="#m22-g2">22.2</a> · <a href="#m22-g3">22.3</a> · <a href="#m22-g4">22.4</a> · <a href="#m22-g5">22.5</a> · التفاصيل: <a href="#m22-g2-1"><code>net.exe</code></a> · <a href="#m22-g2-4"><code>PowerView</code></a> · <a href="#m22-g3-2">جلسات وأدمن</a> · <a href="#m22-g3-3"><code>SPN</code></a> · <a href="#m22-g3-4"><code>ACL</code></a> · <a href="#m22-g3-5">مشاركات</a> · <a href="#m22-g4-1"><code>SharpHound</code></a> · <a href="#m22-g4-2"><code>BloodHound</code></a>. السيناريو: <a href="#sc-s11">سيناريو 11</a>.',
    "cmt.590": "# مسح سريع للمستخدمين وقروب <code>DA</code> المباشر",
    "cmt.591": "# أنظمة التشغيل وأرقام البناء",
    "cmt.592": "# وين نحن أدمن محلي",
    "cmt.593": "# جلسات؛ لو فشل روح للبديل",
    "cmt.594": "# بديل الجلسات من <code>Kali</code>",
    "cmt.595": "# تعداد <code>SPN</code> بس (بدون <code>Kerberoast</code>)",
    "cmt.596": "# مين عنده <code>GenericAll</code> على القروب",
    "cmt.597": "# فك <code>cpassword</code> (ما تلصق القيمة الحقيقية)",
    "cmt.598": "# جمع <code>BloodHound</code> من ويندوز",
    "cmt.599": "# جمع <code>BloodHound</code> من <code>Kali</code>",
}


def load_i18n(html: str) -> tuple[dict, dict, int, int]:
    m = re.search(r"var I18N = (\{.*?\});\s*\n\s*var M16_SUBS", html, re.DOTALL)
    if not m:
        sys.exit("I18N block not found")
    start, end = m.start(1), m.end(1)
    data = json.loads(m.group(1))
    return data, data, start, end


def extract_article(html: str, module: str) -> tuple[str, int, int]:
    needle = f'<article class="sum-module" data-sum-module="{module}">'
    start = html.index(needle)
    i = start
    depth = 0
    while i < len(html):
        if html[i : i + 8] == "<article":
            depth += 1
        elif html[i : i + 10] == "</article>":
            depth -= 1
            if depth == 0:
                end = i + len("</article>")
                return html[start:end], start, end
        i += 1
    raise RuntimeError("article end not found")


def set_inner_html_balanced(fragment: str, key: str, new_inner: str) -> str:
    pat = re.compile(
        rf'<(?P<tag>\w+)(?P<attrs>[^>]*\sdata-i18n="{re.escape(key)}"[^>]*)>',
        re.DOTALL,
    )
    m = pat.search(fragment)
    if not m:
        return fragment
    tag = m.group("tag")
    open_end = m.end()
    depth = 1
    i = open_end
    close_pat = re.compile(rf"</{re.escape(tag)}>|<{re.escape(tag)}(?:\s|>)")
    while i < len(fragment) and depth:
        next_close = fragment.find(f"</{tag}>", i)
        next_open = fragment.find(f"<{tag}", i)
        if next_close == -1:
            raise RuntimeError(f"unclosed tag for {key}")
        if next_open != -1 and next_open < next_close:
            depth += 1
            i = next_open + len(tag) + 1
            continue
        depth -= 1
        if depth == 0:
            return fragment[:open_end] + new_inner + fragment[next_close:]
        i = next_close + len(tag) + 3
    return fragment


def sync_article_inline(html: str, ar: dict[str, str], keys: list[str], module: str = "22") -> str:
    article, start, end = extract_article(html, module)
    for key in keys:
        if key not in ar:
            continue
        while True:
            nxt = set_inner_html_balanced(article, key, ar[key])
            if nxt == article:
                break
            article = nxt
    for ck in [f"cmt.{n}" for n in range(590, 600)]:
        if ck in ar:
            # cmt spans may repeat; replace all
            while True:
                nxt = set_inner_html_balanced(article, ck, ar[ck])
                if nxt == article:
                    break
                article = nxt
    return html[:start] + article + html[end:]


def sync_jump_link(html: str, ar: dict[str, str]) -> str:
    key = "m22.sum_link"
    if key not in ar:
        return html
    return set_inner_html_balanced(html, key, ar[key])


def main() -> None:
    before_path = Path("/tmp/m22_ar_before.json")
    before_keys = set(json.loads(before_path.read_text(encoding="utf-8")).keys())
    rewrite_keys = {k for k in REWRITES if k.startswith("sum.m22") or k == "m22.sum_link"}
    missing = before_keys - rewrite_keys
    extra = rewrite_keys - before_keys
    if missing:
        sys.exit(f"Missing rewrites for: {sorted(missing)}")
    if extra:
        sys.exit(f"Unexpected keys: {sorted(extra)}")

    html = INDEX.read_text(encoding="utf-8")
    i18n, _, i18n_start, i18n_end = load_i18n(html)

    for k, v in REWRITES.items():
        i18n["ar"][k] = v

    new_i18n = json.dumps(i18n, ensure_ascii=False, separators=(", ", ": "))
    html = html[:i18n_start] + new_i18n + html[i18n_end:]

    keys = sorted(rewrite_keys)
    html = sync_jump_link(html, i18n["ar"])
    html = sync_article_inline(html, i18n["ar"], keys, module="22")

    INDEX.write_text(html, encoding="utf-8")
    NAJDI_JSON.write_text(
        json.dumps({k: REWRITES[k] for k in sorted(rewrite_keys)}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Updated {len(REWRITES)} AR strings in {INDEX}")


if __name__ == "__main__":
    main()