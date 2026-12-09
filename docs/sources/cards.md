# Recall cards (`#cards`)

- Study section, sibling of `#summaries` and `#scenarios`; nav entry `C` (`cards.nav_label`). Entry link also in the summaries intro (`sum.cards_link`).
- Deck: every golden-condition card in the published summaries. No duplicated text: `CARD_DECK` lists `{id:'mNN-gN', mod, n, key:'sum.mNN_gN'}` and the UI reads `key+'a'` (front: condition), `key+'b'` (what you do), `key+'c'` (blocker / note) from `I18N[currentLang]`. AR/EN parity is covered by `scripts/check-i18n.mjs`.
- Counts at launch: M16 `12`, M17 `10`, M18 `9`, M19 `9`, M22 `12` = `52`.
- Adding a module: bump the count map inside `CARD_DECK` (search `Recall cards engine`) when a new summary with golden conditions is published.
- Session: `5` cards. Order: missed (due) → due by date → unseen (shuffled) → not-yet-due. Filter chips: All / 16 / 17 / 18 / 19 / 22.
- Storage: `localStorage['pen200-cards-v1']` = `{ "<id>": {box, due, seen, last} }`. Knew → `box+1`, due in `1/3/7/14/30` days; Missed → `box=0`, due now. Reset button clears it.
- UI strings: `cards.*` keys in I18N (Najdi Arabic + English).
