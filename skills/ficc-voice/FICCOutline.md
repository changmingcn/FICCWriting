# FICCOutline: Write the outline first, then write from it

“The user” means the author; “you”, the agent applying the rule. Before any body text, build the tree in the piece's one live file, `<piece>-提纲.md` (§4.2), and pass the Outline Gate (§9).

- The outline agent (ficc-outliner) alone builds the tree: question card, name table, figure table, renumber table, node ids and, per node, published-heading line, claim, task, order, unfolding, close, fact rows, derivation rows, disambiguation rows, paragraph rows and figure lines. It decides placement, selection and order (§5, §6).
- The relation agent (ficc-structurer) writes the relation slots of the same file (prior link, allocation, edge, key-edge table) per FICCStructure.md §6.
- FICCVoice.md governs how a settled node's paragraphs open, carry over, unfold and close, and the wording.

Examples: references/examples-and-rewrites.md, filed by this file's section numbers.

## 1 The outline is a tree

- **O01** **Build the outline as a tree.** The whole piece is the trunk; parts down to complex sentences are branches, each a part of the level above and a trunk to the level below. Each block sums up one idea, stated in full.

### 1.1 Nodes and scales

- **O02** **Recognize nodes at eight scales.** Whole piece, part, section, subsection, paragraph group, paragraph, sentence group, complex sentence; its clauses are leaves. Inside a simple sentence syntax governs: only a clear core and unambiguous modifiers (FICCVoice.md V15, V16). The scales are not a hierarchy table.
- **O03** **Tell the trunk from the branch lines.** Usually one trunk, served by branch lines that may have their own. The rules below treat a block the same as a child node and as a parent node.

### 1.2 Four positions

- **O04** **Give every node four positions.** Claim (required), carry-over (required when the claim only sets the tone), child nodes, close: functions, not four sentences, and an upper limit. A short paragraph may drop the carry-over and close on its last child; in long paragraphs, sections and parts a position may take several sentences or paragraphs. On the page: FICCVoice.md §1 C01 and C17 (leads, part and section openings; which layers close) and FICCVoice.md §2 C01 (paragraphs).

### 1.3 Every subtree is complete

- **O05** **Make every subtree complete when read alone.** Each node has its claim, its children and, where needed, a close. A core subtree reads as a small complete article; a satellite subtree is structurally complete and may refer back to the claim it serves. Numbered stories in one section are each complete, and the set has its own opening and close. Check: the subtree test (O89).

## 2 The question card and the root claim

- **O06** **Start the outline from one central sentence, set by text type.** Argument: a question or a proposition. Narrative: a conflict, change or thread (O12). Exposition or method: the object understood or the task completed. Mixed: the main goal, then how the other modes serve it.
- **O07** **This central sentence is the root claim: the whole piece's judgment on one question.** One or two sentences may do. Check: one proposition with content, to which every node's task returns.

### 2.1 The question card: define the question, then judge

- **O08** **Define the question first, then form the judgment.** Write `研究问题：<object>｜<period and measurement basis>｜<core question>`: the phenomenon, who chose what under which constraints, and how we judge it. A topic alone has no main line. Stakes, `为何重要：<…>@<source>`, state the larger question and the reader's substantive uncertainty or decision consequence and why now, from the author, brief or anchored material, never invented; register `brief` in the source map and cite `@brief:Lx`. An editorial task consequence (revising an earlier report) alone is insufficient. Inferred stakes carry `推定` (inferred), attributed to us, never the author's earlier view or consensus. With none, use `未给` (not given; O38) and enter the question directly. A stake surviving a topic swap is no stake.
- **O09** **When the center is not settled, write the open question (O21) or a provisional center first,** with what it rests on and where the uncertainty lies.
- **O10** **Lock up to four reader start-work questions (`开工问`) in sub-slots before building branches.** Each `Q` asks for **one** decision judgment a domain reader must make after reading the title and `N0` alone. Each `Q` names its answer node, `答于：<node>`, the one node below N0 that writes body text (never N0, never a node that publishes only its heading) where its answer and required criteria (`必带判据`) are written in full (O51); the lead answers it in words (FICCVoice.md §1 C03). Record the required criteria in three sub-slots, threshold, denominator and window: `门槛<value+unit>｜分母<name+base@anchor>｜窗口<check period or trigger>`, plus what would be misanswered if removed, `删去后会答错什么` (naming the concrete misreading, never a bare “yes”). Every `% / x / 倍 / 率` threshold (`倍` times, `率` rate) with an empty denominator fails the gate; state explicitly whether a new issuance also enters its own denominator. When sources leave two readings open (O21), state the unresolved step and separating observation in the if-unresolved slot, `若材料未决`. The task header line (`任务头`) holds the rest of the brief (task type, title and goal, genre, audience, length, must-keep content, what the reader should understand and believe; a story: feel; a method: be able to do); the scope exclusions line (`范围排除`) lists what is left out. Uncommissioned to recommend trades: no “采取什么行动” in the goal, no invented closing advice. An item the user did not give stays blank and marked (O38). *Self-check: Cover the body tree; from N0 alone, can a domain reader say each Q's answer and which reading would change it; and does each answer node exist and carry its threshold, denominator and period?*
- **O11** **Choose the overall structure and say in one or two sentences why, tied to the root claim.** Build-then-refute, chronological, by participant, Q&A and others. You may open with a popular claim and turn to the mechanism it misses; set up a target only for a claim worth rebutting.
- **O12** **For the storytelling branch, still hang the center on the judgment above it.** Case scripts, first-hand hooks, a diary's or series' story branch: who met what, where, and how it changed. The claim line says what it shows; conflict, change or thread go in the unfolding. On the page: FICCVoice.md §2 C01, C16 and FICCVoice.md §1 C19.

### 2.2 Work the mechanism through

- **O13** **Test whether the claim holds by whether the mechanism works through.** Macro and cross-asset research often follows the money: who faces which constraint, where the money comes from and by which channel, whose cash flow, balance sheet or positions change, how prices move. Reason forward from the participant's constraints; name the damping and the weakest link where relevant. Industry, valuation, institutional and psychological questions get their own mechanisms first.
- **O14** **Choose one route the reader can follow, without writing it as the only causal chain.** Follow one channel to the end, then say where others join, offset or feed back; never line up parties, instruments, prices and explanatory dimensions as one arrow.
- **O15** **Fill in whichever step of the mechanism is missing.** An unprovable step stays a question or a qualifier, never leapt with one “所以”.

### 2.3 Grade strength by evidence

- **O16** **Let the strength of the root claim and of each sub-point follow its evidence.** Keep hard, qualified and doubtful evidence apart; a parent states unequal children by layer, hard first, doubtful marked. Weaker support narrows the judgment instead of piling up examples; an example illustrates a mechanism, never proves it general. The grade fills the nature-and-confidence slot (O20); summarizing: O42.
- **O17** **Put a real judgment at the root.** A method or a set of questions may drop to a sub-point, never a part or section of its own (FICCStructure.md S08).

## 3 Every node states four things (the four claim slots)

### 3.1 The four things

