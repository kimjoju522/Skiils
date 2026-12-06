# Source generator for the kr-class-presentation SVG roster. Run from repo root: python3 ppt-making/templates/local/tools/build_kr_class_presentation.py
import os
D='ppt-making/templates/local/decks/kr-class-presentation/templates'
os.makedirs(D,exist_ok=True)
F="'Malgun Gothic', Arial, sans-serif"
FN="Arial, 'Malgun Gothic', sans-serif"
BG,INK,PRI,CARD,MUT,LINE='#F1F3F6','#16202F','#1E3A6B','#FFFFFF','#5C6575','#DFE3EA'
def head(layout,name):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
  width="1280" height="720" viewBox="0 0 1280 720"
  data-pptx-master="kr_class_master" data-pptx-master-name="KR Class"
  data-pptx-layout="{layout}" data-pptx-layout-name="{name}">
  <rect id="class-master-background" x="0" y="0" width="1280" height="720" fill="{BG}"
    data-pptx-layer="master" data-pptx-editable="false"/>
'''
def img(id,href,x,y,w,h): return f'''  <image id="{id}" x="{x}" y="{y}" width="{w}" height="{h}" href="../images/{href}" preserveAspectRatio="none"
    data-pptx-layer="layout" data-pptx-editable="false"/>
'''
def rect(id,x,y,w,h,fill,rx=0,stroke=None):
    st=f' stroke="{stroke}" stroke-width="1"' if stroke else ''
    r=f' rx="{rx}"' if rx else ''
    return f'''  <rect id="{id}" x="{x}" y="{y}" width="{w}" height="{h}"{r} fill="{fill}"{st}
    data-pptx-layer="layout" data-pptx-editable="false"/>
'''
def slot(id,ph,b,inner,idx=None):
    i=f' data-pptx-idx="{idx}"' if idx is not None else ''
    return f'''  <g id="{id}-slot" data-pptx-placeholder="{ph}"{i}
    data-pptx-bounds="{b}">
{inner}
  </g>
