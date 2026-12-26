#!/usr/bin/env python3
"""Draws every view of the detailed model as an SVG image, for docs/model.md.

Tables and relationships come from docs/model.dbml, the choice of tables from
docs/views/<view>.dbml, and their positions from docs/views/<view>.dbdiagram.
Run it after changing any of them. It needs only Python 3.

It reads just the DBML that these files use, and stops at anything else.
"""
import json
import re
import sys
from collections import namedtuple
from html import escape
from itertools import product
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / 'docs'
ROW, MARGIN, STUB, FONT = 30, 40, 22, 14
OWN, NEIGHBOUR, LINE = '#316896', '#6b7280', '#64748b'

Column = namedtuple('Column', 'name type key required')
Ref = namedtuple('Ref', 'table columns sign to_table to_columns')
Box = namedtuple('Box', 'x y w h')

# Widths of Helvetica and Arial, in thousandths of the font size.
WIDTHS = dict(zip('abcdefghijklmnopqrstuvwxyz', (
    556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833,
    556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500)))


def width(text, bold=False):
    return sum(WIDTHS.get(c, 600) for c in text) / 1000 * FONT * (1.09 if bold else 1)


def fail(message):
    sys.exit(f'draw-views: {message}')


def read_model(path):
    text = path.read_text()
    # Notes are prose. Without them, every remaining line has a known form.
    text = re.sub(r"'''.*?'''", "''", text, flags=re.S)
    text = re.sub(r"'(?:\\.|[^'\\\n])*'", "''", text)
    text = re.sub(r'//.*', '', text)
    tables, refs, table, block = {}, [], None, None
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        if block is None:
            if m := re.fullmatch(r'Table (\w+) \{', line):
                table, block = m[1], 'table'
                tables[table] = []
            elif m := re.fullmatch(r'Ref: (\w+)\.\((.+?)\) ([>-]) (\w+)\.\((.+?)\)', line):
                refs.append(Ref(m[1], m[2].split(', '), m[3], m[4], m[5].split(', ')))
            elif re.fullmatch(r'(Project|Enum|TableGroup) \w+ \{', line):
                block = 'other'
            else:
                fail(f'cannot read "{line}" in {path.name}')
        elif line == '}':
            block = 'table' if block == 'indexes' else None
        elif block == 'other' or line == "Note: ''":
            pass
        elif block == 'indexes':
            m = re.fullmatch(r'(?:\(([\w, ]+)\)|(\w+)) \[(.+)\]', line)
            if not m:
                fail(f'cannot read index "{line}" of {table}')
            if 'pk' in m[3].split(', '):
                keys = (m[1] or m[2]).split(', ')
                tables[table] = [c._replace(key=c.key or c.name in keys) for c in tables[table]]
        elif line == 'indexes {':
            block = 'indexes'
        elif m := re.fullmatch(r'(\w+) (\w+)(?: \[(.+)\])?', line):
            settings = m[3].split(', ') if m[3] else []
            tables[table].append(Column(m[1], m[2], 'pk' in settings, 'not null' in settings))
            for setting in settings:
                if r := re.fullmatch(r'ref: ([>-]) (\w+)\.(\w+)', setting):
                    refs.append(Ref(table, [m[1]], r[1], r[2], [r[3]]))
                elif setting.startswith('ref'):
                    fail(f'cannot read "{setting}" of {table}.{m[1]}')
        else:
            fail(f'cannot read "{line}" of {table}')
    return tables, refs


def read_view(path, tables):
    """Returns the title, the own tables, and the position of every table."""
    text = path.read_text()
    title = re.match(r'// (.+?): ', text)
    own, _, neighbours = text.partition('// What these refer to')
    own, neighbours = (re.findall(r'^\s*table (\w+)$', part, re.M) for part in (own, neighbours))
    if not title or not own:
        fail(f'cannot read {path.name}')
    layout = json.loads(path.with_suffix('.dbdiagram').read_text())
    placed = {t['name']: (t['x'], t['y']) for t in layout['defaultView']['tablePositions']}
    for name in own + neighbours:
        if name not in tables:
            fail(f'{path.name} shows {name}, which is not in the model')
        if name not in placed:
            fail(f'{name} has no position in {path.stem}.dbdiagram')
    return title[1], own, {name: placed[name] for name in own + neighbours}


def box(name, columns, position):
    inner = max(width(c.name, c.key) + width(c.type) + (28 if c.required else 0) for c in columns)
    w = max(160, inner + 50, width(name, True) + 50)
    return Box(round(position[0]), round(position[1]), round(w), ROW * (len(columns) + 1))


def close(part, other, joint):
    """Whether two parallel lines look like one. Lines to the same row, at the height of joint, may join."""
    (l, t, r, b), (ol, ot, r2, ob) = part, other
    if l == r and ol == r2:
        apart, along = abs(l - ol), min(b, ob) - max(t, ot)
        join = joint is not None
    elif t == b and ot == ob:
        apart, along = abs(t - ot), min(r, r2) - max(l, ol)
        join = t == joint
    else:
        return False
    return along > 0 and apart < 8 and not (join and apart == 0)


