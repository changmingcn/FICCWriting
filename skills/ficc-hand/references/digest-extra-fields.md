# Digest extra fields (FICC)

T0 pastes this section verbatim into the digest wave's COMMON file; the digest template itself is in the `digester` card (`~/.claude/agents/digester.md`). It does not change the template; it only adds fields to every FACTS row and a few constraints on how to write. The packet's state card names the trunk question and the role and expected use of the question this source serves (research-agent `references/framing.md` (Task roles)); read that line before the source.

Record every load-bearing figure (FACTS row) in full, once; where an item is missing, write “原文没给” and name whose original it is:
- the indicator's full name; measurement basis: stock or flow, gross or net, transaction basis or valuation adjustment, coverage (all or one category, private or official included or not); units as in the original, not converted by hand; time basis, sample, period, base period, denominator;
- who calculated it: the original's author, management, media retelling, a filing, or our own calculation (mark “我们自算”);
- vintage: where statistics were revised or a table's definition changed, state which version (example: from a certain quarterly vintage of Z.1 on, hedge funds are listed separately);
- holders, custodians, channels: whether people, accounts or institutions are counted, and what is mixed into a balance;
- dates: the date printed on the original (cover, masthead, disclosure appendix) > the source-list date > the file name's collection date (write “M月D日收录”); “as of” is the data cutoff date, not the release date; do not infer the release date from the file name; dates outside the current year carry the year;
- anchor: `S<source id> L<original line>`, line numbers down to the line.

How to write:
- Three layers: what the original wrote, retelling (“据X”), our inference (marked “我们推断”); hedge words at the original's strength.
- Attribute a view only to the house whose original sentence said it; plural speakers stay plural; do not put a dataset's name in an institution's mouth.
- Quote the whole sentence: the second half of the same line is often a reversal.
- When the same institution says different things at different times, record a version chain (date plus original words); do not treat it as a misquote.
- Two reports from the same house on the same day: tell them apart with a short title each.
- For what the material does not say, write “原文没说X”; do not write it as a denial, and do not fill in for the original. In a source with figures, look at the figure titles, axis labels and notes first, also before a superlative (“最／首次／唯一”).
- Names follow the original's terms; do not coin names.

Figures (charts, diagrams and table images that carry a key point: the macro thread, the fund-flow thread, market mechanisms, full-picture data, important changes and the like):
- Open the images themselves (`images/` beside the converted md, or the rendered page); a caption or a `<details>` estimate is not a reading.
- One line per such figure: `原图｜<图号，如Figure 3>｜<英文图题>｜第<n>页｜<图片路径>｜显示：<一句，带口径>｜数据截至<日期>｜不能读成：<…>`. None: `原图｜无`.
- A figure not opened: `图未读｜第<n>页｜<图号或图题>｜<原因>`. A bare `图未读` (figure not read) does not count.
- Text conversion silently drops a docx report's native charts. The rendered page is the original; `word/charts/chart<N>.xml` in the zip is a data anchor for an own redraw, never an image path.

Filings and sell-side tables:
- A trailing “primarily related to” or “driven by” clause in a filing or CFO commentary: after a change (“increased from … to …”) it explains the change, so record it against that change; after a level it describes that level, so record it against that level; when unclear, quote it and mark the basis unclear.
- A sell-side coverage or exposure ratio is tied to the same house's model cells (numerator and denominator by row and column); one with no cells behind it is marked “模型未给”.
- When an exhibit's title and its table differ in basis, recompute one cell, record the table's basis and cite the table.
- Shares by purchase channel (“bought with X”) are not funders: a share of purchases made with X never names X as who paid.
- Before tables from a house and an issuer are set side by side, align the house's year label to the issuer's fiscal year (write both labels).
