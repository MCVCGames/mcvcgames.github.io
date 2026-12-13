"""Writes the licence pages from their plain texts.

license/<version>/LICENSE.txt is the licence exactly as it ships in the repositories.
This script turns each into license/<version>/index.html and writes the list at
license/index.html. A published version is never edited: a change is a new version
in a new folder. Run: python tools/build_license.py
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSIONS = [  # newest first: (version, published, note)
    ('1.1', '13 December 2026', 'Current. Used by every MCVC Games app and game from 13 December 2026.'),
]
EMAIL = 'mcvcgamesdev@gmail.com'
NEW_PARA = re.compile(r'^("|[a-z]\. |Nothing in this licence)')


def esc(s):
    s = html.escape(s, quote=False)
    return s.replace(EMAIL, '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL))


def body_html(text):
    lines = text.rstrip('\n').split('\n')
    title, rest = lines[0], lines[1:]
    head, sections, cur = [], [], None
    for ln in rest:
        m = re.match(r'^(\d+)\. (.*)$', ln)
        if m:
            cur = [m.group(1), [m.group(2)]]
            sections.append(cur)
        elif cur is None:
            head.append(ln)
        else:
            cur[1].append(ln)
    out = ['<p class="summary">%s</p>' % esc(' '.join(l.strip() for l in head if l.strip()))]
    for num, raw in sections:
        paras = []
        for ln in raw:
            s = ln.strip()
            if not s:
                continue
            if not paras or NEW_PARA.match(s):
                paras.append(s)
            else:
                paras[-1] += ' ' + s
        first = paras[0]
        m = re.match(r'^([^.]+)\.\s*(.*)$', first)
        name, lead = (m.group(1), m.group(2)) if m else (first, '')
        out.append('<h2 id="s%s">%s. %s</h2>' % (num, num, esc(name)))
        items = []
        for p in ([lead] if lead else []) + paras[1:]:
            li = re.match(r'^([a-z])\. (.*)$', p)
            if li:
                items.append('<li>%s</li>' % esc(li.group(2)))
                continue
            if items:
                out.append('<ol type="a">%s</ol>' % ''.join(items))
                items = []
            out.append('<p>%s</p>' % esc(p))
        if items:
            out.append('<ol type="a">%s</ol>' % ''.join(items))
    return title, '\n'.join(out)


def page(title, date, desc, body, canonical):
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="https://mcvcgames.com%s">\n'
            '<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">\n'
            '<link rel="stylesheet" href="/assets/site.css">\n</head>\n<body>\n<main>\n<header>\n'
            '<div class="studio"><a href="/">MCVC Games</a></div>\n<h1>%s</h1>\n<p class="date">%s</p>\n</header>\n%s\n'
            '<footer>© 2026 MCVC Games · <a href="/license/">All licence versions</a> · <a href="mailto:%s">%s</a></footer>\n'
            '</main>\n</body>\n</html>\n') % (title, desc, canonical, title, date, body, EMAIL, EMAIL)


def write(rel, s):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


def main():
    rows = []
    for v, date, note in VERSIONS:
        text = open(os.path.join(ROOT, 'license', v, 'LICENSE.txt'), encoding='utf-8').read()
        title, body = body_html(text)
        intro = ('<p>This is the licence for MCVC Games apps and games whose <code>LICENSE</code> file names version %s. '
                 'Each product names itself in the <code>NOTICE</code> file next to its licence. '
                 'This page never changes; a new version gets a new address. '
                 '<a href="LICENSE.txt">Plain text</a>.</p>\n' % v)
        write('license/%s/index.html' % v, page(title, 'Version %s, published %s' % (v, date),
              'The MCVC Games License %s: free to use, including commercially, and open to read; no changes, copies or redistribution without permission.' % v,
              intro + body, '/license/%s/' % v))
        rows.append('<li><a href="/license/%s/">MCVC Games License %s</a><br><span class="date">Published %s. %s</span></li>' % (v, v, date, note))
    body = ('<p>The licences MCVC Games publishes its apps and games under. Each released version of a product keeps the licence it came with, '
            'so earlier versions stay listed here unchanged.</p>\n<ul class="games">%s</ul>\n'
            '<p>Before 13 December 2026, products carried version 1.0, a shorter text written for each product; '
            'it stays in those products\' repositories and earlier releases. Lore-Forge up to 1.2.0 was released under the MIT License.</p>\n'
            '<p>For written permission (changes, copies, redistribution, other uses) or a security report, write to <a href="mailto:%s">%s</a>.</p>'
            ) % (''.join(rows), EMAIL, EMAIL)
    write('license/index.html', page('MCVC Games licences', 'Current version: %s' % VERSIONS[0][0],
          'The licences MCVC Games publishes its apps and games under.', body, '/license/')
          .replace(' · <a href="/license/">All licence versions</a>', ''))
    print('wrote', len(VERSIONS), 'version(s)')


if __name__ == '__main__':
    main()