- **O18** **Make every node state four things clearly.** What it says (one conclusion with content, O20); what it does for the level above, and why the parent needs it (task); why it sits here among its siblings (order, prior link; O19); what it unfolds by: children, material used, material missing (unfolding, fact rows). Check: a bare “背景”“分析”“风险”“案例”“总结” is not yet a claim; a node whose job you cannot name is deleted or misplaced.
- **O19** **Give a reason for the order, stated through the adjacent nodes' concrete content.** Why this block first, the next one after; a relation name alone is no reason. Mark swappable neighbours swappable; not every pair is a progression. Relation types: FICCStructure.md S18. A placement objection returned through T0 is re-decided here.

### 3.2 The claim has content and covers everything

- **O20** **Write every node's claim in four slots (judgment, cause, limits, nature and confidence: `判断｜因｜限｜性质与把握`) and separate identifiers from metrics by the swap test.** Change the number inside a token: if it names a different object (a contract series or reporting quarter), it is an identifier and may stand in the judgment or the cause. If the object stays the same and only its size changes—or if it carries any unit (`$ / % / x / bp / 倍 / 亿 / GW`, with `倍` times and `亿` 100 million), even inside a nickname—it is a metric and is barred from the judgment and the cause. `N0`'s limits slot holds only limits whose removal, loosening or rounding would make the reader mistake the root claim's object, scope, direction or side of a decision line, then cites `Q1…Qk`; a part's limits slot holds `<=2` removal-tested conditions, a section's `<=1`. The nature-and-confidence slot holds only speaker class, probability word/interval, and governed clause. The judgment is one proposition with content that answers the parent's question in one short sentence, never a `；` list; dates that identify nothing, exceptions and scope notes go to the limits, basis notes and the piece's own conventions to a disambiguation or fact row (FICCStructure.md S08), and a condition past the limits cap stays in the judgment when it carries no number, else in the limits beyond the cap; a tone-setting sentence (only a stance, a way to read, a topic, a count, an evaluation or the block's task) never stands alone: a carry-over completing the view follows at once (FICCVoice.md §2 C02). Check: the information test (O86). *Self-check: Run the swap test on every digit in the judgment and the cause, and state the exact misreading caused by removing any item in the limits.*
- **O21** **When the evidence cannot yet separate the views, let one question govern.** In the claim or the carry-over right after it, write at which step the disagreement sticks and which observation could separate the views. Do not invent a conclusion for an open question to pass a test or for an elegant main line.
- **O22** **Make the claim cover all child nodes, and state nothing more strongly than the body text.** Do not summarize only the first sub-point.

### 3.3 Unfold only as far as needed

- **O24** **Unfold the outline until it is enough to guide the writing, then stop.** Planning may stop at parts or sections; a section about to be written unfolds to paragraph groups and paragraphs. Depth follows content: no equal depths or child counts for neatness, no splitting to fill layers; when heading levels run out, still sort out the relations inside. Check: from the outline you know what each paragraph says, which link of the parent's claim it carries, which material it uses and how it joins its neighbours.

## 4 Build the outline top-down

- **O25** **Grow the outline from the root downward. Repeat the same action at every layer.**

### 4.1 Eight steps

- **O26** **Build the outline in eight steps: five to grow it to paragraph groups, then three to set length, write headings and check.** (1) Question card, name table, root claim, overall structure (§2). (2) Trunk sub-points with their four things (O18, O27). (3) Satellites and non-trunk nodes (O53; counter-views §6). (4) The root claim opens the lead (FICCVoice.md §1 C03). (5) Steps 2 and 3 again under each trunk sub-point, as far as needed (O24), with the fact rows (§5.5). (6) Length by weight (O44). (7) Headings (O79, O81). (8) Save, gate and post, then write (§9).
- **O27** **Check that the trunk sub-points together make up the root claim.** Not too much: nothing they cannot support. Not too little: no orphan (O43). No mismatch of strength (O42). Grouping: O45. The result feeds N0's allocation row (FICCStructure.md S32).
- **O28** **When a layer has too many nodes, add another layer.** Keep a level within ten nodes as far as possible; above twelve (lists of names excepted), split and regroup (FICCStructure.md S25).
- **O29** **Tell satellites from the trunk by FICCStructure.md S08:** a node that bears no words of the parent's judgment is a satellite.
- **O30** **At each layer, first settle this place's trunk and attachment, then the relations within the level.**

### 4.2 The living outline file `<piece>-提纲.md` and its template

