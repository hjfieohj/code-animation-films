import math,html
INK='#1b2429';GOLD='#d4ae71';STONE='#a89078';BLUE='#293f55';SKIN='#d9a984';CREAM='#ebdcc3';BURGUNDY='#703b3c'
def p(d,f='none',s='none',w=1,ex=''):
 return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def rect(x,y,w,h,f,r=0,s='none',sw=1,ex=''):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def ell(x,y,rx,ry,f,ex=''):
 return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {ex}/>'
def txt(x,y,t,size=28,color=CREAM,anchor='start',ex=''):
 return f'<text x="{x}" y="{y}" font-family="Song,serif" font-size="{size}" fill="{color}" text-anchor="{anchor}" {ex}>{html.escape(str(t))}</text>'
def g(id,b,x=0,y=0,sc=1,extra=''):
 return f'<g transform="translate({x} {y}) scale({sc})" {extra}><g id="{id}">{b}</g></g>'
def grad(id,a,b,x1='0%',y1='0%',x2='100%',y2='100%'):
 return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def defs(z,night=False):
 out=grad(z+'-skin','#edc39d','#9e6750')+grad(z+'-face','#f0c8a5','#b47f60','0%','25%','100%','80%')+grad(z+'-nose','#e9b797','#b87c5c')+grad(z+'-dress','#f7e7cb','#a99c88')+grad(z+'-blue','#51647b','#172636')+grad(z+'-robe','#8b7860','#453d36')+grad(z+'-stone','#baab91','#5d5a55')+grad(z+'-wall','#d3ba94','#817767')+grad(z+'-hair','#604031','#271d1b')+grad(z+'-burgundy','#92524b','#3b2630')
 out+=grad(z+'-sky','#142536' if night else '#91a7af','#6d6572' if night else '#dfbb8d','0%','0%','0%','100%')
 out+=f'<radialGradient id="{z}-light"><stop stop-color="#f5cf88" stop-opacity=".55"/><stop offset="1" stop-color="#f5cf88" stop-opacity="0"/></radialGradient>'
 out+=f'<radialGradient id="{z}-shadow"><stop stop-color="#10151d" stop-opacity=".4"/><stop offset="1" stop-color="#10151d" stop-opacity="0"/></radialGradient>'
 return '<defs>'+out+'</defs>'
def hand(id,skin,closed=False):
 # Palm, thumb and four tapered fingers; dimensions are adult hand proportions.
 d='M-9 0 Q-14 11 -12 25 L-8 42 Q-5 48 -2 42 L-4 22 L0 46 Q3 51 5 44 L4 22 L9 42 Q12 46 13 39 L10 18 L17 31 Q21 34 22 28 L13 8 Q7 -3 -9 0Z'
 if closed:d='M-11 2 Q-18 13 -13 29 Q-10 43 4 40 Q17 39 19 24 L15 9 Q12 2 7 8 Q4 -2 -2 4 Q-7 -3 -11 2Z'
 return p(d,skin,'#99694f',.7,ex=f'id="{id}"')+p('M-9 14 Q-1 10 8 15 M-8 23 Q1 19 11 24',s='#a77759',w=.7)
