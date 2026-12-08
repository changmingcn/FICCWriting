#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""outline_slice.py (2026-10-25; 1.0.1 2026-11-05; 1.1.0 2026-11-11; 1.2.0 2026-11-21; 1.3.0 2026-11-26; 1.4.0 2026-11-26; 1.4.1 2026-11-26; 1.5.0 2026-12-03; 1.6.0 2026-12-03; 1.6.1 2026-12-03; 1.7.0 2026-12-05; 1.8.0 2026-12-05; 1.9.0 2026-12-06; 1.10.0 2026-12-06; 1.10.1 2026-12-06) -- slice a FICC outline (<文稿名>-提纲.md) by node id.

Outline format: FICCOutline.md 4.2; node ids N-prefixed, dotted, positional (N0 is the root,
N3.1 sits under N3).  The outline file stays the one home: every slice is printed to stdout
and nothing is written back.  Standard library only; parsing adapted from kit-1.2.0
(kitlib.node_blocks) and voice_check.py (name table).  Node headings are read with
cjk_ids.NODE_HEADING_RE (same directory, required): the id may be glued to the heading text
("## N1一、…", "### N1.9总起"); 1.0.0 used `\b` there, which cut "N1.9总起" to N1 and dropped
"## N1一、…" (1104 draft task: 81 of 91 nodes found).
Field lines (任务, 顺序, 关系, 标注, 展开, 收尾) are read in both spellings, '任务：' and '**任务**：' / '**任务：**'
(1.1.0; 1.0.1 read only the plain one, so a bold outline lost every 任务, 顺序 and 关系 line in chain and view).
'收尾：' (1.1.0, second part) assigns a section's close: its text starts with the id of the node whose unit
writes the close (a whole token, R6; free text may follow) or is a waiver '不设（<who ruled, why>）' (R7; never on
N0).  Only a top-level bullet counts, read with its continuation lines (R11).
1.2.0 reads the single living outline (FICCOutline.md §4.2) as JSON (`fields`): the H1 revisions
'# …｜树r3｜材料r2｜截至…', the question card (研究问题, 目标读者, 范围排除, Q-rows split on '｜' into 判断, 门槛, 分母,
窗口, 删去后…, 若材料未决), the edge table (ends sorted by numeric id tuple, key 'N2.1—N3.2', status 已定/待据/不成立;
edge_conflicts: one sorted key on two or more rows), the renumber list ('- 旧号→新号｜树r<k>'), and per node the
slot lines 〔标题〕 **主旨** 任务 顺序 接前 分担 边 展开 收尾 事实 算式 消歧 段k/段 (repeated labels kept in order) plus the
legacy 关系 and 标注.  Both label spellings, top-level lines only, continuation lines joined, cells split on '｜',
placeholder text <…> kept raw (a gate decides).  Library: living_fields(block_lines), tree_head(text), fields_json.
1.2.0 (W1-O2) adds `check-0to1`, the pre-prose gates of FICCOutline.md §9 and FICCStructure.md §7 in machine form, read off fields_json:
(a) Z-SWAP a metric (number with a METRIC_UNITS unit or a currency) in a 主旨 判断/因 slot, N0 included; identifiers
pass the swap test (ids, years, quarters, FY25, 第2期, months, dates); a bare number is Z-SWAP? (warning).
(b) Z-DENOM a ratio 门槛 (% / x 倍 率 比 bp) with an empty or <…> 分母; Z-Q no Q row, more than 4, or a Q whose 门槛,
窗口 or 删去后会答错什么 is empty, <…> or a bare 会/是/无.  (c) Z-SHARE a node with children lacking a 分担 row, a
无人担/重复担/子项合计仍证不出 cell not reading 无, an item naming a non-child, a child in no item.  (d) Z-EDGE one
sorted key on rows of different status (both ids named; same status: Z-EDGE?, warning), an endpoint not two node
ids with blocks, no status, 已定 with an empty/<…> 凭据, 已定 causal (CAUSAL_WORDS) with no '@' in 凭据, a causal
接前 (node or 段 row) with no '@'.  (e) Z-FACT one anchor 写全 in two nodes, a 回指 to an anchor 写全 nowhere or naming
the wrong 写全处 (1.9.0: 入注 owns like 写全; an 入注 naming no destination); Z-QUOTE (with --sources NAME=PATH) a 消歧 quote not a verbatim substring of its anchor's source,
whitespace-normalised, or a source not given; without --sources Z-QUOTE-SKIP.  (f) Z-PARA a heavy node (>5 写全
facts or any 算式) with no 段k row (段：不拆 does not excuse it), a 段 row citing >5 facts; Z-SIGN (warning) an
unsigned 算式 row.  Library: gate_findings(text, sources), swap_tokens(text).
1.3.0 (2026-11-26, the lead as the reader's map: FICCOutline.md O08, O10, O76, O84) reads the card's
'为何重要：<…>@<出处>' line (card.why: text, source after the first '@', inferred when 推定 is written, none when
未给) and the Q cell '｜答于：<节点号>' (answered_at).  Gates: Z-Q also a 答于 missing or naming no node block; Z-PARA
also N0 over three or more parts (its children) with no 段k row (段：不拆 included); (g) Z-LEAD? (warnings, exit code
unchanged, no threshold): two or more N0 段k rows whose cited facts (写全处N… note, else the fact's 写全 owner) each
sit in one top-level part; a top-level part (附录/出处 parts aside) that no N0 段k row names (id, heading or 〔标题〕
text, 第k章/第k部分) or cites; an N0 判断 holding a ；-list.  Library: lead_findings(nodes, owners), parse_why(text).
1.3.1 (2026-11-26, review round 1): Z-Q also a 答于 naming N0 or a heading-only node (children and 展开 holding
不设开头段), and Z-Q? (warning) a 答于 naming two or more nodes (only the first gets the criteria); the 答于-missing
hint adds the N0 re-plan by O76.  Parts: N0's trunk parts are its children less those headed 附录, 出处, 参考文献 or
参考资料 (heading or 〔标题〕, after the id and any 第k章/k、 numbering; PART_SKIP_RE, trunk_parts), one test for
Z-PARA's N0 part count, Z-LEAD?, pack_node's part map and voice_check's 部.  Z-LEAD? also warns on retired lead
wording in N0's 展开 or 段 rows (答齐, 度量值至多, 白名单外度量值, 每/一/逐 账|章|部 一句, 各/逐/每 账|章|部 …摘要;
a match after 不/禁/勿/非/避免 is skipped).
1.4.0 (2026-11-26, the lead-pattern menu ficc-voice/references/lead-patterns.md) reads a node's '排法：P<n>（理由）' or
'排法：P<n>＋P<m>（理由）' line (fields: pattern {ids, reason, raw, line}; ids the P<n> tokens before the reason's
bracket, every P<n> of the line when none stands there, each once, as 'P<int>').  Z-PARA's N0 branch (three or more
trunk parts) adds two hard findings at 'N0 排法', besides the 段k rows: no 排法 line (or one naming no P<n>), and a P<n>
that is no '## P<n> ' section of the menu; Z-PARA-SKIP (skip) when the menu file is missing.  The menu path is
--patterns PATH (check-0to1, nodes --check-0to1), default LEAD_PATTERNS (../references/lead-patterns.md beside this
directory).  Library: lead_pattern_menu(text) -> {choose, patterns {P<n>: section}} (a section runs from its '## '
heading to the next '#'/'##' heading; pack_node cuts the A0c block with it), read_lead_patterns(path), parse_pattern.
1.4.1 (2026-11-26, menu review round 1): parse_pattern reads only the selection, the text before the reason (a
bracket opening with 理由, or a bare 理由 outside brackets): its bracketed notes ((主), (辅), a rejected P<n>) are
dropped, the P<n> left are the ids (main first), a <…> placeholder leaves none, and no P<n> is ever taken from the
reason (1.4.0 fell back to the whole line, so '<P号>（不选P7）' read P7); full-width Ｐ and digits read as ASCII.
Z-LEAD? (warnings) on N0's 排法: no reason, more than two patterns, two entrance patterns (the menu's 选择与混用
names them: '入口类（P…）'; entry_patterns(menu)).
1.6.0 (2026-12-03, the paragraph layer) reads '段0：' (a node's opening row) and '段k.j：' (a row one level below 段k,
still a top-level line).  fields: every para keeps k (an int; the string '2.1' for a 段k.j row) and adds id ('0', '1',
'2.1'), parent (None; '2' for 段2.1) and depth (0 段0, 1 段k, 2 段k.j, 3 or more is a hard error); all three None for
段：不拆.  A 分担 item may end in →段k (child '段1').  Gates: Z-SHARE also a leaf (no child, not N0) with two or more
top rows 段k (k>=1): the 分担 row maps each of them, roles 主干 or 链环 only, never 段0 or 段k.j, three cells 无.  Z-PARA
also a 段k.j without its 段k row, a row deeper than 段k.j, a first 段k.j whose 接前 does not name 段k, a top row below N0
whose 接前 reads 解说, two or more 主干 rows without 段0, a 段0 citing a fact that is not a 回指.  Z-GIST a 判断 holding a
semicolon.  Warnings: Z-SHARE? (three or more top rows, the later ones all 承接, 并列·附加 or 承段0), Z-DEPTH? (more than
five top rows, no 段k.j).  chain without --path is the position card (below); skeleton prints the headings, 判断, 分担 and
paragraph claims as an indented tree.
1.6.1 (2026-12-03, the dual review of 1.6.0): the position card keeps N0's 限 and 性质与把握 and the 下游禁改边界 of the
parent's 接前.  Z-SHARE reads the items of any leaf 分担, one top row included, and the whole role (链环/卫星 is refused).
Z-PARA also: 段0 not first, a number used twice, a 段k.j outside its 段k's group, a first 段k.j whose 接前 does not open on
段k, a 段 line no reader takes (indented, 段2-1, 段２, 段3（…）：; 1.6.0 only warned), 段：不拆 beside numbered rows; pack_node
refuses the last two (para_plan_faults).  check-0to1 --for-nodes ID …: on an outline older than 1.6.0 the gates of 1.6
(leaf Z-SHARE, these Z-PARA, Z-GIST) are hard on the named nodes and warnings (Z-SHARE?, Z-PARA?, Z-GIST?) elsewhere; every
other gate holds for the whole tree.
1.6.2 (2026-12-03, the re-read of 1.6.1): any bullet opening on 段 and a digit, or on 段：不拆, that no reader takes is refused,
whatever stands between the number and the colon (段2.1【限定】：, nested brackets).  Only a top row 段k is the plan a heavy
node or the lead needs; an orphan 段1.1 is none.
1.7.0 (2026-12-05, FICCVoice upgrade batch 1, P4 and the script half of P3): check-0to1 adds three warnings (gate h, exit code
unchanged): Z-PARAQ? a 段 row, or an older outline's 第k段/末段 plan inside 展开, that answers two or more opening questions
(答Q1、Q2, 答Q1–Q3) or carries 答Qk with the whole-piece reversal condition (改判 in N0 or next to 全篇/全文/根判断/总判断);
Z-FIGNAME? a name-table name ending in 表 or 图 that the figure/table list (a 配图/图表 section, a node's 图表： line or cell)
never names; Z-WORD? a working word (第N问, 开篇第N问, 根判断, 主判断, a Q-id next to a question cue and outside a 答/见
pointer) in 主旨 判断/因/限, a 段 claim or an M row's 用： wording.  A word inside a term the name table publishes (本篇写法)
is exempt.  H1_WORK_WORDS (voice_check imports it: H1 in 4.11, the 工作词待处置 review row since 4.12;
inline_common.DEFAULT_LABELS keeps a twin), published_terms.
`claims` prints what the widened outline refuter reads.
1.8.0 (2026-12-05, user ruling: instruct before writing; a check after writing reports): `work-words` prints the
working words that occur in this outline (H1_WORK_WORDS forms, 第N问 and 开篇第N问, question ids next to a question cue),
each with the name table's published wording (本篇写法) or 'no published form: say it in plain words'; pack_node puts
the same list into block 5 of every inline packet (outline_work_words, work_words_line: one function for both).
1.9.0 (2026-12-06, user ruling FC87, the reader's chain of thought; FICCOutline.md O51): a fourth fact state, the
note entry '入注 <anchor>（图N注／表m注／附录·口径与注解）' (FACT_MODE_RE).  Z-FACT counts it as the fact's owner beside
写全 (one anchor 写全 and 入注 in the same node is one owner), a 回指 may point at it, and a note entry whose
parenthesis names no figure note, table note or appendix (NOTE_DEST_RE) is hard.
1.10.0 (2026-12-06, the fractal-layer panel D2, D4, D5, D6): `pack` prints the writer's node slice: the blocks as
`node` prints them, a seat line before every top row 段k (k >= 1), '段k｜担：“<its 分担 element(s)>”｜接前：<its 接前>｜守不写：
<fences>〔守不念〕｜入注：<anchor→destination, …>' (all derived from the outline's own fields, nothing hand-filled: 担 = the
分担 items mapped to 段k, or on a parent the items of the child ids the row names, else 无; 守不写 = the 禁写 of the 消歧 rows
whose anchor the row cites, the node's 下游禁改边界, the
禁写 of the 消歧 rows no row cites; 入注 = the row's facts the node marks 入注, with their destination), and 〔守不念〕 (kept
by the writer, never recited to the reader) after each 消歧 禁写 cell and the 下游禁改边界 cell of a 接前 line.  Library: pack_block(lines), the one
function pack_node's living A1 uses.  A first 段k.j may write its 接前 as 承段k“<words of 段k's 判断>” (names_para reads the
quote; 段k·解说 and a bare 承段k still read).  check-0to1 adds three warnings (gate i, exit code unchanged): Z-SEAT? a 分担
element that is not a verbatim part (whitespace and width aside) of its node's 主旨 判断 cell (the text before the first ｜:
a leaf's 分担 quotes its own 判断), or a 段k.j whose 接前 has no 承段k“…” quote, quotes another row, or quotes words not in
段k's 判断 cell; Z-FENCE? a 段 row's 接前 holding fence wording (不读成, 不写成, 不等于, 不是……而是, 不与……并读; quotes aside):
it belongs to 消歧·禁写 or the 下游禁改边界; Z-OPEN? a 段0 row saying how the section is written (分写, 先……再写/讲/看…).
1.10.1 (2026-12-06, review fixes FX1): a figure row's 不能怎样读 is a caveat for the reader, its figure note: never marked
〔守不念〕, never in 守不写.  Z-SEAT? on N0 reads the 主旨 判断 plus its 因 chain (S32), and warns on an N0 top row whose
接前 reads 解说 (S18; Z-PARA still refuses it only below N0).  Z-FACT: an 入注 naming the appendix owns the fact only when
the tree has that appendix node (heading or 〔标题〕 holding 附录 and the name after it); otherwise the 回指 and ownership
errors stand and a warning Z-FACT? names the missing node.

Usage:
  outline_slice.py nodes OUTLINE [--check] [--closes]
                                                id, depth, heading text per node block;
                                                --check exits 2 when a block lacks a **主旨** line;
                                                --closes (implies --check): every node with three or more
                                                children, N0 included, needs a 收尾 line (CLOSE-UNASSIGNED);
                                                a 收尾 line on any node is validated (R10): it names a
                                                descendant with a block (CLOSE-BAD-TARGET), starts with a
                                                whole id or 不设 (CLOSE-UNREADABLE), a waiver carries a
                                                non-empty parenthesis (CLOSE-WAIVER-NO-REASON) and is not on
                                                N0 (CLOSE-WAIVED-ROOT), one per block (CLOSE-DUPLICATE); exit 2
  outline_slice.py node OUTLINE ID [ID ...]     those node blocks verbatim, in document order
  outline_slice.py pack OUTLINE ID [ID ...]     the writer's slice (1.10.0): after a comment line, those node blocks in
                                                document order with a seat line before every top row 段k (k >= 1):
                                                '段k｜担：“…”｜接前：…｜守不写：…〔守不念〕｜入注：<anchor→destination>'
                                                (担 无, 守不写 无, 入注 无 when the outline gives none), and 〔守不念〕
                                                after every 消歧 禁写 cell, 下游禁改边界 cell and figure-row 据 clause
                                                that says how not to read it (text kept by the writer, never recited)
  outline_slice.py chain OUTLINE ID [ID ...] [--path [N]]
                                                ancestors of ID (root first, ID excluded).  Default, the position
                                                card (1.6.0): after the usage line, the direct parent in full
                                                (heading, its own 〔标题〕 line unless it repeats the heading, enclosing
                                                《》 ignored, 主旨 without its 因 slot, 任务, the 下游禁改边界 of its
                                                接前, the whole 分担 row and the item this node carries), N0 farther up
                                                as its heading and 主旨 without 因, other ancestors only for a 收尾 line
                                                this unit writes; then one line for the sibling before and after each
                                                id.  Neither 主旨 is cut to a length: its 限 governs the node.
                                                --path: after a usage line, per ancestor the heading; the
                                                〔标题〕 line as above; for N0 and for an ancestor with no
                                                〔标题〕 or only '〔标题〕无…', '- 主旨（开头）：' (asides cut,
                                                two sentences or 200 characters, then a pointer); the 任务
                                                line; below the root, '- 关系（对上一级）：' (the clause naming
                                                its parent, else its 关系 lines verbatim; a placeholder 关系
                                                line, empty or 待回填…, prints nothing) and, when ID sits on
                                                that ancestor's first or last edge, its 顺序 line.
                                                --path N (integer >= 1): as --path for the nearest N ancestors
                                                of each id only.  Put --path after the ids.
                                                Every mode: an ancestor whose single 收尾 line names a node
                                                under it whose subtree's last node (document order; the
                                                node itself when childless) is one of the ids (R8) gets
                                                '- 收尾（本单元写；照 FICCVoice.md C17：…）：<text>' at the end
                                                of its block (R12); outside --path N it prints as its
                                                heading and that line only.
                                                Several ids (a writing unit, R5): one comment line naming
                                                them, the usage line once (--path), every ancestor of any
                                                id once (root first, document order; an ancestor that is
                                                itself one of the ids is left out), the fields being the
                                                union over the ids (顺序 when at least one id is on its edge)
  outline_slice.py names OUTLINE (--ids ID ... | --text FILE ...)
                                                name-table header + the rows whose terms occur in
                                                those node blocks or files; 'kept K of N rows' on stderr
  outline_slice.py view OUTLINE                 brief view: heading, 〔标题〕, **主旨**, 任务：, 顺序：,
                                                关系：, 收尾： lines of every node
  outline_slice.py skeleton OUTLINE [ID ...]    the outline's skeleton, indented by tree depth: node id and 〔标题〕,
                                                主旨 判断, 分担 (element→endpoint·role), then the claims of 段0, 段k and,
                                                one step further in, 段k.j; no facts, 算式, 消歧 or 标注
  outline_slice.py claims OUTLINE               the question card's Q rows (判断, 门槛, 分母, 窗口); N0 and every level-1
                                                and level-2 node: heading, 〔标题〕, 主旨 判断 / 因 / 限 (性质与把握 when
                                                written); every node's M rows (消歧 rows numbered from M1 per node, as
                                                pack_node numbers them) as 'M<k>｜用：<固定写法>'; a deeper node prints only
                                                for its M rows.  Nothing cut, nothing counted (1.7.0)
  outline_slice.py work-words OUTLINE [--line]  the working words that occur in this outline (H1_WORK_WORDS forms in
                                                table order, then 第N问 / 开篇第N问, then Q-ids next to a question cue),
                                                one per line 'word → “本篇写法 cell”' or 'word → no published form: say
                                                it in plain words'; a word inside a published term is not listed;
                                                --line prints the block 5 line pack_node writes instead; none: no
                                                stdout, a count on stderr, exit 0 (1.8.0)
  outline_slice.py fields OUTLINE [ID ...]      JSON on stdout (always JSON): version, outline, tree_rev, material_rev,
                                                card, edges, edge_conflicts, renumber, nodes {id: heading, line, parent,
                                                children, gist, task, order, follows, edges, share, expand, close, title,
                                                facts, derivations, disambig, paras, legacy, pattern}; no ids = every
                                                node
  outline_slice.py check-0to1 OUTLINE [--sources NAME=PATH ...] [--patterns MENU] [--for-nodes ID ...] [--json]
                                                the pre-prose gates: one line per finding 'CODE where: why
                                                (line N)' (where = node, Q, edge id or sorted key, 'N1.2 段2',
                                                fact anchor, '-'), or --json: a list of {code, sev, where, why,
                                                line}, sev hard / warn / skip; counts on stderr; exit 2 on any
                                                hard finding.  Also `nodes OUTLINE --check-0to1 [--sources …]
                                                [--patterns …]`: the node rows (and --check/--closes lines), then
                                                the findings.  Warnings of 1.10.0 (gate i): Z-SEAT? (分担 element or
                                                承段k“…” quote not verbatim in the 判断 above it; a 段k.j with no quote),
                                                Z-FENCE? (fence wording in a 段 row's 接前), Z-OPEN? (段0 says how
                                                it is written: 分写, 先……再写).  --patterns: the lead-pattern menu Z-PARA checks
                                                N0's 排法 against (default LEAD_PATTERNS).  --for-nodes (after the
                                                outline): the nodes to be written now, on an older outline (1.6.1)
  outline_slice.py --self-test                  synthetic fixture, assertions for every subcommand
                                                (--selftest is an alias, K-OS-2)
  outline_slice.py --version

Exit codes: 0 ok; 2 unknown id, a node block without a **主旨** line (nodes --check), duplicate
node ids (nodes --check), a close finding (nodes --closes), N after --path not an integer >= 1,
no name table (names), unreadable file (fields and --sources included), a hard gate finding (check-0to1, nodes
--check-0to1), a bad --sources entry, --sources or --patterns without --check-0to1; 1 a failed self-test.
"""
import argparse
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cjk_ids  # noqa: E402  (sibling module; the one home of the id patterns)

VERSION = '1.10.1'
NODE_RE = cjk_ids.NODE_HEADING_RE
TREE_END_RE = re.compile(r'^#{1,2}\s+(?!N\d)')          # a non-node '#'/'##' heading ends the tree
FIELD_RE = r'^\s*(?:[-*+]\s+)?'
FIELD_LABELS = ('任务', '顺序', '关系', '标注', '展开', '收尾')
ID_CORE = r'N\d+(?:\.\d+)*'
ID_END = r'(?![A-Za-z0-9_]|\.[A-Za-z0-9_])'          # R6: a whole token (N1.3X, N1.3.abc, N1.3e2, N1X are not ids)


def label_pat(pat):
    """field_label for a label given as a regex (1.2.0: '段([0-9]*)', '范围排除（…）')."""
    return r'(?:\*\*(?:%s)(?:\*\*\s*[：:]|[：:]\*\*)|(?:%s)[：:])' % (pat, pat)


def field_label(label):
    """Unanchored pattern for one field label in either spelling: '任务：', '**任务**：', '**任务：**'
    (full-width or ASCII colon).  The one home of the field spellings (1.1.0, K-OS-1 wave)."""
    return label_pat(re.escape(label))


def field_re(label):
    return re.compile(FIELD_RE + field_label(label))


GIST_RE = re.compile(FIELD_RE + r'\*\*主旨(?:\*\*|：\*\*)')
GIST_LABEL_RE = re.compile(FIELD_RE + r'\*\*主旨(?:\*\*\s*[：:]?|[：:]\*\*)\s*')
TITLE_RE = re.compile(FIELD_RE + r'〔标题〕')
TITLE_LABEL_RE = re.compile(FIELD_RE + r'〔标题〕\s*')
TASK_RE = field_re('任务')
ORDER_RE = field_re('顺序')
REL_RE = field_re('关系')
REL_LABEL_RE = re.compile(FIELD_RE + field_label('关系') + r'\s*')
CLOSE_RE = field_re('收尾')
CLOSE_LABEL_RE = re.compile(FIELD_RE + field_label('收尾') + r'\s*')
CLOSE_ID_RE = re.compile('(' + ID_CORE + ')' + ID_END)
CLOSE_DUTY = '- 收尾（本单元写；照 FICCVoice.md C17：收拢已立的判断并往前一步，不换说法重申主旨）：'   # R12
VIEW_RE = re.compile(FIELD_RE + r'(?:〔标题〕|\*\*主旨(?:\*\*|：\*\*)|'
                     + '|'.join(field_label(x) for x in ('任务', '顺序', '关系', '收尾')) + ')')
ANY_FIELD_RE = re.compile(FIELD_RE + r'(?:(?:\*\*)?〔标题〕|\*\*主旨(?:\*\*|：\*\*)|把握[：:]|'
                          + '|'.join(field_label(x) for x in FIELD_LABELS) + ')')
BULLET_RE = re.compile(FIELD_RE)
CLAUSE_RE = re.compile(r'(?:^|[，；。,;：:])[ \t]*(和)\s*(?=N\d)', re.M)  # clause start: '和<ids>，通过…，是…'
VIA_RE = re.compile(r'[，,]\s*通过')
ID_TOKEN_RE = re.compile(r'(?<![A-Za-z0-9_.])' + ID_CORE + ID_END)
SENT_END_RE = re.compile(r'[。！？][”’」』]*')
HEAD_MARK_RE = re.compile(r'\s*〔[^〔〕]*〕\s*$')
GIST_CAP = 200
CHAIN_USAGE = ('上级链（根在前；只读，不写进正文，“收尾（本单元写…）”一行除外：那一行是本单元要写的收尾）：用它判断本节点在全文里走的是哪一步、材料的哪一面承重、把握度写到哪一档。'
               '正文要让读者看出本节点这一步对上级判断有什么用，但不重申上级主旨，也不写“这一节很重要”这类话。')
SIBLING_HEAD = '相邻兄弟（同一父节点下紧挨着的前后节点；只读，用来写清承接，它们的内容不写进本节点）：'
SEP_RE = re.compile(r'^\s*\|?\s*:?-{2,}')
ASIDE_RE = re.compile(r'（[^（）]*）|\([^()]*\)|【[^【】]*】|\[[^\[\]]*\]')
TERM_SPLIT_RE = re.compile(r'[、，,；;/／]')
TERM_STRIP = '“”"‘’\'「」『』《》〈〉`'


class SliceError(Exception):
    """A loud failure: message on stderr, exit 2."""


# ------------------------------------------------------------------ parsing
def read(path):
    try:
        with open(path, encoding='utf-8') as fh:
            return fh.read().replace('\r\n', '\n')
    except OSError as e:
        raise SliceError('cannot read %s: %s' % (path, e))


def node_blocks_at(text):
    """[(id, heading text, [lines], heading line number from 1)] in document order (1.2.0, for fields)."""
    blocks, cur = [], None
    for no, line in enumerate(text.split('\n'), 1):
        m = NODE_RE.match(line)
        if m:
            cur = (m.group(2), m.group(3).strip(), [line], no)
            blocks.append(cur)
        elif cur is not None:
            if TREE_END_RE.match(line):
                cur = None
                continue
            cur[2].append(line)
    for _, _, lines, _ in blocks:
        while lines and not lines[-1].strip():
            lines.pop()
    return blocks


def node_blocks(text):
    """[(id, heading text, [lines])] in document order, as kitlib.node_blocks (trailing blanks cut)."""
    return [(nd, head, lines) for nd, head, lines, _ in node_blocks_at(text)]


def index(blocks):
    out = {}
    for nd, head, lines in blocks:
        out.setdefault(nd, (head, lines))
    return out


def duplicates(blocks):
    seen, dup = set(), []
    for nd, _, _ in blocks:
        if nd in seen and nd not in dup:
            dup.append(nd)
        seen.add(nd)
    return dup


def depth(nd):
    return 0 if nd == 'N0' else nd.count('.') + 1


def ancestors(nd):
    """N3.1.2 -> [N0, N3, N3.1]; N3 -> [N0]; N0 -> []."""
    if nd == 'N0':
        return []
    parts = nd[1:].split('.')
    return ['N0'] + ['N' + '.'.join(parts[:k]) for k in range(1, len(parts))]


def require(idx, ids):
    unknown = [nd for nd in ids if nd not in idx]
    if unknown:
        raise SliceError('unknown node id: %s' % ', '.join(unknown))


def cells(row):
    row = row.strip()
    if row.startswith('|'):
        row = row[1:]
    if row.endswith('|'):
        row = row[:-1]
    return [c.strip() for c in row.split('|')]


def name_table(text):
    """(header, separator, rows, (名字, 本篇写法, 不许用) column indexes) of the first Markdown
    table whose header has a 名字 column and a 不许用 column, as voice_check.parse_names."""
    lines = text.split('\n')
    for i, ln in enumerate(lines):
        if not ln.strip().startswith('|') or i + 1 >= len(lines):
            continue
        head = cells(ln)
        ni = next((k for k, c in enumerate(head) if '名字' in c), None)
        fi = next((k for k, c in enumerate(head) if '不许用' in c), None)
        if ni is None or fi is None or not SEP_RE.match(lines[i + 1]):
            continue
        wi = next((k for k, c in enumerate(head) if '本篇写法' in c), None)
        rows = []
        for j in range(i + 2, len(lines)):
            if not lines[j].strip().startswith('|'):
                break
            rows.append(lines[j])
        return ln, lines[i + 1], rows, tuple(k for k in (ni, wi, fi) if k is not None)
    raise SliceError('no name table (a Markdown table whose header has a 名字 column and a '
                     '不许用 column)')


def terms(cell):
    """Terms of one cell: bracketed asides dropped, split on 、，,；;/／, quotes/backticks/brackets
    stripped, terms of at least 2 characters."""
    prev = None
    while prev != cell:
        prev, cell = cell, ASIDE_RE.sub('', cell)
    out = []
    for t in TERM_SPLIT_RE.split(cell):
        t = t.strip().strip(TERM_STRIP).strip()
        t = ''.join(ch for ch in t if ch not in TERM_STRIP)
        if len(t) >= 2:
            out.append(t)
    return out


# ------------------------------------------------------------------ subcommands
def cmd_nodes(a, out):
    text = read(a.outline)
    if a.sources is not None and not a.check_0to1:
        raise SliceError('--sources goes with --check-0to1')
    if a.patterns is not None and not a.check_0to1:
        raise SliceError('--patterns goes with --check-0to1')
    sources = parse_sources(a.sources) if a.check_0to1 else None
    blocks = node_blocks(text)
    for nd, head, _ in blocks:
        out.write('%s\t%d\t%s\n' % (nd, depth(nd), head))
    code = nodes_check(a, blocks, out) if (a.check or a.closes) else 0
    if a.check_0to1:
        code = max(code, emit_findings(gate_findings(text, sources, a.patterns), out))
    return code


def nodes_check(a, blocks, out):
    """nodes --check / --closes on the blocks (1.1.0 behaviour, output unchanged)."""
    missing = [nd for nd, _, lines in blocks if not any(GIST_RE.match(l) for l in lines)]
    dup = duplicates(blocks)
    n = len(blocks)
    out.write('check: %d node blocks, %d with a **主旨** line, %d duplicate ids\n'
              % (n, n - len(missing), len(dup)))
    if missing:
        print('nodes --check: no **主旨** line in: ' + ', '.join(missing), file=sys.stderr)
    if dup:
        print('nodes --check: duplicate node ids: ' + ', '.join(dup), file=sys.stderr)
    found = []
    if a.closes:
        k, found = close_findings(blocks)
        out.write('closes: %d nodes with three or more children, %d findings\n' % (k, len(found)))
        out.write(''.join(f + '\n' for f in found))
        if found:
            print('nodes --check --closes: %d close findings' % len(found), file=sys.stderr)
    return 2 if missing or dup or found else 0


def indent(l):
    return len(l) - len(l.lstrip())


def join_cont(parts):
    """Join a field line's text and its continuation texts: no space between two CJK sides, else one space."""
    out = parts[0]
    for x in parts[1:]:
        out += ('' if out and ord(out[-1]) > 0x2E7F and ord(x[0]) > 0x2E7F else ' ') + x
    return out


def close_entries(lines):
    """The block's 收尾 entries, each the text after the label joined with its continuation lines (deeper indent,
    not a field line).  Only lines at the block's top indent count; a nested sub-bullet is not the node's (R11)."""
    body = lines[1:]
    inds = [indent(l) for l in body if l.strip()]
    top = min(inds) if inds else 0
    out, k = [], 0
    while k < len(body):
        l = body[k]
        k += 1
        if not CLOSE_RE.match(l) or indent(l) != top:
            continue
        parts = [CLOSE_LABEL_RE.sub('', l, count=1).strip()]
        while k < len(body) and body[k].strip() and not ANY_FIELD_RE.match(body[k]) and indent(body[k]) > indent(l):
            parts.append(BULLET_RE.sub('', body[k], count=1).strip())
            k += 1
        out.append(join_cont([x for x in parts if x] or ['']))
    return out


def close_target(text):
    """'不设' (a waiver), the node id the 收尾 text starts with (a whole token, R6), or None (unreadable)."""
    t = text.lstrip('*').strip()
    if t.startswith('不设'):
        return '不设'
    m = CLOSE_ID_RE.match(t)
    return m.group(1) if m else None


def waiver_ground(text):
    """The text of the parenthesis right after 不设 (full-width or ASCII, nesting allowed), stripped; '' if none (R7)."""
    t = text.lstrip('*').strip()[2:].lstrip()
    if not t or t[0] not in '（(':
        return ''
    depth, got = 0, []
    for ch in t:
        if ch in '（(':
            depth += 1
            if depth == 1:
                continue
        elif ch in '）)':
            depth -= 1
            if depth == 0:
                return ''.join(got).strip()
        got.append(ch)
    return ''


def subtree_last(blocks):
    """{id: the last node, in document order, of its subtree (itself when childless)} over the node blocks."""
    last = {}
    for nd, _, _ in blocks:
        for x in [nd] + ancestors(nd):
            last[x] = nd
    return last


def close_findings(blocks):
    """(number of nodes with three or more children, [finding lines]) in document order."""
    idx, kids = index(blocks), children(blocks)
    k, out = 0, []
    for nd, (_, lines) in idx.items():
        n = len(kids.get(nd, []))
        k += n >= 3
        ents = close_entries(lines)
        tg = close_target(ents[0]) if len(ents) == 1 else None
        if not ents:
            if n >= 3:                                                  # R10: only this one needs 3+ children
                out.append('CLOSE-UNASSIGNED %s (%d children)' % (nd, n))
        elif len(ents) > 1:
            out.append('CLOSE-DUPLICATE %s' % nd)                       # R9
        elif tg is None:
            out.append('CLOSE-UNREADABLE %s' % nd)
        elif tg == '不设':
            if nd == 'N0':
                out.append('CLOSE-WAIVED-ROOT %s' % nd)                 # R7
            elif not waiver_ground(ents[0]):
                out.append('CLOSE-WAIVER-NO-REASON %s' % nd)            # R7
        elif tg not in idx or nd not in ancestors(tg):
            out.append('CLOSE-BAD-TARGET %s -> %s' % (nd, tg))
    return k, out


def cmd_node(a, out):
    blocks = node_blocks(read(a.outline))
    require(index(blocks), a.ids)
    want = set(a.ids)
    done = set()
    parts = []
    for nd, _, lines in blocks:
        if nd in want and nd not in done:
            parts.append('\n'.join(lines))
            done.add(nd)
    out.write('\n\n'.join(parts) + '\n')
    return 0


def children(blocks):
    """{parent id: [child ids in document order]} over the node blocks present."""
    kids = {}
    for nd, _, _ in blocks:
        if nd == 'N0':
            continue
        sib = kids.setdefault(ancestors(nd)[-1], [])
        if nd not in sib:
            sib.append(nd)
    return kids


def on_edge(anc, nd, kids):
    """True when every node on the path from anc's child down to nd is the first child of its parent, or
    every one is the last (document order; an only child is both)."""
    path = ancestors(nd) + [nd]
    sub = path[path.index(anc) + 1:]
    sibs = [kids.get(ancestors(x)[-1]) or [None] for x in sub]
    return all(s[0] == x for s, x in zip(sibs, sub)) or all(s[-1] == x for s, x in zip(sibs, sub))


def strip_asides(text):
    prev = None
    while prev != text:
        prev, text = text, ASIDE_RE.sub('', text)
    return text


def gist_opening(nd, body):
    """'- 主旨（开头）：…' for an ancestor without 〔标题〕: asides cut, then up to the second sentence end or
    GIST_CAP characters, whichever comes first, and a pointer when that is shorter than the cut 主旨."""
    g = next((l for l in body if GIST_RE.match(l)), None)
    if g is None:
        return None
    text = strip_asides(GIST_LABEL_RE.sub('', g, count=1)).strip()
    ends = [m.end() for m in SENT_END_RE.finditer(text)]
    cut = min(ends[1] if len(ends) >= 2 else len(text), GIST_CAP)
    head = text[:cut]
    if len(head) < len(text):
        head += '……（全文：node %s）' % nd
    return '- 主旨（开头）：' + head


def rel_text(rel):
    """The text of 关系 lines: label and list bullets cut, lines joined by newlines."""
    return '\n'.join(REL_LABEL_RE.sub('', l, count=1) if REL_RE.match(l) else BULLET_RE.sub('', l, count=1)
                     for l in rel)


def relation_entries(body):
    """[(entry lines, text)] of the node's 关系 entries: a 关系 line with its continuation lines (deeper indent, or
    a bare '和N…' line), verbatim, and its text (rel_text, stripped).  A placeholder entry (no text after the
    label, continuation included, or text starting with 待回填) is left out (T0 ruling R2, 2026-11-11)."""
    out, k = [], 0
    while k < len(body):
        if not REL_RE.match(body[k]):
            k += 1
            continue
        ind = len(body[k]) - len(body[k].lstrip())
        entry = [body[k]]
        k += 1
        while k < len(body) and body[k].strip() and not ANY_FIELD_RE.match(body[k]) and (
                len(body[k]) - len(body[k].lstrip()) > ind or BULLET_RE.sub('', body[k], count=1).startswith('和')):
            entry.append(body[k])
            k += 1
        text = rel_text(entry).strip().strip('*').strip()
        if text and not text.startswith('待回填'):
            out.append((entry, text))
    return out


def relation_lines(body):
    """The node's 关系 lines with their continuation lines, verbatim; placeholder entries left out (R2)."""
    return [l for entry, _ in relation_entries(body) for l in entry]


def parent_clauses(rel, parent):
    """Clauses '和<ids>，通过…，是…' of the 关系 lines whose endpoint (between 和 and the first '，通过'; without
    a '，通过', up to the first comma) holds parent as an exact id token (N3 never matches N3.1 or N31)."""
    text = rel_text(rel)
    starts = [m.start(1) for m in CLAUSE_RE.finditer(text)]
    out = []
    for i, s in enumerate(starts):
        cl = text[s:starts[i + 1] if i + 1 < len(starts) else len(text)].rstrip('，；。,;：: \t\n')
        m = VIA_RE.search(cl)
        end = cl[1:m.start()] if m else re.split(r'[，,；;。]', cl[1:], maxsplit=1)[0]
        if parent in ID_TOKEN_RE.findall(end):
            out.append(' '.join(cl.split()))
    return out


def unquote(s):
    """Drop one pair of enclosing 《》 (K-OS-1 comparison, T0 ruling R3, 2026-11-11)."""
    return s[1:-1].strip() if len(s) >= 2 and s[0] == '《' and s[-1] == '》' else s


def heading_core(head):
    """Heading text without the leading colon and trailing 〔…〕 marks, for the K-OS-1 comparison."""
    head = head.lstrip('：: ').strip()
    prev = None
    while prev != head:
        prev, head = head, HEAD_MARK_RE.sub('', head).strip()
    return head


def title_text(l):
    """Text of a 〔标题〕 line after the label."""
    return TITLE_LABEL_RE.sub('', l, count=1).strip().strip('*').strip()


def repeats_heading(t, head):
    """K-OS-1: the 〔标题〕 text t repeats the heading text (enclosing 《》 ignored, R3)."""
    return unquote(t) == unquote(heading_core(head))


def default_lines(entry, gist=None):
    """Default chain lines of one ancestor: heading, own 〔标题〕 lines (not repeating the heading) and 任务
    lines, in document order (1.1.0 second part: the path-to-root content sits behind --path)."""
    head, lines = entry
    body = [l for l in lines[1:] if TASK_RE.match(l)
            or (TITLE_RE.match(l) and not repeats_heading(title_text(l), head))]
    k = next((i for i, l in enumerate(body) if TASK_RE.match(l)), len(body))
    return [lines[0]] + body[:k] + ([gist] if gist else []) + body[k:]


def gist_text(entry):
    """The whole 主旨 of a node block, continuation lines joined and the label cut, or None (1.6.0)."""
    for _, t in top_entries(entry[1]):
        m = re.match(r'(?:%s)\s*' % GIST_PAT, t)
        if m:
            return t[m.end():].strip()
    return None


def node_label(title, head):
    """'〔标题〕<text>' for a node with a published heading (a 〔标题〕 line that does not read 无, or the mark in its
    heading), else the heading's own text (1.6.0)."""
    title = (title or '').strip().strip('*').strip()
    core = heading_core(head)
    if title and not title.startswith('无'):
        return '〔标题〕' + title
    return '〔标题〕' + core if '〔标题〕' in head and not title else core


def short_judgment(entry):
    """The 判断 slot alone (for a sibling); a 主旨 without slots is cut as gist_opening cuts it."""
    t = gist_text(entry)
    if t is None:
        return ''
    if '｜' in t:
        return split_cells(t)[0]
    t = strip_asides(t).strip()
    ends = [m.end() for m in SENT_END_RE.finditer(t)]
    return t[:min(ends[1] if len(ends) >= 2 else len(t), GIST_CAP)]


def governing_gist(entry):
    """The 主旨 line of the position card, for the direct parent and for N0 (1.6.1): whole but for its 因 slot, never cut
    to a length, so that the claim keeps its 限 and 性质与把握; None without a 主旨."""
    gist = gist_text(entry)
    if gist is None:
        return None
    slots = split_cells(gist)
    if len(slots) < 2:
        return '- 主旨：' + gist
    return '- 主旨（判断、限、把握）：' + '｜'.join(s for s in slots if cell_value(s, '因') is None)


def downstream_bounds(lines):
    """The 下游禁改边界 a node's 接前 sets for what is written below it (1.6.1), or None (absent, 无 or a placeholder)."""
    rx = dict(LIVING_RES)['接前']
    t = next((t for _, t in top_entries(lines) if rx.match(t)), '')
    m = re.search(r'下游禁改边界(?:\*\*)?\s*[：:]\s*(.+)$', t, re.S)
    return None if not m or placeholder(m.group(1)) or NIL_RE.match(m.group(1).strip()) else m.group(1).strip()


def parent_card(nd, entry, ids):
    """The direct parent's lines of the position card (1.6.0): heading, 〔标题〕, 主旨 (governing_gist), 任务, the
    下游禁改边界 of its 接前, the 分担 row whole, and the item(s) the ids carry."""
    lines = entry[1]
    out = default_lines(entry, governing_gist(entry))
    bounds = downstream_bounds(lines)
    if bounds:
        out.append('- 下游禁改边界（父节点接前）：' + bounds)
    share = next((t for _, t in top_entries(lines) if SHARE_LABEL_RE.match(t)), None)
    if share is not None:
        out.append('- ' + share)
        mine = ['%s“%s”%s' % (it['child'], it['element'] or '', '·' + it['role'] if it['role'] else '')
                for it in parse_share(SHARE_LABEL_RE.sub('', share, count=1))['items'] if it['child'] in ids]
        if mine:
            out.append('- 其中本单元担：' + '；'.join(mine))
    return out


def sibling_lines(ids, idx, kids, shown):
    """One line per neighbour (the sibling right before and after each id under one parent): 〔标题〕 and 判断 (1.6.0).
    A neighbour that is itself an id or already printed as an ancestor is left out."""
    out, done = [], set(ids) | set(shown)
    for nd in ids:
        sibs = kids.get(ancestors(nd)[-1], []) if nd != 'N0' else []
        if nd not in sibs:
            continue
        i = sibs.index(nd)
        for lab, x in (('前', sibs[i - 1] if i else None), ('后', sibs[i + 1] if i + 1 < len(sibs) else None)):
            if x and x not in done and x in idx:
                done.add(x)
                j = short_judgment(idx[x])
                title = next((title_text(l) for l in idx[x][1][1:] if TITLE_RE.match(l)), None)
                out.append('- %s的%s一节点%s：%s%s' % (nd, lab, x, node_label(title, idx[x][0]), '｜判断：' + j if j else ''))
    return [SIBLING_HEAD] + out if out else []


def duty_line(anc, entry, ids, idx, last):
    """CLOSE_DUTY + text when anc's one 收尾 line names a node with a block under anc and the last node of that
    node's subtree (document order) is one of ids (R8); None otherwise (no 收尾 line, two (R9), 不设, unreadable,
    a target outside anc or without a block)."""
    ents = close_entries(entry[1])
    tg = close_target(ents[0]) if len(ents) == 1 else None
    if tg in (None, '不设') or tg not in idx or anc not in ancestors(tg):
        return None
    return CLOSE_DUTY + ents[0] if last[tg] in ids else None


def ancestor_lines(anc, entry, nds, kids):
    """Chain lines of one ancestor for the ids nds below it (one id, or the unit's ids under anc)."""
    head, lines = entry
    body = lines[1:]
    out = [lines[0]]
    titled = '〔标题〕' in lines[0]
    for l in body:
        if TITLE_RE.match(l):
            t = title_text(l)
            titled = titled or not t.startswith('无')                   # R1: '〔标题〕无…' is untitled
            if not repeats_heading(t, head):
                out.append(l)                                           # K-OS-1: no line repeating the heading
    if not titled or anc == 'N0':                                       # R4: the root always gets it
        g = gist_opening(anc, body)
        if g:
            out.append(g)
    out += [l for l in body if TASK_RE.match(l)]
    if anc != 'N0':
        rel = relation_lines(body)
        if rel:
            cl = parent_clauses(rel, ancestors(anc)[-1])
            out += ['- 关系（对上一级）：' + c for c in cl] if cl else rel
        if any(on_edge(anc, nd, kids) for nd in nds):
            out += [l for l in body if ORDER_RE.match(l)]
    return out


def cmd_chain(a, out):
    blocks = node_blocks(read(a.outline))
    idx = index(blocks)
    ids = list(dict.fromkeys(a.ids))
    require(idx, ids)
    kids, last = children(blocks), subtree_last(blocks)
    order, first_of = [], {}                       # ancestors of any id, each once; the first id naming it
    for nd in ids:
        for anc in ancestors(nd):
            if anc not in ids and anc not in first_of:
                first_of[anc] = nd
                order.append(anc)
    if len(ids) > 1:                               # R5: root first, then document order
        pos = dict((nd, k) for k, (nd, _, _) in reversed(list(enumerate(blocks))))
        order.sort(key=lambda x: (x != 'N0', pos.get(x, len(blocks))))
    path = a.path is not None                      # --path [N]; const 0 = every ancestor
    near = None if not a.path else set(x for nd in ids for x in ancestors(nd)[-a.path:])
    parts = []
    for anc in order:
        if anc not in idx:
            if near is None or anc in near:
                print('WARNING: ancestor %s of %s has no node block' % (anc, first_of[anc]), file=sys.stderr)
            continue
        duty = duty_line(anc, idx[anc], ids, idx, last)
        if near is not None and anc not in near:   # outside --path N: heading and duty line only
            if duty:
                parts.append(idx[anc][1][0] + '\n' + duty)
            continue
        if path:
            nds = [nd for nd in ids if anc in ancestors(nd)]
            lines = ancestor_lines(anc, idx[anc], nds, kids)
        elif any(ancestors(nd)[-1] == anc for nd in ids if nd != 'N0'):     # 1.6.0: the position card
            lines = parent_card(anc, idx[anc], ids)
        elif anc == 'N0':
            g = governing_gist(idx[anc])
            lines = [idx[anc][1][0]] + ([g] if g else [])
        elif duty:                                                          # farther up: only a 收尾 this unit writes
            lines = [idx[anc][1][0]]
        else:
            continue
        parts.append('\n'.join(lines + ([duty] if duty else [])))
    if not path:
        near_by = sibling_lines(ids, idx, kids, order)
        if near_by:
            parts.append('\n'.join(near_by))
    out.write('<!-- ancestor chain of %s, outline_slice.py %s -->\n' % (' '.join(ids), VERSION))
    if parts:
        out.write(CHAIN_USAGE + '\n\n' + '\n\n'.join(parts) + '\n')
    return 0


def path_n(s):
    """N after --path: an integer >= 1 (ASCII digits)."""
    if not re.fullmatch(r'[0-9]+', s) or int(s) < 1:
        raise argparse.ArgumentTypeError('N must be an integer >= 1, got %r' % s)
    return int(s)


def cmd_names(a, out):
    text = read(a.outline)
    head, sep, rows, cols = name_table(text)
    if a.ids:
        idx = index(node_blocks(text))
        require(idx, a.ids)
        body = '\n'.join('\n'.join(idx[nd][1]) for nd in a.ids)
    else:
        body = '\n'.join(read(p) for p in a.text)
    kept = []
    for r in rows:
        c = cells(r)
        if any(t in body for k in cols if k < len(c) for t in terms(c[k])):
            kept.append(r)
    out.write('\n'.join([head, sep] + kept) + '\n')
    print('kept %d of %d rows' % (len(kept), len(rows)), file=sys.stderr)
    return 0


def cmd_view(a, out):
    blocks = node_blocks(read(a.outline))
    parts = ['\n'.join([lines[0]] + [l for l in lines[1:] if VIEW_RE.match(l)]) for _, _, lines in blocks]
    out.write('<!-- brief view, outline_slice.py %s; the outline file stays the one home -->\n' % VERSION)
    if parts:
        out.write('\n\n'.join(parts) + '\n')
    return 0


# ------------------------------------------------------------------ living outline (fields, 1.2.0)
# The single living outline <文稿>-提纲.md (FICCOutline.md §4.2): a tree head (H1 revisions, question card, edge table,
# renumber list) and per-node slot lines.  Labels in both spellings; only a node's top-level lines count (R11);
# cells split on '｜'; placeholder text in <…> is kept raw (a gate decides, W1-O2).
PARA_PAT = r'段([0-9]+(?:\.[0-9]+)*|)'                                # 1.6.0: 段0, 段k, 段k.j (deeper is read, then refused)
PARA_LINE_RE = re.compile(r'^\s*(?:[-*+]\s+)?(?:\*\*)?段\s*[0-9０-９]+(?:\s*[.．。\-–—－]\s*[0-9０-９]*)*(?:\*\*)?'
                          r'\s*(?:（[^（）]*）|\([^()]*\)|〔[^〔〕]*〕)*(?:\*\*)?\s*[：:]'  # a 段 row, read or not (Z-PARA)
                          r'|^\s*[-*+]\s*(?:\*\*)?段\s*(?:[0-9０-９]|[：:]?\s*(?:\*\*)?\s*不拆)')  # 1.6.2: a bullet, whatever follows
LIVING_LABELS = ('任务', '顺序', '接前', '分担', '边', '展开', '收尾', '事实', '算式', '消歧', '关系', '标注',
                 '排法')                                               # 1.4.0: 排法：P<n>（理由） (the lead's pattern)
GIST_PAT = r'\*\*主旨(?:\*\*\s*[：:]?|[：:]\*\*)|主旨[：:]'
TITLE_PAT = r'(?:\*\*)?〔标题〕(?:\*\*)?'
LIVING_RES = ([('title', re.compile(r'^(?:%s)\s*' % TITLE_PAT)), ('gist', re.compile(r'^(?:%s)\s*' % GIST_PAT)),
               ('para', re.compile(r'^%s\s*' % label_pat(PARA_PAT)))]
              + [(lab, re.compile(r'^%s\s*' % field_label(lab))) for lab in LIVING_LABELS])
LIVING_FIELD_RE = re.compile(FIELD_RE + r'(?:%s|%s|把握[：:]|%s|%s)' % (
    TITLE_PAT, GIST_PAT, label_pat(PARA_PAT), '|'.join(field_label(x) for x in LIVING_LABELS)))
SHARE_LABEL_RE = re.compile(r'^%s\s*' % field_label('分担'))
BULLET_ONLY_RE = re.compile(r'^\s*[-*+]\s+')
H1_RE = re.compile(r'^#\s')
Q_RE = re.compile(r'^(?:\*\*)?(Q[0-9]+)(?:\*\*)?\s*｜')
CARD_LABELS = (('research_q', '研究问题'), ('reader', '目标读者'), ('scope_out', r'范围排除(?:（[^（）]*）|\([^()]*\))?'),
               ('why', '为何重要'))                                    # 1.3.0: 为何重要：<…>@<出处> (O08)
Q_CELLS = (('threshold', r'(?:必带判据\s*[：:]\s*)?门槛', False), ('denominator', '分母', False),
           ('window', '窗口', False), ('misread', '删去后[^：:｜]*', True), ('unresolved', '若?材料未决', True),
           ('answered_at', '答于', True))                              # 1.3.0: ｜答于：<节点号> (O10)
EDGE_COLS = (('id', r'ID'), ('ends', '端点'), ('relation', '关系'), ('evidence', '凭据|连接句'), ('status', '状态'),
             ('bounds', '禁写|边界'), ('rev', '版本|判于'))
EDGE_STATUS = ('已定', '待据', '不成立')
EDGE_ID_RE = re.compile(r'(?<![A-Za-z0-9_])X[0-9]+(?![A-Za-z0-9_])')
ARROW = r'(?:→|->|⟶)'
RENUM_RE = re.compile(r'^\s*[-*+]\s+(?:\*\*)?(' + ID_CORE + ')' + ID_END + r'\s*' + ARROW + r'\s*(' + ID_CORE + ')'
                      + ID_END + r'(.*)$')
SHARE_ITEM_RE = re.compile(r'^(.*?)\s*' + ARROW + r'\s*(' + ID_CORE + r'|段\s*[0-9]+(?:\.[0-9]+)*)' + ID_END
                           + r'\s*(?:[·・•‧]\s*(.*))?$', re.S)       # 1.6.0: a leaf's →段k
SHARE_CELLS = (('cover_test', '遮住[^：:｜]*'), ('uncovered', '无人担'), ('duplicate', '重复担'),
               ('insufficient', '子项合计仍证不出'))
REV_MARK_RE = re.compile(r'〔判于\s*([^〔〕]*?)\s*〕')
QUOTES = '“”"‘’「」『』'
QUOTE_RE = re.compile(r'[“"「『]([^”"」』]*)[”"」』]')
FACT_MODE_RE = re.compile(r'^(?:\*\*)?(写全|回指|留表|入注)(?:\*\*)?\s*[：:]?\s*')
NOTE_DEST_RE = re.compile(r'[图表][^（）()｜]{0,8}?注|附录')     # 1.9.0: an 入注 entry's destination
FACT_ID_RE = re.compile(r'[A-Za-z]+[0-9][A-Za-z0-9_\-]*')
FACT_ID_TAIL_RE = re.compile(r'[A-Za-z]+[0-9][A-Za-z0-9_\-]*$')
ANCHOR_LINES_RE = re.compile(r'L([0-9]+)(?:\s*[–—\-~～至]+\s*L?([0-9]+))?\s*$')
OP_SPLIT_RE = re.compile(r'(＋|\+|－|−|×|\*|÷|/|\s-\s)')
NUM_RE = re.compile(r'[-−+]?[0-9][0-9,，]*(?:\.[0-9]+)?')
DERIV_CELLS = (('direction', '方向'), ('assume', '假设'), ('check', '复算闭合值|复算值|复算'), ('den', '分母'),
               ('sign', '签认'), ('basis', '口径|对齐说明|对齐'))
OPEN_BR, CLOSE_BR = '（(〔<【', '）)〕>】'


def split_cells(text):
    return [c.strip() for c in text.split('｜')]


def cell_value(cell, pat, colon=True):
    """The text after a cell label (regex pat, optional bold, colon required unless colon=False), or None."""
    m = re.match(r'(?:\*\*)?(?:%s)(?:\*\*)?\s*%s(?:\*\*)?\s*' % (pat, '[：:]' if colon else '[：:]?'), cell)
    return cell[m.end():].strip() if m else None


def split_top(text, seps='、，,；;'):
    """Split text at seps outside （）()〔〕<>【】 brackets."""
    out, cur, depth = [], '', 0
    for ch in text:
        if ch in OPEN_BR:
            depth += 1
        elif ch in CLOSE_BR and depth:
            depth -= 1
        elif ch in seps and not depth:
            out.append(cur)
            cur = ''
            continue
        cur += ch
    return [x.strip() for x in out + [cur] if x.strip()]


def placeholder(text):
    return (text or '').strip().startswith(('<', '＜'))


def id_key(nd):
    return tuple(int(x) for x in nd[1:].split('.'))


def top_entries(lines, first_line=1):
    """[(file line, text)] of a node block's top-level lines (the block's least indent, R11), heading skipped:
    bullet cut, continuation lines (deeper indent, not a field line) joined (join_cont)."""
    body = lines[1:]
    inds = [indent(l) for l in body if l.strip()]
    top = min(inds) if inds else 0
    out, k = [], 0
    while k < len(body):
        l = body[k]
        k += 1
        if not l.strip() or indent(l) != top:
            continue
        at = first_line + k
        parts = [BULLET_RE.sub('', l, count=1).strip()]
        while k < len(body) and body[k].strip() and not LIVING_FIELD_RE.match(body[k]) and indent(body[k]) > indent(l):
            parts.append(BULLET_RE.sub('', body[k], count=1).strip())
            k += 1
        out.append((at, join_cont([x for x in parts if x] or [''])))
    return out


def parse_gist(text):
    """'<判断>｜因：…｜限：…｜性质与把握：…' -> judgment, cause, limit, modality, raw (all None without a 主旨 line)."""
    out = dict(judgment=None, cause=None, limit=None, modality=None, raw=text)
    if text is None:
        return out
    rest = []
    for c in split_cells(text):
        for key, pat in (('cause', '因'), ('limit', '限'), ('modality', '性质与把握|把握')):
            v = cell_value(c, pat)
            if v is not None:
                out[key] = v if out[key] is None else out[key]
                break
        else:
            rest.append(c)
    out['judgment'] = rest[0] if rest else None
    return out


def parse_share(text):
    """'“<环>”→N1·主干｜…｜遮住…：…｜无人担：…｜重复担：…｜子项合计仍证不出：…〔判于r<k>〕' or None."""
    if text is None:
        return None
    out = dict(items=[], cover_test=None, uncovered=None, duplicate=None, insufficient=None, rev=None, raw=text)
    m = REV_MARK_RE.search(text)
    if m:
        out['rev'] = m.group(1) or None
    for c in split_cells(REV_MARK_RE.sub('', text)):
        for key, pat in SHARE_CELLS:
            v = cell_value(c, pat)
            if v is not None:
                out[key] = v
                break
        else:
            m = SHARE_ITEM_RE.match(c)
            if m:
                el = m.group(1).strip().strip(QUOTES).strip()
                out['items'].append(dict(element=el or None, child=re.sub(r'\s+', '', m.group(2)), role=(m.group(3) or '').strip() or None))
    return out


def parse_anchor(tok):
    """{'anchor', 'id', 'doc', 'lines'} of 'E012@档名:L85', '@档名:L120–L130', '档名@L120' or 'E012' (id only: doc
    and lines None); lines [a, b] (one line: [a, a]); a placeholder <…> is kept raw with the parts None."""
    tok = tok.strip()
    out = dict(anchor=tok, id=None, doc=None, lines=None)
    if not tok or placeholder(tok):
        return out
    pre, at, post = tok.partition('@')
    if not at:
        if FACT_ID_RE.fullmatch(tok):
            out['id'] = tok
        return out
    m = ANCHOR_LINES_RE.search(post)
    if m:
        a = int(m.group(1))
        out['lines'] = [a, int(m.group(2)) if m.group(2) else a]
        post = post[:m.start()]
    doc = post.rstrip(':：').strip() or None
    if pre and FACT_ID_RE.fullmatch(pre):
        out['id'] = pre
    elif pre:
        doc = doc or pre
    out['doc'] = doc
    return out


def parse_facts(text):
    """'写全 <锚点>｜回指 <锚点（写全处N号）>｜留表 <锚点（入表m…）>｜入注 <锚点（图N注…）>' -> [{mode, anchor, id, doc,
    lines, note, raw}].
    A cell without a mode word keeps the previous cell's mode (None at the start); '无…' -> []."""
    out, mode = [], None
    if text is None or text.strip().startswith('无'):
        return out
    for cell in split_cells(text):
        m = FACT_MODE_RE.match(cell)
        if m:
            mode, cell = m.group(1), cell[m.end():]
        for piece in split_top(cell):
            if placeholder(piece):
                anc, note = piece, ''
            else:
                mm = re.match(r'([^\s（(]*)\s*(.*)$', piece, re.S)
                anc, note = mm.group(1), mm.group(2).strip()
                if note[:1] in '（(' and note[-1:] in '）)':
                    note = note[1:-1].strip()
            d = parse_anchor(anc)
            out.append(dict(mode=mode, anchor=d['anchor'], id=d['id'], doc=d['doc'], lines=d['lines'],
                            note=note or None, raw=piece))
    return out


def parse_operand(t):
    """{'name', 'value', 'anchor'} of one operand: '应收账款12.0亿元@甲档:L40' -> 应收账款, 12.0亿元, @甲档:L40
    (the last number and what follows it is the value; an id glued before '@' belongs to the anchor)."""
    t = t.strip().strip('（）() ')
    anchor = None
    i = t.find('@')
    if i >= 0:
        m = FACT_ID_TAIL_RE.search(t[:i])
        s = m.start() if m else i
        anchor = t[s:].strip().strip('（）()') or None
        t = t[:s].rstrip(' （(')
    nums = list(NUM_RE.finditer(t))
    if nums:
        n = nums[-1]
        name, value = t[:n.start()].strip().rstrip('：:').strip(), t[n.start():].strip()
    else:
        name, value = t.strip(), None
    return dict(name=name or None, value=value or None, anchor=anchor)


def operands(body):
    """[(operator before it or None, operand dict)] of an expression; a '/' whose right side is a short unit
    (no digit, no '@', at most 2 characters: 元/吨) stays inside the operand."""
    parts = OP_SPLIT_RE.split(body)
    terms, ops = [parts[0]], [None]
    for k in range(1, len(parts), 2):
        op, nxt = parts[k].strip() or '-', parts[k + 1]
        bare = nxt.strip().strip('（）() ')
        if op == '/' and terms and not re.search(r'[0-9@]', bare) and 0 < len(bare) <= 2:
            terms[-1] += '/' + nxt
            continue
        terms.append(nxt)
        ops.append(op)
    return [(op, parse_operand(t)) for op, t in zip(ops, terms) if t.strip().strip('（）() ')]


PENDING_WORD = re.compile(r'(?i)(?:待|未)(?:签|核|复|确|定|补|填|审|认)|无签|缺签|拟|预计|前(?:签|核|复)|(?:签|核|复核|复算)中'
                          r'|pending|tbd|todo')
PENDING_PART = re.compile(r'(?:^|[·・•/／|｜,，、;；:：\s（(\-—])\s*(?:待|未)')  # a part opening 待／未 (not 无: 无误 stays)
SIGN_DATE = re.compile(r'(?<![A-Za-z0-9.．表L])(?:\d{4}\s*[-/.年]\s*\d{1,2}\s*[-/.月]\s*\d{1,2}日?|\d{1,2}\s*月\s*\d{1,2}\s*日'
                       r'|\d{1,2}-\d{1,2})(?![\d.])')


def signed_cell(v):
    """A 签认 cell counts as signed only with positive evidence: the template's <席或脚本·日期> filled, that is a date
    (2026-11-20, 11-20, 2026年11月20日; never python3.11, 表3.2, L12-15), no pending word (待签, 未签, 待核, 拟于…, 预计…,
    …前复核, 复核中, pending) and no part opening 待／未 (核对席·待·2026-11-25), W4b; <…> placeholders and a cell
    ending in '>' are unsigned."""
    v = (v or '').strip().strip('*').strip()
    return (bool(v) and not placeholder(v) and not v.endswith(('>', '＞')) and not v.startswith(('待', '未', '无'))
            and not PENDING_WORD.search(v) and not PENDING_PART.search(v) and bool(SIGN_DATE.search(v)))


def parse_derivation(text, line):
    """'结果名＝expr｜方向：…｜<对齐说明>｜假设：…｜复算闭合值：v｜签认：…' -> the contract's derivation dict."""
    d = dict(metric=None, expr=None, operands=[], denominator=None, basis=None, direction=None, assume=None,
             value=None, signed=False, signer=None, raw=text, line=line)
    cells = split_cells(text)
    m = re.match(r'^(.*?)[＝=](.*)$', cells[0], re.S)
    if m:
        d['metric'], d['expr'] = m.group(1).strip() or None, m.group(2).strip()
    else:
        d['expr'] = cells[0]
    got, loose = {}, []
    for c in cells[1:]:
        if not c:
            continue
        for key, pat in DERIV_CELLS:
            v = cell_value(c, pat)
            if v is not None:
                got.setdefault(key, v)
                break
        else:
            loose.append(c)
    d['direction'], d['assume'] = got.get('direction'), got.get('assume')
    d['basis'] = got.get('basis') or ('｜'.join(loose) if loose else None)
    sides = re.split(r'[＝=]', d['expr'] or '')
    d['operands'] = [o for _, o in operands(sides[0])]
    d['value'] = got.get('check') or (sides[-1].strip() or None if len(sides) > 1 else None)
    if got.get('den'):
        d['denominator'] = got['den']
    else:
        after = [o for op, o in operands(sides[0]) if op in ('÷', '/')]
        if after:
            d['denominator'] = after[0]['name'] or after[0]['value']
    if 'sign' in got:
        d['signer'] = got['sign'] or None
        d['signed'] = signed_cell(got['sign']) and not placeholder(text)     # a whole-row placeholder never signs
    return d


def parse_disambig(text):
    """'类名｜锚点｜“原件字面子串”→固定写法｜禁写：…' or '类名｜锚点｜反查：“检索词”@全文0次（范围）→固定写法｜禁写：…';
    '无（六类已查）' -> none True."""
    d = dict(cls=None, anchor=None, quote=None, reverse=None, fixed=None, banned=None, none=False, raw=text)
    t = (text or '').strip()
    if not t or t.startswith('无'):
        d['none'] = True
        return d
    cells = split_cells(t)
    d['cls'] = cells[0] or None
    for c in cells[1:]:
        if not c:
            continue
        v = cell_value(c, '禁写')
        if v is not None:
            d['banned'] = v
            continue
        v = cell_value(c, '固定写法')
        if v is not None:
            d['fixed'] = v
            continue
        rev = cell_value(c, '反查')
        q = QUOTE_RE.search(c)
        if rev is None and q is None:
            d['anchor'] = d['anchor'] or c
            continue
        body, arrow, fixed = (rev if rev is not None else c).partition('→')
        if arrow:
            d['fixed'] = cell_value(fixed.strip(), '固定写法') or fixed.strip() or None
        if rev is not None:
            d['reverse'] = body.strip() or None
        else:
            d['quote'] = q.group(1)
    return d


def parse_para(k, text):
    """'段k：<主判断>｜接前：…｜事实：<锚点…>' -> {k, claim, follows, facts, no_split, raw, id, parent, depth}; k is the row
    number as text ('0', '1', '2.1'; None for a bare 段), kept as an int when whole; '段：不拆（…）' -> no_split."""
    path = k.split('.') if k else []
    if path:
        path = [str(int(x)) for x in path]
    pid = '.'.join(path) or None
    d = dict(k=int(pid) if len(path) == 1 else pid, claim=None, follows=None, facts=[], no_split=False, raw=text, id=pid,
             parent='.'.join(path[:-1]) or None, depth=None if not path else 0 if pid == '0' else len(path))
    t = text.strip()
    if k is None and t.startswith('不拆'):
        d['no_split'] = True
        return d
    rest = []
    for c in split_cells(t):
        v = cell_value(c, '接前')
        if v is not None:
            d['follows'] = v
            continue
        v = cell_value(c, '事实')
        if v is not None:
            if not v.startswith('无'):
                d['facts'] += [FACT_MODE_RE.sub('', p, count=1).strip() for p in split_top(v)]
            continue
        rest.append(c)
    d['claim'] = rest[0] if rest else None
    return d


def living_fields(block_lines, first_line=1):
    """The living-outline fields of one node block (its lines, heading first): gist, task, order, follows, edges,
    share, expand, close, title, facts, derivations, disambig, paras, legacy {关系, 标注}.  Line numbers count from
    first_line (the heading's; 1 when the block is read alone).  收尾 is read as close_entries/close_target read
    it; 关系 as relation_entries (any indent); every other field from the top-level lines."""
    got = {}
    for at, text in top_entries(block_lines, first_line):
        for name, rx in LIVING_RES:
            m = rx.match(text)
            if m:
                k = None
                if name == 'para':
                    k = next((g for g in m.groups() if g), '') or None
                got.setdefault(name, []).append((at, text[m.end():].strip(), k))
                break

    def first(name):
        return got[name][0][1] if name in got else None

    def every(name):
        return got.get(name, [])

    title = first('title')
    pat = every('排法')[:1]                                          # 1.4.0: the first 排法 line counts
    edges = []
    for _, t, _ in every('边'):
        if not placeholder(t):
            edges += [x for x in EDGE_ID_RE.findall(t) if x not in edges]
    ents = close_entries(block_lines)
    return dict(
        gist=parse_gist(first('gist')), task=first('任务'), order=first('顺序'), follows=first('接前'),
        edges=edges, share=parse_share(first('分担')), expand=first('展开'),
        close=dict(target=close_target(ents[0]), text=ents[0]) if ents else None,
        title=title.strip('*').strip() if title is not None else None,
        facts=[f for _, t, _ in every('事实') for f in parse_facts(t)],
        derivations=[parse_derivation(t, at) for at, t, _ in every('算式') if not t.startswith('无')],
        disambig=[parse_disambig(t) for _, t, _ in every('消歧')],
        paras=[parse_para(k, t) for _, t, k in every('para')],
        legacy={'关系': [t for _, t in relation_entries(block_lines[1:])], '标注': [t for _, t, _ in every('标注')]},
        pattern=parse_pattern(pat[0][1], pat[0][0]) if pat else None)


def outside_mask(lines):
    """[True when the line sits outside every node block] (a block runs from its heading to the next node heading or
    a non-node '#'/'##' heading, as node_blocks reads it)."""
    mask, cur = [], False
    for l in lines:
        if NODE_RE.match(l):
            cur = True
            mask.append(False)
        elif cur and TREE_END_RE.match(l):
            cur = False
            mask.append(True)
        else:
            mask.append(not cur)
    return mask


def head_entries(lines, mask):
    """[(file line, text)] of the bullets outside the node blocks: bullet cut, continuation lines (deeper indent,
    not a bullet, a table row or a heading) joined."""
    out, k = [], 0
    while k < len(lines):
        l = lines[k]
        k += 1
        if not mask[k - 1] or not BULLET_ONLY_RE.match(l):
            continue
        at, parts = k, [BULLET_RE.sub('', l, count=1).strip()]
        while (k < len(lines) and mask[k] and lines[k].strip() and not BULLET_ONLY_RE.match(lines[k])
               and indent(lines[k]) > indent(l) and not lines[k].lstrip().startswith(('|', '#'))):
            parts.append(lines[k].strip())
            k += 1
        out.append((at, join_cont([x for x in parts if x] or [''])))
    return out


def parse_question(text, line):
    q = dict(id=Q_RE.match(text).group(1), judgment=None, threshold=None, denominator=None, window=None,
             misread=None, unresolved=None, answered_at=None, raw=text, line=line)
    rest = []
    for c in split_cells(text)[1:]:
        for key, pat, colon in Q_CELLS:
            v = cell_value(c, pat, colon)
            if v is not None:
                q[key] = v if q[key] is None else q[key]
                break
        else:
            rest.append(c)
    q['judgment'] = rest[0] if rest else None
    return q


def parse_why(text, line=None):
    """'为何重要：<…>@<出处>' (O08, 1.3.0) -> {text, source, inferred, none, raw, line}: the stake before the first '@',
    the source after it (None without '@'); inferred when 推定 is written, none when the stake or the source reads 未给."""
    raw = (text or '').strip()
    body, at, src = raw.partition('@')
    body, src = body.strip(), src.strip() if at else None
    return dict(text=body or None, source=src or None, inferred='推定' in raw,
                none=body.startswith('未给') or (src or '').startswith('未给'), raw=raw, line=line)


# 1.4.0: the lead-pattern menu (ficc-voice references/lead-patterns.md): '# Lead patterns（导语排法）', a '## 选择与混用'
# section, then one '## P<n> <中文名>｜<English name>' section per pattern; a section runs to the next '#'/'##' heading.
LEAD_PATTERNS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'references',
                             'lead-patterns.md')
PATTERN_HEAD_RE = re.compile(r'^##\s+P0*([0-9]+)(?=\s)')
PATTERN_CHOOSE_RE = re.compile(r'^##\s+选择与混用(?=\s|$)')
PATTERN_END_RE = re.compile(r'^#{1,2}\s')
PATTERN_ID_RE = re.compile(r'(?<![A-Za-z0-9])P0*([0-9]+)(?![0-9])')
PATTERN_WIDTH = str.maketrans('Ｐ０１２３４５６７８９', 'P0123456789')        # 1.4.1: full-width Ｐ and digits
PATTERN_HOLDER_RE = re.compile(r'<[^<>]*>|＜[^＜＞]*＞')                   # 1.4.1: an unfilled <…> slot
PATTERN_ROLE_RE = re.compile(r'^\s*为?[主辅](?:排法)?\s*$')                 # 1.4.1: （主）（辅） role tags
PATTERN_ENTRY_RE = re.compile(r'入口类[（(]([^）)]*)[）)]')                  # 1.4.1: 选择与混用's 入口类（P…）


def parse_pattern(text, line=None):
    """'排法：P<n>（理由：…）' or 'P<n>（主）＋P<m>（辅）（理由：…）' (1.4.0; 1.4.1) -> {ids, reason, raw, line}.
    Full-width Ｐ and digits read as ASCII.  The selection is the text before the reason: a bracket opening with 理由,
    or a bare 理由 outside every bracket, and all after it.  Every bracketed note left in the selection (（主）, （辅）,
    an English name, a rejected P<n>) is dropped, and ids are the P<n> tokens that remain, each once, in order (main
    first), as 'P<int>'; a selection holding a <…> placeholder has none.  No P<n> is ever taken from the reason or a
    note.  reason: the text after 理由 (its colon and closing bracket cut), else the last note that is no role tag;
    None when absent or only a <…> placeholder."""
    raw = (text or '').strip()
    s = raw.translate(PATTERN_WIDTH)
    head, notes, buf, depth, reason, late = [], [], [], 0, None, []
    for i, ch in enumerate(s):
        if s.startswith('理由', i) and (depth == 0 or (depth == 1 and not ''.join(buf).strip())):
            reason = re.sub(r'[）)]\s*[。.]?\s*$', '', re.sub(r'^[\s：:，,]+', '', s[i + 2:])).strip()
            d, out = depth, []          # 1.4.2: a P<n> written after the reason, outside every bracket, is never read
            for c2 in s[i + 2:]:
                if c2 in '（(':
                    d += 1
                elif c2 in '）)':
                    d = max(0, d - 1)
                elif not d:
                    out.append(c2)
            late = ['P%d' % int(x) for x in PATTERN_ID_RE.findall(''.join(out))]
            buf, depth = [], 0
            break
        if ch in '（(':
            buf += [ch] if depth else []
            depth += 1
        elif ch in '）)':
            if depth:
                depth -= 1
                if depth:
                    buf.append(ch)
                else:
                    notes.append(''.join(buf).strip())
                    buf = []
        elif depth:
            buf.append(ch)
        else:
            head.append(ch)
    if depth and buf:
        notes.append(''.join(buf).strip())
    head = ''.join(head)
    ids = [] if PATTERN_HOLDER_RE.search(head) else ['P%d' % int(x) for x in PATTERN_ID_RE.findall(head)]
    if reason is None:
        reason = ([x for x in notes if x and not PATTERN_ROLE_RE.match(x)] or [None])[-1]
    if reason is not None and not re.sub(r'[\s：:，,。.]', '', PATTERN_HOLDER_RE.sub('', reason)):
        reason = None
    return dict(ids=list(dict.fromkeys(ids)), reason=reason or None, raw=raw, line=line, late=list(dict.fromkeys(late)))


def entry_patterns(menu):
    """The entrance patterns (1.4.1): the P<n> of the first '入口类（P…）' in the menu's '## 选择与混用' section, as a
    set of 'P<int>'; empty when the section or the phrase is missing."""
    m = PATTERN_ENTRY_RE.search((menu or {}).get('choose') or '')
    return {'P%d' % int(x) for x in PATTERN_ID_RE.findall(m.group(1).translate(PATTERN_WIDTH))} if m else set()


def lead_pattern_menu(text):
    """{'choose': the '## 选择与混用' section or None, 'patterns': {'P<n>': its '## P<n> ' section}} of the menu text
    (1.4.0).  A section is its heading line through the line before the next '#'/'##' heading, trailing blank lines
    cut; a repeated heading keeps its first section.  pack_node cuts N0's A0c block with it."""
    out, key, buf = dict(choose=None, patterns={}), None, []

    def close():
        body = '\n'.join(buf).rstrip()
        if key == '选择与混用' and out['choose'] is None:
            out['choose'] = body
        elif key and key != '选择与混用':
            out['patterns'].setdefault(key, body)
    for ln in (text or '').replace('\r\n', '\n').split('\n'):
        if PATTERN_END_RE.match(ln):
            close()
            m = PATTERN_HEAD_RE.match(ln)
            key, buf = ('P%d' % int(m.group(1)) if m else '选择与混用' if PATTERN_CHOOSE_RE.match(ln) else None), [ln]
        elif key:
            buf.append(ln)
    close()
    return out


def read_lead_patterns(path=None):
    """(path, menu or None): the menu at path (default LEAD_PATTERNS, read at call time) parsed by lead_pattern_menu;
    None when the file is missing or unreadable."""
    path = path or LEAD_PATTERNS
    try:
        with open(path, encoding='utf-8') as fh:
            return path, lead_pattern_menu(fh.read())
    except OSError:
        return path, None


def parse_edge_table(lines, mask):
    """The rows of the first table outside the node blocks whose header has an ID column and a 端点 column."""
    for i, ln in enumerate(lines):
        if not mask[i] or not ln.strip().startswith('|') or i + 1 >= len(lines) or not SEP_RE.match(lines[i + 1]):
            continue
        head = cells(ln)
        if not (any('ID' in c.upper() for c in head) and any('端点' in c for c in head)):
            continue
        col = {}
        for role, pat in EDGE_COLS:
            col[role] = next((k for k, c in enumerate(head) if k not in col.values()
                              and re.search(pat, c.upper() if role == 'id' else c)), None)
        out = []
        for j in range(i + 2, len(lines)):
            if not lines[j].strip().startswith('|'):
                break
            c = cells(lines[j])

            def get(role):
                k = col[role]
                return c[k] if k is not None and k < len(c) else None
            ends = sorted(ID_TOKEN_RE.findall(get('ends') or ''), key=id_key)
            sr = get('status')
            s = (sr or '').strip().strip('*').strip()
            out.append(dict(id=get('id'), ends=ends, key='—'.join(ends), relation=get('relation'),
                            evidence=get('evidence'), status=next((w for w in EDGE_STATUS if s.startswith(w)), None),
                            status_raw=sr, bounds=get('bounds'), rev=get('rev'), raw=lines[j], line=j + 1))
        return out
    return []


def edge_conflicts(edges):
    """[{key, ids, statuses}] of every sorted end pair on two or more rows (one proposition is ruled once, gate 3)."""
    groups = {}
    for e in edges:
        if len(e['ends']) >= 2:
            groups.setdefault(e['key'], []).append(e)
    return [dict(key=k, ids=[e['id'] for e in g], statuses=[e['status'] for e in g])
            for k, g in groups.items() if len(g) > 1]


def tree_head(text):
    """The tree head of a living outline: {tree_rev, material_rev, card, edges, edge_conflicts, renumber}
    (revisions from the H1 '# …｜树r3｜材料r2｜截至…'; card, edge table and renumber list from the lines outside
    the node blocks)."""
    lines = text.split('\n')
    mask = outside_mask(lines)
    h1 = next((l for l, m in zip(lines, mask) if m and H1_RE.match(l)), '')
    revs = [re.search(p + r'\s*(r[0-9]+)', h1) for p in ('树', '材料')]
    card = dict(research_q=None, reader=None, scope_out=None, why=None, questions=[])
    for at, t in head_entries(lines, mask):
        if Q_RE.match(t):
            card['questions'].append(parse_question(t, at))
            continue
        for key, pat in CARD_LABELS:
            m = re.match(r'^%s\s*' % label_pat(pat), t)
            if m and card[key] is None:
                card[key] = t[m.end():].strip() if key != 'why' else parse_why(t[m.end():], at)
                break
    renumber = []
    for l, m in zip(lines, mask):
        r = RENUM_RE.match(l) if m else None
        if r:
            rv = re.search(r'树\s*(r[^｜|，,；;\s）)]*)', r.group(3)) or re.search(r'(?<![A-Za-z])(r[0-9]+)', r.group(3))
            renumber.append(dict(old=r.group(1), new=r.group(2), rev=rv.group(1) if rv else None,
                                 raw=BULLET_RE.sub('', l, count=1).strip()))
    edges = parse_edge_table(lines, mask)
    return dict(tree_rev=revs[0].group(1) if revs[0] else None, material_rev=revs[1].group(1) if revs[1] else None,
                card=card, edges=edges, edge_conflicts=edge_conflicts(edges), renumber=renumber)


def fields_json(text, ids=None, outline=None):
    """The fields contract as a dict: version, outline, the tree head, nodes {id: fields} in document order (only ids
    when given; an unknown id raises SliceError).  The first block of a duplicate id counts (as index does)."""
    blocks = node_blocks_at(text)
    idx = {}
    for nd, head, lines, at in blocks:
        idx.setdefault(nd, (head, lines, at))
    want = list(dict.fromkeys(ids or []))
    require(idx, want)
    kids = children([(nd, head, lines) for nd, head, lines, _ in blocks])
    nodes = {}
    for nd, (head, lines, at) in idx.items():
        if want and nd not in want:
            continue
        nodes[nd] = dict(heading=head, line=at, parent=None if nd == 'N0' else ancestors(nd)[-1],
                         children=kids.get(nd, []), **living_fields(lines, at))
    out = dict(version=VERSION, outline=outline)
    out.update(tree_head(text))
    out['nodes'] = nodes
    return out


def cmd_fields(a, out):
    out.write(json.dumps(fields_json(read(a.outline), a.ids, a.outline), ensure_ascii=False, indent=1) + '\n')
    return 0


def cmd_work_words(a, out):
    """1.8.0: the outline's working words for the writer, before writing (outline_work_words; --line: work_words_line)."""
    items = outline_work_words(read(a.outline))
    if a.line:
        ln = work_words_line(items)
        if ln:
            out.write(ln + '\n')
    else:
        for w, p in items:
            out.write('%s → %s\n' % (w, '“%s”' % p if p else NO_PUBLISHED))
    print('work-words: %d working word(s) in %s, %d with a published form'
          % (len(items), a.outline, sum(1 for _, p in items if p)), file=sys.stderr)
    return 0


def cmd_claims(a, out):
    """1.7.0 (upgrade P3): what the widened outline refuter reads.  The question card's Q rows (判断, 门槛, 分母, 窗口);
    then in document order N0 and every level-1 and level-2 node with its 〔标题〕 and its 主旨 split into 判断, 因, 限
    (性质与把握 when written); every node's M rows (消歧 rows other than 无…, numbered from M1 per node as pack_node
    numbers them) as 'M<k>｜用：<固定写法>'; a node below level 2 prints only when it has an M row with a 用： wording.
    Nothing is cut or counted."""
    d = fields_json(read(a.outline), outline=a.outline)
    w = ['<!-- claims view, outline_slice.py %s: the question card\'s 门槛／分母／窗口; 主旨 (判断、因、限) of N0 and of every '
         'level-1 and level-2 node; every M row\'s 用： wording; the outline file stays the one home -->' % VERSION, '',
         '## 问题卡']
    qs = d['card']['questions']
    w += ['- %s｜%s｜门槛：%s｜分母：%s｜窗口：%s' % (q['id'], q['judgment'] or '（无）', q['threshold'] or '（无）',
                                            q['denominator'] or '（无）', q['window'] or '（无）') for q in qs] or ['（没有 Q 行）']
    for nd, f in d['nodes'].items():
        ms = [(k, x['fixed']) for k, x in enumerate([x for x in f['disambig'] if not x['none']], 1) if x['fixed']]
        dp = depth(nd)
        if dp > 2 and not ms:
            continue
        w += ['', '%s %s %s' % ('#' * min(dp + 2, 6), nd, f['heading'])]
        if dp <= 2:
            g = f['gist']
            w += ['- 〔标题〕%s' % f['title']] if f['title'] else []
            if g['raw'] is None:
                w.append('- 主旨：（无主旨行）')
            else:
                w += ['- 主旨：%s' % (g['judgment'] or '（无）'), '  - 因：%s' % (g['cause'] or '（无）'),
                      '  - 限：%s' % (g['limit'] or '（无）')]
                w += ['  - 性质与把握：%s' % g['modality']] if g['modality'] else []
        else:
            w.append('（%d 级节点，只列 M 行）' % dp)
        w += ['- M%d｜用：%s' % (k, fx) for k, fx in ms]
    out.write('\n'.join(w) + '\n')
    return 0


def cmd_skeleton(a, out):
    """The skeleton (1.6.0): what each level says and how it splits, for the structure seat's three questions."""
    text = read(a.outline)
    nodes = fields_json(text, a.ids)['nodes']
    base = min([depth(nd) for nd in nodes] or [0])
    out.write('<!-- skeleton, outline_slice.py %s; the outline file stays the one home -->\n' % VERSION)
    for nd, f in nodes.items():
        pad = '  ' * (depth(nd) - base)
        out.write(('%s%s %s' % (pad, nd, node_label(f['title'], f['heading']))).rstrip() + '\n')
        pad += '  '
        if f['gist']['judgment']:
            out.write('%s主旨·判断：%s\n' % (pad, f['gist']['judgment']))
        if f['share'] and f['share']['items']:
            out.write('%s分担：%s\n' % (pad, '｜'.join('“%s”→%s%s' % (
                it['element'] or '', it['child'], '·' + it['role'] if it['role'] else '') for it in f['share']['items'])))
        for p in f['paras']:
            if p['id'] is not None:
                out.write('%s段%s：%s\n' % (pad + '  ' * max(p['depth'] - 1, 0), p['id'], p['claim'] or ''))
    return 0


# ------------------------------------------------------------------ pre-prose gates (check-0to1, 1.2.0 W1-O2)
# The pre-prose gates 1-5 (FICCOutline.md §9, FICCStructure.md §7) in machine form, read off fields_json (no second parse).  One finding per defect,
# {code, sev, where, why, line}: sev hard (exit 2), warn or skip.  Codes: (a) Z-SWAP, Z-SWAP?; (a2) Z-GIST, Z-GIST?; (b) Z-DENOM, Z-Q, Z-Q?;
# (c) Z-SHARE; (d) Z-EDGE, Z-EDGE?; (e) Z-FACT, Z-QUOTE, Z-QUOTE-SKIP; (f) Z-PARA, Z-PARA-SKIP (1.4.0), Z-SIGN;
# (f2) Z-SHARE?, Z-DEPTH? (1.6.0); (g) Z-LEAD?.  The gates read neither
# 收尾 nor 关系, so the legacy continuation reader (ANY_FIELD_RE) does not touch them.
METRIC_UNITS = sorted((                         # the one list of metric units (gate a, swap test; FICCOutline.md O20)
    '%', '‰', 'bp', 'bps', 'BP', 'x', 'X', '倍', '亿', '万', '千', '百万', '千万', '兆', 'GW', 'GWh', 'MW', 'MWh',
    'kW', 'kWh', 'TWh', '吨', '元', '美元', '港元', '欧元', '日元', '英镑', '人民币', '年期', '个百分点', '百分点',
    '个基点', '基点', '个月', '天', '家', '笔'), key=len, reverse=True)
UNIT_ALT = '|'.join(re.escape(u) + ('(?![A-Za-z])' if u[-1].isascii() and u[-1].isalpha() else '')
                    for u in METRIC_UNITS)
UNIT_RE = re.compile(r'\s*(?:%s)' % UNIT_ALT)
CURRENCY_RE = re.compile(r'(?:US\$|HK\$|A\$|S\$|\$|¥|€|£|USD|RMB|CNY|HKD|EUR|JPY|GBP)\s*$')
CCY_CODES = r'(?:USD|RMB|CNY|HKD|EUR|JPY|GBP|US|HK)'
IDENT_RES = [re.compile(p) for p in (            # identifiers pass the swap test (masked in this order)
    r'(?<![0-9])(?:19|20)[0-9]{2}\s*(?:Q[1-4]|H[12])(?![0-9A-Za-z])',                     # 2026Q3, 2025H1
    r'(?<![0-9A-Za-z])[1-4][QH](?:19|20)?[0-9]{2}(?![0-9])',                               # 3Q24, 1H25
    r'(?<![A-Za-z0-9$])(?!%s[0-9])[A-Za-z]{1,4}[0-9]+(?:\.[0-9]+)*(?![0-9])' % CCY_CODES,  # N1.2 Q1 X01 E012 FY25
    r'(?<![0-9])(?:19|20)[0-9]{2}(?:[-/.][0-9]{1,2}(?:[-/.][0-9]{1,2})?(?![0-9])|年[0-9]{1,2}月(?:[0-9]{1,2}日)?)',
    r'(?<![0-9.])(?:19|20)[0-9]{2}(?:\s*[–—\-~～至到]\s*(?:19|20)?[0-9]{2})?(?![0-9])(?!\.[0-9])(?!\s*(?:%s))'
    % UNIT_ALT,                                                                            # years, year ranges
    r'第\s*[0-9]+\s*(?:期|档|批|次|号|条|款|项|章|节|部分|轮|版|季度|季|届|名|位|年)',      # 第2期, 第3条
    r'(?<![0-9.])[0-9]{1,2}\s*(?:月份?(?:\s*[0-9]{1,2}\s*日)?|季度|季报)',                 # 12月, 3季度
    r'(?<![0-9.])[0-9]+\s*号')]                                                            # 7号条款
NUM_TOKEN_RE = re.compile(r'[0-9]+(?:[.,][0-9]+)*')
CJK_METRIC_RE = re.compile(r'[一二两三四五六七八九十百千半]+(?:倍|个百分点|个基点)')
RATIO_RE = re.compile(r'[%‰/]|(?<=[0-9])\s*[xX](?![A-Za-z])|倍|率|比|bps?|BP|基点|百分点')   # gate b
BARE_CELLS = ('会', '是', '无')
NIL_RE = re.compile(r'^无(?:\s*[（(〔【][^）)〕】]*[）)〕】])?\s*[。.]?$')                         # gate c: reads 无
CAUSAL_WORDS = ('因果', '导致', '依赖', '偿付', '因为', '因此', '所以', '致使', '引起', '造成', '由于', '驱动', '传导',
                '推断')                                                                     # gate d
FINDING_KEYS = ('code', 'sev', 'where', 'why', 'line')


def swap_tokens(text):
    """[(token, 'metric' | 'bare')] in text order: the digits of a 主旨 slot under the swap test (FICCOutline.md O20).
    Identifiers pass (node/rule/fact/edge/Q ids, years and year ranges, report quarters and halves, dates, months,
    第N期-style series, N号); a number with a unit from METRIC_UNITS, or after a currency sign or code, is a metric;
    any other number is bare (the swap test is the reader's).  Read on the NFKC form (full-width digits, ％)."""
    s = unicodedata.normalize('NFKC', text or '')
    for rx in IDENT_RES:
        s = rx.sub(lambda m: '\x00' * len(m.group(0)), s)
    out = [(m.start(), m.group(0), 'metric') for m in CJK_METRIC_RE.finditer(s)]
    for m in NUM_TOKEN_RE.finditer(s):
        before = s[:m.start()]
        cur = CURRENCY_RE.search(before)
        if not cur and before[-1:].isascii() and before[-1:].isalpha():
            continue                                            # glued to a Latin word: part of a name
        u = UNIT_RE.match(s, m.end())
        if cur or u:
            out.append((cur.start() if cur else m.start(),
                        (cur.group(0) if cur else '') + m.group(0) + (u.group(0).strip() if u else ''), 'metric'))
        else:
            out.append((m.start(), m.group(0), 'bare'))
    return [(t, k) for _, t, k in sorted(out)]


def blank_cell(v):
    """True for an empty cell, a placeholder <…> or a bare 会/是/无 (gate b)."""
    t = (v or '').strip().strip('*').strip().rstrip('。.；;，,').strip()
    return not t or placeholder(t) or t in BARE_CELLS


# W4a (S77): a causal word under a prohibition in its own clause names no causal relation ("只是并列，不写成因果或递进",
# "不写“因为…，所以…”"): the clause runs to the next ，,；;。：:｜|—— outside quotes, and a quote opened after the marker
# stays inside that clause
NEG_CAUSAL = ('不写成', '不写', '不作', '非因果', '不是因果', '禁写', '严禁', '不得写成', '不得', '不构成因果', '不构成',
              '不能写成', '勿写', '不当作', '不视为')
_CLAUSE_CUT = set('，,；;。：:｜|')
_Q_OPEN, _Q_CLOSE = '“「『', '”」』'


def _clauses(text):
    """Clauses of TEXT, cut at ，,；;。：:｜|—— outside “…” quotes."""
    out, cur, depth, i = [], [], 0, 0
    while i < len(text):
        ch = text[i]
        if ch in _Q_OPEN:
            depth += 1
        elif ch in _Q_CLOSE and depth:
            depth -= 1
        if not depth and (ch in _CLAUSE_CUT or text.startswith('——', i)):
            out.append(''.join(cur))
            cur = []
            i += 2 if text.startswith('——', i) else 1
            continue
        cur.append(ch)
        i += 1
    out.append(''.join(cur))
    return out


def causal_word(text):
    """The first causal word of TEXT that no prohibition marker (NEG_CAUSAL) precedes in its own clause, else None."""
    for cl in _clauses(text or ''):
        for w in CAUSAL_WORDS:
            k = cl.find(w)
            while k >= 0:
                if not any(m in cl[:k + len(w)] for m in NEG_CAUSAL):  # 非因果 / 不是因果 hold the word itself
                    return w
                k = cl.find(w, k + 1)
    return None


def ws_norm(s):
    """Whitespace-normalised text for the quote check: runs collapsed to one space, a space next to a non-ASCII
    character dropped (a line break inside a CJK sentence)."""
    s = re.sub(r'\s+', ' ', s or '').strip()
    return re.sub(r'(?<=[^\x00-\x7f]) | (?=[^\x00-\x7f])', '', s)


def quoted(items):
    return '、'.join('“%s”' % x for x in items)


REL_HEAD_RE = re.compile(r'[（(；;。｜]')
WEAK_REL_RE = re.compile(r'^(?:〔[^〔〕]*〕)?\s*(?:(?:承?(?:段|N)[0-9][^·]*·\s*)?(?:承接|并列\s*·\s*附加)'
                         r'|承?\s*段\s*0(?![0-9.])\s*(?!\s*[·・•‧]))')          # 1.6.1: 承段0 alone names no relation
FOLLOWS_MARK_RE = re.compile(r'〔[^〔〕]*〕|｜')


def relation_head(t):
    """The relation a 接前 names: its text before the first bracket, ；, 。 or ｜ (1.6.0)."""
    return REL_HEAD_RE.split(t or '', 1)[0].strip()


def reads_expository(t):
    """True when a 接前 names the relation 解说 (并列·解说, 段2·解说), not under a prohibition marker (不写成解说)."""
    return any('解说' in c and not any(m in c[:c.find('解说')] for m in NEG_CAUSAL) for c in _clauses(relation_head(t)))


def names_para(t, k):
    """True when a 接前 is tied to 段k: with its brackets, 〔…〕 marks and ｜ cut, it opens on 段k or 承段k as a whole token
    (1.6.1).  段2 is neither 段21 nor 段2.1, and 承段1（不是段2） is tied to 段1 only; 承段2“…” is tied to 段2 (1.10.0)."""
    t = FOLLOWS_MARK_RE.sub('', strip_asides(t or '')).strip()
    return bool(re.match(r'(?:承\s*)?段\s*%s\s*(?:$|[·・•‧，,：:；;。“"「『])' % re.escape(k), t))   # 1.10.0: 承段k“…”


def top_paras(f):
    """A node's top-level paragraph rows 段1, 段2, … (段0 and 段k.j aside)."""
    return [p for p in f['paras'] if p['depth'] == 1]


def opening_facts(p, f):
    """The pieces of a 段0 row's 事实 that are not a 回指: an unmarked anchor counts by its mode in the node's 事实 lines."""
    own = dict((k, x['mode']) for x in f['facts'] for k in (x['anchor'], x['id']) if k)
    bad = []
    for c in split_cells(p['raw']):
        v = cell_value(c, '事实')
        mode = None
        if v is None or v.startswith('无'):
            continue
        for piece in split_top(v):
            m = FACT_MODE_RE.match(piece)
            mode = m.group(1) if m else mode
            x = piece[m.end():].strip() if m else piece
            a = parse_anchor(re.match(r'[^\s（(]*', x).group(0))
            if x and not placeholder(x) and (mode or own.get(a['anchor']) or own.get(a['id'])) != '回指':
                bad.append(x)
    return bad


def leaf_share_findings(nd, f):
    """[why] for a leaf (no child, not N0; 1.6.0, Z-SHARE).  Two or more top rows need a 分担 that maps every 段k and
    clears the three cells; the items of a 分担 that stands there are checked whatever the number of rows (1.6.1)."""
    tops, s = list(dict.fromkeys(p['id'] for p in top_paras(f))), f['share']
    if nd == 'N0' or f['children']:
        return []
    need = len(tops) >= 2
    if s is None:
        return ['leaf with %d paragraph rows (%s) has no 分担 row: map the 主旨 to each 段k, 主干 or 链环'
                % (len(tops), '、'.join('段' + k for k in tops))] if need else []
    out, bad, named = [], share_cells_bad(s) if need else [], []
    if bad:
        out.append(SHARE_CELLS_WHY + '; '.join(bad))
    for it in s['items']:
        c, el = it['child'], it['element'] or ''
        if c == '段0' or (c.startswith('段') and '.' in c):
            out.append('分担 item “%s”→%s: 段0 and 段k.j take no share, only 段1, 段2, … do' % (el, c))
            continue
        if c[1:] not in tops or not c.startswith('段'):
            out.append('分担 item “%s”→%s names no 段 row of %s (rows: %s)' % (el, c, nd, '、'.join('段' + k for k in tops)
                                                                         or 'none'))
            continue
        if not it['element'] or placeholder(it['element']):
            out.append('分担 item →%s has an empty or placeholder element' % c)
        if not re.fullmatch(r'主干|链环', it['role'] or ''):        # 1.6.1: the whole role, so 链环/卫星 is refused
            out.append('分担 item “%s”→%s is %s: a leaf\'s rows are 主干 or 链环 (what only serves another row goes one '
                       'level down, 段k.j)' % (el, c, '·' + it['role'] if it['role'] else 'without a role'))
        named.append(c[1:])
    lost = [k for k in tops if k not in named]
    if need and lost:
        out.append('rows %s carry no 分担 item' % '、'.join('段' + k for k in lost))
    return out


def para_layer_findings(nd, f):
    """[(where, why)] of the paragraph layer (1.6.0, Z-PARA): 段k.j under its 段k, one level at most, the first one
    tied to it; no 解说 among the top rows below N0; 段0 where two or more 主干 rows need one, citing no own fact.
    1.6.1, the rows are written in their order: 段0 first, each number once, 段k.j after its 段k and before the next
    top row."""
    out, ids, seen, got, top = [], set(p['id'] for p in f['paras']), set(), [], None
    for p in f['paras']:
        if p['id'] is None:
            continue
        where = '%s 段%s' % (nd, p['id'])
        if p['id'] in got:
            out.append((where, 'a second row is numbered 段%s: each number once in a node' % p['id']))
        elif p['depth'] == 0 and got:
            out.append((where, 'stands after 段%s: the opening row comes before every other row' % got[-1]))
        got.append(p['id'])
        if p['depth'] == 1:
            top = p['id']
        if (p['depth'] or 0) >= 3:
            out.append((where, 'more than one level below 段%s: one level down is the limit (段k.j); raise the group to '
                               'its own node' % p['id'].split('.')[0]))
        elif p['depth'] == 2:
            up = p['parent']
            if up == '0' or up not in ids:
                out.append((where, '段0 takes no sub-rows' if up == '0' else 'has no row 段%s in this node' % up))
                continue
            if up != top:
                out.append((where, 'stands %s: put it after 段%s and before the next top row'
                            % ('under 段%s' % top if top else 'before 段%s' % up, up)))
            if up not in seen and not names_para(p['follows'], up):
                out.append((where, 'is the first row under 段%s and its 接前 “%s” does not name 段%s (段%s·解说, 承段%s)'
                            % (up, p['follows'] or '', up, up, up)))
            seen.add(up)
        elif p['depth'] == 1 and nd != 'N0' and reads_expository(p['follows']):
            out.append((where, '接前 “%s” makes it explain another row: write it one level down, as 段k.j under the row '
                               'it serves' % relation_head(p['follows'])))
        elif p['depth'] == 0:
            bad = opening_facts(p, f)
            if bad:
                out.append((where, '段0 cites %s: an opening row writes no fact in full, only a 回指 or 无' % '、'.join(bad)))
    tops = set('段' + p['id'] for p in top_paras(f))                 # 1.6.1: rows, not items; two elements on 段1 are one row
    trunk = set(it['child'] for it in (f['share'] or {}).get('items', []) if it['child'] in tops and it['role'] == '主干')
    if nd != 'N0' and not f['children'] and len(trunk) >= 2 and '0' not in ids:
        out.append((nd, '分担 has %d 主干 rows and no 段0: open with “段0：<the judgment and how the rows divide it>｜接前：'
                        '承节题｜事实：无”' % len(trunk)))
    return out


def unread_paras(lines):
    """The 段 lines of a node block that top_entries or PARA_PAT does not read (indented, 段2-1, 段２, 段3（…）：, 段3【…】：), as
    [text]."""
    para = dict(LIVING_RES)['para']
    read_at = set(at for at, t in top_entries(lines) if para.match(t))
    return [BULLET_RE.sub('', l, count=1).strip() for at, l in enumerate(lines[1:], 2)
            if PARA_LINE_RE.match(l) and at not in read_at]


def para_plan_faults(lines, paras):
    """[why] when a node's 段 rows would not reach the writer as written (1.6.1): a 段 line no reader takes, or a 段：不拆
    beside numbered rows.  The one test for Z-PARA (hard) and for pack_node, which refuses the node."""
    out, lost = [], unread_paras(lines)
    if lost:
        out.append('%d 段 line(s) not read (%s): a 段k or 段k.j row is an unindented bullet of the node, numbered in ASCII '
                   'digits, with the colon right after the number' % (len(lost), '、'.join(quoted([x[:12]]) for x in lost)))
    nums = [p['id'] for p in paras if p['id'] is not None]
    if nums and any(p['no_split'] for p in paras):
        out.append('段：不拆 stands beside %s: keep the rows or the waiver, not both' % '、'.join('段' + k for k in nums))
    return out


# 1.10.0 (2026-12-06, fractal-layer panel D2, D4, D5, D6): the seat line `pack` prints before each top row 段k, the
# 〔守不念〕 marks, and the warnings Z-SEAT?, Z-FENCE?, Z-OPEN? (gate i; exit code unchanged)
KEEP_MARK = '〔守不念〕'                    # kept by the writer, never recited to the reader (the rule text defines it)
FENCE_RE = re.compile(r'不(?:读|写|当|看)(?:成|作)|不等于|不能读|不可读|不是[^｜。；;]{0,40}?而是'
                      r'|不与[^｜。；;]{0,20}?(?:并读|相加|相比|连读|比较)')
OPEN_RE = re.compile(r'分写|先[^。；;｜]{0,40}?再\s*来?(?:写|讲|说|看|谈|论|交代|介绍|分析|展开)'
                     r'|(?:本文|本节|本章|本部分|这一节|这一部分|下面|下文|以下)[^。；;｜]{0,20}?先[^。；;｜]{0,40}?再')
QUOTE_FOLLOW_RE = re.compile(r'承\s*段\s*([0-9]+)\s*[“"「『]([^”"」』]*)[”"」』]')
KEEP_CELLS = (('消歧', '禁写'), ('接前', '下游禁改边界'))


def seat_norm(s):
    """Text for the verbatim test of Z-SEAT?: NFKC, whitespace and bold marks dropped."""
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC', s or '')).replace('*', '')


def first_cell(text):
    """A 判断 cell: the text before the first ｜ (主旨 after its label, a 段 row after its colon)."""
    return (text or '').split('｜')[0].strip()


def para_rows(lines):
    """[(index in lines, para dict)] of a node block's 段 rows, as living_fields reads them."""
    rx, out = dict(LIVING_RES)['para'], []
    for at, text in top_entries(lines):
        m = rx.match(text)
        if m:
            out.append((at - 1, parse_para(next((g for g in m.groups() if g), '') or None, text[m.end():].strip())))
    return out


def row_fact_modes(p, f):
    """[(key, mode, note)] of a 段 row's 事实 cell: a mode word carries on, an unmarked anchor takes its mode and note
    from the node's 事实 lines (the way opening_facts reads them)."""
    own = {}
    for x in f['facts']:
        for k in (x['anchor'], x['id']):
            if k:
                own.setdefault(k, (x['mode'], x['note']))
    out = []
    for c in split_cells(p['raw'] or ''):
        v = cell_value(c, '事实')
        if v is None or v.startswith('无'):
            continue
        mode = None
        for piece in split_top(v):
            m = FACT_MODE_RE.match(piece)
            mode = m.group(1) if m else mode
            x = piece[m.end():].strip() if m else piece
            mm = re.match(r'([^\s（(]*)\s*(.*)$', x, re.S)
            a = parse_anchor(mm.group(1))
            note = mm.group(2).strip()
            note = note[1:-1].strip() if note[:1] in '（(' and note[-1:] in '）)' else note
            known = own.get(a['anchor']) or own.get(a['id']) or (None, None)
            out.append((a['id'] or a['anchor'], mode or known[0], note or known[1]))
    return out


def mark_kept(line):
    """LINE with 〔守不念〕 after a 消歧 row's 禁写 cell and a 接前 line's 下游禁改边界 cell (1.10.1: a figure row's
    不能怎样读 is for the reader and goes to its note, never marked); a cell already marked, empty, 无 or a placeholder is
    left alone."""
    if KEEP_MARK in line:
        return line
    cells = line.split('｜')
    stem = BULLET_RE.sub('', cells[0], count=1).strip()
    labels = [cell for lab, cell in KEEP_CELLS if re.match(r'^%s' % field_label(lab), stem)]
    if not labels:
        return line
    for i, c in enumerate(cells):
        body = c.rstrip()
        tail = c[len(body):]
        for lab in labels:
            m = re.match(r'^\s*(?:\*\*)?%s(?:\*\*)?\s*[：:](?:\*\*)?\s*' % lab, body)
            if m and body[m.end():].strip() and not placeholder(body[m.end():]) and not NIL_RE.match(body[m.end():].strip()):
                cells[i] = body + KEEP_MARK + tail
    return '｜'.join(cells)


def seat_lines(lines):
    """{index in lines: seat line} for the top rows 段k (k >= 1) of a node block (1.10.0, `pack`)."""
    f = living_fields(lines)
    rows = para_rows(lines)
    tops = [(i, p) for i, p in rows if p['depth'] == 1]
    if not tops:
        return {}
    items = (f['share'] or {}).get('items', [])
    keys = {p['id']: set(k for k, _, _ in row_fact_modes(p, f)) for _, p in tops}
    cited = set().union(*keys.values()) if keys else set()

    def dis_keys(d):
        a = parse_anchor(re.match(r'[^\s（(]*', (d['anchor'] or '').strip()).group(0))
        return set(k for k in (a['id'], a['anchor']) if k)
    dis = [d for d in f['disambig'] if not d['none'] and d['banned']]
    own = downstream_bounds(lines)
    out = {}
    for i, p in tops:
        k = p['id']
        got = [it for it in items if it['child'] == '段' + k]
        if not got:
            ids = set(ID_TOKEN_RE.findall(p['raw'] or ''))
            got = [it for it in items if it['child'] in ids]
        share = '、'.join('“%s”' % it['element'] for it in got if it['element']) or '无'
        fences = [d['banned'] for d in dis if dis_keys(d) & keys[k]]
        fences += ([own] if own else []) + [d['banned'] for d in dis if not dis_keys(d) & cited]
        fences = list(dict.fromkeys(x.strip() for x in fences if x and x.strip()))
        notes = ['%s→%s' % (key, note or '?') for key, mode, note in row_fact_modes(p, f) if mode == '入注']
        out[i] = '段%s｜担：%s｜接前：%s｜守不写：%s｜入注：%s' % (
            k, share, (p['follows'] or '无').strip(), ('；'.join(fences) + KEEP_MARK) if fences else '无',
            '，'.join(dict.fromkeys(notes)) or '无')
    return out


def pack_block(lines):
    """A node block (its lines, heading first) as the writer's slice: the seat line before each top row 段k, the kept
    cells marked 〔守不念〕 (1.10.0).  The one function for `pack` and pack_node's living A1."""
    seats, out = seat_lines(lines), []
    if any(p['depth'] == 2 for _, p in para_rows(lines)):
        out.append('<!-- S14: 段k.j admits grounds/mechanism/condition/case only, never basis-only reconciliation. '
                   'Preserve qualifiers; do not weld long parentheticals. Escalate to host rewrite (writer draft) '
                   'or authorized note relocation with a host-retained decision boundary. -->')
    for i, l in enumerate(lines):
        if i in seats:
            out.append(seats[i])
        out.append(mark_kept(l))
    return out


def cmd_pack(a, out):
    blocks = node_blocks(read(a.outline))
    require(index(blocks), a.ids)
    want, done, parts = set(a.ids), set(), []
    for nd, _, lines in blocks:
        if nd in want and nd not in done:
            parts.append('\n'.join(pack_block(lines)))
            done.add(nd)
    out.write('<!-- writer slice of %s, outline_slice.py %s: a seat line before each 段k row; 〔守不念〕 marks what the '
              'writer keeps and never recites to the reader -->\n' % (' '.join(a.ids), VERSION))
    out.write('\n\n'.join(parts) + '\n')
    return 0


def auxiliary_seat(f):
    """Explicit auxiliary container only; this does not classify the content of a claim."""
    labels = [f.get('heading') or '', f.get('title') or '']
    return side_part(f) or any(re.search(r'(?:^|\s)(?:口径与注解|资料清单|注解清单)(?:$|[\s：:｜])', x)
                               for x in labels) or bool(re.search(
        r'(?:不承担|不承载|不担任|不担)(?:正文)?(?:主张|主旨|主判断)|不承载主论点',
        str(f.get('task') or '') + str(f.get('expand') or '')))


def seat_findings(nd, f, auxiliary_children=()):
    """[(code, where, why)] of gate i (1.10.0, warnings only): Z-SEAT? a 分担 element not verbatim in the node's 主旨
    判断 cell, a 段k.j 接前 without a 承段k“…” quote of 段k's 判断 cell; Z-FENCE? fence wording in a 段 row's 接前;
    Z-OPEN? a 段0 row saying how the section is written.  1.10.1: on N0 an element may quote the 因 chain too (S32), and
    an N0 top row whose 接前 reads 解说 warns (Z-SEAT?; S18)."""
    out = []
    j = first_cell(f['gist']['raw'])
    chain = (f['gist'].get('cause') or '') if nd == 'N0' else ''
    if f['share'] and j and not placeholder(j) and not auxiliary_seat(f) and nd not in auxiliary_children:
        for it in f['share']['items']:
            el = it['element'] or ''
            if it['child'] in auxiliary_children:
                continue
            if el and not placeholder(el) and seat_norm(el) not in seat_norm(j) and seat_norm(el) not in seat_norm(chain):
                out.append(('Z-SEAT?', nd, '分担 element “%s”→%s is not a verbatim part of the 主旨 判断%s “%s”: an element '
                            'quotes the judgment above it, else it has no seat (S08)'
                            % (el, it['child'], ' or its 因' if nd == 'N0' else '', j[:60])))
    claims = dict((p['id'], first_cell(p['raw'])) for p in f['paras'] if p['id'] is not None)
    for p in f['paras']:
        if p['id'] is None:
            continue
        where, fol = '%s 段%s' % (nd, p['id']), (p['follows'] or '').strip()
        up = p['parent']
        if p['depth'] == 2 and up in claims and up != '0':
            m = QUOTE_FOLLOW_RE.search(fol)
            if not m:
                legacy = bool(re.search(r'(?:承段|段)\s*' + re.escape(up) + r'(?:$|[·\s])', fol))
                prefix = 'legacy attachment (compatibility advice): ' if legacy else 'missing host quotation: '
                out.append(('Z-SEAT?', where, prefix + '接前 “%s” quotes no words of 段%s\'s 判断: write 承段%s“<its words>” (the old '
                            '段%s·解说 or a bare 承段%s still reads)' % (fol, up, up, up, up)))
            elif str(int(m.group(1))) != up:
                out.append(('Z-SEAT?', where, '接前 quotes 段%s, but the row sits under 段%s' % (m.group(1), up)))
            elif not m.group(2).strip() or seat_norm(m.group(2)) not in seat_norm(claims[up]):
                out.append(('Z-SEAT?', where, '承段%s“%s” is not a verbatim part of 段%s\'s 判断 “%s”'
                            % (up, m.group(2), up, claims[up][:60])))
        if nd == 'N0' and p['depth'] == 1 and reads_expository(fol):
            out.append(('Z-SEAT?', where, '接前 “%s” reads 解说: explication is a satellite on N0 too (S18); give the row a '
                        'seated relation, or write it as 段%s.1 with 承段%s“<its words>”' % (fol, p['parent'] or 'k',
                                                                                         p['parent'] or 'k')))
        hit = FENCE_RE.search(QUOTE_RE.sub('', fol))
        if hit:
            out.append(('Z-FENCE?', where, '接前 holds the fence wording “%s”: 接前 says the relation and why; what must not '
                        'be read or written goes to 消歧·禁写 or the 下游禁改边界 (kept, never recited)' % hit.group(0)))
        if p['depth'] == 0:
            m = OPEN_RE.search(p['raw'] or '')
            if m:
                out.append(('Z-OPEN?', where, '段0 says how the section is written (“%s”): name the aspects by their content, '
                            'never “先……再……分写”' % m.group(0)))
    return out


SHARE_CELLS_WHY = ('分担 must read 无 in 无人担, 重复担 and 子项合计仍证不出 (else add the missing node or narrow the parent '
                   '主旨): ')


def share_cells_bad(s):
    """What is wrong with the three cells a 分担 row must clear, as a list."""
    bad = []
    for lab, key in (('无人担', 'uncovered'), ('重复担', 'duplicate'), ('子项合计仍证不出', 'insufficient')):
        v = s[key]
        if v is None:
            bad.append('%s missing' % lab)
        elif not NIL_RE.match(v.strip()):
            bad.append('%s reads “%s”' % (lab, v))
    return bad


def gate_findings(text, sources=None, patterns=None, for_nodes=None):
    """The pre-prose gate findings of a living outline (FICCOutline.md §9 and FICCStructure.md §7; W1-O2) in gate order a-f, document order
    within a gate.  sources: {document name: text} for the 消歧 quote check, or None (reported as skipped).
    patterns: the lead-pattern menu path N0's 排法 is checked against (1.4.0; None = LEAD_PATTERNS).
    for_nodes: the node ids the paragraph-layer gates of 1.6 hold hard for (1.6.1; None = every node)."""
    d = fields_json(text)
    nodes, card, edges = d['nodes'], d['card'], d['edges']
    out = []

    def add(code, sev, where, why, line=None):
        out.append(dict(code=code, sev=sev, where=where, why=why, line=line))

    if for_nodes is not None:
        require(nodes, for_nodes)

    def add_new(code, nd, where, why, line):                         # 1.6.1: a hard gate of 1.6 on an outline older than it
        if for_nodes is None or nd in for_nodes:
            add(code, 'hard', where, why, line)
        else:
            add(code + '?', 'warn', where, why + ' [warning only: %s is not in --for-nodes]' % nd, line)

    # (a) Z-SWAP: no metric in a 主旨 判断 or 因 slot (N0 included); a bare number is a warning
    for nd, f in nodes.items():
        for slot, key in (('判断', 'judgment'), ('因', 'cause')):
            v = f['gist'][key]
            if not v or placeholder(v):
                continue
            toks = swap_tokens(v)
            met, bare = [t for t, k in toks if k == 'metric'], [t for t, k in toks if k == 'bare']
            if met:
                add('Z-SWAP', 'hard', nd, '主旨 %s carries the metric %s: a number with a unit is barred from 判断 and 因 '
                    '(swap test); move it to 限, 事实 or 算式' % (slot, quoted(met)), f['line'])
            if bare:
                add('Z-SWAP?', 'warn', nd, '主旨 %s carries the bare number %s: swap test (names another object = '
                    'identifier, same object resized = metric, barred)' % (slot, quoted(bare)), f['line'])

    # (a2) Z-GIST (1.6.0): a 判断 holding a semicolon lists instead of judging; Z-GIST? (1.5.0): one that has swallowed
    # its limits (O20: one short sentence)
    for nd, f in nodes.items():
        j = f['gist']['judgment'] or ''
        if not placeholder(j) and re.search('[；;]', j):
            add_new('Z-GIST', nd, nd, '主旨 判断 holds a semicolon: one proposition, not a list; the items go to 分担 or 限',
                    f['line'])
        n = len(re.findall('[\u4e00-\u9fff]', f['gist']['judgment'] or ''))
        if n > (150 if nd == 'N0' else 100):
            add('Z-GIST?', 'warn', nd, '主旨 判断 runs to %d Chinese characters: keep one short sentence, move dates, '
                'conditions and exceptions to 限, up to its cap' % n, f['line'])

    # (b) Z-DENOM / Z-Q: the question card
    qs = card['questions']
    if not qs:
        add('Z-Q', 'hard', '-', 'no 开工问 Q row in the question card (one to four, FICCOutline.md O10)')
    elif len(qs) > 4:
        add('Z-Q', 'hard', qs[4]['id'], '%d 开工问 rows: at most 4' % len(qs), qs[4]['line'])
    for q in qs:
        th = q['threshold']
        if th and not placeholder(th) and RATIO_RE.search(unicodedata.normalize('NFKC', th)) \
                and blank_cell(q['denominator']):
            add('Z-DENOM', 'hard', q['id'], 'ratio 门槛 “%s” with an empty or placeholder 分母 (name, base, @anchor; '
                'say whether new issuance enters it)' % th, q['line'])
        miss = [lab for lab, key in (('门槛', 'threshold'), ('窗口', 'window'), ('删去后会答错什么', 'misread'))
                if blank_cell(q[key])]
        if miss:
            add('Z-Q', 'hard', q['id'], '%s empty, a placeholder or a bare 会/是/无' % '、'.join(miss), q['line'])
        aa = q.get('answered_at')                                   # 1.3.0: 答于 names the one 写全 node (O10)
        named = ID_TOKEN_RE.findall(aa or '')
        if blank_cell(aa):
            add('Z-Q', 'hard', q['id'], '答于 missing: add ｜答于：<node>, the one node where its answer and 必带判据 '
                'are written in full (O10); the lead answers it in words, so re-plan N0\'s 段 rows and 展开 by O76',
                q['line'])
        elif not named or named[0] not in nodes:
            add('Z-Q', 'hard', q['id'], '答于 “%s” names no node with a block' % aa, q['line'])
        elif named[0] == 'N0':                                      # 1.3.1: the criteria never go back to the lead
            add('Z-Q', 'hard', q['id'], '答于 names N0: name the node below N0 whose body writes the answer and '
                '必带判据 in full (O10); the lead answers it in words', q['line'])
        elif heading_only(nodes[named[0]]):                         # 1.3.1: a heading-only node publishes no body
            add('Z-Q', 'hard', q['id'], '答于 %s is heading-only (展开 says 不设开头段): name a node whose body is '
                'written (O10)' % named[0], q['line'])
        if len(named) > 1:                                          # 1.3.1: pack_node reads the first id only
            add('Z-Q?', 'warn', q['id'], '答于 names %d nodes (%s): only %s gets the full criteria; name one node'
                % (len(named), '、'.join(named), named[0]), q['line'])

    # (c) Z-SHARE: every node with children has a 分担 row that clears the three cells and maps its children
    for nd, f in nodes.items():
        kids, s = f['children'], f['share']
        if not kids:
            for why in leaf_share_findings(nd, f):                  # 1.6.0
                add_new('Z-SHARE', nd, nd, why, f['line'])
            continue
        if s is None:
            add('Z-SHARE', 'hard', nd, 'node with children %s has no 分担 row' % '、'.join(kids), f['line'])
            continue
        bad = share_cells_bad(s)
        if bad:
            add('Z-SHARE', 'hard', nd, SHARE_CELLS_WHY + '; '.join(bad), f['line'])
        named = []
        for it in s['items']:
            if it['child'] not in kids:
                add('Z-SHARE', 'hard', nd, '分担 item “%s”→%s names no child of %s (children: %s)'
                    % (it['element'] or '', it['child'], nd, '、'.join(kids)), f['line'])
                continue
            if not it['element'] or placeholder(it['element']):
                add('Z-SHARE', 'hard', nd, '分担 item →%s has an empty or placeholder element' % it['child'], f['line'])
            named.append(it['child'])
        lost = [k for k in kids if k not in named]
        if lost:
            add('Z-SHARE', 'hard', nd, 'children %s carry no 分担 item' % '、'.join(lost), f['line'])

    # (d) Z-EDGE: the edge table (one sorted key, one ruling) and causal 接前
    for e in edges:
        where, ends = e['id'] or 'row', e['ends']
        if len(set(ends)) != 2:
            add('Z-EDGE', 'hard', where, '端点 must name two different node ids (read: %s)'
                % ('、'.join(ends) or 'none'), e['line'])
        else:
            unk = [x for x in ends if x not in nodes]
            if unk:
                add('Z-EDGE', 'hard', where, 'endpoint %s has no node block' % '、'.join(unk), e['line'])
        ev = (e['evidence'] or '').strip()
        if e['status'] is None:
            add('Z-EDGE', 'hard', where, 'no status: 状态 reads “%s”, needs 已定／待据／不成立' % (e['status_raw'] or ''),
                e['line'])
        elif e['status'] == '已定' and (not ev or placeholder(ev)):
            add('Z-EDGE', 'hard', where, '已定 with an empty or placeholder 连接句凭据', e['line'])
        elif e['status'] == '已定' and causal_word(e['relation']) and '@' not in ev:
            add('Z-EDGE', 'hard', where, '已定 causal/dependency edge (%s) whose 凭据 has no @ anchor: quote one source '
                'sentence linking both ends (an inference that states no cause, funding source or dependency: the anchor of each premise), or seal it 待据' % causal_word(e['relation']), e['line'])
    for c in d['edge_conflicts']:
        rows = [e for e in edges if e['key'] == c['key']]
        pairs = '、'.join('%s %s' % (i, s or '(no status)') for i, s in zip(c['ids'], c['statuses']))
        if len(set(s for s in c['statuses'] if s)) > 1:
            add('Z-EDGE', 'hard', c['key'], '%s on one sorted key with conflicting status: refused; rule the pair once '
                'side by side, sealed 待据 until one linking sentence' % pairs, rows[1]['line'])
        else:
            add('Z-EDGE?', 'warn', c['key'], '%s on one sorted key: review side by side (merge, keep distinct relation '
                'classes, or rule)' % pairs, rows[1]['line'])
    for nd, f in nodes.items():
        follows = [(nd, f['follows'])] + [('%s 段%s' % (nd, '' if p['k'] is None else p['k']), p['follows'])
                                          for p in f['paras']]
        for where, t in follows:
            if t and not placeholder(t) and causal_word(t) and '@' not in t:
                add('Z-EDGE', 'hard', where, '接前 names a causal relation (%s) with no @ anchor: paste the linking '
                    'sentence (凭：@原件锚点; an inference that states no cause, funding source or dependency: each premise’s anchor) or seal it 待据' % causal_word(t), f['line'])

    # (e) Z-FACT: one owner (写全, or 入注 since 1.9.0) per fact anchor, every 回指 points at one, every 入注 names its
    # destination; Z-QUOTE: 消歧 quotes verbatim in the source
    def fkey(x):
        return x['id'] or x['anchor']

    def appendix_missing(dest):  # 1.10.1: an appendix destination needs its node (heading or 〔标题〕: 附录 + the name)
        m = re.search(r'附录[·・\s]*([^（）()｜]*)', dest or '')
        if not m:
            return False
        name = seat_norm(m.group(1))
        return not any('附录' in h and name in h for h in
                       (seat_norm((g.get('heading') or '') + (g.get('title') or '')) for g in nodes.values()))
    owners, noted = {}, set()
    for nd, f in nodes.items():
        for x in f['facts']:
            if x['mode'] in ('写全', '入注') and x['anchor'] and not placeholder(x['anchor']):
                own = owners.setdefault(fkey(x), [])
                if nd not in own:
                    own.append(nd)
                if x['mode'] == '入注':
                    noted.add(fkey(x))
                    if appendix_missing(x['note']):
                        if nd in own and not any(y['mode'] == '写全' and fkey(y) == fkey(x) for y in f['facts']):
                            own.remove(nd)
                        add('Z-FACT?', 'warn', nd, '入注 %s names %s, but the tree has no such appendix node: it owns '
                            'nothing until that node exists (O51)' % (fkey(x), x['note']), f['line'])
                    if not NOTE_DEST_RE.search(x['note'] or ''):
                        add('Z-FACT', 'hard', nd, '入注 %s names no destination: add （图N注）, （表m注） or （附录·口径与注解）'
                            % fkey(x), f['line'])
    for key, own in owners.items():
        if len(own) > 1:
            add('Z-FACT', 'hard', key, '%s in %s: one owner per fact anchor, the others 回指 it'
                % ('owned (写全 or 入注)' if key in noted else 'written in full (写全)', '、'.join(own)),
                nodes[own[1]]['line'])
    for nd, f in nodes.items():
        for x in f['facts']:
            if x['mode'] != '回指' or not x['anchor'] or placeholder(x['anchor']):
                continue
            own, named = owners.get(fkey(x)), ID_TOKEN_RE.findall(x['note'] or '')
            if not own:
                add('Z-FACT', 'hard', nd, '回指 %s: the anchor is written in full (写全) or noted (入注) in no node'
                    % fkey(x), f['line'])
            elif named and named[0] not in own:
                add('Z-FACT', 'hard', nd, '回指 %s names 写全处%s, but %s writes it in full'
                    % (fkey(x), named[0], '、'.join(own)), f['line'])
    quotes = [(nd, f, m) for nd, f in nodes.items() for m in f['disambig']
              if m['quote'] and not m['none'] and not placeholder(m['raw'])]
    if sources is None:
        if quotes:
            add('Z-QUOTE-SKIP', 'skip', '-', '%d 消歧 quote(s) not checked against the sources (pass --sources '
                'NAME=PATH)' % len(quotes))
    else:
        doc_of = {}
        for f in nodes.values():
            for x in f['facts']:
                if x['id'] and x['doc']:
                    doc_of.setdefault(x['id'], x['doc'])
        for nd, f, m in quotes:
            a = parse_anchor(m['anchor'] or '')
            doc = a['doc'] or doc_of.get(a['id'])
            if not doc:
                add('Z-QUOTE', 'hard', nd, '消歧 quote “%s”: its anchor “%s” names no source document'
                    % (m['quote'], m['anchor'] or ''), f['line'])
            elif doc not in sources:
                add('Z-QUOTE', 'hard', nd, '消歧 quote “%s”: source %s not given in --sources' % (m['quote'], doc),
                    f['line'])
            elif ws_norm(m['quote']) not in ws_norm(sources[doc]):
                add('Z-QUOTE', 'hard', nd, '消歧 quote “%s” is not a verbatim substring of %s (whitespace-normalised)'
                    % (m['quote'], doc), f['line'])

    # (f) Z-PARA: a heavy node (>5 写全 facts, or any 算式) needs 段k rows; a 段 row cites <=5 facts; Z-SIGN warning
    blocks = index(node_blocks(text))
    for nd, f in nodes.items():
        full = [x for x in f['facts'] if x['mode'] == '写全']
        why = (['%d 写全 facts' % len(full)] if len(full) > 5 else []) + (
            ['%d 算式 row(s)' % len(f['derivations'])] if f['derivations'] else [])
        ks = top_paras(f)                                            # 1.6.2: 段0 opens and 段k.j serves its 段k, neither is a plan
        waiver = any(p['no_split'] for p in f['paras'])
        if why and not ks:
            add('Z-PARA', 'hard', nd, 'heavy node (%s) %s: list 段1…段k rows (<=5 facts each)'
                % ('、'.join(why), 'claims 段：不拆, which only a light node may' if waiver else 'has no 段k row'),
                f['line'])
        elif nd == 'N0' and len(trunk_parts(nodes)) >= 3 and not ks:  # 1.3.0: the lead over 3+ parts (O76)
            add('Z-PARA', 'hard', nd, 'N0 over %d parts %s: plan the lead in 段1…段k rows from its own slots, each '
                'row one judgment and its relation, never one per part, account or Q (O76)'
                % (len(trunk_parts(nodes)), 'claims 段：不拆, which the lead over three or more parts may not'
                   if waiver else 'has no 段k row'), f['line'])
        if nd == 'N0' and len(trunk_parts(nodes)) >= 3:              # 1.4.0: the lead names its pattern(s)
            for code, sev, why, line in pattern_findings(f, len(trunk_parts(nodes)), patterns):
                add(code, sev, 'N0 排法', why, line)
        for why in para_plan_faults(blocks[nd][1], f['paras']):      # 1.6.1
            add_new('Z-PARA', nd, nd, why, f['line'])
        for where, why in para_layer_findings(nd, f):                # 1.6.0
            add_new('Z-PARA', nd, where, why, f['line'])
        for p in f['paras']:
            if p['k'] is not None and len(p['facts']) > 5:
                add('Z-PARA', 'hard', '%s 段%s' % (nd, p['k']), '段 row cites %d facts (at most 5)' % len(p['facts']),
                    f['line'])
        for dv in f['derivations']:
            if not dv['signed']:
                add('Z-SIGN', 'warn', nd, '算式 %s is unsigned (签认: %s): a leaf may not use its numbers'
                    % (dv['metric'] or dv['expr'] or '', dv['signer'] or 'none'), dv['line'])

    # (f2) the paragraph layer, warnings (1.6.0)
    for nd, f in nodes.items():
        tops = top_paras(f)
        rest = tops[1:]
        if len(tops) >= 3 and all(WEAK_REL_RE.match(p['follows'] or '') for p in rest):    # 1.6.1: three rows in all
            add('Z-SHARE?', 'warn', nd, '%d rows after the first all join by 承接, 并列·附加 or 承段0: nothing says what each does '
                'for the 主旨; name the real relation or move what only serves another row one level down' % len(rest), f['line'])
        if len(tops) > 5 and not any((p['depth'] or 0) >= 2 for p in f['paras']):
            add('Z-DEPTH?', 'warn', nd, '%d rows side by side and none below another: which of them only serve a '
                'neighbour (段k.j)?' % len(tops), f['line'])

    # (g) Z-LEAD? (1.3.0, warnings only, no threshold): the N0 plan reads as the parts' digest (O76, O84)
    for k, why in lead_findings(nodes, owners):
        add('Z-LEAD?', 'warn', k, why, nodes['N0']['line'] if 'N0' in nodes else None)

    # (h) outline working words (1.7.0, upgrade P4; warnings only, exit code unchanged): Z-PARAQ?, Z-WORD?, Z-FIGNAME?
    for code, where, why, line in work_findings(text, nodes):
        add(code, 'warn', where, why, line)

    # (i) seats (1.10.0, fractal-layer panel D2, D4, D5; warnings only, exit code unchanged): Z-SEAT?, Z-FENCE?, Z-OPEN?
    roots = {k for k, v in nodes.items() if auxiliary_seat(v)}
    auxiliary = {k for k in nodes if any(k == root or k.startswith(root + '.') for root in roots)}
    for nd, f in nodes.items():
        row_lines = {p['id']: f['line'] + i for i, p in para_rows(blocks[nd][1])}
        for code, where, why in seat_findings(nd, f, auxiliary):
            row = re.search(r' 段([0-9.]+)$', where)
            add(code, 'warn', where, why, row_lines.get(row.group(1), f['line']) if row else f['line'])
    return out


# 1.3.1: a top-level part headed 附录, 出处, 参考文献 or 参考资料 (after a node id and any 第k章 / k、 numbering) hangs
# off the trunk and is no link of the lead's map.  The one test for Z-PARA's N0 part count, Z-LEAD?, pack_node's part
# map and voice_check's 部 (both import it from here).
PART_SKIP_RE = re.compile(r'^\s*(?:N\d+(?:\.\d+)*\s*[：:]?\s*)?'
                          r'(?:第?\s*[\d一二三四五六七八九十]+\s*(?:章|部分|部)?\s*[、.．:：]?\s*)?'
                          r'(?:附录|出处|参考文献|参考资料)')
HEADING_ONLY_MARKS = ('不设开头段',)   # inline_common heading_only_marks default: the node publishes its heading only
# 1.3.1: retired lead wording (the old template line and E3b): answer every Q in the lead, the metric whitelist, one
# sentence or a digest per account / chapter / part.  Kept narrow; a match right after a negation is skipped.
RETIRED_LEAD_RE = re.compile(r'答齐|度量值至多|白名单外[^｜；。，]{0,4}度量值|(?:每|一|逐)本?(?:账|章|部分?)一句'
                             r'|(?:各|逐|每)本?(?:账|章|部分?)[^｜；。，（(]{0,6}摘要')
RETIRED_NEG_RE = re.compile(r'(?:不|禁|勿|非|避免|不要|不得)[^｜；。，]{0,3}$')


def pattern_findings(n0, n_parts, patterns=None):
    """[(code, sev, why, line)] on N0's 排法 line (1.4.0, Z-PARA's N0 branch over n_parts >= 3 trunk parts): none, or
    one naming no P<n> before its reason (a <…> placeholder included), is hard; a P<n> with no '## P<n> ' section in
    the menu is hard; a missing menu is Z-PARA-SKIP.  1.4.1, Z-LEAD? warnings after those: no reason, more than two
    patterns, two entrance patterns (entry_patterns: the menu's 入口类 list)."""
    pt = n0.get('pattern')
    if not pt or not pt['ids']:
        return [('Z-PARA', 'hard', 'N0 over %d parts %s: pick one lead pattern, or two, from the menu (%s) and write '
                 '“- 排法：P<n>（理由：…）” before 段1 (O76)'
                 % (n_parts, 'has no 排法 line' if not pt else '排法 “%s” names no P<n>%s' % (
                     pt['raw'], ' (a <…> placeholder is no choice)' if PATTERN_HOLDER_RE.search(pt['raw']) else
                     ' before its reason (a P<n> in the reason or a note is never taken)'),
                    os.path.basename(patterns or LEAD_PATTERNS)), pt['line'] if pt else n0.get('line'))]
    ids, warn = pt['ids'], []
    if pt.get('late'):
        warn.append(('Z-LEAD?', 'warn', '排法 writes %s after the reason: it is not read; put every pattern before one '
                     'reason, “P<n>＋P<m>（理由：…）” (O76)' % '、'.join(pt['late']), pt.get('line')))
    if not pt.get('reason'):
        warn.append(('Z-LEAD?', 'warn', '排法 %s gives no reason: add “（理由：<the Fit condition this question meets>）” (O76)'
                     % '＋'.join(ids), pt['line']))
    if len(ids) > 2:
        warn.append(('Z-LEAD?', 'warn', '排法 names %d patterns (%s): at most two, a main and a secondary (%s, 选择与混用)'
                     % (len(ids), '＋'.join(ids), os.path.basename(patterns or LEAD_PATTERNS)), pt['line']))
    path, menu = read_lead_patterns(patterns)
    if menu is None:
        return [('Z-PARA-SKIP', 'skip', 'lead-pattern menu %s not found: 排法 %s not checked' % (path, '＋'.join(ids)),
                 pt['line'])] + warn
    bad = [x for x in ids if x not in menu['patterns']]
    hard = [('Z-PARA', 'hard', '排法 %s %s no “## P<n> ” section of %s (it has %s): name a pattern the menu holds'
             % ('、'.join(bad), 'is' if len(bad) == 1 else 'are', os.path.basename(path),
                '、'.join(sorted(menu['patterns'], key=lambda x: int(x[1:]))) or 'none'), pt['line'])] if bad else []
    ent = [x for x in ids if x in entry_patterns(menu)]
    if len(ent) >= 2:
        warn.append(('Z-LEAD?', 'warn', '排法 combines entrance patterns %s: each sets paragraph 1 and where the answer '
                     'lands; keep one entrance pattern as main, a shape pattern as secondary (%s, 选择与混用)'
                     % ('＋'.join(ent), os.path.basename(path)), pt['line']))
    return hard + warn


def side_part(f):
    """True when a top-level node block (fields dict: heading, title) is headed 附录/出处/参考文献/参考资料."""
    return any(PART_SKIP_RE.match(x or '') for x in ((f or {}).get('heading'), (f or {}).get('title')))


def trunk_parts(nodes):
    """N0's children less the 附录/出处/参考 parts (side_part), in order; [] without N0."""
    return [k for k in ((nodes.get('N0') or {}).get('children') or []) if not side_part(nodes.get(k))]


def heading_only(f):
    """True when a node with children carries a heading-only mark (不设开头段) in its 展开 line."""
    return bool((f or {}).get('children')) and any(m in ((f or {}).get('expand') or '') for m in HEADING_ONLY_MARKS)


def retired_lead_words(text):
    """The retired lead phrases in TEXT (RETIRED_LEAD_RE), each once, skipping a match right after a negation."""
    out = []
    for m in RETIRED_LEAD_RE.finditer(text or ''):
        if not RETIRED_NEG_RE.search(text[:m.start()]) and m.group(0) not in out:
            out.append(m.group(0))
    return out


def _part(nd):
    return 'N' + nd[1:].split('.')[0]


def lead_findings(nodes, owners):
    """[(where, why)] of the Z-LEAD? clues on N0 (1.3.0; O76, O84): two or more 段k rows whose cited facts each sit
    in one top-level part; a top-level part (appendix and 出处 parts aside) that no 段k row names (id, 〔标题〕 or
    heading text, 第k章/第k部分) or cites; a 判断 holding a ；-list.  A fact's part is its 写全处N… note, else the
    node that writes it in full (owners).  Rows are read only when N0 has 段k rows."""
    n0, out = nodes.get('N0'), []
    if not n0:
        return out
    kids = trunk_parts(nodes)                                       # 1.3.1: 附录/出处/参考 parts aside
    rows = [p for p in n0['paras'] if p['k'] is not None]
    single = []
    for p in rows:
        parts = set()
        for piece in p['facts']:
            if placeholder(piece):
                continue
            m = re.match(r'([^\s（(＝=]*)\s*(.*)$', piece.strip().strip('`'), re.S)
            anc, note = m.group(1), m.group(2)
            d = parse_anchor(anc)
            named = [x for x in ID_TOKEN_RE.findall(note) if x != 'N0']
            if named:
                parts.add(_part(named[0]))
            else:
                parts |= {_part(o) for o in owners.get(d['id'] or d['anchor'], []) + owners.get(piece.strip(), [])
                          if o != 'N0'}
        p['_parts'] = parts
        if len(parts) == 1:
            single.append(p)
    if len(single) >= 2:
        out.append(('N0 段' + '、段'.join(str(p['k']) for p in single),
                    '%d 段 rows whose cited facts each sit in one part (%s): a row per part reads as the parts\' digest; '
                    'rows carry the lead\'s own judgments (O76)' % (len(single), '、'.join(
                        '段%s→%s' % (p['k'], next(iter(p['_parts']))) for p in single))))
    if rows:
        lost = []
        for i, kid in enumerate(kids, 1):
            f = nodes.get(kid) or {}
            head = re.sub(r'^\s*' + re.escape(kid) + r'\s*[：:]?\s*', '', f.get('heading') or '')
            keys = [x for x in (head.strip(), heading_core(f.get('heading') or '').strip(),
                                (f.get('title') or '').strip().strip('《》')) if len(x) >= 2]
            hit = False
            for p in rows:
                t = p['raw']
                ids = [x for x in ID_TOKEN_RE.findall(t) if x != 'N0']
                if (kid in p.get('_parts', ()) or any(_part(x) == kid for x in ids) or any(x in t for x in keys)
                        or re.search(r'第\s*%d\s*(?:章|部分|部)' % i, t)):
                    hit = True
                    break
            if not hit:
                lost.append(kid)
        if lost:
            out.append(('N0', 'part %s named or cited by no N0 段 row: the lead\'s map leaves it out (O76: the link '
                              'each part carries)' % '、'.join(lost)))
    j = (n0['gist'] or {}).get('judgment') or ''
    if '；' in j and not placeholder(j):
        out.append(('N0 判断', 'N0 判断 holds a ；-list (%d items): one proposition, not an inventory (O76, O07)'
                    % (j.count('；') + 1)))
    for where, t in [('N0 展开', n0.get('expand') or '')] + [  # 1.3.1: an outline from before the lead-as-map rules
            ('N0 段%s' % ('' if p['k'] is None else p['k']), p['raw']) for p in n0['paras']]:
        hits = retired_lead_words(t)
        if hits:
            out.append((where, '%s holds retired lead wording %s: the lead answers each Q in words and maps the '
                               'parts; re-plan N0\'s 段 rows and 展开 by O76' % (where, quoted(hits))))
    return out


# ------------------------------------------------------------------ outline working words (1.7.0, upgrade P4)
# Words the outline organises itself with (问题卡 Q-ids, 第N问, 根判断, 主判断) leak into prose when they sit in a slot
# the writer copies: 主旨 判断/因/限, a 段 row's claim, an M row's 用： wording.  check-0to1 warns, never refuses (Z-PARAQ?,
# Z-FIGNAME?, Z-WORD?).  The prose side: voice_check imports H1_WORK_WORDS (工作词待处置 review rows since voice_check
# 4.12, 1.8.0 here); inline_common.DEFAULT_LABELS keeps a twin
# (keep the two in step).  A word inside a term the name table publishes (本篇写法) is exempt on both sides.
# 留表 is left out: in credit drafts it is a finance term (kept on balance sheet), all 23 false positives of the
# P4 replay; the outline's 留表 fact mode stays in FACT_MODE_RE.
H1_WORK_WORDS = (('根判断', r'(?<!压)根判断'), ('主判断', r'(?:(?<=[作列视成]为)|(?<![自为]))主判断'),
                 ('开篇第N问', r'开篇第[一二三四五六七八九十两0-9０-９]+问'), ('问题卡', r'问题卡(?![在住着了死壳])'),
                 ('写全处', r'写全处'), ('回指', r'(?<!来)回指(?![令引标数南导挥示定])'),
                 ('段行', r'(?<![阶手])段行(?![情为使驶权业文动进走程军])'),
                 ('限栏', r'限栏'), ('摘要层', r'摘要层'), ('旧稿', r'旧稿'))
H1_WORK_RE = re.compile('|'.join('(?:%s)' % p for _, p in H1_WORK_WORDS))
WORK_WORD_RE = re.compile(r'(?:开篇)?第[一二三四五六七八九十两0-9]+问|(?<!压)根判断|(?:(?<=[作列视成]为)|(?<![自为]))主判断')    # read on NFKC text
Q_TOKEN_RE = re.compile(r'(?<![A-Za-z0-9])Q[0-9]+(?![0-9])')
Q_LIST = r'Q[0-9]+(?:\s*(?:[、,/和与及]|[–—\-~至到]|\.{2,3})\s*Q?[0-9]+)*'           # NFKC: … reads ...
Q_POINTER_RE = re.compile(r'(?:答|见)\s*(?:问题卡\s*)?' + Q_LIST)                 # 答Q1、答 Q1–Q3、见问题卡Q2: a pointer
Q_ANSWER_RE = re.compile(r'答\s*(?:问题卡\s*)?(' + Q_LIST + ')')
QUARTER_BEFORE_RE = re.compile(r'(?:[0-9]|FY|年|财年|季度)\s*$')                     # 2026Q3, FY27 Q1: a quarter
QUARTER_AFTER_RE = re.compile(r'^\s*(?:[–—\-~至到]\s*Q?[0-9]+\s*)?(?:季|财|单季|末|业绩)')
Q_CUE_BEFORE_RE = re.compile(r'(?:按|依|照|问题卡|开篇)\s*$')                      # a bare Qk is a question only next to
Q_CUE_AFTER_RE = re.compile(r'^[^|;。]{0,6}?(?:门槛|判据|答|问|改判|分母|窗口)')     # a cue (Q4指引, Q3 10-Q are quarters)
WORK_NEG_RE = re.compile(r'(?:不写|禁写|不用|勿用|不出现|不提|不说)[^|;。,]{0,4}$')
REVERSAL_RE = re.compile(r'改判')
WHOLE_PIECE_RE = re.compile(r'全篇|全文|根判断|总判断')
PLAN_SEG_RE = re.compile(r'第\s*[0-9一二三四五六七八九十]+\s*段|末段|首段')            # an older outline's plan in 展开
FIG_NAME_SKIP_RE = re.compile(r'(?:报表|负债表|利润表|损益表|流量表|头寸表|时间表|日程表|占表|出表|入表|缩表|扩表|收表|并表'
                              r'|意图|企图|试图|蓝图|版图|地图|构图|力图)$')   # a statement or a verb, not a coined figure name
FIG_HEAD_RE = re.compile(r'^(#{1,6})\s+.*(?:配图|图表)')
FIG_LINE_RE = re.compile(FIELD_RE + r'(?:\*\*)?(?:图表|配图|图|表)(?:\*\*)?\s*[：:]')
FIG_CELL_RE = re.compile(r'图表[：:][^｜]*')


def published_terms(text):
    """1.7.0: the terms of the name table's 本篇写法 column (its 名字 column when it has none); [] without a name table.
    A working word inside one of them is the published wording and is never flagged (check-0to1, voice_check H1)."""
    try:
        head, _, rows, _ = name_table(text)
    except SliceError:
        return []
    h = cells(head)
    k = next((i for i, c in enumerate(h) if '本篇写法' in c), None)
    k = next(i for i, c in enumerate(h) if '名字' in c) if k is None else k
    out = []
    for r in rows:
        c = cells(r)
        if k < len(c):
            out += [unicodedata.normalize('NFKC', t) for t in terms(c[k])]
    return list(dict.fromkeys(out))


def exempt_at(text, start, end, exempt):
    """True when text[start:end] lies inside an occurrence of an exempt term."""
    for w in exempt or ():
        for m in re.finditer(re.escape(w), text):
            if m.start() <= start and end <= m.end():
                return True
    return False


def work_words(text, exempt=(), n_questions=None):
    """1.7.0: the working words of one prose slot, each once, in order (read on NFKC text): 第N问 and 开篇第N问, 根判断,
    主判断 (not 自主判断), and a Q-id that is no 答/见 pointer and no quarter (2026Q3, FY27 Q1, Q3季报), stands next to a
    question cue (按Q2, 开篇Q2, Q2 门槛, Q2就改答) and, when n_questions is given, names a card question; a hit right after
    不写/禁写/不用… or inside an exempt term is dropped."""
    t = unicodedata.normalize('NFKC', text or '')
    hits = list(WORK_WORD_RE.finditer(t))
    spans = [m.span() for m in Q_POINTER_RE.finditer(t)]
    for m in Q_TOKEN_RE.finditer(t):
        if any(s <= m.start() and m.end() <= e for s, e in spans):
            continue
        if QUARTER_BEFORE_RE.search(t[:m.start()]) or QUARTER_AFTER_RE.match(t[m.end():]):
            continue
        if not (Q_CUE_BEFORE_RE.search(t[:m.start()]) or Q_CUE_AFTER_RE.match(t[m.end():])):
            continue
        if n_questions is not None and int(m.group(0)[1:]) > n_questions:
            continue
        hits.append(m)
    out = []
    for m in sorted(hits, key=lambda x: x.start()):
        if WORK_NEG_RE.search(t[:m.start()].rstrip('“"「『‘\'')) or exempt_at(t, m.start(), m.end(), exempt):
            continue
        if m.group(0) not in out:
            out.append(m.group(0))
    return out


NO_PUBLISHED = 'no published form: say it in plain words'


def outline_work_words(text):
    """1.8.0 (user ruling 2026-12-05: instruct before writing): the working words that occur anywhere in this outline,
    for the writer's packet (pack_node block 5) and `work-words` -> [(word, published)], each word once: the
    H1_WORK_WORDS forms in table order, then 第N问 / 开篇第N问 forms, then question ids (Q1 …) by number, each group in
    order of first occurrence.  Read on NFKC text, line by line; a Q-id counts as work_words reads it (next to a
    question cue, no quarter, no 答/见 pointer, within the card's questions); a hit inside a term the name table
    publishes (本篇写法) does not count.  published: the 本篇写法 cell (asides kept; the 名字 cell when the table has no
    本篇写法 column) of the first name-table row that names the word or bans it (a 名字 or 不许用 term equal to it,
    spaces dropped), else None.  A cell that only mentions the word publishes nothing for it (corpus replay: the
    本篇写法 prose "所指回指N0", the ban "与旧稿读数拼接")."""
    t = unicodedata.normalize('NFKC', text or '')
    exempt = published_terms(text)
    try:
        nq = len(tree_head(text)['card']['questions']) or None
    except SliceError:
        nq = None
    rank = [re.compile(p) for _, p in H1_WORK_WORDS]
    found = {}                                          # word -> (group, sub-rank, first position)
    pos = 0
    for line in t.split('\n'):
        for m in H1_WORK_RE.finditer(line):
            w = m.group(0)
            if w not in found and not exempt_at(line, m.start(), m.end(), exempt):
                found[w] = (0, next((i for i, rx in enumerate(rank) if rx.fullmatch(w)), len(rank)), pos + m.start())
        for w in work_words(line, exempt, nq):
            if w not in found:
                if Q_TOKEN_RE.fullmatch(w):
                    found[w] = (2, int(w[1:]), 0)
                else:
                    found[w] = (1, 0, pos + max(line.find(w), 0))
        pos += len(line) + 1
    words = sorted(found, key=lambda w: found[w])
    pub = {}
    try:
        head, _, rows, _ = name_table(text)
    except SliceError:
        rows = []
    if rows:
        h = cells(head)
        ni = next(i for i, c in enumerate(h) if '名字' in c)
        wi = next((i for i, c in enumerate(h) if '本篇写法' in c), None)
        fi = next(i for i, c in enumerate(h) if '不许用' in c)
        pc = ni if wi is None else wi
        for r in rows:
            c = cells(r)
            ts = {re.sub(r'\s', '', unicodedata.normalize('NFKC', y)) for i in (ni, fi) if i < len(c) for y in terms(c[i])}
            cell = c[pc].strip() if pc < len(c) else ''
            if not terms(cell):
                continue
            for w in words:
                if w not in pub and w in ts:
                    pub[w] = cell  # whole cell: a cut could drop a limit the outliner wrote (review R1, 2026-12-05)
    return [(w, pub.get(w)) for w in words]


def work_words_line(items):
    """1.8.0: the one block 5 line pack_node writes from outline_work_words (None when the list is empty)."""
    if not items:
        return None
    got = [(w, p) for w, p in items if p]
    bare = [w for w, p in items if not p]
    tail = []
    if got:
        tail.append(', '.join('%s → “%s”' % (w, p) for w, p in got))
    if bare:
        tail.append(('no published form for %s: say each in plain words (what the question or judgment is)'
                     % '、'.join(bare)) if got else 'no published form: say each in plain words (what the question or '
                    'judgment is)')
    return ('- Outline working words, never in the body: %s; write instead: %s.'
            % ('、'.join(w for w, _ in items), '; '.join(tail)))


def answered_qs(text):
    """1.7.0: the Q numbers one paragraph row says it answers, sorted: 答Q1, 答 Q1、Q3, 答Q1–Q3 or 答Q1…Q4 read as a range
    (every Q in it), 答问题卡Q2; a 见 pointer answers nothing.  Only Q-ids count: '四问的答案' may name a text's own four questions."""
    t = unicodedata.normalize('NFKC', text or '')
    got = set()
    for m in Q_ANSWER_RE.finditer(t):
        prev = None
        for sep, n in re.findall(r'([–—\-~至到]|\.{2,3})?\s*Q?([0-9]+)', m.group(1)):
            n = int(n)
            if sep and prev is not None and prev < n <= prev + 9:
                got.update(range(prev + 1, n + 1))
            else:
                got.add(n)
            prev = n
    return sorted(got)


def plan_segments(expand):
    """1.7.0: an older outline's paragraph plan inside 展开 ('第1段答 Q1–Q3…｜第2段表1…｜末段答 Q4…'): [(label, text)],
    one per 第k段 / 末段 / 首段, running to the next one or the end of its ｜ cell."""
    out = []
    for cell in split_cells(expand or ''):
        ms = list(PLAN_SEG_RE.finditer(cell))
        for i, m in enumerate(ms):
            out.append((re.sub(r'\s', '', m.group(0)), cell[m.start():ms[i + 1].start() if i + 1 < len(ms) else len(cell)]))
    return out


def row_lines(block_lines, first_line):
    """1.7.0: {field name: [file line, …]} of a node block's top-level rows in order, as living_fields reads them
    (index k of 'para' is paras[k], of '消歧' is disambig[k])."""
    got = {}
    for at, t in top_entries(block_lines, first_line):
        for name, rx in LIVING_RES:
            if rx.match(t):
                got.setdefault(name, []).append(at)
                break
    return got


def figure_list_text(text):
    """1.7.0: the outline's figure/table list: every section outside the node blocks headed 配图 or 图表 (to the next
    heading of its level or higher), every node line 图表：/配图：/图：/表：, and every 图表：… cell of a node line."""
    lines = text.split('\n')
    mask = outside_mask(lines)
    out, k = [], 0
    while k < len(lines):
        m = FIG_HEAD_RE.match(lines[k]) if mask[k] else None
        if not m:
            if not mask[k]:
                if FIG_LINE_RE.match(lines[k]):
                    out.append(lines[k])
                else:
                    out += FIG_CELL_RE.findall(lines[k])
            k += 1
            continue
        lvl, j = len(m.group(1)), k + 1
        while j < len(lines) and not re.match(r'^#{1,%d}\s' % lvl, lines[j]) and not NODE_RE.match(lines[j]):
            j += 1
        out += lines[k:j]
        k = j
    return '\n'.join(out)


def work_findings(text, nodes):
    """1.7.0 (FICCVoice upgrade P4), warnings only, in document order -> [(code, where, why, line)]:
    Z-PARAQ? a 段 row (or, in an older outline, a 第k段/末段 plan inside 展开) that answers two or more opening questions,
    or carries both 答Qk and the whole-piece reversal condition (改判 in N0, or next to 全篇/全文/根判断/总判断).
    Z-FIGNAME? a name-table name (名字 column, 3 characters or more, statement and verb endings such as 资产负债表 or
    蓝图 skipped) ending in 表 or 图 that the figure/table list never names; a source's own table the piece cites
    by name (BofA当日表) warns too, and the outliner keeps it with a reason (review RV13/R5: no blanket limit).
    Z-WORD? a working word (work_words) in 主旨 判断/因/限, a 段 row's claim or an M row's 用： wording."""
    out = []
    exempt = published_terms(text)
    nq = len(tree_head(text)['card']['questions']) or None
    at = {}
    for nd, _, lines, first in node_blocks_at(text):
        at.setdefault(nd, row_lines(lines, first))
    for nd, f in nodes.items():
        rl = at.get(nd, {})
        pl, dl = rl.get('para') or [], rl.get('消歧') or []
        rows = [('%s 段%s' % (nd, '' if p['k'] is None else p['k']), p['raw'] or '', pl[i] if i < len(pl) else f['line'])
                for i, p in enumerate(f['paras'])]
        rows += [('%s 展开 %s' % (nd, lab), seg, (rl.get('展开') or [f['line']])[0]) for lab, seg in plan_segments(f['expand'])]
        for where, raw, line in rows:
            qs = answered_qs(raw)
            if len(qs) >= 2:
                out.append(('Z-PARAQ?', where, '%s answers %s: one paragraph answers one opening question; split the row '
                            '(S24 #16)' % (where, '、'.join('Q%d' % q for q in qs)), line))
            elif qs and REVERSAL_RE.search(raw) and (nd == 'N0' or WHOLE_PIECE_RE.search(raw)):
                out.append(('Z-PARAQ?', where, '%s carries 答Q%d and the whole-piece reversal condition (改判): the '
                            'writer opens on Q%d and folds the reversal into it; give the reversal its own row (S24 #16)'
                            % (where, qs[0], qs[0]), line))
        g = f['gist']
        for slot, key in (('判断', 'judgment'), ('因', 'cause'), ('限', 'limit')):
            hits = work_words(g[key], exempt, nq) if g[key] and not placeholder(g[key]) else []
            if hits:
                out.append(('Z-WORD?', nd, '主旨 %s carries the working word %s: it is written into prose as is; say '
                            'what the question or judgment is (S24 #7)' % (slot, quoted(hits)),
                            (rl.get('gist') or [f['line']])[0]))
        for i, p in enumerate(f['paras']):
            hits = work_words(p['claim'], exempt, nq) if p['claim'] and not placeholder(p['claim']) else []
            if hits:
                line = pl[i] if i < len(pl) else f['line']
                out.append(('Z-WORD?', '%s 段%s' % (nd, '' if p['k'] is None else p['k']), '段 claim carries the '
                            'working word %s: the writer copies it into the paragraph (S24 #7, #10)' % quoted(hits), line))
        k = 0
        for i, d in enumerate(f['disambig']):
            if d['none']:
                continue
            k += 1
            hits = work_words(d['fixed'], exempt, nq) if d['fixed'] else []
            if hits:
                line = dl[i] if i < len(dl) else f['line']
                out.append(('Z-WORD?', '%s M%d' % (nd, k), 'M row 用： wording carries the working word %s: it is '
                            'written verbatim (T4 ds A12)' % quoted(hits), line))
    try:
        head, _, rows, _ = name_table(text)
    except SliceError:
        return out
    h = cells(head)
    cols = [i for i, c in enumerate(h) if '名字' in c][:1]
    figs = unicodedata.normalize('NFKC', figure_list_text(text))
    lines = text.split('\n')
    blocks = [(nd, '\n'.join(ls)) for nd, _, ls, _ in node_blocks_at(text)]
    seen = set()
    for r in rows:
        c = cells(r)
        for t in [t for i in cols if i < len(c) for t in terms(c[i])]:
            t = unicodedata.normalize('NFKC', t)
            if t in seen or not t.endswith(('表', '图')) or len(t) < 3 or FIG_NAME_SKIP_RE.search(t):
                continue
            seen.add(t)
            if t in figs:
                continue
            first = next((nd for nd, b in blocks if t in unicodedata.normalize('NFKC', b)), None)
            out.append(('Z-FIGNAME?', first or '名字表', 'name-table name “%s” ends in %s, but the figure/table list '
                        '(配图表 rows, 图表： cells) has no row for it: the reader looks for a %s that never appears; add '
                        'the row or rename it (S24 #19)' % (t, t[-1], t[-1]),
                        lines.index(r) + 1 if r in lines else None))
    return out


def parse_sources(items):
    """{name: text} of the --sources NAME=PATH entries (None when none given); a bad entry or file raises SliceError."""
    if items is None:
        return None
    out = {}
    for it in [x for group in items for x in group]:
        name, eq, path = it.partition('=')
        if not eq or not name.strip() or not path.strip():
            raise SliceError('bad --sources entry %r (NAME=PATH)' % it)
        out[name.strip()] = read(path.strip())
    return out


def emit_findings(found, out, as_json=False):
    """Findings on out, one line each ('CODE where: why (line N)') or as a JSON list; a count line on stderr.
    Returns 2 when any finding is hard, else 0."""
    if as_json:
        out.write(json.dumps(found, ensure_ascii=False, indent=1) + '\n')
    else:
        out.write(''.join('%s %s: %s%s\n' % (f['code'], f['where'], f['why'], '' if f['line'] is None
                                              else ' (line %d)' % f['line']) for f in found))
    n = dict((s, sum(1 for f in found if f['sev'] == s)) for s in ('hard', 'warn', 'skip'))
    print('check-0to1: %d hard, %d warnings, %d skipped' % (n['hard'], n['warn'], n['skip']), file=sys.stderr)
    return 2 if n['hard'] else 0


def cmd_check0(a, out):
    text, sources = read(a.outline), parse_sources(a.sources)
    return emit_findings(gate_findings(text, sources, a.patterns, a.for_nodes), out, a.json)


# ------------------------------------------------------------------ self-test
FIXTURE = """# 样例-提纲

## 头

- 决策问题：样例。

## 名字表

| 名字 | 指什么与口径 | 本篇写法 | 不许用的叫法 |
|---|---|---|---|
| 外部账户（第一次之后） | 经常账户与外储 | “看外部账户” | “外部位置”；“外部平衡”（原题除外） |
| 零售定价 | 定价安排 | 零售定价 | “油价传导” |
| 缓冲 | 财政余量 | 缓冲 | “护城河”、`安全垫` |
| 冷门词 | 全篇不出现 | 冷门词 | “无此词” |

## N0 根主旨

- 〔标题〕样例根标题
- **主旨**：根判断。
  把握：likely
- 任务：答决策问题。
- 顺序：树根。
- 关系：和N1，是呼应。
- 展开：N1、N2。

### N1 一、外部账户

- 〔标题〕一、外部账户
- **主旨**：落点看外部账户。
- 任务：立排序依据。
- 顺序：在N2之前。
- 关系：和N2，是前提。

#### N1.1 （一）零售定价

- 〔标题〕（一）零售定价
- **主旨**：形式看零售定价。
- 任务：分渠道。
- 展开：一段。

##### N1.1.1 1. 一例

- **主旨**：一例里的护城河说法要改。
- 任务：举一例。

### N2 二、缓冲

- 〔标题〕二、缓冲
- **主旨**：缓冲先到期。
- 任务：收束。
- 关系：和N1，是对照。

## 开放问题

- 不属于任何节点的一行。
"""

# 1.0.1 regression: ids glued to the heading text (1104 draft task, 81 of 91 nodes found).
GLUED = """# 粘连-提纲

## N0 根〔段群〕

- **主旨**：根。

## N1一、外部账户〔标题〕

- **主旨**：一。

### N1.0总起〔段群〕

- **主旨**：总起。

### N1.1 （一）零售〔标题〕

- **主旨**：一一。

### N1.9收束〔段群〕

- **主旨**：收束。

### N1.10尾声

- **主旨**：尾声。

## N2：二、缓冲

- **主旨**：二。
"""
OLD_NODE_RE = re.compile(r'^(#{2,6})\s+(N\d+(?:\.\d+)*)\b\s*(.*)$')  # 1.0.0, kept as the oracle

# 1.1.0: the bold spelling of the same outline (both bold forms), and a chain fixture for the ancestor lines.
BOLD = (FIXTURE.replace('- 任务：', '- **任务**：').replace('- 顺序：', '- **顺序：**')
        .replace('- 关系：', '- **关系**：').replace('- 展开：', '- **展开**：'))
CHAIN = """# 链-提纲

## N0 根

- **主旨**：根判断第一句（旁注甲（内层））。根判断第二句！根判断第三句。
- 任务：答决策问题。
- 顺序：树根。

## N1 一、甲〔标题〕

- **主旨**：甲的主旨。
- **任务**：立排序依据。
- **顺序**：甲在乙之前。
- **关系**：和N0，通过排序依据，是主张与支持，和N2，通过先后，是前提与依赖

### N1.1 段群：甲一

- **主旨**：%s
- 任务：分渠道。
- 顺序：甲一放第一。
- 关系：和N1.2，通过渠道，是递进与深化
  - 和N1，通过分渠道，是论断与支持

#### N1.1.1 段群：甲一一

- **主旨**：一例。
- 任务：举一例。

### N1.2 段群：甲二

- **主旨**：甲二。
- 任务：承接。
- 关系：和N1.1，通过续写，是承接关系

### N1.3 段群：甲三

- **主旨**：甲三短句。
- **任务：**收束甲。
- **顺序：**甲三放最后。
- 关系：和N11，通过错号，是比较与对照；和N1.3.1，通过子段，是总述与展开

#### N1.3.1 段群：甲三一

- **主旨**：甲三一。
- 任务：甲三一。
- 顺序：甲三一在前。

#### N1.3.2 段群：甲三二

- **主旨**：甲三二。
- 任务：甲三二。

## N2 二、乙

- 〔标题〕二、乙
- **主旨**：乙。
- 任务：收束全篇。
- 顺序：乙放最后。
- 关系：和N1，通过对照，是比较与对照。
- 关系：和N0，通过收束，是归纳与综合。

### N2.1 段群：乙一

- **主旨**：乙一。
- 任务：乙一。
""" % ('甲一' * 110)
# Fix round 1 (T0 rulings R1-R3, 2026-11-11).
RULINGS = """# 裁定-提纲

## N0：样稿

- 〔标题〕《样稿》
- **主旨**：根主旨。
- 任务：答问题。

## N1 导语〔段群〕

- 〔标题〕无（导语）
- **主旨**：导语主旨一句。导语第二句。导语第三句。
- 任务：给答案。
- 关系：待回填。

### N1.1 段群：一

- **主旨**：一。
- 任务：一。
- **关系**：
- 顺序：一在前。

#### N1.1.1 段群：一一

- **主旨**：一一。
- 任务：一一。
"""
FIELD_COUNT_RE = re.compile(r'^\s*(?:- )?(?:\*\*)?(任务|顺序|关系)(?:\*\*)?\s*[：:]')


def ruling_checks(tmp, run, check):
    """One assertion per T0 ruling R1-R4 (fix rounds 1 and 2); each fails on 1.0.1 and on the stage copy before
    its fix round."""
    path = os.path.join(tmp, 'rulings-提纲.md')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(RULINGS)
    c, o, e = run(['chain', path, 'N1.1.1', '--path'])
    n1 = re.search(r'^## N1 .*?(?=^#{2,6} N|\Z)', o, re.M | re.S)
    n1 = n1.group(0) if n1 else ''
    check('R1 an ancestor whose 〔标题〕 reads 无… is untitled: it gets the 主旨 opening', c == 0
          and '- 主旨（开头）：导语主旨一句。导语第二句。……（全文：node N1）' in n1)
    cv, ov, ev = run(['view', path])
    check('R2 placeholder 关系 lines (待回填…, empty) print nothing in chain; view keeps them; edge 顺序 still there',
          c == 0 and '关系' not in o and '- 顺序：一在前。' in o
          and '- 关系：待回填。' in ov and '- **关系**：' in ov)
    check('R3 K-OS-1 ignores enclosing 《》: 〔标题〕《样稿》 under heading “样稿” is dropped, usage line kept',
          c == 0 and '## N0：样稿' in o and '〔标题〕' not in o.split('## N1 ')[0] and CHAIN_USAGE in o)
    check('R4 a titled N0 still gets the 主旨 opening (right after its heading, before its 任务 line)',
          c == 0 and '## N0：样稿\n- 主旨（开头）：根主旨。\n- 任务：答问题。' in o)


# Fix round 3 (R5): the single-id chain of CHAIN N1.3.2 as the fix-round-2 copy printed it, byte for byte.
GOLDEN_N132 = ('<!-- ancestor chain of N1.3.2, outline_slice.py %s -->\n' + CHAIN_USAGE + '\n\n'
               '## N0 根\n- 主旨（开头）：根判断第一句。根判断第二句！……（全文：node N0）\n- 任务：答决策问题。\n\n'
               '## N1 一、甲〔标题〕\n- **任务**：立排序依据。\n- 关系（对上一级）：和N0，通过排序依据，是主张与支持\n'
               '- **顺序**：甲在乙之前。\n\n'
               '### N1.3 段群：甲三\n- 主旨（开头）：甲三短句。\n- **任务：**收束甲。\n'
               '- 关系：和N11，通过错号，是比较与对照；和N1.3.1，通过子段，是总述与展开\n- **顺序：**甲三放最后。\n')


def unit_checks(tmp, run, check):
    """R5 (fix round 3): chain with several ids prints one chain for the writing unit."""
    path = os.path.join(tmp, 'unit-chain-提纲.md')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(CHAIN)

    def heads(o):
        return [l for l in o.splitlines() if re.match(r'^#{2,6} N', l)]

    c, o, e = run(['chain', path, 'N1.3.2', '--path'])
    check('R5 one id: output byte for byte as the fix-round-2 copy, usage line as of R13 (CHAIN N1.3.2)', c == 0 and o == GOLDEN_N132 % VERSION)
    c, o, e = run(['chain', path, 'N1.2', 'N1.3.1', '--path'])
    check('R5 unit: one comment line naming the ids, the usage line once, each ancestor once, root first', c == 0
          and o.splitlines()[0] == '<!-- ancestor chain of N1.2 N1.3.1, outline_slice.py %s -->' % VERSION
          and o.count(CHAIN_USAGE) == 1
          and heads(o) == ['## N0 根', '## N1 一、甲〔标题〕', '### N1.3 段群：甲三'])
    c, o, e = run(['chain', path, 'N1.3', 'N1.3.1', 'N1.3.2', '--path'])
    check('R5 unit: an ancestor that is one of the ids is left out (N1.3); ancestors N0, N1', c == 0
          and heads(o) == ['## N0 根', '## N1 一、甲〔标题〕'] and '甲三短句' not in o)
    c, o, e = run(['chain', path, 'N1.2', 'N1.3', '--path'])
    n1 = o.split('## N1 一、甲〔标题〕\n', 1)[-1].split('\n\n', 1)[0]
    check('R5 unit: the edge 顺序 line (N1.3 last, N1.2 middle) sits once, under its heading', c == 0
          and o.count('甲在乙之前') == 1 and '- **顺序**：甲在乙之前。' in n1)
    c, o, e = run(['chain', path, 'N1.1.1', 'N1.2', '--path'])
    check('R5 unit: fields are the union (N1 顺序 through N1.1.1; N1.1 only for N1.1.1, once)', c == 0
          and heads(o) == ['## N0 根', '## N1 一、甲〔标题〕', '### N1.1 段群：甲一'] and o.count('甲在乙之前') == 1
          and '- 顺序：甲一放第一。' in o)
    c, o, e = run(['chain', path, 'N1.2', 'N9.9', '--path'])
    check('R5 unit: an unknown id among several exits 2 with the unknown-id message (R14)', c == 2
          and 'unknown node id: N9.9' in e and o == '')


# 1.1.0 second part: the 收尾 field (three spellings), close findings and duty lines.
def _three(p, name):
    return ''.join('### %s.%d 段群：%s%d\n- **主旨**：%s%d。\n- 任务：%s%d。\n\n' % (p, k, name, k, name, k, name, k)
                   for k in (1, 2, 3))


CLOSES = ("""# 收尾-提纲

## N0 根

- **主旨**：根。
- 任务：答问题。
- 收尾：N3.3；全篇的收尾在丙三。

## N1 一、甲〔标题〕

- **主旨**：甲。
- **任务**：立甲。
- **顺序**：甲在前。
- **收尾**：N1.3；末段收拢甲的三个子节，交给 N2。

### N1.1 段群：甲一
- **主旨**：甲一。
- 任务：甲一。

### N1.2 段群：甲二
- **主旨**：甲二。
- 任务：甲二。

### N1.3 段群：甲三
- **主旨**：甲三。
- 任务：甲三。
- 收尾：N1.3.2；甲三自己的收尾。

#### N1.3.1 段群：甲三一
- **主旨**：甲三一。
- 任务：甲三一。

#### N1.3.2 段群：甲三二
- **主旨**：甲三二。
- 任务：甲三二。

## N2 二、乙
- 〔标题〕二、乙
- **主旨**：乙。
- 任务：立乙。
- **收尾：**不设（T0 裁：三段并列，各段自带落点）。

""" + _three('N2', '乙') + """## N3 三、丙
- **主旨**：丙。
- 任务：立丙。
- 收尾：N2.1；挂错了地方。

""" + _three('N3', '丙') + """## N4 四、丁
- **主旨**：丁。
- 任务：立丁。

""" + _three('N4', '丁') + """## N5 五、戊
- **主旨**：戊。
- 任务：立戊。
- 收尾：N5.9。

""" + _three('N5', '戊') + """## N6 六、己
- **主旨**：己。
- 任务：立己。
- 收尾：待定。

""" + _three('N6', '己'))
CLOSE_FINDINGS = ['CLOSE-BAD-TARGET N3 -> N2.1', 'CLOSE-UNASSIGNED N4 (3 children)', 'CLOSE-BAD-TARGET N5 -> N5.9',
                  'CLOSE-UNREADABLE N6']


def wave2_checks(tmp, run, check):
    """1.1.0 second part (P1-P3): default chain, --path [N], 收尾 findings and duty lines.  Each assertion holds a
    part the fix-round-3 copy cannot print, so each fails there."""
    paths = {}
    for name, text in (('fixture', FIXTURE), ('bold', BOLD), ('chain', CHAIN), ('rulings', RULINGS),
                       ('closes', CLOSES),
                       ('closes_ok', CLOSES.split('## N3 ')[0].replace('收尾：N3.3；全篇的收尾在丙三', '收尾：N2.3；全篇的收尾在乙三'))):
        paths[name] = os.path.join(tmp, 'w2-%s-提纲.md' % name)
        with open(paths[name], 'w', encoding='utf-8') as fh:
            fh.write(text)

    def com(*ids):
        return '<!-- ancestor chain of %s, outline_slice.py %s -->\n' % (' '.join(ids), VERSION)

    def dcom(*ids):                                # 1.5.0: the default chain opens with the usage line too
        return com(*ids) + CHAIN_USAGE + '\n\n'

    def heads(o):
        return [l for l in o.splitlines() if re.match(r'^#{2,6} N', l)]

    duty1 = CLOSE_DUTY + 'N1.3；末段收拢甲的三个子节，交给 N2。'
    duty0 = CLOSE_DUTY + 'N3.3；全篇的收尾在丙三。'
    # P1 default mode: the position card (1.6.0)
    sib = '\n' + SIBLING_HEAD + '\n'
    c, o, e = run(['chain', paths['chain'], 'N1.3.2'])
    check('P1 default chain (1.6.0): usage line, N0 as heading and 主旨, the parent (heading, 主旨 whole, 任务), no block for '
          'N1 in between, one line for the sibling before; no 关系, 顺序', c == 0
          and o == dcom('N1.3.2') + '## N0 根\n- 主旨：根判断第一句（旁注甲（内层））。根判断第二句！根判断第三句。\n\n### N1.3 段群：甲三\n- 主旨：甲三短句。\n'
          '- **任务：**收束甲。\n' + sib + '- N1.3.2的前一节点N1.3.1：段群：甲三一｜判断：甲三一。\n')
    c, o, e = run(['chain', paths['fixture'], 'N1.1'])
    cb, ob, eb = run(['chain', paths['bold'], 'N1.1'])
    want = (dcom('N1.1') + '## N0 根主旨\n- 主旨：根判断。\n\n### N1 一、外部账户\n- 主旨：%s\n- 任务：立排序依据。\n'
            % gist_text(index(node_blocks(FIXTURE))['N1']))
    check('P1 default chain: a 〔标题〕 repeating the heading dropped (K-OS-1); plain and bold 任务; no sibling, no block',
          c == 0 and o == want and cb == 0 and ob == want.replace('- 任务：', '- **任务**：'))
    c, o, e = run(['chain', paths['fixture'], 'N1'])
    check('P1 default chain: N0 as the direct parent prints its own 〔标题〕, 主旨 and 任务; the sibling after in one line',
          c == 0 and o.startswith(dcom('N1') + '## N0 根主旨\n- 〔标题〕样例根标题\n- 主旨：') and '\n- 任务：答决策问题。\n' in o
          and o.endswith(sib + '- N1的后一节点N2：〔标题〕二、缓冲｜判断：缓冲先到期。\n'))
    c, o, e = run(['chain', paths['rulings'], 'N1.1'])
    check('P1 default chain: 〔标题〕无… kept, 《样稿》 dropped, placeholder 关系 and 顺序 out', c == 0
          and '- 〔标题〕无（导语）\n' in o and '《样稿》' not in o and '- 主旨：根主旨。\n' in o and '关系' not in o
          and '顺序' not in o)
    c, o, e = run(['chain', paths['chain'], 'N1.2', 'N1.3.1'])
    check('P1 default chain, several ids: comment line naming them, each ancestor once, root first (R5 kept); siblings per '
          'id, none that is an id or already printed', c == 0
          and o.startswith(dcom('N1.2', 'N1.3.1') + '## N0 根\n- 主旨：根判断第一句（旁注甲（内层））。根判断第二句！根判断第三句。\n\n## N1 一、甲〔标题〕\n'
                           '- 主旨：甲的主旨。\n- **任务**：立排序依据。\n\n### N1.3 段群：甲三\n- 主旨：甲三短句。\n'
                           '- **任务：**收束甲。\n' + sib + '- N1.2的前一节点N1.1：段群：甲一｜判断：甲一甲一')
          and o.endswith('\n- N1.3.1的后一节点N1.3.2：段群：甲三二｜判断：甲三二。\n') and '后一节点N1.3：' not in o)
    paths['gated'] = os.path.join(tmp, 'w2-gated-提纲.md')
    long_limit = '限：' + '；'.join('第%d项限定只在合并口径下成立' % k for k in range(60))          # over 600 characters
    with open(paths['gated'], 'w', encoding='utf-8') as fh:
        fh.write(GATED.replace('账期条款第三季度未变，应收增量由N1.2承担｜限：无', '账期条款第三季度未变，应收增量由N1.2承担\n  ｜' + long_limit))
    c, o, e = run(['chain', paths['gated'], 'N1.2'])
    up = [l for l in o.splitlines() if l.startswith('- 主旨（判断、限、把握）：')]
    row = next(l for l in GATED.split('\n') if l.startswith('- 分担：“账期未改”'))
    check('P1 default chain (1.6.0): the parent 主旨 with slots keeps 限 whole, over 600 characters and on a continuation line, '
          'and 性质与把握, and drops 因; its 分担 row whole, then the item this node carries; N0 its 判断, 限 and 把握', c == 0
          and len(up) == 2 and long_limit in up[1] and '性质与把握：披露' in up[1] and '｜因：' not in up[0] + up[1]
          and '\n' + row + '\n- 其中本单元担：N1.2“应收增量”·链环\n' in o
          and '### N0 导语\n- 主旨（判断、限、把握）：甲公司2025年末短债可由现金覆盖｜限：见问题卡Q1、Q2｜性质与把握：我们推断·大概率\n\n' in o
          and o.endswith(sib + '- N1.2的前一节点N1.1：账期｜判断：账期条款未改\n'))
    # P1 --path N
    g = GOLDEN_N132 % VERSION
    top = g.split('## N0 ')[0]
    c1, o1, e1 = run(['chain', paths['chain'], 'N1.3.2', '--path', '1'])
    c2, o2, e2 = run(['chain', paths['chain'], 'N1.3.2', '--path', '2'])
    c9, o9, e9 = run(['chain', paths['chain'], 'N1.3.2', '--path', '9'])
    check('P1 --path N: the nearest N ancestors as --path prints them, farther ones (N0 included) left out; N >= depth '
          '= --path', c1 == c2 == c9 == 0 and o1 == top + '### N1.3 ' + g.split('### N1.3 ')[1]
          and o2 == top + '## N1 ' + g.split('## N1 ')[1] and o9 == g)
    c, o, e = run(['chain', paths['chain'], 'N1.1.1', 'N1.2', '--path', '1'])
    check('P1 --path N, several ids: the union of each id\'s nearest N (N1.1 for N1.1.1, N1 for N1.2), N0 out', c == 0
          and heads(o) == ['## N1 一、甲〔标题〕', '### N1.1 段群：甲一'] and o.count(CHAIN_USAGE) == 1
          and '主旨（开头）：根' not in o and '- 顺序：甲一放第一。' in o)
    bad = [run(['chain', paths['chain'], 'N1.3.2', '--path', v]) for v in ('0', 'x', '-1', '1.5', '')]
    check('P1 --path N: N not an integer >= 1 (0, x, -1, 1.5, empty) exits 2 with a message, nothing on stdout',
          all(c == 2 and o == '' and 'integer >= 1' in e for c, o, e in bad))
    # P2 close findings and view
    c, o, e = run(['nodes', paths['closes'], '--check', '--closes'])
    fl = [l for l in o.splitlines() if l.startswith('CLOSE-')]
    check('P2 nodes --check --closes: unassigned, bad target (outside the node; no block), unreadable; 不设 and a '
          'valid target pass; exit 2', c == 2 and fl == CLOSE_FINDINGS
          and 'closes: 7 nodes with three or more children, 4 findings' in o and 'close findings' in e)
    c2, o2, e2 = run(['nodes', paths['closes'], '--closes'])
    c3, o3, e3 = run(['nodes', paths['closes_ok'], '--check', '--closes'])
    check('P2 --closes implies --check; plain, **收尾**： and **收尾：** spellings read; all assigned -> exit 0',
          c2 == 2 and o2 == o and c3 == 0 and 'closes: 2 nodes with three or more children, 0 findings' in o3
          and 'CLOSE-' not in o3)
    c, o, e = run(['view', paths['closes']])
    check('P2 view prints 收尾 lines (three spellings)', c == 0 and '- 收尾：N3.3；全篇的收尾在丙三。' in o
          and '- **收尾**：N1.3；末段收拢甲的三个子节，交给 N2。' in o and '- **收尾：**不设（T0 裁：三段并列，各段自带落点）。' in o)
    # P3 duty line
    duty13 = CLOSE_DUTY + 'N1.3.2；甲三自己的收尾。'
    c, o, e = run(['chain', paths['closes'], 'N1.3.1', 'N1.3.2'])
    check('P3 default chain: the unit holding the target\'s last node gets the duty line under each assigning ancestor '
          '(N1 -> N1.3, N1.3 -> N1.3.2, a node with two children)', c == 0
          and o == dcom('N1.3.1', 'N1.3.2') + '## N0 根\n- 主旨：根。\n\n## N1 一、甲〔标题〕\n' + duty1
          + '\n\n### N1.3 段群：甲三\n- 主旨：甲三。\n- 任务：甲三。\n' + duty13 + '\n')
    c, o, e = run(['chain', paths['closes'], 'N1.1'])
    check('P3 a unit not holding the target gets no duty line', c == 0 and o == dcom('N1.1')
          + '## N0 根\n- 主旨：根。\n\n## N1 一、甲〔标题〕\n- 主旨：甲。\n- **任务**：立甲。\n' + sib
          + '- N1.1的后一节点N1.2：段群：甲二｜判断：甲二。\n')
    c, o, e = run(['chain', paths['closes'], 'N1.3.1', 'N1.3.2', '--path'])
    check('P3 --path: the duty line closes the ancestor\'s block, after its edge 顺序 line', c == 0
          and o.startswith(com('N1.3.1', 'N1.3.2') + CHAIN_USAGE + '\n\n') and o.count(CLOSE_DUTY) == 2
          and '- **顺序**：甲在前。\n' + duty1 + '\n\n### N1.3 ' in o and o.endswith('- 任务：甲三。\n' + duty13 + '\n'))
    c, o, e = run(['chain', paths['closes'], 'N3.3', '--path', '1'])
    check('P3 --path 1: an ancestor outside N with a duty prints as its heading and the duty line only', c == 0
          and o == com('N3.3') + CHAIN_USAGE + '\n\n## N0 根\n' + duty0 + '\n\n## N3 三、丙\n- 主旨（开头）：丙。\n'
          '- 任务：立丙。\n')
    c, o, e = run(['chain', paths['closes'], 'N3.1', 'N2.1'])
    check('P3 收尾：不设 prints nothing; a 收尾 naming a node outside its own subtree (N3 -> N2.1) prints nothing', c == 0
          and o.startswith(dcom('N3.1', 'N2.1') + '## N0 根\n- 主旨：根。\n\n## N2 二、乙\n- 主旨：乙。\n'
                           '- 任务：立乙。\n\n## N3 三、丙\n- 主旨：丙。\n- 任务：立丙。\n' + sib))
    c, o, e = run(['chain', paths['closes'], 'N1', 'N1.3'])
    check('P3 an assigning node that is one of the ids is not printed (its 收尾 travels in the slice)', c == 0
          and o.startswith(dcom('N1', 'N1.3') + '## N0 根\n- 主旨：根。\n- 任务：答问题。\n' + sib) and CLOSE_DUTY not in o)


# Fix round after the change-protocol review (T0 rulings R6-R14, 2026-11-11): edge cases for 收尾 and ids.
def _kids(p, n):
    return ''.join('### %s.%d 段群：%d\n- **主旨**：%d。\n- 任务：%d。\n\n' % (p, k, k, k, k) for k in range(1, n + 1))


EDGE = ("""# 边界-提纲

## N0 根
- **主旨**：根。
- 任务：答问题。
- 收尾：不设（全篇不收）。

## N1 一、甲
- **主旨**：甲。
- 任务：立甲。
- 关系：和N0X，通过错号，是支持
- 收尾：N1.3X；看着像编号。

""" + _kids('N1', 3) + """## N2 二、乙
- **主旨**：乙。
- 任务：立乙。
- 收尾：不设。

""" + _kids('N2', 1) + """## N3 三、丙
- **主旨**：丙。
- 任务：立丙。
- 收尾：N3.1；甲。
- 收尾：N3.2；乙。

""" + _kids('N3', 2) + """## N4 四、丁
- **主旨**：丁。
- 任务：立丁。
- 收尾：N4.2；第一行，
  续行：交给N5的是什么。
- 展开：两段。
  - 收尾：这是展开里的子项

""" + _kids('N4', 2) + """## N5 五、戊
- **主旨**：戊。
- 任务：立戊。
- 展开：三段。
  - 收尾：这是展开里的子项

""" + _kids('N5', 3) + """## N6 六、己
- **主旨**：己。
- 任务：立己。
- 收尾：N6.2.9；不存在的孙。

""" + _kids('N6', 2))
EDGE_FINDINGS = ['CLOSE-WAIVED-ROOT N0', 'CLOSE-UNREADABLE N1', 'CLOSE-WAIVER-NO-REASON N2', 'CLOSE-DUPLICATE N3',
                 'CLOSE-UNASSIGNED N5 (3 children)', 'CLOSE-BAD-TARGET N6 -> N6.2.9']


def fix_checks(tmp, run, check):
    """One assertion per ruling R6-R13 (outline side); each fails on the copy before this fix round."""
    path = os.path.join(tmp, 'edge-提纲.md')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(EDGE)
    cpath = os.path.join(tmp, 'fx-closes-提纲.md')
    with open(cpath, 'w', encoding='utf-8') as fh:
        fh.write(CLOSES)
    c, o, e = run(['nodes', path, '--check', '--closes'])
    fl = [l for l in o.splitlines() if l.startswith('CLOSE-')]

    def one(token):
        m = os.path.join(tmp, 'tok-提纲.md')
        with open(m, 'w', encoding='utf-8') as fh:
            fh.write('## N0 根\n- **主旨**：根。\n- 收尾：N1；收。\n\n## N1 一\n- **主旨**：一。\n- 收尾：%s\n\n%s'
                     % (token, _kids('N1', 3)))
        return [l for l in run(['nodes', m, '--closes'])[1].splitlines() if l.startswith('CLOSE-')]
    bad = [one(t + '；看着像编号。') for t in ('N1.3X', 'N1.3.abc', 'N1.3e2', 'N1X')]
    good = [one(t) for t in ('N1.3；收拢。', 'N1.3收拢三段。', 'N1.3 收拢', 'N1.3', 'N1.3。')]
    check('R6 收尾 target: N1.3X, N1.3.abc, N1.3e2, N1X -> CLOSE-UNREADABLE; N1.3 before Chinese, punctuation, '
          'space or line end is the id', all(b == ['CLOSE-UNREADABLE N1'] for b in bad) and all(g == [] for g in good))
    c1, o1, e1 = run(['chain', path, 'N1.1', '--path'])
    check('R6 relation endpoint: 和N0X is not a clause naming N0 (the 关系 line prints verbatim)', c1 == 0
          and '- 关系：和N0X，通过错号，是支持' in o1 and '关系（对上一级）' not in o1)
    check('R7 a waiver needs its ground (CLOSE-WAIVER-NO-REASON N2) and is refused on N0 (CLOSE-WAIVED-ROOT); '
          'a grounded waiver below the root passes (CLOSES N2)', c == 2 and 'CLOSE-WAIVED-ROOT N0' in fl
          and 'CLOSE-WAIVER-NO-REASON N2' in fl and not [l for l in run(['nodes', cpath, '--closes'])[1].splitlines()
                                                        if l.startswith('CLOSE-') and l.split()[1] == 'N2'])
    got = dict((tuple(ids), run(['chain', cpath] + ids)[1].count(CLOSE_DUTY)) for ids in (
        ['N1.3'], ['N1.3.2'], ['N3'], ['N3.3']))
    check('R8 the duty reaches the unit holding the last node of the target\'s subtree: N1 -> N1.3 at N1.3.2 (not '
          'N1.3); N0 -> N3.3 (childless) at N3.3, not N3', got == {('N1.3',): 0, ('N1.3.2',): 2, ('N3',): 0,
                                                              ('N3.3',): 1})
    c3, o3, e3 = run(['chain', path, 'N3.1'])
    c4, o4, e4 = run(['chain', path, 'N3.2'])
    check('R9 two 收尾 lines in a block -> CLOSE-DUPLICATE, and chain prints no duty from that block',
          'CLOSE-DUPLICATE N3' in fl and c3 == c4 == 0 and CLOSE_DUTY not in o3 + o4)
    c6, o6, e6 = run(['chain', path, 'N6.2'])
    check('R10 a 收尾 line is validated on a node with fewer than three children (N6 -> N6.2.9, N2 waiver); no duty '
          'to a target without a block', 'CLOSE-BAD-TARGET N6 -> N6.2.9' in fl and 'CLOSE-WAIVER-NO-REASON N2' in fl
          and c6 == 0 and CLOSE_DUTY not in o6)
    c5, o5, e5 = run(['chain', path, 'N4.2'])
    check('R11 a 收尾 line carries its continuation lines; a nested sub-bullet is not the node\'s 收尾 (N4 passes, '
          'N5 is unassigned, not unreadable)', c5 == 0 and CLOSE_DUTY + 'N4.2；第一行，续行：交给N5的是什么。\n' in o5
          and not [l for l in fl if ' N4' in l] and 'CLOSE-UNASSIGNED N5 (3 children)' in fl and fl == EDGE_FINDINGS)
    check('R12 the duty label carries the C17 clause', '\n- 收尾（本单元写；照 FICCVoice.md C17：收拢已立的判断并往前一步，'
          '不换说法重申主旨）：N4.2；' in o5)
    lines = o1.splitlines()
    check('R13 the --path usage line says the chain is read-only background except the 收尾（本单元写…） line',
          len(lines) > 1 and lines[1] == CHAIN_USAGE and '“收尾（本单元写…）”一行除外' in lines[1])


# 1.2.0: the §3.2 living-outline template filled with neutral generic content (甲公司, 甲档/乙档; no task material).
LIVING = """# 样例文稿-提纲｜树r3｜材料r2｜截至2026-11-20

## 1. 问题与开工必判卡
- 研究问题：甲公司｜2024–2025年报合并口径｜回款放缓是否压住偿债能力
- 目标读者：具备FICC基础的专业读者｜读完导语即可启动的决策动作：决定是否调整持仓
- 开工问（至多4问，每问只作1个判断，比率型门槛必填分母）：
  - Q1｜回款放缓是否到了压住偿债的程度｜必带判据：门槛应收占收入20%｜分母营业收入80.0亿元@甲档:L12，新增额不入分母｜窗口2025年报至2026年中报｜删去后会答错什么：会把应收增长误读为收入扩张｜若材料未决：卡在账龄分布，看下期账龄表｜答于：N1.2
  - Q2｜短债能否靠现金覆盖｜必带判据：门槛1.0倍｜分母短期借款@甲档:L30｜窗口2025年末
    ｜删去后会答错什么：会把总现金当成可动用现金｜若材料未决：卡在受限现金，看附注｜答于：N2.1
- 范围排除（不做什么）：不评估股价，不做同业比较

## 2. 名字表
| 名字 | 指代与口径 | 本篇写法 | 不许用 |
|---|---|---|---|
| 甲公司 | 合并报表主体@甲档:L1 | 甲公司 | 甲集团 |

## 3. 关键边表（跨枝、不相邻或有争议接缝，按排序端点对立键，一条命题只裁一次）
| 边ID | 端点对（排序键） | 关系类（S18）与作用方向 | 连接句凭据@原件锚点 | 状态（已定／待据／不成立） | 两端禁写边界 | 判于版本 |
|---|---|---|---|---|---|---|
| X01 | N2.1—N1.2 | 铺垫与回应（N1.2→N2.1） | E020@甲档:L88 | 已定 | N1.2只摆回款数，偿债推论留N2.1 | r2 |
| X02 | N1.2—N2.1 | 拟议因果（回款→偿债） | 甲档@L40与乙档@L7各述一端，无连接句 | 待据（转核源） | 两端禁写成因果 | r3 |
| X03 | N1.10—N1.9 | 比较与对照 | E031@乙档:L5 | 不成立 | 无 | r1 |

## 4. 改号表（节点号永不复用，改挂时发新号并由脚本同步全树引用）
- N1.3→N1.10｜树r2

## 5. 提纲树

### N0 导语
- 〔标题〕无（导语不设标题）
- **主旨**：甲公司回款放缓尚未压住偿债｜因：现金覆盖短债｜限：见问题卡Q1、Q2｜性质与把握：我们推断·大概率
- 分担：“回款放缓”→N1·主干｜“偿债未受压”→N2·链环｜遮住任一部少哪一步：遮住N2只剩回款事实｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r3〕
- 展开：上限600字｜本单元写：全篇导语
- 收尾：N2.1｜收拢全篇各环结论并交付检验窗口

### N1 回款
- 〔标题〕回款放缓但仍在门槛内
- **主旨**：回款放缓｜因：应收增速快于收入｜限：无｜性质与把握：披露
- 任务：担N0主旨中“回款放缓”这一环
- 顺序：先立回款事实，再交N2
- 接前：直承N0总题
- 分担：“应收上升”→N1.2·主干｜“账龄”→N1.9·链环｜遮住测试：遮住N1.2则无数据｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r2〕
- 边：无
- 展开：子节点N1.2、N1.9、N1.10｜上限900字｜本单元写：部章导语
- 收尾：N1.10｜收拢回款结论，向N2移交偿债判断

#### N1.2 应收
- 〔标题〕应收占收入升至15%
- **主旨**：应收占收入升至15%｜因：赊销增加｜限：分母为营业收入｜性质与把握：我们自算·确定
- 任务：担N1主旨中“应收上升”这一环
- 顺序：第一步
- 接前：承N1题
- 边：X01、X02
- 展开：上限400字｜本单元写：节首＋正文
- 事实：写全 E012@甲档:L40｜回指 E020@甲档:L88（写全处N2.1）｜留表 @乙档:L120–L130（入表1，正文禁复述分档明细）
- 事实：写全 E013
- 算式：应收占比＝应收账款12.0亿元@甲档:L40÷营业收入80.0亿元@甲档:L12＝15.0%｜方向：缺口｜合并口径、2025年末、亿元｜假设：无｜复算闭合值：15.0%｜签认：核对席·2026-11-20
- 算式：应收增量＝期末应收12.0亿元@甲档:L40－期初应收9.5亿元@甲档:L38＝2.5亿元｜方向：净流向｜合并口径｜假设：期初未重述｜签认：<席或脚本·日期>
- 消歧：条件｜E012@甲档:L40｜“仅含合并范围内应收”→固定写法：合并口径应收｜禁写：全部应收
- 消歧：缺口或否定反查｜@乙档:L1–L300｜反查：“保理”@全文0次（已核附注全部条款）→固定写法：未披露保理｜禁写：已保理
- 段1：应收占收入升至15%｜接前：承节题｜事实：E012@甲档:L40、E013
- 段2：仍低于20%门槛｜接前：递进·凭：@甲档:L12｜事实：写全 E020@甲档:L88

#### N1.9 账龄
- **主旨**：账龄未拉长
- 任务：担N1主旨中“账龄”这一环
- 消歧：无（六类已查）
- 算式：无
- 段：不拆（写全陈述<=5条、无多维比较网格、无算式或推断）

#### N1.10 收束
- **主旨**：回款放缓仍在门槛内
- 关系：和N1，通过收束，是归纳与综合
- 标注：本节为改号后新号

### N2 偿债
- **主旨**：偿债未受压
- 任务：担N0主旨中“偿债未受压”这一环

#### N2.1 现金覆盖
- **主旨**：现金覆盖短债1.2倍
- 任务：担N2主旨
- 边：X01
- 算式：现金覆盖倍数＝货币资金36.0亿元@甲档:L22/短期借款30.0亿元@甲档:L30＝1.2倍｜分母：短期借款（不含一年内到期长债）｜方向：盈余｜口径：合并口径｜复算闭合值：1.2倍｜签认：未签
"""


FIELDS_KEYS = ['version', 'outline', 'tree_rev', 'material_rev', 'card', 'edges', 'edge_conflicts', 'renumber', 'nodes']
NODE_KEYS = ['heading', 'line', 'parent', 'children', 'gist', 'task', 'order', 'follows', 'edges', 'share', 'expand',
             'close', 'title', 'facts', 'derivations', 'disambig', 'paras', 'legacy', 'pattern']
BOLD_LABELS_RE = re.compile(r'^- (任务|顺序|接前|分担|边|展开|收尾|事实|算式|消歧|段[0-9]*|关系|标注|研究问题|目标读者'
                            r'|范围排除（不做什么）)：', re.M)


def living_checks(tmp, run, check):
    """1.2.0 fields: the §3.2 template filled (LIVING) parsed into the fixed JSON contract (W1-O1)."""
    path = os.path.join(tmp, 'living-提纲.md')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(LIVING)
    ln = LIVING.split('\n')

    def at(prefix):  # file line (from 1) of the first line starting with prefix
        return next(k for k, l in enumerate(ln, 1) if l.startswith(prefix))

    def fields(argv):
        c, o, e = run(['fields'] + argv)
        try:
            return c, json.loads(o), e
        except ValueError:
            return c, None, e + o
    c, d, e = fields([path])
    ok = c == 0 and d is not None
    d = d or {'card': {'questions': [{}, {}]}, 'edges': [{}] * 3, 'nodes': {}}
    n = d['nodes']
    nd = dict((k, n.get(k, {})) for k in ('N0', 'N1', 'N1.2', 'N1.9', 'N1.10', 'N2', 'N2.1'))
    check('L1 fields: exit 0, one JSON object, top-level keys in contract order; H1 revisions 树r3 材料r2', ok
          and list(d) == FIELDS_KEYS and d['version'] == VERSION and d['outline'] == path
          and d['tree_rev'] == 'r3' and d['material_rev'] == 'r2')
    q1, q2 = (d['card']['questions'] + [{}, {}])[:2]
    check('L2 card: 研究问题, 目标读者, 范围排除（…）; Q rows split on ｜ into the six cells, a continuation line joined (Q2)',
          d['card'].get('research_q') == '甲公司｜2024–2025年报合并口径｜回款放缓是否压住偿债能力'
          and d['card'].get('reader', '').endswith('决策动作：决定是否调整持仓')
          and d['card'].get('scope_out') == '不评估股价，不做同业比较' and len(d['card']['questions']) == 2
          and q1 == dict(id='Q1', judgment='回款放缓是否到了压住偿债的程度', threshold='应收占收入20%',
                         denominator='营业收入80.0亿元@甲档:L12，新增额不入分母', window='2025年报至2026年中报',
                         misread='会把应收增长误读为收入扩张', unresolved='卡在账龄分布，看下期账龄表', answered_at='N1.2',
                         raw=ln[at('  - Q1') - 1].split('- ', 1)[1], line=at('  - Q1'))
          and q2.get('threshold') == '1.0倍' and q2.get('denominator') == '短期借款@甲档:L30'
          and q2.get('misread') == '会把总现金当成可动用现金' and q2.get('line') == at('  - Q2'))
    x1, x2, x3 = (d['edges'] + [{}] * 3)[:3]
    check('L3 edges: ends sorted by numeric id tuple (N1.9 before N1.10), key joined by —, status read off status_raw',
          len(d['edges']) == 3 and x1.get('ends') == ['N1.2', 'N2.1'] and x1.get('key') == 'N1.2—N2.1'
          and x3.get('key') == 'N1.9—N1.10' and [x.get('status') for x in (x1, x2, x3)] == ['已定', '待据', '不成立']
          and x2.get('status_raw') == '待据（转核源）' and x1.get('relation') == '铺垫与回应（N1.2→N2.1）'
          and x1.get('evidence') == 'E020@甲档:L88' and x2.get('bounds') == '两端禁写成因果' and x2.get('rev') == 'r3'
          and x1.get('line') == at('| X01') and x1.get('raw') == ln[at('| X01') - 1] and x1.get('id') == 'X01')
    check('L4 edge_conflicts: one key on two rows (X01 已定, X02 待据, ends written in either order); X03 alone is none',
          d.get('edge_conflicts') == [dict(key='N1.2—N2.1', ids=['X01', 'X02'], statuses=['已定', '待据'])])
    check('L5 renumber: 旧号→新号｜树r<k>', d.get('renumber') == [dict(old='N1.3', new='N1.10', rev='r2',
                                                                  raw='N1.3→N1.10｜树r2')])
    check('L6 nodes: document order, node keys in contract order, heading, heading line, parent, children', list(n) == [
        'N0', 'N1', 'N1.2', 'N1.9', 'N1.10', 'N2', 'N2.1'] and all(list(v) == NODE_KEYS for v in n.values())
        and nd['N1.2'].get('heading') == '应收' and nd['N1.2'].get('line') == at('#### N1.2 ')
        and nd['N0'].get('parent') is None and nd['N1.10'].get('parent') == 'N1'
        and nd['N1'].get('children') == ['N1.2', 'N1.9', 'N1.10'] and nd['N2.1'].get('children') == [])
    g0, s0, s1 = nd['N0'].get('gist') or {}, nd['N0'].get('share') or {}, nd['N1'].get('share') or {}
    check('L7 gist cells, 分担 items/tests/rev, 收尾 target, 〔标题〕, 任务, 顺序, 接前, 展开, 边 (无 -> [], ids)',
          g0.get('judgment') == '甲公司回款放缓尚未压住偿债' and g0.get('cause') == '现金覆盖短债'
          and g0.get('limit') == '见问题卡Q1、Q2' and g0.get('modality') == '我们推断·大概率'
          and s0.get('items') == [dict(element='回款放缓', child='N1', role='主干'),
                                  dict(element='偿债未受压', child='N2', role='链环')]
          and s0.get('cover_test') == '遮住N2只剩回款事实' and s0.get('uncovered') == '无' and s0.get('duplicate') == '无'
          and s0.get('insufficient') == '无' and s0.get('rev') == 'r3' and s1.get('rev') == 'r2'
          and s1.get('cover_test') == '遮住N1.2则无数据' and nd['N1.2'].get('share') is None
          and nd['N0'].get('close') == dict(target='N2.1', text='N2.1｜收拢全篇各环结论并交付检验窗口')
          and (nd['N1'].get('close') or {}).get('target') == 'N1.10' and nd['N1.2'].get('close') is None
          and nd['N0'].get('title') == '无（导语不设标题）' and nd['N1'].get('task') == '担N0主旨中“回款放缓”这一环'
          and nd['N1'].get('order') == '先立回款事实，再交N2' and nd['N1'].get('follows') == '直承N0总题'
          and nd['N1.2'].get('expand') == '上限400字｜本单元写：节首＋正文' and nd['N1'].get('edges') == []
          and nd['N1.2'].get('edges') == ['X01', 'X02'] and nd['N2.1'].get('edges') == ['X01'])
    f = nd['N1.2'].get('facts') or [{}] * 4
    check('L8 事实 (two lines, kept in order): modes 写全/回指/留表; anchors id@doc:L, @doc:La–Lb, id only; notes',
          [(x.get('mode'), x.get('id'), x.get('doc'), x.get('lines'), x.get('note')) for x in f] == [
              ('写全', 'E012', '甲档', [40, 40], None), ('回指', 'E020', '甲档', [88, 88], '写全处N2.1'),
              ('留表', None, '乙档', [120, 130], '入表1，正文禁复述分档明细'), ('写全', 'E013', None, None, None)]
          and f[2].get('anchor') == '@乙档:L120–L130' and f[1].get('raw') == 'E020@甲档:L88（写全处N2.1）')
    dv = (nd['N1.2'].get('derivations') or []) + (nd['N2.1'].get('derivations') or [])
    a, b, z = (dv + [{}] * 3)[:3]
    check('L9 算式: signed vs unsigned (<…>, 未签); metric; value from 复算 or the expr tail; denominator after ÷, '
          'explicit 分母 wins; operands name/value/anchor; line', len(dv) == 3
          and [x.get('signed') for x in dv] == [True, False, False]
          and [x.get('signer') for x in dv] == ['核对席·2026-11-20', '<席或脚本·日期>', '未签']
          and [x.get('metric') for x in dv] == ['应收占比', '应收增量', '现金覆盖倍数']
          and [x.get('value') for x in dv] == ['15.0%', '2.5亿元', '1.2倍']
          and [x.get('denominator') for x in dv] == ['营业收入', None, '短期借款（不含一年内到期长债）']
          and a.get('operands') == [dict(name='应收账款', value='12.0亿元', anchor='@甲档:L40'),
                                    dict(name='营业收入', value='80.0亿元', anchor='@甲档:L12')]
          and a.get('expr') == '应收账款12.0亿元@甲档:L40÷营业收入80.0亿元@甲档:L12＝15.0%'
          and a.get('basis') == '合并口径、2025年末、亿元' and a.get('direction') == '缺口' and a.get('assume') == '无'
          and z.get('basis') == '合并口径' and z.get('direction') == '盈余' and b.get('assume') == '期初未重述'
          and a.get('line') == at('- 算式：应收占比') and z.get('line') == at('- 算式：现金覆盖倍数')
          and nd['N1.9'].get('derivations') == [])
    check('L9b (W4b) a 签认 cell is signed only with a date and no pending word: 核对席·未签, 核对席（待核）, 核对席-待核, '
          '核对席待核, a dated cell with 待复核, a bare seat or 已签 are unsigned; seat·date, seat·method·date, 11-20 and '
          '2026年11月20日 are signed',
          [signed_cell(v) for v in ('核对席·未签', '核对席·待核', '提纲席·待复算', '核对席 未签', '待签', '核对席（待核）',
                                    '核对席-待核', '核对席待核', '核对席·2026-11-20·待复核', '核对席', '已签',
                                    '核对席·待·2026-11-25', '核对席·2026-11-20·待', '核对席·未·2026-11-20', '核对席 未 11-20',
                                    '拟于2026-11-25复核', '2026-11-25前复核', '复核中·2026-11-20', '预计11-25签',
                                    'pending 2026-11-25', '提纲席·python3.11复算', '核对席·见表3.2', '核对席·L12-15')] == [False] * 23
          and signed_cell('核对席·无误·2026-11-20')
          and signed_cell('核对席·2026-11-20') and signed_cell('提纲席·python复算·2026-11-21')
          and signed_cell('提纲席（脚本复算）·2026-11-21') and signed_cell('python3复算·2026-11-21')
          and signed_cell('核对席·11-20') and signed_cell('核对席·2026年11月20日')
          and parse_derivation('占比＝甲12.0亿元@甲档:L40÷乙80.0亿元@甲档:L12＝15.0%｜签认：核对席·未签', 1)['signed']
          is False)
    m1, m2 = ((nd['N1.2'].get('disambig') or []) + [{}, {}])[:2]
    check('L10 消歧: quote → fixed, banned; 反查 → reverse, fixed; 无（六类已查） -> none', [
        m1.get(k) for k in ('cls', 'anchor', 'quote', 'reverse', 'fixed', 'banned', 'none')] == [
        '条件', 'E012@甲档:L40', '仅含合并范围内应收', None, '合并口径应收', '全部应收', False]
        and [m2.get(k) for k in ('cls', 'anchor', 'quote', 'reverse', 'fixed', 'banned')] == [
        '缺口或否定反查', '@乙档:L1–L300', None, '“保理”@全文0次（已核附注全部条款）', '未披露保理', '已保理']
        and [x.get('none') for x in nd['N1.9'].get('disambig') or []] == [True])
    p = nd['N1.2'].get('paras') or [{}, {}]
    check('L11 段1/段2: k, claim, follows, facts (mode word cut); 段：不拆 -> k null, no_split', [
        (x.get('k'), x.get('claim'), x.get('follows'), x.get('facts'), x.get('no_split')) for x in p] == [
        (1, '应收占收入升至15%', '承节题', ['E012@甲档:L40', 'E013'], False),
        (2, '仍低于20%门槛', '递进·凭：@甲档:L12', ['E020@甲档:L88'], False)]
        and [(x.get('k'), x.get('no_split'), x.get('claim')) for x in nd['N1.9'].get('paras') or []] == [
        (None, True, None)])
    check('L12 legacy 关系 (label cut, current reader) and 标注', nd['N1.10'].get('legacy') == {
        '关系': ['和N1，通过收束，是归纳与综合'], '标注': ['本节为改号后新号']} and nd['N1'].get('legacy') == {
        '关系': [], '标注': []})
    flip = iter(range(1000))
    bold = os.path.join(tmp, 'living-bold-提纲.md')
    with open(bold, 'w', encoding='utf-8') as fh:
        fh.write(BOLD_LABELS_RE.sub(lambda m: '- **%s%s' % (m.group(1), '**：' if next(flip) % 2 else '：**'), LIVING))
    cb, db, eb = fields([bold])
    check('L13 both label spellings (**X**： and **X：**) give the same head and nodes', cb == 0 and db is not None
          and dict(db, outline=path) == d and LIVING.count('- 算式：') == 4 and '- **算式' in open(bold, encoding='utf-8').read())
    c2, d2, e2 = fields([path, 'N1.2', 'N0', 'N1.2'])
    c3, o3, e3 = run(['fields', path, 'N1.2', 'N9.9'])
    c4, o4, e4 = run(['fields', os.path.join(tmp, 'missing-提纲.md')])
    check('L14 fields with ids: those nodes only, document order, head kept; unknown id or unreadable file -> exit 2, '
          'message, nothing on stdout', c2 == 0 and d2 is not None and list(d2['nodes']) == ['N0', 'N1.2']
          and d2['nodes']['N1.2'] == n.get('N1.2') and d2['edges'] == d['edges'] and c3 == 2
          and 'unknown node id: N9.9' in e3 and o3 == '' and c4 == 2 and 'cannot read' in e4 and o4 == '')
    blk = index(node_blocks(LIVING))['N1.2'][1]
    lf, th = living_fields(blk), tree_head(LIVING)
    rel = [at(s) - at('#### N1.2 ') + 1 for s in ('- 算式：应收占比', '- 算式：应收增量')]
    check('L15 library: living_fields(block_lines) (lines from 1 = heading) and tree_head(text) match fields',
          [x['line'] for x in lf['derivations']] == rel
          and all(lf[k] == n.get('N1.2', {}).get(k) for k in lf if k != 'derivations')
          and list(th) == FIELDS_KEYS[2:8] and all(th[k] == d.get(k) for k in th))
    old = os.path.join(tmp, 'living-old-提纲.md')
    with open(old, 'w', encoding='utf-8') as fh:
        fh.write(FIXTURE)
    c5, d5, e5 = fields([old])
    o5 = (d5 or {}).get('nodes', {})
    c6, o6, e6 = run(['nodes', path, '--check', '--closes'])
    c7, o7, e7 = run(['chain', path, 'N1.2'])
    check('L16 a 1.1.0 outline reads (no revisions, empty card and tables, legacy fields); the template fixture passes '
          'nodes --check --closes and chain', c5 == 0 and d5 is not None and d5['tree_rev'] is None
          and d5['card'] == dict(research_q=None, reader=None, scope_out=None, why=None, questions=[]) and d5['edges'] == []
          and d5['renumber'] == [] and list(o5) == ['N0', 'N1', 'N1.1', 'N1.1.1', 'N2']
          and o5['N0']['legacy']['关系'] == ['和N1，是呼应。'] and o5['N0']['gist']['judgment'] == '根判断。'
          and o5['N1']['task'] == '立排序依据。' and o5['N1.1']['expand'] == '一段。' and o5['N0']['title'] == '样例根标题'
          and c6 == 0 and 'closes: 1 nodes with three or more children, 0 findings' in o6
          and c7 == 0 and '- 任务：担N0主旨中“回款放缓”这一环' in o7)
    tpl = ('<无，或 结果名＝操作数名与值@原件直出锚点…｜方向：缺口／盈余／净流向｜层级、期间、单位、口径对齐说明｜假设｜'
           '复算闭合值｜签认：席或脚本·日期>')
    check('L17 the template unfilled 算式 row (placeholder opening the row, closing in the 签认 cell) is unsigned; '
          'a row whose 签认 cell is a whole placeholder too; W4b: a bare seat with no date is unsigned (the contract is '
          '<席或脚本·日期>, FICCOutline.md O-template)', parse_derivation(tpl, 1)['signed'] is False
          and parse_derivation('甲＝1＋2＝3｜签认：<席>', 1)['signed'] is False
          and parse_derivation('甲＝1＋2＝3｜签认：核对席', 1)['signed'] is False
          and parse_derivation('甲＝1＋2＝3｜签认：核对席·2026-01-31', 1)['signed'] is True)


# W1-O2: a living outline that passes every pre-prose gate (neutral content; identifiers in 主旨 on purpose).
GATED_X03 = ('| X03 | N1.1—N1.2 | 因果（账期延长导致应收增加） | “账期由九十天延至一百二十天，应收随之增加”@甲档:L41 | 已定 '
             '| 无 | r2 |')
GATED = """# 闸样例-提纲｜树r2｜材料r1｜截至2026-11-20

## 1. 问题与开工必判卡
- 研究问题：甲公司｜2025年报合并口径｜短债能否靠现金覆盖
- 目标读者：具备FICC基础的专业读者｜读完导语即可启动的决策动作：决定是否续作
- 为何重要：续作额度今年到期，短债能否靠现金覆盖决定续作条件（推定）@甲档:L1
- 开工问（至多4问，每问只作1个判断）：
  - Q1｜短债能否靠现金覆盖｜必带判据：门槛现金覆盖短债1.0倍｜分母短期借款30.0亿元@甲档:L30，新增额不入分母｜窗口2025年末至2026年中报｜删去后会答错什么：会把总现金当成可动用现金｜答于：N2.1
  - Q2｜账龄是否拉长｜必带判据：门槛一年以上应收出现增加｜窗口2026年中报｜删去后会答错什么：会把回款放缓当成坏账上升｜答于：N1.2
- 范围排除（不做什么）：不评估股价

## 2. 名字表
| 名字 | 指代与口径 | 本篇写法 | 不许用 |
|---|---|---|---|
| 甲公司 | 合并报表主体@甲档:L1 | 甲公司 | 甲集团 |

## 3. 关键边表
| 边ID | 端点对（排序键） | 关系类（S18）与作用方向 | 连接句凭据@原件锚点 | 状态（已定／待据／不成立） | 两端禁写边界 | 判于版本 |
|---|---|---|---|---|---|---|
| X01 | N1.2—N2.1 | 铺垫与回应（N1.2→N2.1） | E021@甲档:L22 | 已定 | N1.2只摆回款数 | r2 |
| X02 | N1.1—N2.1 | 拟议因果（账期→偿债） | 甲档@L41与乙档@L7各述一端，无连接句 | 待据（转核源） | 两端禁写成因果 | r2 |
""" + GATED_X03 + """

## 4. 改号表
- 无

## 5. 提纲树

### N0 导语
- 〔标题〕无（导语不设标题）
- **主旨**：甲公司2025年末短债可由现金覆盖｜因：甲档第2期账期条款未改，回款节奏与FY25同口径持平｜限：见问题卡Q1、Q2｜性质与把握：我们推断·大概率
- 分担：“回款未失速”→N1·主干｜“现金覆盖短债”→N2·链环｜遮住任一部少哪一步：遮住N2只剩回款事实｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r2〕
- 展开：上限600字｜本单元写：全篇导语
- 收尾：N2.1｜收拢全篇结论并交付检验窗口

### N1 回款
- 〔标题〕回款放缓但账期未改
- **主旨**：回款在2026Q3前未失速｜因：E011所载账期条款第三季度未变，应收增量由N1.2承担｜限：无｜性质与把握：披露
- 任务：担N0主旨中“回款未失速”这一环
- 顺序：先立账期，再立应收
- 接前：直承N0总题
- 分担：“账期未改”→N1.1·主干｜“应收增量”→N1.2·链环｜遮住测试：遮住N1.1则应收增量无从解释｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r2〕
- 边：无
- 展开：子节点N1.1、N1.2｜上限900字｜本单元写：部章导语

#### N1.1 账期
- **主旨**：账期条款未改｜因：甲档A档合同仍按原条款结算｜限：无｜性质与把握：披露
- 任务：担N1主旨中“账期未改”这一环
- 接前：承N1题
- 边：X02、X03
- 事实：写全 E011@甲档:L41
- 消歧：条件｜E011@甲档:L41｜“仅含合并范围内应收”→固定写法：合并口径应收｜禁写：全部应收
- 段：不拆（写全陈述<=5条、无多维比较网格、无算式或推断）

#### N1.2 应收
- **主旨**：应收增量来自赊销｜因：E012口径下赊销扩大｜限：分母为营业收入｜性质与把握：我们自算·确定
- 任务：担N1主旨中“应收增量”这一环
- 接前：因果·账期延长导致应收增加·凭：@甲档:L41
- 分担：“增量来自赊销”→段1·主干｜“增量小于收入增量”→段2·链环｜遮住测试：遮住段1则增量没有来源｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r2〕
- 边：X01、X03
- 事实：写全 E012@甲档:L40、E013@甲档:L12
- 算式：应收增量＝期末应收12.0亿元@甲档:L40－期初应收9.5亿元@甲档:L38＝2.5亿元｜方向：净流向｜合并口径｜假设：期初未重述｜复算闭合值：2.5亿元｜签认：核对席·2026-11-20
- 消歧：无（六类已查）
- 段1：应收增量来自赊销｜接前：承节题｜事实：E012@甲档:L40
- 段2：增量仍小于收入增量｜接前：对照·凭：@甲档:L12｜事实：E013@甲档:L12

### N2 偿债
- **主旨**：现金覆盖短债｜因：不受限现金大于短期借款｜限：无｜性质与把握：我们自算·确定
- 任务：担N0主旨中“现金覆盖短债”这一环
- 分担：“现金大于短债”→N2.1·主干｜遮住测试：遮住N2.1则无覆盖结论｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r2〕

#### N2.1 现金覆盖
- **主旨**：不受限现金足以覆盖短债｜因：货币资金扣除受限部分后仍大于短期借款，答Q1（见X01）｜限：无｜性质与把握：我们自算·确定
- 任务：担N2主旨
- 接前：承N2题
- 边：X01、X02
- 事实：写全 E021@甲档:L22｜回指 E012@甲档:L40（写全处N1.2）
- 算式：现金覆盖倍数＝货币资金36.0亿元@甲档:L22/短期借款30.0亿元@甲档:L30＝1.2倍｜分母：短期借款｜方向：盈余｜口径：合并口径｜复算闭合值：1.2倍｜签认：核对席·2026-11-20
- 段1：不受限现金足以覆盖短债｜接前：承节题｜事实：E021@甲档:L22
"""
GATED_SRC = """甲档（样例原件）
L40 期末应收账款12.0亿元。
L41 账期由九十天延至一百二十天，应收随之增加；本项仅含合并
    范围内应收，不含已转让部分。
"""
LIVING_GATES = [('Z-SWAP', 'N1.2', 'hard'), ('Z-SWAP', 'N2.1', 'hard'), ('Z-SHARE', 'N1', 'hard'),
                ('Z-SHARE', 'N1.2', 'hard'), ('Z-SHARE', 'N2', 'hard'), ('Z-EDGE', 'N1.2—N2.1', 'hard'), ('Z-FACT', 'N1.2', 'hard'),
                ('Z-QUOTE-SKIP', '-', 'skip'), ('Z-SIGN', 'N1.2', 'warn'), ('Z-PARA', 'N2.1', 'hard'),
                ('Z-SIGN', 'N2.1', 'warn')]
SWAP_TABLE = [  # (slot text, [(token, kind)]) for swap_tokens
    ('N1.2与N1.10，答Q1（见X01），E012口径，S18', []), ('2025年末、2024–2025年报、2024-25', []),
    ('2026Q3前、第三季度、FY25同口径、1H25、3季度', []), ('甲档A档第2期、第3条、7号条款、12月末、2026-11-20', []),
    ('升至15%', [('15%', 'metric')]), ('覆盖1.2倍', [('1.2倍', 'metric')]), ('借款30.0亿元', [('30.0亿', 'metric')]),
    ('10年期国债', [('10年期', 'metric')]), ('利差50bp、装机3GW、2.5x', [('50bp', 'metric'), ('3GW', 'metric'),
                                                                      ('2.5x', 'metric')]),
    ('$5与USD 5亿', [('$5', 'metric'), ('USD 5亿', 'metric')]), ('翻两倍', [('两倍', 'metric')]),
    ('2000亿元', [('2000亿', 'metric')]), ('升至１５％', [('15%', 'metric')]),
    ('账期中枢45', [('45', 'bare')]), ('3年内', [('3', 'bare')])]


def gate_checks(tmp, run, check):
    """W1-O2 check-0to1: the clean GATED outline passes; one mutation per defect trips its code (positive and negative
    per gate); the W1-O1 LIVING fixture is the negative whole outline."""
    def put(name, text):
        p = os.path.join(tmp, name)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return p
    src = put('甲档.txt', GATED_SRC)
    srcs = ['--sources', '甲档=' + src]

    def gate(text, extra=()):
        c, o, e = run(['check-0to1', put('gate-提纲.md', text), '--json'] + list(extra))
        try:
            return c, json.loads(o), e
        except ValueError:
            return c, None, e + o

    def mut(*pairs):  # GATED with each (old, new) applied; '' when an old text is not unique (the check then fails)
        t = GATED
        for old, new in pairs:
            if t.count(old) != 1:
                return ''
            t = t.replace(old, new)
        return t

    def trips(text, want, code=2, extra=srcs, has=()):  # exactly these (code, where), exit code, why fragments
        c, f, e = gate(text, extra)
        return (c == code and f is not None and [(x['code'], x['where']) for x in f] == want
                and all(any(h in x['why'] for x in f) for h in has))

    clean = put('clean-提纲.md', GATED)
    c, f, e = gate(GATED, srcs)
    c2, o2, e2 = run(['check-0to1', clean])
    check('G1 clean living outline: check-0to1 --sources exits 0, no finding; without --sources only the quote check '
          'is reported skipped', c == 0 and f == [] and 'check-0to1: 0 hard, 0 warnings, 0 skipped' in e and c2 == 0
          and o2 == 'Z-QUOTE-SKIP -: 1 消歧 quote(s) not checked against the sources (pass --sources NAME=PATH)\n'
          and 'check-0to1: 0 hard, 0 warnings, 1 skipped' in e2)
    living = put('living-gates-提纲.md', LIVING)
    c, f, e = gate(LIVING, ())
    check('G2 the W1-O1 fixture (negative whole outline): exit 2, the eleven findings in gate order (1.6.0: the leaf N1.2 without 分担), JSON keys '
          '{code, sev, where, why, line}', c == 2 and f is not None
          and [(x['code'], x['where'], x['sev']) for x in f] == LIVING_GATES
          and all(tuple(x) == FINDING_KEYS for x in f) and f[0]['line'] == LIVING.split('\n').index('#### N1.2 应收') + 1
          and 'X01 已定、X02 待据' in f[5]['why'])
    c, o, e = run(['nodes', living, '--check-0to1'])
    c3, o3, e3 = run(['nodes', clean, '--check-0to1', '--sources', '甲档=' + src])
    c4, o4, e4 = run(['nodes', clean, '--sources', '甲档=' + src])
    check('G3 nodes OUTLINE --check-0to1: node rows, then the finding lines; exit 2 on a hard finding, 0 when clean; '
          '--sources alone refused', c == 2 and o.startswith('N0\t0\t导语\n') and '\nZ-EDGE N1.2—N2.1: X01 已定、X02 待据' in o
          and o.count('\n') == 7 + 11 and c3 == 0 and o3.count('\n') == 6 and c4 == 2
          and 'goes with --check-0to1' in e4)
    got = [(t, swap_tokens(t)) for t, _ in SWAP_TABLE]
    check('G4 swap test: identifiers (ids, years, quarters, FY/H, series, clauses, months, dates) pass; metrics carry '
          'a unit or currency (full-width too); a bare number is told apart', got == SWAP_TABLE)
    check('G5 Z-SWAP: a metric in a 判断 slot (N1.2) and in N0 因 is hard; a bare number is a Z-SWAP? warning, exit 0',
          trips(mut(('**主旨**：应收增量来自赊销', '**主旨**：应收增量2.5亿元来自赊销')), [('Z-SWAP', 'N1.2')],
                has=['判断 carries the metric “2.5亿”'])
          and trips(mut(('回款节奏与FY25同口径持平', '回款增速高于5%')), [('Z-SWAP', 'N0')], has=['因 carries the metric “5%”'])
          and trips(mut(('因：甲档A档合同仍按原条款结算', '因：甲档A档合同账期中枢45')), [('Z-SWAP?', 'N1.1')], 0))
    q1d = '｜分母短期借款30.0亿元@甲档:L30，新增额不入分母'
    check('G6 Z-DENOM: a ratio 门槛 (倍) with no 分母 cell or a placeholder one is hard; a non-ratio 门槛 (Q2) needs none',
          trips(mut((q1d, '')), [('Z-DENOM', 'Q1')]) and trips(mut((q1d, '｜分母<名称与基数@原件锚点>')), [('Z-DENOM', 'Q1')]))
    check('G7 Z-Q: 删去后会答错什么 a bare 会, or no 窗口 cell, is hard',
          trips(mut(('删去后会答错什么：会把回款放缓当成坏账上升', '删去后会答错什么：会')), [('Z-Q', 'Q2')], has=['删去后会答错什么'])
          and trips(mut(('｜窗口2026年中报', '')), [('Z-Q', 'Q2')], has=['窗口 empty']))
    check('G8 Z-SHARE: a parent without 分担 (N2); 重复担 not 无 (N0); an item naming a non-child plus a child left out (N1)',
          trips(mut(('- 分担：“现金大于短债”→N2.1·主干｜遮住测试：遮住N2.1则无覆盖结论｜无人担：无｜重复担：无｜子项合计仍证不出：无'
                     '〔判于r2〕\n', '')), [('Z-SHARE', 'N2')])
          and trips(mut(('遮住N2只剩回款事实｜无人担：无｜重复担：无', '遮住N2只剩回款事实｜无人担：无｜重复担：N1与N2都担覆盖')),
                    [('Z-SHARE', 'N0')], has=['重复担 reads “N1与N2都担覆盖”'])
          and trips(mut(('“应收增量”→N1.2·链环', '“应收增量”→N2.1·链环')), [('Z-SHARE', 'N1'), ('Z-SHARE', 'N1')],
                    has=['names no child of N1', 'children N1.2 carry no 分担 item']))
    x4 = GATED_X03 + '\n| X04 | %s | %s | %s | %s | 无 | r2 |'
    check('G9 Z-EDGE: one sorted key 已定 vs 待据 refused naming both ids; same status a Z-EDGE? warning (exit 0); unknown '
          'endpoint; no status; 已定 causal 凭据 without @; causal 接前 without @',
          trips(mut((GATED_X03, x4 % ('N2.1—N1.2', '拟议因果（回款→现金）', '无连接句', '待据'))), [('Z-EDGE', 'N1.2—N2.1')],
                has=['X01 已定、X04 待据'])
          and trips(mut((GATED_X03, x4 % ('N2.1—N1.2', '铺垫与回应', 'E022@甲档:L23', '已定'))),
                    [('Z-EDGE?', 'N1.2—N2.1')], 0)
          and trips(mut((GATED_X03, x4 % ('N9—N1.2', '比较与对照', 'E022@甲档:L23', '待据'))), [('Z-EDGE', 'X04')],
                    has=['endpoint N9 has no node block'])
          and trips(mut((GATED_X03, x4 % ('N0—N2', '比较与对照', 'E022@甲档:L23', ''))), [('Z-EDGE', 'X04')],
                    has=['no status'])
          and trips(mut(('“账期由九十天延至一百二十天，应收随之增加”@甲档:L41', '甲档所述账期延长')), [('Z-EDGE', 'X03')],
                    has=['no @ anchor'])
          and trips(mut(('因果·账期延长导致应收增加·凭：@甲档:L41', '因果·账期延长导致应收增加')), [('Z-EDGE', 'N1.2')],
                    has=['接前 names a causal relation (因果)']))
    neg = ('只是并列，不写成因果或递进', '并列（非因果）', '不写“因为账期延长，所以应收增加”', '严禁写成导致', '不构成因果')
    pos = ('并列，因果·账期延长导致应收增加', '不写成递进；因为账期延长')
    check('W4a D: Z-EDGE reads a causal word under a prohibition marker in its own clause (S77 “只是并列，不写成因果或递进”, '
          'a negated quote) as no causal relation; an unnegated one, or one in the next clause, still trips',
          all(causal_word(t) is None for t in neg) and all(causal_word(t) for t in pos)
          and trips(mut(('因果·账期延长导致应收增加·凭：@甲档:L41', '段1·并列，只是并列，不写成因果或递进')), [], 0))
    check('G10 Z-FACT: one anchor 写全 in two nodes; a 回指 to an anchor written in full nowhere; a 回指 naming the wrong '
          '写全处', trips(mut(('回指 E012@甲档:L40（写全处N1.2）', '写全 E012@甲档:L40')), [('Z-FACT', 'E012')],
                         has=['写全) in N1.2、N2.1'])
          and trips(mut(('回指 E012@甲档:L40', '回指 E099@甲档:L90')), [('Z-FACT', 'N2.1')], has=['回指 E099'])
          and trips(mut(('（写全处N1.2）', '（写全处N1.1）')), [('Z-FACT', 'N2.1')], has=['names 写全处N1.1, but N1.2']))
    pf = parse_facts('写全 E012@甲档:L40｜入注 E030@甲档:L50（图2注）、E031（附录·口径与注解）')
    check('G10b 入注 (1.9.0, FC87): parsed as a fourth mode with its destination; an 入注 owner plus a 写全 in another node '
          'is two owners; an 入注 with no destination is hard; 写全 and 入注 of one anchor in one node, and a 回指 to an '
          'anchor only noted, pass',
          [(x['mode'], x['id'], x['note']) for x in pf] == [('写全', 'E012', None), ('入注', 'E030', '图2注'),
                                                            ('入注', 'E031', '附录·口径与注解')]
          and trips(mut(('回指 E012@甲档:L40（写全处N1.2）', '入注 E012@甲档:L40（图1注）')), [('Z-FACT', 'E012')],
                    has=['owned (写全 or 入注) in N1.2、N2.1'])
          and trips(mut(('写全 E011@甲档:L41', '写全 E011@甲档:L41｜入注 E014@甲档:L13')), [('Z-FACT', 'N1.1')],
                    has=['入注 E014 names no destination'])
          and trips(mut(('写全 E011@甲档:L41', '写全 E011@甲档:L41｜入注 E011@甲档:L41（附录·口径与注解）、E014@甲档:L13（图1注）'),
                        ('回指 E012@甲档:L40（写全处N1.2）', '回指 E012@甲档:L40（写全处N1.2）、E014@甲档:L13（写全处N1.1）')),
                    [('Z-FACT?', 'N1.1')], 0, has=['no such appendix node']))
    app = ('写全 E012@甲档:L40、E013@甲档:L12', '写全 E013@甲档:L12｜入注 E012@甲档:L40（附录·口径与注解）')
    check('G10c 入注 to the appendix (1.10.1, FX1 X-5): with no appendix node it owns nothing, so the 回指 error stands '
          '(hard) and a warning names the missing node; with the node 附录·口径与注解 in the tree it owns (exit 0)',
          trips(mut(app), [('Z-FACT?', 'N1.2'), ('Z-FACT', 'N2.1')], has=['no such appendix node', 'in no node'])
          and trips(mut(app, ('｜遮住任一部少哪一步', '｜“现金覆盖”→N3·卫星｜遮住任一部少哪一步')) + '\n### N3 附录·口径与注解\n- 〔标题〕附录 口径与注解\n- **主旨**：口径逐条列出｜因：口径表'
                    '｜限：无｜性质与把握：披露\n', [], 0))
    check('G11 Z-QUOTE with --sources: the quote found across a line break (whitespace-normalised) passes (G1); an '
          'altered quote or an anchor document not among --sources is hard; a bad --sources entry exits 2',
          trips(mut(('“仅含合并范围内应收”', '“仅含合并范围内全部应收”')), [('Z-QUOTE', 'N1.1')], has=['not a verbatim'])
          and trips(mut(('条件｜E011@甲档:L41', '条件｜E011@乙档:L41')), [('Z-QUOTE', 'N1.1')], has=['source 乙档 not given'])
          and gate(GATED, ['--sources', '甲档'])[0] == 2 and 'bad --sources entry' in gate(GATED, ['--sources', '甲档'])[2])
    check('G12 Z-PARA: an 算式 node without 段k rows; a 段 row citing 6 facts; 6 写全 facts under 段：不拆',
          trips(mut(('- 段1：应收增量来自赊销｜接前：承节题｜事实：E012@甲档:L40\n- 段2：增量仍小于收入增量｜接前：对照·凭：@甲档:L12'
                     '｜事实：E013@甲档:L12\n', '')), [('Z-SHARE', 'N1.2')] * 2 + [('Z-PARA', 'N1.2')],
                    has=['names no 段 row of N1.2 (rows: none)', 'has no 段k row'])
          and trips(mut(('｜事实：E021@甲档:L22', '｜事实：E021@甲档:L22、E031、E032、E033、E034、E035')),
                    [('Z-PARA', 'N2.1 段1')], has=['cites 6 facts'])
          and trips(mut(('- 事实：写全 E011@甲档:L41', '- 事实：写全 E011@甲档:L41、E014、E015、E016、E017、E018')),
                    [('Z-PARA', 'N1.1')], has=['claims 段：不拆']))
    check('G13 Z-SIGN: an unsigned 算式 row is a warning only (exit 0)',
          trips(mut(('｜复算闭合值：1.2倍｜签认：核对席·2026-11-20', '｜复算闭合值：1.2倍｜签认：<席或脚本·日期>')),
                [('Z-SIGN', 'N2.1')], 0, has=['a leaf may not use its numbers']))
    c, o, e = run(['fields', clean])
    try:
        fj = json.loads(o)
    except ValueError:
        fj = {}
    check('G14 the fields contract is untouched by the gates: same top-level and node keys on the gated outline',
          c == 0 and list(fj) == FIELDS_KEYS and all(list(v) == NODE_KEYS for v in fj.get('nodes', {}).values())
          and len(fj.get('nodes', {})) == 6)


def lead_checks(tmp, run, check):
    """1.3.0: 答于 and 为何重要 parsed; Z-Q on a missing or unknown 答于; Z-PARA on N0 over three parts without 段k
    rows; the three Z-LEAD? clues (warnings, exit 0), each with a negative."""
    menu = os.path.join(tmp, 'lead-patterns.md')                   # 1.4.0: a small menu, never the shipped one
    with open(menu, 'w', encoding='utf-8') as fh:
        fh.write(MENU_FX)

    def gate(text, pats=menu):
        p = os.path.join(tmp, 'lead-提纲.md')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        c, o, e = run(['check-0to1', p, '--json', '--sources', '甲档=' + os.path.join(tmp, '甲档.txt')]
                      + (['--patterns', pats] if pats else []))
        try:
            return c, json.loads(o)
        except ValueError:
            return c, None

    def mut(base, *pairs):
        t = base
        for old, new in pairs:
            if t.count(old) != 1:
                return ''
            t = t.replace(old, new)
        return t

    def trips(text, want, code=2, has=(), pats=menu):
        c, f = gate(text, pats)
        return (c == code and f is not None and [(x['code'], x['where']) for x in f] == want
                and all(any(h in x['why'] for x in f) for h in has))
    d = fields_json(GATED)
    w, q1 = d['card']['why'] or {}, d['card']['questions'][0]
    check('G15 fields: 为何重要 split at the first @ (stake, source, 推定 flag), 答于 read as a Q cell; 未给 reads none',
          w.get('text') == '续作额度今年到期，短债能否靠现金覆盖决定续作条件（推定）' and w.get('source') == '甲档:L1'
          and w.get('inferred') is True and w.get('none') is False and q1['answered_at'] == 'N2.1'
          and parse_why('未给')['none'] is True and parse_why('未给')['source'] is None)
    check('G16 Z-Q: a Q row without 答于, or a 答于 naming no node block, is hard',
          trips(mut(GATED, ('删去后会答错什么：会把回款放缓当成坏账上升｜答于：N1.2', '删去后会答错什么：会把回款放缓当成坏账上升')),
                [('Z-Q', 'Q2')], has=['答于 missing'])
          and trips(mut(GATED, ('｜答于：N1.2', '｜答于：N9.9')), [('Z-Q', 'Q2')], has=['names no node']))
    n3 = ('### N3 续作\n- **主旨**：续作条件取决于覆盖是否维持｜因：额度到期｜限：无｜性质与把握：我们推断·大概率\n\n'
          '### N2 偿债\n')
    three = mut(GATED, ('“现金覆盖短债”→N2·链环｜', '“现金覆盖短债”→N2·链环｜“续作条件”→N3·卫星｜'),
                ('### N2 偿债\n', n3))
    exp = '- 展开：上限600字｜本单元写：全篇导语\n'
    pick = '- 排法：P1（入口在回款未失速这一现象，镜头是覆盖能否维持）\n'   # 1.4.0
    rows = exp + pick + ('- 段1：回款未失速而现金仍覆盖短债｜接前：承题｜事实：回指 E012（写全处N1.2）、E021（写全处N2.1）\n'
                  '- 段2：覆盖维持与否决定续作条件，第3章交出改判读数｜接前：段1·递进\n')
    clean3 = mut(three, (exp, rows))
    check('G17 Z-PARA: N0 over three parts with no 段k row, or with 段：不拆, is hard (1.4.0: and with no 排法 line, '
          'at N0 排法); with a 排法 line and 段 rows that mix parts and name the third (第3章) it is clean; the two-part '
          'GATED needs neither',
          trips(three, [('Z-PARA', 'N0'), ('Z-PARA', 'N0 排法')], has=['N0 over 3 parts has no 段k row',
                                                                     'N0 over 3 parts has no 排法 line'])
          and trips(mut(three, (exp, exp + pick + '- 段：不拆\n')), [('Z-PARA', 'N0')], has=['claims 段：不拆'])
          and trips(clean3, [], 0) and trips(GATED, [], 0))
    one_each = mut(three, (exp, exp + pick + '- 段1：回款未失速｜接前：承题｜事实：回指 E012（写全处N1.2）\n'
                                      '- 段2：现金覆盖短债｜接前：段1·并列｜事实：回指 E021\n'))
    check('G18 Z-LEAD? (warning, exit 0): two 段 rows each citing one part (写全处 note or the 写全 owner), and a part '
          'no row names or cites; the row-to-part pairs named in the why',
          trips(one_each, [('Z-LEAD?', 'N0 段1、段2'), ('Z-LEAD?', 'N0')], 0,
                has=['段1→N1、段2→N2', 'part N3 named or cited by no N0 段 row']))
    check('G19 Z-LEAD? (warning): an N0 判断 holding a ；-list, which 1.6.0 also refuses as Z-GIST (hard); a clean 判断 gives none (G17)',
          trips(mut(clean3, ('**主旨**：甲公司2025年末短债可由现金覆盖', '**主旨**：甲公司回款未失速；现金覆盖短债；续作可期')),
                [('Z-GIST', 'N0'), ('Z-LEAD?', 'N0 判断')], has=['；-list (3 items)', 'holds a semicolon']))
    q2 = '删去后会答错什么：会把回款放缓当成坏账上升｜答于：N1.2'
    n1x = '- 展开：子节点N1.1、N1.2｜上限900字｜本单元写：部章导语\n'
    check('G20 Z-Q (1.3.1): a 答于 naming N0, or a heading-only node (展开 不设开头段), is hard; a 答于 naming two nodes '
          'is Z-Q? (warning, exit 0)',
          trips(mut(GATED, (q2, q2.replace('N1.2', 'N0'))), [('Z-Q', 'Q2')], has=['答于 names N0'])
          and trips(mut(GATED, (q2, q2.replace('N1.2', 'N1')), (n1x, '- 展开：不设开头段｜子节点N1.1、N1.2\n')),
                    [('Z-Q', 'Q2')], has=['N1 is heading-only'])
          and trips(mut(GATED, (q2, q2.replace('N1.2', 'N1'))), [], 0)
          and trips(mut(GATED, (q2, q2 + '、N1.1')), [('Z-Q?', 'Q2')], 0, has=['names 2 nodes (N1.2、N1.1)']))
    src = '### N3 出处清单\n- 〔标题〕附录 出处清单\n- **主旨**：正文所引材料逐条列出｜因：索引来源表｜限：无｜性质与把握：披露\n\n'
    with_src = mut(GATED, ('“现金覆盖短债”→N2·链环｜', '“现金覆盖短债”→N2·链环｜“出处”→N3·卫星｜'),
                   ('### N1 回款\n', src + '### N1 回款\n'))
    four = mut(clean3, ('“续作条件”→N3·卫星｜', '“续作条件”→N3·卫星｜“旧判断”→N4·卫星｜'),
               ('### N2 偿债\n', '### N4 附录1 旧判断逐条裁定\n- **主旨**：旧判断逐条裁定｜因：逐条对照｜限：无｜性质与把握：研究综合\n\n'
                '### N2 偿债\n'))
    check('G21 parts (1.3.1): a part headed 附录 or 出处 (heading or 〔标题〕) is off the trunk: two trunk parts plus 出处 '
          'need no N0 段 row (Z-PARA); an appendix no 段 row names is no Z-LEAD? part; trunk_parts / side_part',
          trips(with_src, [], 0) and trips(four, [], 0)
          and trunk_parts(fields_json(four)['nodes']) == ['N1', 'N3', 'N2']
          and side_part({'heading': 'N8 出处清单'}) and side_part({'title': '第7章 附录2 范围'})
          and side_part({'title': '八、参考文献'}) and not side_part({'heading': 'N3 参考利率的变化'}))
    check('G22 Z-LEAD? (1.3.1, warning, exit 0): retired lead wording in N0 展开 (答齐, 度量值至多) or a 段 row (各本账…摘要, '
          '每本账一句); a negated phrase (不写每章一句的摘要) gives none',
          trips(mut(GATED, (exp, '- 展开：上限600字｜本单元写：全篇导语，结束前答齐Q1–Q2，度量值至多两处\n')),
                [('Z-LEAD?', 'N0 展开')], 0, has=['“答齐”、“度量值至多”'])
          and trips(mut(clean3, ('段2：覆盖维持与否', '段2：各本账判定摘要，每本账一句，覆盖维持与否')),
                    [('Z-LEAD?', 'N0 段2')], 0, has=['“各本账判定摘要”、“每本账一句”'])
          and trips(mut(clean3, ('段2：覆盖维持与否决定续作条件', '段2：不写每章一句的摘要，覆盖维持与否决定续作条件')), [], 0))
    pf = fields_json(mut(clean3, (pick, '- **排法**：P1＋P03（入口与链条并用，不取P7：不是月报）\n')))['nodes']['N0']['pattern']
    mp = lead_pattern_menu(MENU_FX)
    check('G23 fields (1.4.0; 1.4.1): N0 排法 read in either label spelling: ids the P<n> before the reason bracket (P03 as '
          'P3; P7 inside the reason not taken), the reason, the line; a line with only a bracket names none (no fallback '
          'into it); no 排法 line reads None; lead_pattern_menu cuts '
          '选择与混用 and each “## P<n> ” section up to the next ## heading (its ### lines kept; “## P9x” no section)',
          pf and pf['ids'] == ['P1', 'P3'] and pf['reason'] == '入口与链条并用，不取P7：不是月报' and pf['line']
          and parse_pattern('P2')['ids'] == ['P2'] and parse_pattern('（只写理由P5）')['ids'] == []
          and parse_pattern('入口式')['ids'] == [] and fields_json(GATED)['nodes']['N0']['pattern'] is None
          and sorted(mp['patterns']) == ['P1', 'P3', 'P7'] and mp['choose'].startswith('## 选择与混用')
          and mp['patterns']['P1'].startswith('## P1 入口') and '### 小例' in mp['patterns']['P1']
          and '## P3' not in mp['patterns']['P1'] and mp['patterns']['P7'].endswith('答案与主因先行。')
          and lead_pattern_menu('') == {'choose': None, 'patterns': {}})
    global LEAD_PATTERNS
    saved = LEAD_PATTERNS
    try:
        LEAD_PATTERNS = menu                                        # the default path, read at call time
        dflt = trips(mut(clean3, (pick, pick.replace('P1', 'P9'))), [('Z-PARA', 'N0 排法')], has=['排法 P9 is no'],
                     pats=None)
        LEAD_PATTERNS = os.path.join(tmp, 'no-such-menu.md')
        dflt = dflt and trips(clean3, [('Z-PARA-SKIP', 'N0 排法')], 0, has=['not found: 排法 P1 not checked'], pats=None)
    finally:
        LEAD_PATTERNS = saved
    check('G24 Z-PARA 排法 (1.4.0, N0 over three trunk parts): a P<n> the menu has no “## P<n> ” section for is hard '
          '(alone or beside a good one; the menu sections named), a 排法 line naming no P<n> is hard, a missing menu '
          'is Z-PARA-SKIP (exit 0); the default menu path is LEAD_PATTERNS, read at call time; P1＋P3 is clean; an old '
          'two-part outline (GATED) with no 排法 stays clean',
          trips(mut(clean3, (pick, pick.replace('P1', 'P9'))), [('Z-PARA', 'N0 排法')], has=['排法 P9 is no', 'P1、P3、P7'])
          and trips(mut(clean3, (pick, pick.replace('P1', 'P1＋P8'))), [('Z-PARA', 'N0 排法')], has=['排法 P8 is no'])
          and trips(mut(clean3, (pick, '- 排法：入口式（理由）\n')), [('Z-PARA', 'N0 排法')], has=['names no P<n>'])
          and trips(clean3, [('Z-PARA-SKIP', 'N0 排法')], 0, pats=os.path.join(tmp, 'gone.md'))
          and trips(mut(clean3, (pick, pick.replace('P1', 'P1＋P3'))), [], 0) and dflt and trips(GATED, [], 0, pats=None))
    pp = parse_pattern
    check('G25 排法 selection (1.4.1): only the text before the reason counts: P4（主）＋P5（辅）（理由：…） reads P4, P5 '
          '(main first, reason without 理由：); P2（理由：不取P7） reads P2; a <…> placeholder with a rejected P7 in a note '
          'reads none and is Z-PARA hard at N0 排法 (exit 2); full-width Ｐ１ reads P1; a bare “，理由：” cuts too; a role '
          'tag is no reason',
          pp('P4（主）＋P5（辅）（理由：先答担忧，再对照地产链）')['ids'] == ['P4', 'P5']
          and pp('P4（主）＋P5（辅）（理由：先答担忧，再对照地产链）')['reason'] == '先答担忧，再对照地产链'
          and pp('P2（理由：不取P7）')['ids'] == ['P2'] and pp('<P号，可两种并用>（不选P7，待定）')['ids'] == []
          and pp('P1 (Entry, trap, lens)＋P9（理由：x）')['ids'] == ['P1', 'P9']
          and pp('Ｐ１＋P３（理由：x）')['ids'] == ['P1', 'P3'] and pp('P2，理由：不取P7')['ids'] == ['P2']
          and pp('P4（主）＋P5（辅）')['reason'] is None and pp('P1（理由：<按适用情形>）')['reason'] is None
          and trips(mut(clean3, (pick, '- 排法：<P号，可两种并用>（不选P7，待定）\n')), [('Z-PARA', 'N0 排法')],
                    has=['placeholder is no choice'])
          and trips(mut(clean3, (pick, '- 排法：P1（主）＋P3（辅）（理由：入口是现象，链条作辅）\n')), [], 0))
    check('G26 Z-LEAD? on 排法 (1.4.1, warnings, exit 0): no reason; more than two patterns; two entrance patterns '
          '(the menu 入口类 list: P1、P7 in the fixture); P1＋P3 with a reason is clean; entry_patterns reads the list',
          trips(mut(clean3, (pick, '- 排法：P1＋P3\n')), [('Z-LEAD?', 'N0 排法')], 0, has=['gives no reason'])
          and trips(mut(clean3, (pick, '- 排法：P1＋P3＋P7（理由：x）\n')), [('Z-LEAD?', 'N0 排法'), ('Z-LEAD?', 'N0 排法')],
                    0, has=['names 3 patterns', 'combines entrance patterns P1＋P7'])
          and trips(mut(clean3, (pick, '- 排法：P7＋P1（理由：x）\n')), [('Z-LEAD?', 'N0 排法')], 0,
                    has=['combines entrance patterns P7＋P1'])
          and trips(mut(clean3, (pick, '- 排法：P1＋P3（理由：x）\n')), [], 0)
          and entry_patterns(mp) == {'P1', 'P7'} and entry_patterns({'choose': None}) == set())


def layer_checks(tmp, run, check, raw=None):
    """1.6.0: 段0 and 段k.j read, the leaf 分担 gates, the paragraph-layer gates and warnings, skeleton."""
    srcs = ['--sources', '甲档=' + os.path.join(tmp, '甲档.txt')]
    flat = ('- 段1：应收增量来自赊销｜接前：承节题｜事实：E012@甲档:L40\n'
            '- 段2：增量仍小于收入增量｜接前：对照·凭：@甲档:L12｜事实：E013@甲档:L12\n')
    share = next(l for l in GATED.split('\n') if l.startswith('- 分担：“增量来自赊销”')) + '\n'
    s3 = share.replace('“增量小于收入增量”→段2·链环', '“增量小于收入增量”→段2·主干')
    opening = '- 段0：应收增量来自赊销，规模与比较各担一项｜接前：承节题｜事实：无\n'
    sub = ('- 段2.1：比较只用合并口径｜接前：段2·解说｜事实：无\n- 段2.2：口径之外的一例｜接前：段2.1·并列·附加｜事实：无\n')

    def gate(*pairs, **kw):
        t = GATED
        for old, new in pairs:
            if t.count(old) != 1:
                return None, None
            t = t.replace(old, new)
        p = os.path.join(tmp, 'layer-提纲.md')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(t)
        c, o, e = (kw.get('via') or run)(['check-0to1', p, '--json'] + srcs)
        return c, json.loads(o) if o.startswith('[') else None

    def trips(want, has, *pairs, **kw):                            # exactly these findings, the fragments in their whys
        c, f = gate(*pairs)
        return (f is not None and c == kw.get('code', 2) and [(x['code'], x['where']) for x in f] == want
                and all(any(h in x['why'] for x in f) for h in has))
    full = (share, s3), (flat, opening + flat + sub)
    c, f = gate(*full)
    check('Y1 a leaf with 段0, two 主干 rows and 段2.1/段2.2 under 段2 is clean (exit 0)', c == 0 and f == [])
    body = GATED.replace(share, s3).replace(flat, opening + flat + sub + '- 段2.1.1：再下一层｜接前：段2.1\n- 段02：补零\n')
    nf = fields_json(body)['nodes']['N1.2']
    old = fields_json(LIVING)['nodes']['N1.2']['paras']
    check('Y2 fields: k an int for a whole number and the text 2.1 for a sub-row; id, parent, depth; a row three levels '
          'down is read, never dropped; a flat row keeps its old keys and values',
          [(p['k'], p['id'], p['parent'], p['depth']) for p in nf['paras']] == [
              (0, '0', None, 0), (1, '1', None, 1), (2, '2', None, 1), ('2.1', '2.1', '2', 2), ('2.2', '2.2', '2', 2),
              ('2.1.1', '2.1.1', '2.1', 3), (2, '2', None, 1)]
          and [it['child'] for it in nf['share']['items']] == ['段1', '段2']
          and [p['k'] for p in old] == [1, 2] and list(old[0])[:6] == ['k', 'claim', 'follows', 'facts', 'no_split', 'raw']
          and [(p['k'], p['id'], p['parent'], p['depth']) for p in fields_json(LIVING)['nodes']['N1.9']['paras']]
          == [(None, None, None, None)])
    N = 'N1.2'
    check('Y3 Z-SHARE on a leaf with two rows: no 分担; a row uncovered; an unknown row; 卫星; no role; 段0 or 段k.j in it; '
          'a cell not 无', trips([('Z-SHARE', N)], ['has no 分担 row'], (share, ''))
          and trips([('Z-SHARE', N)], ['rows 段2 carry no 分担 item'], (share, share.replace('｜“增量小于收入增量”→段2·链环', '')))
          and trips([('Z-SHARE', N)] * 2, ['names no 段 row of N1.2', 'rows 段2 carry'], (share, share.replace('→段2', '→段9')))
          and trips([('Z-SHARE', N)], ['is ·卫星'], (share, share.replace('段2·链环', '段2·卫星')))
          and trips([('Z-SHARE', N)], ['without a role'], (share, share.replace('段2·链环', '段2')))
          and trips([('Z-SHARE', N)], ['→段0: 段0 and 段k.j take no share'], (share, share.replace('→段1·主干', '→段1·主干｜“开场”→段0·主干')),
                    (flat, opening + flat))
          and trips([('Z-SHARE', N)], ['→段2.1: '], (share, share.replace('→段1·主干', '→段1·主干｜“口径”→段2.1·链环')),
                    (flat, flat + sub))
          and trips([('Z-SHARE', N)], ['重复担 reads “段1与段2”'], (share, share.replace('重复担：无', '重复担：段1与段2'))))
    check('Y4 Z-PARA: 段k.j without its 段k; more than one level; a first sub-row not tied to 段k (段21 and 段2.1 are not '
          '段2), 承段2 is; 段0 takes no sub-rows',
          trips([('Z-PARA', N + ' 段3.1')], ['has no row 段3'], (flat, flat + sub.replace('段2', '段3').split('\n')[0] + '\n'))
          and trips([('Z-PARA', N + ' 段2.1.1')], ['one level down is the limit'],
                    (flat, flat + sub + '- 段2.1.1：再下一层｜接前：段2.1\n'))
          and trips([('Z-PARA', N + ' 段2.1')], ['does not name 段2'], (flat, flat + sub.replace('段2·解说', '承节题')))
          and trips([('Z-PARA', N + ' 段2.1')], ['does not name 段2'], (flat, flat + sub.replace('段2·解说', '段21·解说')))
          and trips([], [], (flat, flat + sub.replace('段2·解说', '承段2')), code=0)
          and trips([('Z-PARA', N + ' 段0.1')], ['takes no sub-rows'], (share, s3),
                    (flat, opening + '- 段0.1：开场的例子｜接前：段0·解说\n' + flat)))
    exp2 = ('对照·凭：@甲档:L12', '段1·并列·解说（例证）·凭：@甲档:L12')
    n0 = '- 展开：上限600字｜本单元写：全篇导语\n'
    n0x = (n0, n0 + '- 段1：现金覆盖短债，第2章立｜接前：承题\n- 段2：账期与应收，第1章立｜接前：段1·并列·解说\n')
    n0g = [(x['code'], x['where']) for x in (gate(n0x, via=raw)[1] or []) if x['where'].startswith('N0 段')]
    check('Y5 Z-PARA: a top row below N0 whose 接前 reads 解说 is refused; 不写成解说, 解说 inside a bracket, a 段k.j and N0 are not'
          ' (1.10.1: on N0 it is the warning Z-SEAT?, S18)',
          trips([('Z-PARA', N + ' 段2')], ['one level down'], exp2)
          and trips([], [], ('对照·凭：@甲档:L12', '段1·对照，不写成解说·凭：@甲档:L12'), code=0)
          and trips([], [], ('对照·凭：@甲档:L12', '段1·对照（解说见段1）·凭：@甲档:L12'), code=0)
          and trips([], [], n0x, code=0) and (raw is None or n0g == [('Z-SEAT?', 'N0 段2')]))
    ref = '｜回指 E021@甲档:L22（写全处N2.1）'
    facts = ('- 事实：写全 E012@甲档:L40、E013@甲档:L12', '- 事实：写全 E012@甲档:L40、E013@甲档:L12' + ref)
    check('Y6 Z-PARA: two 主干 rows without 段0; 段0 citing 写全, or an unmarked anchor the node writes in full; a 回指, '
          'marked or by the node\'s 事实 line, is fine',
          trips([('Z-PARA', N)], ['2 主干 rows and no 段0'], (share, s3))
          and trips([('Z-PARA', N + ' 段0')], ['cites E012@甲档:L40'], (share, s3), (flat, opening.replace('事实：无', '事实：写全 E012@甲档:L40') + flat))
          and trips([('Z-PARA', N + ' 段0')], ['cites E012@甲档:L40'], (share, s3), (flat, opening.replace('事实：无', '事实：E012@甲档:L40') + flat))
          and trips([], [], (share, s3), (flat, opening.replace('事实：无', '事实：回指 E021@甲档:L22（写全处N2.1）') + flat), code=0)
          and trips([], [], (share, s3), facts, (flat, opening.replace('事实：无', '事实：E021') + flat), code=0))
    check('Y7 Z-GIST: a semicolon in a 判断, full-width or ASCII, is hard on any node; one in 限 is not',
          trips([('Z-GIST', N)], ['holds a semicolon'], ('**主旨**：应收增量来自赊销', '**主旨**：应收增量来自赊销；账期未改'))
          and trips([('Z-GIST', 'N1.1')], [], ('**主旨**：账期条款未改', '**主旨**：账期条款未改;结算未改'))
          and trips([], [], ('限：分母为营业收入', '限：分母为营业收入；只看年末'), code=0))
    def rows(n, rel, extra=''):
        sh = '｜'.join('“第%s环”→段%d·%s' % ('一二三四五六七'[k - 1], k, '主干' if k == 1 else '链环') for k in range(1, n + 1))
        return ((share, '- 分担：' + sh + share[share.index('｜遮住测试'):]),
                (flat, ''.join('- 段%d：第%s环｜接前：%s\n' % (k, '一二三四五六七'[k - 1], '承节题' if k == 1 else '段%d·%s' % (k - 1, rel))
                               for k in range(1, n + 1)) + extra))
    weak3 = rows(3, '承接关系')[1]
    again0 = (weak3[0], opening + weak3[1].replace('接前：承节题', '接前：承段0').replace('段1·承接关系', '承段0')
              .replace('段2·承接关系', '承段0（同前）'))
    check('Y8 warnings, exit 0: Z-SHARE? three rows, the later ones all 承接, 并列·附加 or 承段0 (two rows are fine, a 递进 or a '
          '承段0·对照 among them too); Z-DEPTH? six rows and no sub-row (five, or one sub-row, are fine)',
          trips([('Z-SHARE?', N)], ['3 rows after the first'], *rows(4, '并列·附加关系（承接：同类）'), code=0)
          and trips([('Z-SHARE?', N)], [], *rows(4, '承接关系（先后）'), code=0)
          and trips([('Z-SHARE?', N)], ['2 rows after the first'], *rows(3, '承接关系'), code=0)
          and trips([('Z-SHARE?', N)], ['承段0'], rows(3, '')[0], again0, code=0)
          and trips([], [], rows(3, '')[0], (again0[0], again0[1].replace('承段0（同前）', '承段0·对照')), code=0)
          and trips([], [], rows(3, '')[0], (weak3[0], weak3[1].replace('段2·承接关系', '段2·递进')), code=0)
          and trips([], [], *rows(2, '承接关系'), code=0) and trips([], [], *rows(5, '递进'), code=0)
          and trips([('Z-DEPTH?', N)], ['6 rows side by side'], *rows(6, '递进'), code=0)
          and trips([], [], *rows(6, '递进', '- 段6.1：一例｜接前：段6·解说\n'), code=0))
    check('Y9 Z-PARA (hard, 1.6.1): a 段 line no reader takes is refused: indented, 段2-1, full-width digits, a note between '
          'the number and the colon; the same text also standing as a read row does not hide it',
          trips([('Z-PARA', N)], ['2 段 line(s) not read'],
                (flat, flat + '  - 段2.1：比较只用合并口径｜接前：段2·解说\n- 段2-1：另一例｜接前：段2\n'))
          and all(trips([('Z-PARA', N)], ['1 段 line(s) not read'], (flat, flat + x + '\n')) for x in (
              '- 段３：全角｜接前：段2', '- 段3（代收N1收尾）：收拢｜接前：段2', '- 段3〔可舍〕：可舍｜接前：段2',
              '  ' + flat.split('\n')[1],
              '- 段2.1（限定（境内））：仅对境内样本成立｜接前：段2·解说｜事实：无',          # 1.6.2: whatever precedes the colon
              '- 段2.1【限定】：仅对境内样本成立｜接前：段2·解说｜事实：无', '  - 段2.1【限定】：同上',
              '- 段3 收拢｜接前：段2', '  - 段：不拆（轻节点）')))
    ban = '账期未改不写成回款没有压力；不写成因果'
    lim = '限：' + '；'.join('第%d项结论只适用于境内样本' % k for k in range(60))                 # over 600 characters
    card = os.path.join(tmp, 'card-提纲.md')

    def chain(nd, *pairs):
        with open(card, 'w', encoding='utf-8') as fh:
            body = GATED
            for old, new in pairs:
                body = body.replace(old, new) if body.count(old) == 1 else ''
            fh.write(body)
        return run(['chain', card, nd])[1]
    n0_lim, up = ('限：见问题卡Q1、Q2', lim), ('接前：直承N0总题', '接前：直承N0总题｜下游禁改边界：' + ban)
    o = chain('N1.2', n0_lim, up)
    top = o.split('### N0 导语\n')[-1].split('\n')[0]
    none = [chain('N1.2', (up[0], up[0] + x)) for x in ('', '｜下游禁改边界：无', '｜下游禁改边界：<待填>')]
    check('Y11 chain (1.6.1): a distant N0 keeps its 限 whole, over 600 characters, and its 性质与把握, and drops 因; the direct '
          'parent\'s 下游禁改边界 is printed whole, after ｜ or ；, a 无, a placeholder or no bound prints nothing; a child of N0 does '
          'not get N1\'s', lim in top and '｜性质与把握：我们推断·大概率' in top and '因：' not in top
          and '\n- 下游禁改边界（父节点接前）：%s\n- 分担：' % ban in o
          and '（父节点接前）：%s\n' % ban in chain('N1.2', (up[0], up[1].replace('｜下游', '；下游')))
          and all('### N1 回款' in x and '下游禁改边界' not in x for x in none) and '下游禁改边界' not in chain('N2', up))
    one = flat.split('\n')[0] + '\n'
    demoted = one + '- 段1.1：增量仍小于收入增量｜接前：段1·解说｜事实：E013@甲档:L12\n'
    two_on_1 = share.replace('“增量小于收入增量”→段2·链环', '“增量小于收入增量”→段1·主干')
    check('Y12 Z-SHARE (1.6.1): a 分担 left on a leaf with one top row is still read (段1.1·卫星, 段0, 段2 gone), its three cells '
          'are not asked for; the role is matched whole (链环/卫星, 主干兼卫星, 主干（兼卫星）)',
          trips([('Z-SHARE', N)], ['→段1.1: 段0 and 段k.j'], (share, share.replace('→段2·链环', '→段1.1·卫星')), (flat, demoted))
          and trips([('Z-SHARE', N)], ['→段0: 段0 and 段k.j'], (share, share.replace('→段2·链环', '→段0·主干')),
                    (flat, opening + demoted))
          and trips([('Z-SHARE', N)], ['→段2 names no 段 row'], (flat, demoted))
          and trips([('Z-SHARE', N)], ['is ·卫星'], (share, two_on_1.replace('→段1·主干｜遮', '→段1·卫星｜遮')), (flat, demoted))
          and trips([], [], (share, '- 分担：“增量来自赊销”→段1·主干\n'), (flat, demoted), code=0)
          and trips([], [], (share, '- 分担：无子节点，本叶以段行展开\n'), (flat, demoted), code=0)
          and all(trips([('Z-SHARE', N)], ['is ·' + r], (share, share.replace('段2·链环', '段2·' + r)))
                  for r in ('链环/卫星', '主干兼卫星', '主干（兼卫星）')))
    check('Y13 Z-PARA 段0 (1.6.1): 主干 counts top rows, not items: two elements on 段1 need no 段0, two rows do',
          trips([], [], (share, two_on_1), (flat, demoted), code=0)
          and trips([('Z-PARA', N)], ['2 主干 rows and no 段0'], (share, s3)))
    r1, r2 = [x + '\n' for x in flat.split('\n')[:2]]
    s1 = sub.split('\n')[0] + '\n'
    check('Y14 Z-PARA order (1.6.1): 段0 after a row; 段2.1 before 段2; 段1.1 after 段2; a number used twice',
          trips([('Z-PARA', N + ' 段0')], ['stands after 段2'], (share, s3), (flat, flat + opening))
          and trips([('Z-PARA', N + ' 段2.1')], ['stands under 段1: put it after 段2'], (flat, r1 + s1 + r2))
          and trips([('Z-PARA', N + ' 段2.1')], ['stands before 段2'], (flat, s1 + r1 + r2))
          and trips([('Z-PARA', N + ' 段1.1')], ['stands under 段2: put it after 段1'], (flat, flat + s1.replace('段2', '段1')))
          and trips([('Z-PARA', N + ' 段2')], ['a second row is numbered 段2'], (flat, flat + r2))
          and trips([('Z-PARA', N + ' 段2.1')], ['a second row is numbered 段2.1'], (flat, flat + s1 + s1)))
    check('Y15 Z-PARA 接前 (1.6.1): the first 段2.1 opens on 段2 or 承段2; a 段2 in a bracket, after a negation or later in the text '
          'ties nothing',
          all(trips([('Z-PARA', N + ' 段2.1')], ['does not name 段2'], (flat, flat + s1.replace('段2·解说', x)))
              for x in ('承段1（不是段2）', '承段1(不是段2)', '承段1，不是段2', '不承段2', '段1·对照段2', '段2.2·解说'))
          and all(trips([], [], (flat, flat + s1.replace('段2·解说', x)), code=0)
                  for x in ('承段2', '承段2（解说）', '段2，只作限定', '〔暂拟〕承段2：口径', '段2（口径）·解说')))
    waive = '- 段：不拆（写全陈述<=5条、无多维比较网格、无算式或推断）\n'
    check('Y16 Z-PARA (1.6.1): 段：不拆 beside 段0, 段k or 段k.j is refused, before or after them; alone on a light node it stands (G1)',
          trips([('Z-PARA', N)], ['段：不拆 stands beside 段1、段2'], (flat, flat + waive))
          and trips([('Z-PARA', N)], ['beside 段0、段1、段2、段2.1、段2.2'], full[0], (flat, waive + opening + flat + sub)))
    bad = ((share, ''), ('**主旨**：应收增量来自赊销', '**主旨**：应收增量来自赊销；账期未改'), (flat, flat + waive + '  - 段2.1：缩进｜接前：段2\n'))
    new4 = ['Z-GIST', 'Z-SHARE', 'Z-PARA', 'Z-PARA']

    def scoped(*ids, **kw):
        body = GATED
        for old, new in bad + kw.get('more', ()):
            body = body.replace(old, new)
        with open(card, 'w', encoding='utf-8') as fh:
            fh.write(body)
        c, o, e = run(['check-0to1', card, '--json'] + srcs + (['--for-nodes'] + list(ids) if ids else []))
        return c, [(x['code'], x['sev']) for x in json.loads(o)] if o.startswith('[') else e
    soft = [(x + '?', 'warn') for x in new4]
    hard = [(x, 'hard') for x in new4]
    old = ('→N2.1·主干｜遮住测试', '→N2.9·主干｜遮住测试'), ('**主旨**：账期条款未改', '**主旨**：账期条款未改15%')
    check('Y17 check-0to1 --for-nodes (1.6.1): without it the gates of 1.6 are hard on every node; with it only on the named '
          'nodes, warnings elsewhere; the gates of 1.5.0 stay hard on unnamed nodes; an unknown id exits 2',
          scoped() == (2, hard) and scoped(N) == (2, hard) and scoped('N1.1', N) == (2, hard)
          and scoped('N1.1', 'N2.1') == (0, soft)
          and scoped('N1.1', more=old) == (2, [('Z-SWAP', 'hard'), soft[0], soft[1], ('Z-SHARE', 'hard'), ('Z-SHARE', 'hard')]
                                               + soft[2:])
          and scoped('N9')[0] == 2 and 'unknown node id: N9' in scoped('N9')[1])
    with open(card, 'w', encoding='utf-8') as fh:
        fh.write(GATED.replace(flat, '- 段1.1：应收增量来自赊销｜接前：段1·解说｜事实：E012@甲档:L40\n'))
    orphan = [run(['check-0to1', card, '--json'] + srcs + x) for x in ([], ['--for-nodes', 'N1.1'])]
    check('Y18 Z-PARA (1.6.2): an orphan 段1.1 is no plan for a heavy node: hard with and without --for-nodes, on an unnamed node too',
          all(c == 2 and [x['where'] for x in json.loads(o) if x['code'] == 'Z-PARA' and 'has no 段k row' in x['why']] == [N]
              for c, o, _ in orphan)
          and [(x['code'], x['where']) for x in json.loads(orphan[1][1]) if x['sev'] == 'hard'] == [('Z-PARA', N)])
    p = os.path.join(tmp, 'skeleton-提纲.md')
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(GATED.replace(share, s3).replace(flat, opening + flat + sub))
    c, o, e = run(['skeleton', p, 'N1', 'N1.2'])
    c2, o2, e2 = run(['skeleton', p])
    c3, o3, e3 = run(['skeleton', p, 'N9'])
    check('Y10 skeleton: node id and 〔标题〕, 判断, 分担, 段0, 段k and 段k.j one step in, indented by tree depth; no facts, '
          '算式, 消歧; every node without ids; an unknown id exits 2', c == 0 and o.split('\n')[1:] == [
              'N1 〔标题〕回款放缓但账期未改', '  主旨·判断：回款在2026Q3前未失速', '  分担：“账期未改”→N1.1·主干｜“应收增量”→N1.2·链环',
              '  N1.2 应收', '    主旨·判断：应收增量来自赊销', '    分担：“增量来自赊销”→段1·主干｜“增量小于收入增量”→段2·主干',
              '    段0：应收增量来自赊销，规模与比较各担一项', '    段1：应收增量来自赊销', '    段2：增量仍小于收入增量',
              '      段2.1：比较只用合并口径', '      段2.2：口径之外的一例', '']
          and c2 == 0 and '\nN0 导语\n' in o2 and '\n    N1.2 应收\n' in o2 and not re.search('事实|算式|消歧|E012', o2)
          and c3 == 2 and 'N9' in e3 and o3 == '')


MENU_FX = ('# Lead patterns（导语排法）\n\n说明一行。\n\n## 选择与混用\n- 先看材料形状再选。\n'
           '- 入口类（P1、P7）作主，形状类（P3）作辅。\n\n'
           '## P1 入口—陷阱—镜头｜Entry, trap, lens\n**适用**：诱人的价格。\n\n### 小例\n- 段1：入口。\n\n'
           '## P3 全链地图｜Chain map\n**适用**：资金链。\n\n## P9x 不是节\n- 不算。\n\n'
           '## P7 答案先行｜Answer first\n**适用**：月报。答案与主因先行。\n\n')   # 1.4.0 fixture menu


PATH_GOLDENS = [  # captured from the fix-round-3 copy (1.1.0)
    ('FIXTURE N1.1.1', ['chain', '@fixture', 'N1.1.1'], 0,
     '<!-- ancestor chain of N1.1.1, outline_slice.py {V} -->\n{U}\n\n## N0 根主旨\n- 〔标题〕样例根标题\n- 主旨（开头）：根判断。\n- 任务：答决策问题。\n\n### N1 一、外部账户\n- 任务：立排序依据。\n- 关系：和N2，是前提。\n- 顺序：在N2之前。\n\n#### N1.1 （一）零售定价\n- 任务：分渠道。\n'),
    ('BOLD N1.1.1', ['chain', '@bold', 'N1.1.1'], 0,
     '<!-- ancestor chain of N1.1.1, outline_slice.py {V} -->\n{U}\n\n## N0 根主旨\n- 〔标题〕样例根标题\n- 主旨（开头）：根判断。\n- **任务**：答决策问题。\n\n### N1 一、外部账户\n- **任务**：立排序依据。\n- **关系**：和N2，是前提。\n- **顺序：**在N2之前。\n\n#### N1.1 （一）零售定价\n- **任务**：分渠道。\n'),
    ('RULINGS N1.1.1', ['chain', '@rulings', 'N1.1.1'], 0,
     '<!-- ancestor chain of N1.1.1, outline_slice.py {V} -->\n{U}\n\n## N0：样稿\n- 主旨（开头）：根主旨。\n- 任务：答问题。\n\n## N1 导语〔段群〕\n- 〔标题〕无（导语）\n- 主旨（开头）：导语主旨一句。导语第二句。……（全文：node N1）\n- 任务：给答案。\n\n### N1.1 段群：一\n- 主旨（开头）：一。\n- 任务：一。\n- 顺序：一在前。\n'),
    ('CHAIN N1.1.1 N1.2', ['chain', '@chain', 'N1.1.1', 'N1.2'], 0,
     '<!-- ancestor chain of N1.1.1 N1.2, outline_slice.py {V} -->\n{U}\n\n## N0 根\n- 主旨（开头）：根判断第一句。根判断第二句！……（全文：node N0）\n- 任务：答决策问题。\n\n## N1 一、甲〔标题〕\n- **任务**：立排序依据。\n- 关系（对上一级）：和N0，通过排序依据，是主张与支持\n- **顺序**：甲在乙之前。\n\n### N1.1 段群：甲一\n- 主旨（开头）：甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一甲一……（全文：node N1.1）\n- 任务：分渠道。\n- 关系（对上一级）：和N1，通过分渠道，是论断与支持\n- 顺序：甲一放第一。\n'),
    ('CLOSES N1.1 (收尾 lines stay out)', ['chain', '@closes', 'N1.1'], 0,
     '<!-- ancestor chain of N1.1, outline_slice.py {V} -->\n{U}\n\n## N0 根\n- 主旨（开头）：根。\n- 任务：答问题。\n\n## N1 一、甲〔标题〕\n- **任务**：立甲。\n- **顺序**：甲在前。\n'),
    ('nodes --check CLOSES (no --closes)', ['nodes', '@closes', '--check'], 0,
     'N0\t0\t根\nN1\t1\t一、甲〔标题〕\nN1.1\t2\t段群：甲一\nN1.2\t2\t段群：甲二\nN1.3\t2\t段群：甲三\nN1.3.1\t3\t段群：甲三一\nN1.3.2\t3\t段群：甲三二\nN2\t1\t二、乙\nN2.1\t2\t段群：乙1\nN2.2\t2\t段群：乙2\nN2.3\t2\t段群：乙3\nN3\t1\t三、丙\nN3.1\t2\t段群：丙1\nN3.2\t2\t段群：丙2\nN3.3\t2\t段群：丙3\nN4\t1\t四、丁\nN4.1\t2\t段群：丁1\nN4.2\t2\t段群：丁2\nN4.3\t2\t段群：丁3\nN5\t1\t五、戊\nN5.1\t2\t段群：戊1\nN5.2\t2\t段群：戊2\nN5.3\t2\t段群：戊3\nN6\t1\t六、己\nN6.1\t2\t段群：己1\nN6.2\t2\t段群：己2\nN6.3\t2\t段群：己3\ncheck: 27 node blocks, 27 with a **主旨** line, 0 duplicate ids\n'),
]


def path_regressions(tmp, run, check, flag=('--path',), usage=None):
    """P1 byte-for-byte regressions: chain with flag (staged: --path) and nodes --check without --closes print what
    the fix-round-3 copy printed with no flag, the usage line being this version's (R13).  Run against
    that copy with flag=() and usage=<its usage line> they pass there."""
    texts = {'fixture': FIXTURE, 'bold': BOLD, 'chain': CHAIN, 'rulings': RULINGS, 'closes': CLOSES}
    paths = {}
    for name, text in texts.items():
        paths['@' + name] = os.path.join(tmp, 'rg-%s-提纲.md' % name)
        with open(paths['@' + name], 'w', encoding='utf-8') as fh:
            fh.write(text)
    for name, argv, code, want in PATH_GOLDENS:
        argv = [paths.get(x, x) for x in argv]
        c, o, e = run(argv + (list(flag) if argv[0] == 'chain' else []))
        check('P1 regression %s: byte for byte as the fix-round-3 copy (usage line aside)' % name, c == code
              and o == want.replace('{V}', VERSION).replace('{U}', usage or CHAIN_USAGE))


def new_checks(tmp, run, check):
    """The 1.1.0 assertions.  Each holds a positive part that 1.0.1 cannot print, so each fails on 1.0.1;
    run(argv) -> (exit code, stdout, stderr) may run another script (the before/after proof)."""
    paths = {}
    for name, text in (('bold', BOLD), ('chain', CHAIN)):
        paths[name] = os.path.join(tmp, name + '-提纲.md')
        with open(paths[name], 'w', encoding='utf-8') as fh:
            fh.write(text)

    def block(o, nd):  # the chain lines of one ancestor
        m = re.search(r'^#{2,6} %s(?![0-9.]).*?(?=^#{2,6} N|\Z)' % re.escape(nd), o, re.M | re.S)
        return m.group(0) if m else ''

    def counts(o):
        got = [FIELD_COUNT_RE.match(l) for l in o.splitlines()]
        return [sum(1 for m in got if m and m.group(1) == k) for k in ('任务', '顺序', '关系')]

    c, o, e = run(['view', paths['bold']])
    check('1.1 view, bold spelling: 任务/顺序/关系 lines 5/2/3, as the plain fixture', c == 0
          and counts(o) == [5, 2, 3] and '- **任务**：分渠道。' in o and '- **关系**：和N2，是前提。' in o)
    c, o, e = run(['chain', paths['bold'], 'N1.1.1', '--path'])
    check('1.1 chain, bold spelling: 任务 lines and the edge 顺序 line', c == 0 and '- **任务**：分渠道。' in o
          and '- **任务**：立排序依据。' in o and '- **顺序：**在N2之前。' in o)

    c, o, e = run(['chain', paths['chain'], 'N1.1.1', '--path'])
    lines = o.splitlines()
    check('1.1 chain: usage line right after the comment line', c == 0 and len(lines) > 1 and lines[1] == CHAIN_USAGE)
    check('1.1 chain: bold task line of an ancestor', '- **任务**：立排序依据。' in o)
    check('1.1 主旨 opening: asides cut (nested too), cut after the second sentence end, pointer',
          '- 主旨（开头）：根判断第一句。根判断第二句！……（全文：node N0）' in o and '旁注' not in o)
    check('1.1 主旨 opening: 200-character cap, pointer',
          '- 主旨（开头）：' + '甲一' * 100 + '……（全文：node N1.1）' in o)
    check('1.1 主旨 opening: only untitled ancestors (N0, N1.1), none for N1 (〔标题〕 in its heading)',
          o.count('主旨（开头）') == 2 and '主旨（开头）' not in block(o, 'N1') and '甲的主旨' not in o)
    check('1.1 关系: several clauses in one line, only the one naming the parent',
          '- 关系（对上一级）：和N0，通过排序依据，是主张与支持' in block(o, 'N1') and '和N2，通过先后' not in o)
    check('1.1 关系: one clause per line (continuation line); N1.2 is not N1',
          '- 关系（对上一级）：和N1，通过分渠道，是论断与支持' in block(o, 'N1.1') and '和N1.2，通过渠道' not in o)
    check('1.1 顺序 on an edge: first child (N1 over N1.1, N1.1.1) and only child (N1.1 over N1.1.1)',
          '- **顺序**：甲在乙之前。' in block(o, 'N1') and '- 顺序：甲一放第一。' in block(o, 'N1.1')
          and '树根' not in o)

    c, o, e = run(['chain', paths['chain'], 'N1.2', '--path'])
    check('1.1 顺序: a middle child gets no 顺序 line of its parent (关系 clause still there)', c == 0
          and '- 关系（对上一级）：和N0，通过排序依据，是主张与支持' in o and '甲在乙之前' not in o)
    c, o, e = run(['chain', paths['chain'], 'N1.3.2', '--path'])
    check('1.1 顺序: last of last, two levels up (N1 and N1.3 both print theirs)', c == 0
          and '- **顺序**：甲在乙之前。' in block(o, 'N1') and '- **顺序：**甲三放最后。' in block(o, 'N1.3'))
    check('1.1 关系: no exact parent token (N11, N1.3.1 are not N1) -> the 关系 line verbatim; short 主旨, no pointer',
          '- 关系：和N11，通过错号，是比较与对照；和N1.3.1，通过子段，是总述与展开' in block(o, 'N1.3')
          and '关系（对上一级）：和N11' not in o and '- 主旨（开头）：甲三短句。\n' in o and '甲三短句。……' not in o)
    c, o, e = run(['chain', paths['chain'], 'N1.3.1', '--path'])
    check('1.1 顺序: last then first is no edge for N1; first child is an edge for N1.3', c == 0
          and '甲在乙之前' not in o and '- **顺序：**甲三放最后。' in block(o, 'N1.3'))
    c, o, e = run(['chain', paths['chain'], 'N2.1', '--path'])
    check('1.1 K-OS-1: a 〔标题〕 line repeating the heading is dropped, and that ancestor gets no 主旨 opening',
          c == 0 and '## N2 二、乙' in o and '〔标题〕' not in o and '主旨（开头）' not in block(o, 'N2')
          and '- 主旨（开头）：根判断第一句。' in o)
    check('1.1 关系: one clause per 关系 line, the parent one kept; only child gets 顺序',
          '- 关系（对上一级）：和N0，通过收束，是归纳与综合' in o and '和N1，通过对照' not in o
          and '- 顺序：乙放最后。' in o)


WORK_FIG = ('\n## 配图表\n| 图号 | 关键点 | 取自 | 节点 |\n|---|---|---|---|\n| 表1 | 覆盖表：现金对短债 | 自画 | N2.1 |\n')
WORK_ROW = '| 甲公司 | 合并报表主体@甲档:L1 | 甲公司 | 甲集团 |\n'


def work_checks(tmp, run, check):
    """1.7.0 (upgrade P4, P3): the three warnings of gate (h) on GATED mutations, each with negatives (exit 0 throughout,
    the clean outline still has no finding: G1); the claims view on the clean GATED outline."""
    def put(name, text):
        p = os.path.join(tmp, name)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return p

    def mut(*pairs):
        t = GATED
        for old, new in pairs:
            if t.count(old) != 1:
                return ''
            t = t.replace(old, new)
        return t

    def found(text):  # (exit code, [(code, where, line)])
        c, o, e = run(['check-0to1', put('work-提纲.md', text), '--json', '--sources', '甲档=' + put('甲档.txt', GATED_SRC)])
        try:
            return c, [(x['code'], x['where'], x['line']) for x in json.loads(o)]
        except ValueError:
            return c, None

    def at(text, s):  # file line of the line holding s
        return next(i for i, l in enumerate(text.split('\n'), 1) if s in l)

    t1 = mut(('段1：应收增量来自赊销｜', '段1：应收增量来自赊销，答Q1、Q2｜'))
    t2 = mut(('本单元写：全篇导语', '本单元写：全篇导语。第1段答Q1｜末段答 Q2，并写改判条件'))
    t3 = mut(('段2：增量仍小于收入增量｜', '段2：增量仍小于收入增量，答Q2–Q4｜'))
    neg = mut(('本单元写：全篇导语', '本单元写：全篇导语。第1段答Q1｜末段写还没看见的事'),
              ('段2：增量仍小于收入增量｜', '段2：增量仍小于收入增量，答Q2，改判见N2｜'))
    check('W1 Z-PARAQ? (1a): a 段 row answering Q1、Q2, a range 答Q2–Q4, and N0\'s older 展开 plan whose 末段 carries 答Q2 '
          'with the reversal condition warn at their own line (exit 0); one Q per row, or 改判 off N0 without 全篇, pass',
          found(t1) == (0, [('Z-PARAQ?', 'N1.2 段1', at(t1, '段1：应收增量来自赊销'))])
          and found(t3) == (0, [('Z-PARAQ?', 'N1.2 段2', at(t3, '段2：增量仍小于收入增量'))])
          and found(t2) == (0, [('Z-PARAQ?', 'N0 展开 末段', at(t2, '本单元写：全篇导语'))]) and found(neg) == (0, []))
    f1 = GATED.replace(WORK_ROW, WORK_ROW + '| 覆盖表 | 现金对短债 | 覆盖表 | 覆盖矩阵 |\n| 资产负债表 | 年报 | 资产负债表 | 账本 |\n')
    f4 = GATED.replace(WORK_ROW, WORK_ROW + '| 全球融资压力监测表 | 监测 | 全球融资压力监测表 | 监测矩阵 |\n| AI融资表 | 融资 | AI融资表 | 融资矩阵 |\n')
    f2 = f1.replace('\n## 3. 关键边表', WORK_FIG + '\n## 3. 关键边表')
    f3 = f1.replace('- 段1：不受限现金足以覆盖短债｜', '- 图表：表1 覆盖表（自画）\n- 段1：不受限现金足以覆盖短债｜')
    check('W2 Z-FIGNAME? (1b): a name-table name ending in 表 that no figure/table list names warns at its name-table '
          'line; a 配图表 row or a node\'s 图表： line naming it passes; 资产负债表 is no figure name',
          found(f1) == (0, [('Z-FIGNAME?', '名字表', at(f1, '| 覆盖表 |'))]) and found(f2) == (0, [])
          and found(f3) == (0, []))
    check('W2b Z-FIGNAME? (review R5): a coined name of nine characters and one with Latin letters warn too',
          found(f4) == (0, [('Z-FIGNAME?', '名字表', at(f4, '| 全球融资压力监测表 |')), ('Z-FIGNAME?', '名字表', at(f4, '| AI融资表 |'))]))
    w1 = mut(('现金覆盖短债｜因：不受限现金大于短期借款', '现金覆盖短债｜因：根判断要求不受限现金大于短期借款'),
             ('- 段1：不受限现金足以覆盖短债｜', '- 段1：门槛按Q1，不受限现金足以覆盖短债｜'),
             ('→固定写法：合并口径应收', '→固定写法：开篇第二问里的合并口径应收'))
    w2 = mut(('现金覆盖短债｜因：不受限现金大于短期借款', '现金覆盖短债｜因：银行自主判断，不写主判断，Q4指引下不受限现金大于短期借款'),
             ('→固定写法：合并口径应收', '→固定写法：主判断里的合并口径应收'),
             (WORK_ROW, WORK_ROW + '| 主判断 | 全篇 | 主判断 | 核心判断 |\n'))
    check('W3 Z-WORD? (1c): 根判断 in a 主旨 因, a Q-id next to 按 in a 段 claim, 开篇第二问 in an M row\'s 用： wording warn '
          'at their rows; 自主判断, a negated word, a quarter (Q4指引), a 答Q/见Q pointer (G1) and a word the name table '
          'publishes (本篇写法) pass',
          found(w1) == (0, [('Z-WORD?', 'N1.1 M1', at(w1, '开篇第二问里')), ('Z-WORD?', 'N2', at(w1, '因：根判断要求')),
                            ('Z-WORD?', 'N2.1 段1', at(w1, '门槛按Q1'))])
          and found(w2) == (0, []))
    c, o, e = run(['claims', put('claims-提纲.md', GATED + '\n##### N2.1.1 子项\n- **主旨**：子项｜因：甲｜限：乙\n'
                                 '- 消歧：无（六类已查）\n- 消歧：同名｜E021@甲档:L22｜“现金”→固定写法：货币资金｜禁写：存款\n')])
    want = ['## 问题卡', '- Q1｜短债能否靠现金覆盖｜门槛：现金覆盖短债1.0倍｜分母：短期借款30.0亿元@甲档:L30，新增额不入分母｜'
            '窗口：2025年末至2026年中报', '- Q2｜账龄是否拉长｜门槛：一年以上应收出现增加｜分母：（无）｜窗口：2026年中报',
            '## N0 导语', '- 〔标题〕无（导语不设标题）', '- 主旨：甲公司2025年末短债可由现金覆盖',
            '  - 因：甲档第2期账期条款未改，回款节奏与FY25同口径持平', '  - 限：见问题卡Q1、Q2', '  - 性质与把握：我们推断·大概率',
            '### N1 回款', '#### N1.1 账期', '- M1｜用：合并口径应收', '#### N1.2 应收', '  - 限：分母为营业收入', '### N2 偿债',
            '#### N2.1 现金覆盖', '##### N2.1.1 子项', '（3 级节点，只列 M 行）', '- M1｜用：货币资金']
    lines = o.split('\n')
    check('W4 claims (P3): the card\'s 门槛/分母/窗口 per Q; N0 and every level-1 and level-2 node with 〔标题〕 and 主旨 split '
          'into 判断, 因, 限, 性质与把握; every M row\'s 用： wording (a level-3 node only for its M rows, M numbered past a '
          '无 row as pack_node does); no counts, no 段 or 事实 rows',
          c == 0 and lines[0].startswith('<!-- claims view, outline_slice.py %s' % VERSION)
          and all(x in lines for x in want) and [x for x in lines if x in want] == want
          and '字' not in o and '段1' not in o and '事实' not in o and '子项' in o and '甲' in o.split('##### N2.1.1')[0])
    x = mut((WORK_ROW, WORK_ROW + '| 根判断 | 全篇 | 全篇的判断（第一次写明） | 总判断 |\n'
                                  '| 全篇结论 | 全篇 | 全篇结论 | 主判断、Q12 |\n'
                                  '| 两条线 | 两条合同链 | 之后写“两条线”，所指回指N0，不另立含义 | 双链、与写全处拼接 |\n'),
            ('现金覆盖短债｜因：不受限现金大于短期借款', '现金覆盖短债｜因：根判断要求不受限现金大于短期借款'),
            ('- 段1：不受限现金足以覆盖短债｜', '- 段1：门槛按Q1，主判断成立，不受限现金足以覆盖短债｜'),
            ('→固定写法：合并口径应收', '→固定写法：开篇第二问里的合并口径应收'))
    c, o, e = run(['work-words', put('ww-提纲.md', x)])
    c2, o2, _ = run(['work-words', put('ww-提纲.md', x), '--line'])
    c3, o3, e3 = run(['work-words', put('ww0-提纲.md', '# 无词-提纲\n\n## N0：导语\n\n- **主旨**：甲公司短债可由现金覆盖。\n')])
    check('W5 work-words (1.8.0, ex-ante list): every working word of the outline once, H1 forms in table order, then '
          '第N问 forms, then Q-ids; the published 本篇写法 of a row naming the word in 名字 or 不许用 (Q1 is not Q12), else '
          '"no published form" (a 本篇写法 cell whose prose mentions 回指, a ban phrase holding 写全处: nothing); --line '
          'is the block 5 line; an outline with none prints nothing (exit 0)',
          c == 0 and o.split('\n') == ['根判断 → “全篇的判断（第一次写明）”', '主判断 → “全篇结论”',
                                       '开篇第二问 → ' + NO_PUBLISHED, '问题卡 → ' + NO_PUBLISHED,
                                       '写全处 → ' + NO_PUBLISHED, '回指 → ' + NO_PUBLISHED, 'Q1 → ' + NO_PUBLISHED, '']
          and '7 working word(s)' in e and '2 with a published form' in e
          and c2 == 0 and o2 == work_words_line(outline_work_words(x)) + '\n'
          and o2.startswith('- Outline working words, never in the body: 根判断、主判断、开篇第二问、问题卡、写全处、回指、Q1; '
                            'write instead: 根判断 → “全篇的判断（第一次写明）”, 主判断 → “全篇结论”; no published form '
                            'for 开篇第二问、问题卡、写全处、回指、Q1: say each in plain words')
          and c3 == 0 and o3 == '' and '0 working word(s)' in e3 and work_words_line([]) is None)


SEAT_CODES = ('Z-SEAT?', 'Z-FENCE?', 'Z-OPEN?')


def pre110(run):
    """run() for the fixtures written before 1.10.0: the gate-i warnings (SEAT_CODES) are dropped from check-0to1's
    JSON, text lines and stderr count, so the older assertions keep testing the gates they were written for; gate i
    and `pack` are tested by seat_checks on their own (warnings never change the exit code)."""
    def wrapped(argv):
        c, o, e = run(argv)
        if 'check-0to1' not in argv and '--check-0to1' not in argv:
            return c, o, e
        if o.startswith('['):
            got = json.loads(o)
            keep = [x for x in got if x['code'] not in SEAT_CODES]
            drop, o = len(got) - len(keep), json.dumps(keep, ensure_ascii=False, indent=1) + '\n'
        else:
            ls = o.splitlines(True)
            keep = [x for x in ls if not x.startswith(tuple(k + ' ' for k in SEAT_CODES))]
            drop, o = len(ls) - len(keep), ''.join(keep)
        if drop:
            e = re.sub(r'(\d+) warnings', lambda m: '%d warnings' % (int(m.group(1)) - drop), e, count=1)
        return c, o, e
    return wrapped


def seat_checks(tmp, run, check):
    """1.10.0: `pack` (seat lines, 〔守不念〕), the 承段k“…” form, the gate-i warnings Z-SEAT?, Z-FENCE?, Z-OPEN?.  CLI only,
    so the same checks run against an older outline_slice (red there)."""
    src = os.path.join(tmp, 'seat-甲档.txt')
    with open(src, 'w', encoding='utf-8') as fh:
        fh.write(GATED_SRC)
    srcs = ['--sources', '甲档=' + src]
    share = next(l for l in GATED.split('\n') if l.startswith('- 分担：“增量来自赊销”')) + '\n'
    s3 = share.replace('“增量小于收入增量”→段2·链环', '“增量小于收入增量”→段2·主干')
    flat = ('- 段1：应收增量来自赊销｜接前：承节题｜事实：E012@甲档:L40\n'
            '- 段2：增量仍小于收入增量｜接前：对照·凭：@甲档:L12｜事实：E013@甲档:L12\n')
    opening = '- 段0：应收增量来自赊销，规模与比较各担一项｜接前：承节题｜事实：无\n'
    sub = '- 段2.1：比较只用合并口径｜接前：承段2“仍小于收入”｜事实：无\n'
    s3q = s3.replace('“增量来自赊销”', '“增量 来自赊销”').replace('“增量小于收入增量”', '“来自赊销”')

    def put(name, *pairs):
        t = GATED
        for old, new in pairs:
            if t.count(old) != 1:
                return None
            t = t.replace(old, new)
        p = os.path.join(tmp, name)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(t)
        return p

    def seats(*pairs, **kw):                       # (exit code, [(code, where)] of gate i, whys of gate i, all findings)
        p = put('seat-提纲.md', *pairs)
        c, o, e = run(['check-0to1', p, '--json'] + srcs) if p else (None, '', '')
        f = json.loads(o) if o.startswith('[') else []
        g = [x for x in f if x['code'] in SEAT_CODES and x['where'].startswith(kw.get('node', 'N1.2'))]
        return c, [(x['code'], x['where']) for x in g], ' '.join(x['why'] for x in g), f
    base = (share, s3q), (flat, opening + flat + sub)
    c, g, w, f = seats(*base)
    check('S1 gate i: the leaf N1.2 with 分担 elements quoted from its 判断 (whitespace aside), a 承段2“…” sub-row and a '
          'content 段0 has no gate-i finding (an element not in it is Z-SEAT?); the quoted 接前 counts as naming 段2 (no '
          'Z-PARA); exit 0',
          c == 0 and g == [] and not [x for x in f if x['sev'] == 'hard']
          and seats((share, s3q.replace('“来自赊销”', '“收入增量”')), base[1])[:2] == (0, [('Z-SEAT?', 'N1.2')]))
    c, g, w, f = seats((share, s3), base[1], node='N')
    check('S2 Z-SEAT? (a) on every node: an element not verbatim in its own node\'s 主旨 判断 (N0 ×2, N1 ×2, N1.2 ×1, '
          'N2 ×1), warnings only, exit 0', c == 0 and g == [('Z-SEAT?', x) for x in ('N0', 'N0', 'N1', 'N1', 'N1.2', 'N2')]
          and '“增量小于收入增量”→段2 is not a verbatim part of the 主旨 判断 “应收增量来自赊销”' in w)
    old = seats((share, s3q), (flat, opening + flat + sub.replace('承段2“仍小于收入”', '段2·解说')
                              + '- 段2.2：口径之外的一例｜接前：段2.1·并列·附加｜事实：无\n'))
    wrong = seats((share, s3q), (flat, opening + flat + sub.replace('仍小于收入', '收入增量很大')))
    other = seats((share, s3q), (flat, opening + flat + sub.replace('承段2“仍小于收入”', '承段1“应收增量”')))
    check('S3 Z-SEAT? (b): 段2·解说 and 段2.1·并列·附加 (old forms, still read: no Z-PARA) warn on each sub-row; a quote '
          'not in 段2\'s 判断 warns; 承段1“…” under 段2 warns and is the hard Z-PARA it was',
          old[0] == 0 and old[1] == [('Z-SEAT?', 'N1.2 段2.1'), ('Z-SEAT?', 'N1.2 段2.2')] and 'quotes no words of 段2' in old[2]
          and wrong[0] == 0 and wrong[1] == [('Z-SEAT?', 'N1.2 段2.1')] and '“收入增量很大” is not a verbatim part' in wrong[2]
          and other[0] == 2 and other[1] == [('Z-SEAT?', 'N1.2 段2.1')] and 'sits under 段2' in other[2]
          and [x['where'] for x in other[3] if x['code'] == 'Z-PARA'] == ['N1.2 段2.1'])
    fence = seats((share, s3q), (flat, opening + flat.replace('对照·凭：@甲档:L12', '对照·凭：@甲档:L12（增量不读成坏账）')
                                + sub.replace('仍小于收入', '仍小于收入')))
    quoted_ = seats((share, s3q), (flat, opening + flat + sub.replace('承段2“仍小于收入”', '承段2“仍小于收入”（凭：不等于）')))
    node_fence = seats((share, s3q), (flat, opening + flat + sub),
                       ('- 接前：因果·账期延长导致应收增加·凭：@甲档:L41\n',
                        '- 接前：因果·账期延长导致应收增加·凭：@甲档:L41｜下游禁改边界：增量不与存量相加\n'))
    check('S4 Z-FENCE?: 不读成 (不等于 too) in a 段 row\'s 接前 warns at the row, exit 0; a node 接前\'s 下游禁改边界 is the '
          'right home and does not', fence[0] == 0 and fence[1] == [('Z-FENCE?', 'N1.2 段2')] and '“不读成”' in fence[2]
          and quoted_[1] == [('Z-FENCE?', 'N1.2 段2.1')] and node_fence[:2] == (0, []))
    op = seats((share, s3q), (flat, opening.replace('应收增量来自赊销，规模与比较各担一项', '先写规模再写比较，两段分写') + flat))
    op2 = seats((share, s3q), (flat, opening.replace('应收增量来自赊销，规模与比较各担一项', '应收增量来自赊销，规模与比较两段分写')
                              + flat))
    content = seats((share, s3q), (flat, opening.replace('应收增量来自赊销', '应收增量先降再升') + flat))
    check('S5 Z-OPEN?: a 段0 saying how the section is written (先写……再写, 分写) warns, exit 0; 先降再升 (content) does not',
          op[:2] == (0, [('Z-OPEN?', 'N1.2 段0')]) and '“先写规模再写”' in op[2] and op2[:2] == (0, [('Z-OPEN?', 'N1.2 段0')])
          and content[:2] == (0, []))
    note_fact = '- 事实：写全 E012@甲档:L40、E013@甲档:L12\n'
    pk = put('pack-提纲.md', (share, s3), (flat, opening + flat.replace('事实：E013@甲档:L12', '事实：E013@甲档:L12、E014')
                                          + sub + '- 图：图1｜段2后｜看：增量与收入｜据：自画@甲档:L12；不是全部应收\n'),
             (note_fact, note_fact.rstrip('\n') + '｜入注 E014@甲档:L13（图1注）\n'),
             ('- 消歧：无（六类已查）\n', '- 消歧：条件｜E013@甲档:L12｜“仅含合并范围内应收”→固定写法：合并口径应收｜禁写：全部应收\n'),
             ('- 接前：因果·账期延长导致应收增加·凭：@甲档:L41\n',
              '- 接前：因果·账期延长导致应收增加·凭：@甲档:L41｜下游禁改边界：增量不与存量相加\n'))
    c, o, e = run(['pack', pk, 'N1.2', 'N1.1'])
    ls = o.split('\n')
    s1 = '段1｜担：“增量来自赊销”｜接前：承节题｜守不写：增量不与存量相加〔守不念〕｜入注：无'
    s2 = ('段2｜担：“增量小于收入增量”｜接前：对照·凭：@甲档:L12｜守不写：全部应收；增量不与存量相加〔守不念〕'
          '｜入注：E014→图1注')
    check('S6 pack: a comment line, the blocks in document order, a seat line right before each top row 段k (担 the 分担 '
          'element, 接前, 守不写 = the cited 消歧 禁写 and the 下游禁改边界, never the figure\'s 不能怎样读 (1.10.1); 入注 anchor→'
          'destination), none before 段0 or 段2.1; exit 0', c == 0 and ls[0].startswith('<!-- writer slice of N1.2 N1.1, '
          'outline_slice.py %s' % VERSION) and o.index('#### N1.1 ') < o.index('#### N1.2 ')
          and ls[ls.index('- 段1：应收增量来自赊销｜接前：承节题｜事实：E012@甲档:L40') - 1] == s1
          and ls[ls.index('- 段2：增量仍小于收入增量｜接前：对照·凭：@甲档:L12｜事实：E013@甲档:L12、E014') - 1] == s2
          and sum(1 for x in ls if re.match(r'段[0-9.]+｜担：', x)) == 2)
    check('S7 pack: 〔守不念〕 after the 消歧 禁写 cells (N1.1 and N1.2) and the 下游禁改边界 cell; the figure row\'s '
          '不能怎样读 is for the reader and stays unmarked (1.10.1); `node` stays verbatim; an unknown id exits 2',
          '｜禁写：全部应收〔守不念〕' in o and o.count('禁写：全部应收〔守不念〕') == 2
          and '- 接前：因果·账期延长导致应收增加·凭：@甲档:L41｜下游禁改边界：增量不与存量相加〔守不念〕' in ls
          and '- 图：图1｜段2后｜看：增量与收入｜据：自画@甲档:L12；不是全部应收' in ls
          and '〔守不念〕' not in run(['node', pk, 'N1.2'])[1] and run(['pack', pk, 'N9'])[0] == 2)
    chain_ = seats(('回款节奏与FY25同口径持平', '回款未失速'), node='N0')
    expl = ('- 展开：上限600字｜本单元写：全篇导语\n', '- 展开：上限600字｜本单元写：全篇导语\n- 段1：现金覆盖短债，第2章立｜接前：承题\n'
            '- 段2：账期与应收，第1章立｜接前：段1·并列·解说\n')
    check('S9 Z-SEAT? on N0 (1.10.1, FX1 C-F1, C-F6): an element quoted from N0\'s 因 has a seat (N1\'s 因 still does not '
          'count, S2); an N0 top row whose 接前 reads 解说 warns, 段1·递进 does not; exit 0',
          chain_[:2] == (0, [('Z-SEAT?', 'N0')]) and '“现金覆盖短债”' in chain_[2] and 'or its 因' in chain_[2]
          and seats(expl, node='N0 段')[:2] == (0, [('Z-SEAT?', 'N0 段2')])
          and 'reads 解说' in seats(expl, node='N0 段')[2]
          and seats((expl[0], expl[1].replace('段1·并列·解说', '段1·递进')), node='N0 段')[:2] == (0, []))
    one = put('pack1-提纲.md')
    c, o, e = run(['pack', one, 'N2'])
    check('S8 pack on a node with no 段 row and nothing kept: the block verbatim after the comment line',
          c == 0 and o.split('\n', 1)[1] == run(['node', one, 'N2'])[1])


def upgrade_checks(check):
    text = ('## N0 根\n- 主旨：融资约束影响现金流｜因：收入回款慢\n'
            '- 分担：“现金流”→N1；“出处”→N8；“注解”→N9｜无人担：无｜重复担：无｜子项合计仍证不出：无\n'
            '### N1 正文\n- 主旨：现金流趋紧\n- 段1：现金流趋紧｜接前：承题\n'
            '- 段1.1：回款影响现金流｜接前：承段1“错误引文”\n'
            '### N8 出处清单\n- 主旨：辅助资料\n- 分担：“出处”→段1｜无人担：无｜重复担：无｜子项合计仍证不出：无\n'
            '### N9 口径与注解\n- 主旨：辅助资料\n- 分担：“注解”→段1｜无人担：无｜重复担：无｜子项合计仍证不出：无\n')
    fs = [x for x in gate_findings(text) if x['code'] == 'Z-SEAT?']
    check('upgrade auxiliary branches excluded, body misquote retained at exact row',
          len(fs) == 1 and fs[0]['where'] == 'N1 段1.1' and fs[0]['line'] == 7)
    f = fields_json(text)['nodes']['N1']
    f['paras'][1]['follows'] = '承段1'
    check('upgrade legacy attachment advice distinguished from misquote',
          'legacy attachment' in seat_findings('N1', f)[0][2] and 'legacy attachment' not in fs[0]['why'])
    check('upgrade economic sequences are not layout openings',
          all(not OPEN_RE.search(x) for x in ('现金先进入银行再转给企业', '先融资再给供应商', '先回答需求再列入资产')))
    block = ['### N1 正文', '- 段1：现金流趋紧｜接前：承题', '- 段1.1：回款变慢｜接前：承段1“现金流”']
    packed = '\n'.join(pack_block(block))
    check('upgrade pack has one S14 cue and host/note exit', packed.count('<!-- S14:') == 1
          and 'basis-only' in packed and 'writer draft' in packed and 'note relocation' in packed)


def run(argv):
    """main(argv) in-process -> (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = main(argv)
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 2
    return code, out.getvalue(), err.getvalue()


def self_test():
    print('== outline_slice self-test %s' % VERSION)
    results = []

    def check(name, cond):
        results.append(bool(cond))
        print('%s: %s' % ('PASS' if cond else 'FAIL', name))

    with tempfile.TemporaryDirectory() as tmp:
        good = os.path.join(tmp, '样例-提纲.md')
        with open(good, 'w', encoding='utf-8') as fh:
            fh.write(FIXTURE)
        nogist = os.path.join(tmp, 'nogist-提纲.md')
        with open(nogist, 'w', encoding='utf-8') as fh:
            fh.write(FIXTURE.replace('- **主旨**：缓冲先到期。\n', ''))
        notable = os.path.join(tmp, 'notable-提纲.md')
        with open(notable, 'w', encoding='utf-8') as fh:
            fh.write(re.sub(r'\| 名字 \|.*?\n\n', '', FIXTURE, flags=re.S))
        unit = os.path.join(tmp, 'unit.md')
        with open(unit, 'w', encoding='utf-8') as fh:
            fh.write('正文写到缓冲与外部账户。\n')

        c, o, e = run(['nodes', good, '--check'])
        rows = [l.split('\t') for l in o.splitlines() if '\t' in l]
        check('nodes --check: 5 blocks = 5 主旨 lines, exit 0', c == 0 and len(rows) == 5
              and 'check: 5 node blocks, 5 with a **主旨** line, 0 duplicate ids' in o)
        check('nodes: ids, depths, heading text', [r[:2] for r in rows] == [
            ['N0', '0'], ['N1', '1'], ['N1.1', '2'], ['N1.1.1', '3'], ['N2', '1']]
            and rows[1][2] == '一、外部账户')
        c, o, e = run(['nodes', nogist, '--check'])
        check('nodes --check: block without 主旨 exits 2 and is named', c == 2 and 'N2' in e)

        c, o, e = run(['node', good, 'N2', 'N1.1'])
        check('node: verbatim blocks in document order', c == 0
              and o.index('#### N1.1 ') < o.index('### N2 ') and '- 展开：一段。' in o
              and '##### N1.1.1' not in o)
        check('node: a non-node ## section ends the tree', '开放问题' not in o and '不属于' not in o)
        c, o, e = run(['node', good, 'N1', 'N9.9'])
        check('node: unknown id exits 2', c == 2 and 'N9.9' in e and o == '')

        c, o, e = run(['chain', good, 'N1.1.1', '--path'])
        lines = o.splitlines()
        check('chain: header line', c == 0 and lines[0] == '<!-- ancestor chain of N1.1.1, outline_slice.py %s -->' % VERSION)
        heads = [l for l in lines if l.startswith('#')]
        check('chain: ancestors root first, ID excluded', heads == ['## N0 根主旨', '### N1 一、外部账户', '#### N1.1 （一）零售定价'])
        check('chain: 〔标题〕, 任务, 关系, edge 顺序 lines; no **主旨** or 展开 line', '- 任务：分渠道。' in o
              and '- 〔标题〕样例根标题' in o and '- 关系：和N2，是前提。' in o and '- 顺序：在N2之前。' in o
              and '**主旨**' not in o and o.count('主旨（开头）') == 1 and '- 主旨（开头）：根判断。\n' in o
              and '展开' not in o and '树根' not in o)
        c, o, e = run(['chain', good, 'N0'])
        check('chain: N0 has no ancestors', c == 0 and o.strip().count('\n') == 0)
        c, o, e = run(['chain', good, 'N3'])
        check('chain: unknown id exits 2', c == 2 and 'N3' in e)
        gap = os.path.join(tmp, 'gap-提纲.md')
        with open(gap, 'w', encoding='utf-8') as fh:
            fh.write(FIXTURE.replace('### N1 一、外部账户', '### X1 一、外部账户'))
        c, o, e = run(['chain', gap, 'N1.1.1'])
        check('chain: an ancestor without a block -> stderr WARNING, exit 0, the rest printed', c == 0
              and 'WARNING: ancestor N1 of N1.1.1 has no node block' in e and '#### N1.1 ' in o)

        c, o, e = run(['names', good, '--ids', 'N1'])
        check('names --ids: header, separator, matching rows', c == 0 and o.splitlines()[:2] == [
            '| 名字 | 指什么与口径 | 本篇写法 | 不许用的叫法 |', '|---|---|---|---|']
            and '| 外部账户（第一次之后）' in o and '| 缓冲 ' not in o and e.strip() == 'kept 1 of 4 rows')
        c, o, e = run(['names', good, '--ids', 'N1.1.1'])
        check('names: a 不许用 term counts', c == 0 and '| 缓冲 ' in o and e.strip() == 'kept 1 of 4 rows')
        c, o, e = run(['names', good, '--text', unit])
        check('names --text: rows found in a file', c == 0 and e.strip() == 'kept 2 of 4 rows' and '冷门词' not in o)
        c, o, e = run(['names', notable, '--ids', 'N1'])
        check('names: missing name table exits 2 with a message', c == 2 and 'no name table' in e and o == '')
        c, o, e = run(['names', good, '--ids', 'N7'])
        check('names: unknown id exits 2', c == 2 and 'N7' in e)

        c, o, e = run(['view', good])
        check('view: header line', c == 0 and o.splitlines()[0]
              == '<!-- brief view, outline_slice.py %s; the outline file stays the one home -->' % VERSION)
        check('view: heading and the five field lines, in order', o.count('**主旨**') == 5
              and '- 顺序：在N2之前。' in o and '- 关系：和N2，是前提。' in o
              and o.index('### N1 ') < o.index('#### N1.1 ') < o.index('### N2 '))
        check('view: other lines left out', '展开' not in o and '把握' not in o and '开放问题' not in o)

        c, o, e = run(['--version'])
        check('--version', c == 0 and o.strip() == VERSION)

        glued = os.path.join(tmp, 'glued-提纲.md')
        with open(glued, 'w', encoding='utf-8') as fh:
            fh.write(GLUED)
        old_ids = [m.group(2) for m in map(OLD_NODE_RE.match, GLUED.split('\n')) if m]
        check('glued ids, 1.0.0 regex: “## N1一” lost, N1.0/N1.9/N1.10 read as N1 (the defect)',
              old_ids == ['N0', 'N1', 'N1.1', 'N1', 'N1', 'N2'])
        c, o, e = run(['nodes', glued, '--check'])
        rows = [l.split('\t') for l in o.splitlines() if '\t' in l]
        check('glued ids: 7 blocks, ids and heading text cut right, --check exit 0', c == 0
              and [r[0] for r in rows] == ['N0', 'N1', 'N1.0', 'N1.1', 'N1.9', 'N1.10', 'N2']
              and rows[1][2] == '一、外部账户〔标题〕' and rows[4][2] == '收束〔段群〕'
              and rows[5][2] == '尾声' and rows[6][2] == '：二、缓冲'
              and 'check: 7 node blocks, 7 with a **主旨** line, 0 duplicate ids' in o)
        c, o, e = run(['node', glued, 'N1.9'])
        check('glued ids: node N1.9 is its own block', c == 0 and o == '### N1.9收束〔段群〕\n\n- **主旨**：收束。\n')
        c, o, e = run(['chain', glued, 'N1.10'])
        check('glued ids: chain of N1.10 = N0, N1', c == 0
              and [l for l in o.splitlines() if l.startswith('#')] == ['## N0 根〔段群〕', '## N1一、外部账户〔标题〕'])

        old = pre110(run)                         # 1.10.0: the fixtures before gate i see the gates they were written for
        new_checks(tmp, old, check)
        ruling_checks(tmp, old, check)
        unit_checks(tmp, old, check)
        wave2_checks(tmp, old, check)
        path_regressions(tmp, old, check)
        fix_checks(tmp, old, check)
        living_checks(tmp, old, check)
        gate_checks(tmp, old, check)
        lead_checks(tmp, old, check)
        layer_checks(tmp, old, check, raw=run)
        work_checks(tmp, old, check)
        seat_checks(tmp, run, check)
        upgrade_checks(check)

    ok = all(results)
    print('outline_slice self-test: %s (%d checks)' % ('PASS' if ok else 'FAIL', len(results)))
    return 0 if ok else 1


# ------------------------------------------------------------------ main
def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, 'reconfigure'):
            s.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(
        prog='outline_slice.py',
        description='Slice a FICC outline (FICCOutline.md 4.2) by node id; output goes to stdout.')
    ap.add_argument('--version', action='version', version=VERSION)
    ap.add_argument('--self-test', '--selftest', action='store_true', help='run the built-in fixture tests')
    sub = ap.add_subparsers(dest='cmd')
    p = sub.add_parser('nodes', help='list id, depth, heading text')
    p.add_argument('outline')
    p.add_argument('--check', action='store_true', help='exit 2 if a node block lacks a **主旨** line')
    p.add_argument('--closes', action='store_true', help='implies --check; exit 2 if a node with three or '
                   'more children has no readable 收尾 line naming a descendant with a block, or 不设')
    p.add_argument('--check-0to1', action='store_true', help='also run the pre-prose gates (as check-0to1)')
    p.add_argument('--sources', nargs='+', action='append', metavar='NAME=PATH', help='with --check-0to1')
    p.add_argument('--patterns', metavar='MENU', help='with --check-0to1: the lead-pattern menu (default %s)'
                   % LEAD_PATTERNS)
    p = sub.add_parser('node', help='print node blocks verbatim, in document order')
    p.add_argument('outline')
    p.add_argument('ids', nargs='+', metavar='ID')
    p = sub.add_parser('pack', help='the writer\'s slice (1.10.0): node blocks with a seat line before each 段k row '
                                    '(段k｜担｜接前｜守不写｜入注) and 〔守不念〕 on the kept cells')
    p.add_argument('outline')
    p.add_argument('ids', nargs='+', metavar='ID')
    p = sub.add_parser('chain', help='ancestor chain of a node or a unit of nodes (default: the position card, '
                                     'the parent in full, N0 as its 主旨 without 因, the neighbours in one line each; --path: '
                                     '关系 to its parent, edge 顺序); 收尾 duty line in every mode')
    p.add_argument('outline')
    p.add_argument('ids', nargs='+', metavar='ID')
    p.add_argument('--path', nargs='?', const=0, default=None, type=path_n, metavar='N',
                   help='path-to-root content; N (>= 1) keeps the nearest N ancestors of each id')
    p = sub.add_parser('names', help='name-table rows used by node blocks or files')
    p.add_argument('outline')
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--ids', nargs='+', metavar='ID')
    g.add_argument('--text', nargs='+', metavar='FILE')
    p = sub.add_parser('view', help='brief view of every node')
    p.add_argument('outline')
    p = sub.add_parser('fields', help='the living outline as JSON: tree head (revisions, card, edges, renumber) and '
                                      'the slot fields of every node, or of the ids given')
    p.add_argument('outline')
    p.add_argument('ids', nargs='*', metavar='ID')
    p = sub.add_parser('skeleton', help='headings, 判断, 分担 and paragraph claims as an indented tree (all nodes, or ids)')
    p.add_argument('outline')
    p.add_argument('ids', nargs='*', metavar='ID')
    p = sub.add_parser('claims', help='the question card\'s 门槛/分母/窗口, 主旨 (判断, 因, 限) of N0 and every level-1 and '
                                      'level-2 node, every M row\'s 用： wording (the outline refuter\'s read)')
    p.add_argument('outline')
    p = sub.add_parser('work-words', help='the working words that occur in this outline, each with the name table\'s '
                                          'published wording (本篇写法) or none (1.8.0; the list pack_node writes into block 5)')
    p.add_argument('outline')
    p.add_argument('--line', action='store_true', help='print the block 5 line pack_node writes instead')
    p = sub.add_parser('check-0to1', help='pre-prose gates on the living outline (FICCOutline.md §9, FICCStructure.md §7): Z-SWAP Z-GIST Z-DENOM Z-Q '
                                          'Z-SHARE Z-EDGE Z-FACT Z-QUOTE Z-PARA Z-SIGN Z-LEAD?; warnings Z-PARAQ? '
                                          'Z-WORD? Z-FIGNAME? (1.7.0), Z-SEAT? Z-FENCE? Z-OPEN? (1.10.0); exit 2 on a '
                                          'hard finding')
    p.add_argument('--patterns', metavar='MENU', help='the lead-pattern menu N0\'s 排法 is checked against (default %s)'
                   % LEAD_PATTERNS)
    p.add_argument('outline')
    p.add_argument('--sources', nargs='+', action='append', metavar='NAME=PATH',
                   help='source files by anchor document name, for the 消歧 quote check')
    p.add_argument('--for-nodes', nargs='+', metavar='ID', help='an outline older than 1.6.0: the paragraph-layer gates '
                   '(leaf Z-SHARE, the 段 rows of Z-PARA, Z-GIST) are hard on these nodes and warnings elsewhere')
    p.add_argument('--json', action='store_true', help='findings as a JSON list of {code, sev, where, why, line}')
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not a.cmd:
        ap.print_usage(sys.stderr)
        return 2
    try:
        return {'nodes': cmd_nodes, 'node': cmd_node, 'pack': cmd_pack, 'chain': cmd_chain,
                'names': cmd_names, 'view': cmd_view, 'fields': cmd_fields, 'skeleton': cmd_skeleton,
                'claims': cmd_claims, 'work-words': cmd_work_words, 'check-0to1': cmd_check0}[a.cmd](a, sys.stdout)
    except SliceError as e:
        print('outline_slice.py: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
