# Clarity acceptance

Relay step ④ (SKILL.md 2): read the body, then check originals; scripts replace neither. Checkers locate and classify; the authorized writer mode (patch or host-paragraph draft) writes body sentences.

## 1 A01 Three reports, five bans: cold read, source check and findings

- **Cold read before scripts.** At the V34 bar, the cold reader gets only the finished draft and full name table; script output opens after findings. Rebuild first sentences by layer: an opening that does not cover what is below it, adjacent siblings with no nameable relation, a first sentence with no seat (FICCStructure.md S08), or a subordinate at their level or in its own sentence (FICCVoice.md V29) is an A finding (并、移). Check per FICCVoice.md V37 and V40 that the reader can restate each block's judgment, its relation to what comes before and after, and each judgment's subject and conditions of application. Run the checks item by item: the paragraph opening covers the judgments that follow (FICCVoice.md C02); each seam names its true antecedent (C13); every condition and exception of a result is found (V17); each back-reference can take the full name (V23); with word meanings known and notes dropped, no premise of the argument goes missing (V29).
  - Lead first (FICCVoice.md C03): before the body, from title and lead alone note why the question matters, the answer and its reason, the mechanism's chain and what would change the answer; then place each part's heading on the chain. A part that cannot be placed, or a lead sentence that only restates a part's readings, is an A finding.
  - Views are not objects: no “读法／解读／视角／判别读数”, no view that “加强／占上风／站在一边” (V57).
  - Enumerated outcomes define indicators once and combine in short form (C24).
- **The source-check seat holds the originals independently** (tier: `shared-protocols/source-check.md`, Review tiers), never the writer's result sheet alone. It does FICCVoice.md V38's two-way check item by item and sentence by sentence, unit and scope included; a new position may be a figure or table note, the appendix or `notes.tsv`. An old-to-new sentence map is scratch for the check, never a deliverable.
- **Three reports: a finding reports only** `节点与原句位置｜会误读成什么｜动作类（拆／并／移／回指／交还核源）或待核问题号` (place; misreading; action: split, merge, move, back-reference, return for source check, or question number; ficc-ledger matches these tokens). Grade A for likely misreading or an unclear role of a number, term or note under its judgment (move/merge), B for slowed reading; cite the rule. A requested basis, gloss or qualifier names its V29 home, never repeats an existing explanation. Preserve each assertion's object, scope, denominator and attribution via the name table or unambiguous local reference within one paragraph, restated in a new paragraph; no mandatory article-specific strings. Lead limits: C03. Explain false alarms. Cold readers may add ≤3 `写得好｜原句或位置｜好在哪｜适合什么情形` rows (passage, why it works, fit), option candidates for ficc-ledger (FC84), never grades.

- **Five bans.**
  - No model-written example fix and no replacement wording.
  - Without the original in hand, prescribe no cause, direction, holder, unit or confidence.
  - A content gap goes out as a numbered question to the source-check seat.
  - The verifier pastes source lines and recomputations, never body sentences.

## 2 A02 Bounded patches and the five-gate recheck

- **Scope.** Name the repair unit: `sentence patch`, `host-paragraph draft` or `outline return`. Sentence patches change only named sentences and directly affected openings; return other changes. Host repairs use authorized `ficc-writer draft`, not the inline seat. Every host repair runs `changed_sentences.py FROZEN CURRENT`; confirm edits stay in the authorized host paragraph and directly affected seams. Never force semantic fixes into long parentheses to fit patch bounds.
- **B grade adds nothing.** Every B-grade attempt, host drafts included, checks node net-CJK delta `<= 0` against the frozen baseline. Minimize added characters, not changed sentences; report net CJK change and new parentheses per node.
- **Fixed wording.** Use `固定写法` (fixed wording) only for O51 negation/disjunction/scope fragments and exact lexical/numeric terms, never multi-clause semantic replacements.
- **No new number in a patch.** New derived numbers return to the living outline for signed derivation rows (FICCOutline.md §5; FICCVoice.md V26).
- **Five gates for every new sentence**, T0 edits included: value, adjacent unit, holder, direction and condition polarity (“或” never becomes “和”).
- **Sign-off.** Only the independent source-check seat clears a numeric or basis difference against the original; the writer cannot.
- **Return routes.** Via T0: position, claim, order or length to outliner; relations to structurer; paragraphs and wording to writer (FICCVoice.md V04). Drafts may split within settled relations; revisions stay authorized. Report a wider unit before editing. Missing evidence returns to research; never invent it.
- **Pace.** One repair round plus one targeted recheck (dispatch-notes 2.3–2.4), with affected paragraphs and seams.

## 3 Scripts and format

The writer runs these before node submission; T0 runs them after assembly:

```sh
python3 ~/.claude/skills/ficc-voice/scripts/voice_check.py <稿件路径> --clarity --names <提纲路径>
```

- voice_check v4.7: H1–H6 are hard in the default mode. Under `--clarity`, H1 internal labels, H5 quotation-mark format and H6 semicolons in prose must be fixed. Necessary retentions in verbatim quotes of the original go to T0.
- H10 (a paragraph over ten sentences; 400 CJK needs `--max-para-cjk 400`) is a review hint, not a cut line (FICCVoice.md C08).
- A paragraph with ≥30 number strings is listed as `重段待处置` (the heavy-paragraph list). The exit code does not change, but it must be disposed of before handover (FICCVoice.md V39). An outline working word in the body is listed as `工作词待处置` (working word to dispose of): replace it with the name table's form or plain words before handover; the writer got the list beforehand (dispatch-notes.md 7 item 12).
- In clarity mode, H2 roadmap, H3 short list, and H4 antithetical headings are only listed for review. The real problems are reporting the arrangement without a judgment, using labels in place of statements, and distorting the meaning for symmetry. Clear steps, complete points, and parallel headings that aid comparison may stay.
- “！” rows: only “不是……而是” (not … but; criterion FICCVoice.md V36) and the dash (FICCVoice.md V19) are handled before submission, until the row no longer carries “！”; the rest are only counted. This is not a clarity standard. A fix must not harm the original meaning; report conflicts, such as a sentence kept verbatim, to T0.
- Verify the hazard list (`隐患清单`) item by item. Sentence length, clause count, noun-string length, and character frequency are only search clues; set no new thresholds. Handling: V39.
- The skeleton (`骨架`: first sentences by layer, free-standing definitions, dense parentheses) and `层次线索` (three or more parentheses in a sentence, openings on a tool word such as 份额 or 本文, restated readings to avoid with `--outline`) only report (FICCVoice.md V29).
- `段首信噪比` (signal-to-noise of openings) lists a lead, part or section opening, or paragraph first sentence packed with numbers, asides, a source compilation or a roadmap: check that the claim leads and the detail moves later (FICCVoice.md C01). Its block `导语线索` (lead clues) lists for the lead, with no threshold: length against the N0 cap, parts never pointed to, asides other than pointers, sentences of two or more non-date numbers, lead paragraphs echoing separate parts' openings; an undetected lead boundary is reported as unchecked.

Read actual usage; never replace words from a banned-word list. Fix AI-tone runs per FICCVoice.md V37 (its six items point to their home rules). Also watch for generic prescriptive sentences with no agent. One occurrence is not itself an error. A numeric report cannot prove a draft clear, and zero script hits do not excuse the cold read.

Arguments and limits: scripts/README.md. Layout: references/format-and-maintenance.md.
