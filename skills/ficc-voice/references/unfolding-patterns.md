# Unfolding patterns

The menu of ways to unfold a judgment and to place its subordinates (FC84; panel of 2026-12-06, D7). The writer picks a U form for a section or paragraph group and F forms for the subordinates inside a paragraph, and records the pick in the result sheet (`回执`, one line: `写法：U2；F1、F3`, the U form first, then the F forms); the outline seat may suggest a U form in the node's `展开` line. Checks verify that the pick was carried out, never which pick. Nothing here is a hard rule: the rules stay in FICCStructure.md S08 and S14 and FICCVoice.md V29, and every form keeps them, C08's paragraph limits and V38's tie-out.

Examples quote two of the user's pieces as they stood on 2026-12-06 (`1202NVDA`; `1205AIFunders`, written v10; line numbers of those versions); the quoted text is all the menu relies on. A sketch shows a direction, not wording to copy.

## 选择与混用

- First ask how the section's answer unfolds. Two readings the reader will set against each other: U1. Several subjects or layers on one dimension: U2. A trigger-to-payout chain: U3. A dense grid of numbers: U4. One main U form may lend one other to a single paragraph group.
- Then, for each subordinate in a paragraph, settle its V29 class, then its form. A limit of a seated judgment: F1, else F2 or F4. A short note: F3. Something the host needs two or more sentences to argue: F5. A basis, sample or definition needed only to check a number: F6.
- Signs of a wrong pick: a paragraph opening on a tool word (份额, 口径, 分母, 本文); three or more parentheses in a sentence; a “但／不等于” sentence no later sentence uses; definitions set out before the first number that needs them.

## Subordinate forms (F)

### F1 Limit in the word (词里带限)

**Fit**: a seated judgment's scope or sample limit that a name-table term can carry (“已披露持有人中”, “可见承诺”, “安排额”).
**Skeleton**: subject, boundary word, predicate. Every assertion keeps its object, scope, denominator and attribution through the piece's name table or an unambiguous local back-reference within one paragraph, never across paragraphs. A new paragraph restates the bound with a name-table term or explicit subject; these example strings are not mandatory. Explain the limit once at the highest layer it changes (V29 A2).
**Example**: v10 L61 writes “资管占56.7%”, then a sentence of its own, “这些是已披露持有人中的占比，不是占全部存量”. Sketch: “J.P. Morgan样本里，资管占已披露持有人的56.7%”, the coverage (54.1%) in the same sentence.
**Common faults**: the word dropped at the second assertion; a word coined for the piece and then explained (“本文写……”).

### F2 Collide, then resolve (先撞后解)

**Fit**: a limit that cannot be fused without breaking the sentence core: a multi-limb negation from the disambiguation row (FICCOutline.md O51), a cross-layer ratio.
**Skeleton**: the judgment with its number; at once one sentence that resolves the clash; nothing more on it in this node.
**Example**: 1202NVDA L85: “截至2026-10-25，担保最大毛敞口合计$118.0bn……。最大毛敞口是上限，不是现时余额，也不是预期损失。” All three limbs keep the fixed wording, right after the number.
**Common faults**: the resolving sentence repeated at each later number; a sentence that defends instead of limiting (“这只是算术”).

### F3 One parenthesis (括号一次)

**Fit**: a V29 B note: without it the reader misreads a word, direction or time on the spot; one clause, no judgment of its own.
**Skeleton**: right after the word or number, once; notes on two words in two places; a long one after the 。 (10-13 ruling, V29 B).
**Example**: 1202NVDA L85 “约九成（89.0%，我们自算）”; v10 L53 “（家族按N-CEN申报的主顾问归并）” right after the three shares.
**Common faults**: a parenthesis holding a judgment; three or more in one sentence (voice_check reports). A broken core or patch-readability event goes through V39, including reasoned retention when warranted.

### F4 “But” inside the judgment (判断里带“但是”)

**Fit**: a concession that limits the paragraph's judgment, where a sentence after it would only defend.
**Skeleton**: “A，但B” as the paragraph's first sentence; the rest of the paragraph works for the whole of it.
**Example**: 1202NVDA L85 opens “NVIDIA的每项担保都有上限，至今也没有付过担保款，但没有付过款不等于风险低。” v10 L53's trailing “净增最多只说明它加得最多，不说明Oracle公司债的价格由它定。” is a defence no later sentence uses: fuse it into the opening this way, or drop repetition / apply FICCOutline.md O58, preserving V38.
**Common faults**: a turn whose second half the paragraph never argues; a turn that changes the answer (then it is a sibling step, FICCStructure.md S08 links).

### F5 One layer down as a paragraph (下一层成段)

