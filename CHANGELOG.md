# Changelog

## 2.2.0 (2026-12-07)

Built from the author's tree of 2026-12-07. Strengthens fractal paragraph hierarchy, reader-first qualification and coherent repair routing, adds a menu of unfolding forms and two optional docx helpers, and tightens ex-ante instruction and scripts. Release tree: 71 files (three added: `references/unfolding-patterns.md`, `scripts/figure_notes.py`, `scripts/docx_math.py`).

**Fractal hierarchy, unfolding menu and note entries**
- New reference: `references/unfolding-patterns.md` (FC84, 2026-12-06 panel), a menu of four unfolding forms (U1–U4) for sections or paragraph groups and six subordinate forms (F1–F6) inside a paragraph; seats record their pick in the result sheet (`写法：U…；F…`), and checks verify execution rather than the pick.
- `FICCStructure.md` S08, S14, S18, S74: the three seat questions (`担／接／宿`), explicit host-argument admission for subordinate paragraphs (`段k.j`, never basis-only or reconciliation-only), and the split between causal/funding/dependency edges (linking source sentence required) and non-causal inferences (anchored premises required).
- `FICCOutline.md` O08, O10, O51, O57, O58, O84 and `ficc-hand/references/handoff.md`: reader stakes anchored via `@brief:Lx` (an editorial task consequence alone is insufficient); fourth fact state `入注` (note entry, carrying a destination in figure/table notes or `附录·口径与注解`) while O51 retains a one-sentence decision-relevant boundary in the host body with a pointer; seat lines (`座次行`) and `〔守不念〕` fences kept out of the prose.
- `FICCVoice.md` I3, I10, I12, C08, C10, V26, V29, C23, V38 and §4.2: V29 splits subordinates cleanly into A1 (argument step), A2 (material limit fused into a name-table term or clause first, local back-reference bounded to one paragraph), B (short parenthesis, escalating broken cores or `--patch-check` events through V39) and C (notes/appendix); V26 separates provenance clarity from organizing the argument by source; C23's counterfactual test is checker-only rather than a required checklist in the lead.

**Coherent repairs and prior instruction first**
- `SKILL.md`, `references/clarity-acceptance.md` A01–A02, `references/dispatch-notes.md` and the five agent cards: T0 picks the repair unit before dispatching — `sentence patch`, authorized `host-paragraph draft` (checked with `changed_sentences.py` and B-grade net-CJK delta `<= 0`), or `outline return` — instead of forcing semantic fixes into welded parentheses; `固定写法` stays limited to exact terms and O51 negation/disjunction/scope fragments.
- Prior instruction first (FC82), options over one rule (FC84) and the reader's chain of thought (FC87): `SKILL.md` §4 items 20–22 (item 20 also notes the separate learning system `ficc-ledger`, not included in this package per FC85; item 22 links S08, S14, V29, O51, O57, A02 and `unfolding-patterns.md`); the outline heading refuter now also reads `outline_slice.py claims` (level-1/2 claims, M rows and question-card criteria); `references/lead-patterns.md` and rule files complete the English terminology pass (FC83).
- `references/glossary.md`: adds `入注`, `担／接／宿`, `座次行`, `守不写`, `〔守不念〕`, `承段k“…”` and `从属／展开（写法）`.

**Scripts and optional docx helpers**
- `scripts/outline_slice.py` 1.7.0–1.10.1: new `claims`, `work-words` (ex-ante list of outline working words) and `pack` (writer node slice with seat lines and `〔守不念〕`); `check-0to1` adds `入注` ownership (`Z-FACT?`) and warning-only checks `Z-PARAQ?`, `Z-FIGNAME?`, `Z-WORD?`, `Z-SEAT?`, `Z-FENCE?`, `Z-OPEN?`.
- `scripts/voice_check.py`: `--exempt` and `工作词待处置` review rows (outline working words moved from hard H1 to mandatory-disposition review rows per FC82); `--outline` and `层次线索` (`layer_clues`, report-only: `一句多括号`, `段首器具主语`, `段首分写`, `戒语复述候选`); `--patch-check BEFORE AFTER` (report-only patch readability delta, schema `ficc.patch_readability.v1`, `P-PAREN-LENGTH`, `P-PAREN-DENSITY`, `P-OPEN-*`, `P-H10`, `P-HEAVY-NUM`, `P-PARA-CAP`, `P-LEAD-REVERSAL`).
- `scripts/inline_guards.py` 1.4.0+: `tension` cross-node tension detector and `scan --base-issues`; clause-scoped `G-ASSUME` (hard on unmarked assumptions) and strict citation-clause guards.
- New optional docx scripts (`references/format-and-maintenance.md`, `scripts/README.md`): `scripts/figure_notes.py` (sets figure/table titles and notes in a contrasting typeface; requires `python-docx`) and `scripts/docx_math.py` (converts raw TeX in non-pandoc docx files into Word OMML equations; requires `python-docx` and `pandoc`). Core scripts and `install.sh` self-tests remain stdlib-only.
- `scripts/budget.json`: updated caps and history entries for the FC82/FC83/FC84/FC87 passes (no cap increase on the 2026-12-07 fidelity pass).

