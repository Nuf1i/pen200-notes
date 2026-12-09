# MCQ scenarios (`#cards`)

Study section, sibling of `#summaries` and `#scenarios`. Nav entry `C` (`cards.nav_label`). Entry link also in the summaries intro (`sum.cards_link`).

## Purpose
Realistic **multiple-choice scenarios**. They test the path, the command and the next step — not memorizing. Wrong choices are tempting distractors that expose memorizing without understanding.

This replaces the earlier front/back flashcard model. Do **not** rebuild flashcards (front/back, صح/غلط spaced repetition) here.

## Scenario shape
Each scenario in `QUIZ.scen` (search `MCQ scenario engine` in `index.html`):
- `title` / `setup` bilingual (AR+EN). Setup = foothold + concrete recon in a `.cmd` sample-output block so the correct path is discoverable from evidence.
- `q[]`: 3–5 questions, difficulty rising. Each question:
  - `stem` bilingual — forces a path / command / next-step decision.
  - `ch[4]` bilingual choices (A–D). Exactly one correct (`correct` index 0–3).
  - `why` bilingual — why the right path wins.
  - `d` map of wrong-index → bilingual one-liner explaining why that distractor fails.
- `trap` bilingual exam-trap callout, shown after the last question.

## UI / storage
- Modes: per-scenario chips, **جلسة مخلوطة** (shuffle all questions), **أعد الغلط** (retry misses).
- After pick: choices disable, correct highlighted green, wrong pick red; feedback panel with why + distractor note.
- `localStorage['pen200-cards-mcq-v1']` = `{ missed: { "<qid>": true } }` only. Correct answers clear a miss.

## Authoring rules
- Ground in published module content (16/17/18/19/22) and existing `#scenarios` traps — do not invent techniques not on the site.
- Setup must make the correct path discoverable from the given evidence.
- Distractors must be attractive, not silly (wrong tool for hash type, Potato when Spooler stopped, PtH on Net-NTLMv2, -L when inbound blocked, kernel before enum…).
- No real passwords (`****`). No lab exercise answer keys. No OffSec verbatim.
- Najdi/Gulf teaching tone; ux-araby hard rules; Latin tokens in `<code>`.
- Prefer **2–3 excellent scenarios** over a flood of mediocre ones. Add new scenarios to `QUIZ.order` + `QUIZ.scen` and a chip.
