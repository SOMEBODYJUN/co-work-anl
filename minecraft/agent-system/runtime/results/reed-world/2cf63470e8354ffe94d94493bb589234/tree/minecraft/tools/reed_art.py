"""Build original 16px lacquer inlays, a portable vessel, paired trays and an enamel field phone.

Run python minecraft/tools/reed_art.py from any working directory. JSON UVs all refer
to a single 16px face. Only generated reed_* assets and our own translation keys change.
"""
import json
import math
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1] / 'mod/src/main/resources/assets/pineapple_workstation'
NS = 'pineapple_workstation:'
rng = Random(9421)


def write(name, data):
    target = ROOT / (name + '.json')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':'))+'\n')


def save(name, image, item=False):
    target = ROOT / ('textures/item' if item else 'textures/block') / ('reed_'+name+'.png')
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target)


def tile(color, spread):
    image = Image.new('RGB', (16, 16), color)
    for x in range(16):
        grain = rng.randint(-spread, spread)
        for y in range(16):
            shade = rng.randint(-spread, spread) + grain // 2
            image.putpixel((x,y), tuple(max(0,min(255,c+shade)) for c in image.getpixel((x,y))))
    return image


def path(draw, color, *pts):
    draw.line(pts, color, width=1)


def art():
    # Lacquer, gilt, pale metal and blue enamel have different high values even in low light.
    palette = {'ebony':('#351e24',5), 'red':('#a83225',8), 'gold':('#dda754',8),
               'reed':('#2f7f73',7), 'cord':('#20232a',4), 'ivory':('#eadbb8',8),
               'jade':('#90e3bc',3), 'brick':('#77462e',8)}
    for name,(hue,spread) in palette.items():
        save(name,tile(hue,spread))
    for name in ['border','eye','sun','bird','dial']:
        g=tile('#311d27',6)
        d=ImageDraw.Draw(g)
        red='#ce4931'
        deep='#803327'
        gold='#e8b264'
        bright='#ffdf9e'
        if name=='border':
            for y,c in [(0,'#190f1b'),(1,deep),(2,gold),(3,deep),(12,deep),(13,gold),(14,deep),(15,'#190f1b')]:
                d.line((0,y,15,y),fill=c)
            # Matched cloud meanders return to the same Y on both sides of a repeat.
            for a,b in [(0,1),(15,-1)]:
                path(d,red,(a,8),(a+3*b,5),(a+5*b,5),(a+7*b,7),(a+7*b,9),(a+5*b,11),(a+3*b,11),(a+2*b,10),(a+2*b,9),(a+4*b,7),(a+5*b,8))
                d.point((a+4*b,9),bright)
        elif name in ('eye','sun'):
            lit = name=='sun'
            rim='#76d9bc' if lit else gold
            core='#ebffca' if lit else red
            for i,c in enumerate([deep, '#39282b', rim]):
                d.rectangle((i,i,15-i,15-i),outline=c)
            for i in range(4):
                path(d,core,(3,7),(7,3),(8,3),(12,7))
                g=g.transpose(Image.Transpose.ROTATE_90)
                d=ImageDraw.Draw(g)
            d.rectangle((6,6,9,9),fill=rim)
            d.rectangle((7,7,8,8),fill=bright)
        elif name=='bird':
            g=tile('#a73222',7)
            d=ImageDraw.Draw(g)
            d.rectangle((0,0,15,15), outline='#23171d')
            d.arc((1,1,14,14),-60,225,fill=gold)
            path(d,bright,(3,6),(5,4),(7,4),(9,6),(7,8),(10,8),(13,5))
            path(d,bright,(4,7),(7,11),(10,11),(12,9))
            path(d,'#341e24',(5,6),(7,7),(6,9),(8,10),(10,10))
            d.point((6,5),'#1e1722')
        elif name=='dial':
            g=tile('#29685d',6)
            d=ImageDraw.Draw(g)
            d.ellipse((1,1,14,14),fill='#171d26',outline='#97b3a4')
            for i in range(10):
                phi=i*math.pi/5
                x,y=math.floor(7.5+5*math.cos(phi)),math.floor(7.5+5*math.sin(phi))
                d.rectangle((x,y,x+1,y+1),fill='#e4cf9b')
            d.ellipse((5,5,10,10),fill='#be5639')
            d.line((6,7,9,7),fill='#f0d8ab')
        save(name,g)
    print_art=Image.new('RGBA',(16,16))
    d=ImageDraw.Draw(print_art)
    d.rectangle((2,1,13,14),fill='#e1c48a',outline='#684432')
    d.line((3,2,12,2),fill='#fff4c9')
    for x,c in [(3,'#9d3e2b'),(8,'#342333')]:
        d.ellipse((x,4,x+4,9),outline=c)
        path(d,c,(x,5),(x+2,6),(x+1,8),(x+4,11))
    d.rectangle((10,10,12,12),fill='#ae3a2a')
    d.point((11,11),'#f6d888')
    d.rectangle((1,13,14,14),fill='#643733')
    d.line((2,13,13,13),fill='#9d5c34')
    save('print',print_art,True)


