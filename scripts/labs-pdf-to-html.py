#!/usr/bin/env python3
"""Extract lab walkthrough PDFs to semantic HTML fragments (pdftotext -layout)."""
from __future__ import annotations

import html
import re
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABS_DIR = ROOT / "labs"
OUT_DIR = ROOT / "labs" / "generated"

LAB_MAP = [
    ("lab01", "lab01-srv01-walkthrough-darkmode.pdf"),
    ("lab02", "lab02-dc01-walkthrough-darkmode.pdf"),
    ("lab03", "lab03-web01-walkthrough-darkmode.pdf"),
    ("lab04", "lab04-devbox-walkthrough-darkmode.pdf"),
    ("lab05", "lab05-intranet-walkthrough-darkmode.pdf"),
    ("lab06", "lab06-corp-adpivot-walkthrough-darkmode.pdf"),
    ("lab07", "lab07-acme-doublepivot-walkthrough-darkmode.pdf"),
    ("m17", "module17-windows-privesc-darkmode.pdf"),
    ("m18", "module18-linux-privesc-darkmode.pdf"),
]

BIDI_CHARS = "".join(
    chr(c)
    for c in (
        0x200E,
        0x200F,
        0x202A,
        0x202B,
        0x202C,
        0x202D,
        0x202E,
        0x2066,
        0x2067,
        0x2068,
        0x2069,
    )
)

CMD_PREFIXES = (
    "nxc ",
    "nmap ",
    "evil-winrm",
    "impacket-",
    "smbclient",
    "curl ",
    "wget ",
    "hashcat",
    "john ",
    "sudo ",
    "python",
    "msfconsole",
    "proxychains",
    "chisel ",
    "ssh ",
    "ldapsearch",
    "certipy",
    "enum4linux",
    "ffuf ",
    "gobuster",
    "feroxbuster",
    "nikto ",
    "sqlmap",
    "responder",
    "ntlmrelayx",
    "secretsdump",
    "reg query",
    "reg save",
    "sc ",
    "wmic ",
    "runas ",
    "accesschk",
    "icacls ",
    "powershell ",
    "rpcclient",
    "proxychains4 ",
    "socat ",
    "rlwrap ",
    "msfvenom",
    "openssl ",
    "tar ",
    "chmod ",
    "chown ",
    "find ",
    "grep ",
    "./",
    "ls ",
    "cat ",
    "cp ",
    "mv ",
    "cd ",
    "export ",
    "uname ",
    "id ",
    "sudo -",
    "dpkg ",
    "apt ",
    "bloodhound",
    "crackmapexec",
    "netexec ",
)

OUTPUT_PREFIXES = (
    "SMB ",
    "WINRM ",
    "LDAP ",
    "HTTP ",
    "PORT ",
    "C:\\",
    "PS C:\\",
    "[+]",
    "Impacket",
    "*Evil-WinRM*",
    "uid=",
    "Connection ",
    "Authentication ",
    "NTLM",
    "Started ",
    "completed ",
    "Guest",
    "Administrator",
    "smb:",
    "rpc:",
)


def strip_bidi(text: str) -> str:
    table = {ord(c): None for c in BIDI_CHARS}
    return text.translate(table)


def fix_arabic_letter_spacing(text: str) -> str:
    """Merge per-glyph spaces common in RTL pdftotext layout output."""
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"([\u0600-\u06FF]) ([\u0600-\u06FF])", r"\1\2", text)
    text = re.sub(r"([\u0600-\u06FF])([A-Za-z0-9@/\\.\(])", r"\1 \2", text)
    text = re.sub(r"([A-Za-z0-9@/\\.\)])([\u0600-\u06FF])", r"\1 \2", text)
    return re.sub(r"  +", " ", text).strip()


def extract_pdf_text(pdf_path: Path) -> str:
    proc = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def normalize_lines(raw: str) -> list[str]:
    lines: list[str] = []
    for line in raw.splitlines():
        line = fix_arabic_letter_spacing(strip_bidi(line.rstrip()))
        if not line.strip():
            lines.append("")
            continue
        # collapse internal runs of spaces from layout
        compact = re.sub(r"[^\S\n]+", " ", line).strip()
        lines.append(compact)
    return lines


def has_arabic(s: str) -> bool:
    return bool(re.search(r"[\u0600-\u06FF]", s))


