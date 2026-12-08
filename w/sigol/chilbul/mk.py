"""팜 에디터 11/28 글 그림 — honey4/mkimg.py 와 같은 틀(크림 바탕 · 녹색 · 금색 · Noto Sans CJK KR)"""
import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent
F="font-family:'Noto Sans CJK KR'"
C=dict(bg='#F6F1E4',ink='#3F4A36',g='#5E7552',lg='#7E9470',gold='#B08A4A',hon='#E0A43A',pale='#EFE6D2',line='#E2D8C2',gray='#8A8270',red='#B5523B',per='#E07A2E')
def page(inner,h=1080):
    return f'<meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{h}px;background:{C["bg"]};{F};color:{C["ink"]}}}</style><div style="position:relative;width:1080px;height:{h}px;overflow:hidden">{inner}</div>'
def card(lab,head,body,src=''):
    return page(f'''<div style="position:absolute;inset:0;padding:70px 70px 60px;display:flex;flex-direction:column">
 <div style="display:flex;align-items:center;gap:14px;font-size:30px;color:{C['gold']};font-weight:700"><span style="width:46px;height:4px;background:{C['gold']}"></span>{lab}</div>
 <div style="font-size:62px;font-weight:700;line-height:1.22;margin-top:22px;letter-spacing:-1px">{head}</div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center">{body}</div>
 <div style="display:flex;justify-content:space-between;font-size:24px;color:{C['gray']};border-top:2px solid {C['line']};padding-top:18px"><span>{src}</span><span>팜 에디터</span></div></div>''')
def thumb(lab,kw,sub,visual,tag):
    return page(f'''<div style="position:absolute;right:-20px;top:90px">{visual}</div>
<div style="position:absolute;top:44px;left:50px;font-size:30px;color:#fff;background:rgba(63,74,54,.85);padding:10px 22px;border-radius:30px">팜 에디터</div>
<div style="position:absolute;left:70px;right:70px;bottom:80px">
 <div style="font-size:52px;font-weight:500;color:{C['lg']}">{lab}</div>
 <div style="font-size:120px;font-weight:700;line-height:1.08;margin-top:10px;letter-spacing:-2px">{kw}</div>
 <div style="font-size:54px;font-weight:700;line-height:1.3;margin-top:22px;color:{C['g']}">{sub}</div>
 <div style="display:flex;align-items:center;gap:16px;margin-top:30px;font-size:34px;color:#6B6455"><span style="width:46px;height:3px;background:#C9A86A"></span>{tag}</div></div>''')
def persim(n=5,w=420):
    s=''.join(f'<g transform="translate({40+i*70},{0})"><line x1="20" y1="0" x2="20" y2="{60+i%2*20}" stroke="{C["gold"]}" stroke-width="4"/><ellipse cx="20" cy="{110+i%2*20}" rx="32" ry="40" fill="{C["per"]}"/><path d="M8 {72+i%2*20} q12 -10 24 0" stroke="{C["g"]}" stroke-width="7" fill="none"/></g>' for i in range(n))
    return f'<svg width="{w}" height="{w}" viewBox="0 0 420 420"><line x1="20" y1="2" x2="400" y2="2" stroke="{C["ink"]}" stroke-width="6"/>{s}{s.replace("translate(","translate(0 190) translate(")}</svg>'
def rings():
    t=[('32°C+',90,C['red']),('20°C+',160,C['per']),('15~16°C',230,C['hon']),('10°C',300,'#C9BFA8')]
    cs=''.join(f'<circle cx="320" cy="320" r="{r}" fill="{c}" opacity=".9"/>' for _,r,c in reversed(t))
    ls=''.join(f'<text x="{320}" y="{320-r+48 if r>90 else 335}" font-size="{40 if r>90 else 46}" font-weight="700" text-anchor="middle" fill="#fff" font-family="Noto Sans CJK KR">{l}</text>' for l,r,_ in t)
    return f'<svg width="640" height="640">{cs}{ls}</svg>'
