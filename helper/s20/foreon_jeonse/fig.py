import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
fm.fontManager.addfont(B); plt.rcParams['font.family']=fm.FontProperties(fname=B).get_name()
NAVY='#1f3a5f'; GREEN='#2e8b57'; GRAY='#b8c2cc'
f=lambda s:ImageFont.truetype(B,s,index=0)
im=Image.new('RGB',(1080,1080),'white');d=ImageDraw.Draw(im)
d.text((540,160),'올림픽파크포레온 전세',font=f(80),fill=NAVY,anchor='mm')
d.text((540,270),'같은 84㎡ · 갱신과 새 계약',font=f(46),fill='#555',anchor='mm')
d.text((540,510),'5억 6천',font=f(210),fill=GREEN,anchor='mm')
d.text((540,660),'차이',font=f(70),fill=NAVY,anchor='mm')
d.text((540,800),'갱신 9억 8,700  ·  새 계약 15억 5천',font=f(46),fill='#333',anchor='mm')
d.rectangle([0,960,1080,1080],fill=NAVY);d.text((540,1020),'낭만 부동산 분석 플랫폼',font=f(44),fill='white',anchor='mm')
im.save('01.jpg',quality=92)
def bar(fn,title,labels,vals,colors,txt):
    fig,ax=plt.subplots(figsize=(10.8,8.1),dpi=100)
    b=ax.bar(labels,vals,color=colors,width=0.6)
    for r,s in zip(b,txt): ax.text(r.get_x()+r.get_width()/2,r.get_height()*1.02,s,ha='center',fontsize=26)
    ax.set_title(title,fontsize=30,pad=24,loc='left');ax.set_yticks([])
    for s in ['top','right','left']: ax.spines[s].set_visible(False)
    ax.tick_params(axis='x',labelsize=22);ax.set_ylim(0,max(vals)*1.2)
    fig.text(0.99,0.01,'국토교통부 전월세 실거래 · 2026.9.1~12.11 계약 · 전용 80~86㎡ · 낭만 부동산 분석 플랫폼',ha='right',fontsize=13,color='#777')
    plt.tight_layout(rect=[0,0.03,1,1]);fig.savefig(fn,pil_kwargs={'quality':92});plt.close()
bar('02.jpg','84㎡ 새 계약이 갱신보다 5억 6,300만원 비쌉니다',['다시 맺은 계약\n127건','새 계약\n24건'],[9.87,15.5],[GRAY,GREEN],['9억 8,700만','15억 5,000만'])
im=Image.new('RGB',(1080,810),'white');d=ImageDraw.Draw(im)
d.text((60,70),'84㎡ 다시 맺은 계약 127건',font=f(46),fill=NAVY)
d.text((540,330),'113건',font=f(200),fill=GREEN,anchor='mm')
d.text((540,500),'보증금이 5% 안에서 올랐습니다',font=f(50),fill='#333',anchor='mm')
d.text((540,600),'갱신요구권 쓴 계약 111건 · 가운데 인상률 5.0%',font=f(38),fill='#555',anchor='mm')
d.text((1020,780),'국토교통부 전월세 실거래 · 낭만 부동산 분석 플랫폼',font=f(20),fill='#777',anchor='rm')
im.save('03.jpg',quality=92)
bar('04.jpg','갱신과 새 계약 차이, 포레온이 다른 대단지의 2~4배',['올림픽\n파크포레온','고덕\n그라시움','헬리오\n시티','잠실\n엘스'],[5.63,2.94,1.85,1.4],[GREEN,GRAY,GRAY,GRAY],['5억 6,300만','2억 9,425만','1억 8,500만','1억 4,000만'])