def is_command_line(line: str) -> bool:
    s = line.strip()
    if not s or len(s) > 600:
        return False
    ascii_letters = sum(1 for c in s if c.isascii() and c.isalpha())
    if ascii_letters < 3:
        return False
    if has_arabic(s) and not re.search(
        r"\b(nxc|nmap|evil-winrm|impacket|smbclient|reg |sc |wmic)\b", s, re.I
    ):
        return False
    low = s.lower()
    if any(low.startswith(p.lower()) for p in CMD_PREFIXES):
        return True
    if re.match(r"^impacket[\w-]+\s", low):
        return True
    if re.match(r"^evil-winrm\b", low):
        return True
    if s.startswith("$ ") or s.startswith("# "):
        return True
    if re.search(r"@[\d.]+", s) and " -" in s and not has_arabic(s):
        return True
    return False


def is_output_line(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if is_command_line(s):
        return False
    if any(s.startswith(p) for p in OUTPUT_PREFIXES):
        return True
    if re.match(r"^\d+/tcp\s+open\b", s, re.I):
        return True
    if re.match(r"^[A-Z]{2,}\s+[\d./]", s) and not has_arabic(s):
        return True
    if re.match(r"^nt authority\\", s, re.I):
        return True
    if re.match(r"^[a-f0-9]{32}$", s, re.I):
        return True
    return False


def is_port_table_start(line: str) -> bool:
    return bool(re.match(r"^PORT\s+STATE\s+SERVICE", line, re.I))


def is_section_heading(line: str) -> bool:
    s = line.strip()
    if re.match(r"^\.\d+\s", s):
        return True
    if re.match(r"^\d+\s*\)\s*تنبيه", s):
        return False
    if len(s) < 140 and re.search(
        r"(Attack Chain|Recon|Initial Access|Privesc|Lateral|DCSync|Kerberoast|Pass the Hash|مرجع سريع)",
        s,
        re.I,
    ):
        return True
    return False


def is_tip_line(line: str) -> bool:
    s = line.strip()
    return "تنبيه مهم" in s or "نقطة تحسين" in s


def flush_paragraph(buf: list[str], out: list[str]) -> None:
    if not buf:
        return
    text = " ".join(buf).strip()
    if text:
        out.append(f"<p>{html.escape(text)}</p>")
    buf.clear()


def flush_codeblock(lines: list[str], out: list[str], css_class: str = "cmd") -> None:
    if not lines:
        return
    body = "\n".join(html.escape(x) for x in lines)
    if css_class == "cmd":
        out.append(
            '<div class="cmd"><button class="copy" data-i18n="ui.copy">Copy</button>'
            f"<pre><code>{body}</code></pre></div>"
        )
    else:
        out.append(f'<pre class="lab-output"><code>{body}</code></pre>')


def flush_port_table(rows: list[str], out: list[str]) -> None:
    if len(rows) < 2:
        return
    out.append('<div class="tablewrap"><table><thead><tr>')
    for col in re.split(r"\s{2,}|\s+", rows[0].strip()):
        if col:
            out.append(f"<th>{html.escape(col)}</th>")
    out.append("</tr></thead><tbody>")
    for row in rows[1:]:
        cols = re.split(r"\s{2,}|\s+", row.strip(), maxsplit=2)
        if len(cols) < 2:
            continue
        out.append("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in cols) + "</tr>")
    out.append("</tbody></table></div>")


def lines_to_html(lines: list[str]) -> str:
    out: list[str] = []
    para: list[str] = []
    cmd_buf: list[str] = []
    out_buf: list[str] = []
    table_rows: list[str] = []
    mode: str | None = None  # cmd_hint, out_hint

    def end_special() -> None:
        nonlocal mode
        if cmd_buf:
            flush_codeblock(cmd_buf, out, "cmd")
            cmd_buf.clear()
        if out_buf:
            flush_codeblock(out_buf, out, "output")
            out_buf.clear()
        if table_rows:
            flush_port_table(table_rows, out)
            table_rows.clear()
        mode = None

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            flush_paragraph(para, out)
            if cmd_buf or out_buf:
                end_special()
            if table_rows and len(table_rows) > 1:
                flush_port_table(table_rows, out)
                table_rows.clear()
            i += 1
            continue

        if is_port_table_start(stripped):
            flush_paragraph(para, out)
            end_special()
            table_rows = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip() and re.match(
                r"^\d+/tcp\b", lines[i].strip(), re.I
            ):
                table_rows.append(lines[i].strip())
                i += 1
            flush_port_table(table_rows, out)
            table_rows = []
            continue

        low = stripped.lower()
        if re.search(r":\s*$", stripped) and re.search(r"(الأمر|المخرج)", stripped):
            flush_paragraph(para, out)
            end_special()
            mode = "cmd_hint" if "الأمر" in stripped else "out_hint"
            i += 1
            continue

        if mode == "cmd_hint":
            if is_command_line(stripped):
                cmd_buf.append(stripped)
                mode = None
                i += 1
                continue

        if mode == "out_hint":
            if is_output_line(stripped) or not has_arabic(stripped):
                out_buf.append(stripped)
                i += 1
                if i < len(lines) and lines[i].strip() and (
                    is_output_line(lines[i].strip())
                    or re.match(r"^[A-Za-z0-9\\/_\.:@\s\-\[\]\(\)]+$", lines[i].strip())
                ):
                    continue
                flush_codeblock(out_buf, out, "output")
                out_buf.clear()
                mode = None
                continue

        if is_section_heading(stripped):
            flush_paragraph(para, out)
            end_special()
            level = "h2" if re.match(r"^\.\d+", stripped) else "h2"
            out.append(f"<{level}>{html.escape(stripped)}</{level}>")
            i += 1
            continue

        if is_tip_line(stripped):
            flush_paragraph(para, out)
            end_special()
            tip_lines = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip() and len(tip_lines) < 8:
                nxt = lines[i].strip()
                if is_section_heading(nxt) or is_command_line(nxt):
                    break
                tip_lines.append(nxt)
                i += 1
            body = html.escape(" ".join(tip_lines))
            out.append(f'<div class="box tip"><span class="tag">Note</span>{body}</div>')
            continue

        if is_command_line(stripped):
            flush_paragraph(para, out)
            end_special()
            cmd_buf = [stripped]
            i += 1
            while i < len(lines) and is_command_line(lines[i].strip()):
                cmd_buf.append(lines[i].strip())
                i += 1
            flush_codeblock(cmd_buf, out, "cmd")
            cmd_buf = []
            continue

        if is_output_line(stripped) and not has_arabic(stripped):
            flush_paragraph(para, out)
            end_special()
            out_buf = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip():
                nxt = lines[i].strip()
                if is_command_line(nxt) or is_section_heading(nxt) or is_tip_line(nxt):
                    break
                if has_arabic(nxt) and not is_output_line(nxt):
                    break
                out_buf.append(nxt)
                i += 1
            flush_codeblock(out_buf, out, "output")
            out_buf = []
            continue

        # short English-only lines (filenames / list items)
        if (
            not has_arabic(stripped)
            and len(stripped) < 80
            and re.match(r"^[\w./\\%\-]+$", stripped)
        ):
            flush_paragraph(para, out)
            out.append(f"<p><code>{html.escape(stripped)}</code></p>")
            i += 1
            continue

        para.append(stripped)
        i += 1

    flush_paragraph(para, out)
    end_special()
    return "\n".join(out)


def build_article(lab_id: str, pdf_name: str, inner: str) -> str:
    hidden = "" if lab_id == "lab01" else " hidden"
    title_attr = f'data-i18n="labs.{lab_id}_title" data-i18n-html="1"'
    return (
        f'<article class="lab-panel" id="labs-{lab_id}"{hidden}>\n'
        f'<h2 class="lab-panel-title" {title_attr}>{lab_id}</h2>\n'
        f'<div class="lab-body">\n{inner}\n</div>\n'
        f'<p class="lab-pdf-dl"><a href="labs/{html.escape(pdf_name)}" download>'
        f"Download original PDF</a></p>\n"
        f"</article>\n"
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stats: list[str] = []
    for lab_id, pdf_name in LAB_MAP:
        pdf_path = LABS_DIR / pdf_name
        raw = extract_pdf_text(pdf_path)
        lines = normalize_lines(raw)
        inner = lines_to_html(lines)
        article = build_article(lab_id, pdf_name, inner)
        out_path = OUT_DIR / f"{lab_id}.html"
        out_path.write_text(article, encoding="utf-8")
        stats.append(f"{lab_id}: {len(lines)} lines -> {out_path.name} ({len(article)} bytes)")
    print("\n".join(stats))


if __name__ == "__main__":
    main()