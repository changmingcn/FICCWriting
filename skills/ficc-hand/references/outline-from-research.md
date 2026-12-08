# Building the outline from FICCHand research

For ficc-outliner at FICCHand step 5b, when the packet names this file. It adds to FICCOutline.md, which governs where they differ. Moved from the ficc-mapper card's outline mode, 2026-10-17 (user: only ficc-outliner builds the tree).

## Inputs

- `立论.md`: the parent's ruled views (leading view, what is adopted and what only contrasted, the strength of each judgment).
- `brief.md`: the trunk (decision) question, the explicit must-answers with the delivery place each asks for, and the exploratory leads.
- The map (`脉络图.md`), the ledger (`ledger.md`) and `<文稿名>-资料索引.md`.
- `~/.claude/skills/ficc-hand/references/report-skeleton.md`: the default tree. Start there, then grow by content.

## Build `<文稿名>-提纲.md`

Select by the reader's question and the ruled argument in `立论.md`, never by research-row order. For each map row, apply FICCStructure.md S08/S14 to choose one home: trunk claim, host-attached limit, figure/appendix note, or research record only. Within those admissions: a node carries retained findings, necessary background or contrast, or the content an explicit must-answer requires; a map row whose `成文去向` (destination in the text) is `仅工作记录` (working record only) gets no node; a lead's finding enters only when it serves the answer, where the argument needs it: a trunk step, its own level when it can change the root claim, or a branch finding under the step it serves; each explicit must-answer gets the place `brief.md` names (its own node, an appendix before the source list, or a named node). Never infer must-answers or the number of sections from map rows.

Name table per FICCOutline O32–O34; node lines per O31; depth per O24 (to paragraph groups); order per O18. Research adds:

1. Head: the decision question in the user's words, the explicit must-answers and where each is delivered, time window, data cutoff, what this pass may add. The root claim answers the decision question, with confidence and its limiting link.
2. Name-table rows come from the confusables section of the map.
3. Each claim states a view the parent ruled, at the strength `立论.md` fixes: time windows matching the data; model results as ranges with the model named; one-house findings attributed; degree words (“创新高”, “仍”, “几乎”, “主要”) only where the source says them; no causation that neither a parent ruling in `立论.md` nor the evidence supports (a research inference the parent approved stays, marked with whose it is, its grounds and its conditions); “材料没说” never turned into a denial.
4. A disagreement `立论.md` does not rule: state it per O21 and put the node on the open-question list.
5. Order line: the ordering reason (O18), taken from the question tree's `成文排序依据` (ordering basis) column where the node maps to a question-tree row, otherwise written per FICCOutline 3.1; never a bare `Q<id>`. Use the living-outline relation slots in FICCStructure.md §6; write no relation types: ficc-structurer rules them. No separate relation sheet or legacy relation annotations.
6. Each node's unfolding line lists the index ids it uses (E, Q; F rows go to the figure table, FICCOutline O92), adopted apart from contrast-only (“采纳：E12、E15；对照：E20（Citi）”); every leaf has them.
7. Node ids N-prefixed only; line numbers of other files go in backticks.
8. Carry register rows' `now` (line number + now text) under the nodes that use them. Mark the author's own sentences `〔作者亲写·逐字〕` and droppable nodes `〔可舍〕` at the end of the claim line.

## Done when

T0 accepts the tree against this list and the rest of this file (FICCHand.md 3.6).
- No node exists only because an exploratory lead was listed; each explicit must-answer sits where `brief.md` names.
- The order line says so where the two adjacent blocks could swap (FICCOutline 3.1); nodes near the leaves are written combined (FICCOutline 4.2).
- No body-text sentences. Everything that can be settled on the outline is: measurement bases and indicators, data windows, the name table, the change worksheet.
- Droppable nodes carry `〔可舍〕`: the text runs 30% to 50% longer than the outline and deleting repetition trims only 10%, so a short piece makes its cuts on the outline.

## Before handing back

- Headings: check per FICCOutline.md O81 (with `--names <outline file>`).
- Run `python3 ~/.claude/skills/ficc-hand/scripts/tieout.py --outline <outline> --against <index> <ledger>`; fix or list every miss. Exit 3 (`未检查`, unchecked) means a claim line or the name table is in a form the script does not read, or a token is ambiguous (`待核`): fix the markup or resolve the token and re-run.
