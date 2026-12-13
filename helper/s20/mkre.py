#!/usr/bin/env python3
"""낭만 부동산 원고 md → 네이버용 html · post.txt · 사진설명.txt
쓰기: python3 mkre.py <원고.md>   (같은 폴더에 01.jpg~ 그림이 있어야 함)
md 꼴: 머리(제목:/예약:/썸네일:/태그:/근거:) --- 본문(▼ 사진 NN.jpg — 설명 · ## 소제목 · | 표 | · Q./A.)"""
import re, sys, os, html
src = sys.argv[1]; d = os.path.dirname(os.path.abspath(src))
t = open(src, encoding='utf-8').read()
head, body = t.split('\n---\n', 1)
meta = dict(re.findall(r'^(제목|예약|썸네일|태그|근거): *(.+)$', head, re.M))
title = meta['제목']
P = '<p style="font-size:19px">{}</p>'
out = ['<h1>%s</h1>' % html.escape(title)]
caps = []; txt = [title, '']
lines = body.strip().split('\n'); i = 0
while i < len(lines):
    s = lines[i].strip(); i += 1
    if not s: continue
    if s.startswith('▼ 사진'):
        m = re.match(r'▼ 사진 (\d+)\.jpg — (.+?)( \(대표 사진\))?$', s)
        caps.append('%s %s' % (m.group(1), m.group(2)))
        out.append('<p style="color:#888">%s</p>' % html.escape(s)); txt += [s, '']
    elif s.startswith('## '):
        h = s[3:]; out.append('<h2 style="font-size:24px">%s</h2>' % html.escape(h)); txt += ['[소제목] ' + h, '']
    elif s.startswith('|'):
        rows = [s]
        while i < len(lines) and lines[i].strip().startswith('|'): rows.append(lines[i].strip()); i += 1
        rows = [r for r in rows if not re.match(r'^\|[-| ]+\|$', r)]
        cells = [[c.strip() for c in r.strip('|').split('|')] for r in rows]
        tb = ['<table style="width:100%;border-collapse:collapse;word-break:keep-all">']
        for k, r in enumerate(cells):
            tag = 'th' if k == 0 else 'td'; bg = 'background:#eef2f7;' if k == 0 else ''
            tb.append('<tr>' + ''.join('<%s style="border:1px solid #ccc;padding:8px;font-size:17px;%s">%s</%s>' % (tag, bg, html.escape(c), tag) for c in r) + '</tr>')
        tb.append('</table>'); out.append(''.join(tb))
        txt += ['[표]'] + [' | '.join(r) for r in cells] + ['']
    elif s.startswith('Q. '):
        out.append('<p style="font-size:19px"><b>%s</b></p>' % html.escape(s)); txt.append(s)
    else:
        out.append(P.format(html.escape(s))); txt += [s, '']
tags = [x.strip() for x in meta['태그'].split(',')]
out.append('<p style="font-size:17px;color:#555">태그: ' + ' '.join('#' + x.replace(' ', '') for x in tags) + '</p>')
base = os.path.splitext(os.path.basename(src))[0]
open(os.path.join(d, base + '.html'), 'w', encoding='utf-8').write('\n'.join(out))
open(os.path.join(d, 'post.txt'), 'w', encoding='utf-8').write('\n'.join(txt))
open(os.path.join(d, '사진설명.txt'), 'w', encoding='utf-8').write('\n'.join(caps) + '\n')
plain = re.sub(r'\s', '', '\n'.join(x for x in txt[2:] if not x.startswith(('▼', '[표]', '[소제목]'))))
print({'html': base + '.html', 'chars_nospace': len(plain), 'imgs': len(caps), 'h2': sum(1 for x in out if x.startswith('<h2'))})
