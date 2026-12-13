import re,sys,html
def clean(s): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',html.unescape(re.sub(r'<br\s*/?>',' ',s)))).strip()
def conv(t):
    out=['---']; faq=False
    for m in re.finditer(r'<table.*?</table>|<h2[^>]*>(.*?)</h2>|<p([^>]*)>(.*?)</p>',t,re.S):
        if m.group(0).startswith('<table'):
            for r in re.findall(r'<tr.*?</tr>',m.group(0),re.S):
                cells=[clean(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)]
                if len(cells)>1: out.append('| '+' | '.join(cells)+' |')
                elif cells and cells[0]: out.append(cells[0]+'\n')
            continue
        
        if m.group(1) is not None:
            s=clean(m.group(1)); out.append('\n## '+s); faq=('자주 묻는' in s); continue
        fs=re.search(r'font-size:\s*(\d+)px',m.group(2) or ''); fs=int(fs.group(1)) if fs else 0
        raw=m.group(3); s=clean(raw)
        if not s: continue
        if fs>=30: continue
        if fs>=24 or 0:
            out.append('\n## '+s); faq=('자주 묻는' in s); continue
        if faq:
            q=re.match(r'(?:Q\. *)?(.*?\?)\s*(.*)',s)
            if s.startswith('A. ') and out and out[-1].endswith('A. -'): out[-1]=out[-1][:-1]+s[3:]; continue
            if q: out.append('Q. '+q.group(1)+'\nA. '+(q.group(2) or '-')); continue
        out.append(s+'\n')
    return '\n'.join(out)
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read()
    md='---\n'+t.replace('[소제목] ','## ') if f.endswith('.txt') else conv(t)
    open(f.rsplit('.',1)[0]+'.md','w',encoding='utf-8').write(md)
