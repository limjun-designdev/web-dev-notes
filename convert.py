#!/usr/bin/env python3
"""Convert the single-file web-dev-notes.html into MkDocs Markdown pages."""
import os, re
from bs4 import BeautifulSoup, NavigableString

SRC = "/Users/juneames/Documents/lihw/lihw/docs/web-dev-notes.html"
DOCS = "/Users/juneames/Documents/lihw/lihw/web-dev-notes-site/docs"

# section id -> (output path under docs/, nav title)
PAGES = {
 'start': ('index.md', 'Start here'),
 'naming': ('css-architecture/class-naming.md', 'Class naming after BEM'),
 'tiers': ('css-architecture/design-tokens.md', 'Design tokens — 3 tiers'),
 'color': ('css-architecture/color-primitives.md', 'Color primitives'),
 'type': ('typography/font-size.md', 'Font-size systems'),
 'responsive': ('typography/responsive-type.md', 'Responsive type'),
 'text-styles': ('typography/text-styles.md', 'Text styles'),
 'utopia-type': ('utopia/type.md', 'Type & customizing'),
 'utopia-space': ('utopia/space.md', 'Space'),
 'utopia-grid': ('utopia/grid.md', 'Grid'),
 'container-queries': ('modern-css/container-queries.md', 'Container queries'),
 'cascade-layers': ('modern-css/cascade-layers.md', 'Cascade layers'),
 'oklch': ('modern-css/oklch.md', 'Modern color (OKLCH)'),
 'motion-tokens': ('modern-css/motion-tokens.md', 'Motion tokens'),
 'subgrid': ('modern-css/subgrid.md', 'Subgrid'),
 'has-selector': ('modern-css/has-selector.md', ':has() selector'),
 'scroll-animations': ('modern-css/scroll-animation.md', 'Scroll-driven animation'),
 'custom-cursors': ('modern-css/custom-cursors.md', 'Custom cursors'),
 'ref': ('case-studies/ref.md', 'ref.digital'),
 'watson': ('case-studies/watson.md', 'watson.la'),
 'exoape': ('case-studies/exoape.md', 'exoape.com'),
 'c2mtl': ('case-studies/c2mtl.md', 'c2mtl · koki-kiko'),
 'obys': ('case-studies/obys.md', 'obys.agency'),
 'locomotive': ('case-studies/locomotive.md', 'locomotive.ca'),
 'cuberto': ('case-studies/cuberto.md', 'cuberto.com'),
 'field-notes': ('reference/field-notes.md', 'Field notes — 7 sites'),
 'cheatsheet': ('reference/cheat-sheet.md', 'Principles cheat-sheet'),
}

norm = lambda s: ' '.join(s.split())
CUR = 'index.md'  # current page path, set per-section for link resolution

def rel_link(to_id):
    if to_id not in PAGES:
        return '#'
    frm = os.path.dirname(CUR) or '.'
    return os.path.relpath(PAGES[to_id][0], frm)

def inline(node):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(str(c)); continue
        n = c.name
        if n == 'code':
            out.append('`' + c.get_text() + '`')
        elif n in ('strong', 'b'):
            out.append('**' + norm(inline(c)) + '**')
        elif n in ('em', 'i'):
            out.append('*' + norm(inline(c)) + '*')
        elif n == 'a':
            href = c.get('href', '#')
            dest = rel_link(href[1:]) if href.startswith('#') else href
            out.append('[' + norm(inline(c)) + '](' + dest + ')')
        elif n == 'br':
            out.append(' ')
        else:
            out.append(inline(c))
    return ''.join(out)

def detect_lang(code):
    if re.search(r'<[a-zA-Z]', code): return 'html'
    if re.search(r'\b(function|const|let|document|addEventListener)\b|=>', code): return 'js'
    if '@' in code or '{' in code or 'var(' in code or 'clamp(' in code or re.search(r'--\w', code): return 'css'
    return ''

def conv_pre(pre):
    code = pre.get_text().strip('\n')
    return '```' + detect_lang(code) + '\n' + code + '\n```'

def conv_ul(ul):
    return '\n'.join('- ' + norm(inline(li)) for li in ul.find_all('li', recursive=False))

def cell(td):
    return norm(inline(td)).replace('|', r'\|')

