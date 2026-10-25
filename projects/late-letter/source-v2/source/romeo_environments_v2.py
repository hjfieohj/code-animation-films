"""Painted SVG sets for the second Romeo & Juliet film.

1920 x 1080, independently namespaced gradients, three parallax layers.
Only standard SVG is used; no bitmap, browser, external font, or filter dependency.
"""
import math

def p(d,f='none',s='none',w=1,ex=''):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def rect(x,y,w,h,f,r=0,s='none',sw=1,ex=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def ell(x,y,rx,ry,f,ex=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {ex}/>'
def grp(id,b,extra=''):
    return f'<g id="{id}" {extra}>{b}</g>'
def tr(b,x=0,y=0,sc=1):
    return f'<g transform="translate({x} {y}) scale({sc})">{b}</g>'
def lg(z,name,a,b,x1='0%',y1='0%',x2='100%',y2='100%'):
    return f'<linearGradient id="{z}-ev-{name}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def rg(z,name,a,opacity=.35):
    return f'<radialGradient id="{z}-ev-{name}"><stop stop-color="{a}" stop-opacity="{opacity}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>'
def c(z,n): return f'url(#{z}-ev-{n})'
def envdefs(z,night=False):
    b=lg(z,'sky','#142a42' if night else '#778f9f','#8e7c83' if night else '#efc595','0%','0%','0%','100%')
    for name,a,b2 in [('stone','#d0b99b','#75695e'),('white','#e0ceb0','#9a8b73'),('wall','#cbb18b','#7e7667'),('shadow','#5a5a59','#2d3842'),('water','#78929a','#293d4e'),('nightwater','#435d70','#172a3b'),('wine','#955651','#3f2637'),('blue','#374c65','#162c3c'),('leaf','#66806a','#243d37'),('gold','#e5c67f','#8a673a'),('wood','#70523b','#2e2928'),('marble','#b7af9b','#6c6c66'),('nightstone','#7e8384','#3b4650'),('glass','#54757c','#172c42'),('floor','#77776c','#333c43')]:
        b+=lg(z,name,a,b2)
    b+=rg(z,'glow','#ffcf83',.35)+rg(z,'moon','#c3d8dd',.19)+rg(z,'shade','#0b1823',.6)
    return '<defs>'+b+'</defs>'
def layer(z,name,b):return grp(z+'-env-'+name,b)
def arch(x,y,w,h,fill,stroke='#9f8f75',sw=3):
    return p(f'M{x} {y+h} V{y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} V{y+h}Z',fill,stroke,sw)
def arch_ring(x,y,w,h,color,sw=14):
    return p(f'M{x} {y+h} V{y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} V{y+h}',s=color,w=sw)
def masonry(x,y,w,h,unit=92,row=54,dark=False):
    b='';ink='#172b38' if dark else '#5f625a';lit='#b6c0be' if dark else '#fff3d6'
    for j in range(int(h/row)+1):
        yy=y+j*row;b+=p(f'M{x} {yy} H{x+w}',s=ink,w=1,ex='opacity=".16"')
        if j: b+=p(f'M{x} {yy+1.5} H{x+w}',s=lit,w=.8,ex='opacity=".09"')
        for i in range(int(w/unit)):
            xx=x+(i+.5*(j%2))*unit
            if xx<x+w: b+=p(f'M{xx} {yy} V{min(y+h,yy+row)}',s=ink,w=1,ex='opacity=".12"')
    return b
def window(z,x,y,w=75,h=120,lit=False,night=False):
    b=arch(x-8,y-7,w+16,h+15,'none','#c5b798' if not night else '#717c7f',5)
    b+=arch(x,y,w,h,'#d6b783' if lit else c(z,'glass'),sw=0)
    b+=p(f'M{x+w/2} {y+8} V{y+h} M{x+2} {y+h*.6} H{x+w-2}',s='#665f51' if lit else '#839397',w=2,ex='opacity=".7"')
    b+=rect(x-10,y+h-1,w+20,10,'#a3967e' if not night else '#657075',2)
    return b
def candle(z,id,x,y,sc=1):
    b=ell(0,-20,76,108,c(z,'glow'))+p('M-5 -9 H5 L6 38 H-6Z','#e4d6ac')
    b+=p('M-6 1 Q0 5 6 1 M2 -5 V14',s='#f8ebc6',w=1.5)
    b+=p('M0 39 V53 M-17 55 Q0 48 17 55 M-12 58 H12',s=c(z,'gold'),w=4)
    flame=p('M0 -35 C-13 -19 -8 -9 0 -9 C8 -10 11 -21 0 -35Z','#efb45b')+p('M0 -25 C-5 -16 -4 -11 0 -10 C6 -14 3 -19 0 -25Z','#fff0b8')
    b+=grp(id+'-flame',flame)
    return tr(b,x,y,sc)
def column(z,id,x,y,h=760,w=85,dark=False):
    body=rect(-w/2,20,w,h-30,c(z,'nightstone' if dark else 'stone'),4)
    for k in range(6):
        xx=-w*.38+k*w*.15
        body+=p(f'M{xx:.2f} 45 V{h-30}',s='#d5c3a6' if not dark else '#a0acad',w=2,ex='opacity=".25"')
        body+=p(f'M{xx+4:.2f} 45 V{h-30}',s='#2c3337',w=2,ex='opacity=".17"')
    body+=rect(-w/2-20,-12,w+40,19,c(z,'white'),3)+rect(-w/2-11,6,w+22,19,c(z,'stone'),2)
    body+=p(f'M{-w/2-15} 25 Q{-w/2+2} 10 {-w/2+10} 30 H{w/2-10} Q{w/2-2} 10 {w/2+15} 25',s='#c7b492',w=5)
    body+=rect(-w/2-10,h-15,w+20,17,c(z,'stone'),2)+rect(-w/2-22,h+2,w+44,23,c(z,'white'),3)
    return tr(grp(id,body),x,y)
def floor(z,horizon=780,dark=False,checker=False):
    b=rect(-100,horizon,2120,1080-horizon,c(z,'floor' if dark else 'marble'))
    rows=[horizon,horizon+15,horizon+40,horizon+78,horizon+132,horizon+211,1080]
    # Vanishing point at (965, 430) gives convincing floor scale.
    for j in range(len(rows)-1):
        y1,y2=rows[j:j+2]
        for i in range(-10,11):
            x1=960+i*(y1-430)*.23;x2=960+i*(y2-430)*.23
            nx1=960+(i+1)*(y1-430)*.23;nx2=960+(i+1)*(y2-430)*.23
            col=('#343e43' if dark else '#c1b69d') if checker and (i+j)%2 else ('#586268' if dark else '#958d7e')
            b+=p(f'M{x1:.1f} {y1} H{nx1:.1f} L{nx2:.1f} {y2} H{x2:.1f}Z',col,'#202c32' if dark else '#716d64',.65,ex='opacity=".68"')
            if (i+j)%5==0:b+=p(f'M{x1+7:.1f} {y1+3} l{(nx1-x1)*.4:.1f} {(y2-y1)*.15:.1f} l-5 {(y2-y1)*.6:.1f}',s='#e1dac2',w=.5,ex='opacity=".22"')
    return b
def cloudbank(z,night=False):
    b=''
    for i in range(7):
        x=-150+i*340;y=150+(i%3)*42
        b+=p(f'M{x} {y} C{x+95} {y-48} {x+148} {y-44} {x+205} {y-27} C{x+267} {y-52} {x+340} {y-9} {x+420} {y} Q{x+209} {y+21} {x} {y}Z','#a8a2a0' if night else '#f5dfbd',ex=f'opacity="{.08 if night else .16}"')
    return grp(z+'-clouds',b)
def cypress(z,x,y,sc=1,col=None):
    col=col or '#263e3c'
    b=p('M-4 0 L-7 -250 L7 -250 L5 0Z','#353d36')
    b+=p('M0 -342 C-17 -305 -17 -261 -28 -226 C-46 -176 -41 -65 -6 -36 C28 -42 39 -114 31 -184 C21 -225 20 -294 0 -342Z',col)
    b+=p('M-4 -305 Q-20 -214 -11 -89 M6 -277 Q18 -184 11 -66',s='#65725b',w=2,ex='opacity=".2"')
    return tr(b,x,y,sc)
def foliage(z,id,x,y,sc=1,roses=False,light=False):
    b=''
    for k in range(8):
        xx=-130+k*37;end=-100-(k*53)%155
        b+=p(f'M0 20 Q{xx*.55} -50 {xx} {end}',s='#354b3d',w=3)
        for j in range(4):
            yy=end+j*32;cx=xx*(1-j*.12)
            b+=p(f'M{cx} {yy} q-20 -24 -35 -8 q4 28 35 8 q18 -20 30 -7 q-1 26 -30 7Z','#526b50' if (j+k)%3==0 else '#2a443e',s='#647659' if light else '#243c34',w=.65)
        if roses and k%2==0:
            b+=ell(xx,end-4,12,9,'#a16b68')+p(f'M{xx-8} {end-5} q8 -11 17 0 q-14 9 -17 0 M{xx-3} {end-7} q8 3 5 8',s='#dda393',w=1.5)
    return tr(grp(id,b),x,y,sc)
def building(z,x,y,w,h,col='#a69b85',night=False,tower=False):
    depth=w*.23;b=p(f'M{x} {y} H{x+w} V{y+h} H{x}Z',col)
    b+=p(f'M{x+w} {y} L{x+w+depth} {y+depth*.45} V{y+h} H{x+w}Z','#565e60' if night else '#817c70')
    b+=p(f'M{x-7} {y} L{x+w*.43} {y-43} L{x+w+depth+5} {y+depth*.45} L{x+w} {y+7}Z','#3d4552' if night else '#936b55')
    b+=p(f'M{x-7} {y} H{x+w+2}',s='#c2aa87' if not night else '#788085',w=4)
    if tower:
        b+=rect(x-8,y-6,w+16,13,'#a79c82' if not night else '#586572')
        for k in range(5):b+=rect(x-8+k*(w+8)/4,y-21,12,17,col)
    else:
        for k in range(5):
            xx=x+k*w/5;b+=p(f'M{xx} {y-3} l{w*.31} -24',s='#c29870' if not night else '#596574',w=1,ex='opacity=".3"')
    nr=max(1,int(h/92));nc=max(1,int(w/45))
    for j in range(nr):
        for i in range(nc):
            xx=x+15+i*(w-23)/nc;yy=y+24+j*80;ww=min(26,w/nc-17)
            b+=arch(xx,yy,ww,43,'#d9b77c' if night and (i+j)%5==0 else '#314753',sw=0)
            b+=rect(xx-3,yy+44,ww+6,3,'#c1b194' if not night else '#69757b')
    for j in range(1,nr):b+=p(f'M{x} {y+j*80+9} H{x+w}',s='#d6c5a6' if not night else '#73808a',w=1.5,ex='opacity=".3"')
    b+=p(f'M{x+w-7} {y+13} V{y+h}',s='#303f45',w=2,ex='opacity=".16"')
    return b
def city(z,night=False):
    far=rect(-100,-100,2120,1280,c(z,'sky'))+cloudbank(z,night)
    far+=ell(1460,220,220,170,c(z,'moon' if night else 'glow'))
    if night:far+=ell(1460,220,42,42,'#dedec6')+ell(1448,211,4,9,'#c6ceb9',ex='opacity=".3"')
    far+=p('M-100 612 Q90 533 263 554 Q430 423 603 543 Q822 445 993 506 Q1220 430 1408 529 Q1670 407 2020 566 V760 H-100Z','#52677c' if night else '#879598')
    far+=p('M-100 645 Q200 572 450 614 Q700 526 890 583 Q1170 500 1390 588 Q1710 531 2020 633 V800 H-100Z','#42576b' if night else '#93998d')
    for i in range(14):
        x=-70+i*155;h=70+(i*37)%105;far+=building(z,x,710-h,120,h,'#647483' if night else '#b3a88f',night)
    mid=''
    # Unequal blocks and a dominant campanile replace the former repeated toy houses.
    for x,w,h in [(0,185,255),(163,126,330),(300,203,244),(505,160,306),(691,192,212),(936,180,260),(1100,152,336),(1255,235,256),(1490,180,312),(1680,250,268)]:
        mid+=building(z,x,860-h,w,h,'#5b6974' if night else ['#b3a386','#c1af90','#9f9b87'][int(x)%3],night)
    # Palazzo tower, arched belfry, roof line and clock stone medallion.
    mid+=building(z,680,338,112,460,'#7c858b' if night else '#c6b38e',night,True)
    mid+=rect(669,309,134,38,'#747e83' if night else '#b5a485')+p('M660 310 L736 257 L812 310Z','#454d5b' if night else '#946d54')
    for xx in [691,727,763]:mid+=arch(xx,350,22,63,'#253b49',sw=0)
    mid+=ell(736,475,30,30,'#aaa68e' if night else '#d1c09c')+ell(736,475,24,24,'none',ex='stroke="#6c7067" stroke-width="1.5"')+p('M736 455 V475 L749 483',s='#4e5e61',w=2)
    # Domed church behind the waterfront.
    mid+=rect(1290,497,186,257,'#828a8d' if night else '#c7baa0')+p('M1280 506 C1280 408 1322 371 1381 358 C1447 381 1481 418 1487 506Z','#4e6673' if night else '#849b91')
    for k in range(5):mid+=p(f'M1381 365 Q{1296+k*42} 407 {1290+k*46} 503',s='#bbbd9f',w=2,ex='opacity=".35"')
    mid+=rect(1369,334,25,34,'#86908a')+p('M1382 309 V335 M1371 317 H1392',s='#8f9a8f',w=3)
    river=rect(-100,860,2120,320,c(z,'nightwater' if night else 'water'))
    for i in range(40):
        xx=(i*337)%2110-100;yy=884+(i*43)%210;ww=32+(i*71)%210
        river+=p(f'M{xx} {yy} q{ww*.35} -3 {ww} 0',s='#a9c0c3' if night else '#d3c9a9',w=1.1+(i%3)*.6,ex=f'opacity="{.08+(i%4)*.035}"')
    mid+=grp(z+'-water',river)
    # Stone arch bridge over the river, with radial voussoirs and rail blocks.
    bridge=p('M-60 911 Q875 700 2010 882 L2010 958 Q880 802 -60 1014Z','#655e58' if night else '#a69075')
    for i in range(8):
        xx=55+i*250;top=877-83*math.sin((i+.5)/8*math.pi);ww=180
        bridge+=arch(xx,top,ww,194,c(z,'nightwater' if night else 'water'),stroke='#a1a18f' if night else '#c8b796',sw=12)
        cx=xx+ww/2;cy=top+ww/2
        for a in range(0,181,22):
            ra=math.radians(a);x1=cx+96*math.cos(ra);y1=cy-96*math.sin(ra);x2=cx+110*math.cos(ra);y2=cy-110*math.sin(ra)
            bridge+=p(f'M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}',s='#454c4d',w=1.5,ex='opacity=".5"')
    bridge+=p('M-60 895 Q875 685 2010 866',s='#c8b99b' if not night else '#8b9897',w=13)+p('M-60 913 Q875 703 2010 884',s='#3c4d54',w=4,ex='opacity=".45"')
    for i in range(24):
        xx=i*86;yy=893-85*math.sin((xx/2000)*math.pi)
        bridge+=rect(xx,yy-20,17,27,'#b9a78a' if not night else '#7a8688',2)
    mid+=bridge
    front=p('M-100 1080 V976 Q115 928 264 972 L351 1080Z','#283c3d' if night else '#4f5b4e')
    front+=cypress(z,55,1050,1.75,'#203638' if night else '#3a5147')+foliage(z,z+'-river-leaves',185,1095,1.4,False)
    front+=p('M1580 1080 L1670 1019 L2020 1005 V1080Z','#32474a' if night else '#5d665c')
    return envdefs(z,night)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def _arabesque(x,y,w,sc=1,color='#c6aa78'):
    b=''
    for i in range(int(w/52)):
        xx=x+i*52;b+=p(f'M{xx} {y} q26 -22 52 0 q-26 22 -52 0 M{xx+26} {y-12} v24',s=color,w=1,ex='opacity=".48"')
    return b
def dancer(id,x,y,sc=1,female=False,color='#716a5b',flip=False):
    # Distinct small background gesture, rather than duplicate foreground rigs.
    b=ell(0,2,33,7,'#1b252b',ex='opacity=".25"')
    if female:
        b+=p('M-13 -94 Q-22 -61 -43 -5 Q0 10 41 -3 L12 -94Z',color)+p('M-10 -91 L-21 -8 M4 -94 L18 -7',s='#bcb296',w=2,ex='opacity=".35"')
    else:b+=p('M-13 -95 L-16 -50 L-25 -2 H-13 L4 -52 L15 -1 H26 L18 -96Z','#303b42')
    b+=p('M-22 -145 Q0 -153 22 -145 L15 -94 Q0 -85 -15 -95Z',color)
    b+=p('M-20 -140 Q-43 -114 -57 -123 M20 -140 Q42 -156 58 -154',s=color,w=12)+p('M-57 -123 L-62 -124 M58 -154 L65 -157',s='#a38a72',w=6)
    b+=p('M-4 -160 V-148 H6 V-161Z','#b1957a')+ell(0,-174,14,20,'#b79b7c')+p('M-14 -176 Q-18 -199 6 -197 Q18 -190 14 -173 L8 -183 L-10 -181Z','#453933')
    if female:b+=p('M-14 -179 Q-18 -145 -7 -140',s='#493832',w=9)
    return tr(grp(id,b),x,y,sc if not flip else 1) if not flip else f'<g transform="translate({x} {y}) scale({-sc} {sc})">{grp(id,b)}</g>'
def hall(z):
    far=rect(-100,-100,2120,1280,'#272e37')
    far+=p('M-60 -30 H1980 L1700 750 H210Z','#6f6556')+rect(160,100,1600,726,c(z,'wall'))
    # Continuous cornice and receding coffered ceiling.
    far+=p('M-20 0 L250 235 H1665 L1940 0Z','#4e423b')
    for j,(yt,yb) in enumerate([(0,48),(52,104),(109,162),(167,216)]):
        shrink=j*56
        for i in range(7):
            x=105+i*250;far+=p(f'M{x+shrink} {yt} H{x+224-shrink*.3} L{x+205-shrink*.2} {yb} H{x+shrink+18}Z','#635344','#af9260',2)
            far+=ell(x+110+shrink*.22,(yt+yb)/2,20-j*2,6,'#9b8056',ex='opacity=".6"')
    far+=rect(122,221,1677,28,'#a68c62')+rect(118,251,1687,10,'#d0b38b')+_arabesque(160,236,1600)
    for i,x in enumerate([265,752,1239]):
        far+=arch(x,282,338,478,c(z,'blue'),stroke='#ccb38b',sw=12)
        sky=p(f'M{x+8} 466 Q{x+175} 387 {x+330} 449 V751 H{x+8}Z','#5e7080')
        sky+=building(z,x+18,605,90,143,'#4f5961',True)+building(z,x+114,573,119,175,'#56616b',True)+building(z,x+232,632,87,116,'#475460',True)
        far+=sky+ell(x+235,371,13,13,'#e2d7bc',ex='opacity=".72"')
        far+=p(f'M{x+168} 300 V756 M{x+8} 505 H{x+331}',s='#b29f80',w=7)
        for k in range(5):far+=p(f'M{x+15+k*65} 515 V747',s='#a8997b',w=2,ex='opacity=".8"')
        far+=rect(x-9,754,356,19,'#c4ac85',2)
    far+=p('M170 803 H1760 V830 H170Z','#4e473e')
    # Painted niches and an aged fresco strip between window openings.
    for x in [147,638,1126,1618]:
        far+=arch(x,337,93,352,'#9a896c',stroke='#cbb58d',sw=5)
        far+=ell(x+47,412,16,23,'#c7b695',ex='opacity=".5"')+p(f'M{x+30} 441 Q{x+45} 428 {x+63} 441 L{x+75} 640 Q{x+46} 658 {x+15} 640Z','#c8b493',ex='opacity=".42"')
        far+=p(f'M{x+34} 463 L{x+24} 590 M{x+57} 466 L{x+65} 609',s='#6f6c5d',w=2,ex='opacity=".28"')
        far+=rect(x+9,652,77,19,'#b7a380')
    mid=floor(z,810,False,True)
    # Floor inlays, reflection and wrought-metal chandeliers.
    mid+=p('M480 1080 L700 810 H1220 L1440 1080',s='#d8c6a4',w=6,ex='opacity=".35"')
    for i,xx in enumerate([375,960,1545]):
        cc=p('M0 -160 V-4 M-123 4 Q0 70 123 4 M-84 -17 Q0 36 84 -17',s=c(z,'gold'),w=5)
        cc+=ell(0,19,126,12,'none',ex='stroke="#b79b5c" stroke-width="3"')+p('M0 -15 L-24 5 L0 31 L24 5Z',c(z,'gold'))
        for j in range(7):cc+=candle(z,f'{z}-ch{i}-{j}',-111+j*37,-13+(abs(3-j)*-3),.63)
        mid+=tr(grp(z+'-chandelier'+str(i),cc),xx,215,.85)
    # Peripheral couples keep the central performance space open.
    guests=''
    pairs=[(260,808,.74),(640,821,.64),(1455,815,.72)]
    for i,(xx,yy,sc) in enumerate(pairs):
        guests+=dancer(z+'-dancer'+str(i*2),xx,yy,sc,False,['#68717a','#6e6253','#5c706d'][i])
        guests+=dancer(z+'-dancer'+str(i*2+1),xx+65,yy-4,sc,True,['#916b61','#8b856f','#756f87'][i],True)
    mid+=grp(z+'-dancers',guests,extra='opacity=".77"')
    # Deep burgundy drapes held in gold cords; folds have lit and shadow planes.
    for side in [0,1]:
        b=p('M90 264 H243 Q214 419 160 515 Q113 486 79 471Z',c(z,'wine'))+p('M90 264 Q116 403 120 476 M129 264 Q145 409 149 494 M176 264 Q166 410 163 492',s='#ba7770',w=3,ex='opacity=".36"')
        b+=p('M80 469 Q120 505 170 513',s='#c2a06b',w=7)+p('M162 508 Q198 554 184 604',s='#d2b477',w=3)+ell(184,607,6,13,'#be9b61')
        mid+=f'<g transform="translate({1920 if side else 0} 0) scale({-1 if side else 1} 1)">{grp(z+'-hall-drape'+str(side),b)}</g>'
    front=''
    for x in [70,1850]:front+=column(z,z+'-column'+str(x),x,206,870,120)
    front+=p('M0 1046 Q960 979 1920 1046 V1080 H0Z','#222b32',ex='opacity=".4"')
    front+=p('M0 840 H180 L242 893 H-30Z','#735840')+p('M0 891 H242 L230 935 H0Z',c(z,'wine'))
    for k in range(4):
        x=34+k*40;front+=p(f'M{x-9} 821 Q{x} 848 {x+9} 821 M{x} 836 V857 M{x-8} 859 H{x+8}',s='#c6a46b',w=2)
    return envdefs(z,True)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def balcony_rail(z):
    b=p('M958 634 L1758 634 L1778 660 H938Z',c(z,'white'))+rect(958,658,800,26,c(z,'stone'))
    b+=rect(958,789,800,32,c(z,'stone'))+p('M940 822 H1775 L1740 853 H975Z','#4e5b62')
    for i in range(13):
        x=984+i*61;b+=p(f'M{x} 683 h28 v16 q-14 15 -7 32 q21 19 7 35 v22 h-28 v-22 q-14 -16 7 -35 q7 -17 -7 -32Z',c(z,'stone'))
        b+=p(f'M{x+8} 689 V702 Q{x+21} 720 {x+12} 737 V779',s='#d2c5a9',w=2,ex='opacity=".45"')
    b+=p('M958 637 H1758',s='#e0ceb1',w=4)+p('M959 685 H1755 M959 787 H1755',s='#293a44',w=2,ex='opacity=".5"')
    b+=p('M1030 853 Q1068 897 1104 852 M1624 853 Q1660 897 1695 852',s='#718083',w=13)
    return b
def garden(z,balcony=True):
    far=rect(-100,-100,2120,1280,c(z,'sky'))+cloudbank(z,True)
    far+=ell(443,200,175,165,c(z,'moon'))+ell(443,200,39,39,'#dedfca')
    for k in range(31):
        xx=(k*173)%910;yy=95+(k*97)%330
        far+=ell(xx,yy,.6+k%2,.6+k%2,'#d6dfd4',ex=f'opacity="{.18+(k%4)*.1}"')
    far+=p('M-100 690 Q160 520 389 613 Q580 504 885 596 V1080 H-100Z','#263e50')
    for x,y,w,h in [(10,594,157,280),(185,534,119,340),(315,612,169,262),(505,560,141,314),(663,603,140,270)]:far+=building(z,x,y,w,h,'#41566a',True)
    far+=cypress(z,117,931,1.5,'#172e35')+cypress(z,736,951,1.44,'#1e373e')
    # Right facade is an actual building volume, with masonry and projection.
    mid=p('M839 74 H1895 L2005 122 V1040 H838Z',c(z,'nightstone'))+p('M1880 70 L2020 122 V1040 H1880Z','#263d4b')
    mid+=masonry(848,116,1030,900,126,74,True)
    mid+=p('M815 76 H1910 L1936 110 H800Z','#a0a193')+rect(830,111,1074,27,'#626e73')+p('M850 142 H1870',s='#b4b6a5',w=4,ex='opacity=".45"')
    mid+=rect(914,182,46,700,c(z,'nightstone'))+rect(1787,182,48,700,c(z,'nightstone'))
    for x in [912,1785]:mid+=rect(x-12,179,70,21,'#929c97')+rect(x-12,864,70,22,'#7a898a')
    mid+=arch(1095,127,475,463,'#23303d',stroke='#aba98f',sw=18)+arch(1110,142,445,445,c(z,'wood'),stroke='#d1bea1',sw=3)
    mid+=p('M1120 569 L1354 376 H1547 V583 H1120Z','#a38059',ex='opacity=".33"')+ell(1360,450,185,235,c(z,'glow'))
    mid+=p('M1084 145 L1332 58 L1580 145 H1547 L1332 84 L1114 145Z','#949c96')
    mid+=p('M1118 145 Q1188 282 1118 540 L1222 555 Q1283 347 1238 150Z',c(z,'wine'),ex=f'id="{z}-curtainL"')
    mid+=p('M1546 145 Q1476 282 1546 540 L1442 555 Q1381 347 1426 150Z',c(z,'wine'),ex=f'id="{z}-curtainR"')
    for xx in [1130,1172,1211,1433,1472,1516]:mid+=p(f'M{xx} 162 Q{xx+15} 365 {xx-1} 535',s='#ab7469',w=2,ex='opacity=".35"')
    mid+=p('M1125 411 Q1177 448 1241 431 M1425 431 Q1491 448 1544 410',s='#b5a072',w=5)
    mid+=candle(z,z+'-window-candle',1514,556,.67)
    if balcony:mid+=balcony_rail(z)
    mid+=p('M0 922 L842 877 L922 1010 H0Z','#617273')+p('M0 948 L842 903 L922 1036 H0Z','#3c535f')
    mid+=floor(z,966,True)
    # An aged fountain catches a narrow moonlit reflection.
    fountain=ell(290,952,147,32,'#344c55')+ell(290,941,139,26,'#83918b')+ell(290,936,119,18,'#314e5e')
    fountain+=p('M268 925 L276 820 H304 L313 925Z',c(z,'nightstone'))+ell(290,818,59,14,'#8b9992')+ell(290,815,49,9,'#3b5d6c')
    fountain+=p('M290 815 Q279 771 290 757 Q306 776 290 815 M248 816 Q250 865 236 926 M333 816 Q330 867 345 926',s='#aac2c3',w=1.2,ex='opacity=".55"')
    mid+=grp(z+'-fountain',fountain)
    vine=''
    for side in [0,1]:
        x=971+side*772
        vine+=p(f'M{x} 904 C{x-88} 724 {x+42} 590 {x-14} 389 C{x-68} 268 {x+42} 243 {x+23} 142',s='#273c37',w=7)
        for k in range(18):
            yy=191+k*39;xx=x+math.sin(k*.91)*32
            vine+=p(f'M{xx} {yy} q-37 -34 -53 -10 q17 36 53 10 q24 -33 45 -15 q-5 37 -45 15Z','#53684d' if k%4==0 else '#2b4940',s='#6e7d56',w=.45)
            if k%5==0:vine+=ell(xx-32,yy-10,10,8,'#b17b73')+ell(xx-34,yy-12,4,3,'#d0a18b')
    mid+=grp(z+'-ivy',vine)
    front=foliage(z,z+'-rose-left',80,1090,1.6,True)+foliage(z,z+'-rose-right',1850,1090,1.5,True)
    front+=p('M0 1078 Q240 1000 480 1078 M1500 1078 Q1750 1011 1920 1078',s='#142b33',w=55)
    return envdefs(z,True)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def _rosewindow(z,x,y,r=130):
    b=ell(x,y,r+14,r+14,'#b9aa8b')+ell(x,y,r,r,'#254557')
    for i in range(12):
        a=i*math.pi/6;cx=x+math.sin(a)*r*.59;cy=y+math.cos(a)*r*.59
        b+=f'<g transform="rotate({-i*30} {cx} {cy})">'+ell(cx,cy,r*.19,r*.37,['#99645e','#c5a867','#4d807b','#677f9b'][i%4],ex='stroke="#d3b982" stroke-width="3"')+'</g>'
    b+=ell(x,y,r*.26,r*.26,'#cbb273',ex='stroke="#e4c587" stroke-width="5"')
    b+=p(f'M{x-r*.17} {y} H{x+r*.17} M{x} {y-r*.17} V{y+r*.17}',s='#876e4a',w=4)
    for i in range(12):
        a=i*math.pi/6;b+=ell(x+math.sin(a)*r*.9,y+math.cos(a)*r*.9,4.5,4.5,'#dec294')
    return b
def chapel(z,crypt=False):
    far=rect(-100,-100,2120,1280,'#1b2b38' if crypt else '#5d625c')
    # Converging nave, vaulted stone and side chapel depth.
    far+=p('M0 0 H1920 L1510 790 H410Z','#2d3b44' if crypt else '#8e8b75')
    far+=p('M0 0 L510 140 V810 L0 1050Z','#34434a' if crypt else '#a39b80')+p('M1920 0 L1410 140 V810 L1920 1050Z','#253642' if crypt else '#847e6b')
    for i in range(4):
        x=-80+i*145;far+=p(f'M{x} -40 Q900 {70+i*55} {1920-x} -40',s='#758081' if crypt else '#c3b393',w=19-i*3,ex='opacity=".65"')
    far+=arch(476,79,970,729,'#253642' if crypt else '#aaa082',stroke='#727c7a' if crypt else '#c4b598',sw=25)
    far+=arch(517,120,888,689,'#1b2c39' if crypt else '#8d8c78',stroke='#525f64' if crypt else '#aea186',sw=11)
    for xx in [0,226,1472,1698]:
        far+=arch(xx,224,201,561,'#172a35' if crypt else '#5e6b68',stroke='#5f6c6e' if crypt else '#aa9f83',sw=18)
        far+=arch(xx+23,263,155,518,'#152531' if crypt else '#566360',stroke='#2c434b' if crypt else '#837d6a',sw=7)
    far+=masonry(517,141,888,648,126,71,crypt)
    if not crypt:
        far+=arch(745,185,430,518,c(z,'glass'),stroke='#d2c09d',sw=13)
        far+=_rosewindow(z,960,348,139)
        for i in range(5):
            xx=779+i*75;far+=p(f'M{xx} 530 L{xx+29} 476 L{xx+58} 530 V681 H{xx}Z',['#7d665a','#739080','#bd9c60','#7d665a','#64818c'][i],s='#c2ac7f',w=5)
            far+=p(f'M{xx+10} 565 l18 -20 18 20 -18 20Z',f'url(#{z}-ev-gold)')
        far+=p('M962 501 V679 M756 585 H1164',s='#d2bb8e',w=6)
    else:
        far+=arch(841,211,240,327,'#77939f',stroke='#819294',sw=12)
        for xx in range(863,1080,45):far+=p(f'M{xx} 264 V535',s='#334b5a',w=11)
        far+=p('M846 415 H1079',s='#2f4755',w=9)
        far+=p('M855 530 L1150 1070 H1585 L1068 530Z','#9db8c8',ex=f'id="{z}-moonbeam" opacity=".075"')
    mid=floor(z,806,crypt,True)
    for i,x in enumerate([140,454,1465,1780]):mid+=column(z,z+'-pillar'+str(i),x,142 if i in [1,2] else 75,735 if i in [1,2] else 820,78 if i in [1,2] else 110,crypt)
    if not crypt:
        mid+=p('M737 477 L471 1070 H1015 L1169 477Z','#dec698',ex=f'id="{z}-lightshaft" opacity=".08"')
        mid+=p('M1028 517 L1188 1066 H1480 L1160 516Z','#d5b37a',ex='opacity=".07"')
        # Altar and brocade cloth behind the couple.
        mid+=p('M570 765 L1320 731 L1407 781 L592 831Z','#d5c4a2')+p('M592 832 H1407 V937 H592Z',c(z,'stone'))
        mid+=p('M657 770 L1274 741 L1330 780 L716 820 V909 Q988 944 1328 902 V780Z','#b9b08f')
        mid+=p('M737 832 Q989 861 1307 823',s='#d5bd82',w=5)+p('M1012 810 V902 M986 849 H1041',s='#a58a55',w=9)
        mid+=p('M958 634 V755 M930 666 H986',s='#d4b06a',w=7)+rect(938,753,42,7,'#bc9b60',2)
        mid+=p('M181 941 L436 863 H507 L301 977 H146Z','#473d34')+p('M1745 941 L1490 863 H1420 L1627 977 H1780Z','#3b3933')
    else:
        # Keep the sleeping-figure contact plane y~710. Front face is carved, not a floating slab.
        mid+=p('M697 755 L1428 690 L1546 763 L812 837Z','#8c9291')+p('M812 837 L1546 763 V968 L812 1042Z',c(z,'nightstone'))
        mid+=p('M697 755 L812 837 V1042 L697 950Z','#46565d')
        mid+=p('M707 747 L1428 683 L1546 754 L812 827Z','#a1aaa6')+p('M725 746 L1423 694 L1518 752 L815 815Z','#78898d')
        mid+=p('M813 850 L1538 777 M813 1014 L1538 940',s='#b3b9ac',w=4,ex='opacity=".32"')
        for i in range(6):
            xx=861+i*106;yy=853-i*10.7
            mid+=p(f'M{xx} {yy} l76 -8 v101 l-76 8Z','none','#9aaba8',2,ex='opacity=".4"')
            mid+=p(f'M{xx+38} {yy+16} v65 M{xx+20} {yy+48} l36 -3',s='#4d626a',w=4)
        # Raised pillow at right supports the head of the horizontal character.
        mid+=p('M1299 713 Q1364 670 1431 697 L1471 726 Q1390 735 1321 747Z','#aeb7b1')
        mid+=p('M1315 711 Q1383 692 1443 716',s='#d1d2be',w=2,ex='opacity=".5"')
        # Wall epitaph slabs and wilted white lilies.
        for xx in [258,1517]:
            mid+=rect(xx,422,150,275,'#3e515d',4,'#7c8b8d',3)
            mid+=p(f'M{xx+75} 455 V526 M{xx+51} 478 H{xx+99}',s='#9aa99f',w=5)
            for j in range(5):mid+=p(f'M{xx+30} {559+j*19} H{xx+121-(j%2)*18}',s='#78888a',w=2,ex='opacity=".5"')
    for i,(xx,yy,sc) in enumerate([(230,827,.92),(412,682,.75),(1592,810,.91),(1745,681,.76)]):mid+=candle(z,f'{z}-candle{i}',xx,yy,sc)
    if crypt:
        lilies=p('M601 1022 Q623 926 671 881 M602 1024 Q590 937 559 904 M606 1028 Q671 943 708 947',s='#405b4f',w=3)
        for xx,yy,a in [(671,881,12),(559,904,-35),(708,947,65)]:
            lilies+=f'<g transform="translate({xx} {yy}) rotate({a})">'+p('M0 15 Q-34 -12 -21 -31 Q-4 -28 0 -6 Q5 -33 22 -34 Q30 -11 0 15Z','#b6c1b3')+p('M0 6 V-23',s='#bdad77',w=2)+'</g>'
        mid+=grp(z+'-lilies',lilies)
    dust=''
    for i in range(28):
        xx=620+(i*117)%742;yy=254+(i*83)%540;dust+=ell(xx,yy,.8+(i%3)*.25,.8+(i%3)*.25,'#e1d9b5',ex=f'opacity="{.09+i%4*.045}"')
    mid+=grp(z+'-dust',dust)
    front=p('M0 0 H76 V1080 H0 M1849 0 H1920 V1080 H1849Z','#152731' if crypt else '#333c3d',ex='opacity=".55"')
    front+=ell(960,1094,1100,145,c(z,'shade'))
    return envdefs(z,crypt)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def street(z,night=False):
    far=rect(-100,-100,2120,1280,c(z,'sky'))+cloudbank(z,night)
    far+=p('M630 689 Q964 607 1329 684 V943 H630Z','#64747b' if night else '#aaa286')
    far+=building(z,767,394,227,421,'#566675' if night else '#baac8e',night)+building(z,1010,501,182,303,'#66717a' if night else '#ad9f85',night)
    far+=building(z,943,284,73,492,'#768087' if night else '#c8b38e',night,True)
    mid=''
    for side in [0,1]:
        sideb=p('M-100 -60 H409 L691 211 V883 L-100 1080Z',c(z,'nightstone' if night else 'wall'))
        sideb+=p('M409 -60 L691 211 V883 L409 954Z','#3a4d5b' if night else '#8f8875')
        sideb+=p('M-70 57 L411 70 L699 271 M-70 359 L413 350 L699 476 M-70 654 L416 632 L699 686',s='#808d8e' if night else '#d1bea0',w=14)
        sideb+=masonry(-80,72,490,910,118,76,night)
        for row in range(3):
            for k in range(3):sideb+=window(z,25+k*135,135+row*223,78,142,night and (row+k)%4==0,night)
            for k in range(2):
                xx=455+k*96;yy=197+row*186+k*39
                sideb+=p(f'M{xx} {yy} l62 38 v104 l-62 -23Z','#1d3444' if night else '#374b50','#9a9f91' if night else '#c7b393',4)
                sideb+=p(f'M{xx+31} {yy+19} v116 M{xx} {yy+74} l62 32',s='#6b7f85' if night else '#9b9e88',w=2)
        sideb+=p('M-40 785 Q63 689 166 748 V1070 H-40Z','#1a2c37' if night else '#3d423e')
        sideb+=p('M-52 787 Q63 670 177 751',s='#778686' if night else '#c2ad8d',w=21)
        sideb+=p('M192 712 H365 V940 H192Z',c(z,'wood'))+p('M203 723 V941 M252 723 V941 M300 723 V941 M350 723 V941',s='#a38e69',w=2,ex='opacity=".35"')
        sideb+=p('M181 693 H372 L395 744 H164Z','#49585a' if night else '#82604c')
        # Hanging sign and balcony wrought iron.
        sideb+=p('M380 568 H464 M421 568 V622',s='#273940',w=7)+rect(388,621,68,84,'#5b4b3d',4,'#aa966d',3)
        sideb+=p('M403 660 Q421 633 441 660 Q420 685 403 660Z','none','#bca678',2)
        sideb+=p('M22 604 H388 M22 652 H388',s='#2a3e45',w=5)
        for k in range(10):sideb+=p(f'M{27+k*39} 604 V650',s='#2d3c3f',w=3)
        sideb+=p('M-10 1019 H431 L692 887',s='#546064' if night else '#b0a48b',w=17)
        mid+=f'<g transform="translate({1920 if side else 0} 0) scale({-1 if side else 1} 1)">{sideb}</g>'
    ground=p('M0 1080 L770 785 H1140 L1920 1080Z',c(z,'floor' if night else 'marble'))
    for j,yy in enumerate([805,830,866,913,975,1055]):
        half=(yy-730)*3.2;ground+=p(f'M{960-half} {yy} H{960+half}',s='#253c48' if night else '#716f63',w=2,ex='opacity=".55"')
        for k in range(-7,8):
            xx=960+k*(yy-680)*.28;ground+=p(f'M{xx} {yy} l{(xx-960)*.05} {20+j*6}',s='#263b47' if night else '#686b61',w=1,ex='opacity=".5"')
    mid+=ground
    for i,(x,y,co) in enumerate([(394,85,'wine'),(1494,144,'blue')]):
        bn=p('M0 0 H98 V296 L50 333 L0 296Z',c(z,co))+p('M12 0 Q34 161 17 296 M67 0 Q52 155 72 295',s='#d5bd8d',w=2,ex='opacity=".25"')
        bn+=p('M49 87 L63 120 L93 120 L67 142 L76 174 L49 156 L23 174 L32 142 L7 120 H37Z','none','#c2aa77',3)
        mid+=tr(grp(z+'-banner'+str(i),bn),x,y)
    front=p('M0 1055 L243 1008 L320 1080 H0Z','#344349')+p('M1920 1038 L1780 1009 L1685 1080 H1920Z','#2a3d45')
    front+=rect(60,927,92,105,c(z,'wood'),4,'#1e3037',2)+p('M61 952 H151 M61 1010 H151',s='#737b70',w=5)
    front+=foliage(z,z+'-street-vine',1820,975,.78,False)
    return envdefs(z,night)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def gate(z):
    far=rect(-100,-100,2120,1280,c(z,'sky'))+cloudbank(z)
    far+=p('M0 700 Q410 551 713 655 Q1150 475 1580 659 Q1760 577 1920 642 V1080 H0Z','#637d81')
    far+=p('M743 840 Q964 627 1167 840 V1000 H743Z','#718a83')
    for xx in [690,1220,1300]:far+=cypress(z,xx,903,.7,'#415b58')
    mid=rect(-50,181,2020,760,c(z,'stone'))+masonry(-50,182,2020,760,167,81)
    mid+=p('M430 177 L559 78 H1367 L1494 178Z','#918777')+rect(470,176,978,52,'#c1b196')
    mid+=arch(641,210,641,766,'#213c4b',stroke='#d0bb94',sw=38)
    mid+=arch(672,244,579,726,'#526d71',stroke='#687f7c',sw=7)
    # Gate arch is a view into a narrow external landscape, then the iron barrier.
    mid+=p('M688 800 Q945 684 1231 795 V968 H688Z','#657e79')+p('M846 973 L944 786 L1004 787 L1110 973Z','#b0a78b')
    for i in range(14):
        xx=694+i*40;mid+=rect(xx,514,10,461,'#2c4146',2)+p(f'M{xx-3} 515 L{xx+5} 491 L{xx+13} 515Z','#263d43')
    for yy in [595,758,911]:mid+=rect(686,yy,554,12,'#283f45',2)+p(f'M690 {yy+2} H1236',s='#84978e',w=1)
    for a in range(0,181,12):
        ra=math.radians(a);cx,cy=961,531
        mid+=p(f'M{cx+330*math.cos(ra):.1f} {cy-330*math.sin(ra):.1f} L{cx+365*math.cos(ra):.1f} {cy-365*math.sin(ra):.1f}',s='#7c8072',w=2)
    for xx in [470,1383]:
        mid+=rect(xx,202,66,768,c(z,'stone'))
        mid+=rect(xx-18,193,102,28,'#c4b393')+rect(xx-18,939,102,33,'#a0937c')
    for i in range(14):mid+=rect(-20+i*148,150,78,73,'#a39379',2)+p(f'M{-20+i*148} 151 H{58+i*148}',s='#cebc99',w=4)
    mid+=p('M0 940 H1920 V1080 H0Z',c(z,'marble'))
    for i in range(12):mid+=p(f'M{190+i*140} 944 L{30+i*170} 1080',s='#5f685f',w=1,ex='opacity=".5"')
    mid+=p('M0 974 H1920 M0 1022 H1920',s='#687066',w=2,ex='opacity=".5"')
    mid+=p('M190 330 H335 V513 L264 559 L190 513Z',c(z,'wine'),ex=f'id="{z}-banner0"')+p('M1585 330 H1730 V513 L1657 559 L1585 513Z',c(z,'blue'),ex=f'id="{z}-banner1"')
    mid+=p('M245 381 V470 M216 425 H305 M1640 379 L1678 467 M1679 379 L1640 467',s='#b99e71',w=5)
    front=foliage(z,z+'-gate-leaves',25,1090,1.5)+foliage(z,z+'-gate-leaves2',1930,1088,1.2)
    front+=ell(964,1081,860,52,c(z,'shade'))
    return envdefs(z)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def room(z,study=False):
    far=rect(-100,-100,2120,1280,'#393d40')+rect(84,92,1752,808,c(z,'wall'))
    far+=masonry(84,92,1752,808,166,94)
    far+=p('M0 0 H1920 L1820 147 H110Z','#4b4137')+p('M64 56 H1860 M98 135 H1824',s='#aa9167',w=13)
    for i in range(7):
        xx=180+i*245;far+=p(f'M{xx} 0 l{(960-xx)*.11} 143',s='#806b4d',w=17)
    far+=rect(98,866,1720,47,'#695e4c')+rect(104,856,1710,9,'#c3ae86')
    far+=arch(1130,112,530,675,c(z,'blue'),stroke='#d0bb94',sw=17)
    # Night seen through the bedchamber glazing.
    far+=p('M1140 654 Q1358 562 1650 646 V777 H1140Z','#4d6978')+building(z,1176,655,143,121,'#41576b',True)+building(z,1435,619,163,156,'#4b606d',True)
    far+=ell(1518,283,32,32,'#d5d9c4')+ell(1518,283,98,100,c(z,'moon'))
    far+=p('M1390 145 V779 M1144 433 H1654',s='#afa58c',w=9)
    for xx in [1215,1303,1474,1562]:far+=p(f'M{xx} 215 V779',s='#83918d',w=2,ex='opacity=".6"')
    for yy in [341,536,636]:far+=p(f'M1144 {yy} H1653',s='#83918d',w=2,ex='opacity=".6"')
    mid=floor(z,903,True)
    curtainL=p('M1115 120 Q1100 369 1138 781 L1244 804 Q1214 456 1266 135Z',c(z,'wine'))
    curtainR=p('M1670 120 Q1685 369 1647 781 L1541 804 Q1571 456 1519 135Z',c(z,'wine'))
    for xx in [1134,1177,1219]:curtainL+=p(f'M{xx} 142 Q{xx-10} 510 {xx+10} 780',s='#b17b6b',w=3,ex='opacity=".3"')
    for xx in [1566,1609,1652]:curtainR+=p(f'M{xx} 142 Q{xx+10} 510 {xx-10} 780',s='#b17b6b',w=3,ex='opacity=".3"')
    mid+=grp(z+'-curtainL',curtainL)+grp(z+'-curtainR',curtainR)
    mid+=p('M1118 527 Q1173 547 1247 531 M1534 531 Q1603 547 1662 528',s='#b89e6a',w=5)
    if study:
        # Shelf depth, differently sized leather books, scientific instruments.
        mid+=rect(130,164,720,649,c(z,'wood'),5,'#b69c71',10)
        for row in range(4):
            yy=180+row*151;mid+=rect(145,yy,690,128,'#242d31')
            for k in range(17):
                xx=151+k*39;hh=73+(k*17+row*11)%48;bw=22+(k%3)*5
                col=['#665249','#6d6650','#485e63','#7e654d','#6f4847'][((k+row)*3)%5]
                mid+=rect(xx,yy+128-hh,bw,hh,col,1,'#202e34',1)
                mid+=p(f'M{xx+2} {yy+139-hh} H{xx+bw-2} M{xx+2} {yy+116} H{xx+bw-2}',s='#b2986c',w=2)
                if k%4==0:mid+=p(f'M{xx+bw/2} {yy+153-hh} V{yy+105}',s='#a5906b',w=1,ex='opacity=".5"')
            mid+=rect(142,yy+128,696,17,'#a18960',2)+rect(143,yy+145,693,6,'#3a3430')
        # Astrolabe disc and armillary ring on high shelf.
        mid+=ell(957,453,67,67,'none',ex='stroke="#bb9b61" stroke-width="4"')+ell(957,453,35,67,'none',ex='stroke="#bb9b61" stroke-width="3"')+p('M891 453 H1022 M957 386 V521 M957 519 V587 M927 589 H988',s='#b89a64',w=3)
        for a in range(0,360,30):
            ra=math.radians(a);mid+=p(f'M{957+59*math.cos(ra):.1f} {453+59*math.sin(ra):.1f} L{957+66*math.cos(ra):.1f} {453+66*math.sin(ra):.1f}',s='#dbc28b',w=2)
        mid+=p('M405 780 L1366 750 L1488 856 H334Z',c(z,'wood'))+p('M334 856 H1488 V886 H334Z','#5f4937')
        mid+=p('M407 878 L376 1080 H416 L467 878 M1369 878 L1450 1080 H1491 L1426 878Z','#392f29')
        mid+=p('M671 789 Q782 750 909 790 Q1026 753 1130 785 L1153 844 Q1024 815 910 851 Q795 819 667 847Z','#d7c69f','#ad9a77',2)
        mid+=p('M910 792 V849',s='#7b705b',w=3)
        for j in range(5):
            mid+=p(f'M703 {795+j*7} Q792 {775+j*8} 889 {803+j*7} M934 {802+j*7} Q1028 {775+j*8} 1111 {795+j*7}',s='#8c856f',w=1,ex='opacity=".65"')
        mid+=rect(1206,795,43,39,'#263f45',5,'#8d9a8c',2)+ell(1227,797,23,7,'#82978b')
        mid+=p('M1228 799 Q1225 708 1293 679 Q1312 724 1243 778Z','#d4c8a4','#b2a58a',1)+p('M1229 799 L1288 688',s='#8c9e93',w=1.5)
        mid+=candle(z,z+'-desk-candle',552,772,1.0)
        mid+=rect(1505,824,97,75,'#344f4d',12,'#a39a75',2)+p('M1538 824 V782 H1567 V824',c(z,'glass'),'#9aa68c',2)
    else:
        # Canopy's carved posts and a richly layered bed, at the previous placement.
        mid+=p('M228 710 Q704 661 1279 719 L1322 837 H202Z','#8d7054')+p('M224 742 Q735 691 1293 751 L1323 868 Q742 835 211 894Z','#c6b38f')
        mid+=p('M220 789 Q698 731 1301 791 V888 Q737 859 211 915Z','#a19077')
        mid+=p('M536 767 Q880 750 1288 792 L1302 890 Q941 860 576 892Z',c(z,'wine'))
        for j in range(9):
            xx=570+j*79;mid+=p(f'M{xx} 780 Q{xx-20} 830 {xx+5} 883',s='#b17e69',w=2,ex='opacity=".4"')
        mid+=p('M244 731 Q314 683 449 720 L490 762 Q368 778 245 771Z','#d3c2a3')+p('M259 735 Q352 716 447 738',s='#f0e0bf',w=2,ex='opacity=".6"')
        for xx in [214,1297]:
            mid+=rect(xx,258,29,658,c(z,'wood'),6)+ell(xx+14,246,25,33,'#9b8159')+rect(xx-6,893,42,28,'#9f845d',3)
            mid+=p(f'M{xx+8} 281 V879',s='#b29666',w=3,ex='opacity=".4"')
        mid+=p('M194 260 Q736 130 1344 249 L1323 278 Q717 178 216 286Z',c(z,'wood'))+p('M216 258 Q756 164 1322 252',s='#b59865',w=4)
        drape=p('M221 280 Q340 316 278 749 L394 774 Q466 437 396 242Z',c(z,'wine'))
        for xx in [256,301,348]:drape+=p(f'M{xx} 288 Q{xx+56} 482 {xx-3} 749',s='#b97d6b',w=3,ex='opacity=".3"')
        mid+=grp(z+'-bed-curtain',drape)+p('M274 582 Q337 601 416 572',s='#c7a96e',w=6)
        # Intimate objects: mirror, water ewer, a folded letter and embroidery box.
        mid+=ell(924,460,73,109,c(z,'gold'))+ell(924,460,62,97,'#597071')+p('M890 394 Q921 372 949 395 L910 531Z','#9eafa2',ex='opacity=".25"')
        mid+=p('M1485 855 H1770 L1800 883 H1465Z','#786047')+p('M1489 883 L1478 1050 H1510 L1533 883 M1740 883 L1780 1050 H1810 L1770 883Z','#4e3d31')
        mid+=p('M1631 847 Q1591 824 1603 776 L1620 756 L1617 738 H1644 L1640 758 Q1668 804 1631 847Z','#a79e7f','#d4c49b',2)+p('M1645 770 Q1708 756 1674 818 L1650 822',s='#b0a182',w=8)
        mid+=p('M1493 857 L1565 844 L1601 864 L1527 878Z','#d9c8a4')+p('M1501 858 L1543 865 L1565 847',s='#9b8669',w=1)
        mid+=candle(z,z+'-bed-candle',1728,832,.9)
    dust=''
    for i in range(21):dust+=ell(1060+(i*87)%590,262+(i*59)%507,.9,.9,'#d7c89f',ex='opacity=".17"')
    mid+=grp(z+'-dust',dust)
    front=ell(960,1091,1150,135,c(z,'shade'))+p('M0 0 H76 V1080 H0 M1840 0 H1920 V1080 H1840Z','#252f33',ex='opacity=".5"')
    return envdefs(z,True)+layer(z,'far',far)+layer(z,'mid',mid)+layer(z,'front',front)

def letter(z):
    # Independent gate backdrop keeps public group IDs unique; letter is a separate prop.
    out=gate(z)
    out+=rect(-100,-100,2120,1280,'#193345',ex='opacity=".26"')
    puddles=''
    for i,(xx,yy,rx,ry) in enumerate([(255,1016,150,15),(1455,968,185,13),(1082,1051,230,22),(613,971,135,8)]):
        puddles+=ell(xx,yy,rx,ry,'#6c8992',ex='opacity=".33"')+p(f'M{xx-rx*.8} {yy} H{xx+rx*.8}',s='#a3b4b4',w=1.5,ex='opacity=".4"')
    out+=grp(z+'-puddles',puddles)
    letterp=p('M-226 -119 L216 -113 L224 115 L-220 121Z','#d7c49d','#947e5d',3)
    letterp+=p('M-216 -111 L1 45 L208 -105 M-213 110 L-38 -3 M215 105 L36 -3',s='#b39b75',w=3)
    letterp+=p('M-216 -111 L1 45 L208 -105',f'none','#ead7b1',1)
    letterp+=ell(1,39,31,28,'#6e2b32')+ell(-2,34,27,24,'#a34b48')+p('M-7 18 Q-17 37 -8 56 M-5 35 H12 M11 20 Q17 37 10 51',s='#d47e66',w=2.8)
    letterp+=p('M-203 -101 L-184 -96 M169 97 L201 94 M-201 101 L-157 99',s='#98846a',w=1,ex='opacity=".4"')
    # Static paper fiber marks and a few raindrops, all deterministic.
    for i in range(14):
        xx=-185+(i*71)%375;yy=-87+(i*39)%168
        letterp+=p(f'M{xx} {yy} l{10+i%3*4} -1',s='#c1ae8b',w=.65,ex='opacity=".45"')
    out+=tr(grp(z+'-letter',letterp),960,780,.85)
    rain=''
    for i in range(57):
        xx=(i*197)%2100-100;yy=(i*113)%1200-100
        rain+=p(f'M{xx} {yy} l-17 48',s='#b8cbd0',w=.7+i%2*.5,ex=f'opacity="{.10+i%3*.04}"')
    out+=grp(z+'-rain-env',rain)
    return out
