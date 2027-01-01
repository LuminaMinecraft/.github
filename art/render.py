"""Run from the repository root with Python and Pillow."""
from PIL import Image, ImageDraw, ImageSequence
import random, math
rng=random.Random(49)
sky=Image.new('RGB',(224,68),'#170e30')
d=ImageDraw.Draw(sky)
def box(x,y,w,h,c):
    d.rectangle((x,y,x+w-1,y+h-1),fill=c)
for y,c in enumerate('21133d 281749 321d57 402364 542974 703684 9b4994 d569a5 f498b6'.split()):
    box(0,23+y*5,224,48,'#'+c)
for i in range(110):
    x,y=rng.randrange(224),rng.randrange(42)
    box(x,y,1,1,rng.choice(['#463067','#785293','#ae80bc']))
for x,y in [(12,21),(63,7),(165,33),(207,12),(140,14)]:
    box(x-1,y,3,1,'#9364ad')
    box(x,y-1,1,3,'#9364ad')
    box(x,y,1,1,'#ffe1ee')
# Partially shadowed square moon
box(180,16,14,14,'#ffb1c7')
box(180,16,11,11,'#a45a9b')
box(180,16,9,9,'#392052')
box(183,27,3,2,'#e085ad')
box(191,20,2,3,'#ef90b6')
for i in range(35):
    box(rng.randrange(224),rng.randrange(42,60),rng.randrange(3,22),1,'#97418a')
for layer,(c,top) in enumerate([('#522b73','#87448b'),('#301947','#603271'),('#120d27','#402051')]):
    for x in range(0,224,4):
        edge=min(x,224-x)
        y=min(70,39+layer*7+edge//3+round(math.sin(x*.13+layer)*3)+rng.randrange(-2,3))
        if y<68:
            box(x,y,4,30,c)
            box(x,y,4,1,top)
def pine(x,y,h,c):
    box(x,y-h,1,h+3,c)
    for k in range(2,h-1,3):
        w=1+k//4
        box(x-w,y-h+k,w*2+1,2,c)
        box(x-w+1,y-h+k+2,w*2-1,1,c)
for x,y,h in [(3,55,23),(12,58,18),(23,64,22),(31,67,12),(199,67,14),(207,63,20),(219,56,25)]:
    pine(x,y,h,'#120d27')
# A tiny lit observatory on the ridge
for x,y,w in [(36,55,12),(38,53,8),(40,51,4)]:
    box(x,y,w,12,'#211334')
    box(x,y,w,1,'#bd6ba6')
box(41,49,2,6,'#211334')
box(39,59,2,2,'#ffbb93')
box(44,59,2,2,'#ffbb93')
box(34,63,16,5,'#120d27')
orbit=Image.open('art/orbit.gif')
frames=[]
for frame in ImageSequence.Iterator(orbit):
    im=sky.copy()
    logo=frame.convert('RGBA').resize((120,68),Image.Resampling.NEAREST)
    im.paste(logo,(52,1),logo)
    frames.append(im.resize((896,272),Image.Resampling.NEAREST))
frames[0].save('assets/lumina.png')
frames[0].save('assets/lumina.gif',save_all=True,append_images=frames[1:],duration=orbit.info['duration'],loop=0)

# Inventory-style release sequence
glyphs=dict(P='65644',A='25755',C='34443',K='55655',S='74316',I='72227',G='34557',N='57775',T='72222',E='74647',R='65655',O='25552',L='44447',U='55552')
for mode,bg,fg,line in [('dark','#1c142d','#f4e4ff','#724f95'),('light','#f4eefb','#40255f','#b397d5')]:
    sky=Image.new('RGB',(224,34),bg)
    d=ImageDraw.Draw(sky)
    for x in (56,112,168):
        for i in range(-14,14,4):
            box(x+i,13,2,1,line)
        for i in range(4):
            box(x+15-i,13-i,1,1,line)
            box(x+15-i,13+i,1,1,line)
    ink='#140e26'
    for x,label in zip((28,84,140,196),('PACK','SIGN','TEST','ROLL OUT')):
        box(x-8,20,16,1,line)
        for i,ch in enumerate(label):
            for j,row in enumerate(glyphs.get(ch,'')):
                for k in range(3):
                    if int(row)&(4>>k):
                        box(x-2*len(label)+i*4+k,24+j,1,1,fg)
    box(20,6,16,14,ink)
    box(21,7,14,12,'#b96553')
    box(21,7,14,4,'#ffbd79')
    box(21,12,14,5,'#e78a55')
    box(26,7,4,8,'#fff0b6')
    box(26,11,4,1,'#ac644c')
    box(31,16,3,1,'#ffe291')
    box(78,5,11,15,ink)
    box(79,6,9,13,'#b69bda')
    box(79,6,9,11,'#f9e8ff')
    for y in (8,10,12):
        box(80,y,6,1,'#8967aa')
    box(85,15,5,6,ink)
    box(84,13,7,5,ink)
    box(85,14,5,3,'#ff6195')
    box(86,15,2,1,'#ffdebd')
    box(86,18,3,2,'#b5376b')
    box(137,5,6,9,ink)
    box(135,12,10,8,ink)
    box(133,14,14,4,ink)
    box(136,5,8,3,ink)
    box(137,6,6,1,'#cbdcff')
    box(138,8,4,6,'#7284c4')
    box(136,13,8,6,'#4b9ca4')
    box(134,15,12,2,'#68ebc5')
    box(136,14,2,2,'#dbfff7')
    box(139,9,1,3,'#dafaff')
    for y in (6,13):
        box(188,y,16,7,ink)
        box(189,y+1,14,5,'#75549d')
        box(189,y+1,14,1,'#d8afff')
        box(190,y+3,5,1,ink)
        box(200,y+3,2,2,'#81ffd5')
    sky.resize((896,136),Image.Resampling.NEAREST).save(f'assets/flow-{mode}.png')