def conv_table(table):
    lines = []
    thead = table.find('thead')
    header = [cell(th) for th in thead.find_all('th')] if thead else []
    if header:
        lines.append('| ' + ' | '.join(header) + ' |')
        lines.append('| ' + ' | '.join(['---'] * len(header)) + ' |')
    body = table.find('tbody') or table
    for tr in body.find_all('tr'):
        cells = [cell(td) for td in tr.find_all(['td', 'th'])]
        if cells:
            lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)

def conv_note(div):
    typ = {'key': 'note', 'warn': 'warning'}.get(div.get('data-kind', ''), 'note')
    tagel = div.find('span', class_='tag')
    title = norm(inline(tagel)).replace('"', "'") if tagel else ''
    parts = []
    for c in div.children:
        if isinstance(c, NavigableString): continue
        if c.name == 'span' and 'tag' in (c.get('class') or []): continue
        if c.name == 'p': parts.append(norm(inline(c)))
        elif c.name == 'pre': parts.append(conv_pre(c))
        elif c.name == 'ul': parts.append(conv_ul(c))
        else:
            t = norm(inline(c))
            if t: parts.append(t)
    body = '\n\n'.join(parts)
    indented = '\n'.join(('    ' + ln) if ln.strip() else '' for ln in body.split('\n'))
    head = f'!!! {typ} "{title}"' if title else f'!!! {typ}'
    return head + '\n' + indented

def conv_chain(div):
    lines = []
    for el in div.children:
        if isinstance(el, NavigableString): continue
        cl = el.get('class') or []
        if 'rung' in cl:
            lvl = norm(inline(el.find(class_='lvl')))
            val = norm(inline(el.find(class_='val')))
            lines.append(f'{lvl:<20}  {val}')
        elif 'arrow' in cl:
            lines.append('          ' + norm(inline(el)))
    return '```\n' + '\n'.join(lines) + '\n```'

def conv_cards(div):
    lines = []
    for a in div.find_all('a', class_='card'):
        href = a.get('href', '#')
        dest = rel_link(href[1:]) if href.startswith('#') else href
        k = a.find(class_='k'); h3 = a.find('h3'); p = a.find('p')
        title = norm(inline(h3)) if h3 else ''
        kk = norm(inline(k)) if k else ''
        desc = norm(inline(p)) if p else ''
        lines.append(f'- [**{title}**]({dest}) — *{kk}* · {desc}')
    return '\n'.join(lines)

def convert(section):
    out = []
    for c in section.children:
        if isinstance(c, NavigableString): continue
        n, cl = c.name, (c.get('class') or [])
        if n == 'p' and 'eyebrow' in cl: continue
        elif n == 'h2': out.append('# ' + norm(inline(c)))
        elif n == 'h3': out.append('## ' + norm(inline(c)))
        elif n == 'p': out.append(norm(inline(c)))
        elif n == 'pre': out.append(conv_pre(c))
        elif n == 'ul': out.append(conv_ul(c))
        elif n == 'table': out.append(conv_table(c))
        elif n == 'div':
            if 'twrap' in cl:
                t = c.find('table')
                if t: out.append(conv_table(t))
            elif 'note' in cl: out.append(conv_note(c))
            elif 'chain' in cl: out.append(conv_chain(c))
            elif 'scale' in cl: out.append('> Tonal scale — 100 (lightest) → 900 (darkest).')
            elif 'cards' in cl: out.append(conv_cards(c))
            else:
                t = norm(inline(c))
                if t: out.append(t)
    return '\n\n'.join(p for p in out if p)

def main():
    soup = BeautifulSoup(open(SRC, encoding='utf-8').read(), 'html.parser')
    global CUR
    written = 0
    for sec in soup.find_all('section', class_='page-section'):
        sid = sec.get('id')
        if sid not in PAGES:
            print('  ! unmapped section:', sid); continue
        CUR = PAGES[sid][0]
        path = os.path.join(DOCS, CUR)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        md = convert(sec)
        open(path, 'w', encoding='utf-8').write(md + '\n')
        written += 1
        print(f'  {sid:18} -> {CUR}')
    print(f'\nWrote {written} pages.')

if __name__ == '__main__':
    main()
