from PIL import Image, ImageDraw, ImageFont
from random import Random
from math import sin,pi

def draw(s,night,t,date):
    frame=t
    t=(frame//2)%12
    rng=Random(3107)
    rand=rng.randint
    lv=s['level']
    idle=s['idle']
    winter=idle>=15 or date.month==12 and date.day in range(20,27)
    def c(day,dark):
        return '#'+(dark if night else day)
    im=Image.new('RGB',(360,116))
    d=ImageDraw.Draw(im)
    def box(x,y,w,h,color):
        d.rectangle((x,y,x+w-1,y+h-1),color)
    def oval(x,y,w,h,color):
        d.ellipse((x-w,y-h,x+w,y+h),color)
    def poly(points,color):
        d.polygon(points,color)
    ink=c('163e40','081727')
    white=c('fff7ce','fff2b5')
    sky=c('78d5ef','122347')
    for i in range(8):
        a,b=bytes.fromhex(sky[1:]),bytes.fromhex(c('ffebac','8964a1')[1:])
        box(0,i*8,360,8,tuple((x*(7-i)+y*i)//7 for x,y in zip(a,b)))
    oval(275,22,15,15,c('fff1ad','394575'))
    oval(275,22,11,11,white)
    if night:
        oval(279,19,9,9,sky)
    for i in range(66):
        x,y=rand(0,359),rand(1,43)
        if night and abs(x-275)>15:
            box(x,y,1,1,white)
            if (i+t)%12==0:
                box(x-1,y,3,1,white)
                box(x,y-1,1,3,white)
    for x,y in [(18,22),(128,14),(177,26),(300,17),(54,33)]:
        for j,h in enumerate([2,5,9,7,4,2]):
            box(x+j*6,y-h,7,h,c('fffde3','394378'))
    for layer,col in enumerate([c('85bdbe','42477a'),c('539da2','233963'),c('287e77','102c48')]):
        for x in range(-30,400,22):
            y=rand(26,49)+layer*7
            poly([(x-55,72),(x,y),(x+51,72)],col)
            if layer==2:
                for k in range(6):
                    u=x+k*4
                    poly([(u-5,68),(u,rand(42,60)),(u+6,68)],col)
    grass=c('91cd58','297061')
    shade=c('429455','12453f')
    light=c('c9ea69','48a47b')
    box(0,64,360,52,shade)
    oval(172,96,226,30,grass)
    for i in range(460):
        box(rand(0,360),rand(68,115),rand(1,4),1,[shade,light][i%2])
    if lv>=20:
        for w,h,col in [(105,22,shade),(102,20,c('f6d787','457b77')),(101,18,c('37acc0','174666')),(90,15,c('68dcdc','276387'))]:
            oval(270,90,w,h,col)
        for i in range(44):
            x,y=rand(186,349),rand(78,102)
            box(x+int(2*sin((i+t)*pi/6)),y,rand(2,9),1,c('cbfff6','7dc1c6'))
        for x,y in [(221,96),(287,84),(240,101)]:
            oval(x,y,5,1,shade)
            box(x-1,y-2,3,2,'#ff9ba9')
    if lv>=10:
        poly([(87,76),(99,76),(160,116),(104,116)],c('ecc278','79646b'))
    if lv>=25:
        # Cross the entire pond from the far grass to the near bank.
        def span(y):
            return 265, 9+(y-66)//8
        for y in range(66,113):
            x,w=span(y)
            box(x-w,y,2*w+1,1,ink)
            if (y-66)%4:
                box(x-w+1,y,2*w-1,1,c('bd6839','914447'))
                if (y-66)%4==1:
                    box(x-w+1,y,2*w-1,1,c('ffcc76','ed9756'))
        for side in [-1,1]:
            for y in range(66,113):
                x,w=span(y)
                u=x+side*w
                box(u-1,y-6,3,1,ink)
                box(u,y-6,1,1,'#da8547')
                if (y-66)%11==0:
                    box(u-2,y-9,5,11,ink)
                    box(u-1,y-8,3,9,'#995039')
                    box(u-2,y-9,5,2,white)
    def tree(x,y,r):
        oval(x,y,r,3,shade)
        box(x-3,y-r,7,r,ink)
        box(x-2,y-r,3,r,'#98503d')
        cols=[ink,c('186448','09363a'),c('339446','0b5c50'),c('77be36','12806a'),light]
        if idle>=8:
            cols[2:]=['#aa5430','#df8937','#ffd05e']
        if winter:
            cols[3:]=['#8ec9c7','#eefaff']
        for j in range(3):
            for k in range(6-j*2):
                u=x+(k*2-(5-j*2))*r//6
                v=y-r-j*r//2+rand(-2,2)
                for l,col in enumerate(cols):
                    oval(u-l//2,v-l*2,max(2,r//2-l),max(1,r//2-l),col)
                if lv>=75:
                    box(u,v,2,2,'#ffde74')
    for x in [4,32,144,320,353]:
        tree(x,69,rand(11,17))
    if lv>=60:
        for x in range(291,306):
            box(x,49,1,30,c('94e7ed','4589a1'))
            box(x,49+(x*5+t*2)%24,1,5,white)
    if lv>=40:
        box(199,42,11,26,white)
        for i in range(4):
            a=pi*(i/2+t/24)
            d.line((204,44,204+int(17*sin(a)),44+int(17*sin(a+pi/2))),ink,3)
    if lv>=10:
        y=44 if lv<50 else 33
        box(65,y,57,34+44-y,ink)
        for i in range(y+1,76,4):
            box(67,i,53,3,c('e49c55','9a5151'))
        box(106,y-21,7,16,ink)
        for i in range(3):
            h=(t+i*4)%12
            oval(109+h//3,y-23-h,2+h//4,2,c('fffadb','8586a5'))
        for i in range(24):
            w=10+i
            box(93-w,y-22+i,w*2,4,ink)
            box(95-w,y-22+i,w*2-4,2,['#933748','#d55336','#f78046','#ffac56'][i%4] if not night else ['#542448','#863352','#b94657','#e55a50'][i%4])
        box(86,55,14,23,ink)
        box(88,57,10,19,'#934533')
        box(95,67,2,2,white)
        for x in [71,104]:
            box(x,55,12,14,ink)
            for u in [x+2,x+7]:
                for v in [57,63]:
                    box(u,v,4,5,c('81e1dd','ffda68'))
            box(x-1,69,14,2,white)
    tree(13,95,28)
    tree(346,98,28)
    if lv>=5:
        tree(47,83,min(24,11+lv//4))
    box(130,85,1,6,ink)
    oval(128,85,2,1,light)
    oval(132,83,2,1,shade)
    for i in range(60 if lv>=30 else 13):
        x,y=rand(0,359),rand(83,115)
        if 100<x<200 or 174<x<328 and y<110: continue
        box(x,y,1,4,shade)
        box(x-1,y,3,2,['#ff8396',white,'#ffce38'][i%3])
    # Hand-pixelled sprites
    def sprite(x,y,rows):
        colors={'#':ink,'s':'#ffb781','g':'#40e39b','w':white,'o':'#f18b39','b':'#436285'}
        for j,row in enumerate(rows.split('/')):
            for k,ch in enumerate(row):
                if ch!='.': box(x+k,y+j,1,1,colors[ch])
    oval(160,91,13,2,shade)
    sprite(151,71,'..#######/.#########/###########/###########/####ssssss#/###ss#sss#/ss#ss#sss#/s##ssssss/.##sssss/..ggggg/.ggggggg/#gggggggg/#gggggggss/#gggggggss/##ggggg####/########bb##/..bbbbbbbbbb/..bbbb...###/..####...###')
    if idle==0:
        sprite(160,81,'....#######/....#ggggg#/...#ggwgg# /...#ggggg#/#########'.replace(' ',''))
    elif lv>=20:
        d.line((162,84,183,65),ink,2)
        d.line((183,65,204,87),white)
        box(203,87+int(sin(t*pi/6)*2),3,2,'#f75844')
    else: box(162,82,6,5,white)
    if lv>=15:
        # One round trip per loop, with a short pause at each end.
        phase=frame%24
        facing=1 if frame<24 else -1
        running=phase<20
        x=103+facing*(min(phase,20)*5-50)
        step=phase%6 if running else 1
        y=104-[1,0,1,2,2,1][step]
        oval(x,106,10,1,shade)
        def mark(u,v,w,h,color):
            box(x+(u if facing>0 else 1-u-w),y+v,w,h,color)
        orange='#ff9139'
        for i in range(8):
            h=round(i*(0.7+0.38*sin(frame*pi/6)))
            mark(-6-i,-4-h,3,3,orange if i<6 else white)
        for side in [-1,1]:
            stride=[-2,-1,1,3,2,0][step] if running else 0
            for j in range(3):
                mark(side*(4+round(stride*j/2)),-2+j,3,1,orange if j<2 else white)
        oval(x,y-4,7,3,orange)
        mark(-3,-3,8,2,white)
        for u in [-4,-1,2]:
            mark(u,-7,1,2,'#ad4924')
        head=['o.....o','oo...oo','ooooooo','ooooooo','oo#ooo#','oowwwww','.wwwwww']
        for j,row in enumerate(head):
            for k,ch in enumerate(row):
                if ch!='.':
                    mark(3+k,j-10,1,1,{'o':orange,'#':ink,'w':white}[ch])
    for i in range(19):
        x=rand(0,359)
        y=rand(44,104)+int(sin((i+t)*pi/6)*3)
        if night and (i+t)%12<7:
            box(x,y,2,2,'#e8ff83')
        elif not night and i%4==0:
            box(x,y,3,1,white)
            box(x+2,y-(t%2),2,1,'#ff8b53')
    if idle>=4:
        for i in range(17):
            box(rand(0,359),(i*17+t*2)%24+60,2,1,white if winter else '#e69637')
    out=Image.new('RGB',(1080,414),c('113d35','081923'))
    out.paste(im.resize((1080,348),Image.Resampling.NEAREST))
    p=ImageDraw.Draw(out)
    font=ImageFont.truetype('DejaVuSansMono-Bold.ttf',21)
    def label(x,text,color='#e7fff2'):
        p.text((x,367),text,font=font,fill=color)
    label(24,'KURO’S GARDEN')
    label(235,'LV %02d'%lv,'#73f4b0')
    p.rectangle((328,376,500,386),'#28534f')
    ratio=1 if lv==100 else (s['xp']-3*(lv-1)**2)/(3*(2*lv-1))
    p.rectangle((328,376,328+int(172*ratio),386),'#73f4b0')
    label(520,str(s['xp'])+' XP')
    label(704,'STREAK '+str(s['streak'])+'D')
    label(900,'DORMANT' if idle>=15 else 'CODING' if idle==0 else 'FISHING' if lv>=20 else 'RESTING','#ffd287')
    return out