def actor(id,z,kind='romeo',x=960,y=930,scale=1,flip=False,mood='soft',elder=False,weapon=False):
 female=kind=='juliet';friar=kind=='friar';father=kind=='father'
 cloth=f'url(#{z}-burgundy)' if female or father or kind=='tybalt' else f'url(#{z}-robe)' if friar else f'url(#{z}-blue)'
 skin=f'url(#{z}-skin)'; face=f'url(#{z}-face)';hair=f'url(#{z}-hair)'
 out=ell(0,10,110 if female else 68,20,f'url(#{z}-shadow)')
 # Legs: hip → thigh → knee → calf → ankle, connected hierarchy.
 if not female:
  for side,xx in [('L',-27),('R',27)]:
   thigh=p('M-22 0 Q-24 75 -17 164 L16 164 Q29 62 22 0Z','#343b3e')+p('M-8 4 L-3 154',s='#5a6060',w=2)
   shin=p('M-17 0 L-14 143 L17 143 L16 0Z','#2e3338')+p('M-14 123 L18 123 L21 153 L42 164 L42 176 H-19 L-18 145Z','#30231e')+p('M-14 139 H18 M-17 167 H39',s='#685341',w=2)
   thigh+=g(id+'-shin'+side,shin,0,164)
   out+=g(id+'-leg'+side,thigh,xx,-330)
 # Dress/robe has a silhouette, lit plane, seams and nonuniform folds.
 if female:
  skirt=p('M-45 -354 Q-65 -206 -119 -13 Q-17 22 124 -7 Q70 -214 44 -354Z',f'url(#{z}-dress)')
  skirt+=p('M-13 -347 Q-36 -168 -84 0 Q-48 6 -27 5 L15 -351Z','#b5a995')+p('M24 -350 Q65 -105 106 -8 L62 5 Q31 -190 7 -350Z','#fff0d4')
  for i in range(9):
   xx=-85+i*22;skirt+=p(f'M{xx*.35:.1f} -337 Q{xx*.65:.1f} -120 {xx} 2',s='#968d7e',w=.7)
  out+=g(id+'-skirt',skirt)
 elif friar:
  out+=p('M-55 -380 L-83 -2 Q0 20 89 -4 L54 -380Z',cloth)+p('M-26 -375 L-35 6 M28 -376 L53 3',s='#b49d7a',w=2)
 neck=p('M-20 -575 L-22 -532 Q0 -505 25 -535 L20 -580Z',skin)+p('M-18 -560 Q0 -543 23 -556 L22 -541 Q0 -530 -21 -544Z','#af7558')
 torso=p('M-62 -527 Q-45 -546 -23 -539 Q0 -523 25 -540 Q48 -544 65 -523 L49 -365 Q12 -339 -46 -362Z',cloth)
 if female:
  torso=p('M-58 -523 L-25 -538 L-23 -510 Q0 -497 27 -513 L26 -538 L61 -519 L43 -358 Q0 -341 -43 -359Z',cloth)
  torso+=p('M-25 -536 L-23 -512 Q1 -497 27 -513 L26 -537',s=GOLD,w=3)+p('M-43 -366 Q0 -351 43 -367',s=GOLD,w=4)
  for i in range(7):torso+=p(f'M-5 {-490+i*18} L10 {-480+i*18} M10 {-490+i*18} L-5 {-480+i*18}',s='#ceb27f',w=1.3)
 else:
  torso+=p('M-22 -537 L0 -510 L24 -538',CREAM)+p('M0 -509 L0 -373',s='#6e7880',w=2)
  for i in range(7):torso+=ell(7,-493+i*18,2.8,3,GOLD)
  torso+=p('M-51 -377 Q0 -360 52 -378 L50 -357 Q0 -341 -49 -358Z','#3a2a23')+rect(-12,-378,29,24,'none',2,GOLD,3)
 if friar:torso+=p('M-39 -529 Q0 -490 43 -531 L59 -469 Q0 -450 -59 -469Z','#a38e6c')+p('M0 -468 V-403 M-15 -430 H15',s='#d5c18b',w=4)
 torso+=p('M-48 -512 Q-35 -457 -42 -394 M45 -512 Q37 -439 46 -396',s='#090d16',w=2,ex='opacity=".18"')
 out+=g(id+'-body',neck+torso)
 # Each arm is two independently rotating rigid bones; hand belongs to the forearm.
 for side,xx,angle in [('L',-55,9),('R',55,-10)]:
  sleeve=p('M-18 0 Q-25 31 -16 109 L17 109 Q25 28 18 0Z',f'url(#{z}-dress)' if female else cloth)+p('M-12 23 Q1 34 15 22 M-14 85 Q0 77 16 88',s='#706b61',w=1,ex='opacity=".5"')
  fore=p('M-16 -3 Q-21 42 -13 100 L12 100 Q20 42 16 -3Z',f'url(#{z}-dress)' if female else cloth)+rect(-15,91,30,18,CREAM,3)+hand(id+'-hand'+side,skin)
  # Hand origin is wrist y=111, not the elbow.
  wrist=hand(id+'-hand'+side,skin)
  if weapon and side=='R':wrist+=p('M-6 20 V-210 L0 -252 L7 -211 V20Z','#bbc5c6',s='#68767e',w=1)+p('M0 -225 V15',s='#eef0e4',w=1)+p('M-28 24 H28 M0 25 V60',s='#b8a275',w=7)
  fore=p('M-16 -3 Q-21 42 -13 100 L12 100 Q20 42 16 -3Z',f'url(#{z}-dress)' if female else cloth)+rect(-15,91,30,18,CREAM,3)+g(id+'-wrist'+side,wrist,0,110)
  sleeve+=f'<g transform="translate(0 108)"><g id="{id}-fore{side}" transform="rotate(0)">{fore}</g></g>'
  out+=f'<g transform="translate({xx} -522)"><g id="{id}-arm{side}" transform="rotate({angle})">{sleeve}</g></g>'
 # Head articulated about the neck. Eyes and lips retain small human proportions.
 head=''
 if female:head+=p('M-36 -126 Q-73 -90 -59 0 L-68 145 Q-47 167 -32 116 L-36 -5 Q-53 -51 -36 -126Z',hair)+p('M29 -130 Q69 -92 58 -9 L66 140 Q41 169 30 115 L32 -18 Q51 -65 29 -130Z',hair)+p('M-48 -37 Q-42 49 -53 141 M47 -37 Q43 66 51 140',s='#82563c',w=2)
 head+=ell(-43,-69,9,18,skin)+ell(43,-68,8,18,skin)
 head+=p('M-38 -120 Q-7 -148 27 -124 Q48 -104 41 -62 L35 -22 Q26 1 8 12 Q-6 16 -28 -6 L-39 -40 Q-49 -88 -38 -120Z',face)
 head+=p('M27 -116 Q48 -81 34 -29 Q23 -1 8 10 L19 -12 Q31 -42 25 -80Z','#b98060',ex='opacity=".45"')
 head+=p('M-28 -39 Q-15 -45 -7 -34 Q-18 -20 -30 -30Z','#d79579',ex='opacity=".28"')
 head+=p('M7 -78 Q9 -55 18 -44 L8 -39 L-1 -43',f'url(#{z}-nose)')+p('M10 -42 Q17 -40 20 -43',s='#8d5a48',w=1)
 bd='M-32 -86 Q-20 -92 -8 -87 M15 -88 Q25 -91 34 -85'
 if mood=='sad':bd='M-32 -85 Q-21 -86 -8 -94 M15 -94 Q25 -87 34 -85'
 if mood=='angry':bd='M-32 -91 Q-21 -91 -8 -84 M15 -84 Q25 -91 34 -92'
 brows=p(bd,s='#51382c',w=2.1,ex=f'id="{id}-brows"')
 eyes=''
 for exx,yy in [(-21,0),(24,0)]:
  eyes+=p(f'M{exx-11} {yy} Q{exx} {yy-7} {exx+11} {yy} Q{exx} {yy+5} {exx-11} {yy}Z','#e3d8c5')
  eyes+=ell(exx+2,yy-1,3.6,4.2,'#665440')+ell(exx+2,yy-1,1.9,3,'#1b1d1b')+ell(exx+3,yy-2,1,1,'#f4e5d0')
  eyes+=p(f'M{exx-12} {yy} Q{exx} {yy-7} {exx+12} {yy}',s='#5f4031',w=1.4)+p(f'M{exx-9} {yy+7} Q{exx} {yy+10} {exx+8} {yy+6}',s='#ba8568',w=.7)
 # Blink wrapper around eye level; geometry relative shift keeps eyelids attached.
 head+=brows+f'<g transform="translate(0 -74)"><g id="{id}-eyes">{eyes}</g></g>'
 head+=p('M-10 -21 Q1 -24 9 -22 Q16 -23 24 -19 Q10 -17 -8 -18Z','#a56d61')+p('M-9 -19 Q6 -12 23 -19 Q7 -16 -9 -19Z','#bc8773')
 head+=p('M-8 -19 Q8 -16 23 -19 Q9 -15 -8 -19Z','#713f3e',ex=f'id="{id}-mouth"')
 head+=p('M-17 -2 Q0 6 16 1',s='#c98f72',w=.8)
 if not female:
  head+=p('M-43 -64 Q-60 -85 -43 -124 Q-32 -152 -5 -144 Q18 -154 37 -132 Q56 -122 48 -93 L37 -67 L33 -107 Q9 -89 -1 -110 Q-15 -93 -32 -105 L-36 -65Z',hair)
  for j in range(6):
   xx=-37+j*12;head+=p(f'M{xx} {-116+(j%3)*4} q7 -15 16 -9',s='#78543c' if j%2 else '#39281f',w=2)
  if friar or father:
   head+=p('M-32 -28 Q-25 8 5 25 Q36 8 38 -26 L29 -4 Q8 13 -21 -4Z','#77756d' if friar else '#584b40')
   for j in range(7):head+=p(f'M{-20+j*8} -4 l5 19',s='#d0c5aa' if friar else '#8d7761',w=1)
   if friar:head+=p('M-46 -100 Q-41 -154 16 -143 Q49 -134 48 -98 L31 -110 Q7 -132 -33 -105Z','#8d8a7c')
 else:
  head+=p('M-45 -52 Q-60 -94 -39 -127 Q-17 -155 17 -143 Q49 -139 48 -94 L39 -64 Q39 -100 16 -115 Q-1 -103 -34 -102 L-37 -51Z',hair)
  for j in range(6):head+=p(f'M{-37+j*13} -118 q8 -23 23 -10',s='#966645',w=2)
  head+=p('M-35 -108 Q2 -132 38 -111',s='#c2a075',w=2)+ell(-43,-47,3.1,5.5,'#f1e3c3')+ell(43,-45,3.1,5.5,'#f1e3c3')
  head+=p('M-44 -68 Q-54 -11 -45 34 Q-54 77 -49 104',s='#6f4934',w=5,ex=f'id="{id}-hairlock"')
 if mood=='sad':head+=p('M-20 -65 Q-22 -43 -19 -29',s='#e0d6c3',w=1,ex=f'id="{id}-tear" opacity=".55"')
 out+=f'<g transform="translate(0 -564)"><g id="{id}-head">{head}</g></g>'
 return f'<g transform="translate({x} {y}) scale({-scale if flip else scale} {scale})"><g id="{id}" data-layout-allow-overflow>{out}</g></g>'