**Release rules**: `PROV_PROTECT` preserves `before/after`; new rules C43–C49 and W52–W54 remove task-directory names, task script paths and internal plan/packet names and tidy `scripts/README.md` (heading level and `inline_guards.py` self-test count); W30 and W42 follow the updated `scripts/README.md`. The leak scan adds a wave COMMON packet guard (`[A-Z]-COMMON`).

## 2.1.1 (2026-12-04)

Built from the author's tree of 2026-12-04. Wording of the rules only: no rule, number, threshold or rule id changed.

**The rules are in English throughout**
- Chinese words mixed into the English rule sentences are now English, one name per thing. Outline slots, tables and status values have English names in the prose (claim, prior link, allocation, figure table, settled, pending evidence and so on). The outline files you write keep their Chinese labels, so outlines written for 2.1.0 still work.
- A slot map pairs each English name with its Chinese label: FICCVoice.md §0, SKILL.md §2, FICCStructure.md §6 and FICCOutline.md §4.2. `references/glossary.md` §8 lists the names.
- `references/lead-patterns.md`: the instructions are in English. The examples, the section heading the script reads and the entrance-pattern phrase stay Chinese.
- Language words the writer uses or avoids in the article, example sentences and quotations stay Chinese.

**Also in this release**
- `references/dispatch-notes.md` 1 item 10: six packing lessons.
- `outline_slice.py`: one warning names the Fit condition.

**Release rules**: W43–W47, W51, L1 and L2 follow the new text.

## 2.1.0 (2026-12-04)

Built from the author's tree of 2026-12-04. The lead, figures and the layers inside a section have new rules. The rule numbers are otherwise stable (O23 and S81 are retired).

**The lead is the reader's map of the piece**
- FICCVoice.md C03 and FICCOutline.md O08, O10, O20, O76, O84: the lead says why the question matters, the answer, the mechanism as one chain and what each part does for the answer. It no longer restates the parts' numbers.
- New reference: `references/lead-patterns.md`, seven lead patterns (P1–P7) with fit, paragraph skeleton, examples and common faults. The outline picks one or two on N0's `排法` row before drafting. Thirteen examples from an unpublished lecture of the author are left out, and their function labels stay.

**Layers inside a section**
- FICCOutline.md O57: a leaf with two or more top `段k` rows fills `分担`. An opening row `段0` carries the judgment of a leaf with two or more trunk rows, and what only serves one row goes one level down as `段k.j`.
- FICCVoice.md V29: two questions decide whether a note stays in the body, goes into parentheses or moves to a table note or appendix. I12: before writing, each sentence must name the judgment above it that it serves.
- FICCStructure.md S18, S74: an inference of the text's own needs an anchor for each premise. A stated cause, funding source or dependency still needs a source sentence that links both ends.

**Figures by default at key points**
- FICCOutline.md O92 (the `配图表`), dispatch-notes.md 8 and relay step ③b. ficc-hand records the source figures it read.

**Checks**
- The heading list and N0's main claim get one counter-read before relations are set (O40).
- `outline_slice.py` 1.6.2: new hard gates for the lead, the `排法` row and the paragraph layer; `chain` prints a position card, and `skeleton` prints the tree of claims. **An outline written before 2.1.0 fails `check-0to1` in most cases.** Name the nodes you are writing now with `--for-nodes` to keep the new leaf gates off the others.
- `voice_check.py` 4.10.2 `--clarity`: `骨架` (first sentences by layer) and `导语线索`, both report only. H1 and `--names` now also read table cells and appendix text, and a new advisory checks the figures in sentences that point to an appendix.
- `inline_guards.py` 1.3.3 and `heading_list.py` 1.1.0: unit comparison and the no-heading rule.

**Release rules**: new rules C36–C42, W38–W51, L1 and L2 remove task-record names and the lecture quotes. W10 follows the new text.

## 2.0.1 (2026-11-21)

Built from the same author's tree as 2.0.0. Only the release rules changed, and no script behaves differently.

- references/clarity-acceptance.md 3 and references/dispatch-notes.md 7 item 20: H10 counts sentences only, as voice_check.py 4.7 does, and the 400-CJK paragraph hint is reported only with `--max-para-cjk 400` (wording fixes W36, W37). FICCVoice.md C08 and §4.1 already kept the two apart and are unchanged.
- Task file names from the author's working directories, public since 1.3.0 or earlier, are gone from this release:
  - three in references/examples-and-rewrites.md (W33–W35)
  - one in scripts/README.md (W32)
  - the out-of-tree example of xref_check.py and scripts/README.md, now `other/notes.md第3节` (C27, C28, W31). The self-test checks the same case.
  - the names of the author's four probe files in the sources and the `about` field of ficc-hand/scripts/tieout_probes.json, now 第二轮探针, 第三轮评审探针 and 主会话探针 (C29–C34)

  The tags v2.0.0 and earlier, and their archives, still carry these names.
- outline_slice.py: one more comment cited the author's upgrade opinion (C35).
- The leak scan gains two patterns. One flags words in .py files that point at task documents or review runs (opinion, packet with an id, red team, re-review). The other flags the task file names cleaned here, so that they cannot come back.

## 2.0.0 (2026-11-21)