def step(n,t,s):
    return f'<div style="display:flex;gap:28px;align-items:flex-start;margin:18px 0"><div style="flex:none;width:80px;height:80px;border-radius:50%;background:{C["g"]};color:#fff;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</div><div><div style="font-size:40px;font-weight:700">{t}</div><div style="font-size:31px;color:#55594F;margin-top:6px;line-height:1.4">{s}</div></div></div>'
def bar(lab,v,w,col,note):
    return f'<div style="margin:22px 0"><div style="font-size:36px;font-weight:700;margin-bottom:10px">{lab}</div><div style="display:flex;align-items:center;gap:20px"><div style="width:{w}px;height:84px;background:{col};border-radius:14px;display:flex;align-items:center;padding-left:26px;color:#fff;font-size:42px;font-weight:700">{v}</div><span style="font-size:30px;color:{C["gray"]}">{note}</span></div></div>'
def tile(v,s):
    return f'<div style="background:#fff;border-radius:24px;padding:30px;border:3px solid {C["line"]};text-align:center"><div style="font-size:64px;font-weight:700;color:{C["g"]}">{v}</div><div style="font-size:30px;margin-top:8px">{s}</div></div>'

IM={}
def sled():
    return f'<svg width="420" height="360" viewBox="0 0 420 360"><path d="M30 300 h300 q50 0 60 -40" stroke="{C["ink"]}" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="60" y="200" width="260" height="70" rx="12" fill="{C["gold"]}"/><line x1="100" y1="270" x2="100" y2="300" stroke="{C["ink"]}" stroke-width="10"/><line x1="280" y1="270" x2="280" y2="300" stroke="{C["ink"]}" stroke-width="10"/><path d="M40 160 l60 -110 l60 110 z M150 160 l80 -140 l80 140 z" fill="{C["g"]}" opacity=".85"/><circle cx="360" cy="60" r="30" fill="#fff"/></svg>'
IM['01.jpg']=thumb('농가 이야기','성주 가볼만한곳<br>겨울','칠불봉 아래 마을에서<br>썰매를 만듭니다',sled(),'경북 성주 가천면 · 가야산칠불봉야생화체험마을')
def season(t,col,items):
    return f'<div style="background:#fff;border-radius:22px;padding:22px 26px;border-left:14px solid {col}"><div style="font-size:38px;font-weight:700;color:{col}">{t}</div><div style="font-size:29px;line-height:1.5;margin-top:6px">{items}</div></div>'
IM['03.jpg']=card('칠불봉마을 사계절 체험','계절마다 산과 논이 다릅니다',f'<div style="display:flex;flex-direction:column;gap:16px">{season("봄","#7FA36B","고로쇠 · 거자수 수액 받기 · 야생화 관찰 · 야생화 음식")}{season("여름","#4F8FB0","전통 놀잇감 만들기 · 새 관찰 · 맑은 물 물고기 관찰 · 물놀이")}{season("가을",C["per"],"오미자 따기 · 오미자청 · 밤 · 호두 · 벼 베기 · 곶감 깎기")}{season("겨울",C["ink"],"썰매 · 윷 · 눈사람 · 얼음조각 만들기 · 쥐불놀이")}</div>','농협 팜스테이 마을 소개')
def row(n,t,d):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:20px;padding:24px 30px;margin:12px 0;border:3px solid {C["line"]}"><span style="font-size:36px;font-weight:700">{t}</span><span style="font-size:38px;font-weight:700;color:{C["g"]}">{d}</span></div>'
IM['05.jpg']=card('가는 길','성주 가천면 신계리, 가야산 바로 아래',row(1,'가야산국립공원','약 2.5km')+row(2,'해인사','약 3.8km')+row(3,'심원사','약 4.3km')+row(4,'가야산 야생화식물원','약 4.3km')+f'<div style="font-size:30px;line-height:1.5;margin-top:18px">가천면 소재지에서 남쪽으로 약 8km · 해발 500m 넘는 산골</div>','농협 팜스테이 · 마을에서 거리')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1080})
    for k,h in IM.items():
        pg.set_content(h); pg.wait_for_timeout(250); pg.screenshot(path=str(D/'post'/k),type='jpeg',quality=90)
    b.close()
print(len(IM))
