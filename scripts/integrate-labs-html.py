#!/usr/bin/env python3
"""Replace Labs PDF viewer in index.html with generated HTML panels."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
GEN_DIR = ROOT / "labs" / "generated"

LABS_CSS = """
  /* ===== Labs HTML walkthroughs ===== */
  #labs .lab-panel{margin-top:8px}
  #labs .lab-panel[hidden]{display:none!important}
  #labs .lab-panel-title{font-size:1.35rem;margin:0 0 12px;color:var(--accent2)}
  #labs .lab-body h2{font-size:1.15rem;margin:1.4rem 0 .6rem;color:var(--accent2)}
  #labs .lab-body h2:first-child{margin-top:0}
  #labs .lab-body p{line-height:1.65;margin:.5rem 0}
  #labs .lab-body pre.lab-output{
    font-family:var(--mono);font-size:.82rem;padding:12px 14px;margin:10px 0;
    border-radius:10px;border:1px solid var(--border);background:var(--panel2);
    overflow-x:auto;white-space:pre-wrap;word-break:break-word
  }
  #labs .lab-pdf-dl{margin:1.5rem 0 0;font-size:.85rem;opacity:.75}
  #labs .lab-pdf-dl a{font-family:var(--mono)}
  #labs .subnav a.active{color:var(--accent)}
"""

LABS_BY_ID_JS = """
  var LABS_BY_ID={
    lab01:{panelId:'labs-lab01'},
    lab02:{panelId:'labs-lab02'},
    lab03:{panelId:'labs-lab03'},
    lab04:{panelId:'labs-lab04'},
    lab05:{panelId:'labs-lab05'},
    lab06:{panelId:'labs-lab06'},
    lab07:{panelId:'labs-lab07'},
    m17:{panelId:'labs-m17'},
    m18:{panelId:'labs-m18'}
  };
  function showLab(labId){
    var meta=LABS_BY_ID[labId];
    if(!meta){labId='lab01';meta=LABS_BY_ID.lab01;}
    document.querySelectorAll('#labs .lab-panel').forEach(function(p){
      p.hidden=(p.id!==meta.panelId);
    });
    document.querySelectorAll('.subnav a[href^="#labs-"]').forEach(function(a){
      a.classList.toggle('active', a.getAttribute('href')==='#labs-'+labId);
    });
    var main=document.querySelector('.main')||document.documentElement;
    try{ main.scrollTop=0; }catch(e){}
  }
"""

I18N_LEAD = {
    "ar": "شروحات المختبرات (HTML) مستخرجة من ملفات المختبر. اختر مختبرًا من الشريط الجانبي.",
    "en": "Lab walkthrough pages extracted from practice lab PDFs. Pick a lab from the sidebar.",
}


def run_generator() -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "labs-pdf-to-html.py")], check=True)


def build_labs_section() -> str:
    parts = [
        "\n<!-- ---------- LABS (practice walkthrough HTML) ---------- -->",
        '<section class="section" id="labs">',
        '<h1 data-i18n="labs.title" data-i18n-html="1">'
        '<span class="mnum">L ·</span> Practice labs · مختبرات تطبيقية</h1>',
        '<p class="lead" data-i18n="labs.lead">Lab walkthrough pages. Pick a lab from the sidebar.</p>',
    ]
    order = ["lab01", "lab02", "lab03", "lab04", "lab05", "lab06", "lab07", "m17", "m18"]
    for lab_id in order:
        frag = (GEN_DIR / f"{lab_id}.html").read_text(encoding="utf-8")
        parts.append(frag)
    parts.append("</section>\n")
    return "\n".join(parts)


def patch_css(html: str) -> str:
    html = re.sub(
        r"\n  /\* ===== Labs PDF viewer ===== \*/.*?"
        r"@media \(max-width:640px\)\{#labs \.lab-frame.*?\}\n",
        "\n",
        html,
        flags=re.DOTALL,
    )
    if "Labs HTML walkthroughs" not in html:
        html = html.replace("</style>", LABS_CSS + "</style>", 1)
    return html


def _replace_labs_block(html: str, new_section: str, marker: str) -> str:
    start = html.find(marker)
    if start < 0:
        return html
    end_marker = '<section class="section" id="placeholder">'
    end = html.find(end_marker, start)
    if end < 0:
        raise SystemExit("placeholder section not found after labs")
    return html[:start] + new_section + "\n" + html[end:]


def patch_labs_section(html: str, new_section: str) -> str:
    for marker in (
        "<!-- ---------- LABS (practice walkthrough PDFs) ---------- -->",
        "<!-- ---------- LABS (practice walkthrough HTML) ---------- -->",
    ):
        patched = _replace_labs_block(html, new_section, marker)
        if patched != html:
            return patched
    return html


def patch_js(html: str) -> str:
    if "function showLab" in html:
        html = re.sub(
            r"var LABS_BY_ID=\{.*?\};\s*function showLab\(labId\)\{.*?\n  \}\n",
            LABS_BY_ID_JS.strip() + "\n",
            html,
            count=1,
            flags=re.DOTALL,
        )
    else:
        html = html.replace("  var MODULES=[", LABS_BY_ID_JS + "\n  var MODULES=[", 1)
    return html


def patch_i18n(html: str) -> str:
    for lang, lead in I18N_LEAD.items():
        html = html.replace(
            f'"labs.lead": "{lead}"',
            f'"labs.lead": "{lead}"',
        )
    for lang, lead in I18N_LEAD.items():
        needle = f'"{lang}":{{'
        pos = html.find(needle)
        if pos < 0:
            continue
        old_ar = "ملفات PDF للمختبرات"
        old_en = "Dark-mode walkthrough PDFs"
        chunk = html[pos : pos + 5000]
        if lang == "ar" and old_ar in chunk:
            html = html.replace(
                '"labs.lead": "ملفات PDF للمختبرات (وضع داكن). اختر مختبرًا من الشريط الجانبي."',
                f'"labs.lead": "{lead}"',
                1,
            )
        if lang == "en" and old_en in chunk:
            html = html.replace(
                '"labs.lead": "Dark-mode walkthrough PDFs for PEN-200 practice labs. Pick a lab from the sidebar."',
                f'"labs.lead": "{lead}"',
                1,
            )
    return html


def remove_open_pdf_i18n(html: str) -> str:
    html = re.sub(r',?\s*"labs\.open_pdf":\s*"[^"]*"\s*,?', ",", html)
    html = html.replace(",,", ",").replace(", ,", ",")
    html = html.replace('", , "', '", "')
    return html


def main() -> None:
    run_generator()
    new_section = build_labs_section()
    html = INDEX.read_text(encoding="utf-8")
    html = patch_css(html)
    patched = patch_labs_section(html, new_section)
    if patched == html:
        raise SystemExit("Could not find labs section to replace")
    html = patched
    html = patch_js(html)
    html = patch_i18n(html)
    html = remove_open_pdf_i18n(html)
    INDEX.write_text(html, encoding="utf-8")
    print("Updated", INDEX)


if __name__ == "__main__":
    main()