class Model:
    def __init__(self):
        self.elements=[]
        self.textures={'particle':NS+'block/reed_ebony'}

    def box(self, material, x0,y0,z0,x1,y1,z1, top=None, front=None):
        faces={}
        for face in ['down','up','north','south','west','east']:
            m=(top if face=='up' else front if face=='north' else None) or material
            self.textures[m]=NS+'block/reed_'+m
            faces[face]={'uv':[0,0,16,16],'texture':'#'+m}
        self.elements.append({'from':[round(f,3) for f in (x0,y0,z0)],
                              'to':[round(f,3) for f in (x1,y1,z1)],'faces':faces})

    def dump(self, name, handheld=False):
        data={'textures':self.textures,'elements':self.elements,'ambientocclusion':False}
        if handheld:
            data['display']={'gui':{'rotation':[36,23,0],'translation':[0,1,0],'scale':[1.04]*3},
                             'ground':{'translation':[0,3,0],'scale':[.55]*3},
                             'fixed':{'rotation':[33,0,0],'scale':[.9]*3}}
            for side in ['lefthand','righthand']:
                data['display']['firstperson_'+side]={'rotation':[15,10,0],'translation':[0,1.8,0],'scale':[.60]*3}
                data['display']['thirdperson_'+side]={'rotation':[5,0,0],'translation':[0,1.5,1],'scale':[.58]*3}
        write(('models/item/' if handheld else 'models/block/')+'reed_'+name,data)


def bowl(m,cx,cy,cz,k):
    # The bird is at the very bottom, visible only through the opening, with a chipped right ear.
    def b(mat,x,y,z,X,Y,Z,**kw):
        m.box(mat,cx+x*k,cy+y*k,cz+z*k,cx+X*k,cy+Y*k,cz+Z*k,**kw)
    b('ebony',-3,0,-1.65,3,.7,1.65)
    b('gold',-3.3,.7,-1.9,3.3,1.05,1.9)
    b('red',-4,1.05,-2.55,4,1.65,2.55,top='bird')
    for s in [-1,1]:
        def edge(mat,a,y,z,bx,Y,Z):
            b(mat,*((a,y,z,bx,Y,Z) if s==1 else (-bx,y,z,-a,Y,Z)))
        edge('ebony',3.85,1.65,-2.4,4.55,3.6,2.4)
        edge('gold',3.85,3.6,-2.4,4.65,3.85,2.4)
        edge('red',4.55,2.55,-1.65,6.4,3.3,1.65)
        edge('ebony',6.4,2.7,-1.1,7.05,3.2,1.1)
        edge('gold',5.1,3.3,-1.25,5.75,3.5,.3 if s==1 else 1.25)
        a,z=(2.2,2.85) if s==1 else (-2.85,-2.2)
        b('ebony',-3.85,1.65,a,3.85,3.6,z,front='border')
        b('gold',-3.85,3.6,a,3.85,3.85,z)


