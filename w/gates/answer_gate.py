#!/usr/bin/env python3
"""답 문단 검사기 + 답 문단 뽑기 (낭만 인테리어 AEO/GEO)
쓰기: python3 answer_gate.py check 원고.md [...]      → 소제목마다 PASS/FAIL
      python3 answer_gate.py extract out.csv 원고.md [...] → 답 문단 DB(csv)
규칙(소제목 한 칸 = 답 문단 한 개)
 R1 소제목이 질문 꼴(? · ~나요 · ~까요 · ~하나요 · ~면)
 R2 소제목 바로 아래 첫 두 문장이 140자 안
 R3 첫 두 문장에 소제목의 핵심 낱말이 하나 이상 들어 있음(떼어 가도 무슨 답인지 보임)
 R4 첫 두 문장이 앞 문단에 기대지 않음(위에서 · 앞에서 · 앞서 · 이것 · 그것 · 이런 · 그래서 로 시작 금지)
 R5 소제목이 기간 · 시간 · 며칠 · 언제 · 비용 · 얼마 를 물으면 첫 세 문장 안에 숫자가 있음
 글 전체: 표 1개 이상, Q/A 3개 이상, 출처 줄(「출처:」) — 없으면 WARN
"""
import re,sys,csv,os
SKIP=('자주 묻는 것','이렇게 연락','문의','지금 얼었다면','지금 보내','집 비우기 전에 봐','이렇게 보내')
STOP={'어떻게','무엇','무엇을','무엇부터','어디','어디에','어디서','언제','왜','나요','되나요','하나요','인가요','있나요','해도','되는','하는','우리','먼저','그날','이럴','때는','그러면','어떤','꼭','다','더','수','것','안','못'}
def body(t): return t.split('\n---\n',1)[-1]
def meta(t,k):
    m=re.search(k+r'[^:\n]*: *(.+)',t.split('\n---\n',1)[0]); return m.group(1).strip() if m else ''
def sents(txt):
    txt=re.sub(r'\s+',' ',txt).strip()
    return [s.strip() for s in re.split(r'(?<=[.?!」])\s+',txt) if s.strip()]
def words(h):
    w=re.findall(r'[가-힣A-Za-z0-9]{2,}',h)
    out=[]
    for x in w:
        if x in STOP: continue
        x=re.sub(r'(은|는|이|가|을|를|에|의|도|만|로|으로|에서|부터|까지|하나요|인가요|나요|까요)$','',x)
        if len(x)>=2 and x not in STOP: out.append(x)
    return out
def blocks(t):
    b=body(t); parts=re.split(r'\n## +',b); res=[]
    for p in parts[1:]:
        lines=p.split('\n'); h=lines[0].strip()
        if any(h.startswith(s) for s in SKIP): continue
        para=[]
        for ln in lines[1:]:
            s=ln.strip()
            if not s or s.startswith('('): 
                if para: break
                continue
            if s.startswith(('|','- ','#')) or re.match(r'\d+\.',s): break
            para.append(s)
        rest='\n'.join(lines[1:])
        res.append((h,' '.join(para),rest))
    return res
def qa(t):
    return re.findall(r'Q\. *(.+)\nA\. *(.+)',body(t))
def check(h,ans,rest):
    f=[]; ss=sents(ans); two=' '.join(ss[:2]); three=' '.join(ss[:3])
    if not re.search(r'(\?|나요|까요|가요|면|때는|것)$',h.rstrip()) : f.append('R1 질문 꼴 아님')
    if not ss: f.append('R2 소제목 아래 답 문장 없음(바로 목록 · 표)')
    elif len(two)>140: f.append(f'R2 첫 두 문장 {len(two)}자')
    if ss and not any(w[:2] in two for w in words(h)): f.append('R3 답에 소제목 낱말 없음')
    if ss and re.match(r'(위에서|앞에서|앞서|이것|그것|이런 |그래서|그러니)',ss[0]): f.append('R4 앞 문단에 기댐')
    if re.search(r'(기간|시간|며칠|언제|비용|얼마|몇)',h) and not re.search(r'\d',three+rest[:200]): f.append('R5 숫자 없음')
    return f
def main():
    mode=sys.argv[1]
    if mode=='check':
        tot=bad=0
        for p in sys.argv[2:]:
            t=open(p).read(); bl=blocks(t); print('==',os.path.basename(p))
            for h,a,r in bl:
                f=check(h,a,r); tot+=1; bad+=bool(f)
                print('  ','PASS' if not f else 'FAIL',h[:34],'' if not f else '← '+' / '.join(f))
            w=[]
            if body(t).count('\n|')<3: w.append('표 없음')
            if len(qa(t))<3: w.append(f'Q/A {len(qa(t))}개')
            if '출처:' not in body(t): w.append('출처 줄 없음')
            if w: print('   WARN',' · '.join(w))
        print(f'합계 {tot}칸 · FAIL {bad}칸')
    else:
        out=sys.argv[2]; rows=[]; n=0
        for p in sys.argv[3:]:
            t=open(p).read(); title=meta(t,'제목'); kw=title.split(',')[0].strip(); code=re.search(r'nangman_([A-Za-z0-9\-]+|원룸리프레시|구글블로그|티스토리89)',os.path.basename(p)).group(1)
            src=re.search(r'출처: *(.+)',body(t)); src=src.group(1).strip() if src else ''
            for h,a,r in blocks(t):
                f=check(h,a,r); n+=1
                rows.append([f'AB-{n:03d}',code,kw,h,' '.join(sents(a)[:2]),'O' if '\n|' in r else '','소제목','PASS' if not f else 'FAIL: '+' / '.join(f),src,'2026-12-12','','','',''])
            for q,ans in qa(t):
                n+=1; rows.append([f'AB-{n:03d}',code,kw,q.strip(),' '.join(sents(ans)[:2]),'','Q/A','PASS',src,'2026-12-12','','','',''])
        with open(out,'w',newline='',encoding='utf-8-sig') as fo:
            w=csv.writer(fo); w.writerow(['번호','글코드','주검색어','질문','답(첫 두 문장)','표','종류','검사','출처','기준일','스레드','클립자막','지식iN','카톡버튼']); w.writerows(rows)
        print(len(rows),'줄 →',out)
main()
