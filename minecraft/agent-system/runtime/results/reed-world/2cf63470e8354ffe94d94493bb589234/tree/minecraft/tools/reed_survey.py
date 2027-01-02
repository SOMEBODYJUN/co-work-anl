"""Read a saved, closed development world. Plot the block plan and two sections, never player data.
Only standard local 1.21.1 Anvil region chunks with zlib compression are supported.
"""
import argparse
from functools import lru_cache
from io import BytesIO
from pathlib import Path
import struct
import zlib
from PIL import Image, ImageDraw, ImageFont


def nbt(data):
    f=BytesIO(data)
    def number(fmt):
        return struct.unpack('>'+fmt, f.read(struct.calcsize('>'+fmt)))[0]
    def string():
        return f.read(number('H')).decode('utf8','replace')
    def payload(kind):
        if kind==10:
            out={}
            while (k:=number('B')):
                key=string()
                out[key]=payload(k)
            return out
        if kind==9:
            k=number('B')
            return [payload(k) for _ in range(number('i'))]
        if kind==8: return string()
        if kind==7: return f.read(number('i'))
        if kind in (11,12):
            return [number('I' if kind==11 else 'Q') for _ in range(number('i'))]
        return number('xbhiqfd'[kind])
    kind=number('B')
    string()
    return payload(kind)


def lookup(directory,origin):
    @lru_cache(None)
    def chunk(x,z):
        region=directory/'region'/f'r.{x//32}.{z//32}.mca'
        with region.open('rb') as f:
            f.seek(4*(x%32+32*(z%32)))
            offset=int.from_bytes(f.read(3),'big')
            if not offset: raise ValueError(f'No generated chunk at {x} {z}')
            f.seek(4096*offset)
            length=int.from_bytes(f.read(4),'big')
            if f.read(1)!=b'\x02': raise ValueError('Expected a zlib section')
            c=nbt(zlib.decompress(f.read(length-1)))
        return {s['Y']:s['block_states'] for s in c['sections'] if 'block_states' in s}
    def block(x,y,z):
        x,y,z=(a+b for a,b in zip((x,y,z),origin))
        section=chunk(x//16,z//16).get(y//16)
        if not section: return 'air'
        palette=section['palette']
        index=0
        if len(palette)>1:
            bits=max(4,(len(palette)-1).bit_length())
            cell=(y%16)*256+(z%16)*16+x%16
            word,col=divmod(cell,64//bits)
            index=(section['data'][word]>>(col*bits)) & ((1<<bits)-1)
        return palette[index]['Name'].split(':')[-1]
    return block


def swatch(b):
    if b in ('air','cave_air','void_air'): return '#f6f0db'
    if b=='reed_desk': return '#178277'
    if b in ('reed_border','reed_eye','reed_sun'): return '#e19e3d'
    if 'lantern' in b or 'frog' in b: return '#ffc932'
    if 'grass' in b or 'leaves' in b or 'fern' in b: return '#739657'
    if 'stair' in b or 'slab' in b: return '#af6d54'
    if 'mangrove' in b: return '#b23a2c'
    if any(k in b for k in ('mud','dirt','clay')): return '#b69770'
    if 'carpet' in b: return '#d65d40'
    return '#492832'


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('world',type=Path)
    parser.add_argument('origin',nargs=3,type=int,metavar='COORD')
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    if args.out.suffix!='.png' or args.out.exists(): parser.error('Choose a fresh PNG output')
    get=lookup(args.world,args.origin)
    im=Image.new('RGB',(1370,880),'#fcf9ef')
    draw=ImageDraw.Draw(im)
    ink='#392433'
    def label(x,y,words,size=17):
        draw.text((x,y),words,fill=ink,font=ImageFont.load_default(size))
    def panel(left,top,w,h,pitch,fn):
        for a in range(w):
            for b in range(h):
                x,y=left+a*pitch,top+b*pitch
                draw.rectangle((x,y,x+pitch-2,y+pitch-2),fill=swatch(fn(a,b)))
    label(40,21,'LUCHA    /    Saved block survey',27)
    label(40,68,'01   Y +1 / phone +2     /     South down.   X -20 ... +20')
    panel(40,110,41,52,13,lambda x,z: "reed_desk" if get(x-20,2,z)=="reed_desk" else get(x-20,1,z))
    for z in range(0,52,5): label(10,107+13*z,str(z),14)
    for x in range(-20,21,5): label(36+13*(x+20),88,str(x),14)
    label(641,68,'02   X 0     /     Telephone approach to nested coffin')
    panel(641,110,52,15,13,lambda z,y:get(0,13-y,z))
    for z in range(0,52,5): label(638+13*z,88,str(z),14)
    label(641,361,'03   Z +31     /     West aisle, sound chamber and raised eastern walk')
    panel(641,405,41,15,16,lambda x,y:get(x-20,13-y,31))
    for x in range(-20,21,5): label(637+16*(x+20),383,str(x),14)
    for y in (0,5,10):
        label(615,108+13*(13-y),str(y),14)
        label(615,405+16*(13-y),str(y),14)
    label(641,685,'Sections show blocks only. Moving guardian on the centreline.')
    for i,(b,name) in enumerate([('reed_desk','Tray / phone'),('air','Air'),('mud','Fill'),('stair','Stair / slab'),
                                ('log','Timber / other'),('mangrove','Lacquer'),('grass','Plant'),('reed_border','Inlay')]):
        x=641+i%4*171
        y=729+i//4*40
        draw.rectangle((x,y,x+21,y+21),fill=swatch(b))
        label(x+30,y,name,16)
    if not any(get(-3,h,4)=='reed_desk' for h in (1,2)): raise ValueError('Missing phone')
    for pos in [(0,1,38),(-10,1,34)]:
        if get(*pos)!='reed_desk': raise ValueError('Missing socket at '+str(pos))
    label(40,817,'1 cell = 1 block    /    Overworld at '+str(tuple(args.origin))+'    /    Minecraft Java 1.21.1')
    im.save(args.out)


if __name__=='__main__':
    main()