def tray(form):
    m=Model()
    for x in (1,12):
        for z in (2,11):
            m.box('ebony',x,0,z,x+3,6,z+3)
            m.box('gold',x-.15,.9,z-.15,x+3.15,1.5,z+3.15)
    m.box('red',2,4,2,14,7,14,front='border')
    m.box('ebony',0,6,1,16,8,15)
    m.box('gold',0,8,1,16,8.35,15)
    m.box('red',0,8.35,1,16,8.85,15)
    m.box('ebony',.6,8.85,1.6,15.4,9,14.4,top='border')
    if form < 2:
        m.box('red',2.8,9,5,13.2,9.1,11,top='bird')
        if form==1: bowl(m,8,9.1,8,.98)
    else:
        for z in [4.5,11.5]:
            m.box('red',3,9,z-2.7,13,9.15,z+2.7,top='bird')
            if z>8 or form==3: bowl(m,8,9.15,z,.88)
    m.dump('desk_'+str(form))


def exchange(form):
    m=Model()
    m.box('cord',1,0,2,15,1,15)
    m.box('reed',1,1,2,15,5,15)
    m.box('cord',3,2,1.72,9,3,2)
    m.box('ivory',10,2,1.76,13,4,2)
    m.box('reed',2,5,6,14,11,15,front='dial')
    m.box('cord',3,11,8,13,12,12)
    for x in (2,11):
        m.box('cord',x,10,7,x+3,13,13)
        m.box('ebony',x-.2,9.5,7,x+3.2,10,13)
    for x in (1.5,3):
        m.box('cord',x,3.4,4,x+.45,9,4.5)
    m.box('cord',1.5,3.4,4,3,4,4.5)
    m.box('cord',1.5,8.55,4,2,9,8)
    m.box('cord',3,5,4,3.45,5.45,6)
    m.box(['gold','ebony','jade','red','ivory'][form-4],11,5,3,13,6.5,5)
    if form==6: m.box('ivory',4,2,.6,8,2.55,2)
    m.dump('desk_'+str(form))


def main():
    art()
    for name in ['border','eye','sun']:
        key='reed_'+name
        write('blockstates/'+key,{'variants':{'':{'model':NS+'block/'+key}}})
        write('models/block/'+key,{'parent':'minecraft:block/cube_all','textures':{'all':NS+'block/'+key}})
    for i in range(9):
        (tray if i<4 else exchange)(i)
    write('blockstates/reed_desk',{'variants':{'form='+str(i):{'model':NS+'block/reed_desk_'+str(i)} for i in range(9)}})
    m=Model()
    bowl(m,8,5,8,1.08)
    m.dump('cup',True)
    write('models/item/reed_print',{'parent':'minecraft:item/generated','textures':{'layer0':NS+'item/reed_print'}})
    names={'item.reed_cup':'缺金漆耳杯','item.reed_print':'芦汊双鸟合拓','entity.reed_beast':'守线的双首木兽',
           'block.reed_border':'双卷云漆板','block.reed_eye':'伏目嵌漆板','block.reed_sun':'照归漆板','block.reed_desk':'芦汊旧物'}
    sounds={'wake':'木角绷紧','strike':'榫舌撞响','rest':'木架落定','dog':'菠萝应声','hollow':'空椁滴水',
            'line':'汛线里有杂音','clink':'杯耳轻叩','answer':'双耳合鸣'}
    for lang in ['en_us','zh_cn']:
        path=ROOT/'lang'/(lang+'.json')
        table=json.loads(path.read_text())
        for key,value in names.items():
            kind,name=key.split('.')
            table[kind+'.pineapple_workstation.'+name]=value
        table.update({'subtitles.pineapple_workstation.reed.'+k:v for k,v in sounds.items()})
        path.write_text(json.dumps(table,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__':
    main()