def arch(x,y,w,h,fill,stroke='#72695b',sw=3):
 return p(f'M{x} {y+h} V{y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} V{y+h}Z',fill,stroke,sw)
def column(z,id,x,y,h=780,w=105):
 b=rect(-w/2,0,w,h,f'url(#{z}-stone)',5)+rect(-w/2-20,-25,w+40,35,'#b8aa8f',5)+rect(-w/2-13,h-10,w+26,30,'#8d8370',3)
 for j in range(5):b+=p(f'M{-w*.35+j*w*.175} 20 V{h-22}',s='#ddd0ad',w=2,ex='opacity=".22"')
 return g(id,b,x,y)
def candle(z,id,x,y,s=.8):
 b=ell(0,-28,130,190,f'url(#{z}-light)')+rect(-6,-15,12,74,'#d8c499',3)+ell(0,60,31,7,'#5f4d3b')+p('M0 -49 Q-12 -30 0 -17 Q12 -32 0 -49Z','#f1c570',ex=f'id="{id}-flame"')+p('M0 -35 Q-4 -24 0 -20 Q5 -25 0 -35Z','#fff2bf')
 return g(id,b,x,y,s)
def stone_floor(z,y=825,dark=False):
 out=rect(0,y,1920,1080-y,'#3b4041' if dark else '#8c8070')
 for i in range(15):
  xx=(i-7)*220;out+=p(f'M{960+xx*.15} {y} L{960+xx*2} 1080',s='#292e31' if dark else '#6c6256',w=2)
 for yy in [y+24,y+64,y+125,y+211]:out+=p(f'M0 {yy} H1920',s='#292e31' if dark else '#6c6256',w=2)
 return out