- **O31** **Keep the piece's whole plan in one live file, `<piece>-提纲.md`, and give every node its slot lines.**
  - In order: the H1 with its revisions (`树r<k>` tree, `材料r<m>` material, `截至` date), the question card `## 1. 问题与开工必判卡` (O08, O10), the name table `## 2. 名字表` (O33), the key-edge table `## 3. 关键边表` (FICCStructure.md S74), the figure table `## 配图表` (O92), the renumber table `## 4. 改号表` (an id is never reused; a re-hung node gets a new one), the tree `## 5. 提纲树`. No separate relation sheet and, in new writing, no separate placement record (O50): every seat works in this file, in its own slots.
  - Per node, after the published-heading line `〔标题〕` (O81) and the claim `- **主旨**：` (O20): task `任务` (the link of the parent's claim it carries, in the parent's word), order `顺序` (O19; final order is the outline agent's), relation slots prior link `接前`, allocation `分担` (parents, and leaves per O57), edge `边` (FICCStructure.md §6), unfolding `展开` (children, cap, counting method, what this unit writes; O44), close `收尾`, fact rows `事实`, derivation rows `算式`, disambiguation rows `消歧`, paragraph rows `段` (§5.5), figure lines `图` (O92).
  - The close `收尾：<node id>｜<what it gathers, what it hands on>` is required on every node with three or more children, N0 included, naming the descendant whose unit writes the close; a last paragraph doubling as the close counts. A waiver `收尾：不设（<ruling>）` needs a ruling and never applies to N0 (FICCVoice.md §1 C17). Check: `scripts/outline_slice.py nodes <outline> --check --closes`.
  - Near the leaves lines may merge; at paragraph-group level task and order become one sentence on its hanging (`挂法`). Do not write the argument on the outline.

The template is a sample. `outline_slice.py fields` reads exactly this grammar and the sample passes `check-0to1`; slots the gates accept stay `<…>`, the rest carry sample values.

```markdown
# <文稿名>-提纲｜树r<k>｜材料r<m>｜截至<YYYY-MM-DD>

## 1. 问题与开工必判卡
- 研究问题：<研究对象>｜<期间与统计口径>｜<核心追问>
- 任务头：<新写／核对／补材料／重组>｜<题目与目标>｜<体裁·读者·约略篇幅>｜必留：<内容与约束>｜读后：<理解与相信什么；故事写感受，方法写能做什么>
- 为何重要：<连着哪件更大的事、此刻为何要答>@<作者原文、任务书或材料锚点；据材料推定标“推定”；未给填“未给”>
- 目标读者：<具备FICC基础的专业读者>｜读完导语即可启动的决策动作：<……>
- 开工问（规则见O10）：
  - Q1｜甲公司一年内到期债务能否靠不受限现金兑付｜必带判据：门槛不受限现金覆盖1.0倍｜分母一年内到期债务30.0亿元@A档:L30，新增发行不入分母｜窗口本期年报至下期中报｜删去后会答错什么：会把账面总现金当成可动用现金｜若材料未决：卡在受限现金口径，看下期附注受限资产表｜答于：N1.1
- 范围排除（不做什么）：<……>

## 2. 名字表
| 名字 | 指代与口径 | 本篇写法 | 不许用 |
|---|---|---|---|
| <规范简称> | <法定主体层级、合并范围或指标定义@锚点> | <唯一允许写法，禁含金额单位> | <易混俗称或跨口径混称> |

## 3. 关键边表
| 边ID | 端点对（排序键） | 关系类（S18）与作用方向 | 连接句凭据@原件锚点 | 状态（已定／待据／不成立） | 两端禁写边界 | 判于版本 |
|---|---|---|---|---|---|---|
| X01 | N1.1—N2 | 铺垫与回应（N1.1→N2伏笔） | E031@A档:L120（同一条款连起两端） | 已定 | N1.1只摆到期分布，兑付推论留N2写透 | r1 |
| X02 | N1.2—N2 | 拟议依赖（N1.2再融资→N2兑付） | A档@L120与B档@L450各述一端，无资金用途连接句 | 待据（转核源） | 两端各自陈述披露事实，禁写成偿债来源 | r1 |

## 配图表
候选清单：<资料索引第4节，或图候选文件>

| 图号 | 关键点（类：内容） | 取自，或理由 | 节点 |
|---|---|---|---|
| 图1 | 全景数据：<甲公司债务到期分布> | 原图：<F01>，或 自画：<数据文件> | N1.1 |
| 不设图 | 重要变化：<……> | <四种理由之一> | N2 |
| 未用 | F02 | <理由> | — |

## 4. 改号表
- <无，或 旧号→新号｜树r<k>>

## 5. 提纲树

### N0 导语
- 〔标题〕无（导语不设标题）
- **主旨**：<全篇总判断>｜因：<核心传导机制，写成一条链；无机制写主依据>｜限：<拿走即答错主问题的限定>；见问题卡Q1…Qk｜性质与把握：<披露／我们自算／我们推断·概率词与区间及各自管辖分句>
- 分担：“一年内到期压力”→N1·主干｜“缺口靠再融资补”→N2·链环｜遮住任一部少哪一步：<……>｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r<k>〕
- 展开：上限<N>字（先于段行定，约正文一成，至多2000）｜本单元写：全篇导语（按N0的槽与段行写，最迟第3段首句亮出主判断，各Q用文字作答，数取量级并回指，各部读数与判据留写全处或答于节点）
- 收尾：N2｜收拢全篇各环结论并交付可核检验窗口与改判条件〔填末部末节号〕
- 排法：P7（理由：<对上该排法的哪条适用条件，如跟踪更新、读者已知框架>；无可证的流行说法，P7段3并进段2、段4作段3）
- 段1：<本期主判断与主因；比上期变了什么>｜接前：承题｜事实：回指 <锚点（写全处N…）＝在导语的用途>
- 段2：<为何重要一句；因写成一条链，列成立条件，点出最可能不满足的一条与观察项>｜接前：段1·递进｜事实：回指 <锚点（写全处N…）>
- 段3：<各部按链的顺序各担哪一环、结论对主判断意味着什么（章号）>，如N1担“一年内到期压力”、N2担“缺口靠再融资补”；<改判读数与时间>｜接前：段2·递进

### N1 <第一部分工作标题>
- 〔标题〕<发表用一级标题，直给本部核心判断>
- **主旨**：<本部核心判断>｜因：<主因或比较依据，仅许用识别号、禁堆度量值>｜限：<至多2项过拿走测试的判据，无填“无”>｜性质与把握：<……>
- 任务：担N0主旨中“一年内到期压力”这一环
- 顺序：<承前一步什么结论，本部推进哪一步>
- 接前：直承N0总题〔后续兄弟填：N前号·S18关系类·凭据@原件锚点｜下游禁改边界〕
- 分担：“到期集中”→N1.1·主干｜“再融资渠道”→N1.2·链环｜遮住测试：<……>｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r<k>〕
- 边：无
- 展开：子节点N1.1、N1.2｜上限<N>字｜本单元写：部章导语（1–3句）
- 收尾：N1.2｜收拢N1.1与N1.2结论，向N2移交<具体判断>〔切包器据此自动为N1.2加上“＋代收N1收尾”〕

#### N1.1 <叶节点工作标题>
- 〔标题〕<发表用小节标题，不设小标题填“不设小标题”>
- **主旨**：<本节核心判断>｜因：<主因或条款机制>｜限：<至多1项判据，无填“无”>｜性质与把握：<说话人类别·把握度与管辖范围>
- 任务：担N1主旨中“到期集中”这一环
- 顺序：<……>
- 接前：<承N1题，或 N前兄弟号·S18关系类·凭据@原件锚点>
- 分担：“到期分布”→段1·主干｜“受限现金”→段2·主干｜遮住测试：<……>｜无人担：无｜重复担：无｜子项合计仍证不出：无〔判于r<k>〕
- 边：X01
- 展开：上限<N>字｜本单元写：节首＋正文〔若父节点收尾指派本节，切包器自动加“＋代收N1收尾”〕
- 事实：写全 E012@A档:L30、E013@A档:L22｜回指 <锚点（写全处N号）>｜留表 <锚点（入表m，正文禁复述分档明细）>｜入注 <锚点（图N注／附录·口径与注解）>
- 算式：资金缺口＝一年内到期债务30.0亿元@A档:L30－不受限现金24.0亿元@A档:L22＝6.0亿元｜方向：缺口｜合并口径、本期末、亿元｜假设：受限现金按附注全额扣除｜复算闭合值：6.0亿元｜签认：核对席·2026-01-31
- 消歧：<无（六类已查），或 类名（同名／算式／两步／方向／条件／缺口或否定反查）｜锚点｜“原件字面子串”或 反查：“检索词”@全文0次（已核条款范围）→固定写法｜禁写：……>
- 段0：<本节判断，用内容点出两段各担的方面>｜接前：承节题｜事实：无
- 段1：<本段唯一主判断>｜接前：承段0｜事实：<写全陈述锚点<=5条>
- 段2：<本段唯一主判断>｜接前：<本节点内S18关系类，因果或推断必填“凭：@原件锚点”>｜事实：<写全陈述锚点<=5条>
- 段2.1：<段2须两句以上展开的论据、机制、条件或个案>｜接前：承段2“<段2判断栏原字>”｜事实：<……>
- 图：图1｜段2后｜看：<读者该看出什么>｜据：<来源（含图号）、图片路径或数据文件、截至日、不能怎样读>

#### N1.2 <叶节点工作标题>
- **主旨**：<本节核心判断>｜因：<……>｜限：无｜性质与把握：<……>
- 任务：担N1主旨中“再融资渠道”这一环，并代收N1收尾
- 接前：<N1.1·S18关系类·凭据@原件锚点>
- 边：X02
- 消歧：无（六类已查）
- 段：不拆（写全陈述<=5条、无多维比较网格、无算式或推断）

### N2 <第二部分工作标题>
- **主旨**：<本部核心判断>｜因：<……>｜限：<……>｜性质与把握：<……>
- 任务：担N0主旨中“缺口靠再融资补”这一环
- 边：X01、X02
- 事实：回指 E012@A档:L30（写全处N1.1）
```

- **O32** **Put a name table at the head of the outline, before any writer starts.** The outline agent keeps it. It lists only words needing a fixed name, self-coined names (metaphors, labels, short names) and nouns with several names or bases, never standard terms; and only settled names (fixed on the outline, decided per O33–O34, or fixed in the source). A user-specified name never changes. An unclear name is decided and recorded by the outline agent; only a clash with a user-specified name goes to T0.
- **O33** **Give the name table four columns, modeled on the ASD-STE100 dictionary: `名字｜指代与口径｜本篇写法｜不许用` (name, reference and basis, form in this piece, barred forms).** Name: the one name used throughout. Reference and basis: entity layer, consolidation scope or indicator definition, who computed it, anchor, and if needed the node that first writes it in full. Form in this piece: the one allowed form at first mention and after; no amount units. Barred forms: synonyms, labels, abbreviations, metaphor labels, cross-basis blends, optionally conditioned in parentheses (`题目除外` except in titles, `单用作指标时` when used alone as an indicator, `第一次之后` after the first mention); it feeds `scripts/voice_check.py --names`. Below the table, how institutions are named: foreign persons, companies, institutions, media and standard terms in English (no coined translations); Chinese ones in Chinese; central banks and government agencies in Chinese for now.
- **O34** **Word every claim line and published-heading line per the name table, always in plain language.** Each number with its indicator name, each comparison with its object and base period; no coined labels for indicators, series or groups. The piece's one follow-the-money metaphor enters these lines only where this node introduces it and the body explains it on the spot, or after earlier text has used and explained it. Labels in lead and body: FICCVoice.md V32, V35.
- **O35** **When the article cites external material, set up one source-list node at the end.** One writer writes it; it does not count toward length. Each entry: institution, the date printed in the report's body, report title. Checking the body against it after assembly: SKILL.md.
- **O37** **When the user gives only body text or material and no outline, build a temporary outline first** from the body or the goal, marking the nodes you inferred. Only the few gaps that would change the center, structure or attachment go to T0 as open questions; for the rest, state your assumption and carry on.
- **O38** **Write the outline with indentation, numbering and fixed marks.** Node headings carry dotted positional ids (`N0` the root, `N1.2` under `N1`). Mark missing content `待补充` (to be supplied), facts to confirm `待核实` (to be verified). Labels are exactly as the scripts read them: claim `- **主旨**：`, order `顺序：`, prior link `接前：` and the other slots of O31; the name table is the first table with `名字` (name) and `不许用` (barred forms) columns (`## 2. 名字表`). An older relation line `关系：` is split into `顺序：` and `接前：` when you maintain the node. Invent no story details, motives, quotations, data or sources; carry no model text's numbers, facts, legal readings or experiences into a new topic. The outline and its marks stay out of the body text.
- **O39** **When building or checking an outline, hand back in a fixed order:** center and organizing approach; the tree (outline path and revision); notes on important relations; structural problems, each as location, what the reader would mistake for what, and an action class (re-hang／split／merge／delete／add the missing link／narrow／reorder／add a row) or an open-question number, never a model-written replacement sentence (references/clarity-acceptance.md A01); material to supply. A simple task returns only what it needs. Invent no relations or problems to fill the format; raise only those that affect the writing.
- **O91** **Claim lines speak the article's language.** Claim, task and unfolding lines and name-table rows are written as the article will say it. Research vocabulary from rulings, ledgers or dissent maps (“读法”, “判别读数”, “对手假设”, “反例”, “口径” used as a thing) is translated into who thinks what and which number is watched before it enters a line; the name table admits no name for an interpretive move of ours. A ruling that arrives in research vocabulary is carried out in article language and the translation is noted in the hand-back (O39). Check: grep the outline's claim lines for `读法|判别读数|对手假设|反例`; zero hits.

### 4.3 Summarizing and length

- **O41** **When any of the seven invariants breaks, go back to that layer and rearrange the child nodes.** Here: summarizing (O42), completeness (O05), length (O44); attachment and hanging: §5.3; grouping and re-mention: FICCStructure.md S24, S25, FICCVoice.md §1 C07.
- **O42** **Make the parent node's claim equal the one thing the child nodes together explain.** Inductive group: what they share; deductive group or chain: the conclusion drawn. Our evaluation may be added, never a fact absent below. Strength: O16; coverage and previews: O22. Check: the parent–child test (O89).
- **O43** **Give every block a destination; leave no orphans.** Trunk children feed the parent's claim; satellites hang per O53; counter-views, conclusion section and appendices after the main line feed the parent's close or explain themselves at their start. What fits nowhere is deleted or re-hung (§5).
- **O44** **Let length follow weight.** A child's length follows its weight in the parent's claim or its power to change the judgment; plentiful material never buys minor background or weakly evidenced points more room; a drifting branch earns its own part or is compressed or set aside. The cap lives only in the unfolding line (the packet points to it): per writing unit (one writer, one round), in principle no more than the lowest-level prose section's 2000 Chinese characters of body text (headings, figure lines, tables, notes not counted), naming the unit's nodes and counting method. Without length information, give weight relative to neighbours, never invented counts; caps must be countable on the spot (“不长于相邻那一句”, “一句以内”). Set caps after naming the full-statement owners (O51), with room for their facts.
- **O45** **Keep the child nodes of one group at one level of abstraction, on one basis of division, answering the same question.** Grouping does not require equal length. Home rule: FICCStructure.md S24.

## 5 Placement and facts on the tree

### 5.1 Ask the task first, then settle attachment

- **O46** **To place a piece of material, first summarize what it actually says, then ask what task it does here.** Add no details; keep stated facts, open interpretations and unconfirmed speculation apart. Tasks: support, exception or counter-example; mechanism, or a judgment made concrete; contrast or complement; a change shown, action driven, conflict escalated; foreshadowing set or paid off; the reader's understanding, emotions or expectations changed. Say what the reader then knows and what background it needs. Material with no statable task is not placed, however relevant or good; never group paragraphs by source (same company, report or month).
- **O47** **Once the task is set, settle attachment.** A several-paragraph story supporting one step of the level above becomes its own branch; added evidence or an example sits in its step; a duplicate role goes to O48. Give a clear position directly; compare two or three only on real disagreement, with each one's task and cost and why you chose.

### 5.2 Look at it together with the material on the same branch

- **O48** **Look at it together with the material on the same branch, and state what it adds.** A repeat of an existing role is deleted, merged or replaced by the stronger one; a new angle or step records what it adds and which block it follows. Relation class: FICCStructure.md S18.
- **O49** **After placing it, look back at the level above.** Do judgments, transitions, conclusions and echoes above change with it (tree change: O62; several uses: O51)? Not all new material belongs: propose setting aside or discarding what does not fit, with the reason. A fault in the original outline gets a structural revision; when worth it, regroup a part around it.
- **O50** **Hand back the result of placing new material in five parts, in order: placement conclusion｜material value｜structural reason｜revised partial outline｜to be verified or to be supplied (references/placement-record-template.md).** In new writing there is no separate record: part 4 is applied in the living outline (bump the tree revision `树r`, re-hung ids into the renumber table), part 5 becomes `待核实`/`待补充` (to be verified / to be supplied) marks, parts 1–3 go in the hand-back (O39). List the affected nodes for the relation agent: this node, its parent, affected children, siblings whose prior link must change, distant nodes needing a back-reference or echo. Simple material: only the parts that apply. A standalone record serves only outside new writing (a check, or §10).

### 5.3 Attachment and hanging

- **O52** **Hang content first on the object it directly explains.** Do not let every sentence skip the middle layers to proclaim the whole piece's claim.
- **O53** **Place nodes that are not trunk sub-points by fixed hanging rules.** Evidence, examples and qualifiers: FICCStructure.md S14. A contrast that neither supports nor rebuts hangs after the main line is proven and before the verdict, or in an appendix, never as a part beside the trunk. Counter-views and reverse lines limiting one step sit beside it; counter-views that can change a section's or the piece's judgment gather in one node, early or late, with enough length before the verdict. Corrections to the previous version gather in the conclusion section or appendix. Background comes before its first use.
- **O54** **Give evidence against the root claim a home early.** Never hold it to the end as a routine risk note: a long article may weigh it in one section, a short one within the relevant paragraphs. A co-timed fact a reader could take for another node's cause is not dropped to keep the line clean (O64). Weighing: O60; wording: FICCVoice.md V28.

### 5.4 Keep separate accounts for each party on the chain, ordered by stage

- **O55** **When telling a financing chain or a transaction, write separate accounts for each party on the chain.** The material's order is not the article's. Per party: what it owes, what its statements show, what it may lose, and when; other institutions' accounts of a party hang under that party.
- **O56** **When telling a mechanism that unfolds over time, order it by time stage, divide by role within each stage, and give one sentence per party.** A party with no fact at a stage is left out. Stages: FICCStructure.md S26; two sides in one sentence: FICCVoice.md V15.

### 5.5 Facts on the tree: fact rows in four states, derivation, disambiguation and paragraph rows

- **O51** **Let each fact and each sub-point live in the one node it directly supports, cited and never copied.**
  - Cite, never copy: a fact-row entry cites the fact by its materials-index number (`资料索引.md`) or a source anchor (`E012@A档:L85`); a quote's note gives the date and line printed in its own source (`（引语·08-26@B档:L3）`), or `（引语·日期原文没给）` (quote, date not given in the original) and no date is written; a disputed or pending fact adds its question number (I-nn, defined in ~/.claude/skills/research-agent/references/analysis.md). The outline never copies a fact; the dispatch packet attaches the readable excerpt.
  - Four states, one owner: each fact (a number with indicator name and base period, a definition, a judgment) has exactly one owner in the whole tree, a full-statement node (`写全`) or a note entry (`入注`). Every other node, lead, summaries, closes and changes table included, writes a back-reference to the owner, `回指 <anchor>（写全处N…）` (the conclusion, at most one number, and its new use there) or a table-only entry `留表 <anchor>（入表m）` (in the table, never retold in prose). A used fact with no owner, or two, fails Z-FACT.
  - Note entry (`入注 <anchor>（图N注／表m注／附录·口径与注解）`): the outliner names the destination before drafting for detail needed only to check a number, not follow the judgment (FICCVoice.md V29 C); a node may state a number in full and note its basis. The writer puts note entries only there, never in the body, listing each in `<unit>.notes.tsv`; none is dropped. No destination fails Z-FACT; an appendix destination needs its node. Before extended reconciliation/conditions move to notes, keep the one-sentence decision-relevant boundary in the host's body fact/limit with a destination pointer; mark only the extended detail as `入注`, preserving body evidence packing.
  - Derivation rows (`算式`): every number not read straight off a source (share, gap, multiple, sum, difference) needs a signed row before a leaf may use it: `结果名＝<operands and values@anchor read straight from the original>…｜方向：缺口／盈余／净流向｜<layer, period, unit and basis aligned>｜假设：…｜复算闭合值：…｜签认：<seat or script · date>` (result name, direction as gap / surplus / net flow, assumptions, recomputed closing value, sign-off), with the denominator `分母：` for a ratio. Operands cite primary-source anchors, never a summary or a card. Two bases stand side by side, each named, never averaged or spliced into one series; a cross-layer ratio names the institutional layer of numerator and of denominator. An unsigned row attests nothing (Z-SIGN); a missing row is reported, never computed in the head.
  - Disambiguation rows (`消歧`): six classes are checked: `同名` (same name), `算式` (derivation), `两步` (two steps), `方向` (direction), `条件` (condition), `缺口或否定反查` (gap or negation, searched back). Write `消歧：无（六类已查）` (none: six classes checked) or one row per hazard, `class｜anchor｜“verbatim substring of the original”→固定写法：…｜禁写：…` (fixed wording, banned wording), the quote a verbatim substring of the anchored source (Z-QUOTE); a gap or negation records its reverse search, `反查：“<search term>”@全文0次（<scope of clauses checked>）` (zero hits in the full text). Holders and negations lock here: `or`, `at the option of`, `not company guidance`, `no more than` take their fixed wording from the literal substring. A negated or disjunctive qualifier (`not A or B`, `neither A nor B`, `A or B`) keeps every limb in the fixed wording; two limbs never shrink to one. Numerator and denominator from different tiers or scopes (group and subsidiary, a total and one part of it) get a signed derivation row naming both mismatches or a disambiguation row of class `算式`/`同名` saying why the direct division is invalid; never drop them unfenced. Keep the source's granularity: a monthly report never becomes a quarterly one.
- **O57** **Make facts, interpretation, and conclusions connect.** State material, our inference and grounds. Paragraph layers: eligibility, FICCStructure.md S08; subordinate attachment, S14. Heavy nodes (>5 full statements, a multi-dimensional comparison grid, any derivation or inference) list rows before packing: `段k：<one main judgment>｜接前：<S18 relation type; cause or inference: “凭：@<original anchor>”>｜事实：<full-statement fact anchors>` (prior link, grounds, facts), ≤5 statements per row. Population/denominator/holder switches need a row or table if admitted by S08/S14; a denominator switch alone earns no body paragraph. If not admitted, attach per S14 or use `入注` (note entry); never mix unmarked in-row. A light node writes `段：不拆（<=5 facts written in full, no multi-dimensional comparison grid, no derivation or inference）` (not split); on a heavy node that fails Z-PARA.
  - A row's judgment (before its first `｜`) is written for the reader; its prior link holds only the relation and its grounds. A reading to avoid (“不读成”, “不写成”) goes to the disambiguation row's `禁写` or the downstream no-change boundary; a boundary the reader must know becomes fixed wording in the name table.
  - A leaf (no child node, not N0) with two or more top paragraph rows k (`段k`) fills its allocation, quoting for each row the words of its claim the row bears, marked `·主干` (trunk) or `·链环` (chain link), never `·卫星` (satellite). A subordinate needing a paragraph goes one level down as paragraph row k.j (`段k.j`), an unindented bullet and one paragraph, its prior link `承段k“<words of row k's judgment>”`. One level is the limit: a group with three parallel sub-rows or needing its own allocation, or a section over 2000 characters, becomes a child node with `〔标题〕不设小标题` (published heading: no subheading).
  - Two or more trunk rows need an opening row, paragraph row 0 (`段0`, §4.2): the judgment, naming by content the aspects the rows bear, one to three sentences, no item's numbers, no share in the allocation, never a sentence on its own layout (“先……再……”, “分写”). A single top row or a pure chain of chain-link rows needs none; a narrative, case or step sequence marks its rows `·链环`, step by step.
  - The plan's own working rules (a basis, denominator, dominance test, what may not be added together) are no paragraph row (premise check, FICCStructure.md S08): each attaches at its first use as FICCVoice.md V29 B or C, the full set in `附录·口径与注解`. The name table's `本篇写法` column is the writer's wording: the body uses it and never explains it to the reader (“本文写……”).
  - Seat line: `outline_slice.py pack` prints before each top row `段k｜担：“…”｜接前：…｜守不写：…〔守不念〕｜入注：…`, derived from the allocation, prior link, `禁写`, no-change boundary and `入注`, never filled by hand. `〔守不念〕` marks `禁写`, the no-change boundary and the packet's discipline lines: kept by the writer, never recited; a figure line's 不能怎样读 goes to its note.
- **O58** **Delete material within your permissions, and record each deleted fact item by item.** Large sets of reference figures may stay in existing tables, notes or source positions. When the user requires complete information, keep it by regrouping and layering; never delete unique information for structural neatness. New writing with authority to select deletes material that neither advances the trunk nor carries a necessary explanation; no automatic appendices. A fact the tree keeps (full statement, back-reference or table only) is later compressed only in wording and detail (FICCVoice.md §2 C12). When a fact really must go, re-examine its placement within the task's selection scope, record the deletion on its node (`标注：删 <anchor>｜<reason>`; outside new writing, in the placement record) and apply it. Relation changes go through T0 to the relation agent, who updates the relation slots (FICCStructure.md §6).

### 5.6 Figures on the tree: the figure table

- **O92** **Give every key point a figure by default, recorded in the figure table: the macro thread (`宏观脉络`), the fund-flow thread (`资金流动脉络`), market mechanisms (`市场作用机制`), full-picture data (`全景数据`), important changes (`重要变化`) and the like.** Figures by default, originals first: user, FC81; the other details are T0's.
  - An original figure (`原图`) comes first; one we draw ourselves (`自画`) where no original fits, for a mechanism, or where newer data exist, also beside the original. No quota or cap: drop only a repeat of another's message.
  - A no-figure row (`不设图`) needs one of four reasons: no fitting original and no data to draw from (say where you looked); only one or two numbers; another figure, named, already shows it; any figure would claim more than the evidence. “文字已说清” is not one.
  - Each candidate (SKILL.md 4, item 18) has a figure's row, or an unused row (`未用`) with the reason.
  - A figure replaces no fact, and a number taken from it needs its entry (O51).
  - Its node carries the figure line (under not split, `段：不拆`, section end `节末` replaces after paragraph row k, `段k后`); its source item (`据`, §4.2) is the writer's material on it. Number in reading order before ③ packs; a later change: one replacement spec over outline, text and figure plan (references/dispatch-notes.md 8).
  - A style-only edit or register conversion adds no figures and keeps existing ones in place (O69).

## 6 Maintaining the outline

- **O59** **This section governs how counter-views and new material change the outline.** Where they go: §5; their relations: FICCStructure.md.

### 6.1 Counter-views: give the strongest reason first, then weigh

- **O60** **For a counter-view, first state its strongest reason, then weigh it.** Does it change direction, timing, room, magnitude or conditions of application? In new writing or an authorized revision of judgment, counter-evidence that overturns the trunk changes the trunk and what depends on it (O62), never a “长期仍然如此” tail; under a faithful-rewrite authorization, point it out separately (O74). Writing counter-views: FICCVoice.md §3.1; admitting an earlier misjudgment: V20.
- **O61** **Weigh by criteria.** Explain why differences in time, institutions, parties or constraints change the outcome; keep the dominant force, the opposing force and the triggers of change. Check: one time horizon per side does not handle the contradiction.

### 6.2 When new material changes the judgment, change the tree

- **O62** **When new material changes the judgment, change the tree first, then the text.** A missed question gets a node with its four things; a changed judgment of a branch or the piece changes that branch or the root first, then dependents and later text. Never force new material into the old tree with one “但也要注意”; a better organization it offers is adopted. Bump the tree revision `树r` (`材料r` for new material), hand back the revised partial outline, within the rewrite permissions (O69). In a source-revision pass (`材料r<m>`) a node outside the traced impact list (O50) stays byte-identical, with no wording, punctuation or status edit: the diff touches only traced nodes, the question card, the key-edge table, the renumber table and the head's revision counters.
- **O63** **The outline agent applies its own placement changes in the living outline; the relation agent writes back only the relation slots.** Hand back the revised outline and renumbering (renumber table); do not re-judge relations the slots settle. A substantial change to a settled claim, content or order is listed for T0, who sends it to the relation agent for the affected relations only. Before applying a ruling that moves an amount's holder or subject, grep the old name through the whole outline (name table, key-edge table grounds); fix your hits, list relation-slot hits for T0.

### 6.3 Cross-branch edges go to the key-edge table

- **O64** **A cross-branch edge lives only in the key-edge table (FICCStructure.md S74), and its nodes carry the edge line `边：<边ID>`.** Echoes, foreshadowing, contrasts and dependencies across branches are ruled there once per sorted endpoint pair (FICCStructure.md S33); the outline adds no annotation line for them. Foreshadowing names what the later node pays off; on the page: FICCVoice.md §1 C15. A tempting link gets a row too: where the sources set a co-timed flow, a parallel market move or an adjacent figure beside another node so that a reader could take it for that node's cause, funding or dependency, and no source sentence links them, keep the fact on its home node and list the pair; it is sealed as pending evidence (`待据`) with both ends bounded (FICCStructure.md S74). Dropping the fact (`标注：删`), moving it to the scope exclusions, or fencing one node alone leaves the link for the lead or a writer to invent; none replaces the two-end row.

## 7 Genre scaling

- **O65** **When changing genre, change only each layer's length and the number of layers.** The four positions and seven invariants hold in every genre; expanding and compressing work on the same tree. Rebuilding: O69.

### 7.1 How each genre scales

- **O66** **Scale the outline by genre.** Short commentary: few sections, but question, explanation, judgment and qualifiers connect. Monthly short piece: a root-claim sentence and two or three sub-points with task, order, relation and material. Long article: set each question group's role, then parts and layers. List month: O78. Q&A: questions linked by premise or progression (as headings: O79). Tutorial: order by learning dependencies; each case serves its knowledge point. Financial case: no fixed three segments (participants, size, mechanism). Lecture notes: references/lecture-terms.md. Diary or series: show one story changing across periods.
- **O67** **Do not take “complete” to mean that background, risks, recommendations and summary must each get a section.** The four positions create no risk section, recommendations, citation appendix or word-count target.

### 7.2 Expanding and compressing

- **O68** **When expanding, fill gaps first; when compressing, remove repetition first.** Expanding adds missing links, evidence and reverse conditions; compressing cuts repetition, stray branches and dense background, keeping the trunk's grounds and judgment-changing qualifiers.

## 8 Onto the page: the lead and headings

- **O76** **The outline's root becomes the lead. Its second layer becomes headings and section opening sentences.** Over three or more parts N0 always has paragraph rows, planned from its own slots and the card, not the parts' facts: each row one judgment and its relation; together they carry why the question matters, the answer, the mechanism as one chain (cause), the link each part carries (allocation; in the chain's order) and what is unseen (limits). Before its paragraph rows N0 records `排法：P<n>（理由：…）`: the lead pattern, one or a main and a secondary, chosen from references/lead-patterns.md by its **Fit** line; the rows follow that pattern's skeleton, merged or reordered only with a stated reason. No row summarizes a part; rows never run one per part, account or `Q`. N0 cites facts only as back-references with their use here (O51). Where the parts do not add up, its judgment says what keeps them apart or which question governs (O21). Set the cap before the rows (the template's default share of the body, at most 2000 characters: O44); never raise it to seat a part's reading or a `Q`'s criteria. Arrangements: FICCVoice.md §1 C03; in all three the heading states a judgment. Short pieces keep the answer and its main reason (O66); a list month: O78. Headings: O79; length cap: O82.

### 8.1 The lead

- **O78** **In a list month of several adjacent stories, make the lead's claim their common question.** The title may be a common question, an observation method or the reason for the selection; each story then sets its own main line. No forced shared up-or-down conclusion; “杂谈” is no license to collect at random. Carry-over paragraph and close: FICCVoice.md §1 C05, C18.

### 8.2 Headings

- **O79** **Prefer writing a heading as this block's claim, but do not let it replace the claim paragraph.** Headings follow the content relations; openings: FICCVoice.md §1 C01. Check: the judgment headings alone show this part's progression.
- **O80** **Let each heading answer one question only, concretely and recognizably.** No two half-sentences in one heading; a noun phrase, statement or question may serve. Not vague, no meaning sacrificed for antithesis; siblings cover comparable parts of one higher question, and the content delivers on the heading.
- **O81** **The outline agent writes heading text into the node's published-heading line on the outline.** The writer copies it; the relation agent only reports problems. Check: after any heading-line change and before hand-over, copy all published-heading lines by level into a headings-only markdown file (levels marked with #) and run scripts/voice_check.py on it with `--names <outline file>`; an antithetical heading is a hard error. Run it without `--clarity`, which only lists headings for review (references/clarity-acceptance.md §3).

### 8.3 Sections and ordinals

- **O82** **Start a new section once a knowledge point is finished.** Such a section is one sub-point; its claim states the point's conclusion (what it is, what it shows). A lowest-level prose section stays within 2000 characters in principle; near the cap, divide at a question or argument boundary by sub-point, never mechanically or by topic. A chapter holding several subsections is not bound by this cap.
- **O83** **Number headings by depth with numerals: “1”, “1.1”, “1.1.1”, “1.1.1.1”, “1.1.1.1.1”; no dot after a single-level number; one half-width space between the ordinal and the text. Keep it consistent within a level. Do not skip levels or numbers.** Five heading levels at most (Markdown `##` to `######`; `#` is the title); deeper logical layers get no heading and are sorted out inside the section (O24). The published-heading line carries the ordinal (O81). The conclusion section (`## 结语`) takes no ordinal. Appendices form their own series after it: `## 附录1 …`, `## 附录2 …`, inside `### 附录1.1 …`. Keep long numbering from becoming a reading burden. Check: O87. Format details: references/format-and-maintenance.md.

## 9 Outline Gate: write only after the tree passes

- **O40** **Save the outline, check it, and post it before writing the body text.** T0 sets the save path (SKILL.md) and writes it in the packet. After saving, gate it per this section; T0 then has the list of published-heading lines and N0's claim counter-read before relations are set (SKILL.md §2, row ①). T0 posts it and handles approval (SKILL.md §4, item 1).
- **O84** **Before writing the body text, check only the outline, in this order, and pass the gate.** Criterion, two reads. Cover the children and read only `N0`: can a stranger say why the question matters, each `Q`'s answer, the mechanism as one chain, the link each part carries, and what the reader would mistake for what if any item of the limits were removed? Then the card, by O10's self-check. Then: one question (O85); information test and claim extraction (O86, O87); eight faults (O88); each fact's attachment carries out the placement (§5.3, §5.5); no paragraph row carries a working rule (O57); the figure table and the figure lines meet O92, each no-figure row by one of its reasons; author's estimates/inferences/own calculations need signed derivation rows in any appendix cited; sourced ones keep anchors. Check that each layer's opening reads as a conclusion with content, not whether all nodes are present. Script gate: `scripts/outline_slice.py check-0to1 <outline> --sources <source name>=<path> …` exits 2 on any hard finding:
  - Z-SWAP: a metric in a claim's judgment or cause slot, N0 included (a bare number: warning Z-SWAP?).
  - Z-GIST: a claim's judgment (`判断`) holding a `；`.
  - Z-DENOM: a ratio threshold whose denominator is empty or `<…>`.
  - Z-Q: no Q row, more than four, or a threshold, window or what-would-be-misanswered slot that is empty, `<…>` or a bare `会／是／无`, or an answer node missing, naming no node, or naming N0 or a heading-only node (O10); Z-Q? (warning): an answer node slot naming two or more nodes.
  - Z-FACT: one anchor owned (`写全` or `入注`) by two nodes, a back-reference whose anchor has no owner or names another full-statement place, or a note entry with no destination.
  - Z-QUOTE: a disambiguation quote not a verbatim substring of its anchored source; without `--sources`, Z-QUOTE-SKIP leaves the quotes unchecked.
  - Z-PARA: a heavy node (O57, by full-statement count or derivation row) without paragraph rows `段k` (not split, `段：不拆`, does not excuse it), or a paragraph row citing more than five facts; an unread paragraph-row line (indented, misnumbered, or a note before the colon, `段3（…）：`); `段：不拆` beside numbered rows; a reused number; paragraph row 0 not first; a paragraph row k.j with no paragraph row k, under paragraph row 0, more than one level down, outside its paragraph row k's group, or first in it without a prior link opening on `段k` or `承段k` (carries on from paragraph row k); a top row outside N0 whose prior link reads `解说` (explication); two or more trunk rows without paragraph row 0, or a paragraph row 0 citing a full-statement fact; or N0 over three or more trunk parts (appendices and source lists not counted) with no `段k` row (`段：不拆` included), no lead-pattern row, or a lead-pattern number not in references/lead-patterns.md.
  - Z-SIGN (warning): an unsigned derivation row, whose numbers no leaf may use.
  - Z-SHARE?, Z-DEPTH? (warnings): three or more top rows, the later ones all joined by `承接` (sequence), `并列·附加` (parallel · add-on) or `承段0`; more than five top rows with no paragraph row k.j.
  - Z-SEAT?, Z-FENCE?, Z-OPEN? (warnings): an allocation element or k.j quote missing or not verbatim in the judgment above (FICCStructure.md S08; N0: 判断 or 因), or an N0 top row whose prior link reads `解说`; a reading to avoid in a prior link; paragraph row 0 on its own layout (O57).
  - `--for-nodes <ids>`, for an outline begun before 2026-12-04: leaf Z-SHARE, Z-GIST and Z-PARA's row checks stay hard on the nodes named and only warn elsewhere (Z-PARA? etc.).
  - Z-LEAD? (warning): two or more N0 paragraph rows whose cited facts each sit in one part; a part no N0 row names or cites; N0's unfolding or paragraph rows still carrying the retired lead wording (every Q answered in the lead, a metric cap, one sentence or digest per part or account); N0's lead pattern with no reason, more than two patterns, or two entrance patterns.
  - Z-SHARE and Z-EDGE belong to the Structure Gate (FICCStructure.md S32, S74; FICCStructure.md §7). No leaf is packed while any hard finding stands.

### 9.1 Center and openings

- **O85** **First see whether the whole piece and each part really advance one question or one clear set of questions.** Check: when a part no longer answers the root question, fix the outline first. Do not check further.
- **O86** **Information test: read only the opening of each layer, and restate the block's conclusion and main reasons.** On the outline: cover the lower layers, read only the claim lines. Pass: you restate conclusion and main reasons (a non-argument node: its conclusion alone, the exception in FICCVoice.md §2 C01). Only tone-setting (O20) fails: rewrite. Check claim and published-heading lines per O34. An opening stronger than the body, or covering only the first child, is the commonest fault: check it first (O22). Check signal-to-noise as well: a claim line that will open the lead, a part or section, or a paragraph states the unit's own claim first (in an argument, with its main reason), with no sample list, gloss, source date or roadmap (FICCVoice.md §1/§2 C01).
- **O87** **Extract the claims and delete the satellites. What you read should be the whole text abridged at this layer's grain.** Read in order only each node's opening, down to a chosen layer (with the carry-over after a tone-setting first sentence). Check: headings plus lead give a one-paragraph abstract; plus section openings, a one-page summary; down to each paragraph's claim, an abridged argument. Tone-setting strings (O20), or “this section has a company, a figure, a report” without what they show together, mean rewrite. Putting the children back supplies explanation, evidence and boundaries; never delete important counter-evidence and qualifiers because the text reads more smoothly without them.

### 9.2 Eight faults

- **O88** **Check the outline one by one for the eight most common faults.** Report each per O39. Center drift: a part no longer answers the root question. Mixed levels: overall judgments, local causes and examples at one level. Duplicated function: two nodes do one job for the level above. Logical leap: a missing step leapt with “所以” (O15). Insufficient support: judgment or inference outruns the material below. Missing links: an explanation, argument, mechanism, counter-view or qualifier absent. Awkward order: no reason for this block first, or transitions and cross-branch edges missing. Length imbalance: shares out of line with importance and difficulty. Check: can each sibling pair's placement and order reasons be restated from the neighbours' content?

### 9.3 Write only after the outline passes

- **O89** **Write the outline before the body text (§4.2); in new writing or an authorized reorganization it must also pass the parent–child and subtree tests before you write.** Parent–child: write the parent's claim over the children's claims; check the summary for excess, shortfall and strength (O42). Subtree: take one part and two sections and read each alone as a small complete article (O05). The grouping test is the relation agent's (FICCStructure.md 7.3).

## 10 Secondary entry: rewriting a finished draft

Rewriting an existing draft is not the main line; it enters here under these rules.

- **O36** **When rewriting a finished draft, first summarize its outline from the original and gate it, then rewrite once against the frozen original.** Find how it is actually built and whether that fits the goal. Summarize each claim line from the original's own sentences, in plain language at the original strength, nothing new; take the name table from the original's names; under a functional heading (“背景”“分析”“总结”) add one sentence on what the part covers. Pass the extracted tree through the Outline Gate (§9) and the Structure Gate (FICCStructure.md §7) to expose broken links, then freeze the original as the only fact base. Style-only edits and register conversion start the same way; this outline only shows the original's structure. Three boundaries differ from new writing: (1) new writing may write our own values from signed derivation rows; a rewrite adds no new metric value (a research need returns to new writing). (2) New writing resolves an unclear subject from the source; a rewrite keeps a subjectless original sentence as it stands and reports the doubt. (3) A rewrite may move secondary detail stuffed into the lead back to its full-statement place (O73).
- **O69** **Let the task's permissions decide what a revision may touch.** A style-only edit leaves content and structure untouched; merging a note back into the word, number or sentence it serves counts as wording (FICCVoice.md §3.1). Reorder, split, merge or re-layer only under explicit authorization to reorganize (restructure); opening cleanup: O73. Restructuring checks that points, evidence, counter-evidence, qualifiers, figures and tables, and citations each keep a destination.
- **O70** **Whenever you rewrite existing text, add no facts the original lacks.** Under any permission, reorganizing or supplementing. “Original” is this round's material plus supplements approved for the task; a sourced supplement is not invented. No causation through rhetoric; attribution and degree words keep their strength. Parties, periods, samples and inference attributions that come with the original belong to its sentence: restoring them adds nothing. Claim, carry-over and close sentences, supplied claim paragraphs and the lead only bring forward or gather back conclusions the block has. Speaker and source: FICCVoice.md V27, V28.
- **O71** **Keep author-written sentences verbatim.** The outline agent marks the node `〔作者亲写·逐字〕` (author-written, verbatim); the writer copies it, changing no word or punctuation. No other slot copies it; the dispatch packet attaches the sentence.
- **O72** **In new writing or an authorized reorganization, rearrange order, paragraphs, and headings from the content relations.**
- **O73** **In a style-only edit or transcript cleanup, keep the original's content and structure.** Change no meaning, basis, causation, timing, strength of judgment or speaker on your own; register: references/written-register.md. Flat layout when the original forms no progressive chain, and how to write a chain: FICCVoice.md §1 C04; add no inference to form one. In a rewrite, unless the task turns it off, opening cleanup is allowed: a secondary sample list, parenthetical gloss or source date may move out of the lead, a part or section opening, or a paragraph's first sentence into its supporting sentences or into the existing child section that owns it. Check each destination, and keep the unit's claim line intact.
- **O74** **When the structure itself has a problem, only point it out and explain it separately. Do not rebuild on your own.** So too for problems seen while summarizing the original. Do not cross the task boundary to improve the structure, nor delete information required to be kept to straighten the main line; authorization to reorganize does not move the protective boundary of facts and judgments. A gap in the argument you may not re-research or re-judge is pointed out separately.
- **O75** **Hold the boundary on facts and numbers. Do not correct them under cover of a style edit.** Verify or flag a doubtful fact per the task permissions. Keep the source's number and, for a conversion, its basis. A style-only edit computes no new numbers and never covers an unsourced number with “大概”; separately authorized verification or calculation follows its task.

## 11 Appendix: sources and on-demand references

- Rule history and the origin of user rulings: the Appendix of references/FICCOutline-rationale.md. Grounds of user rulings: references/dev-notes.md.
- The author's original texts excerpted in the development document are for reference only. Do not compare against them while writing.
- **O90** **Write each later user correction to the outline as a rule in the section that governs it.** Record the date and the gist of the original words in the Appendix of references/FICCOutline-rationale.md, and the original words verbatim in the development document.
