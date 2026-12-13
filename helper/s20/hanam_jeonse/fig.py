import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
fm.fontManager.addfont(B); plt.rcParams['font.family']=fm.FontProperties(fname=B).get_name()
NAVY='#1f3a5f'; GREEN='#2e8b57'; GRAY='#b8c2cc'
f=lambda s:ImageFont.truetype(B,s,index=0)
SRC='국토교통부 전월세 실거래 · 하남시 · 2026.9.1~12.11 계약 · 낭만 부동산 분석 플랫폼'
im=Image.new('RGB',(1080,1080),'white');d=ImageDraw.Draw(im)
d.text((540,160),'하남 전세 아파트',font=f(84),fill=NAVY,anchor='mm')
d.text((540,270),'84㎡ 새 계약 · 5억원 이하',font=f(48),fill='#555',anchor='mm')
d.text((540,520),'6건',font=f(260),fill=GREEN,anchor='mm')
d.text((540,760),'새 계약 174건 가운데',font=f(54),fill=NAVY,anchor='mm')
d.text((540,850),'가운데 값은 7억 5,000만원',font=f(44),fill='#333',anchor='mm')
d.rectangle([0,960,1080,1080],fill=NAVY);d.text((540,1020),'낭만 부동산 분석 플랫폼',font=f(44),fill='white',anchor='mm')
im.save('01.jpg',quality=92)
im=Image.new('RGB',(1080,810),'white');d=ImageDraw.Draw(im)
d.text((60,70),'하남 84㎡ 전세 새 계약 174건',font=f(46),fill=NAVY)
d.text((540,330),'6건',font=f(220),fill=GREEN,anchor='mm')
d.text((540,510),'보증금 5억원 이하',font=f(54),fill='#333',anchor='mm')
d.text((540,610),'덕풍동 3 · 감이동 2 · 창우동 1',font=f(42),fill='#555',anchor='mm')
d.text((1020,780),SRC,font=f(19),fill='#777',anchor='rm')
im.save('02.jpg',quality=92)
def bar(fn,title,labels,vals,colors,txt):
    fig,ax=plt.subplots(figsize=(10.8,8.1),dpi=100)
    b=ax.bar(labels,vals,color=colors,width=0.6)
    for r,s in zip(b,txt): ax.text(r.get_x()+r.get_width()/2,r.get_height()*1.02,s,ha='center',fontsize=26)
    ax.set_title(title,fontsize=30,pad=24,loc='left');ax.set_yticks([])
    for s in ['top','right','left']: ax.spines[s].set_visible(False)
    ax.tick_params(axis='x',labelsize=22);ax.set_ylim(0,max(vals)*1.2)
    fig.text(0.99,0.01,SRC+' · 전용 83~86㎡ · 새 계약',ha='right',fontsize=13,color='#777')
    plt.tight_layout(rect=[0,0.03,1,1]);fig.savefig(fn,pil_kwargs={'quality':92});plt.close()
bar('03.jpg','84㎡ 새 전세, 덕풍 · 신장 · 창우와 위례가 1억 9천 차이',['덕풍·신장\n·창우','감일','미사','위례\n(학암동)'],[6.1,7.5,7.6,8.0],[GREEN,GRAY,GRAY,NAVY],['6억 1,000만','7억 5,000만','7억 6,000만','8억'])
bar('04.jpg','84㎡ 다시 맺은 전세가 새 계약보다 1억 5,150만원 낮습니다',['다시 맺은 계약\n281건','새 계약\n174건'],[5.985,7.5],[GRAY,GREEN],['5억 9,850만','7억 5,000만'])