def city(z,night=False):
 out=rect(0,0,1920,1080,f'url(#{z}-sky)')
 if night:out+=ell(1450,205,66,66,'#e4ddbc')+ell(1450,205,210,180,f'url(#{z}-light)')
 else:out+=ell(1460,240,165,165,'#efd3a5',ex='opacity=".5"')
 for layer in range(3):
  b='';base=690+layer*120
  for i in range(18):
   x=i*130-140;h=85+(i*79+layer*31)%220;yy=base-h
   col=['#6a7b84','#596770','#454d55'][layer] if night else ['#929997','#a59b87','#8d8775'][layer]
   b+=rect(x,yy,113,h,col)+p(f'M{x-8} {yy} L{x+52} {yy-45} L{x+124} {yy}Z','#484e54' if night else '#956f59')
   for j in range(3):
    for k in range(2):b+=arch(x+16+j*29,yy+26+k*53,15,32,'#d6b87b' if night and (i+j)%4==0 else '#38454d',sw=0)
  out+=g(z+'-town'+str(layer),b)
 out+=p('M0 914 Q780 774 1920 936 V1080 H0Z','#354e5a' if night else '#647d85')
 for i in range(16):out+=p(f'M{(i*233)%1920} {950+i*6} h{70+(i*79)%260}',s='#b2b6a1' if not night else '#718391',w=2,ex='opacity=".35"')
 # Bridge in foreground and its reflected arches.
 out+=p('M-80 903 Q920 643 1990 906 L1990 978 Q980 770 -80 983Z','#675d53')
 for i in range(9):out+=arch(65+i*220,855-70*math.sin(i/8*math.pi),135,160,'#344c58' if night else '#566d70',sw=3)
 out+=p('M-60 888 Q920 632 1990 890',s='#c4b28f',w=10)
 return out