**Fit**: the host needs two or more sentences of grounds, mechanism, condition or case (FICCStructure.md S14).
**Skeleton**: outline row `段k.j：…｜接前：承段k“<quoted words>”`; the first sentence's subject is the sub-object the quote names; the close hands back to the host.
**Example**: 1202NVDA L85 sets the total guarantee and PORTS-Pike in one flat paragraph. Sketch: 段k “每项担保都有上限……但不等于风险低”; 段k.1 承段k“风险低”: “其中，PORTS-Pike 这项担保……”, closing on why the cap does not make the risk low.
**Common faults**: arithmetic or a basis note as k.j (v10 L243, “这只是算术”: F6); a k.j opening on 此外 or 第二.

### F6 Note into a table (入注成表)

**Fit**: a basis, sample, exclusion, definition or side remark the reader needs only to check a number (`入注`, FICCOutline.md O51).
**Skeleton**: the outline names the destination; the writer puts the text there and lists it in `notes.tsv`; the body keeps the number and at most a clause.
**Example**: v10 L31 (three share denominators: “存量份额除以同日未偿面值，本文写‘占存量’。样本份额除以有持有人数据的面值……本文写‘已披露持有人中的占比’。组合份额……本文写‘占其组合’”) and L33 (four rules: “签字、承诺、信用支持和同一品牌，各有一条不能并算的规矩。第一，签字行不等于持有行……第二，承诺不等于出资……第三，信用支持不是出钱……第四，同一品牌下的寿险、BDC与基金是不同的资产负债表”) become one table in `附录·口径与注解` (share｜denominator｜wording); v10 L243's Athene ratio (“Big Sky一笔350亿美元是上端的5.5倍、下端的8.3倍（我们自算）。分子是一笔交易的融资总额，分母是一家寿险集团的上限金额，层级不同，只作量级对照”) goes to the appendix's second part.
**Common faults**: TSV rows never merged into the finished notes; a note left as the only home of a seated judgment's limit (that limit is V29 A2).

## Unfolding forms (U)

### U1 Readings collide, the basis follows (撞数引出)

**Fit**: two readings on different denominators that the reader will set against each other; it replaces a method chapter.
**Skeleton**: where they first meet, both numbers in one judgment; one clause on why they cannot be compared; the full definitions in the appendix table (F6).
**Example**: v10 L31 states three denominators up front, and the clash comes only at L61 (“不能与上文注册基金的24.8%相加或相比”). Sketch for 2.1: “注册基金约占存量的四分之一，J.P. Morgan样本里资管约占已披露持有人的57%，分母不同，不能比大小”.
**Common faults**: definitions recited before any number needs them; the clash resolved twice.

### U2 Accounts on one basis (同基准分账)

**Fit**: several subjects or layers compared on one dimension.
**Skeleton**: paragraph row 0 states the judgment and the one basis of division, naming the aspects by content; each paragraph's first sentence gives one subject's result on that basis; exceptions in parentheses or table notes.
**Example**: v10 L21 (five layers, each seen by a different source) ends on the piece's own rules (“五层七类定下……三种份额定下……四条规矩……”). Sketch: keep the layers and sources, open each layer's paragraph on what can be seen there, and move the closing sentence of rules to the first uses in 2.1, 3.1, 5.3 and the appendix.
**Common faults**: paragraph row 0 saying “先……再……分写”; the basis switched midway (FICCStructure.md S24).

### U3 Chain with nested limits (链式嵌限)

**Fit**: a trigger, effect and payout chain (guarantees, covenants, contagion).
**Skeleton**: one paragraph per link in chain order; a condition that changes the downstream path is a sibling turn (FICCStructure.md S08 links); a local scope word stays inside its link.
**Example**: 1202NVDA L6: “眼下还不用付约定损失款，因为这笔款要等楼宇投入使用后才支付……但没付过不等于没有风险：最大一项在楼宇投用前就可能触发”. The turn changes the path, so it is a step, not a defence.
**Common faults**: limits gathered in a closing paragraph; a defence dressed as a turn.

### U4 The figure or table carries the detail (图表担明细)

**Fit**: a grid of numbers by bucket, family or period (FICCVoice.md C11).
**Skeleton**: the figure or table and its note hold every bucket and basis; the body paragraph gives the criterion, the largest gap and one exception.
**Example**: v10 L53 carries three family shares, a series net increase and the MCP case in one paragraph (“三家分别持有约73.7亿美元、52.2亿美元和29.9亿美元，占注册基金所持面值的24.6%、17.5%和10.0%……从5–7月到8–9月所持面值净增约14.3亿美元……Oracle的强制可转优先股（MCP，6.50% Series D，50亿美元）也以Capital Group为大”). Sketch: 图2 holds the shares; the body keeps “集中在三家，Capital Group加得最多” and the MCP exception. 1202NVDA's figure notes carry the bases, such as “线宽不代表金额，不能读流量大小” (L16) and “上限不能当余额，不同性质不相加” (L64), so the body need not.
**Common faults**: the body retelling the figure's rows; a figure note losing a basis the body moved there.