'''
def text(id,x,y,lines,size,fill=INK,weight=400,anchor=None,lh=None,font=F,ls=None):
    a=f' text-anchor="{anchor}"' if anchor else ''
    l=f' letter-spacing="{ls}"' if ls is not None else ''
    if isinstance(lines,str): lines=[lines]
    lh=lh or round(size*1.4)
    if len(lines)==1 and not isinstance(lines[0],tuple):
        body=lines[0]
    else:
        parts=[]
        for k,ln in enumerate(lines):
            dy='0' if k==0 else str(lh)
            if isinstance(ln,tuple):
                t,attrs=ln[0],ln[1]
                if len(ln)>2: parts.append(f'<tspan{attrs}>{t}</tspan>'); continue
                d='' if 'dy=' in attrs else f' dy="{dy}"'
                parts.append(f'<tspan x="{x}"{d}{attrs}>{t}</tspan>')
            else: parts.append(f'<tspan x="{x}" dy="{dy}">{ln}</tspan>')
        body=''.join(parts)
    return f'''    <text id="{id}-carrier" data-pptx-carrier="true" x="{x}" y="{y}"{a} fill="{fill}"
      font-family="{font}" font-size="{size}" font-weight="{weight}"{l}>{body}</text>'''
def title_bar(prefix,t,y=70):
    return slot(prefix+'-title','title',f'90 {y} 900 64',text(prefix+'-title',90,y+46,t,40,weight=600,ls=-1))+rect(prefix+'-bar',90,y+76,64,4,PRI)
def foot(prefix,num='03'):
    return (slot(prefix+'-footer','footer','90 668 600 24',text(prefix+'-footer',90,686,'미디어와 사회 · 3조',14,MUT),idx=18)+
            slot(prefix+'-num','slide-number','1110 668 80 24',text(prefix+'-num',1190,686,num,14,MUT,anchor='end',font=FN),idx=19))
pages={}
# 01 cover
pages['01_cover.svg']=head('cover','Cover')+img('cover-lens','lens_cover.png',700,-60,620,600)+\
 slot('cover-title','title','90 120 640 190',text('cover-title',90,196,['SNS 사용 시간과','대학생 수면의 관계'],62,weight=700,lh=82,ls=-2))+\
 rect('cover-bar',90,330,88,4,PRI)+\
 slot('cover-subtitle','subtitle','90 356 640 40',text('cover-subtitle',90,384,'설문 124명과 스크린타임 기록으로 본 수면 패턴',22,MUT),idx=1)+\
 slot('cover-info','body','90 556 640 100',text('cover-info',90,578,['과목 · 미디어와 사회','담당 교수 · 김OO 교수님','발표 · 3조 이OO, 박OO, 최OO'],18,MUT,lh=30),idx=2)+'</svg>\n'
# 02 toc
items=['연구 목적','연구 질문과 가설','연구 방법','조사 과정','결과','결론과 느낀 점','출처']
pages['02_toc.svg']=head('agenda','Agenda')+img('toc-lens','lens_corner.png',920,-180,520,428)+\
 title_bar('toc','발표 순서')+\
 slot('toc-items','body','700 180 380 340',text('toc-items',700,206,items,24,lh=46),idx=1)+\
 slot('toc-nums','body','1100 180 90 340',text('toc-nums',1190,206,[f'0{i+1}' for i in range(7)],22,PRI,weight=700,anchor='end',lh=46,font=FN),idx=2)+\
 '</svg>\n'
# 03 chapter
pages['03_chapter.svg']=head('section','Section Header')+img('sec-lens','lens_cover.png',760,180,560,542)+\
 slot('sec-num','body','90 160 400 180',text('sec-num',90,284,'03',120,PRI,weight=700,font=FN,ls=-4),idx=1)+\
 slot('sec-title','title','90 320 800 72',text('sec-title',90,372,'연구 방법',52,weight=700,ls=-2))+\
 rect('sec-bar',90,410,88,4,PRI)+\
 slot('sec-sub','subtitle','90 436 800 40',text('sec-sub',90,464,'설문 조사와 스크린타임 기록을 함께 썼어요',22,MUT),idx=2)+'</svg>\n'
# 04 content (result: number + chart)
chart='''    <g id="content-chart">
      <rect id="content-chart-card" x="600" y="190" width="590" height="420" rx="14" fill="#FFFFFF"/>
      <text id="content-chart-title" x="632" y="236" fill="#16202F" font-family="FONT" font-size="18" font-weight="700">취침 전 SNS 사용 시간별 평균 수면</text>
      <line id="content-grid-1" x1="632" y1="320" x2="1158" y2="320" stroke="#DFE3EA" stroke-width="1"/>
      <line id="content-grid-2" x1="632" y1="420" x2="1158" y2="420" stroke="#DFE3EA" stroke-width="1"/>
      <line id="content-grid-3" x1="632" y1="520" x2="1158" y2="520" stroke="#DFE3EA" stroke-width="1"/>
      <path id="content-chart-line" d="M652,330 C780,345 860,385 900,420 S1060,520 1138,540" fill="none" stroke="#1E3A6B" stroke-width="4"/>
      <circle id="content-dot-1" cx="652" cy="330" r="7" fill="#1E3A6B"/>
      <circle id="content-dot-2" cx="900" cy="420" r="7" fill="#1E3A6B"/>
      <circle id="content-dot-3" cx="1138" cy="540" r="9" fill="#1E3A6B"/>
      <text id="content-x-1" x="652" y="582" text-anchor="middle" fill="#5C6575" font-family="FONT" font-size="14">30분 미만</text>
      <text id="content-x-2" x="900" y="582" text-anchor="middle" fill="#5C6575" font-family="FONT" font-size="14">30분~1시간</text>
      <text id="content-x-3" x="1138" y="582" text-anchor="middle" fill="#5C6575" font-family="FONT" font-size="14">1시간 이상</text>
    </g>'''.replace('FONT',F)
pages['04_content.svg']=head('content','Title and Content')+img('content-lens','lens_corner.png',960,450,480,394)+\
 title_bar('content','결과')+\
 slot('content-key','body','90 180 460 160',text('content-key',90,296,['73',('%',' font-size="60"','inline')],108,INK,weight=700,font=FN,ls=-4),idx=1)+\
 slot('content-body','body','90 340 470 270',text('content-body',90,368,[('자기 전 1시간 이상 SNS를 쓴',' font-weight="700" fill="#16202F"'),('학생의 수면 시간이 짧았어요',' font-weight="700" fill="#16202F"'),('· 평균 수면 5.6시간 vs 6.9시간',' dy="60"'),'· 가설 1을 지지하는 결과'],22,MUT,lh=36),idx=2)+\
 f'''  <g id="content-object-slot" data-pptx-placeholder="object" data-pptx-idx="3" data-pptx-binding="proxy"
    data-pptx-bounds="600 190 590 420">
{chart}
  </g>
