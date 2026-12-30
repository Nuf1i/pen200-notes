#!/usr/bin/env python3
"""One-off patch: add Labs section with PDF viewer to index.html."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"

LABS_CSS = """
  /* ===== Labs PDF viewer ===== */
  #labs .lab-toolbar{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin:0 0 16px}
  #labs .lab-open{font-family:var(--mono);font-size:.82rem;padding:6px 12px;border-radius:8px;
    border:1px solid var(--border);background:var(--panel2);color:var(--accent)}
  #labs .lab-open:hover{border-color:var(--accent2);text-decoration:none}
  #labs .lab-frame-wrap{
    border:1px solid var(--border);border-radius:12px;overflow:hidden;background:var(--panel);
    min-height:min(82vh,900px)
  }
  #labs .lab-frame{width:100%;height:min(82vh,900px);border:0;display:block;background:#0a0e14}
  #labs .subnav a.active{color:var(--accent)}
  @media (max-width:640px){#labs .lab-frame,#labs .lab-frame-wrap{min-height:70vh;height:70vh}}
"""

LABS_HTML = """
<!-- ---------- LABS (practice walkthrough PDFs) ---------- -->
<section class="section" id="labs">
<h1 data-i18n="labs.title" data-i18n-html="1"><span class="mnum">L ·</span> Practice labs · مختبرات تطبيقية</h1>
<p class="lead" data-i18n="labs.lead">Dark-mode walkthrough PDFs for PEN-200 practice labs. Pick a lab from the sidebar.</p>
<div class="lab-toolbar">
<a class="lab-open" id="labPdfOpen" href="labs/lab01-srv01-walkthrough-darkmode.pdf" target="_blank" rel="noopener" data-i18n="labs.open_pdf">Open PDF in new tab</a>
</div>
<div class="lab-frame-wrap">
<iframe class="lab-frame" id="labPdfFrame" title="Lab walkthrough PDF" src="labs/lab01-srv01-walkthrough-darkmode.pdf"></iframe>
</div>
</section>
"""

LABS_SUBS = {
    "ar": [
        ["labs-lab01", "Lab 01 · SRV01"],
        ["labs-lab02", "Lab 02 · DC01"],
        ["labs-lab03", "Lab 03 · WEB01"],
        ["labs-lab04", "Lab 04 · DEVBOX"],
        ["labs-lab05", "Lab 05 · INTRANET"],
        ["labs-lab06", "Lab 06 · CORP AD pivot"],
        ["labs-lab07", "Lab 07 · ACME double pivot"],
        ["labs-m17", "Module 17 · Windows privesc"],
        ["labs-m18", "Module 18 · Linux privesc"],
    ],
    "en": [
        ["labs-lab01", "Lab 01 · SRV01"],
        ["labs-lab02", "Lab 02 · DC01"],
        ["labs-lab03", "Lab 03 · WEB01"],
        ["labs-lab04", "Lab 04 · DEVBOX"],
        ["labs-lab05", "Lab 05 · INTRANET"],
        ["labs-lab06", "Lab 06 · CORP AD pivot"],
        ["labs-lab07", "Lab 07 · ACME double pivot"],
        ["labs-m17", "Module 17 · Windows privesc"],
        ["labs-m18", "Module 18 · Linux privesc"],
    ],
}

LABS_BY_ID_JS = """
  var LABS_BY_ID={
    lab01:{pdf:'labs/lab01-srv01-walkthrough-darkmode.pdf',titleKey:'labs.lab01_title'},
    lab02:{pdf:'labs/lab02-dc01-walkthrough-darkmode.pdf',titleKey:'labs.lab02_title'},
    lab03:{pdf:'labs/lab03-web01-walkthrough-darkmode.pdf',titleKey:'labs.lab03_title'},
    lab04:{pdf:'labs/lab04-devbox-walkthrough-darkmode.pdf',titleKey:'labs.lab04_title'},
    lab05:{pdf:'labs/lab05-intranet-walkthrough-darkmode.pdf',titleKey:'labs.lab05_title'},
    lab06:{pdf:'labs/lab06-corp-adpivot-walkthrough-darkmode.pdf',titleKey:'labs.lab06_title'},
    lab07:{pdf:'labs/lab07-acme-doublepivot-walkthrough-darkmode.pdf',titleKey:'labs.lab07_title'},
    m17:{pdf:'labs/module17-windows-privesc-darkmode.pdf',titleKey:'labs.m17_title'},
    m18:{pdf:'labs/module18-linux-privesc-darkmode.pdf',titleKey:'labs.m18_title'}
  };
  function showLab(labId){
    var meta=LABS_BY_ID[labId];
    if(!meta){labId='lab01';meta=LABS_BY_ID.lab01;}
    var iframe=document.getElementById('labPdfFrame');
    var link=document.getElementById('labPdfOpen');
    var dict=I18N[currentLang]||{};
    if(iframe) iframe.src=meta.pdf;
    if(link) link.href=meta.pdf;
    document.querySelectorAll('.subnav a[href^="#labs-"]').forEach(function(a){
      a.classList.toggle('active', a.getAttribute('href')==='#labs-'+labId);
    });
  }
"""

NAV_BLOCK = """
  // Study section: Practice lab PDFs
  (function(){
    var li=document.createElement('li');
    var a=document.createElement('a');
    a.href='#labs'; a.dataset.target='labs'; a.className='study-link'; a.dataset.navLabel='labs.nav_label';
    a.innerHTML='<span class="num">L</span><span>'+(I18N[currentLang]['labs.nav_label']||'Labs')+'</span>';
    li.appendChild(a);
    var sub=document.createElement('ul'); sub.className='subnav'; sub.style.display='none';
    (FILLED.labs||[]).forEach(function(s){
      var sl=document.createElement('li');
      sl.innerHTML='<a href="#'+s[0]+'">'+s[1]+'</a>';
      sub.appendChild(sl);
    });
    li.appendChild(sub);
    nav.appendChild(li);
  })();
"""

I18N_PATCH_AR = {
    "labs.nav_label": "المختبرات",
    "labs.title": '<span class="mnum">L ·</span> مختبرات تطبيقية · Practice labs',
    "labs.lead": "ملفات PDF للمختبرات (وضع داكن). اختر مختبرًا من الشريط الجانبي.",
    "labs.open_pdf": "فتح PDF في تبويب جديد",
    "labs.lab01_title": "Lab 01 · SRV01",
    "labs.lab02_title": "Lab 02 · DC01",
    "labs.lab03_title": "Lab 03 · WEB01",
    "labs.lab04_title": "Lab 04 · DEVBOX",
    "labs.lab05_title": "Lab 05 · INTRANET",
    "labs.lab06_title": "Lab 06 · CORP AD pivot",
    "labs.lab07_title": "Lab 07 · ACME double pivot",
    "labs.m17_title": "Module 17 · Windows privesc",
    "labs.m18_title": "Module 18 · Linux privesc",
}

I18N_PATCH_EN = {
    "labs.nav_label": "Labs",
    "labs.title": '<span class="mnum">L ·</span> Practice labs · مختبرات تطبيقية',
    "labs.lead": "Dark-mode walkthrough PDFs for PEN-200 practice labs. Pick a lab from the sidebar.",
    "labs.open_pdf": "Open PDF in new tab",
    "labs.lab01_title": "Lab 01 · SRV01",
    "labs.lab02_title": "Lab 02 · DC01",
    "labs.lab03_title": "Lab 03 · WEB01",
    "labs.lab04_title": "Lab 04 · DEVBOX",
    "labs.lab05_title": "Lab 05 · INTRANET",
    "labs.lab06_title": "Lab 06 · CORP AD pivot",
    "labs.lab07_title": "Lab 07 · ACME double pivot",
    "labs.m17_title": "Module 17 · Windows privesc",
    "labs.m18_title": "Module 18 · Linux privesc",
}


def inject_i18n(html: str) -> str:
    def patch_lang(lang: str, extra: dict[str, str]) -> str:
        blob = json.dumps(extra, ensure_ascii=False)[1:-1]  # without outer braces
        needle = f'"{lang}":{{'
        pos = html.find(needle)
        if pos < 0:
            raise SystemExit(f"Could not find I18N.{lang}")
        insert_at = pos + len(needle)
        return html[:insert_at] + blob + "," + html[insert_at:]

    html = patch_lang("ar", I18N_PATCH_AR)
    html = patch_lang("en", I18N_PATCH_EN)
    return html


def main() -> None:
    html = INDEX.read_text(encoding="utf-8")
    if 'id="labs"' in html:
        print("Labs section already present; skipping.")
        return

    # CSS before </style>
    if LABS_CSS.strip() not in html:
        html = html.replace("</style>", LABS_CSS + "</style>", 1)

    # HTML before placeholder
    marker = '<section class="section" id="placeholder">'
    if marker not in html:
        raise SystemExit("placeholder section not found")
    html = html.replace(marker, LABS_HTML + "\n" + marker, 1)

    # LABS_SUBS after SUMMARIES_SUBS_I18N block (before MODULES or next var)
    subs_js = "  var LABS_SUBS_I18N=" + json.dumps(LABS_SUBS, ensure_ascii=False) + ";\n"
    html = html.replace(
        "  var SUMMARIES_SUBS_I18N=",
        subs_js + "  var SUMMARIES_SUBS_I18N=",
        1,
    )

    # currentSubs: add labs
    html = html.replace(
        "summaries: SUMMARIES_SUBS_I18N[lang]};",
        "summaries: SUMMARIES_SUBS_I18N[lang], labs: LABS_SUBS_I18N[lang]};",
        1,
    )

    # subsKey
    html = html.replace(
        "if(target === 'cards') return 'cards';",
        "if(target === 'cards') return 'cards';\n    if(target === 'labs') return 'labs';",
        1,
    )

    # LABS_BY_ID + showLab before MODULES
    html = html.replace("  var MODULES=[", LABS_BY_ID_JS + "\n  var MODULES=[", 1)

    # Nav after cards block
    cards_nav_end = "    nav.appendChild(li);\n  })();\n\n  function showModule(id){"
    if cards_nav_end not in html:
        raise SystemExit("cards nav anchor not found")
    html = html.replace(
        cards_nav_end,
        "    nav.appendChild(li);\n  })();\n" + NAV_BLOCK + "\n  function showModule(id){",
        1,
    )

    # applyLang: refresh labs title when active
    html = html.replace(
        "if(typeof window.cardsRender === 'function') window.cardsRender();",
        "if(typeof window.cardsRender === 'function') window.cardsRender();\n"
        "    var labsSec=document.getElementById('labs');\n"
        "    if(labsSec&&labsSec.classList.contains('active')){\n"
        "      var lh=(location.hash||'').slice(1);\n"
        "      var lid=(lh==='labs'||lh.indexOf('labs-')!==0)?'lab01':lh.slice(5);\n"
        "      if(typeof showLab==='function') showLab(lid);\n"
        "    }",
        1,
    )

    # routeFromHash
    route_patch = """    } else if(h==='labs' || h.indexOf('labs-')===0){
      showModule('labs');
      var lid=(h==='labs')?'lab01':h.slice(5);
      showLab(lid);"""
    html = html.replace(
        "    } else if(h==='scenarios' || h.indexOf('sc')===0){",
        route_patch + "\n    } else if(h==='scenarios' || h.indexOf('sc')===0){",
        1,
    )

    # Main nav click for labs
    html = html.replace(
        "      showModule(a.dataset.target);\n      history.replaceState(null,'','#'+a.dataset.target);",
        "      showModule(a.dataset.target);\n"
        "      if(a.dataset.target==='labs'){ showLab('lab01'); history.replaceState(null,'','#labs-lab01'); }\n"
        "      else history.replaceState(null,'','#'+a.dataset.target);",
        1,
    )

    html = inject_i18n(html)
    INDEX.write_text(html, encoding="utf-8")
    print("Patched", INDEX)


if __name__ == "__main__":
    main()