"""낭만 부동산 그림 — 모던 스타일 (12/13 사장님 「그림 좀 모던하게 세련되게」)
thumb(fn, kicker, big, sub1, sub2) · card(fn, label, big, line1, line2, src) · bars(fn, title, items[(label,value,text,hl)], src, unit_note)
- 바탕: 아주 옅은 회백(#F7F8FA) 위 흰 카드 · 둥근 모서리 · 그림자 없음
- 색: 진남 #14233C(글자) · 강조 청록 #0E9F8E · 보조 회청 #C9D3DF · 회색 글 #6B7686
- 글꼴: Noto Sans CJK Bold/Medium · 큰 숫자 하나만 강조 · 막대는 둥근 끝 · 숫자는 막대 위
"""
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
Mf = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
BG = '#F7F8FA'; INK = '#14233C'; ACC = '#0E9F8E'; SUB = '#C9D3DF'; MUTE = '#6B7686'; LINE = '#E4E8EE'
def F(s, bold=True): return ImageFont.truetype(B if bold else Mf, s, index=0)
SCALE = 2
def _canvas(w, h):
    im = Image.new('RGB', (w * SCALE, h * SCALE), BG); return im, ImageDraw.Draw(im)
def _save(im, fn, w, h): im.resize((w, h), Image.LANCZOS).save(fn, quality=93)
def _brand(d, w, h, light=False):
    S = SCALE
    d.ellipse([56*S, (h-62)*S, 72*S, (h-46)*S], fill=ACC)
    d.text((84*S, (h-54)*S), '낭만 부동산 분석 플랫폼', font=F(22*S), fill=INK, anchor='lm')
def _fit(d, text, size, maxw, bold=True):
    while size > 20 and d.textlength(text, font=F(size*SCALE, bold)) > maxw*SCALE: size -= 2
    return size
def thumb(fn, kicker, big, sub1, sub2=''):
    w = h = 1080; S = SCALE; im, d = _canvas(w, h)
    d.rounded_rectangle([48*S, 48*S, (w-48)*S, (h-120)*S], radius=40*S, fill='white')
    d.rectangle([48*S, 48*S, (w-48)*S, 60*S], fill=ACC)
    ks = _fit(d, kicker, 76, 880)
    d.text((96*S, 175*S), kicker, font=F(ks*S), fill=INK, anchor='ls')
    d.rectangle([96*S, 210*S, 176*S, 218*S], fill=ACC)
    bs = _fit(d, big, 300, 880)
    d.text((90*S, 560*S), big, font=F(bs*S), fill=ACC, anchor='ls')
    s1 = _fit(d, sub1, 56, 880)
    d.text((96*S, 680*S), sub1, font=F(s1*S), fill=INK, anchor='ls')
    if sub2:
        s2 = _fit(d, sub2, 36, 880, False)
        d.text((96*S, 760*S), sub2, font=F(s2*S, False), fill=MUTE, anchor='ls')
    d.line([96*S, 830*S, (w-96)*S, 830*S], fill=LINE, width=2*S)
    d.text((96*S, 885*S), '국토교통부 실거래로 직접 센 숫자', font=F(28*S, False), fill=MUTE, anchor='ls')
    _brand(d, w, h); _save(im, fn, w, h)
def card(fn, label, big, line1, line2, src):
    w, h = 1080, 810; S = SCALE; im, d = _canvas(w, h)
    d.rounded_rectangle([48*S, 48*S, (w-48)*S, (h-110)*S], radius=36*S, fill='white')
    d.text((96*S, 120*S), label, font=F(36*S, False), fill=MUTE, anchor='lm')
    bs = _fit(d, big, 210, 860)
    d.text((96*S, 400*S), big, font=F(bs*S), fill=ACC, anchor='ls')
    d.text((96*S, 490*S), line1, font=F(_fit(d, line1, 50, 880)*S), fill=INK, anchor='ls')
    if line2: d.text((96*S, 560*S), line2, font=F(_fit(d, line2, 36, 880, False)*S, False), fill=MUTE, anchor='ls')
    _brand(d, w, h)
    d.text(((w-56)*S, (h-54)*S), src, font=F(16*S, False), fill=MUTE, anchor='rm'); _save(im, fn, w, h)
def bars(fn, title, items, src, sub=''):
    """items: [(라벨, 값, 막대 위 글, 강조여부)] 최대 5개"""
    w, h = 1080, 810; S = SCALE; im, d = _canvas(w, h)
    d.rounded_rectangle([48*S, 48*S, (w-48)*S, (h-110)*S], radius=36*S, fill='white')
    ts = _fit(d, title, 40, 880)
    d.text((96*S, 118*S), title, font=F(ts*S), fill=INK, anchor='lm')
    if sub: d.text((96*S, 170*S), sub, font=F(26*S, False), fill=MUTE, anchor='lm')
    n = len(items); top, base = 250, 600; area = 860; gap = area / n; bw = min(130, gap * 0.52)
    mx = max(v for _, v, _, _ in items)
    d.line([96*S, base*S, (96+area)*S, base*S], fill=LINE, width=2*S)
    for k, (lab, v, txt, hl) in enumerate(items):
        cx = 96 + gap * (k + 0.5); y = base - (base - top) * v / mx
        col = ACC if hl else SUB; r = int(min(18, bw/4))
        d.rounded_rectangle([(cx-bw/2)*S, y*S, (cx+bw/2)*S, base*S], radius=r*S, fill=col)
        d.rectangle([(cx-bw/2)*S, (y+r)*S, (cx+bw/2)*S, base*S], fill=col)
        d.text((cx*S, (y-16)*S), txt, font=F(_fit(d, txt, 34, gap-8)*S), fill=INK if hl else MUTE, anchor='ms')
        for j, ln in enumerate(lab.split('\n')):
            d.text((cx*S, (base+42+j*32)*S), ln, font=F(26*S, bool(hl)), fill=INK if hl else MUTE, anchor='ms')
    _brand(d, w, h)
    d.text(((w-56)*S, (h-54)*S), src, font=F(16*S, False), fill=MUTE, anchor='rm'); _save(im, fn, w, h)
