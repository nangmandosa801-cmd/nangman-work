#!/usr/bin/env python3
"""낭만도사 중복 검사: 제목 어절 겹침 + 본문 5어절 겹침 + 장면 낱말 겹침.
쓰기: python3 dup_check.py <corpus_dir> <titles.tsv> <내 글 본문.html> "<내 제목>" [장면 낱말,쉼표구분]
판정: 제목 50%↑ FAIL · 본문 5어절 8%↑ FAIL (3%↑ WARN) · 장면 낱말이 한 글에 3개↑ 겹치면 WARN"""
import re,sys,glob,os
def txt(h):
    m=re.search(r'se-main-container(.*?)(?:<div class="post_footer|comment_area|</article)',h,re.S)
    h=m.group(1) if m else h
    h=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)
    return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h)).replace('&nbsp;',' ')
def words(t): t=re.sub(r'\(사주 통념 검증[^)]*\)','',t); return [w.strip(',.?!') for w in t.split() if w.strip(',.?!')]
def grams(t,n=5):
    w=re.findall(r'[가-힣A-Za-z0-9]+',t); return set(tuple(w[i:i+n]) for i in range(len(w)-n+1))
BOIL=['궁금한 일주','생년월일과 태어난 시간','댓글로','사주 상담','낭만도사']
cdir,tsv,mine,title=sys.argv[1:5]; scenes=[s for s in (sys.argv[5].split(',') if len(sys.argv)>5 else []) if s]
titles=dict(l.split('\t',1) for l in open(tsv).read().splitlines())
mt=re.sub(r'<[^>]+>',' ',open(mine).read())
for b in BOIL: mt=mt.replace(b,' ')
scenes=[x for x in scenes if x in mt]; print('내 글 장면 낱말:',scenes)
mg=grams(mt); mw=words(title); res=[];fail=0
for f in glob.glob(cdir+'/*.html'):
    lg=os.path.basename(f)[:-5]; t=titles.get(lg,'')
    if t.strip()==title.strip(): continue
    body=txt(open(f).read())
    tw=set(words(t)); tov=sum(1 for w in mw if w in tw)/max(1,len(mw))
    gov=len(mg&grams(body))/max(1,len(mg))
    sc=[s for s in scenes if s in body]
    res.append((gov,tov,sc,lg,t))
print('제목 최고 겹침:',max(res,key=lambda r:r[1])[1:2],max(res,key=lambda r:r[1])[3:5])
for r in sorted(res,key=lambda r:r[1],reverse=True)[:1]:
    if r[1]>=0.5: print('FAIL 제목',r); fail=1
top=sorted(res,reverse=True)[:3]
for g,tv,sc,lg,t in top: print(f'본문 5어절 {g:.1%} {lg} {t[:50]}')
if top[0][0]>=0.08: print('FAIL 본문'); fail=1
elif top[0][0]>=0.03: print('WARN 본문')
for g,tv,sc,lg,t in sorted(res,key=lambda r:len(r[2]),reverse=True)[:3]:
    if len(sc)>=3: print('WARN 장면',lg,t[:40],sc)
    elif sc: print('장면',lg,t[:40],sc)
print('RESULT','FAIL' if fail else 'PASS')