def route(start, end, boxes, used):
    """Picks the path that crosses the fewest tables and lines, then the shortest, most central one."""
    (a, ya), (b, yb) = start, end
    best = None
    for right_a, right_b in product((True, False), repeat=2):
        xa, xb = a.x + a.w * right_a, b.x + b.w * right_b
        out_a, out_b = xa + (STUB if right_a else -STUB), xb + (STUB if right_b else -STUB)
        if right_a == right_b:
            first = max(out_a, out_b) if right_a else min(out_a, out_b)
            turns = [first + (step if right_a else -step) for step in range(0, 121, 10)]
        elif (out_a <= out_b) if right_a else (out_b <= out_a):
            low, high = sorted((out_a, out_b))
            middle = (low + high) / 2
            turns = [t for step in range(0, 201, 10) for t in {middle + step, middle - step}
                     if low <= t <= high]
        else:
            continue
        for x in sorted(turns):
            parts = [(min(xa, x), ya, max(xa, x), ya), (x, min(ya, yb), x, max(ya, yb)),
                     (min(xb, x), yb, max(xb, x), yb)]
            # The upright part also keeps its distance from the sides of tables.
            hits = sum(l - gap < o.x + o.w and r + gap > o.x and t < o.y + o.h and bottom > o.y
                       for (l, t, r, bottom), gap in zip(parts, (0, 8, 0)) for o in boxes)
            near = sum(close(part, other, yb if target == end else None)
                       for part in parts for other, target in used)
            cost = hits * 5000 + near * 400 + abs(xa - x) + abs(xb - x) + abs(x - (xa + xb) / 2) / 100
            if best is None or cost < best[0]:
                best = cost, xa, xb, x, right_a, right_b, parts
    _, xa, xb, x, right_a, right_b, parts = best
    used += [(part, end) for part in parts]
    return xa, xb, x, right_a, right_b


def draw(path, tables, refs):
    title, own, positions = read_view(path, tables)
    boxes = {name: box(name, tables[name], at) for name, at in positions.items()}
    names = list(boxes)
    for i, first in enumerate(names):
        for second in names[i + 1:]:
            p, q = boxes[first], boxes[second]
            if p.x < q.x + q.w and q.x < p.x + p.w and p.y < q.y + q.h and q.y < p.y + p.h:
                fail(f'{first} and {second} overlap in {path.stem}')

    lines, marks, used, xs, ys = [], {}, [], [], []
    for b in boxes.values():
        xs += [b.x, b.x + b.w]
        ys += [b.y, b.y + b.h]

    def row(table, columns):
        # A reference of several columns is drawn from the last one.
        index = [c.name for c in tables[table]].index(columns[-1])
        return boxes[table], boxes[table].y + ROW * (index + 1) + ROW // 2

    for ref in refs:
        if ref.table not in boxes or ref.to_table not in boxes:
            continue
        start, end = row(ref.table, ref.columns), row(ref.to_table, ref.to_columns)
        xa, xb, x, right_a, right_b = route(start, end, boxes.values(), used)
        lines.append(f'<path d="M{xa:g} {start[1]}H{x:g}V{end[1]}H{xb:g}"/>')
        for at, y, right, mark in ((xa, start[1], right_a, '*' if ref.sign == '>' else '1'),
                                   (xb, end[1], right_b, '1')):
            spot = (at + (9 if right else -9), y)
            if mark not in marks.setdefault(spot, []):
                marks[spot].append(mark)
        xs.append(x)

    left, top = min(xs) - MARGIN, min(ys) - MARGIN
    w, h = max(xs) + MARGIN - left, max(ys) + MARGIN - top
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" '
        f'viewBox="{left:g} {top:g} {w:g} {h:g}" font-family="Helvetica, Arial, sans-serif" '
        f'font-size="{FONT}">',
        '<!-- Drawn by scripts/draw-views.py. Do not edit. -->',
        f'<title>{escape(title)}</title>',
        f'<rect x="{left:g}" y="{top:g}" width="{w:g}" height="{h:g}" rx="8" fill="#ffffff"/>',
        f'<g fill="none" stroke="{LINE}" stroke-width="1.5">', *lines, '</g>']
    for name, b in boxes.items():
        colour = OWN if name in own else NEIGHBOUR
        out += [
            f'<rect x="{b.x}" y="{b.y}" width="{b.w}" height="{b.h}" rx="3" fill="#f3f4f6"/>',
            f'<path d="M{b.x} {b.y + ROW}v{3 - ROW}q0-3 3-3h{b.w - 6}q3 0 3 3v{ROW - 3}z" fill="{colour}"/>',
            f'<text x="{b.x + 12}" y="{b.y + 20}" fill="#ffffff" font-weight="bold">{name}</text>']
        for i, c in enumerate(tables[name], 1):
            y = b.y + ROW * i + 20
            bold = ' font-weight="bold"' if c.key else ''
            right = b.x + b.w - 12
            out.append(f'<text x="{b.x + 12}" y="{y}" fill="#1f2937"{bold}>{c.name}</text>')
            out.append(f'<text x="{right - (28 if c.required else 0)}" y="{y}" fill="#6b7280" '
                       f'text-anchor="end">{c.type}</text>')
            if c.required:
                out.append(f'<text x="{right}" y="{y}" fill="#6b7280" font-size="11" '
                           f'text-anchor="end">NN</text>')
        out.append(f'<rect x="{b.x}" y="{b.y}" width="{b.w}" height="{b.h}" rx="3" fill="none" stroke="{colour}"/>')
    out.append(f'<g fill="{LINE}" font-size="12" text-anchor="middle">')
    for (x, y), texts in marks.items():
        # The first mark goes above the line, a different one at the same place below it.
        for text, baseline in zip(texts, (y - 4, y + 14)):
            if text == '*':
                out.append(f'<text x="{x:g}" y="{baseline + 6}" font-size="20">*</text>')
            else:
                out.append(f'<text x="{x:g}" y="{baseline}">{text}</text>')
    out += ['</g>', '</svg>']
    path.with_suffix('.svg').write_text('\n'.join(out) + '\n')


def main():
    tables, refs = read_model(DOCS / 'model.dbml')
    for path in sorted((DOCS / 'views').glob('*.dbml')):
        draw(path, tables, refs)


if __name__ == '__main__':
    main()
