#!/usr/bin/env python3
"""figure_notes.py -- set the title and notes under every figure and table of a docx apart from the body text
(user, 2026-12-04: “图的注解，应该用不同的字体，与正文有明显的区分”).

Usage: python3 -P figure_notes.py IN.docx [OUT.docx] [--body sans|serif]     (OUT defaults to IN, in place)
       python3 -P figure_notes.py --selftest

The title directly above or below an image or a table (图N …, 表N-M …) and the notes under it (口径：, 来源：, 出处：, 注：,
表注：, 补充：, 读法：, …) get their own paragraph styles, 图题 and 图注: the other typeface (body sans -> serif, body serif ->
sans), smaller, grey, the title bold. Where a document sets nearly every figure title above its image, the one unlabelled
paragraph under the image is its note. The first other paragraph ends the run, so body text is never touched. Only fonts
Google Docs can show are used: 楷体 and 仿宋 fall back there to the body's own face. Text, images, tables do not change.
Exit: 0 written; 1 no figure or table note found; 2 input error. Needs python-docx; run it after pandoc.
"""
import re
import sys

TITLE_RE = re.compile(r'^附?(图|表)附?\s*[A-Z]?[0-9０-９]+([-–.．][0-9]+)*(?=$|[\s　：:.．、])')
NOTE_RE = re.compile(r'^(口径|来源|资料来源|数据来源|数据截至|出处|注|附注|表注|图注|补充|说明|读法)(（[^）]*）|\([^)]*\))?\s*[：:]')
OMITTED_RE = re.compile(r'^（[^（）]*略去[^（）]*图[^（）]*）$')             # stands where an external copy leaves an image out
TITLE_STYLE_RE, NOTE_STYLE_RE = re.compile(r'(caption|table title)$', re.I), re.compile(r'(source|table|figure) note$', re.I)
SERIF_RE = re.compile(r'宋|明|song|sun|serif|ming|mincho|times|cambria|georgia|garamond', re.I)
FACES = {'serif': 'Noto Serif SC', 'sans': 'Noto Sans SC'}
GREY, TITLE_PT, NOTE_PT = '595959', 10, 9


def body_kind(doc):
    """sans or serif, from the Normal style, then the document defaults, then the theme's body font."""
    from docx.oxml.ns import qn
    root = doc.styles.element
    cands = []
    for rp in [doc.styles['Normal'].element.rPr] + root.xpath('w:docDefaults/w:rPrDefault/w:rPr'):
        if rp is not None and rp.rFonts is not None:
            cands += [rp.rFonts.get(qn('w:eastAsia')), rp.rFonts.get(qn('w:ascii'))]
    for rel in doc.part.rels.values():
        if rel.reltype.endswith('/theme'):
            m = re.search(rb'<a:minorFont>\s*<a:latin typeface="([^"]*)"', rel.target_part.blob)
            cands.append(m.group(1).decode() if m else None)
    name = next((c for c in cands if c), '')
    return 'serif' if SERIF_RE.search(name) and 'sans' not in name.lower() else 'sans'


def make_style(doc, name, face, pt, bold):
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml.ns import qn
    from docx.shared import Pt, RGBColor
    st = doc.styles[name] if name in [s.name for s in doc.styles] else doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    st.base_style = doc.styles['Normal']
    st.font.name, st.font.size, st.font.bold, st.font.color.rgb = face, Pt(pt), bold, RGBColor.from_string(GREY)
    for k in ('w:eastAsia', 'w:hAnsi', 'w:cs'):
        st.element.get_or_add_rPr().get_or_add_rFonts().set(qn(k), face)
    st.paragraph_format.first_line_indent = Pt(0)
    st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(2), Pt(3)
    return st


