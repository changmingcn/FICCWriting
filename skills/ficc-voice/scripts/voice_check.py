#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""voice_check.py v4.12.0 (2026-12-05) -- FICCVoice fingerprint report.

Default mode keeps six hard checks (H1-H6) and the existing result schema;
semantic_reviews holds H7, the H10 hint and 重段待处置 in both modes (v4.7), and
工作词待处置, the outline working words in prose (v4.12; H1 in v4.11).
With --clarity, H2-H4 are semantic-review candidates, not hard failures;
only H1, H5 and H6 set exit code 1.  The heuristics do not prove clarity.
H7 (cross-paragraph repetition: trigger A long verbatim run, trigger B an
opening that echoes an earlier preview) is a review candidate in both modes
and never sets the exit code.  v4.7 (user decision 2026-11-21): H10 (> ten
sentences) is a review hint, no longer hard in any mode; a paragraph with
>= 30 number strings enters semantic_reviews as 重段待处置 (mandatory
disposition by the apply / acceptance seat: table it, split it with subject,
period, basis and qualifiers re-carried in each part, or attach a
verifier-signed proof that it cannot be divided) and is listed under its own
labelled line in the text report; neither sets the exit code.

Density counts never change the exit code.  Handling of the flagged rows
before handoff is defined in references/clarity-acceptance.md; density
rows are report-only.  Since v4.5 the 不是……而是 and
段末升华 rows list each hit's line and quote under the row (text report) and
in density_hits (--json); positions are reporting only.  The author corpus and 2026.02
control columns are descriptive, not evidence that a sentence is clear.

The v4 hazard list (隐患清单) remains report-only: 承前省略, 句首代词,
分句过多, 的≥3, 无施事被动, 而则并且, 双重否定, 名词化, and, with
--names <outline.md>, 名字表禁用词.  It never carries a "！".

Usage:
  voice_check.py <file.md> [--clarity] [--lecture] [--json] [--names OUTLINE.md] [--hazards-only]
                 [--para-stats] [--max-para-cjk N] [--exempt WORD ...] [--outline OUTLINE.md]
  voice_check.py --selftest [--clarity] [--letters PATH]
  voice_check.py --baseline [--letters PATH] [--extra FILE ...] [--per-doc]