'''+foot('content','04')+'</svg>\n'
# 05 research question
pages['05_research_question.svg']=head('question','Research Question')+img('rq-lens','lens_corner.png',940,-170,520,428)+\
 title_bar('rq','연구 질문과 가설')+\
 slot('rq-question','body','90 196 1100 110',text('rq-question',90,240,['자기 전 SNS 사용 시간이 길수록','대학생의 수면 시간은 짧아질까?'],34,INK,weight=700,lh=48,ls=-1),idx=1)+\
 rect('rq-card-1',90,350,535,270,CARD,14)+rect('rq-card-2',655,350,535,270,CARD,14)+\
 slot('rq-h1','body','122 380 470 220',text('rq-h1',122,414,[('가설 1',' fill="#1E3A6B" font-weight="700" font-size="18"'),('취침 전 1시간 이상 SNS를 쓰면',' fill="#16202F" font-weight="700" font-size="24" dy="44"'),('평균 수면 시간이 1시간 이상 줄어든다.',' fill="#16202F" font-weight="700" font-size="24"')],22,lh=36),idx=2)+\
 slot('rq-h2','body','687 380 470 220',text('rq-h2',687,414,[('가설 2',' fill="#1E3A6B" font-weight="700" font-size="18"'),('짧은 영상 위주 사용이',' fill="#16202F" font-weight="700" font-size="24" dy="44"'),('잠드는 시간을 더 늦춘다.',' fill="#16202F" font-weight="700" font-size="24"')],22,lh=36),idx=3)+\
 foot('rq','05')+'</svg>\n'
# 06 process steps
cards=[('01','설문 조사',['재학생 124명 대상','온라인 설문']),('02','사용 기록',['스크린타임','일주일 기록 수집']),('03','문헌 조사',['수면 관련 논문','5편 비교']),('04','분석',['사용 시간대별','수면 시간 비교'])]
w=(1100-3*18)/4
s=head('process','Process Steps')+title_bar('proc','연구 방법')
for k,(n,h,p) in enumerate(cards):
    x=round(90+k*(w+18),2); last=k==3
    s+=rect(f'proc-card-{k+1}',x,200,round(w,2),340,PRI if last else CARD,14)
    nc='#AFC2E3' if last else PRI; hc='#FFFFFF' if last else INK; pc='#D6DEEC' if last else MUT
    s+=slot(f'proc-num-{k+1}','body',f'{round(x+28,2)} 228 {round(w-56,2)} 40',text(f'proc-num-{k+1}',round(x+28,2),256,n,22,nc,weight=700,font=FN),idx=k*2+1)
    s+=slot(f'proc-step-{k+1}','body',f'{round(x+28,2)} 330 {round(w-56,2)} 180',text(f'proc-step-{k+1}',round(x+28,2),362,[(h,f' fill="{hc}" font-weight="700" font-size="30"'),(p[0],f' fill="{pc}" font-size="19" dy="46"'),(p[1],f' fill="{pc}" font-size="19"')],19,lh=30),idx=k*2+2)
pages['06_process_steps.svg']=s+foot('proc','06')+'</svg>\n'
# 07 sources
src=['[1] 한국언론진흥재단 (2024). 2024 소셜미디어 이용자 조사.','[2] 대한수면학회 (2023). 대학생 수면 실태 보고서.','[3] Hale, L. et al. (2019). Media use and sleep in teenagers. Sleep Medicine Reviews.','[4] 3조 자체 설문 (2026.10). 재학생 124명, 온라인.','[5] 스크린타임 기록 (2026.10.07–10.13). 조원 및 참여자 12명.']
pages['07_sources.svg']=head('sources','Sources')+title_bar('src','출처')+rect('src-card',90,190,1100,430,CARD,14)+\
 slot('src-list','body','126 222 1028 370',text('src-list',126,256,src,19,INK,lh=52),idx=1)+foot('src','07')+'</svg>\n'
# 08 ending
pages['08_ending.svg']=head('closing','Closing')+img('end-lens','lens_cover.png',700,-60,620,600)+\
 slot('end-title','title','90 214 700 120',text('end-title',90,300,'감사합니다',72,weight=700,ls=-3))+\
 rect('end-bar',90,340,88,4,PRI)+\
 slot('end-sub','subtitle','90 366 700 40',text('end-sub',90,394,'궁금한 점을 편하게 질문해 주세요',24,MUT),idx=1)+\
 slot('end-info','body','90 600 700 40',text('end-info',90,626,'미디어와 사회 · 3조 이OO, 박OO, 최OO',18,MUT),idx=2)+'</svg>\n'
import re
def order(c):
    i=c.index('data-pptx-layer="master" data-pptx-editable="false"/>\n')+len('data-pptx-layer="master" data-pptx-editable="false"/>\n')
    h,body=c[:i],c[i:].replace('</svg>\n','')
    blocks=re.split(r'(?m)^(?=  <(?:image|rect|g) )',body)
    blocks=[b for b in blocks if b.strip()]
    atoms=[b for b in blocks if b.startswith('  <image') or b.startswith('  <rect')]
    rest=[b for b in blocks if b not in atoms]
    return h+''.join(atoms)+''.join(rest)+'</svg>\n'
for n,c in pages.items():
    open(os.path.join(D,n),'w',encoding='utf-8').write(order(c))
print(len(pages))
