---
name: write-pen200-notes-summaries
description: >-
  Use when adding or editing a per-module quick-decision summary in the
  #summaries section of the pen200-notes site (Nuf1i/pen200-notes, index.html),
  after that module is fully published. Encodes the 7-part mobile-first card
  template, markup/CSS class reuse, SUMMARIES_SUBS_I18N + hash routing, end-of-
  module jump link, bilingual i18n, verification, and direct-push workflow.
---

# Writing pen200-notes quick summaries

The `#summaries` section of `index.html` in `Nuf1i/pen200-notes` is a **study** area (not an official OSCP module): one quick-decision summary per published module. The user reads on a **phone**. Goal: after reading one page, they know **in what order to think** and **which tool to pick** in the lab.

Reference example: Module 22 → `#sum-m22` (live: https://nuf1i.github.io/pen200-notes/#sum-m22).

First load:
- `publish-to-pen200-notes-2` (site architecture, i18n parity, `cmt.NNN`, direct push)
- `ux-araby` (Arabic style)
- `mixed-arabic-english-text-bidi` (every Latin/technical token, command, port, number in `<code>` / backticks inside Arabic; English term in parentheses after Arabic headings)

## Prerequisites
1. The module is **fully published** on the site (`#mNN-*` sections done; see `docs/progress.md`).
2. `git pull` on `main`, then read `#summaries` and the module section you will summarize.
3. Add **one** summary per module. Expand/edit in place if `#sum-mNN` already exists; do not duplicate.

## Sources to read (in order)
1. Published module HTML: `#mNN` / `#mNN-g*` subsections.
2. The module’s self-test scenario in `#scenarios` (if any).
3. `docs/sources/module-NN*.md` and any portal captures on the box (`pen200_NN_*_clean.txt`).
4. `nufe.app` playbook (https://nufe.app); local copies if present (`arsenal_by_section/`, `nufe_*_cmds.txt`).

## Fixed structure (7 parts) — anchors
For module **NN**, create:

| # | Anchor | Arabic heading pattern |
|---|--------|------------------------|
| — | `#sum-mNN` | `h2` module title |
| 1 | `#sum-mNN-sum` | `1 · الخلاصة (Summary)` |
| 2 | `#sum-mNN-concepts` | `2 · المفاهيم الأساسية (Key concepts)` |
| 3 | `#sum-mNN-gold` | `3 · الشروط الذهبية (Golden conditions)` |
| 4 | `#sum-mNN-mind` | `4 · طريقة التفكير في اللاب (Lab mindset)` |
| 5 | `#sum-mNN-cmds` | `5 · الأوامر المختارة (Key commands)` |
| 6 | `#sum-mNN-traps` | `6 · الفخوخ (Traps)` |
| 7 | `#sum-mNN-links` | `7 · روابط (Links)` |

i18n key prefix: `sum.mNN_*` (mirror Module 22: `sum.m22_*`). Reuse shared labels when identical (`sum.m22_g_th1` / `sum.m22_cwhy` style — for a new module prefer `sum.mNN_g_th1` etc., or reuse shared `sum.g_th1` only if you introduce shared keys carefully with parity).

### 1 · الخلاصة (Summary)
3–4 lines: what the module gives you in an attack, and where it sits (before/after which modules). Decision-oriented, not a lesson rewrite.

### 2 · المفاهيم الأساسية (Key concepts)
Grouped mobile cards. Each card: **term** (Arabic + English in parentheses, Latin in `<code>`) → **one-line definition** → **«ليش يهمك» / Why it matters** (name the command or section that uses it). Keep 2–3 lines total per card. Group with `.sum-cgroup` / `.sum-cgroup-lbl` (e.g. البنية / الكائنات / الهوية / الصلاحيات / الأدوات). Only concepts the module actually teaches.

### 3 · الشروط الذهبية (Golden conditions) — the heart
Decision cards: **إذا عندك…** → **استخدم…** → **شرط حاجز / ملاحظة**. Cover the module’s real branch points (tool A vs B, blocking conditions). Do not invent flags.

### 4 · طريقة التفكير في اللاب (Lab mindset)
Ordered step cards: question title → what you gather → **result → next step** in `.sum-step-next`. Numbering lives in the title text (`1 · …`), not a CSS counter.

### 5 · الأوامر المختارة (Key commands)
5–10 highest-value commands only. Use `.cmd` blocks with `tok-cmd` / `tok-flag` / `tok-var` / `tok-str` / `tok-cmt`. Every comment needs sequential `data-i18n="cmt.NNN"` (continue after current highest; never reuse). Prefer `nufe.app` forms when cleaner. Playbook tokens: `$target` `$dc_ip` `$domain` `$user` `$pass`. Under each command (or group): sample output in `.box.tip.sum-out` + focus line with class `sum-focus` and «ركّز على». Passwords only as `****` or `$pass`.

### 6 · الفخوخ (Traps)
3–5 exam mistakes as `.sum-trap` cards.

### 7 · روابط (Links)
`.sum-links` panel: anchors to `#mNN-*` lessons and the module scenario (`#sc-sN`).

## Where it lives in the page
- Section: `<section class="section" id="summaries">` (sibling of `#scenarios`, before `#placeholder`).
- Section chrome already exists: `sum.el0`, `sum.el1`, `sum.box_intro`, `badge-study`, nav label `sum.nav_label`.
- Append the new module’s `h2#sum-mNN` **after** the previous module summary, still inside `#summaries`.
- **Keep each module summary in its own block, with a clear break between modules.** Wrap every module summary (from its `h2#sum-mNN` through its links part) in:
  ```html
  <article class="sum-module" data-sum-module="NN">
  <h2 id="sum-mNN" …>…</h2>
  … 7 parts …
  </article>
  ```
- **Between** two module blocks (never inside one) put the separator. It carries a short bilingual label, `sum.mod_sep_lbl` (AR «الوحدة التالية» / EN «Next module»):
  ```html
  <div class="sum-mod-sep" role="separator" aria-orientation="horizontal"><span class="sum-mod-sep-lbl" data-i18n="sum.mod_sep_lbl">الوحدة التالية</span></div>
  ```
- The CSS for `.sum-module` (framed block with an accent top border) and `.sum-mod-sep` (spaced orange lines + pill label) is already scoped under `#summaries`; reuse it, don't duplicate it.
- Subnav: the summaries subnav builder adds `class="sum-sub-root"` to entries whose id matches `/^sum-m\d+$/`, so module roots stand out from their sub-parts. New modules need no extra nav work.
- CSS for cards is already scoped under `#summaries` in `index.html` — **reuse it**; only extend if a new card type is required.

## Markup to reuse (copy these patterns)

### Decision card (golden conditions)
```html
<div class="sum-cards">
<article class="sum-card">
  <div class="sum-card-row"><span class="sum-lbl" data-i18n="sum.mNN_g_th1" data-i18n-html="1">إذا عندك…</span>
    <div class="sum-card-body" data-i18n="sum.mNN_g1a" data-i18n-html="1">…</div></div>
  <div class="sum-card-row"><span class="sum-lbl" data-i18n="sum.mNN_g_th2" data-i18n-html="1">استخدم…</span>
    <div class="sum-card-body" data-i18n="sum.mNN_g1b" data-i18n-html="1">…</div></div>
  <div class="sum-card-row sum-card-note"><span class="sum-lbl" data-i18n="sum.mNN_g_th3" data-i18n-html="1">شرط حاجز / ملاحظة</span>
    <div class="sum-card-body" data-i18n="sum.mNN_g1c" data-i18n-html="1">…</div></div>
</article>
</div>
```

### Concept card
```html
<div class="sum-cgroup">
  <div class="sum-cgroup-lbl" data-i18n="sum.mNN_cg_…" data-i18n-html="1">البنية (…)</div>
  <div class="sum-cards sum-concept-cards">
    <article class="sum-card sum-concept">
      <div class="sum-concept-term" data-i18n="sum.mNN_cx_…_t" data-i18n-html="1"><strong>… (<code>…</code>)</strong></div>
      <div class="sum-concept-def" data-i18n="sum.mNN_cx_…_d" data-i18n-html="1">…</div>
      <div class="sum-concept-why"><span class="sum-lbl" data-i18n="sum.mNN_cwhy" data-i18n-html="1">ليش يهمك</span>
        <div class="sum-card-body" data-i18n="sum.mNN_cx_…_w" data-i18n-html="1">…</div></div>
    </article>
  </div>
</div>
```

### Lab mindset step
```html
<ol class="sum-steps">
<li class="sum-step">
  <div class="sum-step-title" data-i18n="sum.mNN_m1t" data-i18n-html="1">1 · …؟</div>
  <div class="sum-step-body" data-i18n="sum.mNN_m1a" data-i18n-html="1">…</div>
  <div class="sum-step-next" data-i18n="sum.mNN_m1n" data-i18n-html="1">…</div>
</li>
</ol>
```

### Sample output + focus
```html
<div class="box tip sum-out">
  <span class="tag" data-i18n="m22.out_tag" data-i18n-html="1">مثال شكل الناتج</span>
  <div class="cmd"><pre><code>…</code></pre></div>
  <p class="sum-focus" data-i18n="sum.mNN_c1f" data-i18n-html="1"><strong>ركّز على:</strong> …</p>
</div>
```
(Reuse an existing `m*.out_tag` key or add `sum.out_tag` in both languages.)

### End-of-module jump (on the module section, after wrap-up)
```html
<div class="box study sum-jump" data-i18n="mNN.sum_link" data-i18n-html="1">
  <span class="tag">ملخص سريع</span>
  قبل اللاب اقرأ <a href="#sum-mNN">الملخص السريع للوحدة NN</a> …
</div>
```
Place it at the end of `#mNN` (after the wrap-up), not inside `#summaries`. Pattern key: `mNN.sum_link`.

### Trap + links
```html
<div class="sum-traps">
  <div class="sum-trap"><p data-i18n="sum.mNN_t1" data-i18n-html="1">…</p></div>
</div>
<div class="sum-links"><p data-i18n="sum.mNN_links" data-i18n-html="1">… <a href="#mNN-g1">…</a> …</p></div>
```

## Nav + routing (must stay wired)
1. **`SUMMARIES_SUBS_I18N`** — add for both `ar` and `en`:
   - `["sum-mNN","ملخص NN · …"]` / `["sum-mNN","Summary NN · …"]`
   - plus terse entries for `sum-mNN-concepts`, `-gold`, `-mind`, `-cmds`, `-traps`, `-links`.
2. **`currentSubs(lang)`** already includes `summaries: SUMMARIES_SUBS_I18N[lang]`.
3. **`subsKey`** already maps `summaries` → `summaries`.
4. Nav study link (`S` / `sum.nav_label`) is built once; new modules only need SUBS entries.
5. **`routeFromHash`** already handles `summaries` and `sum-*` hashes + `hashchange`. Cross-section links from `#mNN` → `#sum-mNN` work via that router — do not remove it.
6. Study-link language refresh uses `a.dataset.navLabel` (`sc.nav_label` vs `sum.nav_label`).

If `#summaries` or the JS wiring is ever missing (fresh fork), copy the Module 22 block and the JS pieces from current `main` before adding content.

## Quality bar
- Decision-oriented; not a restatement of lessons.
- Commands/flags only from the published module or `nufe.app` — **no invented flags**.
- Passwords only `****` / `$pass` placeholders.
- No OffSec verbatim text; no lab exercise answers.
- Mobile-first: no document horizontal overflow at 375px; long commands scroll **inside** `.cmd pre` only.
- Arabic: `ux-araby` (no `تم + مصدر`, `قم بـ`, `الخاص بك`, `بنجاح`, no em dash `—`).

## Verification
1. `node scripts/check-i18n.mjs` → exit 0, AR/EN parity (includes `SUMMARIES_SUBS_I18N`).
2. Headless browser at **375 / 414 / 1280**, AR + EN: `document.documentElement.scrollWidth <= clientWidth` (+ small tolerance).
3. Screenshot 375px AR of the new summary (and concepts if new) under a box folder such as `/workspace/pen200-summaries-mobile/`.
4. Confirm live page contains `#sum-mNN` and sub-anchors; internal links resolve.
5. Update `docs/progress.md` and `docs/sources/summaries-mNN.md`.
6. Direct push to `main` (no PR). Report commit hash + live anchors + `cmt` range + i18n counts.

## Publish checklist
- [ ] Module fully published
- [ ] 7-part summary + end-of-module `mNN.sum_link`
- [ ] Wrapped in `<article class="sum-module">` + `.sum-mod-sep` break before it (if not the first module)
- [ ] `SUMMARIES_SUBS_I18N` ar+en
- [ ] i18n parity / `check-i18n.mjs` 0
- [ ] Mobile overflow check
- [ ] `docs/progress.md` + `docs/sources/summaries-mNN.md`
- [ ] Push `main` + report

## Recall cards (`#cards`) stay in sync

When you publish a new module summary, its golden conditions also become recall cards. The card text is read from the same I18N keys (`sum.mNN_gNa` front, `sum.mNN_gNb` what you do, `sum.mNN_gNc` blocker), so add nothing new to I18N. Just add `NN: <count>` to the count map in `CARD_DECK` (search `Recall cards engine` in `index.html`), add a chip `<button type="button" class="fc-chip" data-mod="NN"><code>NN</code></button>` in `#cards .fc-filters`, and keep the `a/b/c` triplet complete for every gold card. See `docs/sources/cards.md`.
