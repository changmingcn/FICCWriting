#!/usr/bin/env python3
"""docx_math.py -- turn formulas that a docx shows as raw TeX ($q-\\bar q$) into real Word equations.

Usage: python3 -P docx_math.py IN.docx [OUT.docx] [--check]     (OUT defaults to IN, in place)
       python3 -P docx_math.py --selftest
For a docx built without pandoc (scripts/inline-seat/build_docx.py and its copies write TeX as plain text); pandoc's own
output needs nothing. A span counts as a formula by pandoc's rule ($ touches the text inside, no digit follows the closing
$) and holds no Chinese outside \\text{...}, so dollar amounts are left alone. Google Docs imports the equations.
--check only counts. Exit: 0 done or nothing to do; 1 (--check) raw formulas found; 2 pandoc could not convert one (named;
nothing written) or input error. Needs python-docx and pandoc.
"""
import copy
import os
import re
import subprocess
import sys
import tempfile

MATH_RE = re.compile(r'\$\$(?!\s)([^$\n]+?)(?<!\s)\$\$|\$(?![\s$])([^$\n]+?)(?<!\s)\$(?![0-9$])')
CJK_RE = re.compile(r'[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]')


def spans(text):
    for m in MATH_RE.finditer(text):
        tex = m.group(1) or m.group(2)
        if not CJK_RE.search(re.sub(r'\\(text|mathrm|textrm)\{[^{}]*\}', '', tex)):
            yield m.start(), m.end(), tex.strip()


def paragraphs(doc):
    from docx.text.paragraph import Paragraph
    for el in doc.element.body.iter('{%s}p' % doc.element.nsmap['w']):
        yield Paragraph(el, doc)


def to_omml(texs):
    """{tex: m:oMath element}; a tex pandoc leaves as text is missing from the result."""
    from docx import Document
    with tempfile.TemporaryDirectory() as t:
        src, out = os.path.join(t, 'm.md'), os.path.join(t, 'm.docx')
        with open(src, 'w', encoding='utf-8') as f:
            # Google Docs sets \bar beside its letter, like a minus sign; \overline imports right
            f.write('\n\n'.join('X $%s$' % re.sub(r'\\bar(?![A-Za-z])', r'\\overline', x) for x in texs))
        subprocess.run(['pandoc', '-f', 'markdown', src, '-o', out], check=True, stderr=subprocess.DEVNULL)
        ps = [p._p for p in Document(out).paragraphs if p._p.xml.find('>X') >= 0]
    res = {}
    for x, p in zip(texs, ps):
        found = p.findall('{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath')
        if len(ps) == len(texs) and len(found) == 1:
            res[x] = found[0]
    return res


def join_blocks(doc):
    """A formula typed over several paragraphs ($$ / TeX / $$) becomes one paragraph; \\tag{n} becomes (n)."""
    ps = list(paragraphs(doc))
    for i, p in enumerate(ps):
        if p.text.strip() != '$$':
            continue
        j = next((k for k in range(i + 1, min(i + 8, len(ps))) if ps[k].text.strip() == '$$'), None)
        if j is None or j == i + 1:
            continue
        tex = ' '.join(x.text.strip() for x in ps[i + 1:j])
        tex = re.sub(r'\\tag\{([^{}]*)\}', r'\\qquad(\1)', tex)
        for r in ps[i].runs[1:]:
            ps[i]._p.remove(r._r)
        ps[i].runs[0].text = '$$%s$$' % tex
        for x in ps[i + 1:j + 1]:
            x._p.getparent().remove(x._p)
        return join_blocks(doc)


def convert(doc):
    join_blocks(doc)
    todo = [(p, list(spans(p.text))) for p in paragraphs(doc) if '$' in p.text]
    todo = [(p, s) for p, s in todo if s]
    texs = list(dict.fromkeys(x for _, s in todo for _, _, x in s))
    if not texs:
        return 0, []
    omml = to_omml(texs)
    bad = [x for x in texs if x not in omml]
    if bad:
        return 0, bad
    n = 0
    for p, ss in todo:
        for a, b, tex in reversed(ss):                           # back to front: earlier offsets stay valid
            pos, first = 0, None
            for r in list(p.runs):
                s, e = pos, pos + len(r.text)
                pos = e
                lo, hi = max(a, s), min(b, e)
                if lo >= hi:
                    continue
                txt = r.text
                if hi < e:                                       # text after the formula keeps the run's format
                    tail = copy.deepcopy(r._r)
                    r._r.addnext(tail)
                    type(r)(tail, p).text = txt[hi - s:]
                r.text = txt[:lo - s]
                first = first or r
            first._r.addnext(copy.deepcopy(omml[tex]))
            n += 1
        for r in list(p.runs):
            if not r.text and len(r._r) <= (r._r.rPr is not None):
                p._p.remove(r._r)
    return n, []


def selftest():
    from docx import Document
    d = Document()
    p = d.add_paragraph('偏离记作')
    p.add_run('$q-\\bar q$，').bold = True
    p.add_run('再看$\\text{错位}=\\frac{a}{b}$。')
    d.add_paragraph('约$413bn，其中$329bn由云厂借。')
    d.add_table(1, 1).cell(0, 0).text = '$r^*_t$'
    for x in ('$$', 'x_t=\\bar y\\tag{3}', '$$'):
        d.add_paragraph(x)
    n, bad = convert(d)
    M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath'
    ps = list(paragraphs(d))
    ok = n == 4 and not bad and [len(x._p.findall(M)) for x in ps] == [2, 0, 1, 1] and ps[0].text == '偏离记作，再看。' \
        and ps[1].text == '约$413bn，其中$329bn由云厂借。' and [r.bold for r in ps[0].runs] == [None, True, None, None]
    order = [c.tag.rsplit('}', 1)[-1] for c in ps[0]._p if c.tag.rsplit('}', 1)[-1] in ('r', 'oMath')]
    ok &= order == ['r', 'oMath', 'r', 'r', 'oMath', 'r']
    print('docx_math selftest: %s' % ('PASS' if ok else 'FAIL %s %s %s' % (n, bad, order)))
    return 0 if ok else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    check = '--check' in argv
    argv = [a for a in argv if a != '--check']
    if not 1 <= len(argv) <= 2:
        print(__doc__, file=sys.stderr); return 2
    from docx import Document
    try:
        doc = Document(argv[0])
    except Exception as e:
        print('docx_math: cannot read %s: %s' % (argv[0], e), file=sys.stderr); return 2
    if check:
        n = sum(len(list(spans(p.text))) for p in paragraphs(doc))
        print('docx_math: %d raw formula(s)' % n); return 1 if n else 0
    n, bad = convert(doc)
    if bad:
        print('docx_math: pandoc could not convert %d formula(s); nothing written:\n  %s' % (len(bad), '\n  '.join(bad)), file=sys.stderr)
        return 2
    if n:
        doc.save(argv[-1])
    print('docx_math: %d formula(s) converted%s' % (n, ' -> ' + argv[-1] if n else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
