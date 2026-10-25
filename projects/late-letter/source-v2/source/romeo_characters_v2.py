"""Articulated, naturalistic SVG cast for the second Romeo & Juliet edition.

No external SVG definitions or browser dependencies.  Bone names and origins are
compatible with romeo_art.actor; details are deliberately local to each actor.
"""
from html import escape


def p(d, f='none', s='none', w=1, ex=''):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'


def rect(x, y, w, h, f, r=0, s='none', sw=1, ex=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'


def ell(x, y, rx, ry, f, ex=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {ex}/>'


def g(id, b, x=0, y=0, sc=1, extra=''):
    return f'<g transform="translate({x} {y}) scale({sc})" {extra}><g id="{id}">{b}</g></g>'


def _linear(id, stops, x1='0%', y1='0%', x2='100%', y2='30%'):
    body=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{body}</linearGradient>'


def _radial(id, color, opacity, cx='38%', cy='35%', r='70%'):
    return f'<radialGradient id="{id}" cx="{cx}" cy="{cy}" r="{r}"><stop stop-color="{color}" stop-opacity="{opacity}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'


def hand(id, skin, closed=False):
    """Adult right-facing hand; wrist at (0,0), palm 23w, longest finger y=43."""
    if closed:
        silhouette='M-10 0 C-13 7 -15 12 -13 24 Q-11 34 -3 37 L10 36 Q17 32 17 24 L15 11 Q14 4 8 7 Q6 0 0 4 Q-5 -2 -10 0Z'
        out=p(silhouette,skin,'#97634f',.55,ex=f'id="{id}"')
        out+=p('M-10 12 Q-2 8 5 13 L12 24 Q13 30 8 30 L1 20 M-8 6 L-7 15 M0 5 L1 14 M8 8 L9 15',s='#9b6d57',w=.65)
        out+=p('M-9 23 Q-3 27 5 26 M-7 31 Q-2 33 3 32',s='#ba8c71',w=.7)
        return out
    silhouette='M-10 -2 Q-12 6 -11 14 L-12 27 Q-13 34 -9 36 Q-6 37 -5 32 L-3 22 L-2 40 Q-1 46 3 44 L5 23 L7 42 Q9 47 12 43 L12 22 L16 38 Q18 41 21 38 L18 18 L25 24 Q29 25 29 21 L20 9 Q16 3 10 3 L9 -2Z'
    out=p(silhouette,skin,'#9e715a',.6,ex=f'id="{id}"')
    out+=p('M-6 14 Q1 9 9 15 M-5 21 Q1 19 7 21 M13 11 Q9 16 11 23',s='#aa795f',w=.6)
    out+=p('M1 35 L2 40 M9 36 L10 41 M17 31 L18 36',s='#efcbb0',w=1.3,ex='opacity=".65"')
    out+=p('M-7 3 Q-5 9 -7 14',s='#f1d0b5',w=1.2,ex='opacity=".5"')
    return out


def _defs(id, female, friar, father, tybalt, older):
    color=('#81515b','#542d3c','#2f2431') if female else ('#956950','#624538','#362d29') if friar else ('#7b3d3f','#4f2732','#291f2a') if father or tybalt else ('#567081','#304957','#152b38')
    hair=('#77513c','#443026','#241e1c') if female else ('#adada2','#777b76','#414944') if friar else ('#635143','#3f3731','#211f1d') if father else ('#72533d','#443025','#231d1c')
    out=_linear(id+'-cskin',[('0%','#f2d3b4'),('42%','#dcb08e'),('73%','#bf8e70'),('100%','#94644e')])
    out+=_linear(id+'-cface',[('0%','#e4bd9e'),('22%','#f1d1b1'),('52%','#e4b897'),('80%','#c59377'),('100%','#a37461')],x2='100%',y2='15%')
    out+=_linear(id+'-cshadow',[('0%','#ce9a7e'),('100%','#9e6e59')])
    out+=_linear(id+'-ccloth',[('0%',color[2]),('21%',color[0]),('52%',color[1]),('78%',color[0]),('100%',color[2])])
    out+=_linear(id+'-csleeve',[('0%',color[2]),('37%',color[0]),('65%',color[1]),('100%',color[2])])
    out+=_linear(id+'-clinen',[('0%','#948875'),('24%','#d8c9ae'),('42%','#f4e4c8'),('66%','#d4c0a0'),('100%','#8d806d')])
    out+=_linear(id+'-chair',[('0%',hair[2]),('30%',hair[0]),('62%',hair[1]),('100%',hair[2])])
    out+=_linear(id+'-cleg',[('0%','#1d262b'),('36%','#414b4d'),('65%','#303a3d'),('100%','#17232a')])
    out+=_linear(id+'-cboot',[('0%','#171b1c'),('34%','#534134'),('55%','#392b24'),('100%','#201e1c')])
    out+=_linear(id+'-cmetal',[('0%','#5b6567'),('40%','#d5dcda'),('49%','#edf0e7'),('55%','#a5b0b1'),('100%','#65777e')])
    out+=_radial(id+'-cflush','#ba6c61',.27)
    out+=_radial(id+'-cglow','#fff1d9',.23)
    out+=_radial(id+'-cground','#101820',.32,cx='50%',cy='50%',r='50%')
    # Pupils may move at most about 3 units in either direction without leaving the lids.
    out+=f'<clipPath id="{id}-c-eyeclip">'+p('M-30 0 Q-19 -6.3 -7 -.2 Q-18 4.4 -30 0Z')+p('M18 -.3 Q26 -5.7 34 -1 Q27 3.8 18 -.3Z')+'</clipPath>'
    return '<defs>'+out+'</defs>'


def _eyes(id, mood, female, older):
    whites=p('M-30 0 Q-19 -6.3 -7 -.2 Q-18 4.4 -30 0Z','#e5ddc9')+p('M18 -.3 Q26 -5.7 34 -1 Q27 3.8 18 -.3Z','#dbd6c2')
    pupils=''
    for xx, yy, rr in [(-16.5,-.4,3.6),(28,-.7,3.0)]:
        pupils+=ell(xx,yy,rr,4.2,'#68726b' if female else '#665c48')
        pupils+=ell(xx+.2,yy+.15,rr*.48,3.1,'#222a29')
        pupils+=ell(xx-1.0,yy-1.6,.82,1.05,'#f8ecda')
    whites+=f'<g clip-path="url(#{id}-c-eyeclip)"><g id="{id}-pupils">{pupils}</g></g>'
    whites+=p('M-30 0 Q-19 -6.3 -7 -.2',s='#5d4034',w=1.25 if female else 1.05,ex=f'id="{id}-lidL"')
    whites+=p('M18 -.3 Q26 -5.7 34 -1',s='#634537',w=1.05,ex=f'id="{id}-lidR"')
    whites+=p('M-28 2 Q-18 5.3 -8 .8 M19 1 Q27 4.1 33 0',s='#a07560',w=.55)
    whites+=p('M-30 -4 Q-18 -10 -7 -4 M19 -4 Q27 -8 34 -4',s='#ae8067',w=.65,ex='opacity=".75"')
    if female:
        whites+=p('M-29 -1 L-31 -2.5 M-27 -2.1 L-29 -4 M32 -1.9 L34 -3',s='#50372e',w=.65)
    if older:
        whites+=p('M-30 5 Q-19 9 -8 5 M18 4 Q28 8 35 3 M-33 -1 l-5 -1 M35 -1 l5 -3',s='#a07661',w=.8)
    return f'<g transform="translate(0 -65)"><g id="{id}-eyes">{whites}</g></g>'


def _head(id, female, friar, father, tybalt, older, mood):
    skin=f'url(#{id}-cskin)';face=f'url(#{id}-cface)';hair=f'url(#{id}-chair)'
    # At the nape the head meets the neck at y=0.  Faces are short, asymmetric
    # three-quarter portraits, with eye line -65 and speech shapes centred -19.
    out=''
    if female:
        # A complete rear mass, bun, braids and a loose lock; no two straight strips.
        out+=p('M-32 -113 C-67 -101 -64 -57 -56 -27 C-53 -9 -61 11 -55 29 C-50 42 -34 43 -28 28 L-24 -16 L30 -17 L31 37 C55 33 67 7 57 -14 C52 -27 61 -66 48 -94 Q40 -117 11 -123Z',hair)
        out+=ell(-42,-80,22,31,hair)
        out+=p('M-57 -80 Q-47 -101 -31 -91 M-59 -69 Q-47 -85 -29 -77 M-54 -55 Q-43 -69 -30 -63',s='#8c6346',w=1.2,ex='opacity=".6"')
    if female:
        silhouette='M-33 -103 C-13 -121 16 -116 33 -99 C44 -82 44 -56 35 -34 C29 -15 17 1 4 5 C-9 5 -27 -9 -34 -28 C-43 -50 -44 -84 -33 -103Z'
    elif friar:
        silhouette='M-35 -103 C-18 -126 20 -123 37 -100 C47 -78 44 -45 36 -23 C29 -6 17 5 0 4 C-20 3 -35 -14 -40 -37 C-47 -66 -45 -84 -35 -103Z'
    elif father:
        silhouette='M-36 -101 C-18 -121 18 -116 37 -96 C49 -76 46 -48 39 -23 L24 -1 Q4 11 -14 2 L-33 -17 Q-45 -47 -43 -76 Q-44 -92 -36 -101Z'
    else:
        silhouette='M-34 -105 C-12 -123 20 -116 36 -96 C45 -79 44 -52 36 -30 L24 -9 Q13 4 0 4 L-22 -7 Q-36 -23 -40 -43 C-47 -68 -43 -91 -34 -105Z'
    # Far ear behind the right cheek, near ear separately modelled.
    out+=p('M35 -69 Q47 -76 47 -63 Q46 -45 36 -41Z',skin)
    out+=p('M40 -64 Q46 -67 42 -51',s='#a6755b',w=.8)
    out+=p(silhouette,face,'#a7755e',.45)
    out+=p('M25 -101 C40 -86 40 -60 33 -38 Q27 -16 13 -3 Q27 -4 36 -27 C45 -57 46 -86 34 -100Z','#a97560',ex='opacity=".28"')
    out+=p('M-32 -41 Q-23 -31 -19 -10 L0 3 Q-19 -1 -29 -14Z','#ac765f',ex='opacity=".22"')
    out+=ell(-22,-41,18,14,f'url(#{id}-cflush)',ex=f'id="{id}-cheek"')
    out+=ell(-15,-83,27,22,f'url(#{id}-cglow)')
    out+=p('M-37 -67 C-50 -77 -52 -65 -46 -51 Q-42 -42 -35 -44Z',skin)
    out+=p('M-43 -65 Q-49 -65 -44 -54 Q-40 -57 -40 -51 M-44 -50 Q-41 -47 -38 -49',s='#a97660',w=.75)
    # Nose is a lit bridge and a very small nostril, never a long single stripe.
    out+=p('M6 -68 Q8 -56 8 -49 Q8 -42 3 -38 Q10 -32 21 -37 Q20 -42 15 -46 L13 -66Z',f'url(#{id}-cshadow)',ex='opacity=".42"')
    out+=p('M8 -64 Q10 -53 10 -45 Q8 -40 10 -38 Q14 -37 17 -39',s='#ecc6a4',w=2.0,ex='opacity=".8"')
    out+=p('M12 -35 Q16 -38 20 -36',s='#976451',w=.8)
    out+=p('M10 -30 L9 -25',s='#be8b70',w=.6)
    if older:
        out+=p('M-26 -91 Q-8 -95 15 -90 M-25 -86 Q-9 -89 9 -86 M-29 -34 Q-25 -23 -25 -14 M24 -33 Q29 -21 26 -12',s='#a77863',w=.7,ex='opacity=".75"')
        out+=p('M-25 -28 Q-21 -24 -20 -18 M24 -27 Q26 -20 24 -14',s='#ebc0a0',w=.7,ex='opacity=".5"')
    brows={
        'soft': 'M-31 -77 Q-21 -81 -8 -77 M18 -76 Q28 -79 35 -74',
        'tender':'M-31 -77 Q-20 -82 -8 -78 M18 -77 Q27 -80 35 -75',
        'sad':'M-31 -76 Q-21 -77 -8 -82 M18 -81 Q28 -77 35 -75',
        'angry':'M-31 -82 Q-18 -81 -8 -74 M18 -73 Q27 -80 35 -81',
        'surprise':'M-31 -81 Q-19 -88 -8 -82 M18 -82 Q28 -86 35 -80',
    }
    out+=p(brows.get(mood,brows['soft']),s='#543a2e' if not friar else '#77786b',w=2.0 if female else 2.6,ex=f'id="{id}-brows"')
    out+=_eyes(id,mood,female,older)
    # Keep the legacy d-animation coordinates.  Fixed lip planes add volume to
    # the articulated dark opening without drifting when it opens.
    upper='M-9 -20 Q-2 -22 3 -23 L8 -21 Q13 -23 19 -21 L24 -19 Q9 -17 -9 -20Z'
    lower='M-8 -19 Q7 -16 23 -19 Q17 -12 7 -12 Q-3 -12 -8 -19Z'
    out+=p(upper,'#ad736b' if female else '#a67565',ex=f'id="{id}-lip-upper"')
    out+=p(lower,'#c88f7e' if female else '#c0917b',ex=f'id="{id}-lip-lower"')
    out+=p('M-8 -19 Q8 -17 23 -19 Q9 -17 -8 -19Z','#76473f',ex=f'id="{id}-mouth"')
    out+=p('M1 -13 Q9 -11 16 -14',s='#ecc0a0',w=.65,ex='opacity=".75"')
    out+=p('M-5 -4 Q8 0 18 -5',s='#bd8d71',w=.6,ex='opacity=".6"')
    if female:
        # Flowing part and broad, softly lit locks.  Braided crown is composed
        # of small oblique strands rather than a ruler-straight headband.
        out+=p('M-40 -59 C-51 -70 -49 -97 -34 -116 Q-12 -134 13 -124 C31 -121 47 -109 47 -88 L37 -61 L32 -80 Q30 -99 13 -109 C-1 -99 -17 -94 -33 -96 L-37 -59Z',hair)
        out+=p('M-36 -99 C-19 -103 -4 -106 9 -118 M-32 -110 Q-12 -120 5 -121 M18 -117 Q36 -108 38 -91',s='#91674b',w=1.15,ex='opacity=".75"')
        out+=p('M-38 -93 Q-17 -103 5 -116',s='#b38a5b',w=2.0,ex='opacity=".8"')
        for j in range(9):
            xx=-36+j*4.7;yy=-94-j*2.45
            out+=p(f'M{xx:.2f} {yy:.2f} q2 -4 5 -4',s='#5a3c2c',w=1.15)
        out+=p('M-38 -72 C-47 -49 -42 -27 -45 -8 C-50 11 -42 23 -43 42',s='#51392b',w=5,ex=f'id="{id}-hairlock"')
        out+=p('M-38 -72 C-44 -50 -39 -27 -43 -8 C-47 10 -40 23 -41 39',s='#9f744f',w=1.0,ex='opacity=".75"')
        out+=ell(-41,-44,2.2,3.6,'#e4d2a0')+ell(-41,-38,2.6,3.8,'#eee4c8')
        out+=ell(39,-42,1.7,3,'#d8c395')
    elif friar:
        # A weathered older man with a high bald crown and silver temple hair.
        out+=p('M-39 -63 C-50 -80 -48 -105 -32 -116 Q-24 -123 -13 -123 Q-32 -111 -33 -91 L-34 -60Z',hair)
        out+=p('M31 -113 Q48 -104 47 -81 L38 -58 L34 -87 Q38 -104 31 -113Z',hair)
        out+=p('M-44 -95 Q-42 -77 -38 -69 M-40 -106 Q-40 -90 -36 -80 M40 -97 L39 -74',s='#c7c8b8',w=.8)
        out+=p('M-32 -29 Q-28 -7 -10 2 Q2 10 17 4 Q31 -3 35 -25 L35 -9 Q28 12 7 19 Q-16 13 -30 -3Z',hair)
        for xx,yy in [(-23,-3),(-15,4),(-7,8),(2,11),(11,10),(21,4),(29,-5)]:
            out+=p(f'M{xx} {yy} l2 7',s='#c3c1b1',w=.8)
        out+=p('M-5 -24 Q3 -28 9 -24 Q16 -27 24 -22 L21 -19 Q13 -22 9 -20 Q2 -23 -5 -20Z','#95968a')
    elif father:
        out+=p('M-40 -59 Q-52 -88 -37 -111 Q-22 -130 0 -124 Q19 -130 37 -112 Q49 -99 43 -73 L36 -58 L31 -90 Q21 -94 11 -105 Q-5 -110 -20 -102 Q-30 -96 -33 -77 L-35 -57Z',hair)
        out+=p('M-33 -31 Q-33 -12 -22 4 Q-6 20 12 18 Q31 10 38 -14 L35 -34 Q32 -11 20 -7 Q9 0 -5 -5 Q-21 -10 -26 -27Z',hair)
        out+=p('M-6 -26 Q1 -29 10 -25 Q20 -29 28 -24 L26 -18 Q17 -23 10 -21 Q2 -22 -5 -19Z','#4c3a31')
        for j in range(8):
            xx=-23+j*7
            out+=p(f'M{xx} {-2+abs(j-4)*-2} l3 11',s='#9e8b73',w=.7,ex='opacity=".65"')
        out+=p('M-37 -99 Q-36 -80 -33 -67 M34 -101 Q39 -82 36 -70',s='#b1a18a',w=1.7)
    else:
        # One sculpted sweep with a few organic strands, no repeated scallops.
        out+=p('M-39 -60 C-51 -78 -47 -100 -36 -114 Q-44 -120 -31 -126 Q-20 -134 -6 -128 Q12 -137 27 -125 Q40 -126 47 -112 Q56 -104 46 -87 L38 -58 L33 -80 L31 -99 Q18 -94 9 -102 Q-6 -91 -21 -99 Q-30 -92 -34 -77 L-35 -58Z',hair)
        out+=p('M-32 -114 C-13 -108 3 -126 23 -119 M-31 -106 Q-14 -100 2 -112 M7 -105 Q23 -100 34 -110 M35 -107 Q43 -94 37 -80',s='#8c6343',w=1.3,ex='opacity=".68"')
        out+=p('M-28 -123 Q-10 -119 -1 -126 M14 -126 Q26 -125 31 -117',s='#b08b60',w=.8,ex='opacity=".65"')
        if tybalt:
            out+=p('M-26 -12 L-19 -3 M25 -14 L23 -3 M-3 1 Q9 5 17 -1',s='#6b4c3d',w=1.2,ex='opacity=".65"')
            out+=p('M-25 -73 L-13 -57',s='#bd8e72',w=.6)
    # No baked-in tears: sadness is brow shape, gaze and direction.
    return out


def actor(id, z, kind='romeo', x=960, y=930, scale=1, flip=False, mood='soft', elder=False, weapon=False):
    female=kind=='juliet';friar=kind=='friar';father=kind=='father';tybalt=kind=='tybalt'
    older=bool(elder or friar or father)
    skin=f'url(#{id}-cskin)';cloth=f'url(#{id}-ccloth)';sleeve=f'url(#{id}-csleeve)';linen=f'url(#{id}-clinen)'
    out=_defs(id,female,friar,father,tybalt,older)
    out+=ell(0,7,120 if female or friar else 77,23,f'url(#{id}-cground)')
    # Articulated legs remain present underneath skirts and robes for acting.
    for side,xx in [('L',-27),('R',27)]:
        thigh=p('M-24 0 Q-30 72 -19 162 Q-1 170 18 163 Q29 87 25 0Z',f'url(#{id}-cleg)')
        thigh+=p('M-14 10 Q-17 91 -10 150 M17 22 Q18 87 12 131',s='#71807e',w=1.2,ex='opacity=".27"')
        shin=p('M-19 -5 Q-22 48 -15 104 L-16 146 Q-2 152 17 145 L17 105 Q22 43 18 -5Z',f'url(#{id}-cleg)')
        shin+=p('M-16 87 Q-1 92 17 85 L21 145 Q30 150 44 159 Q50 166 44 173 L-21 173 L-21 155 L-18 120Z',f'url(#{id}-cboot)')
        shin+=p('M-16 87 Q0 92 17 85 M-18 97 Q0 101 17 95 M-19 168 H44',s='#8a7259',w=1.1,ex='opacity=".6"')
        shin+=p('M0 102 Q-1 133 9 150 Q20 155 35 158',s='#bba182',w=1.1,ex='opacity=".22"')
        thigh+=g(id+'-shin'+side,shin,0,164)
        out+=g(id+'-leg'+side,thigh,xx,-330)
    if female:
        skirt=p('M-43 -370 C-50 -254 -99 -94 -127 -9 Q-70 17 4 13 Q86 15 130 -8 C91 -151 60 -270 45 -370Z',linen)
        skirt+=p('M-43 -363 Q-48 -230 -91 -22 Q-75 -7 -56 -6 C-32 -128 -23 -259 -16 -365Z','#9d8d76',ex='opacity=".55"')
        skirt+=p('M20 -365 Q33 -195 75 4 Q95 1 110 -5 C68 -180 56 -292 44 -367Z','#ede0c0',ex='opacity=".8"')
        skirt+=p('M-7 -366 Q-24 -195 -30 11 Q-13 14 4 13 Q1 -148 8 -366Z','#f7ebd1',ex='opacity=".75"')
        for d in ['M-33 -337 Q-52 -151 -84 -3','M-19 -329 Q-31 -155 -43 5','M12 -331 Q16 -143 24 9','M31 -333 Q47 -138 67 4','M49 -301 Q68 -150 107 -9']:
            skirt+=p(d,s='#8e7d68',w=.7,ex='opacity=".65"')
        skirt+=p('M-126 -9 Q-7 29 130 -8',s='#7f6b52',w=2.5)
        skirt+=p('M-124 -16 Q-7 21 128 -16',s='#d1b98c',w=1.2)
        out+=g(id+'-skirt',skirt)
    elif friar:
        robe=p('M-58 -403 Q-69 -208 -92 -4 Q-1 25 96 -4 Q65 -209 61 -403Z',cloth)
        for d in ['M-40 -372 Q-52 -175 -64 1','M-13 -376 Q-24 -180 -21 10','M24 -376 Q31 -164 42 8','M44 -379 Q53 -178 70 1']:
            robe+=p(d,s='#b09778',w=1.6,ex='opacity=".32"')
        robe+=p('M-90 -4 Q0 25 96 -4',s='#352c28',w=3)
        out+=g(id+'-skirt',robe)
    if father:
        cape=p('M-70 -532 Q-94 -466 -94 -305 L-79 -146 Q-41 -125 -24 -168 L-34 -456Z',f'url(#{id}-ccloth)')
        cape+=p('M-78 -494 Q-89 -341 -77 -174 M-59 -492 Q-72 -314 -51 -160',s='#af7b68',w=1.2,ex='opacity=".26"')
        out+=g(id+'-cape',cape)
    neck=p('M-19 -581 L-21 -534 Q-1 -511 24 -535 L21 -584Z',skin)
    neck+=p('M-18 -571 Q0 -556 22 -569 L23 -548 Q6 -542 -20 -554Z','#a9765f',ex='opacity=".5"')
    neck+=p('M-15 -546 Q-4 -537 0 -537 M11 -547 L19 -542',s='#f0c9a7',w=.9,ex='opacity=".6"')
    if female:
        torso=p('M-60 -529 Q-45 -541 -26 -541 L-24 -516 Q-2 -497 27 -515 L26 -541 Q48 -538 62 -525 L51 -480 Q46 -443 40 -398 L44 -364 Q3 -343 -44 -362 L-39 -399 Q-45 -453 -53 -478Z',cloth)
        torso+=p('M-26 -540 L-24 -516 Q-2 -497 27 -515 L26 -541',s='#c6a875',w=2.8)
        torso+=p('M-39 -502 Q-29 -450 -34 -382 M33 -502 Q24 -442 33 -378',s='#c58b84',w=1.3,ex='opacity=".34"')
        torso+=p('M-5 -500 Q-12 -436 -7 -366 L10 -365 Q13 -435 9 -501Z','#392331',ex='opacity=".65"')
        for j in range(8):
            yy=-493+j*16
            torso+=p(f'M-6 {yy} L10 {yy+11} M10 {yy} L-6 {yy+11}',s='#ccb98d',w=.95)
            torso+=ell(-8,yy,1.2,1.2,'#d4b584')+ell(12,yy,1.2,1.2,'#d4b584')
        torso+=p('M-43 -367 Q1 -351 44 -368',s='#c4a56f',w=3.5)
        torso+=p('M-22 -531 Q-2 -512 23 -532',s='#d1b482',w=1.15)+ell(2,-520,3,4.6,'#cab379')
    elif friar:
        torso=p('M-73 -528 Q-45 -549 -23 -540 Q3 -523 28 -541 Q52 -546 76 -523 L63 -384 Q1 -352 -62 -383Z',cloth)
        torso+=p('M-27 -543 Q0 -512 30 -543 L52 -506 Q30 -468 -2 -465 Q-39 -479 -53 -508Z','#b19a77')
        torso+=p('M-27 -536 Q-5 -507 20 -527 Q28 -534 30 -539',s='#5c493b',w=3)
        torso+=p('M-46 -489 Q-37 -428 -43 -391 M43 -490 Q34 -431 41 -391',s='#ccb18b',w=1.3,ex='opacity=".3"')
        torso+=p('M-61 -392 Q0 -372 62 -392',s='#c1ad83',w=6)
        torso+=p('M10 -381 Q-4 -352 4 -316 Q10 -288 0 -261 M17 -382 Q28 -355 20 -330 L15 -301',s='#cfbb91',w=3)
        torso+=p('M-12 -523 Q-15 -475 0 -441 Q14 -477 14 -521',s='#484039',w=1.4)
        torso+=p('M0 -448 V-413 M-11 -438 H11',s='#cab27f',w=4)
    else:
        # Broad shoulder plane, a tapered fitted doublet and curved seams.
        torso=p('M-73 -528 Q-44 -547 -22 -540 Q1 -526 25 -541 Q53 -545 75 -526 L66 -472 Q56 -417 53 -367 Q4 -344 -54 -365 L-58 -428Z',cloth)
        torso+=p('M-22 -540 L-19 -515 L-3 -505 L0 -526 L10 -505 L28 -518 L25 -540 Q1 -529 -22 -540Z',linen)
        torso+=p('M-35 -530 Q-31 -481 -25 -437 L-26 -376 M39 -532 Q32 -467 32 -373',s='#93a0a2' if not father else '#bd8c74',w=1.2,ex='opacity=".5"')
        torso+=p('M1 -506 Q5 -441 3 -370',s='#142731' if not father else '#311f28',w=2.1)
        for j in range(8):
            yy=-497+j*16.5
            torso+=ell(9,yy,2.4,2.4,'#bdab7b')+ell(8.5,yy-.7,.7,.7,'#f0d8a5')
        torso+=p('M-55 -376 Q0 -359 55 -376 L54 -357 Q0 -340 -54 -357Z','#382d28')
        torso+=p('M-53 -372 Q1 -356 53 -372',s='#866e52',w=.8)
        torso+=rect(-11,-372,28,23,'#76603f',2,'#c4ab74',2)+rect(-6,-368,18,14,'#3d3028',1)+p('M2 -368 V-354 M-1 -361 H10',s='#c5ae7e',w=1.2)
        if father:
            torso+=p('M-64 -535 Q-40 -544 -20 -531 L-34 -497 Q-50 -507 -67 -511Z','#b09b80')
            torso+=p('M27 -534 Q51 -543 69 -530 L67 -507 Q51 -505 39 -496Z','#887963')
            for j in range(8):
                torso+=p(f'M{-61+j*3.7:.1f} {-528+j*.5:.1f} l-2 15',s='#d4c4a7',w=1,ex='opacity=".5"')
    out+=g(id+'-body',neck+torso)
    # Bones have local zero points.  Slightly overlapping sleeve heads prevent
    # disconnected elbows during extended gestures and sword choreography.
    for side,xx,angle in [('L',-55,7),('R',55,-8)]:
        armfill=linen if female else sleeve
        upper=p('M-21 -7 C-32 0 -30 26 -25 49 Q-23 82 -18 112 Q0 121 19 111 Q26 65 26 36 Q31 9 20 -7 Q0 -19 -21 -7Z',armfill)
        upper+=p('M-17 0 Q-18 28 -12 51 M15 3 Q22 39 15 66 M-18 88 Q-1 82 16 91',s='#f1dfbc' if female else '#b5bbb0',w=1.2,ex='opacity=".3"')
        upper+=p('M-25 41 Q-6 51 24 40',s='#7f725f' if female else '#1b2b32',w=1.2,ex='opacity=".5"')
        if female:
            upper+=p('M-20 -5 Q-7 8 19 -5',s='#a88f66',w=2.1)
            upper+=p('M-17 12 Q-5 25 -12 36 M3 10 Q13 25 10 39',s='#9a866d',w=.7,ex='opacity=".65"')
        fore=p('M-18 -7 Q-23 38 -14 99 Q0 107 14 99 Q22 43 18 -7Z',armfill)
        fore+=p('M-11 10 Q-13 55 -7 86 M12 15 Q16 51 10 82',s='#f0dec0' if female else '#7e9299',w=1.1,ex='opacity=".35"')
        fore+=p('M-15 91 Q-1 96 16 90 L16 109 Q0 115 -15 108Z',linen)
        fore+=p('M-15 96 Q0 102 16 96 M-15 105 Q1 112 16 105',s='#9f8b70',w=.7)
        wrist=''
        if weapon and side=='R':
            # Blade points toward -y in wrist coordinates; rotate this group
            # independently, typically 180 degrees, to follow extended fingers.
            sword=p('M-5 17 L-5 -201 L0 -247 L5 -201 V17Z',f'url(#{id}-cmetal)','#61747d',.65)
            sword+=p('M0 -232 V14',s='#eef2e8',w=.8)
            sword+=p('M-29 19 Q-7 12 0 18 Q9 12 29 19',s='#bfaa79',w=4.5)
            sword+=p('M0 20 V54',s='#5e4734',w=8)+ell(0,57,6.1,6.1,'#b9a375')
            sword+=p('M-3 25 L3 29 M-3 32 L3 36 M-3 40 L3 44',s='#b99c65',w=1.1)
            wrist+=f'<g id="{id}-sword">{sword}</g>'
        wrist+=hand(id+'-hand'+side,skin,closed=weapon and side=='R')
        fore+=g(id+'-wrist'+side,wrist,0,110)
        upper+=f'<g transform="translate(0 108)"><g id="{id}-fore{side}" transform="rotate(0)">{fore}</g></g>'
        out+=f'<g transform="translate({xx} -522)"><g id="{id}-arm{side}" transform="rotate({angle})">{upper}</g></g>'
    head=_head(id,female,friar,father,tybalt,older,mood)
    # A slight reduction gives a more adult head/body ratio; all named facial
    # elements still retain their documented coordinates for animation.
    out+=f'<g transform="translate(0 -564)"><g id="{id}-head"><g transform="scale(.91 .91)">{head}</g></g></g>'
    return f'<g transform="translate({x} {y}) scale({-scale if flip else scale} {scale})"><g id="{id}" data-layout-allow-overflow>{out}</g></g>'