Checks (H2-H4 are hard only in the compatibility default):
  H1 internal working labels in the prose: 【S12】, [src:, 〔〕 holding a file
     name or a line marker (〔nine-sections.md〕, 〔L120〕, 〔L12-L30〕, 〔x#L5〕, 〔第3行〕);
     (v4.11 also held the outline's working words; v4.12 moved them to 工作词待处置)
  工作词待处置 (semantic_reviews, both modes, v4.12; user ruling 2026-12-05: the
     writer is told the words before writing, the check after writing reports)
     one row per line holding an outline working word 根判断 主判断 开篇第N问
     问题卡 写全处 回指 段行 限栏 摘要层 旧稿 (outline_slice.H1_WORK_WORDS; 自主判断,
     阶段行情, 问题卡在, 保留表决, 撤回指令 pass), in the H1 scope (body prose,
     table cells, appendix; JSON key 'words').  Mandatory disposition before
     delivery (write the name table's 本篇写法 or say it in plain words), listed
     under its own labelled line, never the exit code.  A word inside a term the
     --names outline's name table publishes (本篇写法 column) passes; without an
     outline, --exempt WORD … lets named words pass
  H2 opening that announces the plan (first two paragraphs)
  H3 one-point-per-line tag list (>=3 consecutive marked lines, each <=20 zi)
  H4 paired / antithetical headings
  H5 corner-bracket quotes 「」『』 anywhere in the file (appendix, tables and
     headings included); only fenced code and inline backtick code are skipped
  H6 full-width semicolon ； in a prose line (user ruling 2026-10-17, FICCVoice V07);
     table rows, list rows (-, *, + or 1. / 1．), headings, fenced and inline code
     and anything after the first 附 heading are skipped
  H7 (review only, both modes; same scope as H6; only CJK characters and
     digits are counted) A: two paragraphs share a run of >= H7_MIN_RUN (20)
     counted characters.  B: >= H7_ECHO_GROUP (3) later paragraph openings
     each echo a sentence or clause of the same earlier paragraph (contained,
     or difflib ratio >= H7_ECHO_RATIO 0.75; opening >= H7_ECHO_MIN 8 counted
     characters).  Rule C23 check items, C04, C20; a re-mention
     carries one more layer per C07
  H9 (review only, --clarity only, v4.4; trimmed v4.5) nominalized views
     (FICCVoice V57): 读法, 解读, 视角, 判别读数, 推断加强, 判断…加强, 占上风,
     站在…一边 in prose lines (list rows included, inline code masked); one
     entry per hit.  框架, 让步 and 的分量 were removed on 2026-10-24
  H10 (review hint in both modes since v4.7; hard 2026-10-16 to v4.6) a body
     prose paragraph with more than ten sentences (rule C08); headings, table
     rows, fenced code, quote blocks and list rows are never paragraphs; scope
     as H6.  A direct quote “…” counts as one sentence: the sentence ends
     inside it only at its last mark (W4b).  Paragraph statistics (--json "paragraphs", --para-stats): per
     paragraph sentences, CJK, number strings (digit runs, decimals kept),
     over_10_sentences, over_30_numbers (>= 30 strings) and over_cjk_cap
     (--max-para-cjk N; over it is a review candidate C08-cjk, never hard)
  重段待处置 (semantic_reviews, both modes, v4.7) a body prose paragraph with
     >= 30 number strings (over_30_numbers); mandatory disposition, never hard
  段首信噪比 (hazard list, --clarity only, v4.6; user ruling 2026-11-21: the
     whole-piece lead, every part or section opening and every paragraph's
     first sentence carry the highest signal-to-noise ratio) the opening
     sentence of the lead, of a section opening paragraph or of any paragraph
     of two or more sentences packs >= 4 number strings, or >= 2 parenthetical
     asides, or opens an argument paragraph with raw source compilation
     (据…披露/统计/季报/报告) or a roadmap (本节/下文/接下来…); report only
  导语线索 (--clarity only, v4.8; FICCVoice C03, clarity-acceptance §3; JSON
     "lead_clues", report only, no threshold, exit code unchanged) the lead runs
     from the title line (a level-1 heading before any prose) to the first
     '## ' heading, else 导语边界未核; it lists the lead's CJK against N0's
     上限<N>字 (--names outline), with three or more parts the parts it never
     points to (第k章, k节, k.k节, 第k部分), asides other than pointers (下称…,
     chapter, section, figure, table, appendix numbers) with place and count per
     hundred CJK, sentences with two or more non-date numbers, and H7 pairs of a
     lead paragraph with a part's first paragraph (逐部镜像候选 when three or
     more lead paragraphs each pair with a different part).  v4.8 also stops a
     title H1 from marking the first paragraph as a section opening.  v4.8.1
     (review round 1): parts headed 附录/出处/参考文献/参考资料 are left out by
     outline_slice.PART_SKIP_RE (one test with the outline gates and the pack);
     第1、2章 and 第1至3章 point to each chapter they cover; a four-digit amount
     (2000亿元) or a range (10-20亿元) followed by a unit is no date; the mirror
     clue needs three or more different parts paired
  表格与附录 (v4.9, both modes; JSON "scope_spans") H1 also reads table cells
     (body and appendix) and appendix prose lines (hard, span table/appendix),
     名字表禁用词 (--names) also reads table cells, appendix prose and appendix
     headings; one report line names the tables (count, rows) and the appendix
     headings the other checks skip (H6 keeps the V07 table exception)
  附录回指核数 (v4.9, both modes, advisory, exit code unchanged; JSON
     "appendix_refs") a sentence pointing to 附录N lists its $-figures and
     percentages that appendix N does not hold
  骨架 (v4.10, --clarity only; JSON "skeleton") the headings and the first sentence of
     every body paragraph, level by level, with the paragraph count of each section:
     read it after the cold read.  定义句 and 括注过长过密 (hazard list, --clarity only) are
     clues for notes that interrupt the argument.  层次线索 (v4.13, --clarity only; JSON
     "layer_clues"; fractal-layer panel D6) a sentence with three or more brackets, a
     paragraph whose first sentence opens on a tool word (份额, 口径, 分母, 规矩, 本文, 下文,
     本节, 我们自数), a paragraph whose first sentence only lays the text out (段首分写, v4.13.1:
     分写, 先……再 with a layout verb 写/讲/说/看/谈/论/交代/介绍/分析/展开, or 先……再 after a
     text subject 本文/本节/下面/下文/以下; a content 先……再 such as 先流入……再转向 is none),
     and, with --outline OUTLINE.md (default: the --names outline, v4.13.1), a sentence
     holding the X of the outline's 不写成X／不读成X／不等于X or a 禁写／下游禁改边界 cell
     value (4 or more characters) next to a negation (不是,
     不等于, 不说明, 不排, 不写): a fence recited to the reader.  None of them touches the exit code
Current review: FICCVoice.md V02/V11/V13/V25/V37-V40, rule C01
and references/clarity-acceptance.md.  H1 also follows FICCOutline.md 4.2;
H5 follows references/format-and-maintenance.md 1 (user ruling 2026-10-12:
quotes are “”, with ‘’ inside).  H6 follows FICCVoice.md V07 (user ruling
2026-10-17: no semicolons in prose; tables and real lists excepted).
Details: scripts/README.md.
"""
import argparse
import difflib
import io
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outline_slice import PART_SKIP_RE  # noqa: E402  (v4.8.1: the one 附录/出处 part test, shared with the gates)
from outline_slice import H1_WORK_RE, exempt_at, published_terms  # noqa: E402  (v4.11: the outline working words)

VERSION = '4.13.1'
VERSION_DATE = '2026-12-06'
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
CORPUS_DIR = os.path.join(SKILL_DIR, 'references', 'corpus')
EXEMPLARS = ['nine-sections.md', 'panda-on-options.md']
DEFAULT_LETTERS = os.path.expanduser(
    '~/ficc-letters/letters.txt')
CONTROL_ISSUE = '2026.02'  # AI-assisted: excluded from the baseline, used as control
DEDUP_ISSUE = '2025.12'    # same text as "九节": counted once, via nine-sections.md
SHORT_TEXT = 1500          # below this many CJK chars densities are noisy

# ---------------------------------------------------------------------------
# Baseline (author corpus).  Regenerate with:  voice_check.py --baseline ...
# Per document: count / CJK chars * 10000 over the same scope the checker uses.
# median / p90 = linear interpolation over documents (numpy default method).
# ---------------------------------------------------------------------------
# BEGIN BASELINE
BASELINE = {
    '_meta': {'date': '2026-10-08', 'docs': 82, 'control': '2026.02', 'dedup': '2025.12=nine-sections.md',
              'method': 'per-doc count/CJK*1e4; median & p90 by linear interpolation'},
    'bushi': {'median': 0.00, 'p90': 6.50, 'control': 53.28},
    'dash': {'median': 0.00, 'p90': 0.30, 'control': 0.00},
    'coda': {'median': 0.00, 'p90': 0.00, 'control': 0.00},
    'short3': {'median': 0.00, 'p90': 0.00, 'control': 0.00},
    'filler': {'median': 0.00, 'p90': 2.68, 'control': 5.92},
    'normative': {'median': 0.00, 'p90': 0.00, 'control': 0.00},
    'women': {'median': 79.72, 'p90': 114.79, 'control': 9.87},
    'wo': {'median': 0.00, 'p90': 15.92, 'control': 10.85},
    'paren': {'median': 1.91, 'p90': 10.31, 'control': 0.00},
    'parallel3': {'median': 0.00, 'p90': 0.00, 'control': 10.85},
}
# END BASELINE

METRICS = [
    ('bushi', '不是……而是'),
    ('dash', '破折号——'),
    ('coda', '段末升华'),
    ('short3', '连续三短句'),
    ('filler', '本质上等五词'),
    ('normative', '无人称规范句'),
    ('women', '「我们」'),
    ('wo', '「我」(不含我们)'),
    ('paren', '括号插话'),
    ('parallel3', '三连排比'),
]
LECTURE_SILENT = {'wo', 'paren'}
SEMANTIC_REVIEW_CODES = {'H2', 'H3', 'H4', 'H7', 'H9'}  # hard in default mode, review under --clarity (H7: both)
HEAVY_PARA_CODE = '重段待处置'
WORK_CODE = '工作词待处置'  # v4.12 (user ruling 2026-12-05: instruct before writing, report after): outline working words
HINT_CODES = {'H10', HEAVY_PARA_CODE, 'C08-cjk', WORK_CODE}  # review hints in both modes (v4.7), never hard
FLAG_MIN_COUNT = 3  # "一篇里出现一两处是文章" -- one or two hits never get a flag

# ---------------------------------------------------------------------------
# Character helpers
# ---------------------------------------------------------------------------
CJK_RE = re.compile(r'[一-鿿]')
ZI_RE = re.compile(r'[一-鿿A-Za-z0-9]')


def cjk(s):
    """CJK ideographs (the per-10k denominator)."""
    return len(CJK_RE.findall(s))


def zi(s):
    """Length in 'zi': CJK ideographs + ASCII letters/digits; punctuation and spaces excluded."""
    return len(ZI_RE.findall(s))


def dwidth(s):
    return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in s)


def pad(s, w, right=False):
    gap = ' ' * max(0, w - dwidth(s))
    return gap + s if right else s + gap


# ---------------------------------------------------------------------------
# Line model
# ---------------------------------------------------------------------------
FENCE_RE = re.compile(r'^\s{0,3}(```|~~~)')
APPENDIX_RE = re.compile(r'^\s{0,3}#{1,2}\s*附')
ATX_RE = re.compile(r'^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$')
IMG_RE = re.compile(r'^!\[')
EMPH_RE = re.compile(r'\*\*|__|`')

# Plain-text section lines: 第X章/节/部分, 一、 / 一． / 一， , （一）
PLAIN_HEAD_RE = re.compile(
    r'^(?:(?P<l1>第[一二三四五六七八九十百零〇\d]{1,4}[章节部分篇讲课])[\s：:、．.]*'
    r'|(?P<l2>[一二三四五六七八九十]{1,3}(?:[、，,]|[．.](?!\d)))\s*'
    r'|(?P<l3>[（(][一二三四五六七八九十]{1,3}[）)])\s*)')

# List-item starters for H3 (packet list + bullet glyphs + （1）)
LIST_START_RE = re.compile(
    r'^(?:[-*+](?=\s)|[•·●▪◦‧∙]'
    r'|\d{1,2}[.．](?!\d)|\d{1,2}[、)）]|[（(]\d{1,2}[）)]'
    r'|第[一二三四五六七八九十\d]{1,3}[、，,：:]'
    r'|其[一二三四五六七八九十](?=[、，,：:\s]))\s*')

# Heading ordinal prefixes stripped before H4 comparisons.  2026-11-07 numeric
# ordinals: a bare level-1 integer needs whitespace after it (so "2025年" is never
# cut), and 附录N / 附录N.M is an ordinal too.
HEAD_ORD_RE = re.compile(
    r'^(?:第[一二三四五六七八九十百零〇\d]{1,4}[章节部分篇讲课][\s：:、．.]*'
    r'|[一二三四五六七八九十]{1,3}(?:[、，,]|[．.](?!\d))\s*'
    r'|[（(][一二三四五六七八九十\d]{1,3}[）)]\s*'
    r'|\d{1,2}(?:\.\d{1,2})*(?:、|[.．](?!\d))\s*'
    r'|\d{1,2}(?:\.\d{1,2})+\s+'
    r'|\d{1,2}\s+'
    r'|附录\d{1,2}(?:\.\d{1,2})*\s*)')


class Line(object):
    __slots__ = ('no', 'raw', 'kind', 'content', 'quote', 'level', 'title',
                 'otype', 'starter', 'rest', 'appx')

    def __init__(self, no, raw, kind, content='', quote=False):
        self.no, self.raw, self.kind, self.content, self.quote = no, raw, kind, content, quote
        self.appx = False  # v4.9: at or after the first 附 heading (classify(..., whole=True) only)
        self.level = 0
        self.title = ''
        self.otype = ''
        self.starter = ''
        self.rest = ''


def is_table(st):
    return st.startswith('|') or st.count('|') >= 2


def plain_heading(st):
    m = PLAIN_HEAD_RE.match(st)
    if not m:
        return None
    rest = st[m.end():].strip()
    if len(rest.replace(' ', '')) > 40:
        return None
    if re.search(r'[。；;]', rest) or re.search(r'[，,、]$', rest):
        return None
    if m.group('l1'):
        return 11, 'l1', rest
    if m.group('l2'):
        return 12, 'l2', rest
    return 13, 'l3', rest


def split_starter(content):
    """Return (starter, rest) if the line opens with a list marker, else ('', content)."""
    norm = re.sub(r'^(?:\*\*|__)+', '', content)
    m = LIST_START_RE.match(norm)
    if not m:
        return '', content
    rest = EMPH_RE.sub('', norm[m.end():]).strip().lstrip('、，,：:').strip()
    return norm[:m.end()].strip(), rest


def classify(text, whole=False):
    """Line model of the body (up to the first 附 heading).  whole=True (v4.9) reads the whole file and marks the
    lines at and after that heading with .appx; the body checks keep using the default call, so their scope is
    unchanged."""
    text = text.lstrip('﻿').replace('\r\n', '\n').replace('\r', '\n')
    text = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    lines = []
    in_code = False
    appx_no = None
    for no, ln in enumerate(text.split('\n'), 1):
        if not in_code and appx_no is None and APPENDIX_RE.match(ln):
            if not whole:
                break
            appx_no = no
        if FENCE_RE.match(ln):
            in_code = not in_code
            lines.append(Line(no, ln, 'code'))
            continue
        if in_code:
            lines.append(Line(no, ln, 'code'))
            continue
        st = ln.strip()
        if not st:
            lines.append(Line(no, ln, 'blank'))
            continue
        quote = False
        if st.startswith('>'):
            quote = True
            st = re.sub(r'^(?:>\s?)+', '', st).strip()
            if not st:
                lines.append(Line(no, ln, 'blank', quote=True))
                continue
        if IMG_RE.match(st):
            lines.append(Line(no, ln, 'image', st, quote))
            continue
        if is_table(st):
            lines.append(Line(no, ln, 'table', st, quote))
            continue
        m = ATX_RE.match(st) if not quote else None
        if m:
            L = Line(no, ln, 'heading', st)
            L.level = len(m.group(1))
            L.title = m.group(2)
            lines.append(L)
            continue
        ph = plain_heading(st) if not quote else None
        if ph:
            L = Line(no, ln, 'cand', st)
            L.level, L.otype, L.title = ph
            lines.append(L)
            continue
        L = Line(no, ln, 'prose', st, quote)
        L.starter, L.rest = split_starter(st)
        lines.append(L)
    # Three or more consecutive same-type plain ordinal lines with no prose
    # between them are a list, not headings.
    i, n = 0, len(lines)
    while i < n:
        if lines[i].kind != 'cand':
            i += 1
            continue
        group, j = [lines[i]], i + 1
        while j < n and lines[j].kind in ('blank', 'cand'):
            if lines[j].kind == 'cand':
                if lines[j].otype != group[0].otype:
                    break
                group.append(lines[j])
            j += 1
        if len(group) >= 3:
            for L in group:
                L.kind = 'prose'
                m = PLAIN_HEAD_RE.match(L.content)
                L.starter = L.content[:m.end()].strip()
                L.rest = EMPH_RE.sub('', L.title).strip()
        else:
            for L in group:
                L.kind = 'heading'
        i = j
    if appx_no is not None:
        for L in lines:
            L.appx = L.no >= appx_no
    return lines


# ---------------------------------------------------------------------------
# Hard failures
# ---------------------------------------------------------------------------
H1_TAG_RE = re.compile(r'【S\d+|〔S\d+〕')
H1_SRC_RE = re.compile(r'\[src:', re.I)
H1_BRACKET_RE = re.compile(r'〔([^〔〕\n]{1,120})〕')
FILE_EXT = (r'(?:md|markdown|txt|py|json|jsonl|csv|tsv|xlsx?|docx?|pdf|html?|ya?ml|'
            r'ipynb|pptx?|png|jpe?g|gif|svg|sh|tex|bib|log)')
H1_FILE_RE = re.compile(r'[\w\-~/]+\.' + FILE_EXT + r'(?![A-Za-z0-9])|~/|\.\.?/|/Users/', re.I)
H1_LINE_RE = re.compile(
    r'(?<![A-Za-z])L\d+\s*[-–—~～至到]\s*L?\d+'
    r'|(?<![A-Za-z])L\d{3,}(?![A-Za-z0-9])'
    r'|#L?\d+'
    r'|[:：]\s*L\d+(?![A-Za-z0-9])'
    r'|第\s*\d+\s*行')

# 本文将/本篇将 count only when an arrangement verb follows: the author's own
# 「本文将大量使用案例而不是公式」(熊猫讲期权 L3) is a promise about method, not a plan.
H2_PHRASE_RE = re.compile(
    r'本文旨在|本篇旨在|本文分(?:为|成|别|[一二三四五六七八九十两\d])|下面将从|以下将从'
    r'|(?:本文|本篇|下文|以下|下面)(?:将|拟)会?'
    r'(?:重点|主要|简要|着重|首先|先|依次|逐一|分别|集中|进一步)?'
    r'(?:从|分[为成别]|围绕|按照?|讨论|探讨|分析|梳理|回顾|介绍|阐述|论述|展开|聚焦|考察|解读|剖析|总结|说明|对)')
H2_SEQ_RE = re.compile(r'首先.*?其次.*?最后')
H2_PART_RE = re.compile(r'第一部分.*?第二部分')

H3_MAX_ZI = 20
H4_MIN_LEN = 6
H4_PATTERNS = [
    (re.compile(r'不是.*?而是'), '标题含「不是……而是」'),
    (re.compile(r'[：:]\s*不是'), '标题含「：不是」'),
    (re.compile(r'(?<![A-Za-z])vs\.?(?![A-Za-z])', re.I), '标题含「vs」'),
]
PUNCT = set('，。、；：？！“”‘’「」『』（）()《》〈〉【】〔〕—…·,.;:?!\'"-/|~～')


def snippet(s, n=60):
    s = s.strip()
    return s if len(s) <= n else s[:n] + '…'


def h1_hits(c):
    """H1 labels in one line (v4.12: the outline working words moved to work_hits, a review row)."""
    hits = []
    m = H1_TAG_RE.search(c)
    if m:
        hits.append(m.group(0))
    m = H1_SRC_RE.search(c)
    if m:
        hits.append('[src:')
    for bm in H1_BRACKET_RE.finditer(c):
        inner = bm.group(1)
        if H1_FILE_RE.search(inner) or H1_LINE_RE.search(inner):
            hits.append(bm.group(0))
    return hits


def work_hits(c, exempt=()):
    """v4.12: the outline working words (H1_WORK_RE) in one line, each once; a word inside an exempt term (the name
    table's 本篇写法, --exempt) passes."""
    out = []
    for m in H1_WORK_RE.finditer(c):
        if m.group(0) not in out and not exempt_at(c, m.start(), m.end(), exempt):
            out.append(m.group(0))
    return out


def check_work_words(lines, wlines, exempt=()):
    """工作词待处置 (v4.12): one review row per line holding outline working words, in H1's scope (body prose lines,
    then table cells and appendix lines with their span).  Never hard; the apply or acceptance seat disposes of each
    one (the name table's 本篇写法, or plain words) before delivery."""
    out = []
    for L in [L for L in lines if L.kind == 'prose'] + [L for L in span_lines(wlines) if L.kind in ('table', 'prose')]:
        ws = work_hits(L.content, exempt)
        if not ws:
            continue
        row = {'code': WORK_CODE, 'line': L.no, 'quote': L.quote, 'words': ws, 'text': snippet(L.content)}
        if L.kind == 'table' or L.appx:
            row['span'] = span_of(L)
            row['desc'] = ('附录表格单元格' if L.appx else '表格单元格') if L.kind == 'table' else '附录'
        else:
            row['desc'] = '正文'
        row['desc'] += '出现提纲工作词：' + '、'.join(ws)
        out.append(row)
    return out


def check_h1(lines):
    out = []
    for L in lines:
        if L.kind != 'prose':
            continue
        c = L.content
        hits = h1_hits(c)
        if hits:
            out.append({'code': 'H1', 'line': L.no, 'quote': L.quote,
                        'desc': '正文出现内部标签：' + '、'.join(hits[:4]),
                        'text': snippet(c)})
    return out


def check_h2(lines):
    paras = [L for L in lines if L.kind == 'prose']
    window = []
    for L in paras[:2] + [P for P in paras if not P.quote][:2]:
        if L not in window:
            window.append(L)
    for L in window:
        m = H2_PHRASE_RE.search(L.content)
        if m:
            return [{'code': 'H2', 'line': L.no, 'quote': L.quote,
                     'desc': '开头交代安排：「%s」' % m.group(0), 'text': snippet(L.content)}]
        if H2_SEQ_RE.search(L.content):
            return [{'code': 'H2', 'line': L.no, 'quote': L.quote,
                     'desc': '开头交代安排：同段「首先……其次……最后」', 'text': snippet(L.content)}]
    joined = ''.join(L.content for L in window)
    if H2_PART_RE.search(joined):
        L = next((P for P in window if '第一部分' in P.content), window[0])
        return [{'code': 'H2', 'line': L.no, 'quote': L.quote,
                 'desc': '开头交代安排：「第一部分……第二部分」', 'text': snippet(L.content)}]
    return []


def check_h3(lines):
    out, run = [], []

    def flush():
        if len(run) >= 3:
            out.append({'code': 'H3', 'line': run[0].no, 'end_line': run[-1].no,
                        'quote': any(L.quote for L in run),
                        'desc': '每点一行的标签清单（连续 %d 行，每行去掉起头后不超过 %d 字）'
                                % (len(run), H3_MAX_ZI),
                        'text': ' / '.join(snippet(L.content, 24) for L in run[:4])})

    for L in lines:
        if L.kind == 'blank':
            continue
        if L.kind == 'prose' and L.starter and L.rest and zi(L.rest) <= H3_MAX_ZI:
            run.append(L)
            continue
        flush()
        run = []
    flush()
    return out


def head_core(title):
    t = EMPH_RE.sub('', title).strip()
    t = HEAD_ORD_RE.sub('', t, count=1).strip()
    return t


def skeleton(core):
    t = core.rstrip('？?！!。：: ')
    return ''.join(c for c in t if c in PUNCT)


def check_h4(lines):
    out = []
    heads = [L for L in lines if L.kind == 'heading']
    prev = {}
    for L in heads:
        core = head_core(L.title)
        for rx, desc in H4_PATTERNS:
            if rx.search(core):
                out.append({'code': 'H4', 'line': L.no, 'quote': False,
                            'desc': '对偶小标题：' + desc, 'text': snippet(L.content)})
                break
        for lv in list(prev):
            if lv > L.level:
                del prev[lv]
        P = prev.get(L.level)
        if P is not None:
            a, b = head_core(P.title), core
            na, nb = a.replace(' ', ''), b.replace(' ', '')
            sk = skeleton(a)
            common = next((i for i, (x, y) in enumerate(zip(na, nb)) if x != y), min(len(na), len(nb)))
            if (len(na) == len(nb) >= H4_MIN_LEN and sk and sk == skeleton(b)
                    and common * 2 < len(na)):  # 上篇/下篇 series titles are not couplets
                out.append({'code': 'H4', 'line': L.no, 'quote': False,
                            'desc': '对偶小标题：与 L%d 等长（%d 字）且标点骨架相同（%s）'
                                    % (P.no, len(nb), sk),
                            'text': snippet(P.content, 30) + ' ｜ ' + snippet(L.content, 30)})
        prev[L.level] = L
    return out


H5_RE = re.compile(r'[「」『』]')
H5_CODE_RE = re.compile(r'(`+)[^\n]+?\1')
H5_CTX = 12


def check_h5(text):
    # Whole file, unlike H1-H4: appendix, tables, headings and quote blocks too.
    # Only fenced code and inline backtick code are skipped. One hit per bracket.
    text = text.lstrip('\ufeff').replace('\r\n', '\n').replace('\r', '\n')
    out = []
    in_code = False
    for no, ln in enumerate(text.split('\n'), 1):
        if FENCE_RE.match(ln):
            in_code = not in_code
            continue
        if in_code:
            continue
        masked = H5_CODE_RE.sub(lambda m: ' ' * len(m.group(0)), ln)
        for m in H5_RE.finditer(masked):
            i = m.start()
            out.append({'code': 'H5', 'line': no, 'quote': ln.lstrip().startswith('>'),
                        'desc': '直角引号%s：引号用“”，里层用‘’' % m.group(0),
                        'text': ln[max(0, i - H5_CTX):i + H5_CTX + 1].strip()})
    return out


# H6: full-width semicolon in prose (FICCVoice V07, user ruling 2026-10-17).
# Same scope as H1 (classify: before the first 附 heading; fenced code, tables,
# images and headings already excluded).  Real list rows are exempt: a line that
# opens with -, *, + (followed by a space) or 1. / 1． .  Inline backtick code is
# masked.  One hit per line; the count of ； goes into the description.
H6_RE = re.compile(r'；')
H6_LIST_RE = re.compile(r'^(?:\*\*|__)*(?:[-*+]\s|\d{1,3}[.．](?!\d))')
H6_CTX = 12


def check_h6(lines):
    out = []
    for L in lines:
        if L.kind != 'prose' or H6_LIST_RE.match(L.content):
            continue
        masked = H5_CODE_RE.sub(lambda m: ' ' * len(m.group(0)), L.content)
        hits = [m.start() for m in H6_RE.finditer(masked)]
        if not hits:
            continue
        i = hits[0]
        out.append({'code': 'H6', 'line': L.no, 'quote': L.quote,
                    'desc': '正文分号 %d 处：改成句号、拆成短句（FICCVoice V07；表格行、清单行例外）'
                            % len(hits),
                    'text': L.content[max(0, i - H6_CTX):i + H6_CTX + 1].strip()})
    return out


# H7: verbatim or near-verbatim repetition across paragraphs (v4.3; review only,
# never in `hard`).  Rule C23 check items with C04 and C20: a claim or
# carry-over paragraph that previews the later openings word for word is a table
# of contents, not a step on the chain; a re-mention carries one more layer (C07).
# Scope as H6 (classify; list rows skipped too).  A paragraph is a run of
# consecutive prose lines; a blank line or any skipped line (heading, table,
# image, list row, code) ends it, and so does a switch into or out of a quote
# block.  Only CJK characters and digits are counted ("counted text"); Latin
# letters, punctuation, spaces and markup are dropped before comparing.
# Trigger A (long run): two paragraphs share a run of >= H7_MIN_RUN counted
#   characters; 20-gram index on the counted text, one entry per pair, the longest.
# Trigger B (opening echo): the first sentence of a paragraph after the first (up
#   to 。！？； or ：, leading connectives in H7_CONNECTIVES and "，" removed) has
#   >= H7_ECHO_MIN counted characters and is contained in, or has a
#   difflib ratio >= H7_ECHO_RATIO with, a sentence (split on 。！？；：) or a
#   clause (split on ，、) of an earlier paragraph.  Reported only when at least
#   H7_ECHO_GROUP later openings echo the same earlier paragraph (a preview that
#   copies several openings); one entry per pair, the best match; a pair already
#   reported by trigger A is not repeated.
H7_MIN_RUN = 20       # trigger A: counted characters (CJK + digits)
H7_ECHO_MIN = 8       # trigger B: counted characters in the opening
H7_ECHO_RATIO = 0.75  # trigger B: difflib ratio, counted text
H7_ECHO_GROUP = 3     # trigger B: later openings echoing one earlier paragraph
H7_CTX = 30
H7_STRIP_RE = re.compile(r'\s+|\*\*|__|`')
H7_COUNT_RE = re.compile(r'[一-鿿0-9]')
H7_CONNECTIVES = ('更要紧的是', '而且', '所以', '但是', '可是', '既然', '那么', '同时', '其次', '此外',
                  '不过', '因此', '于是', '然而', '先看', '再看', '这个', '第一，', '第二，', '第三，')
H7_OPEN_END_RE = re.compile(r'[。！？；：!?;:]')
H7_SENT_RE = re.compile(r'[。！？；：!?;:]')
H7_CLAUSE_RE = re.compile(r'[，、,]')


def h7_counted(s):
    """-> (counted text, index of each counted character in s)"""
    pos = [i for i, ch in enumerate(s) if H7_COUNT_RE.match(ch)]
    return ''.join(s[i] for i in pos), pos


def h7_strip_lead(s):
    while True:
        t = s.lstrip('，,')
        for c in H7_CONNECTIVES:
            if t.startswith(c):
                t = t[len(c):]
                break
        t = t.lstrip('，,')
        if t == s:
            return s
        s = t


def h7_paragraphs(lines):
    """-> [(first line, last line, quote, text with spaces and markup removed)]"""
    paras, cur = [], None
    for L in lines:
        if L.kind == 'prose' and not H6_LIST_RE.match(L.content):
            t = H7_STRIP_RE.sub('', L.content)
            if cur is not None and cur[2] == L.quote:
                cur[1], cur[3] = L.no, cur[3] + t
                continue
            if cur is not None:
                paras.append(tuple(cur))
            cur = [L.no, L.no, L.quote, t]
            continue
        if cur is not None:
            paras.append(tuple(cur))
            cur = None
    if cur is not None:
        paras.append(tuple(cur))
    return paras


def h7_loc(P):
    return 'L%d' % P[0] + ('–L%d' % P[1] if P[1] != P[0] else '')


def h7_long_runs(paras):
    k, index, best = H7_MIN_RUN, {}, {}
    cnt = [h7_counted(p[3]) for p in paras]
    for pi, (s, _) in enumerate(cnt):
        for i in range(len(s) - k + 1):
            index.setdefault(s[i:i + k], []).append((pi, i))
    for occ in index.values():
        for x in range(len(occ)):
            p, i = occ[x]
            a = cnt[p][0]
            for y in range(x + 1, len(occ)):
                q, j = occ[y]
                if q == p:
                    continue
                b = cnt[q][0]
                if i and j and a[i - 1] == b[j - 1]:
                    continue  # not the start of the run; counted from its start
                n = k
                while i + n < len(a) and j + n < len(b) and a[i + n] == b[j + n]:
                    n += 1
                if (p, q) not in best or n > best[(p, q)][0]:
                    best[(p, q)] = (n, i)
    out = {}
    for (p, q), (n, i) in best.items():
        pos = cnt[p][1]
        out[(p, q)] = (n, paras[p][3][pos[i]:pos[i + n - 1] + 1])
    return out


def h7_echoes(paras):
    """-> {(earlier p, later q): (ratio, contained, opening, matched sentence or clause, its sentence)}"""
    units = []   # per paragraph: [(counted text, display sentence)]
    for P in paras:
        u = []
        for sent in H7_SENT_RE.split(P[3]):
            if not sent:
                continue
            c = h7_counted(h7_strip_lead(sent))[0]
            if c:
                u.append((c, sent, sent))
            parts = H7_CLAUSE_RE.split(sent)
            if len(parts) > 1:
                for cl in parts:
                    c = h7_counted(h7_strip_lead(cl))[0]
                    if c:
                        u.append((c, cl, sent))
        units.append(u)
    out = {}
    for q in range(1, len(paras)):
        first = H7_OPEN_END_RE.split(paras[q][3], 1)[0]
        opening = h7_strip_lead(first)
        o = h7_counted(opening)[0]
        if len(o) < H7_ECHO_MIN:
            continue
        for p in range(q):
            best = None
            for c, unit, sent in units[p]:
                contained = o in c
                r = difflib.SequenceMatcher(None, o, c, autojunk=False).ratio()
                if not (contained or r >= H7_ECHO_RATIO):
                    continue
                if best is None or (contained, r) > (best[1], best[0]):
                    best = (round(r, 2), contained, opening, unit, sent)
            if best:
                out[(p, q)] = best
    return out


def check_h7(lines):
    paras = h7_paragraphs(lines)
    runs = h7_long_runs(paras)
    echoes = h7_echoes(paras)
    group = {}
    for (p, q) in echoes:
        group.setdefault(p, set()).add(q)
    out = []
    for (p, q), (n, run) in runs.items():
        A, B = paras[p], paras[q]
        h = {'code': 'H7', 'trigger': 'A', 'line': A[0], 'quote': A[2] or B[2], 'pair_line': B[0],
             'pair_end_line': B[1], 'length': n, 'overlap': run,
             'desc': '与 %s 逐字重合 %d 字（只计汉字和数字）：再提要多带一层，不照抄（规则 C07、C23；'
                     '预告与段首重复见 C04、C20）' % (h7_loc(B), n),
             'text': run[:H7_CTX] + ('…' if len(run) > H7_CTX else '')}
        if A[1] != A[0]:
            h['end_line'] = A[1]
        out.append(h)
    for (p, q), (r, contained, opening, unit, sent) in echoes.items():
        if (p, q) in runs or len(group[p]) < H7_ECHO_GROUP:
            continue
        A, B = paras[p], paras[q]
        h = {'code': 'H7', 'trigger': 'B', 'line': A[0], 'quote': A[2] or B[2], 'pair_line': B[0],
             'pair_end_line': B[1], 'ratio': r, 'contained': contained, 'opening': opening,
             'matched': unit, 'matched_sentence': sent, 'echo_count': len(group[p]),
             'desc': '被 %s 段首复述（%s，相似度 %.2f；本段共被 %d 个后文段首复述）：本段“%s”｜段首“%s”。'
                     '预告只给结论和步骤关系，不照抄段首（规则 C04、C20、C23）'
                     % (h7_loc(B), '包含' if contained else '近似', r, len(group[p]),
                        snippet(unit, H7_CTX), snippet(opening, H7_CTX)),
             'text': snippet(opening, H7_CTX)}
        if A[1] != A[0]:
            h['end_line'] = A[1]
        out.append(h)
    out.sort(key=lambda h: (h['line'], h['pair_line'], h['trigger']))
    return out


# ---------------------------------------------------------------------------
# Report-only metrics (per paragraph = per non-blank prose line)
# ---------------------------------------------------------------------------
SENT_SPLIT_RE = re.compile(r'[。！？!?]+[”’」』"]*')
BUSHI_RE = re.compile(r'不是[^。！？!?；;\n]{1,30}?而是')
DASH_RE = re.compile(r'[—―]{2,}')
CODA_RE = re.compile(
    r'^(?:而|所以|因此|所以说|可见)?[，,]?\s*(?:这就是|这才是|这正是|归根结底|归根到底|说到底)')
FILLERS = ['本质上', '值得注意的是', '不难发现', '换言之', '总而言之']
NORM_RE = re.compile(r'(?:^|[。！？!?；;：:])\s*[“"「]?\s*(?:以下适用于|不因(?!为)|仅凭)')
PAREN_RE = re.compile(r'（([^（）\n]{1,200})）')
CLAUSE_SPLIT_RE = re.compile(r'[，；：,;:]')
LEAD_STRIP = '“”"「」『』（）()《》 \t'


def sentences(text):
    return [s for s in SENT_SPLIT_RE.split(text) if zi(s) > 0]


DENSITY_HIT_KEYS = ('bushi', 'coda')  # rows whose hits are listed (v4.5; reporting only)
DENSITY_QUOTE_MAX = 40


def density_quote(s):
    s = s.strip()
    return s if len(s) <= DENSITY_QUOTE_MAX else s[:DENSITY_QUOTE_MAX - 1] + '…'


def para_hits(text):
    """Quotes of the hits counted by para_counts for the rows in DENSITY_HIT_KEYS."""
    h = {}
    h['bushi'] = [density_quote(text[m.start():m.end() + 6]) for m in BUSHI_RE.finditer(text)]
    ss = sentences(text)
    last = ss[-1].strip().lstrip(LEAD_STRIP) if ss else ''
    h['coda'] = [density_quote(last)] if (last and CODA_RE.match(last)) else []
    return h


def para_counts(text):
    c = {}
    c['bushi'] = len(BUSHI_RE.findall(text))
    c['dash'] = len(DASH_RE.findall(text))
    ss = sentences(text)
    last = ss[-1].strip().lstrip(LEAD_STRIP) if ss else ''
    c['coda'] = 1 if (last and CODA_RE.match(last)) else 0
    n, run = 0, 0
    for s in ss:
        if zi(s) < 15:
            run += 1
        else:
            n += 1 if run >= 3 else 0
            run = 0
    n += 1 if run >= 3 else 0
    c['short3'] = n
    c['filler'] = sum(text.count(w) for w in FILLERS)
    c['normative'] = len(NORM_RE.findall(text))
    c['women'] = text.count('我们')
    c['wo'] = len(re.findall(r'我(?!们)', text))
    c['paren'] = sum(1 for m in PAREN_RE.finditer(text) if 6 <= cjk(m.group(1)) <= 60)
    par = 0
    for s in ss:
        pref = {}
        for cl in CLAUSE_SPLIT_RE.split(s):
            cl = cl.strip(LEAD_STRIP)
            if len(cl) >= 3 and CJK_RE.match(cl[0]) and CJK_RE.match(cl[1]):
                pref[cl[:2]] = pref.get(cl[:2], 0) + 1
        if pref and max(pref.values()) >= 3:
            par += 1
    c['parallel3'] = par
    return c


# ---------------------------------------------------------------------------
# Hazard list (v4): cold-read candidates, report-only (FICCVoice.md §4.1).
# Never touches the exit code and never carries a "！".  Regex and character
# rules only (no segmenter on this machine): heuristic, biased towards missing.
# Scope = the metrics scope (prose lines before the first 附 heading, quote
# blocks included and marked); headings are checked only for 名字表禁用词.
# ---------------------------------------------------------------------------
HZ_CLAUSE_JSON_MIN = 4   # 分句过多: every sentence with >= 4 clauses goes into --json
HZ_CLAUSE_LIST_MIN = 6   # ... the text report and hazard_counts take >= 6 (no upper limit is a rule)
HAZARD_KINDS = ['承前省略', '句首代词', '分句过多', '的≥3', '无施事被动',
                '而则并且', '双重否定', '名词化', '名字表禁用词', '段首信噪比']
HAZARD_NOTES = {
    '承前省略': '承前省略，核上一句主语是否唯一',
    '句首代词': '句首裸代词，核它指哪一个；指得出名字就写名字',
    '分句过多': '一句分句很多，核能否拆句（不设上限；文本只列 ≥6 个分句的句子，≥4 的见 --json；列举句另计）',
    '的≥3': '同一分句三个及以上“的”，核定语是否超过两层',
    '无施事被动': '没写施事，核是谁这样认为',
    '而则并且': '分句起头的多义连接词，确认它标什么关系',
    '双重否定': '双重否定，核能否改成正说',
    '名词化': '名词化，核能否改回动词句',
    '名字表禁用词': '名字表“不许用”一栏的说法，改成正名',
    '段首信噪比': '导语、部分或小节开头段、多句段的首句堆了数字、括注、材料出处或路线图，核能否让判断先出、明细后移（--clarity）',
}
NOTE_KINDS = ['定义句', '括注过长过密']       # v4.10, --clarity only: the default report does not name them
HAZARD_NOTES['定义句'] = '单立一句下定义，核它能否改成紧贴那个词的短括注，或移到图表注'
HAZARD_NOTES['括注过长过密'] = '一处括注超过 30 个汉字，或一段有三处以上括注（短的来源、回指括注不计），核哪些该留正文、哪些该移到图表注或附录'
HAZARD_ENUM_KEY = '分句过多（列举句，未列）'
HAZARD_COND_MAX = 10  # conditional 名字表 hits listed in the text report
HAZARD_LIST_MAX = 40
HZ_SNIP = 60

HZ_TAG_RE = re.compile(r'\[src:[^\]\n]*\]|【S\d[^】\n]*】|〔S\d+〕', re.I)
HZ_FOOT_RE = re.compile(r'\[\^[^\]\n]*\]')
HZ_LINK_RE = re.compile(r'!?\[([^\]\n]*)\]\([^)\n]*\)')
HZ_BULLET_RE = re.compile(r'^(?:[-*+](?=\s)|[•·●▪◦‧∙]|\d{1,2}[.．、)）](?!\d)|[（(]\d{1,2}[）)])\s*')
HZ_HEAD_RE = re.compile(r'^\s{0,3}#{1,6}\s+')
HZ_LEAD = '“”"‘’「」『』（）()《》〈〉【】[] \t　'
HZ_SENT_END = '。！？'
HZ_SENT_TAIL = '”’」』'
HZ_CLAUSE = '，；：'

# Start-of-sentence / clause patterns are used as rx.match(t, pos, endpos):
# no '^' (it would only match at index 0).
# 1 承前省略: sentence opens (optionally after one connective) with a bare adverb.
HZ_CONN = '但是|但|所以|因此|因为|而且|不过|然而|于是|可是|只是|同时|结果'
HZ_ELL_RE = re.compile(r'(?:(?:%s)[，,]?\s*)?(甚至|反而|也|还|却|就|才|都|并|更|则)' % HZ_CONN)
HZ_ELL_SKIP_RE = re.compile(
    r'^(?:并不|并非|并没|并未|并且|也就是说|也就是|也许|更何况|还有|就这样'
    r'|更[^，。；：！？]{0,6}的是|就[^，。；：！？]{1,15}?(?:而言|来说|来看))')
# 2 句首代词: bare pronoun at a sentence / clause start followed directly by a predicate.
HZ_PRON_RE = re.compile(
    r'(?:(?:%s)[，,]?\s*)?(它们|前者|后者|两者|二者|三者|这|那|它|其|此)'
    r'(?=意味|说明|导致|反映|表明|解释|等于|相当|是|也|就|会|使|让|正|才|并|不|没|对|在|和|与|从|把|被|要|能|可|比|有|成|为)'
    % HZ_CONN)
HZ_META_RE = re.compile(
    r'(?:(?:%s)[，,]?\s*)?(这一点|这个问题|这个回答|这件事|这一判断|这个判断|这个说法)' % HZ_CONN)
# 3 分句过多: enumeration clauses (第一／第二／一是／二是／其一) are counted apart.
HZ_ENUM_RE = re.compile(
    r'^(?:第[一二三四五六七八九十]{1,2}(?=$|[、．.])|[一二三四五六七八九十]是'
    r'|其[一二三四五六七八九十](?=$|[、．.]))')
# 4 的≥3: lexical 的 that is not a modifier marker.
HZ_DE_LEX_RE = re.compile(r'的确|目的|的话')
# 5 无施事被动
HZ_PASSIVE_RE = re.compile(
    r'被(?:普遍|广泛|一般)?(?:认为|视为|视作|看作|看成|当作|当成|解读为|理解为|称为|称作|定义为|描述为|归为)'
    r'|被(?:普遍|广泛)'
    r'|(?:普遍|一般|通常|广泛)(?:认为|预期|相信|接受|理解)'
    r'|据信|据悉|据称|据说|据报道'
    r'|有人认为|有观点|有说法|市场认为|市场预期|业内认为|外界认为|人们认为')
HZ_PASSIVE_VERB_RE = re.compile(r'(?:认为|预期|相信|接受|理解)$')
HZ_ADVERB_RE = re.compile(r'普遍|广泛|一般|通常')
# 6 而则并且: one-character connectives that open a clause.
HZ_ER_PAIR_RE = re.compile(r'不在|不是|不只|不仅|不光|并非|非')  # 不在X而在Y: 而 is the second half
HZ_ERZE_RE = re.compile(r'(而(?!且|是|非|言|已|后|今|不是)|则|并(?!不|非|没|未|无|且)|且)')
# 7 双重否定 (不得不、不乏 are idioms and not listed; the second 不 of a lexical
# word such as 不同、不仅 does not negate).
HZ_DNEG_RE = re.compile(
    r'(?:并非没有|并非不|未必不|不可能不|不是没有|不是不|没有不|不能不|不会不|未尝不|不无|无不)'
    r'(?!同|仅|但|过|断|管|论|久|良)')
# 8 名词化
HZ_NOM_RE = re.compile(
    r'进行(?:了|一次|一番)?(?:分析|讨论|评估|考察|调整|观察|比较|研究|计算|处理|应对|定价|修正|核算|测算|判断)'
    r'|(?:加以|予以)(?:分析|讨论|评估|考察|调整|观察|比较|研究|计算|处理|应对|修正)'
    r'|(?:做出|作出)(?:判断|评估|调整|反应|解释|预测)'
    r'|(?:(?<![相绝针面反核比应敌配校查一成派作入不])对于?(?![冲比应手称照标立齐接话折决口错开半象])'
    r'|(?<![也成早造迁将])就(?![业是算像要会能可在已不没有此这那得很越更把被让使从用按以只连都也还]))'
    r'[^，。；：！？、“”（）()\n]{1,12}?的(?:考察|分析|讨论|研究|评估|观察|测算|判断)(?![师员者])')

NAMES_PAREN_RE = re.compile(r'[（(][^（）()]*[）)]')
NAMES_QUOTE_RE = re.compile(r'[“"]([^“”"]+)[”"]')
NAMES_DROP = ('除外', '照引', '写')


def hz_clean(s):
    """Prose as a reader sees it: internal tags, footnote marks, link targets,
    emphasis marks and a leading bullet removed."""
    s = HZ_TAG_RE.sub('', s)
    s = HZ_FOOT_RE.sub('', s)
    s = HZ_LINK_RE.sub(lambda m: m.group(1), s)
    s = EMPH_RE.sub('', s)
    return HZ_BULLET_RE.sub('', s.strip(), count=1).strip()


def hz_inside(t):
    """inside[i] is True for characters strictly inside a matched （）/() pair."""
    inside, stack = [False] * len(t), []
    for i, ch in enumerate(t):
        if ch in '（(':
            stack.append(i)
        elif ch in '）)' and stack:
            j = stack.pop()
            for k in range(j + 1, i):
                inside[k] = True
    return inside


def hz_sentences(t, inside):
    """Sentence spans: split after 。！？ outside brackets (closing quotes stay with the
    sentence), after a bracketed whole sentence such as （……。）, and after a quoted
    English sentence that closes the Chinese one (“… growing.”)."""
    spans, s, i, n = [], 0, 0, len(t)
    while i < n:
        if (t[i] in HZ_SENT_END and not inside[i]) or (
                t[i] in '）)' and not inside[i] and i > 0 and t[i - 1] in HZ_SENT_END) or (
                t[i] in '”’' and not inside[i] and i > 0 and t[i - 1] in '.!?'):
            j = i + 1
            while j < n and (t[j] in HZ_SENT_END or t[j] in HZ_SENT_TAIL):
                j += 1
            spans.append((s, j))
            s = i = j
            continue
        i += 1
    if s < n:
        spans.append((s, n))
    return [(a, b) for a, b in spans if zi(t[a:b]) > 0]


def hz_clauses(t, inside, a, b):
    """Clause spans inside one sentence: split at ，；： outside brackets, never between two digits."""
    out, s = [], a
    for i in range(a, b):
        if t[i] in HZ_CLAUSE and not inside[i]:
            if 0 < i < len(t) - 1 and t[i - 1].isdigit() and t[i + 1].isdigit():
                continue
            out.append((s, i))
            s = i + 1
    out.append((s, b))
    return out


def hz_lead(t, a, b):
    while a < b and t[a] in HZ_LEAD:
        a += 1
    return a


def hz_snip(t, a, b, hs=None, he=None):
    """The sentence t[a:b] cut to at most 60 characters around the hit; the hit wrapped in 〔〕."""
    while a < b and t[a].isspace():
        a += 1
    while b > a and t[b - 1].isspace():
        b -= 1
    if hs is None:
        seg = t[a:b]
        return seg if len(seg) <= HZ_SNIP else seg[:HZ_SNIP] + '…'
    hs, he = max(hs, a), min(max(he, hs), b)
    if b - a <= HZ_SNIP:
        ws, we = a, b
    else:
        ws = max(a, hs - 20)
        we = min(b, ws + HZ_SNIP)
        ws = max(a, we - HZ_SNIP)
        he = min(he, we)
    s = t[ws:hs] + '〔' + t[hs:he] + '〕' + t[he:we]
    return ('…' if ws > a else '') + s + ('…' if we < b else '')


def hz_item(L, kind, t, a, b, hs=None, he=None, hit=None, note=None):
    return {'line': L.no, 'kind': kind, 'text': hz_snip(t, a, b, hs, he),
            'hit': hit if hit is not None else t[hs:he],
            'note': note or HAZARD_NOTES[kind], 'quote': L.quote}


def hz_prose(L, t, out, skipped):
    inside = hz_inside(t)
    for a, b in hz_sentences(t, inside):
        # 1 承前省略
        s0 = hz_lead(t, a, b)
        m = HZ_ELL_RE.match(t, s0, b)
        if m and not HZ_ELL_SKIP_RE.match(t[m.start(1):b]):
            out.append(hz_item(L, '承前省略', t, a, b, m.start(1), m.end(1)))
        clauses = hz_clauses(t, inside, a, b)
        n_cl, enum = 0, False
        for k, (cs, ce) in enumerate(clauses):
            c0 = hz_lead(t, cs, ce)
            if zi(t[cs:ce]) >= 2:
                n_cl += 1
            if HZ_ENUM_RE.match(t[c0:ce].strip()):
                enum = True
            # 2 句首代词 (元话语主语 listed under the same kind)
            m = HZ_META_RE.match(t, c0, ce)
            if m:
                out.append(hz_item(L, '句首代词', t, a, b, m.start(1), m.end(1),
                                   note='元话语主语：指得出名字就写名字（FICCVoice V24）'))
            else:
                m = HZ_PRON_RE.match(t, c0, ce)
                if m:
                    out.append(hz_item(L, '句首代词', t, a, b, m.start(1), m.end(1)))
            # 4 的≥3: counted per 顿号 item (、 outside brackets); bracketed text and an
            # item-final 的 (是……的) not counted
            segs, gs = [], cs
            for j in range(cs, ce):
                if t[j] == '、' and not inside[j]:
                    segs.append((gs, j))
                    gs = j + 1
            segs.append((gs, ce))
            for gs, ge in segs:
                core = ''.join(ch for j, ch in enumerate(t[gs:ge], gs)
                               if not inside[j] and ch not in '（）()')
                core = core.rstrip(' \t\u3000。！？，；：、”’"」』…—')
                nde = core.count('的') - len(HZ_DE_LEX_RE.findall(core))
                if core.endswith('的') and not core.endswith('目的'):
                    nde -= 1
                if nde >= 3:
                    g0 = hz_lead(t, gs, ge)
                    out.append(hz_item(L, '的≥3', t, a, b, g0, ge, hit=t[g0:ge].strip(),
                                       note='%d 个“的”' % nde))
            # 6 而则并且
            m = HZ_ERZE_RE.match(t, c0, ce)
            # 而 not listed: second half of a pair (不在X，而在Y) or 而……也 later in the
            # same sentence (a parallel / repetition marker, FICCVoice V13)
            if m and not (m.group(1) == '则' and '与其' in t[a:c0]) and not (
                    m.group(1) == '而' and (HZ_ER_PAIR_RE.search(t[a:c0])
                                           or '也' in t[m.end(1):b])):
                out.append(hz_item(L, '而则并且', t, a, b, m.start(1), m.end(1)))
        # 3 分句过多 (no limit is a rule: >= 4 go to --json, >= 6 to the text report)
        if n_cl >= HZ_CLAUSE_JSON_MIN:
            if enum:
                skipped[HAZARD_ENUM_KEY] = skipped.get(HAZARD_ENUM_KEY, 0) + 1
            else:
                it = hz_item(L, '分句过多', t, a, b, hit=t[a:b].strip(), note='%d 个分句' % n_cl)
                it['clauses'] = n_cl
                out.append(it)
        # 5 无施事被动 ("被 + 施事 + 认为" is not agentless)
        for m in HZ_PASSIVE_RE.finditer(t, a, b):
            h = m.group(0)
            if not h.startswith('被') and HZ_PASSIVE_VERB_RE.search(h):
                pre = re.search(r'被([^，。；：！？\s]{0,8})$', t[a:m.start()])
                if pre:
                    between = pre.group(1) + h[:-2]
                    if 1 <= len(between) <= 8 and HZ_ADVERB_RE.sub('', between):
                        continue
            out.append(hz_item(L, '无施事被动', t, a, b, m.start(), m.end()))
        # 7 双重否定, 8 名词化
        for kind, rx in (('双重否定', HZ_DNEG_RE), ('名词化', HZ_NOM_RE)):
            for m in rx.finditer(t, a, b):
                out.append(hz_item(L, kind, t, a, b, m.start(), m.end()))


def hz_names(L, t, names, out):
    if not t:
        return
    allowed = [(m.start(), m.end()) for rx in names['allowed_rx'] for m in rx.finditer(t)]
    books = [(m.start(), m.end()) for m in re.finditer(r'《[^《》\n]*》', t)]
    hits = []
    for term, rx, advice, cond, own_rx in names['terms']:
        own = [(m.start(), m.end()) for orx in own_rx for m in orx.finditer(t)]
        for m in rx.finditer(t):
            s, e = m.start(), m.end()
            if e <= s or any(x <= s and e <= y for x, y in allowed) or any(
                    s < y and x < e for x, y in books):
                continue
            # right next to its own row's name ("五家Hyperscalers", "Hyperscalers 五家"):
            # only whitespace in between counts as zero distance
            if any((x >= e and not t[e:x].strip()) or (y <= s and not t[y:s].strip())
                   for x, y in own):
                continue
            hits.append((s, -(e - s), e, term, advice, cond))
    if not hits:
        return
    hits.sort()
    sents = hz_sentences(t, hz_inside(t))
    taken = []
    for s, _, e, term, advice, cond in hits:
        if any(s < y and x < e for x, y in taken):
            continue
        taken.append((s, e))
        a, b = next(((x, y) for x, y in sents if x <= s < y), (0, len(t)))
        it = hz_item(L, '名字表禁用词', t, a, b, s, e,
                     note='不许用“%s”%s，应写成 %s'
                          % (term, '（表里限定：%s）' % cond if cond else '', advice))
        it['conditional'] = bool(cond)
        it['condition'] = cond
        out.append(it)


def find_hazards(lines, names=None, clarity=False, span=None):
    out, skipped = [], {HAZARD_ENUM_KEY: 0}
    use_names = bool(names and names.get('terms'))
    if clarity:
        out += snr_hazards(lines) + note_hazards(lines)
    for L in lines:
        if L.kind == 'prose':
            t = hz_clean(L.content)
            hz_prose(L, t, out, skipped)
            if use_names:
                hz_names(L, t, names, out)
        elif L.kind == 'heading' and use_names:
            hz_names(L, hz_clean(HZ_HEAD_RE.sub('', L.content)), names, out)
    # v4.9: 名字表禁用词 also reads table cells, appendix prose and appendix headings (span_lines)
    for L in (span or []) if use_names else []:
        if L.kind == 'table':
            t = hz_clean(' ｜ '.join(c for c in names_cells(L.content) if c))
        elif L.kind == 'prose':
            t = hz_clean(L.content)
        elif L.kind == 'heading':
            t = hz_clean(HZ_HEAD_RE.sub('', L.content))
        else:
            continue
        n0 = len(out)
        hz_names(L, t, names, out)
        for h in out[n0:]:
            h['span'] = span_of(L)
    kinds = HAZARD_KINDS + (NOTE_KINDS if clarity else [])
    order = dict((k, i) for i, k in enumerate(kinds))
    out.sort(key=lambda h: (h['line'], order[h['kind']]))
    counts = dict((k, 0) for k in kinds)
    hist, ncond = {}, 0
    for h in out:
        if h['kind'] == '分句过多':
            hist[h['clauses']] = hist.get(h['clauses'], 0) + 1
            if h['clauses'] < HZ_CLAUSE_LIST_MIN:
                continue
        if h.get('conditional'):
            ncond += 1
            continue
        counts[h['kind']] += 1
    if not use_names:
        counts['名字表禁用词'] = None
    if not clarity:
        counts['段首信噪比'] = None
    extra = {'clause_histogram': dict((str(k), hist[k]) for k in sorted(hist)),
             'names_conditional_count': ncond if use_names else None}
    return out, counts, skipped, extra


# --names: the name table of an outline (FICCOutline.md 4.2)
def names_strip_parens(s):
    prev = None
    while prev != s:
        prev, s = s, NAMES_PAREN_RE.sub('', s)
    return s


def names_cells(row):
    row = row.strip()
    if row.startswith('|'):
        row = row[1:]
    if row.endswith('|'):
        row = row[:-1]
    return [c.strip() for c in row.split('|')]


def names_split(cell):
    """Split a 不许用 cell at ，、； that sit outside brackets (bracket content can hold them)."""
    out, depth, cur = [], 0, ''
    for ch in cell:
        if ch in '（(':
            depth += 1
        elif ch in '）)':
            depth = max(0, depth - 1)
        if ch in '，、；' and depth == 0:
            out.append(cur)
            cur = ''
        else:
            cur += ch
    out.append(cur)
    return out


def names_rx(term):
    core = re.sub(r'\s+', '', term)
    body = r'\s*'.join(re.escape(c) for c in core)
    pre = r'(?<![A-Za-z])' if re.match(r'[A-Za-z]', core) else ''
    post = r'(?![A-Za-z])' if re.search(r'[A-Za-z]$', core) else ''
    return re.compile(pre + body + post)


def names_unquote(s):
    return re.sub(r'[“”"‘’]', '', s).strip()


def parse_names(text, path=''):
    """First markdown table whose header has a 名字 column and a 不许用 column.
    不许用: brackets and their content removed, split at ，、；, items holding 除外／照引／写
    dropped; an item made of two or more quoted words gives those words; items of one
    zi or less dropped.  名字: brackets removed, split at ；／ (a quoted word in an item
    is the name); quoted short forms inside brackets count as allowed names too."""
    rows = text.replace('\r\n', '\n').split('\n')
    res = {'file': path, 'rows': 0, 'terms': [], 'allowed_rx': [], 'term_list': [],
           'conditional_terms': [],
           'status': '提纲里没找到名字表（表头要有“名字”和“不许用”两栏），未查'}
    for i, ln in enumerate(rows):
        if not ln.strip().startswith('|'):
            continue
        head = names_cells(ln)
        ni = next((k for k, c in enumerate(head) if '名字' in c), None)
        fi = next((k for k, c in enumerate(head) if '不许用' in c), None)
        if ni is None or fi is None or i + 1 >= len(rows):
            continue
        if not re.match(r'^\s*\|?\s*:?-{2,}', rows[i + 1]):
            continue
        terms, allowed, nrow = {}, [], 0
        for j in range(i + 2, len(rows)):
            if not rows[j].strip().startswith('|'):
                break
            cells = names_cells(rows[j])
            if len(cells) <= max(ni, fi):
                continue
            nrow += 1
            label = cells[0] if head[0] in ('#', '＃', '序号') else str(nrow)
            ncell, fcell = cells[ni], cells[fi]
            for inner in re.findall(r'[（(]([^（）()]*)[）)]', ncell):
                allowed += [names_unquote(q) for q in NAMES_QUOTE_RE.findall(inner)]
            shown = []
            for it in re.split(r'[；;／]', names_strip_parens(ncell)):
                qs = NAMES_QUOTE_RE.findall(it)
                for nm in ([names_unquote(q) for q in qs] if qs else [names_unquote(it)]):
                    if nm:
                        shown.append(nm)
            allowed += shown
            advice = '／'.join(shown) if shown else '名字表 #%s 的写法（不起名）' % label
            for raw in names_split(fcell):
                it = names_strip_parens(raw).strip()
                if not it or any(w in it for w in NAMES_DROP):
                    continue
                qual = '；'.join(q.strip() for q in re.findall(r'[（(]([^（）()]*)[）)]', raw) if q.strip())
                qs = NAMES_QUOTE_RE.findall(it)
                for term in ([names_unquote(q) for q in qs] if len(qs) >= 2 else [names_unquote(it)]):
                    if zi(term) <= 1:
                        continue
                    terms.setdefault(term, [])
                    if (advice, qual, tuple(shown)) not in terms[term]:
                        terms[term].append((advice, qual, tuple(shown)))
        res['rows'] = nrow
        res['term_list'] = list(terms)
        res['terms'] = []
        for t, ent in terms.items():
            # conditional = every row that lists the term puts a bracketed qualifier on it
            cond = '' if any(not q for _, q, _ in ent) else '；'.join(q for _, q, _ in ent)
            adv, own = [], []
            for a, _, sh in ent:
                if a not in adv:
                    adv.append(a)
                own += [x for x in sh if x not in own]
            res['terms'].append((t, names_rx(t), ' 或 '.join(adv), cond, [names_rx(x) for x in own]))
        res['conditional_terms'] = [x[0] for x in res['terms'] if x[3]]
        res['allowed_rx'] = [names_rx(a) for a in sorted(set(x for x in allowed if x))]
        res['status'] = '' if terms else '名字表“不许用”一栏是空的，未查'
        return res
    return res


def names_public(names):
    if names is None:
        return None
    return {'file': names['file'], 'rows': names['rows'], 'terms': names['term_list'],
            'conditional_terms': names['conditional_terms'], 'status': names['status'] or '已查'}


# H9: nominalized views (FICCVoice V57; report-only review candidate, --clarity
# only).  A view, reading or inference written as an object that moves or is
# counted.  Prose lines (list rows included), inline code masked as in H5.  One
# entry per hit: line number and the matched word.  Never a hard fault, never
# the exit code.  v4.5 (2026-10-24, user approval “都同意，升级吧”): 框架, 让步
# and 的分量 removed -- 0 true hits among the 10 this check gave on the 1009,
# 1012 and 1018 finals and the 3 on the 1009 pre-clean draft (框架 of a deal,
# 条款上让步, Oracle的分量 as index weight; FICCVoice-provenance.md 33);
# 占上风 and 站在…一边 kept (no observations either way).  FICCVoice V57's
# Check regex is this one.
H9_RE = re.compile(r'读法|解读|视角|判别读数|推断加强|判断.{0,4}加强|占上风|站在.{1,8}一边')
H9_CTX = 12


def check_h9(lines):
    out = []
    for L in lines:
        if L.kind != 'prose':
            continue
        masked = H5_CODE_RE.sub(lambda m: ' ' * len(m.group(0)), L.content)
        for m in H9_RE.finditer(masked):
            i = m.start()
            out.append({'code': 'H9', 'line': L.no, 'quote': L.quote, 'hit': m.group(0),
                        'desc': '名词化的看法“%s”：写谁怎么看、我们认为什么（FICCVoice V57；只报不拦）'
                                % m.group(0),
                        'text': L.content[max(0, i - H9_CTX):m.end() + H9_CTX].strip()})
    return out


# ---------------------------------------------------------------------------
# H10 and paragraph statistics (v4.6, rule C08: no more than ten sentences per paragraph; v4.7: H10 is a review
# hint in both modes and a paragraph with >= PARA_NUM_HEAVY number strings is the review entry 重段待处置)
# A paragraph is a run of consecutive prose lines outside list rows (H6_LIST_RE) and quote blocks; a blank line,
# a heading, a table row, an image, a code fence or a list row ends it.  Sentences end at 。！？!? (closing quotes
# kept with them); a tail without an end mark is a sentence when it holds a CJK character or a digit.  W4b: the end
# marks inside a direct quote “…” before its last one are masked, so a quoted passage counts as one sentence (a
# verbatim official quote cannot be split, rule C08 and references/clarity-acceptance.md).
# ---------------------------------------------------------------------------
H10_MAX = 10
PARA_NUM_RE = re.compile(r'\d+(?:[.,]\d+)*')
PARA_NUM_HEAVY = 30
PARA_SENT_RE = re.compile(r'[^。！？!?]*[。！？!?]+[”’」』"）)]*')
QUOTE_SPAN_RE = re.compile(r'“[^“”\n]*”')
QUOTE_END_MASK = '\ue001'


def mask_quote_ends(t):
    """T with the sentence-end marks inside each “…” span masked, except a run that stands right before the closing
    quote (same length, so positions hold)."""
    def one(m):
        q = m.group(0)
        inner = q[1:-1]
        k = len(inner.rstrip('。！？!?'))
        return '“' + re.sub(r'[。！？!?]', QUOTE_END_MASK, inner[:k]) + inner[k:] + '”'
    return QUOTE_SPAN_RE.sub(one, t)


def para_sentence_list(text):
    t = H5_CODE_RE.sub(lambda m: ' ' * len(m.group(0)), text)
    mt = mask_quote_ends(t)
    out, pos = [], 0
    for m in PARA_SENT_RE.finditer(mt):
        if m.group(0).strip():
            out.append(t[m.start():m.end()].strip())
        pos = m.end()
    tail = t[pos:].strip()
    if tail and re.search(r'[一-鿿0-9]', tail):
        out.append(tail)
    return out


def body_paragraphs(lines):
    """-> [dict(line, end_line, text, opens)] of body prose paragraphs; opens is 'lead' (before the first heading),
    'section' (the first paragraph after a heading) or '' (any later paragraph)."""
    paras, cur, seen_head, after_head = [], None, False, True
    title = next((L for L in lines if L.kind in ('heading', 'prose', 'cand')), None)   # v4.8: a title H1 opens no section
    title = title if title is not None and title.kind == 'heading' and title.level == 1 else None
    for L in lines:
        if L is title:
            continue
        if L.kind == 'prose' and not L.quote and not H6_LIST_RE.match(L.content):
            if cur is not None:
                cur['end_line'], cur['text'] = L.no, cur['text'] + L.content.strip()
                continue
            cur = {'line': L.no, 'end_line': L.no, 'text': L.content.strip(),
                   'opens': ('section' if seen_head else 'lead') if after_head else ''}
            after_head = False
            continue
        if cur is not None:
            paras.append(cur)
            cur = None
        if L.kind == 'heading':
            seen_head, after_head = True, True
        elif L.kind == 'prose':        # a list row or a quote line: the next paragraph opens nothing
            after_head = False
    if cur is not None:
        paras.append(cur)
    return paras


def paragraph_stats(lines, max_cjk=None):
    out = []
    for P in body_paragraphs(lines):
        ss = para_sentence_list(P['text'])
        n_num = len(PARA_NUM_RE.findall(H5_CODE_RE.sub(' ', P['text'])))
        c = cjk(P['text'])
        out.append({'line': P['line'], 'end_line': P['end_line'], 'opens': P['opens'], 'sentences': len(ss),
                    'cjk': c, 'number_strings': n_num, 'over_10_sentences': len(ss) > H10_MAX,
                    'over_30_numbers': n_num >= PARA_NUM_HEAVY,
                    'over_cjk_cap': bool(max_cjk) and c > max_cjk, 'first_sentence': ss[0] if ss else ''})
    return out


def check_h10(stats):
    """H10 review hints (v4.7: never hard): paragraphs over H10_MAX sentences."""
    return [{'code': 'H10', 'line': p['line'], 'end_line': p['end_line'] if p['end_line'] != p['line'] else None,
             'quote': False, 'sentences': p['sentences'],
             'desc': '段落 %d 句，超过十句（C08 复核提示，不是硬伤）：看能否在论证单元的边界另起段' % p['sentences'],
             'text': snippet(p['first_sentence'], 40)} for p in stats if p['over_10_sentences']]


def check_heavy_para(stats):
    """重段待处置 (v4.7): paragraphs with >= PARA_NUM_HEAVY number strings.  Never hard; the apply or acceptance
    seat must dispose of each one (table / split re-carrying subject, period, basis and qualifiers / signed proof)."""
    return [{'code': HEAVY_PARA_CODE, 'line': p['line'],
             'end_line': p['end_line'] if p['end_line'] != p['line'] else None,
             'quote': False, 'number_strings': p['number_strings'],
             'desc': '段落 %d 个数字串（≥%d），必须处置：改表格，或拆段并在每段重带主语、时期、口径与限定语，'
                     '或附核验员签字的不可拆证明' % (p['number_strings'], PARA_NUM_HEAVY),
             'text': snippet(p['first_sentence'], 40)} for p in stats if p['over_30_numbers']]


def check_para_cjk(stats, max_cjk):
    return [{'code': 'C08-cjk', 'line': p['line'], 'end_line': p['end_line'] if p['end_line'] != p['line'] else None,
             'quote': False, 'desc': '段落 %d 汉字，超过 --max-para-cjk %d（探索格，只报不拦）' % (p['cjk'], max_cjk),
             'text': snippet(p['first_sentence'], 40)} for p in stats if max_cjk and p['cjk'] > max_cjk]


# 段首信噪比 (--clarity hazard): the opening sentence of the lead, of a section opening or of a multi-sentence paragraph
SNR_NUM_MAX = 4          # number strings in the opening sentence
SNR_PAREN_MAX = 2        # parenthetical asides in the opening sentence
SNR_PAREN_RE = re.compile(r'（[^（）\n]{1,120}）|\([^()\n]{1,120}\)')
SNR_SOURCE_RE = re.compile(r'^[“"]?(?:据|根据)[^，。；！？]{0,48}?(?:披露|统计|季报|年报|报告|公告|申报|10-Q|10-K|8-K|S-1)')
SNR_ROADMAP_RE = re.compile(r'^[“"]?(?:本节|本部分|本章|本文|下文|以下|下面|接下来|这一节|这一部分|我们先|先看|首先[，,]?我们)'
                            r'[^。！？]{0,12}?(?:将|要|会|先|讨论|分析|介绍|拆解|梳理|说明|看|回顾|展开|从)')


def snr_hazards(lines):
    out = []
    for p in paragraph_stats(lines):
        if not (p['opens'] or p['sentences'] >= 2):
            continue
        s = p['first_sentence']
        hits = []
        n = len(PARA_NUM_RE.findall(s))
        if n >= SNR_NUM_MAX:
            hits.append('%d 个数字串' % n)
        k = len(parenthetical_spans(s))
        if k >= SNR_PAREN_MAX:
            hits.append('%d 处括注' % k)
        if SNR_SOURCE_RE.match(s):
            hits.append('以材料出处起句')
        if SNR_ROADMAP_RE.match(s):
            hits.append('以路线图起句')
        if hits:
            scope = {'lead': '导语', 'section': '开头段'}.get(p['opens'], '段首句')
            out.append({'kind': '段首信噪比', 'line': p['line'], 'scope': p['opens'] or 'paragraph',
                        'text': snippet(s, HZ_SNIP), 'hit': '、'.join(hits),
                        'note': '%s：%s' % (scope, '、'.join(hits)), 'quote': False})
    return out


# v4.10 (2026-12-03): the skeleton and the note clues, --clarity only, report only
NOTE_PAREN_CJK = 30      # one （…） with more Chinese characters than this
NOTE_PAREN_MAX = 3       # this many （…） in one paragraph, short sources and pointers aside
# v4.10.1: a source closing its sentence (V27: 据HSBC，11月23日) or a pointer (见1.1) is no note.  v4.10.2: the whole bracket
# must be one: a condition that holds a date (仅含11月23日之后到期债券, 截至9月30日) is a note
NOTE_SRC_CJK = 20
NOTE_DAY = r'(?:(?:\d{4}\s*年\s*)?\d{1,2}\s*月\s*\d{1,2}\s*日|\d{4}[-/.]\d{1,2}[-/.]\d{1,2})'
NOTE_DATE = r'(?:%s|\d{4}\s*年\s*\d{1,2}\s*月)' % NOTE_DAY
NOTE_COND = r'(?!.*(?:仅|只[含计算限]|不[含计]|截[至止]|之[前后]|以[前后内])|[含除限若])'
NOTE_NUM = r'[\d一二三四五六七八九十]+(?:[.\-–]\d+)*'
NOTE_REF = (r'(?:[上下前后][文节章图表]|本[章节]|附录\s*(?:[A-Za-z]|%s)?|附?[图表]\s*%s|第?\s*%s\s*(?:章|节|部分|页)?)'
            % ((NOTE_NUM,) * 3))
NOTE_SRC_RE = re.compile(
    r'^(?:据(?!此).+|(?:参|详|另|推算|金额)?见\s*{ref}(?:\s*[、，,和与及至]\s*{ref})*'
    r'|{cond}(?:.*(?<![未已须需])申报|.*原文(?:\s*第?\s*{num}\s*[页段章节条])?'
    r'|(?:[^%％$＄]+?(?:[，,]\s*|(?<=[A-Za-z])\s+)(?:[期季年]末\s*)?{date}|{day})\s*(?:收录|报告|发布)?))$'
    .replace('{ref}', NOTE_REF).replace('{cond}', NOTE_COND).replace('{num}', NOTE_NUM).replace('{date}', NOTE_DATE)
    .replace('{day}', NOTE_DAY))
DEF_RE = re.compile(r'(?:这里|文中|本文|下文|本节)(?:所说|所谓|说)?的?“[^”\n]{1,40}”[，,]?(?:是|只|专|就)?指'
                    r'|把[^。！？\n]{1,60}?减去[^。！？\n]{1,60}?就是')
CAPTION_RE = re.compile(r'^[图表]\s*\d+(?:[-.–]\d+)*(?:[\s：:.、]|$)')
NOTE_LINE_RE = re.compile(r'^(?:口径|来源|资料来源|数据来源|注|补充)\s*\d*\s*[：:]|^【[^】]*】$')


def argument_lines(lines):
    """LINES with captions, 口径/来源/注/补充 lines and picture placeholders turned into breaks, so that what is left as
    prose is the argument.  A caption carries no sentence end; 图9显示……。 is body text."""
    out = []
    for L in lines:
        s = EMPH_RE.sub('', L.content).strip() if L.kind == 'prose' else ''
        if s and (NOTE_LINE_RE.match(s) or (CAPTION_RE.match(s) and not re.search(r'[。！？]$', s))):
            L = Line(L.no, L.raw, 'blank')
        out.append(L)
    return out


def body_skeleton(lines):
    """[dict(line, depth, title, paragraphs [{line, first}])]: every section (导语 for the text before the first
    heading) with the first sentence of each of its own body paragraphs, in order."""
    lines = argument_lines(lines)
    out, atx = [dict(line=None, depth=0, title='导语', paragraphs=[])], -1
    heads = []
    for L in lines:
        if L.kind == 'heading' and L.level != 1:
            atx = L.level - 2 if L.level <= 6 else atx
            heads.append((L.no, atx if L.level <= 6 else atx + 1 + L.level - 11, L.title))
    for no, d, title in heads:
        out.append(dict(line=no, depth=d, title=title, paragraphs=[]))
    for p in body_paragraphs(lines):
        ss = para_sentence_list(p['text'])
        sec = [s for s in out if s['line'] is None or s['line'] < p['line']][-1]
        sec['paragraphs'].append({'line': p['line'], 'first': ss[0] if ss else p['text']})
    return out if out[0]['paragraphs'] else out[1:]


def render_skeleton(r):
    out = ['骨架（只报；冷读之后再看，对照你自己从正文重建的各层首句；不含图表题、口径、来源、注、补充、表格、清单与附录）']
    for s in r['skeleton']:
        pad_ = '  ' * (s['depth'] + 1)
        out.append('%s%s（%d 段）' % (pad_, s['title'], len(s['paragraphs'])))
        out += ['%s  · L%d %s' % (pad_, p['line'], p['first']) for p in s['paragraphs']]
    return '\n'.join(out)


def parenthetical_spans(text):
    """Outermost balanced ASCII/full-width pairs; offsets include delimiters, lengths do not.

    No length ceiling. Mismatched closing delimiters invalidate the open pair.
    """
    spans, stack = [], []
    pairs = {')': '(', '）': '（'}
    for i, ch in enumerate(text):
        if ch in '(（':
            stack.append((ch, i))
        elif ch in pairs and stack:
            if stack[-1][0] != pairs[ch]:
                stack = []
                continue
            _, start = stack.pop()
            if not stack:
                value = text[start + 1:i]
                spans.append(dict(start=start, end=i + 1, text=value, raw_length=len(value),
                                  non_ws_length=len(re.sub(r'\s', '', value)), cjk_length=cjk(value)))
    return spans


def citation_parenthetical(value):
    """Whole-bracket citations/pointers only; a source/date cannot hide a substantive caveat."""
    value = value.strip()
    if cjk(value) > NOTE_SRC_CJK:
        return False
    if re.search(r'假设|假定|推算|估算|自算|口径|分母|分子|可比|比例|不(?:是|可|能|含|计)|未(?:给|含)|'
                 r'仅|只[含计限]|截至|截止|之前|之后|以前|以后|若|如果|条件|除外|意味着|'
                 r'\b(?:assum\w*|if|unless|only|excluding|comparab\w*|denominator|not|estimate\w*)\b',
                 value, re.I):
        return False
    if re.fullmatch(r'(?:(?:参|详|另)?见\s*)' + NOTE_REF
                    + r'|(?:附?[图表]\s*' + NOTE_NUM + r')|原文(?:第?\s*' + NOTE_NUM
                    + r'\s*[页段章节条])?|同上|下同', value):
        return True
    if re.fullmatch(NOTE_DAY, value):
        return True
    date = r'(?:' + NOTE_DATE + r'|\d{4}[-/.]\d{1,2}|\d{4}(?:年|\s*Q[1-4]))'
    match = re.fullmatch(r'(?:据|(?:资料|数据)?来源[：:]\s*)?(.+?)[，,\s]+(' + date + r')', value)
    label = match.group(1).strip() if match else None
    if label is None:
        # Undated source pointers still require a compact source/document label.
        match = re.fullmatch(r'据(.+)|(.+?(?:申报|原文))(?:\s*第?\s*' + NOTE_NUM + r'\s*[页段章节条])?', value)
        label = next((x for x in match.groups() if x), '') if match else ''
    if not label or len(label) > 80 or not re.fullmatch(r'[\w\s.&’\x27/\-]+', label):
        return False
    if re.match(r'[含除限]', label) or re.search(
            r'排除|遗漏|剔除|包含|样本|这组|本组|该组|数据|的|了|被|把|将|没有|'
            r'合并年报|存量债券|境外子公司|联营企业|新发行人|财务恶化|小公司', label):
        return False
    if re.search(r'存在|差异|覆盖|预测|继续|下降|上升|显示|表明|认为|表示|导致|增长|保持|需要|必须|'
                 r'\b(?:cover\w*|differ\w*|populations?|series|predict\w*|forecast\w*|because|although|'
                 r'show\w*|indicat\w*|remain\w*|increase\w*|decline\w*|is|are|was|were|will|has|have|does|do|can|may)\b', label, re.I):
        return False
    words = re.findall(r'[A-Za-z]+', label)
    if any(w.islower() and w not in ('of', 'the', 'and', 'for') for w in words):
        return False
    if len(words) >= 4 and not re.search(r'\b(?:Bank|Fund|Institute|Institution|Organization|Organisation|'
                                        r'Commission|Bureau|Department|Ministry|University|Research|Securities|Ratings)\b', label):
        return False
    # Chinese names need a source/document suffix or an English brand; bare prose is not a label.
    return (not cjk(label) or bool(re.fullmatch(
        r'(?:.{1,18}(?:银行|基金|组织|公司|证券|委员会|统计局|管理局|小组|研究部|研究院|研究所|'
        r'交易所|财报|季报|年报|申报|原文|报告)|美联储|财政部)', label)))


def _readability_key(text):
    """Stable content for alignment; a new long aside must not erase its host anchor."""
    for span in reversed(parenthetical_spans(text)):
        text = text[:span['start']] + text[span['end']:]
    return re.sub(r'\s+', '', text)


def _readability_nodes(outline_text):
    if not outline_text:
        return {}
    import outline_slice
    result = {}
    for nid, f in outline_slice.fields_json(outline_text)['nodes'].items():
        for title in (f.get('title'), re.sub(r'^N\d+(?:\.\d+)*\s*', '', f.get('heading') or '')):
            if title:
                result.setdefault(head_core(title), []).append(nid)
    return result


def readability_profile(text, node=None, outline_text=None, nodemap=None, max_para_cjk=None):
    """Pure paragraph profile, retaining physical line ranges and heading/node anchors.

    nodemap is the assemble schema {nodes: {N0: [start, end], ...}} (or its nodes dict).
    Body exclusions follow argument_lines/classify, with auxiliary heading branches excluded.
    """
    lines = argument_lines(classify(text))
    titles = _readability_nodes(outline_text)
    if nodemap is not None and not isinstance(nodemap, dict):
        raise ValueError('nodemap must be an object with node line ranges')
    spans = nodemap.get('nodes', nodemap) if nodemap is not None else {}
    if not isinstance(spans, dict):
        raise ValueError('nodemap must be an object with node line ranges')
    for key, value in spans.items():
        if not (isinstance(value, (list, tuple)) and len(value) == 2
                and all(isinstance(x, int) and not isinstance(x, bool) and x > 0 for x in value) and value[0] <= value[1]):
            raise ValueError('invalid nodemap range for %s' % key)
    contexts, heads, aux_level = {}, [], None
    heading_counts = {}
    for line in lines:
        if line.kind == 'heading' and line.level != 1:
            while heads and heads[-1][0] >= line.level:
                heads.pop()
            heads.append((line.level, line.title))
            hkey = tuple(t for _, t in heads)
            heading_counts[hkey] = heading_counts.get(hkey, 0) + 1
            if aux_level is not None and line.level <= aux_level:
                aux_level = None
            if re.match(r'^(?:N\d+(?:\.\d+)*\s*)?(?:附录|出处|参考文献|参考资料|资料清单|口径与注解|注解)', line.title):
                aux_level = line.level
        title = heads[-1][1] if heads else ''
        explicit = re.match(r'^(N\d+(?:\.\d+)*)\b', title)
        inferred = titles.get(head_core(title), []) if title else []
        mapped = [k for k, (a, b) in spans.items() if a <= line.no <= b]
        nid = node or (mapped[0] if len(mapped) == 1 else None) or (explicit.group(1) if explicit else None)
        nid = nid or (inferred[0] if len(set(inferred)) == 1 else None) or ('N0' if not heads else None)
        anchor = ('node', nid) if nid else ('heading', tuple(t for _, t in heads))
        contexts[line.no] = (nid, anchor, aux_level is not None, len(mapped) > 1, tuple(t for _, t in heads))
    result = []
    for p in body_paragraphs(lines):
        nid, anchor, auxiliary, ambiguous, hkey = contexts[p['line']]
        ambiguous = ambiguous or heading_counts.get(hkey, 0) > 1
        if auxiliary:
            continue
        p = dict(p)
        t = H5_CODE_RE.sub(' ', p['text'])
        ss = para_sentence_list(t)
        first = ss[0] if ss else t
        ps = [s for s in parenthetical_spans(t) if not citation_parenthetical(s['text'])]
        p.update(node=nid, anchor=anchor, ambiguous=ambiguous, key=_readability_key(t),
                 parens=ps, first=first, metrics={
                     'P-PAREN-DENSITY': len(ps), 'P-OPEN-NUM': len(PARA_NUM_RE.findall(first)),
                     'P-OPEN-PAREN': len(parenthetical_spans(first)),
                     'P-OPEN-STYLE': int(bool(SNR_SOURCE_RE.match(first) or SNR_ROADMAP_RE.match(first)
                                              or LAYER_OPEN_RE.search(first))),
                     'P-H10': len(ss), 'P-HEAVY-NUM': len(PARA_NUM_RE.findall(t)), 'P-PARA-CAP': cjk(t)})
        result.append(p)
    return result


def _readability_ranges(paras):
    return [[p['line'], p['end_line']] for p in paras]


def _readability_similarity(a, b):
    a, b = _readability_key(a), _readability_key(b)
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a and b else 0.0


def _reversal_chapters(paras):
    """Count separately stated chapter-linked conditions, not chapter mentions in one condition."""
    chapters, conditions = set(), 0
    chapter = r'第\s*([一二三四五六七八九十百\d]+)\s*(?:章|节|部分)'
    pattern = re.compile(r'(?:第\s*[一二三四五六七八九十百\d]+\s*(?:章|节|部分)[^，,。；;]{0,20})?'
                         r'若(?:(?!若)[^。！？；;])*?(?:则|就|改判|推翻)')
    for p in paras:
        if p['node'] != 'N0':
            continue
        for match in pattern.finditer(p['text']):
            linked = re.findall(chapter, match.group(0))
            if linked:
                conditions += 1
                chapters.update(linked)
    return set(range(conditions if len(chapters) >= 2 else min(conditions, 1)))


def compare_readability(before, after, node=None, outline_text=None, nodemap=None, max_para_cjk=None):
    """Pure, report-only changed-region comparison. Uncertain alignments always require review.

    Unique unchanged paragraphs may move. Remaining runs align by heading/node, then paragraph and
    sentence content; splits/merges use their contributing paragraphs, never global warning counts.
    """
    import hashlib
    if nodemap is not None and not isinstance(nodemap, dict):
        raise ValueError('nodemap must be an object')
    maps = nodemap or {}
    for side in ('before', 'after'):
        if side in maps and not isinstance(maps[side], dict):
            raise ValueError('nodemap %s must be an object' % side)
    bp = readability_profile(before, node, outline_text, maps.get('before', maps) if 'after' not in maps else maps.get('before'), max_para_cjk)
    ap = readability_profile(after, node, outline_text, maps.get('after', maps) if 'before' not in maps else maps.get('after'), max_para_cjk)
    events, unmatched = [], []
    thresholds = {'P-PAREN-DENSITY': 3, 'P-OPEN-NUM': 4, 'P-OPEN-PAREN': 2, 'P-OPEN-STYLE': 1,
                  'P-H10': 11, 'P-HEAVY-NUM': 30}
    if max_para_cjk is not None:
        thresholds['P-PARA-CAP'] = max_para_cjk + 1

    def unknown(bs, aa, why):
        unmatched.append(dict(node=(aa or bs)[0]['node'], before_lines=_readability_ranges(bs),
                              after_lines=_readability_ranges(aa), reason=why))

    def emit(code, bval, aval, bs, aa, threshold, excerpt=None):
        events.append(dict(code=code, change='worsened' if bval >= threshold else 'introduced',
                           node=aa[0]['node'], before_lines=_readability_ranges(bs), after_lines=_readability_ranges(aa),
                           metric=dict(before=bval, after=aval, threshold=threshold),
                           excerpt=(excerpt or aa[0]['text'])[:240], route='host-or-note-review'))

    def compare(bs, a, carried_asides):
        for s in a['parens']:
            prev = carried_asides.get(id(s))
            if prev and prev['text'] == s['text']:
                continue
            bval, aval = (prev['non_ws_length'] if prev else 0), s['non_ws_length']
            if aval >= 20 and aval > bval:
                emit('P-PAREN-LENGTH', bval, aval, bs, [a], 20, s['text'])
        for code, threshold in thresholds.items():
            candidates = bs
            if code.startswith('P-OPEN-'):
                # A split's new paragraph opening is compared with the old sentence at that position.
                candidates = [p for p in bs if _readability_similarity(p['first'], a['first']) >= .5]
            bval = max((p['metrics'][code] for p in candidates), default=0)
            aval = a['metrics'][code]
            if aval >= threshold and aval > bval:
                emit(code, bval, aval, bs, [a], threshold)

    anchors = list(dict.fromkeys(p['anchor'] for p in bp + ap))
    for anchor in anchors:
        bs = [p for p in bp if p['anchor'] == anchor]
        aa = [p for p in ap if p['anchor'] == anchor]
        bt, at = [p['text'] for p in bs], [p['text'] for p in aa]
        if bt == at:
            continue
        duplicate = any(bt.count(t) > 1 or at.count(t) > 1 for t in set(bt + at))
        if duplicate or any(p['ambiguous'] for p in bs + aa):
            unknown(bs, aa, 'ambiguous duplicate paragraph or overlapping node ranges')
        # Match unique unchanged paragraphs, including physical line movement/reordering.
        carried = {t for t in bt if bt.count(t) == 1 and at.count(t) == 1}
        left = [p for p in bs if p['text'] not in carried]
        right = [p for p in aa if p['text'] not in carried]
        if not left and not right:
            continue
        # Equal skeletons identify a paragraph whose aside changed, even when the aside is >200 chars.
        pairs = []
        for a in right:
            ranked = sorted([(_readability_similarity(b['text'], a['text']), i) for i, b in enumerate(left)], reverse=True)
            related = [left[i] for score, i in ranked if score >= .3]
            if len(left) == 1 and related:
                pairs.append((related, a))
            elif len(right) == 1 and related:
                pairs.append((related, a))
            elif ranked and ranked[0][0] >= .3:
                contributors = [b for b in related if any(_readability_similarity(x, y) >= .75
                                for x in para_sentence_list(b['text']) for y in para_sentence_list(a['text']))]
                if len(ranked) > 1 and abs(ranked[0][0] - ranked[1][0]) < .08:
                    unknown(related, [a], 'ambiguous paragraph/sentence alignment')
                pairs.append((contributors or [left[ranked[0][1]]], a))
            else:
                unknown([], [a], 'unmatched added or rewritten paragraph')
                pairs.append(([], a))
        covered = {id(b) for group, _ in pairs for b in group}
        missing = [b for b in left if id(b) not in covered]
        if missing:
            unknown(missing, [], 'unmatched removed paragraph')
        # Allocate each old occurrence once over the whole split/merge group. Exact
        # content wins first; host-sentence affinity decides which duplicate carries it.
        def host(p, s):
            start = max([p['text'].rfind(c, 0, s['start']) for c in '。！？'] + [-1]) + 1
            ends = [p['text'].find(c, s['end']) for c in '。！？']
            end = min([e for e in ends if e >= 0] or [len(p['text'])])
            return p['text'][start:end]
        edges = []
        for group, a in pairs:
            for s in a['parens']:
                for b in group:
                    for old in b['parens']:
                        sim = difflib.SequenceMatcher(None, s['text'], old['text'], autojunk=False).ratio()
                        if sim >= .5:
                            edges.append((s['text'] == old['text'], _readability_similarity(host(a, s), host(b, old)),
                                          sim, s, old))
        carried_asides, consumed = {}, set()
        for _, _, _, s, old in sorted(edges, key=lambda e: e[:3], reverse=True):
            if id(s) not in carried_asides and id(old) not in consumed:
                carried_asides[id(s)] = old
                consumed.add(id(old))
        for group, a in pairs:
            compare(group, a, carried_asides)
    # The lead can span several paragraphs and can be an N0 file with no H2.
    bl, al = [p for p in bp if p['node'] == 'N0'], [p for p in ap if p['node'] == 'N0']
    bc, ac = len(_reversal_chapters(bl)), len(_reversal_chapters(al))
    if ac >= 2 and ac > bc:
        emit('P-LEAD-REVERSAL', bc, ac, bl, al, 2)
    return dict(schema='ficc.patch_readability.v1', before_sha256=hashlib.sha256(before.encode('utf-8')).hexdigest(),
                after_sha256=hashlib.sha256(after.encode('utf-8')).hexdigest(),
                status='review_required' if events or unmatched else 'clean', events=events,
                unmatched_regions=unmatched, exit_code=0)


def render_patch_check(result):
    out = ['patch readability: %s; %d event(s), %d unmatched region(s); report-only, exit 0' %
           (result['status'], len(result['events']), len(result['unmatched_regions']))]
    for e in result['events']:
        out.append('%s %s %s %s -> %s: %s; %s' % (e['code'], e['change'], e['node'] or '-',
                   e['before_lines'], e['after_lines'], e['metric'], e['route']))
    for u in result['unmatched_regions']:
        out.append('unmatched %s -> %s: %s' % (u['before_lines'], u['after_lines'], u['reason']))
    return '\n'.join(out)


def note_hazards(lines):
    out = []
    for p in body_paragraphs(argument_lines(lines)):
        t = hz_clean(p['text'])
        for m in DEF_RE.finditer(t):
            a = max([t.rfind(c, 0, m.start()) for c in '。！？'] + [-1]) + 1
            out.append({'line': p['line'], 'kind': '定义句', 'text': snippet(t[a:], HZ_SNIP), 'hit': m.group(0),
                        'note': HAZARD_NOTES['定义句'], 'quote': False})
        spans = [x['text'] for x in parenthetical_spans(t) if not citation_parenthetical(x['text'])]
        long_ = [x for x in spans if cjk(x) > NOTE_PAREN_CJK]
        why = ['%d 汉字的括注' % cjk(x) for x in long_] + (['一段 %d 处括注' % len(spans)]
                                                       if len(spans) >= NOTE_PAREN_MAX else [])
        if why:
            out.append({'line': p['line'], 'kind': '括注过长过密', 'text': snippet('（%s）' % (long_ or spans)[0], HZ_SNIP),
                        'hit': '、'.join(why), 'note': '、'.join(why), 'quote': False})
    return out


# 导语线索 (--clarity, v4.8 2026-11-26; FICCVoice.md C03, references/clarity-acceptance.md §3): report-only clues on
# the whole-piece lead, no threshold and no exit code.  Boundary: the paragraphs after the title line (a level-1
# heading before any prose) and before the first '## ' heading; no '## ' heading or no paragraph there reads
# 导语边界未核.  Clues: length against N0's 上限<N>字 (--names outline); with three or more parts, the parts the lead
# never points to (第k章, k节, k.k节, 第k部分); asides other than pointers (下称…, chapter, section, figure, table or
# appendix numbers) with their place and count per hundred CJK; sentences holding two or more non-date numbers; H7
# pairs of a lead paragraph and a part's first paragraph (H7_MIN_RUN run or H7_ECHO_RATIO sentence echo), and
# 逐部镜像候选 when three or more lead paragraphs each pair with a different part.
LEAD_SKIP_PART_RE = PART_SKIP_RE   # v4.8.1: outline_slice's test (附录/出处/参考文献/参考资料, after any numbering)
# v4.8.1: a number followed by a unit is an amount or a range, never a date (2000亿元, 10-20亿元, 2000.5亿元)
LEAD_UNIT_AFTER = r'(?!\s*(?:[万亿千百元人家只个笔手股份张倍吨桶条项次户多余]|美元|港元|欧元|日元|基点|bp|BP|%|％))'
LEAD_ASIDE_RE = re.compile(r'（([^（）\n]{1,200})）|\(([^()\n]{1,200})\)')
LEAD_REF_TOKEN_RE = re.compile(
    r'^(?:第?\s*[\d一二三四五六七八九十]+(?:\.\d+)*\s*(?:章|节|部分|部)(?:\s*第?\s*[\d一二三四五六七八九十]+\s*节)?'
    r'|\d+(?:\.\d+)+|[图表]\s*[\d一二三四五六七八九十]+(?:[.\-－]\d+)*|附录\s*[\dA-Z一二三四五六七八九十]*)$')
LEAD_DATE_RES = [re.compile(p) for p in (
    r'(?:19|20)\d{2}\s*[-/.]\s*\d{1,2}(?:\s*[-/.]\s*\d{1,2})?(?![\d.])' + LEAD_UNIT_AFTER,
    r'(?:19|20)\d{2}\s*年(?:\s*\d{1,2}\s*月(?:\s*\d{1,2}\s*[日号])?)?',
    r'\d{1,2}\s*月\s*\d{1,2}\s*[日号]', r'(?<![\d.])\d{1,2}\s*月(?!\s*\d)', r'(?<![\d.])\d{1,2}\s*[日号]',
    r'(?<![\d.])(?:19|20)\d{2}(?:\s*(?:Q[1-4]|H[12]|财年))?(?![\d.%])' + LEAD_UNIT_AFTER,
    r'(?<![\d.])\d{1,2}-\d{1,2}(?![\d.])' + LEAD_UNIT_AFTER, r'第?\s*\d+(?:\.\d+)*\s*(?:章|节|部分)', r'[图表]\s*\d+(?:[.\-－]\d+)*',
    r'(?<![A-Za-z])[QHW]\d{1,2}(?!\d)')]
LEAD_NUM_RE = re.compile(r'\d+(?:[.,]\d+)*')
CN_DIGITS = {'一': 1, '二': 2, '两': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}


def cn_int(s):
    """一..九十九 or digits -> int, else None."""
    s = (s or '').strip()
    if s.isdigit():
        return int(s)
    if not s or any(ch not in CN_DIGITS and ch != '十' for ch in s):
        return None
    if '十' in s:
        a, _, b = s.partition('十')
        return (CN_DIGITS.get(a, 1) if a else 1) * 10 + (CN_DIGITS.get(b, 0) if b else 0)
    return CN_DIGITS.get(s) if len(s) == 1 else None


def n0_cap(outline_text):
    """N0's 上限<N>字 from its 展开 line in the outline (FICCOutline template), or None."""
    if not outline_text:
        return None
    m = re.search(r'^#{2,6}\s*N0(?![\d.])[^\n]*\n(.*?)(?=^#{1,6}\s*N\d|\Z)', outline_text, re.M | re.S)
    for ln in (m.group(1).split('\n') if m else []):
        if '展开' in ln:
            c = re.search(r'上限\s*([0-9][0-9,，]*)\s*字', ln)
            if c:
                return int(re.sub(r'[,，]', '', c.group(1)))
    return None


def lead_aside_pointer(c):
    c = c.strip()
    if c.startswith('下称') or c.startswith('以下简称') or c.startswith('简称'):
        return True
    c = re.sub(r'^(?:见|详见|参见|参看|另见)\s*', '', c)
    toks = [t for t in re.split(r'\s*[、，,和与及；;]\s*|\s*[至–—~～]\s*', c) if t]
    return bool(toks) and all(LEAD_REF_TOKEN_RE.match(t) for t in toks)


def lead_numbers(s):
    t = LEAD_ASIDE_RE.sub(lambda m: m.group(0) if not lead_aside_pointer(m.group(1) or m.group(2)) else ' ', s)
    t = LEAD_PTR_RE.sub(' ', t)   # v4.8.1: 第1、2章 / 第1至3章 are pointers, not numbers
    for rx in LEAD_DATE_RES:
        t = rx.sub(' ', t)
    return LEAD_NUM_RE.findall(t)


def lead_parts(lines, after):
    """[(ordinal k, heading line, title)] of the level-2 headings after line AFTER (附录/出处/参考 parts aside); k from
    the title's 第k章 / k、 / k. numbering, else its position."""
    out = []
    for L in lines:
        if L.kind == 'heading' and L.level == 2 and L.no > after and not LEAD_SKIP_PART_RE.match(L.title):
            m = re.match(r'^(?:第\s*([\d一二三四五六七八九十]+)\s*[章部]|([\d一二三四五六七八九十]+)\s*[、.．\s])', L.title)
            k = cn_int((m.group(1) or m.group(2)) if m else '')
            out.append((k or len(out) + 1, L.no, L.title))
    return out


LEAD_PTR_NUM = r'[\d一二两三四五六七八九十]+'
LEAD_PTR_SEP = r'\s*(?:[、和与及]|至|到|[–—~～\-])\s*'
LEAD_PTR_RE = re.compile(r'第\s*(%s(?:%s第?\s*%s)*)\s*(?:章|部分|部)' % (LEAD_PTR_NUM, LEAD_PTR_SEP, LEAD_PTR_NUM))


def lead_pointer_set(text):
    """v4.8.1: the chapter numbers 第k章 / 第k部分 pointers cover, lists (第1、2章) and ranges (第1至3章) expanded."""
    ks = set()
    for m in LEAD_PTR_RE.finditer(text):
        toks = re.split(r'\s*([、和与及]|至|到|[–—~～\-])\s*', m.group(1))
        nums = [cn_int(x.lstrip('第').strip()) for x in toks[0::2]]
        for i, n in enumerate(nums):
            if n is None:
                continue
            if i and nums[i - 1] and toks[2 * i - 1] not in '、和与及' and nums[i - 1] <= n <= nums[i - 1] + 20:
                ks |= set(range(nums[i - 1], n + 1))
            ks.add(n)
    return ks


def lead_points_to(text, k):
    return k in lead_pointer_set(text) or bool(re.search(r'(?<![\d.])%d(?:\.\d+)?\s*节' % k, text))


def lead_echo(a, b):
    """H7 pairing of two paragraph texts: ('run', n) for a shared run >= H7_MIN_RUN counted characters, ('echo', r) for
    a sentence pair at ratio >= H7_ECHO_RATIO (or contained), else None."""
    ca, cb = h7_counted(H7_STRIP_RE.sub('', a))[0], h7_counted(H7_STRIP_RE.sub('', b))[0]
    if not ca or not cb:
        return None
    m = difflib.SequenceMatcher(None, ca, cb, autojunk=False).find_longest_match(0, len(ca), 0, len(cb))
    if m.size >= H7_MIN_RUN:
        return ('run', m.size)
    best = None
    for sa in H7_SENT_RE.split(a):
        xa = h7_counted(H7_STRIP_RE.sub('', sa))[0]
        if len(xa) < H7_ECHO_MIN:
            continue
        for sb in H7_SENT_RE.split(b):
            xb = h7_counted(H7_STRIP_RE.sub('', sb))[0]
            if len(xb) < H7_ECHO_MIN:
                continue
            r = 1.0 if (xa in xb or xb in xa) else difflib.SequenceMatcher(None, xa, xb, autojunk=False).ratio()
            if r >= H7_ECHO_RATIO and (best is None or r > best[1]):
                best = ('echo', round(r, 2))
    return best


def lead_clues(lines, outline_text=None):
    paras = body_paragraphs(lines)
    title = next((L.no for L in lines if L.kind == 'heading' and L.level == 1), 0)
    first_prose = next((L.no for L in lines if L.kind == 'prose'), None)
    if title and first_prose is not None and first_prose < title:
        title = 0
    h2 = next((L.no for L in lines if L.kind == 'heading' and L.level == 2 and L.no > title), None)
    cap = n0_cap(outline_text)
    out = {'status': 'unchecked', 'why': None, 'lines': None, 'paragraphs': 0, 'cjk': 0, 'cap': cap,
           'over_cap': None, 'parts': 0, 'parts_unpointed': [], 'asides': [], 'asides_per_100': None,
           'num_sentences': [], 'echo_pairs': [], 'mirror': False}
    if h2 is None:
        out['why'] = '全文没有 ## 标题'
        return out
    lead = [p for p in paras if title < p['line'] < h2]
    if not lead:
        out['why'] = '题目行与第一个 ## 标题之间没有正文段'
        return out
    text = ''.join(p['text'] for p in lead)
    c = cjk(text)
    out.update(status='checked', lines=[lead[0]['line'], lead[-1]['end_line']], paragraphs=len(lead), cjk=c,
               over_cap=(c - cap) if cap else None)
    parts = lead_parts(lines, h2 - 1)
    out['parts'] = len(parts)
    if len(parts) >= 3:
        out['parts_unpointed'] = [{'k': k, 'line': no, 'title': t} for k, no, t in parts if not lead_points_to(text, k)]
    for p in lead:
        for span in parenthetical_spans(p['text']):
            if not lead_aside_pointer(span['text']):
                out['asides'].append({'line': p['line'], 'text': snippet(p['text'][span['start']:span['end']], 40)})
        for i, s in enumerate(para_sentence_list(p['text']), 1):
            nums = lead_numbers(s)
            if len(nums) >= 2:
                out['num_sentences'].append({'line': p['line'], 'sentence': i, 'count': len(nums),
                                             'numbers': nums, 'text': snippet(s, 50)})
    out['asides_per_100'] = round(len(out['asides']) * 100.0 / c, 2) if c else None
    bounds = [no for _, no, _ in parts] + [10 ** 9]
    openings = []
    for j, (k, no, t) in enumerate(parts):
        first = next((p for p in paras if no < p['line'] < bounds[j + 1]), None)
        if first:
            openings.append((k, t, first))
    used = set()
    for p in lead:
        best = None
        for k, t, f in openings:
            e = lead_echo(p['text'], f['text'])
            if e and (best is None or e[1] > best[1][1] or (e[0] == 'run' and best[1][0] == 'echo')):
                best = ((k, t, f), e)
        if best:
            (k, t, f), e = best
            out['echo_pairs'].append({'lead_line': p['line'], 'part': k, 'part_title': t, 'part_line': f['line'],
                                      'how': '%s %s' % e})
            used.add(k)
    out['mirror'] = len(used) >= 3   # v4.8.1: three or more lead paragraphs paired with different parts
    return out


def render_lead_clues(r):
    lc = r.get('lead_clues')
    if not lc:
        return ''
    out = ['导语线索（--clarity，只报不拦、无阈值，属复核候选；FICCVoice C03，clarity-acceptance §3）：']
    if lc['status'] != 'checked':
        out.append('  导语边界未核：%s' % lc['why'])
        return '\n'.join(out)
    out.append('  边界 L%d–L%d，%d 段，%d 汉字' % (lc['lines'][0], lc['lines'][1], lc['paragraphs'], lc['cjk'])
               + ('；N0 上限 %d 字，%s' % (lc['cap'], ('超出 %d 字' % lc['over_cap']) if lc['over_cap'] > 0
                                          else '在上限内') if lc['cap'] else
                  ('；N0 上限未读到（--names 提纲的 N0 展开行无“上限N字”）' if r.get('names') is not None else '')))
    if lc['parts'] >= 3:
        out.append('  未被导语指到的部（共 %d 部）：%s' % (lc['parts'], '、'.join(
            '第%d部 L%d %s' % (x['k'], x['line'], x['title']) for x in lc['parts_unpointed']) or '无'))
    out.append('  非指路括注 %d 处（每百汉字 %s）%s' % (len(lc['asides']), lc['asides_per_100'], ''.join(
        '\n    L%d %s' % (x['line'], x['text']) for x in lc['asides'])))
    out.append('  带两个以上非日期数的句子 %d 句%s' % (len(lc['num_sentences']), ''.join(
        '\n    L%d 第%d句（%d 个：%s）%s' % (x['line'], x['sentence'], x['count'], '、'.join(x['numbers'][:6]), x['text'])
        for x in lc['num_sentences'])))
    out.append('  导语段与各部首段的 H7 配对 %d 对%s%s' % (len(lc['echo_pairs']), ''.join(
        '\n    导语 L%d ↔ 第%d部首段 L%d（%s）' % (x['lead_line'], x['part'], x['part_line'], x['how'])
        for x in lc['echo_pairs']), '\n  逐部镜像候选：三段以上导语段各对一个不同的部' if lc['mirror'] else ''))
    return '\n'.join(out)


def selftest_lead():
    print('== 导语线索自检（--clarity，只报不拦，v4.8）')
    ok = True
    doc = ('# 题目\n\n散户这一侧没有转卖，主因是按规则的卖盘（见第1章）。BofA私人客户合计是52周均值的4.0倍'
           '（基数是相抵后的小数），TQQQ净申购占比75%。2026年11月20日那周照旧。\n\n'
           '第一章交代卖方，2节交代钱。\n\n'
           '## 一、卖方\n\n卖方首段只写卖方。\n\n## 二、钱\n\n钱的首段只写钱。\n\n## 三、标名账\n\n标名账首段只写账。\n')
    outline = '## 5. 提纲树\n\n### N0 导语\n- 展开：上限50字｜本单元写：全篇导语\n\n### N1 卖方\n- 展开：上限900字\n'
    r = analyze(doc, 'synthetic', clarity=True, outline_text=outline)
    lc = r['lead_clues']
    good = (lc['status'] == 'checked' and lc['lines'] == [3, 5] and lc['paragraphs'] == 2 and lc['cap'] == 50
            and lc['over_cap'] == lc['cjk'] - 50 and [x['k'] for x in lc['parts_unpointed']] == [3]
            and [x['text'] for x in lc['asides']] == ['（基数是相抵后的小数）']
            and [(x['sentence'], x['count']) for x in lc['num_sentences']] == [(2, 3)]
            and not lc['echo_pairs'] and not lc['mirror'] and r['exit_code'] == 0 and not r['hard']
            and r['paragraphs'][0]['opens'] == 'lead' and '导语线索' in render(r))
    ok &= good
    print('  %s 题目行后到第一个 ## 为导语（H1 后首段标 lead）；字数对 N0 上限；第三部未被指到；指路括注与日期放过，'
          '非指路括注 1 处、三个数的句子 1 句；退出码不变；得到 %s' % ('通过' if good else '不通过',
                                                         json.dumps({k: lc[k] for k in ('lines', 'cjk', 'cap')},
                                                                    ensure_ascii=False)))
    mirror = ('# 题目\n\n散户没有转卖，按规则的卖盘才是主因。\n\n卖方是收盘再平衡与只做多机构这几类按公式下单的账户。\n\n'
              '钱的一面是十月净入金加上动用现金余额。\n\n标名账一面是私人客户卖个股买基金。\n\n'
              '## 一、卖方\n\n卖方是收盘再平衡与只做多机构这几类按公式下单的账户。\n\n'
              '## 二、钱\n\n钱的一面是十月净入金加上动用现金余额。\n\n## 三、标名账\n\n标名账一面是私人客户卖个股买基金。\n')
    lm = analyze(mirror, 'synthetic', clarity=True)['lead_clues']
    good = lm['mirror'] and [x['part'] for x in lm['echo_pairs']] == [1, 2, 3] and lm['cap'] is None
    ok &= good
    print('  %s 三段导语各镜像一部首段：逐部镜像候选；得到 %s' % ('通过' if good else '不通过',
                                                  [(x['lead_line'], x['part'], x['how']) for x in lm['echo_pairs']]))
    lm2 = analyze(mirror.replace('标名账一面是私人客户卖个股买基金。\n\n## 一',
                                 '标名账一面是私人客户卖个股买基金。\n\n卖方是收盘再平衡与只做多机构这几类按公式下单的账户。\n\n## 一'),
                  'synthetic', clarity=True)['lead_clues']
    good = lm2['mirror'] and [x['part'] for x in lm2['echo_pairs']] == [1, 2, 3, 1]
    ok &= good
    print('  %s v4.8.1 镜像按不同的部计：配对 [1,2,3,1] 仍是逐部镜像候选；得到 %s' % (
        '通过' if good else '不通过', [x['part'] for x in lm2['echo_pairs']]))
    ptr = ('# 题目\n\n散户没有转卖，卖方见第1、2章，钱见第3至4章。规模为2000亿元，另有3000亿元。成本为10-20亿元，'
           '收入为30亿元。2026年11月20日与11-20两日照旧。\n\n'
           '## 一、卖方\n\n甲。\n\n## 二、钱\n\n乙。\n\n## 三、标名账\n\n丙。\n\n## 四、参考利率\n\n丁。\n\n'
           '## 附录1 旧版判断\n\n戊。\n\n## 七、参考文献\n\n己。\n')
    lp = analyze(ptr, 'synthetic', clarity=True)['lead_clues']
    good = (lp['parts'] == 4 and lp['parts_unpointed'] == []
            and [x['numbers'] for x in lp['num_sentences']] == [['2000', '3000'], ['10', '20', '30']]
            and lead_numbers('2026年11月20日与11-20两日，2025Q3。') == [] and sorted(lead_pointer_set('第一、二章')) == [1, 2])
    ok &= good
    print('  %s v4.8.1 第1、2章与第3至4章指到各章；附录、参考文献不算部（参考利率算）；2000亿元、10-20亿元是数不是日期，'
          '日期照旧掩掉；得到 %s' % ('通过' if good else '不通过', json.dumps(
              {'parts': lp['parts'], 'unpointed': lp['parts_unpointed'],
               'nums': [x['numbers'] for x in lp['num_sentences']]}, ensure_ascii=False)))
    nohead = analyze('# 题目\n\n只有一段，没有二级标题。\n', 'synthetic', clarity=True)
    plain = analyze(doc, 'synthetic')
    good = (nohead['lead_clues']['status'] == 'unchecked' and '没有 ## 标题' in nohead['lead_clues']['why']
            and '导语边界未核' in render(nohead) and 'lead_clues' not in plain)
    ok &= good
    print('  %s 认不出导语边界报“导语边界未核”；默认模式不出导语线索' % ('通过' if good else '不通过'))
    return ok


# ---------------------------------------------------------------------------
# v4.9 (2026-11-28): tables and appendix sections.  Lesson of the NVDA 1119AiOff piece: 11 tables and 5 appendices
# sat outside every check while --clarity read exit 0.  Now H1 also reads table cells (body and appendix) and
# appendix prose lines, and 名字表禁用词 (--names) also reads table cells, appendix prose and appendix headings; both
# report under their usual code / kind, with span 'table' or 'appendix'.  H5 already reads the whole file.  The
# other checks keep the body scope (H6: tables are excepted by V07 and the appendix stays outside it), and the
# report names what they skipped: the tables with their row count and the headings of the appendix region
# (scope_spans; one line in the text report).
# 附录回指核数 (advisory, never the exit code, both modes): a sentence that points to 附录N (见附录N, 推算链在附录N,
# （附录N）; 本附录 and a pointer to the appendix the sentence sits in are not counted) should carry only $-figures
# and percentages that appendix N also holds.  Appendix N runs from its heading (附录N, digits or 一..九十九) to the
# next heading of the same or a higher level.  A figure counts as found when its normalized form (spaces and
# thousands commas dropped, 至/到 and a dash between two figures read as one range mark, a leading minus kept with
# its Unicode forms read as one, plus signs and trailing decimal zeros dropped) is in the appendix, or is one end
# of an appendix range, or, for a range, when both ends are there.  The figures not found are listed
# (appendix_refs).  Heuristic: a unit change ($61,650mn against $61.65bn), or a fall put in words against a signed
# figure (下降2% against −2%), reads as not found.
# ---------------------------------------------------------------------------
SPAN_CHECKED = 'H1 与名字表禁用词（--names）照查表格单元格、附录正文（名字表另查附录标题），H5 本就查全文'
SPAN_SKIPPED = 'H2–H4、H6（表格按 V07 例外，附录不在范围）、H7、H9、H10、密度、其余隐患类、段首信噪比、导语线索'
APPX_HEAD_RE = re.compile(r'^附录\s*([0-9]{1,2}|[一二三四五六七八九十]{1,3})(?![0-9.．])')
APPX_PTR_RE = re.compile(r'(?<!本)附录\s*([0-9]{1,2}|[一二三四五六七八九十]{1,3})(?![0-9])')
FIG_NUM = r'\d[\d,]*(?:\.\d+)?'
FIG_UNIT = r'(?:\s?(?:bn|mn|tn|trn|billion|million|trillion|万亿|亿|万|[kKBMT](?![A-Za-z])))?'
# A minus as typed or typeset: U+2212, -, U+FF0D, U+FE63, U+2010 to U+2013.
FIG_SIGN = r'[−\-－﹣‐‑‒–]'
# A range mark: —, ~, 至 or 到, or one of those dashes with no space before it or a space after it.  With a space
# before it and none after, as in $10bn -2%, the dash is a minus.
FIG_DASH = r'(?:\s?[—~～至到]\s?|\s?' + FIG_SIGN + r'\s|' + FIG_SIGN + r')'
FIG_USD_RE = re.compile(r'(?:' + FIG_SIGN + r'(?:US)?)?\$\s?' + FIG_SIGN + '?' + FIG_NUM + FIG_UNIT
                        + r'(?:' + FIG_DASH + r'(?:' + FIG_SIGN + r'|[＋+])?\$?\s?' + FIG_SIGN + '?' + FIG_NUM
                        + FIG_UNIT + r')?')
FIG_PCT_RE = re.compile(r'(?<![\d.,])' + FIG_SIGN + r'?\d+(?:\.\d+)?(?:\s?[%％])?(?:' + FIG_DASH + FIG_SIGN
                        + r'?\d+(?:\.\d+)?)?\s?[%％]')
# The text before a dash ends in a figure and its unit (5bps-8%, 10倍-12%): the dash joins two figures.
FIG_LEFT_RE = re.compile(r'\d(?:\s?(?:[%％]|[bmt]n|trn|billion|million|trillion|bps?|ppts?|pp|pct|x|[kKBMT]|万亿|亿|万|美元|元|倍'
                         r'|个?(?:百分点|基点|点)))?$')
APPX_REF_LIST_MAX = 40


def span_lines(wlines):
    """Lines the body checks never read: table rows anywhere and every line at or after the first 附 heading."""
    return [L for L in wlines if L.kind == 'table' or L.appx]


def span_of(L):
    return 'table' if L.kind == 'table' else 'appendix'


def check_h1_spans(wlines):
    out = []
    for L in span_lines(wlines):
        if L.kind not in ('table', 'prose'):
            continue
        hits = h1_hits(L.content)
        if hits:
            where = ('附录表格单元格' if L.appx else '表格单元格') if L.kind == 'table' else '附录'
            out.append({'code': 'H1', 'line': L.no, 'quote': L.quote, 'span': span_of(L),
                        'desc': where + '出现内部标签：' + '、'.join(hits[:4]), 'text': snippet(L.content)})
    return out


def appendix_sections(wlines):
    """Level-1/2 headings at or after the first 附 heading: [{'line', 'end_line', 'level', 'title'}]."""
    heads = [L for L in wlines if L.appx and L.kind == 'heading' and 1 <= L.level <= 2]
    last = wlines[-1].no if wlines else 0
    out = []
    for i, L in enumerate(heads):
        end = heads[i + 1].no - 1 if i + 1 < len(heads) else last
        out.append({'line': L.no, 'end_line': end, 'level': L.level, 'title': EMPH_RE.sub('', L.title).strip()})
    return out


def scope_spans(wlines):
    tables, prev = [], False
    for L in wlines:
        if L.kind == 'table':
            if not prev:
                tables.append({'line': L.no, 'end_line': L.no, 'rows': 0, 'appendix': L.appx})
            tables[-1]['end_line'] = L.no
            tables[-1]['rows'] += 1
        prev = L.kind == 'table'
    start = next((L.no for L in wlines if L.appx), None)
    return {'tables': len(tables), 'tables_body': sum(1 for t in tables if not t['appendix']),
            'tables_appendix': sum(1 for t in tables if t['appendix']),
            'table_rows': sum(t['rows'] for t in tables), 'table_list': tables,
            'appendix_start': start, 'appendix_sections': appendix_sections(wlines),
            'checked': SPAN_CHECKED, 'not_checked': SPAN_SKIPPED}


def fig_norm(s):
    s = re.sub(r'\s+', '', s).replace('％', '%').replace('US$', '$')
    s = re.sub(r'(?<=\d),(?=\d{3})', '', s)
    s = re.sub(r'(?<=[0-9A-Za-z%亿万])(?:' + FIG_SIGN + r'|[—~～至到])', '~', s)  # after a figure: a range mark
    s = re.sub(FIG_SIGN, '-', s).replace('$-', '-$')  # any other dash is a minus
    s = re.sub(r'[＋+]', '', s)
    s = re.sub(r'(\d+\.\d*?)0+(?!\d)', r'\1', s)
    return re.sub(r'\.(?!\d)', '', s)


def fig_ends(n):
    """The two ends of a normalized range, each with its own sign and the unit, % and $ carried over; [] for a
    single figure."""
    m = re.match(r'^(-?)(\$?)([\d.]+)([^\d~$]*)~(-?)(\$?)([\d.]+)(.*)$', n)
    if not m:
        return []
    s1, p1, a, u1, s2, p2, b, u2 = m.groups()
    pre = p1 or p2
    return [s1 + pre + a + (u1 or u2), s2 + pre + b + (u2 or u1)]


def figures(t):
    """$-figures and percentages in t, in order, as written, a leading minus included (never a range mark)."""
    spans = []
    for rx in (FIG_USD_RE, FIG_PCT_RE):
        for m in rx.finditer(t):
            s, e = m.start(), m.end()
            if any(s < y and x < e for x, y, _ in spans):
                continue
            if re.match(FIG_SIGN, t[s]) and FIG_LEFT_RE.search(t[max(0, s - 16):s]):
                s += 1
            spans.append((s, e, t[s:e].strip()))
    return [g for _, _, g in sorted(spans)]


def appendix_refs(wlines):
    secs = []
    heads = [L for L in wlines if L.kind == 'heading']
    for i, L in enumerate(heads):
        m = APPX_HEAD_RE.match(EMPH_RE.sub('', L.title).strip())
        if not m or cn_int(m.group(1)) is None:
            continue
        end = next((H.no - 1 for H in heads[i + 1:] if H.level <= L.level), wlines[-1].no)
        secs.append({'n': cn_int(m.group(1)), 'line': L.no, 'end_line': end, 'title': EMPH_RE.sub('', L.title).strip()})
    by_n = {}
    for sec in secs:
        by_n.setdefault(sec['n'], sec)
    figset = {}
    for n, sec in by_n.items():
        text = '\n'.join(L.content for L in wlines if sec['line'] <= L.no <= sec['end_line'])
        got = set()
        for f in figures(text):
            nf = fig_norm(f)
            got.add(nf)
            got.update(fig_ends(nf))
        figset[n] = got
    items, n_sent, n_fig_sent, n_fig, n_miss = [], 0, 0, 0, 0
    for L in wlines:
        if L.kind not in ('prose', 'table'):
            continue
        home = next((sec['n'] for sec in secs if sec['line'] <= L.no <= sec['end_line']), None)
        units = [c for c in names_cells(L.content) if c] if L.kind == 'table' else [L.content]
        for u in units:
            t = hz_clean(u)
            if '附录' not in t:
                continue
            for a, b in hz_sentences(t, hz_inside(t)):
                sent = t[a:b]
                nums = []
                for m in APPX_PTR_RE.finditer(sent):
                    k = cn_int(m.group(1))
                    if k is not None and k != home and k not in nums:
                        nums.append(k)
                if not nums:
                    continue
                n_sent += 1
                figs = figures(sent)
                if not figs:
                    continue
                n_fig_sent += 1
                n_fig += len(figs)
                absent = [k for k in nums if k not in by_n]
                pool = set()
                for k in nums:
                    pool |= figset.get(k, set())
                missing = []
                for f in figs:
                    nf = fig_norm(f)
                    ends = fig_ends(nf)
                    if nf in pool or (ends and all(x in pool for x in ends)):
                        continue
                    if f not in missing:
                        missing.append(f)
                n_miss += len(missing)
                if missing or absent:
                    items.append({'line': L.no, 'span': 'table' if L.kind == 'table' else (
                        'appendix' if L.appx else 'body'), 'appendices': nums, 'absent_appendices': absent,
                        'figures': figs, 'missing': missing, 'text': snippet(sent, 70)})
    return {'appendices': [dict((k, s[k]) for k in ('n', 'line', 'end_line', 'title')) for s in by_n.values()],
            'pointer_sentences': n_sent, 'sentences_with_figures': n_fig_sent, 'figures': n_fig,
            'missing': n_miss, 'items': items}


def render_scope_line(r):
    sp = r.get('scope_spans')
    if not sp:
        return ''
    if sp['tables']:
        tb = '表格 %d 张（正文 %d 张、附录 %d 张，共 %d 行）' % (sp['tables'], sp['tables_body'],
                                                         sp['tables_appendix'], sp['table_rows'])
    else:
        tb = '无表格'
    if sp['appendix_sections']:
        ap = '附录区 %d 节（自 L%d 起）：%s' % (len(sp['appendix_sections']), sp['appendix_start'], '、'.join(
            'L%d“%s”' % (s['line'], snippet(s['title'], 16)) for s in sp['appendix_sections']))
    elif sp['appendix_start']:
        ap = '附录区自 L%d 起' % sp['appendix_start']
    else:
        ap = '无附录'
    if not sp['tables'] and not sp['appendix_start']:
        return '表格与附录：%s、%s。' % (tb, ap)
    return '表格与附录：%s；%s。%s；不查这些范围的：%s。' % (tb, ap, SPAN_CHECKED, SPAN_SKIPPED)


def render_appendix_refs(r):
    ar = r.get('appendix_refs')
    if not ar or not (ar['appendices'] or ar['pointer_sentences']):
        return ''
    out = ['附录回指核数（只报，不改退出码）：回指附录的句子 %d 句，其中带 $ 数或百分比的 %d 句、共 %d 个数，'
           '在所指附录里没找到的 %d 个（%d 句）%s'
           % (ar['pointer_sentences'], ar['sentences_with_figures'], ar['figures'], ar['missing'],
              sum(1 for h in ar['items'] if h['missing']),
              '；核所指附录是否写出了这些数，或改回指' if ar['items'] else '')]
    for h in ar['items'][:APPX_REF_LIST_MAX]:
        where = {'table': '〔表格〕', 'appendix': '〔附录〕'}.get(h['span'], '')
        parts = []
        if h['absent_appendices']:
            parts.append('文中没有附录%s' % '、'.join(str(k) for k in h['absent_appendices']))
        if h['missing']:
            parts.append('未见 ' + '、'.join(h['missing']))
        out.append('  L%d%s → 附录%s %s｜%s' % (h['line'], where, '、'.join(str(k) for k in h['appendices']),
                                              '；'.join(parts), h['text']))
    if len(ar['items']) > APPX_REF_LIST_MAX:
        out.append('  另有 %d 句，--json 全列' % (len(ar['items']) - APPX_REF_LIST_MAX))
    return '\n'.join(out)


# 层次线索 (--clarity, v4.13 2026-12-06; fractal-layer panel D6): report only, exit code unchanged
LAYER_PAREN_MIN = 3                                   # one sentence with this many brackets (two is the approved 10-13 form)
LAYER_TOOL_WORDS = ('份额', '口径', '分母', '规矩', '本文', '下文', '本节', '我们自数')
LAYER_FENCE_X_RE = re.compile(r'(?:不写成|不读成|不等于)\s*[“"「『]?([^，,。；;｜|）)、／/“”"「」『』\n]+)')
LAYER_NEG_RE = re.compile(r'不是|不等于|不说明|不排|不写')
LAYER_GUARD_CELL_RE = re.compile(r'(?:禁写|下游禁改边界)\s*[：:]\s*([^｜|\n]+)')   # v4.13.1: the canonical guard fields
LAYER_OPEN_VERB = r'(?:写|讲|说|看|谈|论|交代|介绍|分析|展开)'   # FX2 (N1): the text's own layout, never 进/转/给/答/列
LAYER_OPEN_TEXT = r'(?:本文|本节|本章|本部分|这一节|这一部分|下面|下文|以下)'
LAYER_OPEN_RE = re.compile(r'分写|先[^。；;｜]{0,40}?再\s*来?' + LAYER_OPEN_VERB + '|' + LAYER_OPEN_TEXT
                           + r'[^。；;｜]{0,20}?先[^。；;｜]{0,40}?再')
LAYER_KINDS = ('一句多括号', '段首器具主语', '段首分写', '戒语复述候选')


def outline_fences(outline_text):
    """The X of every 不写成X／不读成X／不等于X in an outline, then each value of a 禁写 or 下游禁改边界 cell (v4.13.1:
    their canonical homes; split at ；／, quotes and 〔守不念〕 dropped): 4 or more non-space characters, once each."""
    got = [m.group(1) for m in LAYER_FENCE_X_RE.finditer(outline_text or '')]
    for m in LAYER_GUARD_CELL_RE.finditer(outline_text or ''):
        got += re.split(r'[；;／/]', m.group(1).replace('〔守不念〕', ''))
    out = []
    for x in got:
        x = x.strip().strip('“”"「」『』 ')
        if len(re.sub(r'\s', '', x)) >= 4 and not x.startswith('<') and x not in out:
            out.append(x)
    return out


def outer_brackets(s):
    """The number of outermost （…） or (…) pairs in S."""
    return len(parenthetical_spans(s))


def layer_clues(lines, fence_outline=None):
    """层次线索: [{line, kind, text, hit}] over the body paragraphs (captions, 口径/来源/注 lines aside) and the counts."""
    fences = outline_fences(fence_outline) if fence_outline else []
    nf = [(x, re.sub(r'\s+', '', x)) for x in fences]
    items = []
    for p in body_paragraphs(argument_lines(lines)):
        ss = [hz_clean(x) for x in para_sentence_list(p['text'])]
        first = (ss[0] if ss else '').lstrip('“"「『*　 ')
        tool = next((w for w in LAYER_TOOL_WORDS if first.startswith(w)), None)
        if tool:
            items.append({'line': p['line'], 'kind': '段首器具主语', 'text': snippet(first, HZ_SNIP), 'hit': tool})
        lay = LAYER_OPEN_RE.search(first)
        if lay:
            items.append({'line': p['line'], 'kind': '段首分写', 'text': snippet(first, HZ_SNIP), 'hit': lay.group(0)})
        for s in ss:
            n = outer_brackets(s)
            if n >= LAYER_PAREN_MIN:
                items.append({'line': p['line'], 'kind': '一句多括号', 'text': snippet(s, HZ_SNIP), 'hit': '%d 处括号' % n})
            neg = LAYER_NEG_RE.search(s)
            flat = re.sub(r'\s+', '', s)
            for x, fx in nf:
                if neg and fx in flat:
                    items.append({'line': p['line'], 'kind': '戒语复述候选', 'text': snippet(s, HZ_SNIP),
                                  'hit': '“%s”＋“%s”' % (x, neg.group(0))})
    return {'counts': dict((k, sum(1 for i in items if i['kind'] == k)) for k in LAYER_KINDS), 'items': items,
            'outline': bool(fence_outline), 'fences': len(fences)}


def render_layer_clues(r):
    lc = r.get('layer_clues') or {}
    c = lc.get('counts', {})
    out = ['层次线索（--clarity，只报不拦、不改退出码；从属是否成句、段首是否担上级判断的一个方面，由冷读与结构检查判）：'
           '一句三个以上括号 %d｜段首主语是器具词 %d｜段首只排文（分写、先……再……）%d｜%s' % (
               c.get('一句多括号', 0), c.get('段首器具主语', 0), c.get('段首分写', 0),
               ('戒语复述候选 %d（提纲戒语 %d 条）' % (c.get('戒语复述候选', 0), lc.get('fences', 0))) if lc.get('outline')
               else '戒语复述未查（未给 --outline 或 --names）')]
    out += ['  L%d 〔%s〕%s｜%s' % (i['line'], i['kind'], i['hit'], i['text']) for i in lc.get('items', [])]
    return '\n'.join(out)


def selftest_layer():
    print('== v4.13 层次线索自检（只在 --clarity 下出，只报不拦）')
    outline = ('- 段3：样本里资管最大｜接前：段2·并列（样本份额不读成占全部存量，不与段1 并读）\n'
               '- 图：图2｜段2后｜据：自画；样本份额不是全体，最大净增不等于边际定价者\n- 消歧：同名｜E1｜禁写：“被动基金占一半”\n'
               '- 段2：主动基金在加｜接前：段1·递进（不写成“主动基金约占四分之一”；不等于持有）\n')
    cases = [('一句多括号', 1, '甲（一）、乙（二）、丙（三）都在涨。'), ('一句多括号', 0, '甲（一）、乙（二）都在涨。丙（三）在涨。'),
             ('一句多括号', 1, '甲（一（内））、乙(二)、丙（三）都在涨。'),
             ('段首器具主语', 1, '口径上，甲按合并口径计。乙在涨。'), ('段首器具主语', 1, '本文把甲叫作乙。'),
             ('段首器具主语', 1, '**份额**在涨。'), ('段首器具主语', 0, '甲的份额在涨。本文不谈乙。'),
             ('戒语复述候选', 1, '样本份额不是占全部存量的份额。'), ('戒语复述候选', 0, '样本份额占全部存量的一半。'),
             ('戒语复述候选', 1, '最大净增不等于边际定价者。'), ('戒语复述候选', 0, '主动基金约占四分之一。'),
             ('戒语复述候选', 1, '被动基金占一半不是事实。'),
             ('段首分写', 1, '两类资金分写。甲在涨。'), ('段首分写', 1, '下面先看规模，再看结构。甲在涨。'),
             ('段首分写', 0, '甲先降再升。乙在涨。'),
             ('段首分写', 0, '资金先流入货币基金，再转向银行理财。乙在涨。'),           # FX2 (N1): content, not layout
             ('段首分写', 0, '央行先降准，再进一步下调政策利率。乙在涨。'),
             ('段首分写', 0, '银行先给大客户报价，再列入月度清单。乙在涨。'),
             ('段首分写', 1, '先讲负债端，再讲资产端。甲在涨。'), ('段首分写', 1, '本节先交代口径，再算两笔账。甲在涨。')]
    ok = outline_fences(outline) == ['占全部存量', '边际定价者', '主动基金约占四分之一', '被动基金占一半']
    print('  %s 提纲戒语：不读成、不等于、不写成之后的字，再加禁写、下游禁改边界栏的值（≥4 字，引号去掉，两字的不取），各取一次'
          % ('通过' if ok else '不通过'))
    for kind, want, s in cases:
        c, p = analyze(s, 'x', clarity=True, fence_outline=outline), analyze(s, 'x', fence_outline=outline)
        got = c['layer_clues']['counts'][kind]
        good = got == want and 'layer_clues' not in p and c['exit_code'] == p['exit_code']
        ok &= good
        print('  %s 〔%s〕期望 %d，得到 %d｜%s' % ('通过' if good else '不通过', kind, want, got, s[:40]))
    bare = analyze('最大净增不等于边际定价者。', 'x', clarity=True)
    good = (bare['layer_clues']['counts']['戒语复述候选'] == 0 and '戒语复述未查（未给 --outline 或 --names）' in render(bare)
            and '层次线索' not in render(analyze('甲在涨。', 'x')) and '戒语复述候选 1（提纲戒语 4 条）' in
            render(analyze('最大净增不等于边际定价者。', 'x', clarity=True, fence_outline=outline)))
    ok &= good
    print('  %s 不给提纲不查戒语、报“未查”；默认模式没有这一块；给提纲时报条数' % ('通过' if good else '不通过'))
    import tempfile                                  # v4.13.1 (FX1 X-4): the canonical 禁写 cell, read via --names alone
    d = tempfile.mkdtemp(prefix='vc-layer-')
    doc, ol = os.path.join(d, 'x.md'), os.path.join(d, 'x-提纲.md')
    with open(doc, 'w', encoding='utf-8') as fh:
        fh.write('最大净增不等于边际定价者。\n')
    with open(ol, 'w', encoding='utf-8') as fh:
        fh.write('- 消歧：同名｜E1｜“最大净增”→固定写法：最大净增｜禁写：边际定价者\n')
    buf = io.StringIO()
    old_out, sys.stdout = sys.stdout, buf
    try:
        main([doc, '--clarity', '--names', ol])
    finally:
        sys.stdout = old_out
    good = '戒语复述候选 1（提纲戒语 1 条）' in buf.getvalue()
    ok &= good
    print('  %s 只给 --names：戒语取自该提纲（禁写：边际定价者 → “最大净增不等于边际定价者。”报 1 条）' % ('通过' if good else '不通过'))
    return ok


def analyze(text, name, lecture=False, baseline=None, names=None, clarity=False, max_para_cjk=None, outline_text=None,
            exempt=None, fence_outline=None):
    baseline = BASELINE if baseline is None else baseline
    lines = classify(text)
    wlines = classify(text, whole=True)  # v4.9: tables and the appendix region, read apart from the body checks
    span = span_lines(wlines)
    pstats = paragraph_stats(lines, max_para_cjk)
    h1x = list(exempt or []) + (published_terms(outline_text) if outline_text else [])  # v4.11: published words pass
    hard = (check_h1(lines) + check_h2(lines) + check_h3(lines) + check_h4(lines)
            + check_h5(text) + check_h6(lines) + check_h1_spans(wlines))
    hard.sort(key=lambda h: (h['line'], h['code']))
    reviews = []
    if clarity:
        reviews = [h for h in hard if h['code'] in SEMANTIC_REVIEW_CODES]
        hard = [h for h in hard if h['code'] not in SEMANTIC_REVIEW_CODES]
    # H7, H10, 重段待处置, C08-cjk and 工作词待处置 are computed apart from `hard`: review entries in both modes, never hard
    if clarity:
        reviews += check_h9(lines)  # H9 (V57): review candidate under --clarity only
    reviews = sorted(reviews + check_h7(lines) + check_h10(pstats) + check_heavy_para(pstats)
                     + check_para_cjk(pstats, max_para_cjk) + check_work_words(lines, wlines, h1x),
                     key=lambda h: (h['line'], h['code']))
    paras = [L for L in lines if L.kind == 'prose']
    total = {k: 0 for k, _ in METRICS}
    inq = {k: 0 for k, _ in METRICS}
    dhits = {k: [] for k in DENSITY_HIT_KEYS}
    n_cjk = 0
    for L in paras:
        body = L.rest if L.starter else L.content
        n_cjk += cjk(body)
        pc = para_counts(body)
        for k in total:
            total[k] += pc[k]
            if L.quote:
                inq[k] += pc[k]
        for k, qs in para_hits(body).items():
            dhits[k] += [{'line': L.no, 'quote': q} for q in qs]
    hazards, hcounts, hskipped, hextra = find_hazards(lines, names, clarity, span=span)
    rows, flags = [], 0
    for k, label in METRICS:
        dens = total[k] * 10000.0 / n_cjk if n_cjk else 0.0
        b = (baseline or {}).get(k) or {}
        med, p90, ctl = b.get('median'), b.get('p90'), b.get('control')
        silent = lecture and k in LECTURE_SILENT
        if silent:
            dhits.pop(k, None)  # positions follow the row
        flag = bool(p90 is not None and not silent and dens > p90
                    and total[k] >= FLAG_MIN_COUNT)
        flags += 1 if flag else 0
        rows.append({'key': k, 'label': label, 'count': total[k], 'quote_count': inq[k],
                     'per_10k': round(dens, 2), 'author_median': med, 'author_p90': p90,
                     'control_2026_02': ctl, 'over_p90': flag, 'silent': silent})
    result = {'file': name, 'version': '%s (%s)' % (VERSION, VERSION_DATE),
            'register': 'lecture' if lecture else 'written', 'chinese_chars': n_cjk,
            'hard': hard, 'metrics': rows, 'over_p90_count': flags,
            'short_text': n_cjk < SHORT_TEXT, 'exit_code': 1 if hard else 0,
            'hazards': hazards, 'hazard_counts': hcounts, 'hazard_skipped': hskipped,
            'clause_histogram': hextra['clause_histogram'],
            'names_conditional_count': hextra['names_conditional_count'],
            'names': names_public(names), 'semantic_reviews': reviews,
            'density_hits': dhits, 'paragraphs': pstats,
            'paragraph_summary': {'paragraphs': len(pstats),
                                  'over_10_sentences': sum(p['over_10_sentences'] for p in pstats),
                                  'over_30_numbers': sum(p['over_30_numbers'] for p in pstats),
                                  'over_cjk_cap': sum(p['over_cjk_cap'] for p in pstats),
                                  'max_para_cjk': max_para_cjk},
            'scope_spans': scope_spans(wlines), 'appendix_refs': appendix_refs(wlines)}
    if clarity:
        result.update(mode='clarity', lead_clues=lead_clues(lines, outline_text),  # v4.8: report only
                      skeleton=body_skeleton(lines),                       # v4.10: report only
                      layer_clues=layer_clues(lines, fence_outline))       # v4.13: report only
    return result


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------
def fmt(v):
    return '—' if v is None else '%.1f' % v


def render(r, hazards=True):
    out = []
    reg = '讲课档（--lecture：硬伤规则不变，「我」与括号不提示）' if r['register'] == 'lecture' else '书面档'
    out.append('voice_check v%s｜%s｜%s' % (r['version'], r['file'], reg))
    if r.get('mode') == 'clarity':
        out.append('清晰模式：H1/H5/H6 是硬伤；H2–H4、H7、H9 与 H10（超十句）只列语义复核候选；'
                   '重段待处置（数字串 ≥%d）与工作词待处置另列、必须处置但不改退出码；退出码不证明清晰。' % PARA_NUM_HEAVY)
    out.append('正文 %d 汉字（查到第一个「## 附」为止；跳过围栏代码、表格行、图片行；'
               '引用块照查并标注；标题行只查 H4；H6、H7 另跳过清单行）' % r['chinese_chars'])
    if r.get('scope_spans'):
        out.append(render_scope_line(r))
    if r['short_text']:
        out.append('提示：正文不足 %d 汉字，密度只作参考。' % SHORT_TEXT)
    out.append('')
    if r['hard']:
        out.append('硬伤 %d：' % len(r['hard']))
        for h in r['hard']:
            loc = 'L%d' % h['line'] + ('–L%d' % h['end_line'] if h.get('end_line') else '')
            q = '〔引用块〕' if h.get('quote') else ''
            q += {'table': '〔表格〕', 'appendix': '〔附录〕'}.get(h.get('span'), '')
            out.append('  %s %s %s%s｜%s' % (h['code'], loc, h['desc'], q, h['text']))
    else:
        out.append('硬伤 0')
    out.append('')
    out.append(render_semantic_reviews(r))
    out.append('')
    if r.get('lead_clues'):
        out.append(render_lead_clues(r))
        out.append('')
    if r.get('layer_clues'):
        out.append(render_layer_clues(r))
        out.append('')
    if render_appendix_refs(r):
        out.append(render_appendix_refs(r))
        out.append('')
    out.append('密度记录（每万汉字；括号里是原始次数；！＝高于作者 90 分位且不少于 %d 处）'
               % FLAG_MIN_COUNT)
    out.append('“不是……而是”、破折号两行标“！”的，按references/clarity-acceptance.md交稿前处理；其余只报数。'
               '密度不改变退出码，也不证明语义清楚。')
    w = [18, 20, 9, 11, 9]
    out.append(pad('项', w[0]) + pad('实测', w[1]) + pad('作者中位', w[2], True)
               + pad('作者90分位', w[3], True) + pad('2026.02', w[4], True))
    for m in r['metrics']:
        cell = '%.1f（%d' % (m['per_10k'], m['count'])
        cell += '，引用块 %d）' % m['quote_count'] if m['quote_count'] else '）'
        mark = '！' if m['over_p90'] else ''
        out.append(pad(m['label'], w[0]) + pad(cell, w[1]) + pad(fmt(m['author_median']), w[2], True)
                   + pad(fmt(m['author_p90']), w[3], True)
                   + pad(fmt(m['control_2026_02']), w[4], True) + ' ' + mark)
        for h in r.get('density_hits', {}).get(m['key'], []):
            out.append('    L%d: %s' % (h['line'], h['quote']))
    if BASELINE:
        meta = BASELINE.get('_meta', {})
        out.append('基线：%s，%s 篇作者文本；算法见脚本头与 README。' % (meta.get('date', '?'), meta.get('docs', '?')))
    else:
        out.append('基线：未写入（跑 --baseline 生成）。')
    out.append('')
    if hazards and 'hazards' in r:
        out.append(render_hazards(r))
        out.append('')
    if r.get('skeleton') and hazards:
        out += [render_skeleton(r), '']
    n_heavy = sum(1 for h in r['semantic_reviews'] if h['code'] == HEAVY_PARA_CODE)
    n_work = sum(1 for h in r['semantic_reviews'] if h['code'] == WORK_CODE)
    out.append('结论：硬伤 %d，退出码 %d；高于作者 90 分位 %d 项（两项风格清理按上述说明处理）%s%s。'
               % (len(r['hard']), r['exit_code'], r['over_p90_count'],
                  '；重段待处置 %d 段（必须处置，不改退出码）' % n_heavy if n_heavy else '',
                  '；工作词待处置 %d 行（必须处置，不改退出码）' % n_work if n_work else ''))
    return '\n'.join(out)


# ---------------------------------------------------------------------------
# Corpus helpers, baseline, selftest
# ---------------------------------------------------------------------------
ISSUE_RE = re.compile(r'^\s*(\d{4})\.(\d{1,2})\s*$')


def read(path):
    with io.open(path, encoding='utf-8') as f:
        return f.read()


def split_issues(path):
    """Monthly-letter collection: an issue number alone on a line (e.g. 2025.12) opens an issue."""
    order, body, cur = [], {}, None
    for line in read(path).split('\n'):
        m = ISSUE_RE.match(line)
        if m:
            key = '%s.%02d' % (m.group(1), int(m.group(2)))
            while key in body:
                key += '+'
            cur = key
            order.append(key)
            body[key] = []
            continue
        if cur is not None:
            body[cur].append(line)
    return [(k, '\n'.join(body[k])) for k in order]


def quantile(xs, q):
    xs = sorted(xs)
    if not xs:
        return 0.0
    pos = (len(xs) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def baseline_docs(letters, extras):
    docs, control = [], None
    for key, text in split_issues(letters):
        if key == CONTROL_ISSUE:
            control = (key, text)
        elif key == DEDUP_ISSUE:
            continue
        else:
            docs.append(('月报 ' + key, text))
    for p in extras:
        docs.append((os.path.basename(p), read(p)))
    return docs, control


def run_baseline(letters, extras, per_doc=False):
    docs, control = baseline_docs(letters, extras)
    dens = {k: [] for k, _ in METRICS}
    table = []
    for name, text in docs:
        r = analyze(text, name, baseline={})
        row = {m['key']: m['per_10k'] for m in r['metrics']}
        for k in dens:
            dens[k].append(row[k])
        table.append((name, r['chinese_chars'], len(r['hard']), row))
    ctl = analyze(control[1], CONTROL_ISSUE, baseline={}) if control else None
    ctl_row = {m['key']: m['per_10k'] for m in ctl['metrics']} if ctl else {}
    if per_doc:
        print('\t'.join(['doc', 'cjk', 'hard'] + [k for k, _ in METRICS]))
        for name, n, h, row in table:
            print('\t'.join([name, str(n), str(h)] + ['%.2f' % row[k] for k, _ in METRICS]))
        print()
    print('# %d docs; 2026.02 excluded (control); 2025.12 counted once via nine-sections.md' % len(docs))
    print('# letters: %s' % letters)
    print('# extras: %s' % ', '.join(extras))
    print(pad('项', 18) + pad('中位', 8, True) + pad('90分位', 9, True) + pad('2026.02', 9, True))
    lit = ['# BEGIN BASELINE', 'BASELINE = {',
           "    '_meta': {'date': '%s', 'docs': %d, 'control': '%s', 'dedup': '%s=nine-sections.md',"
           % (VERSION_DATE, len(docs), CONTROL_ISSUE, DEDUP_ISSUE),
           "              'method': 'per-doc count/CJK*1e4; median & p90 by linear interpolation'},"]
    for k, label in METRICS:
        med, p90 = quantile(dens[k], 0.5), quantile(dens[k], 0.9)
        c = ctl_row.get(k)
        print(pad(label, 18) + pad('%.2f' % med, 8, True) + pad('%.2f' % p90, 9, True)
              + pad('—' if c is None else '%.2f' % c, 9, True))
        lit.append("    '%s': {'median': %.2f, 'p90': %.2f, 'control': %s},"
                   % (k, med, p90, 'None' if c is None else '%.2f' % c))
    lit += ['}', '# END BASELINE']
    print()
    print('\n'.join(lit))
    return 0


SYNTH = [
    ('H1', '我们注意到出处标签【S12】混进了正文，〔nine-sections.md L45〕也是。\n'),
    ('H2', '本文将从三个方面讨论美元流动性。\n\n第二段。\n'),
    ('H3', '几点观察：\n\n- 资金面偏紧\n- 政策面观望\n- 情绪面低迷\n'),
    ('H4', '## 一、负债端：钱从哪里来\n\n正文。\n\n## 二、资产端：钱到哪里去\n\n正文。\n'),
    ('H4', '## 1 负债端：钱从哪里来\n\n正文。\n\n## 2 资产端：钱到哪里去\n\n正文。\n'),
    ('H4', '## 美元不是避险资产，而是融资货币\n\n正文。\n'),
    ('H5', '他说「美元荒」只是『表面』现象。\n'),
    ('H6', '利差走阔了；利率也在降，资金面并不宽松。\n'),
    ('H10', '一。二。三。四。五。六。七。八。九。十。十一。\n'),
    (None, '一。二。三。四。五。六。七。八。九。十。\n\n- 一。二。三。四。五。六。七。八。九。十。十一。\n\n'
           '> 一。二。三。四。五。六。七。八。九。十。十一。\n'),
    (None, '| 项目 | 说明 |\n|---|---|\n| 利差 | 走阔；利率下行 |\n'),
    (None, '- 利差走阔；利率也在降\n\n1. 资金面偏紧；情绪低迷，市场还在等待央行下一步的公开市场操作信号\n\n2．结构越复杂；收费越高\n'),
    (None, '## 利差；利率\n\n正文没有分号。行内`a；b`不算。\n\n```\nx = 1；y = 2\n```\n\n'
           '## 附：数据\n\n附录里的分号；不算。\n'),
    (None, '他说“美元荒”只是‘表面’现象，`「代码里的」`不算。\n\n```\n『围栏里的』\n```\n'),
    (None, '我们注意到〔九节〕〔2018.11〕〔L14、L16〕〔来源：2025 年 4 月份月报〕。\n\n'
           '第一，本文将大量使用案例而不是公式，第二，本文将会尽量削弱随机分析的存在。第一个办法：打多份工。\n\n## 四、取舍节与收尾\n\n正文。\n\n## 五、第一段怎么进\n\n正文。\n\n'
           '1. 结构越复杂，塞进来的东西越多，越Exotic，Sales收费越High\n\n2. ATM附近，Gamma最大。\n\n'
           '3. 转嫁尾部风险。\n'),
]

# head_core fixtures (2026-11-07 numeric ordinals): (heading title, expected core).
HEAD_CORE_SYNTH = [
    ('1 负债端：钱从哪里来', '负债端：钱从哪里来'),
    ('1 2025年的账', '2025年的账'),
    ('2025年的账', '2025年的账'),
    ('1.1.1 零售定价', '零售定价'),
    ('附录1 出处', '出处'),
    ('附录1.2 口径', '口径'),
    ('一、负债端', '负债端'),
]


# Hazard-list fixtures: (kind, expected hits of that kind, text).  Every kind has
# at least two positives and two negatives; the negatives cover the README's
# "不算" list (而且、否则、并不、这种X、被 Barclays 认为、不得不、列举句、
# 括号内逗号、千分位).
HZ_SYNTH = [
    ('承前省略', 1, '利差走阔了。也说明尾部在变坏。'),
    ('承前省略', 1, '杠杆率没动。但是却没人注意尾部。'),
    ('承前省略', 1, '“还要看发行。”他说。'),
    ('承前省略', 1, '利差走阔了。（数据见图1。）也说明尾部在变坏。'),
    ('承前省略', 0, '利差走阔了。并不说明尾部在变坏。'),
    ('承前省略', 0, '利差走阔了。而且尾部在变坏。'),
    ('承前省略', 0, '就投资级而言，杠杆率没动。'),
    ('承前省略', 0, '利差走阔了。就这样，尾部先变坏。'),
    ('句首代词', 1, '尾部在变坏。这说明利差会走阔。'),
    ('句首代词', 1, '利差走阔，它反映的是违约。'),
    ('句首代词', 1, '这一点很重要。'),
    ('句首代词', 0, '这种走阔只在高收益。'),
    ('句首代词', 0, '其中三分之二是支付违约。此外，回收率创新低。'),
    ('句首代词', 0, '那么利差会怎样走？'),
    # 分句过多: (kind, listed in the text report / hazard_counts, text, items in --json)
    ('分句过多', 1, '利差走阔，违约增加，回收率下降，私募信贷承压，BDC卖贷款，Hyperscalers少发债。', 1),
    ('分句过多', 1, '杠杆率没动，EBITDA增得快，利息成本上升，利润率压缩，净杠杆略降，毛杠杆也降，三家都一样。', 1),
    ('分句过多', 0, '杠杆率没动，EBITDA增得快，利息成本上升，利润率压缩，净杠杆略降。', 1),
    ('分句过多', 0, '利差走阔，违约增加，回收率下降，私募信贷承压。', 1),
    ('分句过多', 0, '第一，利差走阔，第二，违约增加，第三，回收率下降。', 0),
    ('分句过多', 0, '一是利差走阔，二是违约增加，三是回收率下降，四是私募信贷承压。', 0),
    ('分句过多', 0, '三家样本（Barclays，Morgan Stanley，Citi，各自口径不同，都剔除金融）的净杠杆都降了，靠的是EBITDA，利润率也高，债务也在涨。', 1),
    ('分句过多', 0, '发行额1，970亿美元，并购610亿美元，占比31%，比8月增1，120亿美元。', 1),
    ('的≥3', 1, '投资级的发行人的杠杆率的变化不大。'),
    ('的≥3', 1, '我们看的是公开市场的尾部的价格的变化。'),
    ('的≥3', 0, '投资级的利差的变化是最小的。'),
    ('的≥3', 0, '证据有三样：9月投资级的并购融资、高收益的再融资比例、二季度的资本开支。'),
    ('的≥3', 1, '9月的发行里的并购的部分、BBB级发行都在增。'),
    ('的≥3', 0, 'Barclays 的原话是“Debt keeps growing.” 不过我们的样本的数不同。'),
    ('的≥3', 0, '投资级的利差（Barclays 的口径，按市值加权的指数）变化不大。'),
    ('无施事被动', 1, '尾部被认为是风险最集中的地方。'),
    ('无施事被动', 1, '市场普遍预期利差会走阔。'),
    ('无施事被动', 1, '据悉，违约在增加。'),
    ('无施事被动', 0, '尾部被 Barclays 认为是风险最集中的地方。'),
    ('无施事被动', 0, '尾部被投资者普遍认为是风险所在。'),
    ('无施事被动', 0, 'Barclays 认为尾部风险最集中。'),
    ('而则并且', 1, '利差走阔，而利率在降。'),
    ('而则并且', 1, '违约增加；则回收率下降。'),
    ('而则并且', 1, '发行增加，并推高了利差。'),
    ('而则并且', 0, '利差走阔，而且违约增加。'),
    ('而则并且', 0, '否则利差会走阔。'),
    ('而则并且', 0, '发行增加，并不说明加杠杆。'),
    ('而则并且', 0, '利差走阔，从而压低了发行。'),
    ('而则并且', 0, '资金来自自有现金，而不是外部借款。'),
    ('而则并且', 0, '私募信贷的压力不在赎回申请，而在毛申购大减。'),
    ('而则并且', 0, '风险不仅在尾部，而在私募信贷。'),
    ('而则并且', 1, '利差不在高位。而利率在降。'),
    ('而则并且', 0, '利差走阔，而利率也在降。'),
    ('而则并且', 1, '利差走阔，而真正的风险是尾部。'),
    ('而则并且', 0, '与其说是加杠杆，则不如说是再融资。'),
    ('双重否定', 1, '利差走阔不无道理。'),
    ('双重否定', 1, '违约率未必不会上升。'),
    ('双重否定', 1, '我们不能不看尾部。'),
    ('双重否定', 0, '发行人不得不再融资。'),
    ('双重否定', 0, '市场上不乏买家。'),
    ('双重否定', 0, '两家不是不同的样本吗？'),
    ('名词化', 1, '我们对杠杆率进行了分析。'),
    ('名词化', 1, '9月版对尾部的判断要改。'),
    ('名词化', 1, '这一项需要加以修正。'),
    ('名词化', 0, '对冲基金的分析师认为利差会走阔。'),
    ('名词化', 0, '绝对水平的分析意义不大。'),
    ('名词化', 0, '这就要看发行人的判断。'),
    ('名词化', 0, '我们分析了杠杆率。'),
]

# --names fixture: bracketed exceptions, several names in one cell, a quoted
# short form inside brackets, and a forbidden word that is part of a name.
NAMES_TABLE = (
    '## 名字表\n\n'
    '| # | 概念 | 名字（简称） | 第一次出现时的定义 | 先定义的节点 | 不许用 |\n'
    '|---|---|---|---|---|---|\n'
    '| 1 | 净杠杆、毛杠杆 | 净杠杆；毛杠杆 | 定义 | N1 | 净杠杆率、Net leverage |\n'
    '| 2 | 杠杆率 | 杠杆率 | 定义 | N1 | 比率（题目除外）、杠杆（单用作指标时） |\n'
    '| 3 | 尾部 | 尾部 | 定义 | N0 | 尾巴、底部；正文里的“尖”“变尖”（N0 照引除外） |\n'
    '| 4 | 走阔 | 走阔 | 定义 | N0 | 扩大、bp、写成“走宽”的 |\n'
    '| 5 | 低价贷款 | 标价低于 60 美元的贷款（同段后文简称“低价贷款”） | 定义 | N2 | 低价、困境贷款 |\n'
    '| 6 | Hyperscalers | Hyperscalers | 定义 | N0 | 五家、科技巨头 |\n'
    '\n正文从这里开始，不在表里：底部。\n')
NAMES_TERMS = ['净杠杆率', 'Net leverage', '比率', '杠杆', '尾巴', '底部', '变尖', '扩大',
               'bp', '低价', '困境贷款', '五家', '科技巨头']
NAMES_COND = ['比率', '杠杆', '变尖']
# (unconditional hits, conditional hits, text)
NAMES_SYNTH = [
    (2, 0, '净杠杆率降了，Net leverage 也降了。\n'),
    (3, 1, '尾巴变坏，利差扩大 50bp，分布变尖。\n'),
    (0, 1, '## 杠杆没坏\n\n正文。\n'),
    (0, 0, '净杠杆和毛杠杆都降了，杠杆率没动，低价贷款占比升到 4.2%。\n'),
    (0, 0, '利差走宽，尖在尾部，Bigger 不算。\n'),
    (0, 0, '9 月那篇《尾巴变坏，杠杆没动，分布变尖》要改。\n'),
    (2, 0, '这五家的债务增速最高，尾部五家也一样。\n'),  # next to another row's name: reported
    (0, 0, '剔除五家Hyperscalers之后，Hyperscalers 五家的债务增速更高。\n'),
]
CLAUSE_HIST_TEXT = ('利差走阔，违约增加，回收率下降，私募信贷承压。'
                    '杠杆率没动，EBITDA增得快，利息成本上升，利润率压缩，净杠杆略降。'
                    '利差走阔，违约增加，回收率下降，私募信贷承压，BDC卖贷款，Hyperscalers少发债。\n')


def selftest_hazards():
    ok = True
    print('== 隐患清单自检（合成样例：每类正例要抓到、反例要放过；隐患只报不拦）')
    for fx in HZ_SYNTH:
        kind, want, text = fx[:3]
        hz, cnt = find_hazards(classify(text))[:2]
        got = cnt[kind]
        if len(fx) > 3:  # 分句过多: listed (>= 6) and --json (>= 4) counts both checked
            gotj = sum(1 for h in hz if h['kind'] == kind)
            good = got == want and gotj == fx[3]
            ok &= good
            print('  %s 〔%s〕%s 文本列 期望 %d，得到 %d；--json 期望 %d，得到 %d｜%s'
                  % ('通过' if good else '不通过', kind, '正例' if want else '反例',
                     want, got, fx[3], gotj, text))
            continue
        good = got == want
        ok &= good
        print('  %s 〔%s〕%s 期望 %d，得到 %d｜%s' % ('通过' if good else '不通过', kind,
              '正例' if want else '反例', want, got, text))
    hist = find_hazards(classify(CLAUSE_HIST_TEXT))[3]['clause_histogram']
    good = hist == {'4': 1, '5': 1, '6': 1}
    ok &= good
    print('  %s 〔分句过多〕clause_histogram 期望 {4:1, 5:1, 6:1}，得到 %s'
          % ('通过' if good else '不通过', hist))
    names = parse_names(NAMES_TABLE, 'selftest')
    good = (sorted(names['term_list']) == sorted(NAMES_TERMS)
            and sorted(names['conditional_terms']) == sorted(NAMES_COND))
    ok &= good
    print('  %s 〔名字表禁用词〕解析 %d 行，不许用 %s；有条件 %s' % (
        '通过' if good else '不通过', names['rows'], '、'.join(names['term_list']),
        '、'.join(names['conditional_terms'])))
    for want, wantc, text in NAMES_SYNTH:
        hz, cnt, _, ex = find_hazards(classify(text), names)
        got, gotc = cnt['名字表禁用词'], ex['names_conditional_count']
        flags = all(('conditional' in h and 'condition' in h) for h in hz if h['kind'] == '名字表禁用词')
        good = got == want and gotc == wantc and flags
        ok &= good
        print('  %s 〔名字表禁用词〕%s 无条件 期望 %d，得到 %d；有条件 期望 %d，得到 %d｜%s' % (
            '通过' if good else '不通过', '正例' if want or wantc else '反例', want, got, wantc, gotc,
            text.strip().replace('\n', ' ')))
    r = analyze('利差走阔了。也说明尾部在变坏。这说明利差会走阔。\n', 'synthetic')
    n = sum(v for v in r['hazard_counts'].values() if v)
    good = r['exit_code'] == 0 and not r['hard'] and n >= 2
    ok &= good
    print('  %s 隐患 %d 条、硬伤 %d，退出码 %d（隐患不影响退出码）'
          % ('通过' if good else '不通过', n, len(r['hard']), r['exit_code']))
    return ok


def hazard_count_line(r):
    return '隐患清单（只报）：' + '、'.join(
        '%s %s' % (k, '—' if r['hazard_counts'][k] is None else r['hazard_counts'][k])
        for k in HAZARD_KINDS + [k for k in NOTE_KINDS if k in r['hazard_counts']])


def render_semantic_reviews(r):
    """Review candidates, then 重段待处置 and 工作词待处置 (v4.12) each under its own labelled line (v4.7; all stay in
    semantic_reviews)."""
    reviews = [h for h in r['semantic_reviews'] if h['code'] not in (HEAVY_PARA_CODE, WORK_CODE)]
    heavy = [h for h in r['semantic_reviews'] if h['code'] == HEAVY_PARA_CODE]
    work = [h for h in r['semantic_reviews'] if h['code'] == WORK_CODE]
    if r.get('mode') == 'clarity':
        out = ['语义复核候选 %d（H2–H4 字面命中、H7 跨段重复（A 长串重合、B 段首复述）、H9 名词化的看法、H10 超十句段，不据此判错；见 references/clarity-acceptance.md）'
               % len(reviews)]
    else:
        out = ['语义复核候选 %d（H7 跨段重复：A 长串重合、B 段首复述；H10 超十句段；只报不拦；见规则 C23、C08）' % len(reviews)]

    def row(h):
        loc = 'L%d' % h['line'] + ('–L%d' % h['end_line'] if h.get('end_line') else '')
        q = '〔引用块〕' if h.get('quote') else ''
        q += {'table': '〔表格〕', 'appendix': '〔附录〕'}.get(h.get('span'), '')
        return '  %s %s %s%s｜%s' % (h['code'], loc, h['desc'], q, h['text'])
    out += [row(h) for h in reviews]
    out.append('重段待处置 %d（数字串 ≥%d 的段；必须处置：改表格／拆段并重带主语、时期、口径与限定语／核验员签字的不可拆证明；'
               '不改退出码，由落稿或验收席位处置）' % (len(heavy), PARA_NUM_HEAVY))
    out += [row(h) for h in heavy]
    if work:
        out.append('工作词待处置 %d（提纲工作词进了成稿；必须处置：换成名字表的本篇写法，或用白话说清它指什么；'
                   '不改退出码，由落稿或验收席位处置）' % len(work))
        out += [row(h) for h in work]
    return '\n'.join(out)


def render_hazards(r):
    out = ['隐患清单（冷读候选，只报不拦；见 FICCVoice.md V37–V40、references/clarity-acceptance.md）',
           '范围同报数项；名字表禁用词另查标题行；[src:…] 等内部标签先剥掉再查（它们归 H1）。',
           '名字表禁用词另查表格单元格、附录正文与附录标题（v4.9，标〔表格〕〔附录〕）；其余各类只查正文。']
    cnt, nm = r['hazard_counts'], r.get('names')
    kinds = HAZARD_KINDS + [k for k in NOTE_KINDS if k in cnt]
    w = 16
    out.append(pad('类别', w) + '命中')
    for k in kinds:
        v = cnt.get(k)
        if v is not None:
            cell = str(v)
            if k == '分句过多':
                cell += '（≥6 个分句；≥4 的见 --json）'
            elif k == '名字表禁用词':
                cell += '（无条件；有条件的另有 %d，见最后）' % (r.get('names_conditional_count') or 0)
        elif k == '段首信噪比':
            cell = '只在 --clarity 下查'
        elif nm:
            cell = nm['status']
        else:
            cell = '未给提纲，未查'
        out.append(pad(k, w) + cell)
    skipped = (r.get('hazard_skipped') or {}).get(HAZARD_ENUM_KEY, 0)
    if skipped:
        out.append('另有分句≥4 的列举句 %d 句（分句起头是第一／第二／一是／二是／其一），不计入、不列。' % skipped)
    if nm and cnt.get('名字表禁用词') is not None:
        out.append('名字表：%s，%d 行，“不许用”说法 %d 个（其中有条件的 %d 个）；《》书名号里的不报。'
                   % (nm['file'], nm['rows'], len(nm['terms']), len(nm.get('conditional_terms') or [])))
    for k in kinds:
        items = [h for h in r['hazards'] if h['kind'] == k and not h.get('conditional')
                 and not (k == '分句过多' and h['clauses'] < HZ_CLAUSE_LIST_MIN)]
        if not items:
            continue
        out.append('')
        out.append('%s %d 条：%s' % (k, len(items), HAZARD_NOTES[k]))
        for h in items[:HAZARD_LIST_MAX]:
            q = '〔引用块〕' if h['quote'] else ''
            q += {'table': '〔表格〕', 'appendix': '〔附录〕'}.get(h.get('span'), '')
            tail = '｜' + h['note'] if h['note'] != HAZARD_NOTES[k] else ''
            out.append('  L%d 〔%s〕%s %s%s' % (h['line'], k, q, h['text'], tail))
        if len(items) > HAZARD_LIST_MAX:
            out.append('  另有 %d 条，--json 全列' % (len(items) - HAZARD_LIST_MAX))
    cond = [h for h in r['hazards'] if h.get('conditional')]
    if cond:
        out.append('')
        out.append('有条件的禁用词（按表里限定人工判）%d 条：表里给这个说法加了括号限定，命中不一定违规' % len(cond))
        for h in cond[:HAZARD_COND_MAX]:
            q = '〔引用块〕' if h['quote'] else ''
            q += {'table': '〔表格〕', 'appendix': '〔附录〕'}.get(h.get('span'), '')
            out.append('  L%d 〔名字表禁用词·有条件〕%s %s｜%s' % (h['line'], q, h['text'], h['note']))
        if len(cond) > HAZARD_COND_MAX:
            out.append('  另有 %d 条，--json 全列' % (len(cond) - HAZARD_COND_MAX))
    return '\n'.join(out)


def selftest_clarity():
    print('== 清晰模式自检（有效表达不硬拦；真正的路线图仍须复核）')
    cases = [
        ('因果步骤', 'H2', '假设利率上升，首先融资成本增加，其次企业缩减投资，最后产能扩张放缓。'),
        ('完整因果列表', 'H3', '- 利率上升，因此融资成本增加。\n'
                           '- 融资成本增加，因此企业缩减投资。\n'
                           '- 企业缩减投资，因此产能扩张放缓。\n'),
        ('具体冒号标题', 'H4', '## 固定利率：利息不会改变\n\n正文。\n\n'
                           '## 浮动利率：利息随市场变\n\n正文。\n'),
        ('实际路线图', 'H2', '本文将从三个方面讨论美元流动性。'),
    ]
    ok = True
    for label, code, text in cases:
        default = analyze(text, label)
        r = analyze(text, label, clarity=True)
        good = (default['exit_code'] == 1
                and {h['code'] for h in default['hard']} == {code}
                and r['exit_code'] == 0 and not r['hard']
                and r['semantic_reviews'] == default['hard']
                and r['metrics'] == default['metrics']
                and [h for h in r['hazards'] if h['kind'] != '段首信噪比'] == default['hazards']
                and default['semantic_reviews'] == []
                and code in render_semantic_reviews(r))
        ok &= good
        print('  %s %s：默认退出码 %d；清晰模式退出码 %d、候选 %s'
              % ('通过' if good else '不通过', label, default['exit_code'], r['exit_code'],
                 [h['code'] for h in r['semantic_reviews']]))
    r = analyze('这不是需求回升，而是供应收缩。价格——仍在上涨。' * 3,
                '风格清理', clarity=True)
    flags = {m['key'] for m in r['metrics'] if m['over_p90']}
    good = ({'bushi', 'dash'} <= flags and r['exit_code'] == 0
            and '按references/clarity-acceptance.md交稿前处理' in render(r, hazards=False))
    ok &= good
    print('  %s 两项风格清理保留“！”提示，退出码仍为 %d；不作为清晰度证明'
          % ('通过' if good else '不通过', r['exit_code']))
    return ok


# H7 fixtures.  Trigger A: a 22-character run (>= H7_MIN_RUN counted characters)
# and its first 19 characters; the characters around the run differ in the two
# paragraphs (是/示 before, 。/， after), so the shared run is exactly the fixture
# string.  Trigger B: a thesis paragraph from the wave-4 trial 甲 (1012CNBondSep,
# L5) whose sentences three later openings copy almost word for word; the same
# thesis with three paraphrased openings (every ratio < 0.6); and the 乙 pattern,
# two later openings echoing one clause each (below H7_ECHO_GROUP).
H7_RUN22 = '离岸美元融资成本在九月中旬持续抬升了十个基点'
H7_LEAD = '9月的债市把8月的样子又走了一遍，只是走得更偏。\n\n'
H7_THESIS = ('钱挤到了超长端，10年期却几乎没动。那么它为什么下不去？基本面不再一边倒地帮多头，央行没动，'
             '市场也没在等降息，所以10年期贴在了资金价格上。而且资金价格自己也没往下走。\n\n')
H7_SYNTH = [
    ('A', '两段共享 22 字', 1, '我们的判断是%s。所以要减仓。\n\n数据显示%s，这与上月相反。\n' % (H7_RUN22, H7_RUN22)),
    ('A', '两段共享 19 字', 0, '我们的判断是%s。所以要减仓。\n\n数据显示%s，这与上月相反。\n'
     % (H7_RUN22[:19], H7_RUN22[:19])),
    ('A', '同样 22 字在表格行和清单行', 0, '| 项目 | %s |\n|---|---|\n\n- %s。\n\n数据显示%s，这与上月相反。\n'
     % (H7_RUN22, H7_RUN22, H7_RUN22)),
    ('B', '主旨段预告三个段首（甲 L5 式）', 3, H7_LEAD + H7_THESIS
     + '基本面已经不再一边倒地帮多头。贷款这一半没有好起来。\n\n'
     + '所以10年期就贴在了资金价格上：它离政策利率只剩28个bp。\n\n'
     + '而且这个资金价格自己也没往下走。资金一直很平稳。\n'),
    ('B', '三个段首都是改写，相似度都低于 0.6', 0, H7_LEAD + H7_THESIS
     + '贷款和价格两头拉扯，多头的底气只剩一半。\n\n'
     + '政策利率离10年期太近，买长债几乎没有利差可赚。\n\n'
     + '回购和存单利率整月平平，没有给长端让出空间。\n'),
    ('B', '只有两个段首各复述一句（乙 L5 式，不到 H7_ECHO_GROUP）', 0, H7_LEAD
     + '钱挤到超长端的同一个月，10年期却下不去。原因是降息没有动静，10年期就贴在了资金价格上，资金利率又没有往下走。\n\n'
     + '所以，10年期就贴在了资金价格上。10年期离政策利率只剩28个bp。\n\n'
     + '更要紧的是，资金利率自己也没有往下走。资金倒是一直很平稳。\n'),
]


def selftest_h7(clarity=False):
    global H7_ECHO_RATIO
    print('== H7 跨段重复自检（A 长串重合、B 段首复述；只进语义复核候选，不计硬伤、不改退出码）')
    ok = len(H7_RUN22) == 22
    for trig, label, want, text in H7_SYNTH:
        r = analyze(text, 'synthetic', clarity=clarity)
        h7 = [h for h in r['semantic_reviews'] if h['code'] == 'H7']
        good = (len(h7) == want and all(h['trigger'] == trig for h in h7) and not r['hard']
                and r['exit_code'] == 0 and not any(h['code'] == 'H7' for h in r['hard']))
        extra = ''
        if trig == 'A' and want and good:
            good = (h7[0]['length'] == 22 and (h7[0]['line'], h7[0]['pair_line']) == (1, 3)
                    and 'H7' in render(r, hazards=False))
            extra = '（%d 字，L%d 与 L%d）' % (h7[0]['length'], h7[0]['line'], h7[0]['pair_line'])
        if trig == 'B' and want and good:
            good = ([(h['line'], h['pair_line']) for h in h7] == [(3, 5), (3, 7), (3, 9)]
                    and all(h['contained'] or h['ratio'] >= H7_ECHO_RATIO for h in h7))
            extra = '（L3 被 %s 复述，相似度 %s）' % ('、'.join('L%d' % h['pair_line'] for h in h7),
                                               '、'.join('%.2f' % h['ratio'] for h in h7))
        if trig == 'B' and not want and label.startswith('三个段首'):
            keep = H7_ECHO_RATIO
            H7_ECHO_RATIO = 0.0   # every pair "matches": read the best ratio of each pair
            try:
                ratios = [v[0] for v in h7_echoes(h7_paragraphs(classify(text))).values()]
            finally:
                H7_ECHO_RATIO = keep
            good &= bool(ratios) and max(ratios) < 0.6
            extra = '（最高相似度 %.2f）' % max(ratios or [0])
        ok &= good
        print('  %s 〔%s〕%s：期望 H7 %d 条，得到 %d 条%s；硬伤 %d，退出码 %d' % (
            '通过' if good else '不通过', trig, label, want, len(h7), extra, len(r['hard']), r['exit_code']))
    return ok


# H9 fixture (synthetic sample, same as h9.md in the author's task directory): L3 prose
# with 读法 and 解读, L5 a list row with 推断加强, L7 读法 inside inline code, L9-L11
# a table whose cells carry 视角, 框架 and 让步.  Only the three L3/L5 hits count.
# v4.5: L13 is a prose line with the three words removed on 2026-10-24 (框架,
# 让步, 的分量) in their ordinary senses; it must give no H9 hit.
H9_NEG = '融资框架谈妥后，优先档在条款上让步，Oracle的分量还在涨。'
H9_SYNTH = ('# 测试\n\n三种读法并存，市场的解读在变。\n\n- 清单行：这个推断加强了。\n\n'
            '行内代码 `读法` 不算。\n\n| 表格 | 视角 |\n|---|---|\n| 框架 | 让步 |\n\n' + H9_NEG + '\n')
H9_WANT = [(3, '读法'), (3, '解读'), (5, '推断加强')]
H9_NEG_LINE = 13


def selftest_h10_snr():
    print('== H10 超十句提示、重段待处置与段首信噪比自检（v4.7）')
    ok = True
    text = ('## 一、标题\n\n据Dell截至2026年7月31日的10-Q季报，DFS单季新发放融资由$2.4bn升至$7.5bn。第二句。\n\n'
            '本节将先拆解三条合同链。第二句。\n\n利差走阔到416bp（11月9日）（见图3）。第二句。\n\n'
            '现金只够覆盖0.83季。短于Dell。\n\n单句段，含1、2、3、4、5五个数。\n')
    r = analyze(text, 'synthetic', clarity=True)
    snr = [h for h in r['hazards'] if h['kind'] == '段首信噪比']
    good = [h['line'] for h in snr] == [3, 5, 7] and r['hazard_counts']['段首信噪比'] == 3 and not r['hard']
    ok &= good
    print('  %s 段首信噪比：材料出处起句（开头段）、路线图起句、两处括注各 1，判断先出的段与单句段放过；得到 %s'
          % ('通过' if good else '不通过', [(h['line'], h['hit']) for h in snr]))
    r0 = analyze(text, 'synthetic')
    good = r0['hazard_counts']['段首信噪比'] is None and not [h for h in r0['hazards'] if h['kind'] == '段首信噪比']
    ok &= good
    print('  %s 默认模式不查段首信噪比' % ('通过' if good else '不通过'))
    long = '。'.join('第%d句有%d个数' % (i, i) for i in range(1, 12)) + '。\n'
    r = analyze(long + '\n' + '短段。\n', 'synthetic', clarity=True, max_para_cjk=20)
    p = r['paragraphs']
    rd = analyze(long + '\n' + '短段。\n', 'synthetic')
    good = (r['exit_code'] == 0 and not r['hard'] and p[0]['sentences'] == 11
            and p[0]['number_strings'] == 22 and p[0]['over_10_sentences'] and not p[1]['over_10_sentences']
            and p[0]['over_cjk_cap'] and not p[1]['over_cjk_cap']
            and sorted(h['code'] for h in r['semantic_reviews']) == ['C08-cjk', 'H10']
            and rd['exit_code'] == 0 and not rd['hard'] and [h['code'] for h in rd['semantic_reviews']] == ['H10']
            and 'H10' in render_semantic_reviews(rd))
    ok &= good
    print('  %s H10 十一句段只进复核提示（默认与 --clarity 都不是硬伤，退出码 0），段落统计 11 句 22 串，'
          '--max-para-cjk 20 只进复核候选' % ('通过' if good else '不通过'))
    dense = '，'.join('%d' % i for i in range(30)) + '。第二句。\n'
    light = '，'.join('%d' % i for i in range(29)) + '。第二句。\n'
    good = True
    for clar in (False, True):
        r = analyze(dense, 'synthetic', clarity=clar)
        heavy = [h for h in r['semantic_reviews'] if h['code'] == HEAVY_PARA_CODE]
        txt = render(r, hazards=False).split('\n')
        lab = [i for i, ln in enumerate(txt) if ln.startswith('重段待处置 1（')]
        good &= (r['paragraphs'][0]['over_30_numbers'] and r['paragraphs'][0]['number_strings'] == 30
                 and r['exit_code'] == 0 and not r['hard'] and len(heavy) == 1
                 and heavy[0]['number_strings'] == 30 and heavy[0]['line'] == 1
                 and r['paragraph_summary']['over_30_numbers'] == 1
                 and len(lab) == 1 and txt[lab[0] + 1].startswith('  %s L1 ' % HEAVY_PARA_CODE))
        rl = analyze(light, 'synthetic', clarity=clar)
        good &= (not rl['paragraphs'][0]['over_30_numbers']
                 and not [h for h in rl['semantic_reviews'] if h['code'] == HEAVY_PARA_CODE]
                 and '重段待处置 0（' in render_semantic_reviews(rl))
    ok &= good
    print('  %s 单段 30 个数字串进 semantic_reviews（%s，默认与 --clarity 都有，文本另列标签行），不改退出码；29 串不报'
          % ('通过' if good else '不通过', HEAVY_PARA_CODE))
    quoted = ('第一句。第二句。声明原文写道：“甲。乙。丙。丁。戊。”第四句。第五句。\n')
    r = analyze(quoted, 'synthetic', clarity=True)
    p = r['paragraphs']
    many = '。'.join('第%d句' % i for i in range(1, 8)) + '。他说：“甲。乙。丙。”第九句。第十句。第十一句。\n'
    r2 = analyze(many, 'synthetic', clarity=True)
    good = (p[0]['sentences'] == 5 and not r['hard'] and not r['semantic_reviews']
            and r2['paragraphs'][0]['sentences'] == 11 and not r2['hard']
            and [h['code'] for h in r2['semantic_reviews']] == ['H10'])
    ok &= good
    print('  %s 引号内整段直接引语算一句（五句段含五个句号的引语，计 5 不计 9，无 H10）；引语外仍超十句照样报 H10 提示'
          % ('通过' if good else '不通过'))
    return ok


def selftest_h9():
    print('== H9 名词化的看法自检（只在 --clarity 下算；只进语义复核候选，不计硬伤、不改退出码）')
    r = analyze(H9_SYNTH, 'synthetic', clarity=True)
    d = analyze(H9_SYNTH, 'synthetic')
    got = [(h['line'], h['hit']) for h in r['semantic_reviews'] if h['code'] == 'H9']
    skipped = not any(h['code'] == 'H9' and 7 <= h['line'] < H9_NEG_LINE
                      for h in r['semantic_reviews'])
    neg_lines = H9_SYNTH.split('\n')
    neg_ok = (neg_lines[H9_NEG_LINE - 1] == H9_NEG
              and all(w in H9_NEG for w in ('框架', '让步', '的分量'))
              and not any(h['code'] == 'H9' and h['line'] == H9_NEG_LINE
                          for h in r['semantic_reviews']))
    default_h9 = [h for h in d['semantic_reviews'] + d['hard'] if h['code'] == 'H9']
    good = (got == H9_WANT and skipped and neg_ok
            and not r['hard'] and r['exit_code'] == 0
            and not any(h['code'] == 'H9' for h in r['hard'])
            and 'H9' in render_semantic_reviews(r)
            and not default_h9 and d['exit_code'] == 0)
    print('  %s 清晰模式 H9 %d 条（%s）；行内代码 L7、表格行 L9–L11 %s；'
          'L%d 平常用法（框架、让步、的分量，10-24 移出）%s；默认模式 H9 %d 条；'
          '硬伤 %d，退出码 %d／%d' % (
              '通过' if good else '不通过', len(got), '、'.join('L%d %s' % g for g in got),
              '不报' if skipped else '误报', H9_NEG_LINE, '不报' if neg_ok else '误报',
              len(default_h9), len(r['hard']), r['exit_code'], d['exit_code']))
    return good


# Density positions fixture (v4.5): L3 one 不是……而是, L5 a paragraph whose last
# sentence is a 段末升华.  Counts stay 1 each, no flag (< FLAG_MIN_COUNT), exit 0.
DENSITY_SYNTH = ('# 测试\n\n利率上行的原因不是需求回升，而是供应收缩。\n\n'
                 '融资成本一路走高，企业只好推迟投资。这就是本轮放缓的根源。\n')
DENSITY_WANT = {'bushi': [3], 'coda': [5]}


def selftest_density(clarity=False):
    print('== 密度行位置自检（不是……而是、段末升华逐条列行号与原句；只报，不改计数、“！”和退出码）')
    r = analyze(DENSITY_SYNTH, 'synthetic', clarity=clarity)
    text = render(r, hazards=False).split('\n')
    js = json.loads(json.dumps(r, ensure_ascii=False))
    counts = dict((m['key'], m['count']) for m in r['metrics'])
    good = (counts['bushi'] == 1 and counts['coda'] == 1 and r['exit_code'] == 0
            and r['over_p90_count'] == 0)
    for key, label in (('bushi', '不是……而是'), ('coda', '段末升华')):
        want = DENSITY_WANT[key]
        got = [h['line'] for h in js.get('density_hits', {}).get(key, [])]
        rows = [i for i, ln in enumerate(text) if ln.startswith(label)]
        under = text[rows[0] + 1:rows[0] + 1 + len(want)] if rows else []
        ok = (got == want and len(rows) == 1
              and all(ln.startswith('    L%d: ' % n) for ln, n in zip(under, want))
              and len(under) == len(want)
              and all(len(h['quote']) <= DENSITY_QUOTE_MAX for h in js['density_hits'][key]))
        good &= ok
        print('  %s %s：JSON 行号 %s；文本行下 %s' % ('通过' if ok else '不通过', label, got,
                                              '｜'.join(ln.strip() for ln in under) or '无'))
    print('  %s 计数 不是……而是 %d、段末升华 %d，高于 90 分位 %d 项，退出码 %d'
          % ('通过' if good else '不通过', counts['bushi'], counts['coda'],
             r['over_p90_count'], r['exit_code']))
    return good


# v4.9 fixtures: a body with one table, an appendix with prose and a table.  SPAN_BODY never changes the body
# findings; H1 in a cell or in appendix prose is hard; a ； in a cell or in the appendix stays outside H6; the
# name-table ban reads cells, appendix prose and appendix headings; 附录回指核数 lists the figure the appendix lacks
# and never the ones it holds (single figure, range ends, thousands comma, 至 for a dash, trailing .0).
SPAN_NAMES = '| # | 名字 | 不许用 |\n|---|---|---|\n| 1 | 超大云厂 | 巨头 |\n'
SPAN_BODY = ('# 标题\n\n美元融资成本在九月抬升，推算见附录1。我们估计直接回流约$14.5bn、约占收入3.4%，区间$20–23bn，'
             '推算见附录1。市值以$3,634bn为分母，冲击约−10%至−25%（见附录1）。上沿$31.0bn见附录1。'
             '另一处约$7bn见附录9。\n\n'
             '| 项目 | 说明 |\n|---|---|\n| 巨头 | 走阔；利率下行，估计见附录1：约$99bn |\n\n')
SPAN_APPX = ('## 附录1 推算链\n\n直接回流$14.5bn，2028财年$20–23bn，分母$3634bn，冲击−10%至−25%，上沿$31bn。'
             '巨头的说法不用；附录里的分号不算。\n\n| 估计项 | 值 |\n|---|---|\n| 回流 | $14.5bn |\n\n'
             '## 附录2 巨头一览\n\n本附录不含数。见附录1的$14.5bn与$5bn。\n')

# (figure in the body, text of 附录1, the figures reported missing)
SIGN_CASES = (
    ('2%', '−2%', ['2%']), ('−2%', '2%', ['−2%']), ('$5bn', '−$5bn', ['$5bn']), ('−$5bn', '$5bn', ['−$5bn']),
    ('10%至25%', '−10%至−25%', ['10%至25%']), ('-2%', '0–2%', ['-2%']), ('−0%', '0–2%', ['−0%']),
    ('−2%', '-2%', []), ('－2%', '−2%', []), ('–2%', '‑2%', []), ('−$5.0bn', '$−5bn', []), ('−US$5bn', '-$5bn', []),
    ('−10%至−25%', '−10%，或−25%', []), ('−25%', '−10%-−25%', []), ('-2%至3%', '−2%～3%', []),
    ('2%', '0–2%', []), ('2%', '0-2%', []), ('3−5%', '3%至5%', []), ('3 – 5%', '3-5%', []), ('$20−23bn', '$20bn–$23bn', []),
    ('8%', '5bps-8%', []), ('12%', '10倍–12%', []), ('$8bn', '5bn-$8bn', []), ('$10bn −2%', '$10bn，−2%', []),
    ('$10bn -2%', '$10bn，2%', ['-2%']),
)


def selftest_skeleton():
    print('== v4.10 骨架与注解线索自检（只在 --clarity 下出，只报不拦）')
    text = ('# 题\n\n导语第一句。第二句。\n\n## 1 甲\n\n甲段首句，答甲。后一句。\n\n【图片占位】\n\n图1 甲的读数\n\n口径：合并。来源：年报。\n\n'
            '图1显示甲在涨。再一句。\n\n| a | b |\n|---|---|\n\n```\n代码。\n```\n\n### 1.1 乙\n\n乙段首句。\n\n补充：另一口径。\n\n## 2 丙\n\n')
    r = analyze(text, 'skeleton', clarity=True)
    d = analyze(text, 'skeleton')
    got = [(s['title'], s['depth'], [p['first'] for p in s['paragraphs']]) for s in r['skeleton']]
    good = got == [('导语', 0, ['导语第一句。']), ('1 甲', 0, ['甲段首句，答甲。', '图1显示甲在涨。']), ('1.1 乙', 1, ['乙段首句。']),
                   ('2 丙', 0, [])] and '  1 甲（2 段）' in render(r)
    good &= 'skeleton' not in d and '骨架' not in render(d) and r['exit_code'] == d['exit_code'] == 0
    print('  %s 骨架：标题分层、段首句与段数；图表题、口径、占位、表格、代码不算段；默认模式没有' % ('通过' if good else '不通过'))
    ok = good
    long_ = '长' * 31
    cases = [('定义句', 1, '这里的“净供给”指扣掉到期之后的部分。'), ('定义句', 1, '把发行减去到期，就是净供给。'),
             ('定义句', 0, '净供给（发行减去到期）在涨。'), ('括注过长过密', 1, '供给在涨（%s）。' % long_),
             ('括注过长过密', 0, '供给在涨（%s）。' % long_[1:]), ('括注过长过密', 1, '甲（一）、乙（二）、丙（三）都在涨。'),
             ('括注过长过密', 0, '甲（一）、乙（二）都在涨。'), ('括注过长过密', 0, '口径：甲（一）、乙（二）、丙（三）。'),
             # v4.10.1: V27 sources and pointers are not counted, glosses beside them are; a long one still is
             ('括注过长过密', 0, '甲在涨（据HSBC，11月23日）。乙在涨（Meta 10-Q，2026-09-30）。丙在涨（2026-11-23申报）。丁也是（见1.1）。'),
             ('括注过长过密', 0, '甲在涨（见第3章）、乙（一）、丙（二）、丁在涨（原文第4页）。'),
             ('括注过长过密', 1, '甲在涨（据HSBC，11月23日）、乙（一）、丙（二）、丁（三）。'),
             ('括注过长过密', 1, '甲（数据中心）、乙（商业票据）、丙（锚定美元）都在涨。'),
             # v4.10.2: the whole bracket is the source or pointer; a condition holding a date is a note
             ('括注过长过密', 0, '甲在涨（HSBC，2026/11/23）。乙在涨（HSBC，2026-11-23）。丙在涨（HSBC，11月23日）。'),
             ('括注过长过密', 0, '甲在涨（见附录A）。乙在涨（见上文）。丙在涨（参见图一）。'),
             ('括注过长过密', 0, '甲在涨（据年报）。乙在涨（SEC申报）。丙在涨（年报原文）。丁在涨（Citi，11月20日、HSBC，11月23日）。'),
             ('括注过长过密', 1, '甲（仅含11月23日之后到期债券）、乙（仅含11月24日之后到期债券）、丙（仅含11月25日之后到期债券）都在涨。'),
             ('括注过长过密', 1, '甲（截至9月30日）、乙（截至6月30日）、丙（截至2026-03-31）都在涨。'),
             ('括注过长过密', 1, '供给在涨（据HSBC，%s）。' % long_),
             ('括注过长过密', 1, '甲（据%s）、乙（据%s）、丙（据%s）都在涨。' % ((long_[:21],) * 3))]
    for kind, want, s in cases:
        c, p = analyze(s, 'x', clarity=True), analyze(s, 'x')
        good = (c['hazard_counts'][kind] == want and kind not in p['hazard_counts'] and c['exit_code'] == 0
                and not any(h['kind'] == kind for h in p['hazards']))
        ok &= good
        print('  %s 〔%s〕期望 %d，得到 %d｜%s' % ('通过' if good else '不通过', kind, want, c['hazard_counts'][kind], s[:40]))
    return ok


def selftest_spans():
    print('== v4.9 表格与附录自检（H1 与名字表照查表格、附录；其余项不查并写明；附录回指核数只报）')
    names = parse_names(SPAN_NAMES, 'outline.md')
    ok = True
    base = analyze(SPAN_BODY, 'body', clarity=True)
    full = analyze(SPAN_BODY + SPAN_APPX, 'full', clarity=True, names=names)
    body_only = [h for h in full['hard'] if not h.get('span')]
    good = (body_only == base['hard'] and full['semantic_reviews'] == base['semantic_reviews']
            and full['metrics'] == base['metrics'] and full['exit_code'] == 0
            and not any(h['code'] == 'H6' for h in full['hard']))
    ok &= good
    print('  %s 正文结论不变、表格与附录的分号不进 H6：硬伤 %s' % ('通过' if good else '不通过',
                                                   [h['code'] for h in full['hard']] or '无'))
    sp = full['scope_spans']
    line = render_scope_line(full)
    good = (sp['tables'] == 2 and sp['tables_body'] == 1 and sp['tables_appendix'] == 1
            and [x['title'] for x in sp['appendix_sections']] == ['附录1 推算链', '附录2 巨头一览']
            and '表格 2 张' in line and '附录1 推算链' in line and 'H6' in line and line in render(full))
    ok &= good
    print('  %s 跳过范围写明：%s' % ('通过' if good else '不通过', snippet(line, 50)))
    ban = [(h['line'], h.get('span')) for h in full['hazards'] if h['kind'] == '名字表禁用词']
    want = [(7, 'table'), (11, 'appendix'), (17, 'appendix')]
    good = ban == want and full['hazard_counts']['名字表禁用词'] == 3
    ok &= good
    print('  %s 名字表禁用词读表格单元格、附录正文与附录标题：%s（期望 %s）' % ('通过' if good else '不通过', ban, want))
    for label, extra in (('附录表格单元格', '| 来源 | 〔notes.md〕 |\n|---|---|\n'), ('附录正文', '数据见〔L120〕。\n')):
        r = analyze(SPAN_BODY + SPAN_APPX + '\n' + extra, label, clarity=True)
        d = analyze(SPAN_BODY + SPAN_APPX + '\n' + extra, label)
        hit = [h for h in r['hard'] if h['code'] == 'H1']
        good = (len(hit) == 1 and hit[0]['span'] == ('table' if '|' in extra else 'appendix')
                and r['exit_code'] == 1 and d['exit_code'] == 1 and '〔%s〕' % ('表格' if '|' in extra else '附录')
                in render(r))
        ok &= good
        print('  %s %s里的内部标签是 H1 硬伤（两种模式退出码 %d/%d）' % ('通过' if good else '不通过', label,
                                                         d['exit_code'], r['exit_code']))
    ar = full['appendix_refs']
    got = [(h['line'], h['appendices'], h['missing'], h['absent_appendices']) for h in ar['items']]
    want = [(3, [1], ['3.4%'], []), (3, [9], ['$7bn'], [9]), (7, [1], ['$99bn'], []), (19, [1], ['$5bn'], [])]
    good = (got == want and ar['pointer_sentences'] == 7 and ar['missing'] == 4 and full['exit_code'] == 0
            and '未见 3.4%' in render(full) and '文中没有附录9' in render(full))
    ok &= good
    print('  %s 附录回指核数：%s（期望 %s），退出码 %d' % ('通过' if good else '不通过', got, want, full['exit_code']))
    # a leading minus is part of the figure, in any of its forms; a dash between two figures is a range mark
    bad, n_fig = [], 0
    for body, appx, want in SIGN_CASES:
        r = analyze('# 标题\n\n变动为%s，见附录1。\n\n## 附录1 推算\n\n变动为%s。\n' % (body, appx), 'sign', clarity=True)
        got = [f for h in r['appendix_refs']['items'] for f in h['missing']]
        n_fig += r['appendix_refs']['figures']
        if got != want or r['exit_code'] != 0:
            bad.append((body, appx, got, want, r['exit_code']))
    good = not bad and n_fig >= len(SIGN_CASES)
    ok &= good
    print('  %s 附录回指核数的负号与区间号：%d 例%s' % ('通过' if good else '不通过', len(SIGN_CASES),
                                            '' if good else '，不符 %s（读到 %d 个数）' % (bad, n_fig)))
    plain = analyze('一句话。\n', 'plain', clarity=True)
    good = (render_scope_line(plain) == '表格与附录：无表格、无附录。' and render_appendix_refs(plain) == ''
            and plain['exit_code'] == 0)
    ok &= good
    print('  %s 无表格、无附录时只留一行：%s' % ('通过' if good else '不通过', render_scope_line(plain)))
    return ok


WORK_HITS = [('根判断及第一、三层主判断把握度均为中等。', ['根判断', '主判断']),
             ('出现一笔，开篇第二问就要改答。', ['开篇第二问']), ('门槛见问题卡，写全处在第二章。', ['问题卡', '写全处']),
             ('这个数回指上一节，余下的入表。', ['回指']), ('按段行写，限栏只到摘要层。', ['段行', '限栏', '摘要层']),
             ('旧稿读到的是九月末状态。', ['旧稿']), ('将其作为主判断，后文逐项展开。', ['主判断']),
             ('这一比例回指责任划分一节。', ['回指']), ('此项列为主判断。', ['主判断'])]
WORK_PASS = ['银行自主判断是否续作。', '这一阶段行情由利差带动。', '问题卡在交付日。', '股东保留表决权。',
             '撤回指令之后，收回指引区间。', 'Dell经并表SPE留表，留表放贷的贷款滞留表内。', '银团在留表与折价出让之间。', '两国来回指责。', '谈判问题卡壳。', '压根判断不了。', '这一段行文很短。', '开篇提出三个问题。']
WORK_NAMES = ('| 名字 | 指代与口径 | 本篇写法 | 不许用 |\n|---|---|---|---|\n'
              '| 主判断 | 全篇的主判断（本篇写法，面向读者） | 主判断 | 核心判断 |\n')


def selftest_work_words():
    """v4.11 (FICCVoice upgrade P4), v4.12 (user ruling 2026-12-05): the outline working words are 工作词待处置 review
    rows in prose and in table cells, each named once, never hard and never the exit code, in both modes; near-misses
    pass; a word the name table publishes (本篇写法) or --exempt names passes, the others still surface; a 【S12】 label
    on the same line stays hard H1."""
    print('== v4.12 提纲工作词（工作词待处置，只列不拦：根判断 主判断 开篇第N问 问题卡 写全处 回指 段行 限栏 摘要层 旧稿）')
    ok = True

    def words(r):
        return [w for h in r['semantic_reviews'] if h['code'] == WORK_CODE for w in h['words']]
    for s, want in WORK_HITS:
        for clarity in (True, False):
            r = analyze('# 题目\n\n' + s + '\n', 'work', clarity=clarity)
            got = words(r)
            good = (got == want and r['exit_code'] == 0 and not any(h['code'] == 'H1' for h in r['hard'])
                    and WORK_CODE in render_semantic_reviews(r))
            ok &= good
            if clarity:
                print('  %s 列出 %s（期望 %s，两档都不改退出码）｜%s' % ('通过' if good else '不通过', got, want, s))
    for s in WORK_PASS:
        r = analyze('# 题目\n\n' + s + '\n', 'work', clarity=True)
        good = not words(r) and not any(h['code'] == 'H1' for h in r['hard']) and r['exit_code'] == 0
        ok &= good
        print('  %s 放过｜%s' % ('通过' if good else '不通过', s))
    t = '# 题目\n\n主判断是钱没有停。根判断另说。\n\n| 项 | 读数 |\n|---|---|\n| 旧稿 | 九月末 |\n'
    r0 = analyze(t, 'work', clarity=True)
    r1 = analyze(t, 'work', clarity=True, outline_text=WORK_NAMES, exempt=['旧稿'])
    w0 = sorted((h['line'], h.get('span') or '', '、'.join(h['words'])) for h in r0['semantic_reviews']
                if h['code'] == WORK_CODE)
    w1 = sorted((h['line'], h.get('span') or '', '、'.join(h['words'])) for h in r1['semantic_reviews']
                if h['code'] == WORK_CODE)
    good = (w0 == [(3, '', '主判断、根判断'), (7, 'table', '旧稿')] and w1 == [(3, '', '根判断')]
            and r0['exit_code'] == 0 and r1['exit_code'] == 0)
    ok &= good
    print('  %s 名字表本篇写法“主判断”与 --exempt 旧稿放过，根判断照列：无豁免 %s，有豁免 %s'
          % ('通过' if good else '不通过', w0, w1))
    r2 = analyze('# 题目\n\n根判断写进了正文【S12】。\n', 'work', clarity=True)
    h1 = [h['desc'] for h in r2['hard'] if h['code'] == 'H1']
    good = (r2['exit_code'] == 1 and len(h1) == 1 and '【S12' in h1[0] and '根判断' not in h1[0]
            and words(r2) == ['根判断'])
    ok &= good
    print('  %s 同一行：【S12】仍是 H1 硬伤（退出码 1），根判断只进工作词待处置：H1 %s，复核 %s'
          % ('通过' if good else '不通过', h1, words(r2)))
    rendered = render(r0)
    good = ('工作词待处置 2（' in rendered and '工作词待处置 L7 表格单元格出现提纲工作词：旧稿〔表格〕' in rendered
            and '；工作词待处置 2 行（必须处置，不改退出码）' in rendered)
    ok &= good
    print('  %s 文本报告：工作词待处置另列一行标签、表格行带〔表格〕，结论行计数' % ('通过' if good else '不通过'))
    return ok


def selftest_patch_readability():
    results = []
    def check(name, cond):
        results.append(bool(cond))
        print('  %s patch-check: %s' % ('通过' if cond else '不通过', name))
    def delta(b, a, **kw):
        return compare_readability(b, a, **kw)
    def codes(b, a, **kw):
        return {e['code'] for e in delta(b, a, **kw)['events']}
    host = '融资约束趋紧'
    def par(s, delimiters='（）'):
        return host + delimiters[0] + s + delimiters[1] + '。'
    check('19 non-ws below locator', 'P-PAREN-LENGTH' not in codes(host + '。', par('中' * 19)))
    check('20 non-ws reaches locator', 'P-PAREN-LENGTH' in codes(host + '。', par('中' * 20)))
    for delimiters in ('（）', '()'):
        check('ASCII/full-width >200 and mixed text ' + delimiters,
              'P-PAREN-LENGTH' in codes(host + '。', par('条件 IMF ' + 'x' * 205, delimiters)))
    span = parenthetical_spans('甲（中(a) 文）乙(x（中）y)')[0]
    check('outermost nested lengths', span['raw_length'] == 6 and span['non_ws_length'] == 5 and span['cjk_length'] == 2)
    frozen = '我们由J.P. Morgan 7月报告两张表推算，原文没给这一比例'
    sp = parenthetical_spans(par(frozen))[0]
    check('frozen L122: raw33/non-ws31/CJK19', (sp['raw_length'], sp['non_ws_length'], sp['cjk_length']) == (33, 31, 19)
          and 'P-PAREN-LENGTH' in codes(host + '。', par(frozen)))
    check('IMF citation exemption', 'P-PAREN-LENGTH' not in codes(host + '。', par('International Monetary Fund, 2026-12-07', '()')))
    for value in ('两组样本覆盖的市场存在差异，2026-12-07', '据J.P. Morgan预测债券收益率将继续下降',
                  '含境外子公司与联营企业的合并年报，2026-12-07',
                  '除新发行人以外的存量债券统计报告，2026-12-07',
                  '本样本排除了财务恶化的公司，2026-12-07', '这组数据遗漏小公司，2026-12-07',
                  'The series cover different issuer populations, 2026-12-07'):
        check('substantive citation repro: ' + value, not citation_parenthetical(value)
              and 'P-PAREN-LENGTH' in codes(host + '。', par(value)))
    for value in ('International Monetary Fund, 2026-12-07', 'J.P. Morgan, 2026-07', 'J.P. Morgan，2026年7月',
                  'S&P Global Ratings, 2026-12-07', '中国人民银行货币政策分析小组，2026年11月',
                  '国家外汇管理局，2026-12-07', '中国人民银行，2026-12-07', '华泰证券研究所，2026-12-07',
                  '美联储，2026-12-07', '财政部，2026-12-07', 'J.P. Morgan，2026-07',
                  'SEC 10-Q, 2026-08-31', '据Bloomberg，2026-12-07', '来源：Wind，2026-12-07',
                  '见图3', '见表2', '见附录A', '见第3章', '图3', '表2', '同上', '下同'):
        check('positive citation/pointer: ' + value, citation_parenthetical(value)
              and 'P-PAREN-LENGTH' not in codes(host + '。', par(value)))
    check('dated substantive caveat stays visible', 'P-PAREN-LENGTH' in codes(host + '。', par('据IMF，2026-12-07，在我们的假设下此比较不是同口径')))
    long = par('实质条件' * 8)
    check('unchanged long parenthetical carried', not delta(long, '\n\n' + long)['events'])
    check('unchanged aside in changed host carried', 'P-PAREN-LENGTH' not in codes(long, long.replace('趋紧', '仍然趋紧')))
    before = '## 甲\n\n' + long + '\n\n## 乙\n\n企业现金流保持稳定。'
    after = '## 甲\n\n' + host + '。\n\n## 乙\n\n企业现金流保持稳定（' + '约束条件' * 8 + '）。'
    check('equal global counts expose local regression', 'P-PAREN-LENGTH' in codes(before, after))
    check('opening numeric 3 to 4', 'P-OPEN-NUM' in codes('收入1、2、3亿元。', '收入1、2、3、4亿元。'))
    check('opening parentheses 1 to 2', 'P-OPEN-PAREN' in codes('收入（一）增长。', '收入（一）（二）增长。'))
    check('density 2 to 3', 'P-PAREN-DENSITY' in codes('甲（一）与乙（二）增长。', '甲（一）与乙（二）、丙（三）增长。'))
    check('H10 10 to 11', 'P-H10' in codes('融资增加。' * 10, '融资增加。' * 11))
    check('heavy numeric 29 to 30', 'P-HEAVY-NUM' in codes('收入' + '、'.join(map(str, range(29))) + '亿元。',
                                                          '收入' + '、'.join(map(str, range(30))) + '亿元。'))
    check('optional CJK cap', 'P-PARA-CAP' in codes('收入增长。', '收入增长而现金流下降。', max_para_cjk=5))
    check('new roadmap opening', 'P-OPEN-STYLE' in codes('现金流下降。', '本文先写收入再写现金流。'))
    split = '企业收入持续增长。企业现金流保持稳定。'
    check('split aligned without unmatched', not delta(split, split.replace('。企业现金', '。\n\n企业现金'))['unmatched_regions'])
    check('merge aligned without unmatched', not delta(split.replace('。企业现金', '。\n\n企业现金'), split)['unmatched_regions'])
    aside = '（本次比较只覆盖已发行债券而未计入后来新增的发行人）'
    original = '企业收入持续增长' + aside + '。银行贷款规模扩大。'
    for reverse in (False, True):
        parts = ['企业收入持续增长' + aside + '。', '银行贷款规模扩大' + aside + '。']
        if reverse:
            parts.reverse()
        d = delta(original, '\n\n'.join(parts), node='N1')
        lengths = [e for e in d['events'] if e['code'] == 'P-PAREN-LENGTH']
        check('split duplicate aside assigned to original host; reversed=' + str(reverse),
              d['status'] == 'review_required' and len(lengths) == 1 and lengths[0]['change'] == 'introduced'
              and lengths[0]['after_lines'] == ([[1, 1]] if reverse else [[3, 3]]))
    check('split original aside carried once', 'P-PAREN-LENGTH' not in codes(original,
          '企业收入持续增长' + aside + '。\n\n银行贷款规模扩大。'))
    check('unique moved paragraphs carried', delta('甲公司收入稳健。\n\n乙公司现金充足。', '乙公司现金充足。\n\n甲公司收入稳健。')['status'] == 'clean')
    d = delta('重复段落。\n\n重复段落。', '重复段落。\n\n重复段落有所变化。')
    check('duplicate alignment fails visible', d['status'] == 'review_required' and d['unmatched_regions'])
    d = delta('原有融资渠道。', '完全不同的政策判断。')
    check('unmatched rewrite fails visible', d['status'] == 'review_required' and d['unmatched_regions'] and d['exit_code'] == 0)
    ignored = '\n\n| 表 | ' + long + ' |\n\n图1：' + long[:-1] + '\n\n来源：' + long + '\n\n```\n' + long + '\n```\n\n## 附录\n\n' + long
    check('tables captions notes fences appendix excluded', delta('融资稳定。', '融资稳定。' + ignored)['status'] == 'clean')
    reversal = '若第1章融资下降则改判，若第2章收入不增就推翻判断。'
    check('standalone N0 reversal checklist', 'P-LEAD-REVERSAL' in codes('融资趋紧。', reversal, node='N0'))
    check('single material reversal allowed', 'P-LEAD-REVERSAL' not in codes('融资趋紧。', '若第1章融资下降则改判。', node='N0'))
    check('one condition referring to two chapters is not a checklist', 'P-LEAD-REVERSAL' not in codes('融资趋紧。',
          '若第1章与第2章的共同前提失效则改判。', node='N0'))
    check('chapter before conditional marker', 'P-LEAD-REVERSAL' in codes('融资趋紧。',
          '第1章若融资下降则改判，第2章若收入不增就推翻判断。', node='N0'))
    check('detected lead reversal without explicit node', 'P-LEAD-REVERSAL' in codes('# 标题\n\n融资趋紧。\n\n## 章节\n\n正文。', '# 标题\n\n' + reversal + '\n\n## 章节\n\n正文。'))
    check('worsened existing parenthesis', any(e['code'] == 'P-PAREN-LENGTH' and e['change'] == 'worsened'
          for e in delta(par('中' * 20), par('中' * 21))['events']))
    check('same-paragraph replacement exposes new local aside', 'P-PAREN-LENGTH' in codes(
          par('甲' * 20), par('乙' * 20)))
    check('duplicate headings cannot silently align', delta('## 相同\n\n甲公司收入稳定。\n\n## 相同\n\n乙公司收入稳定。',
          '## 相同\n\n甲公司收入增长。\n\n## 相同\n\n乙公司收入稳定。')['unmatched_regions'])
    d = delta(host + '。', long, node='N1', nodemap={'nodes': {'N1': [1, 1]}})
    check('schema hashes routes and rendering', d['schema'] == 'ficc.patch_readability.v1' and len(d['before_sha256']) == 64
          and all(e['route'] == 'host-or-note-review' for e in d['events']) and 'report-only' in render_patch_check(d))
    import contextlib
    import tempfile
    with tempfile.TemporaryDirectory(prefix='voice-nodemap-') as tmp:
        bp, ap, mp = [os.path.join(tmp, name) for name in ('before.md', 'after.md', 'map.json')]
        for path in (bp, ap):
            with open(path, 'w', encoding='utf-8') as stream:
                stream.write(host + '。')
        for invalid in ({'before': [1, 2], 'after': {}}, {'before': {}, 'after': []},
                        {'nodes': {'N1': [True, 2]}}, {'nodes': {'N1': [1, True]}}, {'nodes': []}):
            with open(mp, 'w', encoding='utf-8') as stream:
                json.dump(invalid, stream)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc = main(['--patch-check', bp, ap, '--nodemap', mp, '--json'])
            check('invalid nodemap exits 2 cleanly: ' + repr(invalid), rc == 2
                  and 'nodemap' in err.getvalue() and 'Traceback' not in err.getvalue())
    print('patch readability selftest: %d of %d PASS' % (sum(results), len(results)))
    return all(results)


def selftest(letters, clarity=False):
    ok = True
    print('== 规则自检（合成样例：H1/H5/H6 保留硬伤，H2–H4 转语义复核）' if clarity else
          '== 规则自检（合成样例：每条硬伤各自要抓到，反例要放过）')
    for want, text in SYNTH:
        r = analyze(text, 'synthetic', clarity=clarity)
        got = sorted(set(h['code'] for h in r['hard']))
        expected = [] if not want or want in HINT_CODES or (clarity and want in SEMANTIC_REVIEW_CODES) else [want]
        good = got == expected and r['exit_code'] == bool(expected)
        reviews = sorted(set(h['code'] for h in r['semantic_reviews']))
        if clarity:
            good &= reviews == ([want] if want in SEMANTIC_REVIEW_CODES or want in HINT_CODES else [])
        elif want in HINT_CODES:
            good &= reviews == [want]
        ok &= good
        print('  %s 期望 %s，得到 %s%s' % ('通过' if good else '不通过', expected or '无硬伤', got or '无硬伤',
                                       '（复核提示 %s）' % '/'.join(reviews) if want in HINT_CODES else ''))
    for title, want in HEAD_CORE_SYNTH:
        got = head_core(title)
        good = got == want
        ok &= good
        print('  %s 标题序数剥离 “%s” → “%s”（期望 “%s”）' % ('通过' if good else '不通过', title, got, want))
    print()
    ok &= selftest_h7(clarity)
    print()
    ok &= selftest_density(clarity)
    print()
    if clarity:
        ok &= selftest_clarity()
        print()
        ok &= selftest_h9()
        print()
    ok &= selftest_h10_snr()
    ok &= selftest_lead()
    print()
    ok &= selftest_hazards()
    print()
    ok &= selftest_spans()
    print()
    ok &= selftest_work_words()
    print()
    ok &= selftest_skeleton()
    print()
    ok &= selftest_layer()
    ok &= selftest_patch_readability()
    print()
    for fn in EXEMPLARS:
        p = os.path.join(CORPUS_DIR, fn)
        print('== 范本 %s' % fn)
        if not os.path.exists(p):
            print('缺文件：%s' % p)
            ok = False
            continue
        r = analyze(read(p), fn, clarity=clarity)
        print(render(r, hazards=False))
        print(hazard_count_line(r))
        # H6 hits in the exemplars are true positives in author text written before the 2026-10-17 semicolon
        # ruling, not false alarms; the exemplar check guards against false alarms.  H10 (v4.7) and 重段待处置
        # are review hints, counted here for the record only.
        legacy6 = sum(1 for h in r['hard'] if h['code'] == 'H6')
        legacy10 = sum(1 for h in r['semantic_reviews'] if h['code'] == 'H10')
        heavy = sum(1 for h in r['semantic_reviews'] if h['code'] == HEAVY_PARA_CODE)
        good = len(r['hard']) == legacy6 and not any(h['code'] in HINT_CODES for h in r['hard'])
        ok &= good
        print('自检：%s 硬伤 %d（其中 H6 分号 %d 处：10-17 裁定前的作者原文，只报不计）；复核提示 H10 超十句段 %d 段、'
              '%s %d 段 → %s' % (fn, len(r['hard']), legacy6, legacy10, HEAVY_PARA_CODE, heavy,
                                 '通过' if good else '不通过'))
        print()
    print('== 对照 2026.02（AI 辅助那期）')
    if os.path.exists(letters):
        issues = dict(split_issues(letters))
        if CONTROL_ISSUE not in issues:
            print('合辑里找不到 %s：对照不通过。' % CONTROL_ISSUE)
            ok = False
        else:
            r = analyze(issues[CONTROL_ISSUE], '月报合辑 %s（AI 辅助，对照）' % CONTROL_ISSUE,
                        clarity=clarity)
            print(render(r, hazards=False))
            print(hazard_count_line(r))
            good = len(r['hard']) >= 1 or r['over_p90_count'] >= 2
            ok &= good
            print('自检：2026.02 硬伤 %d、高于作者 90 分位 %d 项 → %s（要求硬伤 ≥1 或至少两项超 90 分位）'
                  % (len(r['hard']), r['over_p90_count'], '抓到' if good else '没抓到'))
    else:
        print('未找到月报合辑 %s：跳过 2026.02 对照（范本两篇照常自检）。' % letters)
    print()
    print('自检结果：%s' % ('全部通过' if ok else '有不通过项'))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog='voice_check.py',
        description='FICCVoice v%s (%s): default H1-H6 set exit 1; --clarity keeps only H1/H5/H6 hard; '
                    'H7 (cross-paragraph repetition, triggers A and B) is a review candidate in both modes; '
                    'H9 (nominalized views) is a review candidate under --clarity only; '
                    'H10 (> ten sentences) and 重段待处置 (>= 30 number strings) are review entries in both modes. '
                    'Counts never set exit 1; two flagged style rows still need cleanup; '
                    'the 不是……而是 and 段末升华 rows list each hit.' % (VERSION, VERSION_DATE))
    ap.add_argument('file', nargs='?', help='markdown file to check')
    ap.add_argument('--lecture', action='store_true', help='lecture register: no hints on 我 / brackets')
    ap.add_argument('--clarity', action='store_true',
                    help='H2-H4 become semantic-review candidates; H1/H5/H6 remain hard')
    ap.add_argument('--json', action='store_true', help='machine-readable output')
    ap.add_argument('--names', metavar='OUTLINE.md',
                    help='outline whose name table (名字 / 不许用 columns) is checked against the text')
    ap.add_argument('--hazards-only', action='store_true',
                    help='print only review candidates (H7 in both modes, H2-H4 with --clarity; exit code unchanged)')
    ap.add_argument('--para-stats', action='store_true',
                    help='print per-paragraph sentences, CJK and number strings (also in --json "paragraphs")')
    ap.add_argument('--max-para-cjk', type=int, metavar='N',
                    help='paragraphs over N CJK characters become review candidates C08-cjk (never hard)')
    ap.add_argument('--outline', metavar='OUTLINE.md',
                    help='v4.13, with --clarity: the outline whose 不写成X／不读成X／不等于X fences and 禁写／下游禁改边界 '
                         'cells are looked for in the text next to a negation (层次线索, 戒语复述候选; report only; '
                         'default the --names outline)')
    ap.add_argument('--patch-check', nargs=2, metavar=('BEFORE', 'AFTER'), help='report-only readability delta')
    ap.add_argument('--node', help='explicit node context (N0 works without a heading)')
    ap.add_argument('--nodemap', help='assemble node ranges, or {before: map, after: map}')
    ap.add_argument('--selftest', action='store_true', help='exemplars must pass; 2026.02 must be caught')
    ap.add_argument('--baseline', action='store_true', help='recompute author baseline and print it')
    ap.add_argument('--letters', default=DEFAULT_LETTERS, help='monthly-letter collection (txt)')
    ap.add_argument('--extra', nargs='*', default=None,
                    help='extra author texts for --baseline (default: references/corpus/*.md)')
    ap.add_argument('--per-doc', action='store_true', help='with --baseline: print per-document densities')
    ap.add_argument('--exempt', nargs='+', metavar='WORD', default=[],
                    help='v4.11: outline working words to let pass (v4.12: in the 工作词待处置 review rows), a T0 decision for a piece with no outline '
                         '(with --names, a word the name table publishes in its 本篇写法 column passes without this); '
                         'the words are echoed on stderr and kept in --json as h1_exempt')
    a = ap.parse_args(argv)
    if a.patch_check:
        if a.file or (a.max_para_cjk is not None and a.max_para_cjk < 0):
            ap.error('--patch-check takes two files and a nonnegative paragraph cap')
        try:
            before, after = [read(p) for p in a.patch_check]
            outline = read(a.outline) if a.outline else None
            nodemap = json.loads(read(a.nodemap)) if a.nodemap else None
            if nodemap is not None and not isinstance(nodemap, dict):
                raise ValueError('nodemap must be an object')
            result = compare_readability(before, after, a.node, outline, nodemap, a.max_para_cjk)
        except (OSError, ValueError, TypeError) as exc:
            print('patch-check: %s' % exc, file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2) if a.json else render_patch_check(result))
        return 0
    if a.selftest:
        return selftest(a.letters, clarity=a.clarity)
    if a.baseline:
        if not os.path.exists(a.letters):
            print('找不到月报合辑：%s' % a.letters, file=sys.stderr)
            return 2
        extras = a.extra if a.extra is not None else [
            os.path.join(CORPUS_DIR, f) for f in sorted(os.listdir(CORPUS_DIR)) if f.endswith('.md')]
        return run_baseline(a.letters, extras, a.per_doc)
    if not a.file:
        ap.print_help()
        return 2
    if not os.path.exists(a.file):
        print('找不到文件：%s' % a.file, file=sys.stderr)
        return 2
    names = outline_text = None
    if a.names:
        if not os.path.exists(a.names):
            print('找不到提纲：%s' % a.names, file=sys.stderr)
            return 2
        outline_text = read(a.names)
        names = parse_names(outline_text, a.names)
    fence_outline = outline_text                     # v4.13.1: the --names outline unless --outline names another
    if a.outline:
        if not os.path.exists(a.outline):
            print('找不到提纲：%s' % a.outline, file=sys.stderr)
            return 2
        fence_outline = read(a.outline)
    r = analyze(read(a.file), os.path.basename(a.file), lecture=a.lecture, names=names, clarity=a.clarity,
                max_para_cjk=a.max_para_cjk, outline_text=outline_text, exempt=a.exempt, fence_outline=fence_outline)
    if a.exempt:  # review RV9/R4: an exemption beyond the name table is visible, never silent
        r['h1_exempt'] = list(a.exempt)
        print('voice_check: --exempt lets these outline working words pass: %s (T0 decision; record it in the task trace)'
              % ' '.join(a.exempt), file=sys.stderr)
    if a.json and a.hazards_only:
        r.setdefault('h1_exempt', [])
        keys = ('file', 'version', 'hazards', 'hazard_counts', 'hazard_skipped',
                'clause_histogram', 'names_conditional_count', 'names', 'semantic_reviews', 'paragraph_summary',
                'scope_spans', 'appendix_refs', 'h1_exempt')
        if a.clarity:
            keys += ('mode', 'lead_clues', 'layer_clues')
        print(json.dumps(dict((k, r[k]) for k in keys), ensure_ascii=False, indent=2))
    elif a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    elif a.hazards_only:
        print('voice_check v%s｜%s' % (r['version'], r['file']))
        print(render_scope_line(r))
        print(render_semantic_reviews(r))
        print(render_hazards(r))
        if r.get('lead_clues'):
            print(render_lead_clues(r))
        if r.get('layer_clues'):
            print(render_layer_clues(r))
        if render_appendix_refs(r):
            print(render_appendix_refs(r))
    else:
        print(render(r))
    if a.para_stats and not a.json:
        print(render_para_stats(r))
    return r['exit_code']


def render_para_stats(r):
    s = r['paragraph_summary']
    out = ['', '段落统计：%d 段；超十句 %d 段；数字串 ≥%d 的 %d 段%s' % (
        s['paragraphs'], s['over_10_sentences'], PARA_NUM_HEAVY, s['over_30_numbers'],
        ('；超 %d 汉字 %d 段' % (s['max_para_cjk'], s['over_cjk_cap'])) if s['max_para_cjk'] else '')]
    for p in r['paragraphs']:
        flag = ''.join(['！十句' if p['over_10_sentences'] else '', ' 重段' if p['over_30_numbers'] else '',
                        ' 超字' if p['over_cjk_cap'] else ''])
        out.append('  L%d%s %s 句 %d｜汉字 %d｜数字串 %d %s' % (
            p['line'], ('–L%d' % p['end_line']) if p['end_line'] != p['line'] else '', p['opens'] or '-',
            p['sentences'], p['cjk'], p['number_strings'], flag))
    return '\n'.join(out)


if __name__ == '__main__':
    sys.exit(main())