Rebuilt from the author's tree of 2026-11-21 with the release rules of 1.3.0, changed as listed under “Release build”. The major version marks a change of layout: FICCCompose.md is merged into FICCVoice.md, so the writing relay has three rule books (FICCOutline.md, FICCStructure.md, FICCVoice.md) instead of four, and six reference files retire with it. This release carries the author's 0→1 rebuild of 2026-11-20 and 2026-11-21, the punctuation pass and the Python 3.15 fix of 2026-11-16, and the budget-caps fix that stood under Unreleased after 1.3.0. Every rule number stays defined exactly once: 24 C, 39 V, 54 S and 90 O rules and the twelve invariants I1–I12, as in 1.3.0.

The 0→1 trunk (`skills/ficc-voice`, the author's approval of five decisions on 2026-11-21):

- SKILL.md is rewritten around one trunk that grows a piece from material and a research question to a finished draft: ① question card and living outline, ② relations and S32 completeness, ③ each node written once, with paragraphs and sentences in one pass, ④ cold read, source check and bounded patches, ⑤ delivery. Rewriting a finished draft is the secondary entry (FICCOutline.md §10). Each step closes on its gate. The acceptance table routes every defect to the rule file that owns it, and section 4 keeps fifteen rulings.
- FICCCompose.md is merged into FICCVoice.md: §0 Contract (twelve invariants I1–I12 and the three questions before the first sentence), §1 openings, carry-overs and closes, §2 leaf paragraphs, §3.1 qualifiers, own calculations and inferences, §3.2 syntax, cohesion and readability, §4 checks before handover and bounded patches. The C rules keep their numbers and are defined in FICCVoice.md. Seats read the sections their duty names (a leaf: §0, §2, §3.1, §3.2 and §4; a lead adds §1; a patch: §0, §3.1, §3.2 and §4). `ficc-composer` stays as an optional paragraph-only arm. Sizes in characters: FICCVoice.md and FICCCompose.md 42,268 + 31,171 → 54,850, FICCOutline.md 53,293 → 48,313, FICCStructure.md 41,512 → 38,852.
- One living outline per piece, `<文稿>-提纲.md` beside the draft (FICCOutline.md §4.2). It holds the question card (each 开工问 with 门槛, 分母 and 窗口), the name table, the tree with 主旨四栏, the 事实, 算式, 消歧 and 段 rows, and the relation slots 分担, 接前 and 关键边表 (FICCStructure.md §6) that the relation sheet used to hold. New writing keeps no separate placement record or relation sheet. references/placement-record-template.md stays for legacy and rewrite runs.
- Numbers are computed on the tree: a derived number needs a signed 算式 row (FICCOutline.md §5.5), and a leaf seat adds no number that the tree and the sources lack (FICCVoice.md V26).
- The Outline Gate (FICCOutline.md §9) and the Structure Gate (FICCStructure.md §7) close steps ① and ②. `outline_slice.py check-0to1` is their script half.
- references/clarity-acceptance.md: A01 covers the cold read (three reports, five bans), the source check against the originals, and findings that carry no model-written fix. A02 covers bounded patches and the five-gate recheck.
- SKILL.md §5 (new): a single-window chat protocol. One model in one chat, with no tools or scripts, runs the same trunk in five steps, each closed by gate questions.
- High-signal openings (the author's ruling of 2026-11-21): the lead, each part's opening and each paragraph's first sentence carry the highest signal-to-noise (FICCVoice.md C01, C03, C23). In a rewrite, opening cleanup is on by default (FICCOutline.md O73).
- The four relay cards are rewritten for the new modes and slices.
- Retired, archived by the author and not included: FICCCompose.md, references/compose-excerpt.md, references/relation-sheet-template.md and the four mode excerpts references/voice-excerpt-draft.md, voice-excerpt-polish.md, voice-excerpt-patch.md and voice-excerpt-coldread.md.

Scripts (`skills/ficc-voice/scripts`):

- inline_guards.py 1.3.2 (new): deterministic fact guards for drafting seats (`scan`, `lint`, `recompute`, `verify`, `release-trace`). They reject a leaf number that no source or signed 算式 row attests (G-NEWNUM), a derived number whose metric does not match its row (G-DERIV), a flipped sign (G-SIGN) and a swapped reporting period (G-PERIOD). Checks a script cannot settle are queued as semantic candidates for the tie-out seat. `--selftest` runs 82 cases. Its main caller, the inline seat, is not included, but the guards run on their own.
- outline_slice.py 1.2.0: `check-0to1`, the pre-prose gates of the living outline in machine form (question card, relation slots, signed rows).
- voice_check.py 4.7: H10 (a body paragraph of more than ten sentences) and a paragraph with 30 or more number strings are review hints in `semantic_reviews`, never hard errors. New: `--para-stats`, `--max-para-cjk` and the `段首信噪比` hazard list under `--clarity`. os.path.commonprefix, deprecated in Python 3.15, is replaced.
- number_set_diff.py 2.3.1: compound time and multiple units stay whole (3个财月), soft markers (约, 近) stay apart from hard bounds (逾, 至多), and an ordinal quarter (第一财季) is a period.
- findings_map.py 1.1.0: `--guards refuse|warn|off` lints rulings with inline_guards, and `--questions FILE` collects tie-out questions.
- xref_check.py: C numbers are looked up in FICCVoice.md, `§3.1` section references are read, and the excerpt checks are skipped when the excerpts are absent.
- budget.json: caps for the merged books and the four cards. The caps of the four relay cards are counted in characters, the unit budget_check.py measures (1.3.0 carried their byte sizes, 89 to 190 above). Entries for the retired files are removed.

Punctuation (the author's ruling of 2026-11-16): in English sentences of the rule files and cards, 「」 and 《》 become backticks or straight quotes, and 、 becomes a comma. Whole Chinese sentences, Chinese examples and quoted originals keep Chinese punctuation.

Release build:

- New in the package: skills/ficc-voice/scripts/sentence_diff.py, a copy of the author's shared-protocols script with two history notes trimmed (C24–C26). changed_sentences.py imports it, and number_set_diff.py and inline_guards.py import changed_sentences.py. Until 1.3.0 the first two could not start without it (README, 运行要求). Code fix C16 lets changed_sentences.py find it beside itself.
- Code fixes C13–C15: history notes in budget.json named the author's engine packets and a path into the author's archive. Wording fixes W25–W28 do the same for scripts/README.md (three archive pointers, two task regression-script paths). C17–C23: outline_slice.py cited the author's upgrade opinion, which is not shipped; its docstrings, the Z-Q message and the `check-0to1` help now name the FICCOutline.md and FICCStructure.md rules instead. W29–W30: the inline_guards section of scripts/README.md gives version 1.3.2 and 82 self-test cases.
- install.sh and the build now run eleven self-tests. Five are new: outline_slice, inline_guards, number_set_diff, changed_sentences and sentence_diff.
- README: the table of skills, the directory list, the dependency section and the list of what is not included are updated for the merged books.

## 1.3.0 (2026-11-14)

Rebuilt from the author's tree of 2026-11-14 with the release rules of 1.2.0, changed as listed under “Release build”. It carries the author's changes of 2026-11-07 to 2026-11-14: numeric heading ordinals, the section-close line on the outline, the ancestor chain in outline slices, the merged check wave, and the 2026-11-14 restructure of how seats hand work over. Three files are gone (references/source-style-notes.md, references/writing-checklist.md, scripts/cjk_space.py) and the three placeholder files under references/zh/ with them; no file is new. FICCVoice.md and FICCCompose.md are unchanged.

Heading ordinals (`skills/ficc-voice`, user ruling 2026-11-07):

- FICCOutline.md O83: headings are numbered by depth with numerals, “1”, “1.1”, “1.1.1”, five levels at most (Markdown `##` to `######`), replacing “一、（一）1.（1）”. `## 结语` takes no ordinal; appendices form their own series, `## 附录1 …`, inside `### 附录1.1 …`. references/format-and-maintenance.md and references/FICCOutline-rationale.md follow; pieces delivered in the old style are converted only in an authorized format tidy.
- scripts/voice_check.py: H4 strips numeric and 附录 ordinals before it compares headings. A bare level-1 integer needs whitespace after it, so “2025年的账” keeps its year. The self-test gains seven ordinal-stripping cases.
- ficc-hand/scripts/tieout.py: an ordinal in a node heading line or a 〔标题〕 line is not extracted as a number, and an order line may name its neighbour by numeric ordinal (“接1.2”). The regression set (tieout_probes.json) gains the eleven n5.* cases.
- scripts/xref_check.py: a dotted number right after an opening curly quote or a backtick is a quoted example, not a section reference.

cjk_space retired (user ruling 2026-11-07): scripts/cjk_space.py is removed. The convention itself stays (no space between Han characters and Latin letters or digits) and is tidied by hand. The step is gone from SKILL.md 4 item 8, references/clarity-acceptance.md, format-and-maintenance.md, the patch and polish excerpts, the glossary and the writer card.

Section close on the outline (user ruling 2026-11-11):

- FICCOutline.md O31: a node with three or more children carries a close line, `收尾：<节点编号>；<收拢什么，交出什么>`, naming the node whose end carries the close, what it gathers and what it hands on. A waiver, `收尾：不设（<裁定>）`, needs a ruling and never applies to N0. references/FICCOutline-rationale.md records the grounds. FICCOutline.md goes from 52,345 to 53,293 characters (O83 and O31 together).
- scripts/outline_slice.py 1.1.0: field lines are read in the plain and the bold spelling (1.0.1 lost every 任务, 顺序 and 关系 line of a bold outline). `chain` takes all node ids of a writing unit and prints each ancestor once. `--path [N]` adds, per ancestor, the opening of its claim, the relation to its parent and its order line. `nodes --check --closes` validates the close lines (six `CLOSE-*` results, exit 2). `chain` prints a duty line, `收尾（本单元写…）`, for the unit that holds the end of the node a close line names. `view` prints close lines. scripts/README.md documents all of it.
- references/dispatch-notes.md 6: slicing runs `nodes --check --closes` first, and a unit packet passes all the unit's ids to one `chain` call. Item 5, the per-piece record of four metrics, is gone.

Check wave and short pieces (`skills/ficc-voice/SKILL.md`):

- Step ⑥: one structure check replaces three separate seat checks. The structurer's check mode reads FICCOutline.md 9, FICCStructure.md 7 and FICCCompose.md 7 on the full text once, and each finding names its rule file. The writer's cold read comes first, on the full text and the name table alone; the same seat opens the `voice_check.py --clarity` output only after its cold-read findings are written, then checks clarity. The acceptance table and the structurer and writer cards follow.
- SKILL.md 4 item 15 (new): a short piece, or an addition capped at about 1,000 characters, takes one drafting seat and is posted once the draft passes voice_check.py. No tie-out wave or counter-view seat holds the post.
- references/dispatch-notes.md: a settled literal replacement in a relay file is applied by the lead with a script, never by a seat (1 item 4); a patch takes one round plus one targeted recheck of the changed sentences by default (2 item 4, new).
- SKILL.md 1: the writing phase may go to `ficc-conductor`, standing for a ficc-hand report, a fresh one for each wave. The 2026-10-25 trial wording is gone. The card is still not included (see README).
- FICCStructure.md S79 no longer points at references/writing-checklist.md.

Handoffs carry state (2026-11-14, the author's restructure of how seats hand work over):

- The five cards: every seat writes a result file (`## Head`, then its result sheet or report, then `Trace:`, `Lesson:` and `Open:` lines), and the four relay cards name that file in their write scope. Descriptions are shortened and no longer carry the model-tier tag. scripts/budget.json raises the caps of the four relay cards; the new caps equal the cards' sizes in bytes, 89 to 190 above their character counts, which is the unit budget_check.py measures.
- ficc-hand/SKILL.md and FICCHand.md are rewritten as a FICC delta on the research-agent Investigation route. FICCHand.md goes from 36,563 to 15,330 characters and from six sections to four: per step it gives the product, the seat, the gate and the FICC-only done-condition. The task-roles doctrine now lives in research-agent (references/framing.md, not in this repository). The map-to-outline table gives way to references/map-template.md, report-skeleton.md and materials-manifest.md, which gained the lines they lacked, and the outline's done-conditions moved into references/outline-from-research.md (new “Done when” list). The cost and lessons-index sections are gone; the estimate stays in references/cost-estimate.md.
- FICCHand.md 3.7: the acceptance counter-view is seated only when the thesis changed after step 4 or when a contested core conclusion, a key data conflict or thin evidence calls for it; otherwise the acceptance record says it was not seated. Outline and index findings go to fresh seats, one fix round per list.
- ficc-hand/references/handoff.md: the handoff note is a state card of four blocks (position, lessons, settled, open and trace) at the head of the materials index. The twelve-field list, its mapping table and the 2026-10-25 trial paragraph are gone; 8,096 → 4,009 characters.
- ficc-hand/references/cost-estimate.md: prices of the fresh-eyes wave added; the red team and the acceptance counter-view are priced as running only on their triggers.
- references/dispatch-notes.md: the COMMON packet's state card has four blocks; the inline seat's card (7 item 3) carries the path to the root, up to five lessons from the task's trace file, and the close duty in its constraints block.

Release build:

- The Chinese archive left the author's skill directory on 2026-11-14, so the three placeholder files under references/zh/ are no longer generated. The three rationale files and SKILL.md 4 item 13 say that the Chinese originals are not included (wording fixes W19–W22, in place of a path into the author's archive).
- Code and label fixes C6–C12: staging names of the author's task in docstrings, a comment and one self-test label of outline_slice.py, a task file name in a note of tieout_probes.json, and the count of n5 cases in its `about` field (eleven, not eight). No behaviour changes.
- Wording fixes W18, W23 and W24 where a placeholder or a task file name broke a sentence; W4 rewritten for the standing `ficc-conductor` sentence; W2 and W3 retired with references/source-style-notes.md.
- README: the dependency section is rewritten for the FICCHand delta, the result-file format and the two shared-protocols scripts dispatch-notes.md newly names; the entries on the Chinese archive and `ficc-conductor` are updated; the three removed files are listed.
- The leak scan gains three patterns (a path into the author's skill archive, the author's machine name, staging names of a task), the build runs `outline_slice.py --self-test` as a seventh check, and the private-name inventory now covers short titles of October and November pieces.

## 1.2.0 (2026-11-07)

Rebuilt from the author's tree of 2026-11-07 with the same release rules as 1.1.0. It carries the three sets of changes made on main after 1.1.0 (voice-trim, retired-pointers, xref-cards-stale) and the author's changes of 2026-11-05 to 2026-11-07 (from “Contract layer” on). Three scripts are new, none removed. ficc-hand, FICCOutline.md and the agent cards are unchanged in this build.

voice-trim (branch claude/gifted-johnson-r902bf): FICCVoice.md cut from 42,635 to 39,413 characters per `docs/FICCVoice-trim-audit.md` and the user's rulings of 2026-11-04. Rule numbers unchanged; no rule changes meaning, only organization and wording.

- FICCVoice.md: V30 merged into V29 (V30 is now a pointer). V22's nine seam checks become seven (the inference and `因为/所以` items point to FICCStructure.md S28, the relation-sheet item to S90), its connective menu is one line, and lists that duplicate references/connectives.md 1 and 6 are gone. V25's group-size cap points to FICCStructure.md S25. V33's language rule points to FICCOutline.md O33. Per-rule “See …-rationale.md” lines are replaced by one pointer in section 8 (those of V07 and V37 stay), which also now names references/examples-and-rewrites.md. V15's description of the complex sentence moved to references/FICCVoice-rationale.md; two examples moved to references/examples-and-rewrites.md. The duplicates of V13, V04, V52, V08, V32, V39 and of the introduction inside V22, V16, V29 are deleted.
- references/voice-excerpt-{polish,coldread,patch,draft}.md: section 1 mirrors the changed lines; polish no longer carries V30. references/clarity-acceptance.md cites V29 alone.
- references/FICCVoice-rationale.md: new V33 section records the user's 2026-10-11 ruling on English terms and names (home: FICCOutline.md O33).
- scripts/xref_check.py: V30 removed from the polish excerpt's required list. scripts/budget.json: caps of the six changed files lowered to their new sizes.

retired-pointers (2026-11-04, after voice-trim): the author withdrew the 2026-10-17 ruling "rule numbers frozen, retired numbers keep pointers". A retired number is now deleted with its line and never reused; every live file cites only current numbers, and the records (references/migration-2026-10-17.md, FICCVoice-provenance.md, history.md, dev-notes.md) keep the old numbers as history. Reviewed by refuter-t1e and a Codex second read.

- FICCVoice.md: the 15 pointer lines of section 2 (V05, V06, V08, V09, V41–V51), the V55 pointer of section 4 and the V30 pointer are gone; V08 is a live rule again ("Mark the add-on relation between parallel child nodes of the same kind"); 39,413 → 38,883 characters. FICCStructure.md: the S16 and S80 pointers and the empty sections 6–8 are gone, sections 9–12 are now 6–9 (relation sheet 6, layer check 7, conclusion 8, appendix 9); 42,292 → 41,582. FICCOutline.md: the O77 pointer is gone, its sentence "In all three, the heading states a judgment" sits under O76; 52,346 → 52,345 (cap 52,473 → 52,345). FICCCompose.md: 31,377 → 31,194.
- 109 live references and lineage notes ("(formerly V05)" and the like) rewritten to current numbers in the rule files, SKILL.md, references (rationale, examples-and-rewrites, dispatch-notes, exemplars, glossary, writing-checklist, relation-sheet-template), scripts/README.md and voice_check.py. references/FICCStructure-rationale.md keeps its own old section numbers and says so in its header. agents/ficc-structurer.md reads FICCStructure.md 1–6 and checks by section 7.
- references/voice-excerpt-polish.md carries V08's intent line; its cap rises 18,372 → 18,450 by the author's ruling of 2026-11-04. The four rule files' caps are lowered to their new sizes.
- scripts/xref_check.py: the retired-number mechanism (pointer lines, RETIRED-RULE, the "(formerly …)" exemption) is removed; a rule number without a definition line is MISSING-RULE; references/migration-2026-10-17.md is excluded as a record. SKILL.md 4 item 13 states the new rule.

xref-cards-stale (2026-11-04, after retired-pointers): scripts/xref_check.py now also scans the FICC agent cards and checks the rationale quotations. Reviewed by refuter-t1e and a Codex second read.

- Cards: the agents/ficc-*.md cards (five in this repo; found at ../../agents from the skill root, so both this repo layout and a home install; skipped with a message when absent; `--cards DIR` overrides) are checked for file-qualified section references and rule numbers (MISSING, MISSING-RULE). A card's section reference carries the section's heading text the first time it cites that section (`FICCStructure.md 7 “Check relations layer by layer”`); a wrong heading is STALE-TITLE, a first mention without one is NO-TITLE. The four changed cards (outliner, structurer, composer, writer) carry these titles; their caps rise by the author's ruling (outliner 2,722→3,173, structurer 2,442→2,549, composer 2,488→2,503, writer 2,599→2,606).
- Rationale quotations: a `Supports: Xnn “…”` quotation that is not a substring of rule Xnn's current text is STALE-QUOTE (Original/Origin historical quotations are not checked; history markers inside a quotation and extra spaces before it no longer hide it). The 15 stale quotations in FICCStructure-rationale.md and FICCVoice-rationale.md are corrected to the current wording; FICCVoice-rationale.md's V07 section is split into V07 (the semicolon ruling) and C08 (paragraphing), and FICCCompose.md C08 points at C08.
- The summary line carries the card and quotation counts; scripts/README.md documents both checks.

Contract layer (`skills/ficc-voice`, user rulings 2026-11-06 and 2026-11-07):

- FICCVoice.md: new section 0, Contract. Twelve invariants I1–I12 that the writer accepts before writing a sentence: one point per paragraph and one job per sentence (I1), a close opens no new point (I2), a connective only for a settled relation (I3), qualifiers travel with the claim (I4), the subject is what the sentence judges (I5), one name per object (I6), a full basis for every number (I7), point first and source after (I8), one judgment per sentence (I9), nothing left to decode (I10), one persona (I11), check before submitting (I12).
- Each I line names its home rule and, where it has them, its method rules, and says whether its check fails a node or only reports. V04, when to hand back, stands outside them.
- references/voice-excerpt-draft.md, -patch.md and -coldread.md copy I1–I12 into section 1. coldread's section 2 makes them the standard the cold read reports against. voice-excerpt-polish.md leaves them out to stay under 20,480 bytes, and its seat reads FICCVoice.md 0 once.
- SKILL.md 2: wording-only (writer patch, step ⑤) is for a passage whose facts are tied out and whose sentences carry no argument. A smoothing request (`说顺`) on an author's passage that argues goes as a short piece in writer draft mode, with its material rows (dispatch-notes.md 1 item 7) and with reorganization inside the node authorized (FICCOutline.md O69). The author's judgments may not change.
- SKILL.md 2, added 2026-11-07: facts from the attached rows may only complete an example the author began, each named by its row. A qualifier the passage omits stays under I4 (named and handed back per V04). Restoring whose, which indicator, when, unit, basis or sample of a fact already in the passage is not bringing one in (I7, FICCOutline.md O70).
- SKILL.md 4 item 14 (new): such a request is a content task before a wording task, whoever holds the pen. T0 dispatches it and never smooths it itself.
- references/dispatch-notes.md 1 item 8: a passage that argues goes as a short piece per SKILL.md 2, and the packet carries SKILL.md 2's authorization sentences verbatim (from “A smoothing request” through “does not widen authorization”).

Consolidation of FICCVoice.md (user ruling 2026-11-06, installed 2026-11-07):

- V52 is retired. Its line on the reader's question in a lead moves into V22: the next sentence opens with a back-reference or an add-on marker (FICCCompose.md C03).
- FICCCompose.md, FICCStructure.md, connectives.md, writing-checklist.md and FICCStructure-rationale.md cite V22, V53 or V54 where they cited V52. xref_check.py drops V52 from the polish excerpt's required list.
- V54: when one seam carries two layers of relation, mark the layer the relation sheet names (FICCStructure.md S29). When two layers nest across two seams, the outer word goes at the outer seam and the inner word at the inner seam. writing-checklist.md item 13 follows.
- V21: the side-by-side line is gone; I3 covers it.
- V25: the same-level, one-dimension and one-basis test is settled before writing (FICCStructure.md S24, S19, S14), and the line on a cause, its example and its result is gone.
- V32: the name-table description points to FICCOutline.md O32–O33, and the line on other people's views points to V57. V57's outline side points to FICCOutline.md O91.
- V04, V07, V26, V32 and V40: the writer hands back per V04 (where a hand-back goes: SKILL.md 3) instead of sending to T0 or the outline agent. V04's permission lines point to FICCOutline.md 7.3 and O69–O74.
- V22 forbids mechanical repetition of a connective or a filler; repeating the noun to carry a relation (V07, V12) is allowed.
- V32: a sentence with numbers may use the short name V26 allows within the paragraph, never a coined label. V34 drops “Correct per user feedback”.
- V40 separates the cold read of your own node from the cold read of another's draft. Section 8's reasoning pointer lists V15, V22, V29 and V53.
- The four voice excerpts mirror these lines. scripts/budget.json sets the caps of FICCVoice.md (38,883 → 42,268 characters), FICCCompose.md, FICCStructure.md and the four excerpts to the installed sizes.

Inline seat and scripts (2026-11-05):

- references/dispatch-notes.md: new section 7, Inline seat. Since 2026-11-05 a model with no tools, fed only what the packet inlines, drafts and patches node bodies, and the ficc-writer card is the backup or comparison arm.
- Section 7 sets the draft and patch modes, the packet order, a seven-block state card, a three-part output contract, parallel lanes, one patch ruling per node, apply checks, findings mapped with findings_map.py, assembly and cost. SKILL.md 2 rows ④ ⑤ and the short-piece line name the seat as an alternative.
- The inline seat's scripts (`scripts/inline-seat/`) are not included; see README and `skills/ficc-voice/scripts/README.md`.
- references/placement-record-template.md: new section 6, the inline-seat fields per node (`底稿`, `来源`, `带入`, `更新`, `保留`, `不写`, `上限`, `伏笔`, `必改句`).
- New scripts (see scripts/README.md): cjk_ids.py, node, line, block and unit ids inside Chinese text without `\b`, and stripping of line references into other documents; heading_list.py, the heading list of a draft read off its outline; findings_map.py, check findings routed to outline nodes by draft line, exit 2 when draft and outline headings do not align.
- outline_slice.py 1.0.1 reads node headings through cjk_ids.py, so an id glued to Chinese text is cut right. It has no new options and now needs cjk_ids.py.
- references/dev-notes.md, a stub here, gains headings 58–60.

## 1.1.0 (2026-11-04)

Rebuilt from the author's tree of 2026-11-04 with the same release rules as 1.0.0. Nine files are new, none removed. FICCStructure.md is unchanged.

Writing rules (`skills/ficc-voice`):

- FICCVoice.md: new V57, views and inferences are not objects. A view, reading or inference is never the subject or object of a verb that moves it, and `读法`, `解读`, `视角`, `判别读数` are not used as labels for our own interpretive moves. Its check regex is the one voice_check H9 uses.
- FICCVoice.md V37: each of the six AI-tone items now points to its home rule (roadmap sentences C01, C06; hollow claims C02, V38, V36; template tone C09, C11, C19; term pileups V32; end-of-paragraph uplift C17, C19; transition fillers C17, V22).
- FICCCompose.md: new C24, define once, then combine in short form. Two or three indicator outcomes name each indicator in full once and then state the outcomes in short form; more than three go into a table. The section 7 check covers C01–C22 and C24.
- FICCOutline.md: new O91, claim lines speak the article's language. Research vocabulary (`读法`, `判别读数`, `对手假设`, `反例`) is translated before it enters a `主旨`, `任务` or `展开` line or the name table. O64's foreshadowing line now states the outliner's own step and points to FICCCompose C15. The text of section 10 (Conclusion) moved to references/FICCOutline-rationale.md.
- SKILL.md relay table: outliner build reads FICCOutline.md 1–4 and 7–8; the structurer relates on the outline view and node slices; the composer gets the node slice; writer polish reads references/voice-excerpt-polish.md. The counter-view seat is renamed `标题级反驳席`. Item 6 points to O58, and item 8 defers to references/clarity-acceptance.md. A trial line names `ficc-conductor`, a card that is not included (README).
- New references/voice-excerpt-draft.md, -polish.md, -patch.md and -coldread.md: per-mode excerpts of FICCVoice.md. Section 1 copies the rules verbatim and section 2 says how to use them. The writer card reads them instead of FICCVoice.md in full.
- references/dispatch-notes.md: new section 6, outline slices (the default since 2026-11-03). Patch packets name their excerpt. A recheck covers the changed-sentence table, and number_set_diff.py runs before any re-tick. Rulings are batched per stage.
- references/clarity-acceptance.md adds V57, C24 and H6, and the “！” rows cite V36 and V19. compose-excerpt.md adds C24. glossary.md covers C01–C24 and adds `标题级反驳席`. format-and-maintenance.md defers to clarity-acceptance.md.

Hand (`skills/ficc-hand`):

- FICCHand.md 3.1 ⑥, task roles. The trunk question (主干问题) governs evidence, main judgments, outline and acceptance. Explicit must-answers (明确必答项) keep their delivery duty. Hint branch questions are exploratory leads (探索线索) that owe no answer or section of their own. Critical dependencies (关键依赖) are checked against the originals first. Leads and sparks share one ranking, and T0's own `[explore]` questions stay off it. Sections 3.2–3.8 carry the roles through, and the red team is dispatched as `refuter-t1e`.
- references/handoff.md: fields 1, 6 and 12 are extended. A new section 2.1 maps every field of the handoff note to the seven-block stage-handoff state card. A trial line names `ficc-conductor`.
- references/map-template.md: the question tree gains columns for task role, use for the trunk, destination in the text and ordering reason. report-skeleton.md, outline-from-research.md, materials-manifest.md and digest-extra-fields.md carry the roles. cost-estimate.md adds T0 at long context, updates of a previous version, a worked example and the ledger command.

Agent cards:

- ficc-outliner: build reads FICCOutline.md 1–4 and 7–8 (7.3 only when summarizing); check reads the outline view; O91 applies in every mode.
- ficc-writer: polish reads voice-excerpt-polish.md, draft adds voice-excerpt-draft.md, patch reads voice-excerpt-patch.md, cold-read reads voice-excerpt-coldread.md; rechecks read only the changed range.
- ficc-structurer and ficc-composer work from the outline view and node slices. ficc-mapper copies task roles into the question tree and never infers them.

Scripts (`skills/ficc-voice/scripts`, see its README.md):

- voice_check.py 4.3 → 4.5: H9, nominalized views (V57), is a review candidate under `--clarity`, narrowed in 4.5. The `不是……而是` and `段末升华` density rows list each hit's line (`density_hits` in `--json`).
- xref_check.py checks the four voice excerpts against FICCVoice.md, and the C numbers in section 3 of compose-excerpt.md against C23 (`--selftest-excerpt`).
- cjk_space.py skips .tsv, .csv, .json and .jsonl files and keeps TAB gaps in Markdown table rows.
- New: outline_slice.py (node, chain, names and view slices of an outline); budget_check.py with budget.json (character caps for the rule and excerpt files); changed_sentences.py (the changed-sentence table for a recheck); number_set_diff.py (number tokens of the frozen and the current draft before a re-tick). changed_sentences.py and number_set_diff.py import sentence_diff.py from shared-protocols, which is not included.

## 1.0.0 (2026-10-18)

First public release of FICCWriting, a set of five skills for writing Chinese FICC prose with Claude Code. Hand (ficc-hand/FICCHand.md, card ficc-mapper) comes first and forms the views: from a topic and a corpus it delivers a view outline, whose tree ficc-outliner builds, and a materials index. It ships in `skills/ficc-hand` and depends on skills that are not included. The writing relay follows. Outline (FICCOutline.md, card ficc-outliner) builds the outline tree and decides where each story or change sits. Structure (FICCStructure.md, card ficc-structurer) judges the relations between nodes and issues the relation sheet. Compose (FICCCompose.md, card ficc-composer) organizes the paragraphs inside a settled node. Voice (FICCVoice.md, card ficc-writer) settles sentences and wording. These four ship in `skills/ficc-voice`, whose SKILL.md routes the relay.

Licenses: the scripts (everything under `skills/*/scripts/`, plus `install.sh` and `uninstall.sh`) are under the MIT License; everything else (rule files, references, agent cards, README, docs) is under Creative Commons Attribution-NonCommercial 4.0 International. The corpus and the quoted letters, reports and drafts are published with the owner's permission under the same CC license. See `LICENSE`.