def street(z,night=False):
 out=rect(0,0,1920,1080,f'url(#{z}-sky)')
 for side in [0,1]:
  b=rect(-100,-30,740,960,f'url(#{z}-wall)')+p('M-100 100 L640 270 V980 L-100 1080Z','#847663' if not night else '#33424b')
  for row in range(4):
   for k in range(4):b+=arch(10+k*155,95+row*175,78,125,'#3b4144',stroke='#b5a184',sw=7)+p(f'M{15+k*155} {191+row*175} H{83+k*155}',s='#bca78a',w=5)
  for k in range(17):b+=p(f'M-50 {k*65} H610',s='#453c34',w=1,ex='opacity=".18"')
  out+=f'<g transform="translate({1920 if side else 0} 0) scale({-1 if side else 1} 1)">{b}</g>'
 out+=rect(710,330,490,480,'#787c73')+arch(805,390,250,390,'#384449',sw=12)
 out+=p('M640 1080 L800 750 H1100 L1300 1080Z','#8f8e7f')+stone_floor(z,835,night)
 for i in range(4):out+=p(f'M{200+i*450} 0 V270 l45 23 45 -23 V0Z',BURGUNDY if i%2 else BLUE,ex=f'id="{z}-banner{i}"')
 return out
def hall(z):
 out=rect(0,0,1920,1080,'#5e544b')+rect(180,105,1560,720,f'url(#{z}-wall)')
 for i in range(5):
  x=170+i*357;out+=arch(x,130,290,620,'#313d48',stroke='#d0b590',sw=12)
  out+=p(f'M{x+20} 630 Q{x+130} 540 {x+270} 640 V730 H{x+20}Z','#596878')
  out+=column(z,z+'-column'+str(i),x-15,110,730,75)
 out+=stone_floor(z,820)
 # Chandeliers, luminous brass and many individual candles.
 for i in range(3):
  xx=310+i*650;ch=p('M0 -200 V0 M-160 5 Q0 100 160 5 M-118 -30 Q0 26 118 -30',s='#b39a65',w=6)+ell(0,13,167,17,'none',ex='stroke="#b39a65" stroke-width="5"')
  for j in range(7):ch+=candle(z,f'{z}-ch{i}-{j}',(j-3)*46,-8, .65)
  out+=g(z+'-chandelier'+str(i),ch,xx,185,.8)
 for i in range(8):
  guest=actor(z+'-guest'+str(i),z,'juliet' if i%2 else 'father' if i%3==0 else 'romeo',120+i*230,845-(i%3)*16,.29+(i%3)*.018,flip=i%2==0)
  guest=guest.replace(f'url(#{z}-blue)',f'url(#{z}-burgundy)' if i%3 else f'url(#{z}-robe)')
  out+='<g opacity=".52">'+guest+'</g>'
 out+=p('M0 1020 Q960 922 1920 1020 V1080 H0Z','#403b39')
 return out