def restyle(doc, body=None):
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    face = FACES['sans' if (body or body_kind(doc)) == 'serif' else 'serif']
    title = make_style(doc, '图题', face, TITLE_PT, True)
    note = make_style(doc, '图注', face, NOTE_PT, False)
    rows = []                                                   # (kind, paragraph): obj, title, note, head, text
    for el in doc.element.body.iterchildren():
        tag = el.tag.rsplit('}', 1)[-1]
        if tag == 'tbl':
            rows.append(('obj', None))
        elif tag == 'p':
            p = Paragraph(el, doc)
            s, name = p.text.strip(), p.style.name
            if OMITTED_RE.match(s):
                rows.append(('obj', p))
            elif el.xpath('.//w:drawing|.//w:pict') and not TITLE_RE.match(s):
                rows.append(('img', None))
            elif s:
                rows.append(('title' if TITLE_RE.match(s) or TITLE_STYLE_RE.search(name) else
                             'note' if NOTE_RE.match(s) or NOTE_STYLE_RE.search(name) else
                             'head' if name.startswith(('Heading', 'Title')) else 'text', p))
    imgs = [i for i, r in enumerate(rows) if r[0] == 'img' and (i == 0 or rows[i - 1][0] != 'img')]
    above = [i for i in imgs if i and rows[i - 1][0] == 'title']
    below = [i for i in imgs if i + 1 < len(rows) and rows[i + 1][0] == 'title']
    titles_above = len(above) >= 3 and len(above) >= .8 * len(imgs) and len(below) < .5 * len(imgs)
    hits = {}
    for i, (kind, p) in enumerate(rows):
        if kind not in ('img', 'obj'):
            continue
        if p is not None:
            hits[id(p._p)] = (p, note)
        if i and rows[i - 1][0] == 'title':
            hits[id(rows[i - 1][1]._p)] = (rows[i - 1][1], title)
            rows[i - 1][1].paragraph_format.keep_with_next = True   # a title above never parts from its figure
        j = i + 1
        if titles_above and kind == 'img' and j < len(rows) and rows[j][0] == 'text':
            hits[id(rows[j][1]._p)] = (rows[j][1], note)
            j += 1
        while j < len(rows) and rows[j][0] in ('title', 'note'):
            hits[id(rows[j][1]._p)] = (rows[j][1], title if rows[j][0] == 'title' else note)
            j += 1
    for p, st in hits.values():
        merged = st is title and len(p.text) > 60 and any(not r.text.strip() for r in p.runs[1:])
        p.style = note if merged else st                        # title and note typed as one paragraph
        lead = merged
        for k, r in enumerate(p.runs):                          # on the runs too: Google Docs drops some style formatting
            for q in ('rFonts', 'sz', 'szCs', 'color'):
                for x in (r._r.rPr.xpath('w:' + q) if r._r.rPr is not None else []):
                    r._r.rPr.remove(x)
            r.font.name, r.font.size, r.font.color.rgb = face, p.style.font.size, p.style.font.color.rgb
            for q in ('w:eastAsia', 'w:hAnsi', 'w:cs'):
                r._r.rPr.rFonts.set(qn(q), face)
            if lead and k and not r.text.strip() and TITLE_RE.sub('', ''.join(x.text for x in p.runs[:k])).strip():
                lead = False
            if lead or p.style.name == '图题':
                r.bold = True
    return len(hits), face


def selftest():
    import io
    import struct
    import zlib
    from docx import Document
    raw = b'\x00\xff\xff\xff'
    ch = lambda t, b: struct.pack('>I', len(b)) + t + b + struct.pack('>I', zlib.crc32(t + b) & 0xffffffff)
    png = b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', 1, 1, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b'')
    d = Document()
    d.add_paragraph('注：开头的提示，不在图后，不动。')
    d.add_picture(io.BytesIO(png))
    want = {}
    def add(*rows):
        for s, st in rows:
            d.add_paragraph(s); want[s] = st
    add(('图1 标题', '图题'), ('口径：甲。', '图注'), ('来源（申报）：乙。', '图注'), ('补充：丙。', '图注'), ('出处：丁。', '图注'),
        ('图1说的是正文，接着写。', 'Normal'), ('注：正文里的注，不动。', 'Normal'), ('表附1-1　表题在上', '图题'))
    d.add_table(rows=1, cols=1)
    add(('表注：戊。', '图注'), ('正文。', 'Normal'), ('（对外版略去第三方原图，来源见图注。）', '图注'), ('图2 略去的图', '图题'),
        ('注：己。', '图注'), ('正文二。', 'Normal'))
    n, _ = restyle(d, 'sans')
    got = {p.text: p.style.name for p in d.paragraphs if p.text in want}
    ok = got == want and n == 10 and d.paragraphs[0].style.name == 'Normal'
    ok &= restyle(d, 'serif')[1] == FACES['sans'] and restyle(d, 'sans')[1] == FACES['serif']
    e = Document()                                              # titles above the images, unlabelled notes below
    for k in range(1, 4):
        e.add_paragraph('图%d　题' % k); e.add_picture(io.BytesIO(png)); e.add_paragraph('据某数据%d计算。' % k); e.add_paragraph('正文%d。' % k)
    restyle(e, 'sans')
    ok &= [p.style.name for p in e.paragraphs if p.text] == ['图题', '图注', 'Normal'] * 3
    print('figure_notes selftest: %s' % ('PASS' if ok else 'FAIL %r' % got))
    return 0 if ok else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    body = None
    if '--body' in argv:
        i = argv.index('--body'); body = argv[i + 1] if i + 1 < len(argv) else ''
        if body not in FACES:
            print('figure_notes: --body is sans or serif', file=sys.stderr); return 2
        del argv[i:i + 2]
    if not 1 <= len(argv) <= 2:
        print(__doc__, file=sys.stderr); return 2
    from docx import Document
    try:
        doc = Document(argv[0])
    except Exception as e:
        print('figure_notes: cannot read %s: %s' % (argv[0], e), file=sys.stderr); return 2
    n, face = restyle(doc, body)
    if not n:
        print('figure_notes: no title or note found under a figure or table; nothing written'); return 1
    doc.save(argv[-1])
    print('figure_notes: %d title and note paragraphs set in %s -> %s' % (n, face, argv[-1]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
