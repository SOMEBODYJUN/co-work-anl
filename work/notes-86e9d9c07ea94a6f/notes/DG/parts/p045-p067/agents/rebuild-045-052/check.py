"""Local coverage, exact content checks and Pandoc math parse. No human certification."""
from pathlib import Path
import hashlib, json, re, subprocess
def sha(b):
    return hashlib.sha256(b).hexdigest()
def read(n):
    return Path(n).read_bytes()
root = next(p for p in Path.cwd().parents if (p/'input/pdf/微分几何.pdf').exists())
pdf = root/'input/pdf/微分几何.pdf'
assert sha(read(pdf)) == 'a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1'
q = json.loads(read('source-map.json'))
im = json.loads(read('images.json'))
d = json.loads(read('details.json'))
for e in d:
    assert sha(read(e['path'])) == e['sha256']
print('PDF hash matches. Derived details with matching hashes', len(d))
a = {e['id']: e for e in q['source_units']}
t = {e['id']: e for e in q['target_units']}
assert len(a)==len(q['source_units']) and len(t)==len(q['target_units'])
for n in range(45,53):
    p = next(i for i in im if i['page']==n)
    items = [e for e in a.values() if e['page_id']==p['page_id']]
    assert len(p['regions'])==6
    if Path('.images/p45.png').is_file():
        for i in [p['render']]+p['regions']:
            assert sha(read(i['path']))==i['sha256']
    for item in items:
        x,y,u,v = item['bbox_px']
        assert 0<=x<u<=1819 and 0<=y<v<=2573
        def hit(z):
            l,h,r,b=z['bbox_px_220']
            return x<r and y<b and u>l and v>h
        assert item['region_ids']==[p['page_id']+'-'+Path(z['path']).stem.split('-')[-1] for z in p['regions'] if hit(z)]
        assert item['detail_images']==[z['path'] for z in d if z['page']==n and hit(z)]
        for k,key in [('T','transcription_ids'),('S','study_ids')]:
            assert item[key]
            for id_ in item[key]:
                assert t[id_]['artifact_id']==k and item['id'] in t[id_]['source_ids']
    print(n,len(items),'items indexed')
for k,o in q['artifacts'].items():
    b=read(o['path'])
    assert sha(b)==o['sha256']
    s=b.decode()
    lines=s.splitlines()
    covered=set()
    for id_,e in t.items():
        if e['artifact_id']!=k:
            continue
        l,h=e['lines']
        assert 1<=l<=h<=len(lines)
        assert sha('\n'.join(lines[l-1:h]).encode())==e['text_sha256']
        assert covered.isdisjoint(range(l,h+1))
        covered.update(range(l,h+1))
        if e['origin']!='editorial':
            assert e['source_ids']
        if e['origin']=='supplement':
            assert all(line.startswith('>') for line in lines[l-1:h])
        for i in e['source_ids']:
            assert id_ in a[i]['study_ids' if k=='S' else 'transcription_ids']
    assert all(i in covered or not line for i,line in enumerate(lines,1))
    links=re.findall(r'\]\((details/[^)]+)\)',s)
    assert all(Path(p).is_file() for p in links)
    assert all('## '+h in lines for h in re.findall(r'\[\[#(.*?)\]\]',s))
    def convert(fmt):
        p=subprocess.run(['pandoc','-f','markdown+tex_math_dollars','--mathml','-t',fmt,o['path']],capture_output=True,text=True,check=True)
        assert not p.stderr,p.stderr
        return p.stdout
    count=convert('json').count('"t":"Math"')
    assert count == s.count('$')//2-s.count('$$')//2
    convert('html5')
    print(k,o['sha256'],len(lines),'lines',len(links),'detail links',count,'math expressions')
print('Total',len(a),'source items,',len(t),'target units,',sum(s['origin']=='supplement' for s in t.values()),'supplementary blocks.')