def garden(z,balcony=True):
 out=city(z,True)+rect(840,80,1080,950,'#55534d')+rect(925,155,880,830,'#777061')
 for k in range(12):out+=p(f'M880 {170+k*65} H1920',s='#3c4141',w=2,ex='opacity=".3"')
 out+=arch(1110,140,445,445,'#252c35',stroke='#a49478',sw=20)
 out+=p('M1120 154 Q1180 270 1120 520 L1220 544 Q1292 306 1230 150Z','#7b4444',ex=f'id="{z}-curtainL"')+p('M1540 154 Q1480 270 1540 520 L1450 544 Q1380 306 1430 150Z','#7b4444',ex=f'id="{z}-curtainR"')
 if balcony:
  out+=rect(978,637,760,50,'#b7a58b')+rect(978,790,760,36,'#817b6c')
  for i in range(13):out+=p(f'M{1000+i*58} 676 q20 20 0 60 q-20 20 0 58 l28 0 q20 -20 0 -58 q-20 -20 0 -60Z','#a99b81')
  out+=rect(958,630,800,25,'#d0b997',6)
 out+=stone_floor(z,950,True)
 ivy=''
 for i in range(70):
  xx=870+math.sin(i*.8)*65+(i//20)*265;yy=250+(i*73)%660
  ivy+=p(f'M{xx:.1f} {yy} q-26 -32 -42 -11 q4 37 42 11 q18 -30 32 -7 q-3 30 -32 7Z','#32463d')
 out+=g(z+'-ivy',ivy)
 return out
def chapel(z,crypt=False):
 bg='#222d35' if crypt else '#756c5a';out=rect(0,0,1920,1080,bg)
 for i in range(5):
  x=60+i*400;out+=arch(x,75,325,800,'#182631' if crypt else '#a99c7d',stroke='#5f625c' if crypt else '#b9aa87',sw=22)
  out+=column(z,z+'-pillar'+str(i),x-10,80,840,100)
 if not crypt:
  out+=arch(718,135,490,570,'#34494f',stroke='#c5b695',sw=18)
  for i in range(6):
   xx=747+i*74;out+=p(f'M{xx} 310 L{xx+32} 215 L{xx+63} 310 V659 H{xx}Z',['#876a61','#8e9f8a','#c0a874'][i%3],s='#3b4141',w=6)
  out+=p('M960 195 V650 M758 430 H1174',s='#ddcba1',w=8)+p('M725 450 L1100 950 H1510 L1200 450Z','#eedba1',ex='opacity=".10"')
 out+=stone_floor(z,835,crypt)
 out+=rect(440,768,1050,190,'#535858' if crypt else '#9c8a6d',6)+p('M410 755 L1435 695 L1520 777 L440 842Z','#8f9190' if crypt else '#ccbb98')
 for i in range(7):out+=candle(z,f'{z}-candle{i}',200+i*260,835 if i%2 else 650,.8)
 if crypt:out+=p('M0 50 L760 80 L1100 1030 H920Z','#a4bad0',ex='opacity=".055"')
 return out
def room(z,study=False):
 out=rect(0,0,1920,1080,'#55534c')+rect(100,75,1720,840,f'url(#{z}-wall)')+stone_floor(z,875,True)
 out+=arch(1130,110,530,675,'#263e53',stroke='#c0ac8a',sw=16)+p('M1390 145 V769 M1145 430 H1650',s='#a09277',w=12)
 out+=p('M1120 115 Q1100 390 1150 790 L1240 800 Q1190 427 1260 130Z','#6d393b',ex=f'id="{z}-curtainL"')+p('M1660 115 Q1690 390 1640 790 L1550 800 Q1600 427 1530 130Z','#6d393b',ex=f'id="{z}-curtainR"')
 if study:
  for row in range(4):
   out+=rect(150,160+row*150,670,110,'#41392f')
   for j in range(16):out+=rect(163+j*40,175+row*150+(j%3)*5,30,80-(j%3)*5,['#6a4542','#536164','#8c7554'][j%3],2,'#b59b70',1)
  out+=p('M460 764 H1430 L1520 850 H360Z','#8d6b4c')+path_table(z)
  out+=candle(z,z+'-desk-candle',1300,735,1.2)
 else:
  out+=rect(235,700,1050,125,'#694a3a',10)+p('M225 724 Q600 651 1304 724 L1340 855 H195Z','#c0a78a')+p('M244 758 Q740 710 1290 776 V871 H228Z','#d7c5a6')
  out+=rect(200,260,38,610,'#70513c',9)+rect(1280,250,38,620,'#70513c',9)+p('M175 270 Q720 90 1345 258',s='#6b4834',w=30)
  out+=p('M202 281 Q339 310 273 755 L387 768 Q480 430 391 239Z','#743e40',ex=f'id="{z}-bed-curtain"')
 return out
def path_table(z):
 return p('M470 850 L445 1080 H485 L530 850 M1380 850 L1445 1080 H1480 L1430 850','#5a4334')+p('M600 740 L900 721 L1010 786 L686 802Z','#d9c9a3',s='#a2906f',w=2)+p('M640 760 L892 745 M662 778 L943 761',s='#6f6b59',w=2)+rect(1090,730,37,62,'#7eafb1',8,'#c1a676',2)+ell(1108,730,19,7,'#c2b698')
def gate(z):
 out=street(z)+rect(510,90,900,830,'#72736b')+arch(660,160,600,770,'#22333e',stroke='#a49375',sw=18)
 for i in range(15):out+=rect(688+i*38,334,14,596,'#444b4a',6)
 for y in [420,660,850]:out+=rect(682,y,560,16,'#3e4443')
 out+=p('M500 90 L960 0 L1420 90Z','#5a5953')+stone_floor(z,905)
 return out
def letter(z):
 out=gate(z)+p('M0 0 L1920 1080 M-400 0 L1520 1080',s='#b9c4c2',w=1,ex='opacity=".1"')
 envelope=p('M-220 -115 H220 V115 H-220Z','#e0cfaa',s='#a99473',w=2)+p('M-220 -115 L0 46 L220 -115 M-220 115 L-40 -6 M220 115 L40 -6',s='#a99473',w=3)+ell(0,38,30,27,'#8c3436')+p('M-10 20 V55 M-19 38 H0',s='#b95a53',w=2)
 out+=g(z+'-letter',envelope,960,780,.85)
 return out
