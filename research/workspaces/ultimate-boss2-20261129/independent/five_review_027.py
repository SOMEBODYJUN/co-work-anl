"""Revalidate I026 raw evidence and replay both compressed group products in reverse column order."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import numpy as np
import sympy as sp
from transverse_group_024 import I, changed_matrices, old_generators, transverse

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
ART='MKC-B2-FIVE-COPRIME-CLOSURE-THIN-INTEGRAL-GROUP-I026'
PIN='c3082aedfa69ce5c9b727f3be2092e105f3f0f4874d62cbe668709a75bc2373a'
RAW='015b15be5b7fa49842f76cabfa4234df06fed7b7d01567301626ad2d1a61bc67'
NOTE='a1b4430ef97c1e034116c132a5e5200fa51781039fd6f57cd2d0b03f05898bd5'
EY=np.eye(20,dtype=np.int64)
MOD=5040


def digest(raw):return sha256(raw).hexdigest()


def canon(obj):return digest(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())


def receipts():
    raw=(ROOT/'research/runs/ultimate-boss2-20261129/studio/freezes'/(ART+'-V1')/(PIN+'.json')).read_bytes()
    f=json.loads(raw)
    assert digest(raw)==RAW and canon(f)==PIN and f['authors']==['/root/boss2_independent_r026']
    refs=f['content_refs'];assert len(refs)==22 and refs[17]['path'].endswith('/packet-full.json')
    for j,ref in enumerate(refs):
        if j==17:continue
        assert digest((ROOT/ref['path']).read_bytes())==ref['sha256']
    entry=json.loads((ROOT/refs[15]['path']).read_bytes())
    assert f['artifact_ref']['path']==refs[15]['path'] and f['artifact_ref']['sha256']==refs[15]['sha256']
    assert canon(entry)==f['artifact_ref']['revision_pin'] and entry['authors']==f['authors']
    assert entry['note_ref']==refs[0] and entry['evidence_refs']==refs[1:15]
    assert canon(json.loads((ROOT/refs[16]['path']).read_bytes()))==f['spec_pin']
    assert canon(json.loads((ROOT/refs[21]['path']).read_bytes()))==f['packet_pins']['obstacle']
    note=(HERE/'five_coprime_and_thinness_026.md').read_bytes()
    assert (len(note),digest(note))==(17269,NOTE) and note==(ROOT/refs[0]['path']).read_bytes()
    print('I026 freeze bytes',len(raw),'21 of 22 permitted raw contents verified; full packet index 17 unopened.')
    for n in ('five_words_026','coprime_word_026','short_stabilizer_026','congruence_review_026'):
        out=subprocess.check_output([sys.executable,'-B',str(HERE/(n+'.py'))],cwd=HERE)
        assert out==(HERE/(n+'.out')).read_bytes()
        print(n,len(out),digest(out),flush=True)


# Each evaluated object retains both orientations; inv never inverts a modular matrix.
def compose(*terms):
    pos=neg=EY
    for a,b in reversed(terms):
        pos=a@pos%MOD;neg=neg@b%MOD
    return pos,neg


def inv(a):return a[::-1]


def power(a,n):
    result=(EY,EY)
    while n:
        if n&1:result=compose(a,result)
        a=compose(a,a);n//=2
    return result


def conj(g,x):return compose(g,x,inv(g))


def comm(a,b):return compose(a,b,inv(a),inv(b))


def independent():
    u,v=changed_matrices();old=old_generators()
    gen={}
    for j,(a,b) in enumerate([(u,v),*((a,a.inv()) for a in old)],1):
        gen[j]=(np.array(a,dtype=np.int64)%MOD,np.array(b,dtype=np.int64)%MOD);gen[-j]=inv(gen[j])
    def word(seq):return compose(*(gen[j] for j in seq))
    main=json.loads((HERE/'five_words_026.json').read_bytes());extra=json.loads((HERE/'coprime_word_026.json').read_bytes())
    assert main['seed']==[1,15624]
    s=power(gen[1],15624)
    n=(s[0]-EY)%5
    v=n[:,0]*pow(int(n[0,0]),-1,5)%5;f=n[0]
    assert np.array_equal(n,np.outer(v,f)%5) and f@v%5==0
    axes=[v]
    for p in main['axes']:
        b=conj(word(p),s);a=comm(s,b)
        x=((a[0]-EY)%5)[:,0]*pow(int(f[0]),-1,5)%5
        assert np.array_equal((a[0]-EY)%5,np.outer(x,f)%5) and f@x%5==0
        axes.append(x)
    extension=EY[:,0]*pow(int(f[0]),-1,5)%5
    da=int(sp.Matrix(np.column_stack([*axes,extension])).det())%5
    db=int(sp.Matrix(np.stack([f@word(p)[1]%5 for p in main['frames']])).det())%5
    assert (da,db)==(2,2)
    def blocks(seed,targets):
        axes=[seed,*[comm(seed,conj(word(p),seed)) for p in main['axes']]]
        digits=[[power(a,k) for k in range(5)] for a in axes]
        frame=list(map(word,main['frames']))
        return {name:compose(*(conj(frame[i],compose(*(digits[j][int(k)] for j,k in enumerate(row))))
                               for i,row in blocks)) for name,blocks in targets.items()}
    ext=blocks(s,{**main['words'],'k':extra['conjugator']})
    for name,t in [('1',transverse(1)),('6',transverse(6)),('F_lam10',I+I[:,19]*I[3,:])]:
        assert np.array_equal(ext[name][0]%5,np.array(t,dtype=np.int64)%5)
        assert np.array_equal(compose(ext[name],inv(ext[name]))[0],EY)
    t=gen[extra['old_translation_letter']];assert extra['old_translation_power']==576
    trans=comm(power(t,576),ext['F_lam10']);assert np.array_equal(trans[0]%144,EY)
    seed=conj(ext['k'],trans);assert np.array_equal(seed[0]%5,s[0]%5) and np.array_equal(seed[0]%144,EY)
    correction=blocks(seed,{'c':extra['correction']})['c']
    def expr(ast):
        if ast[0]=='p':return power(word(ast[1]),ast[2])
        if ast[0]=='c':return conj(word(ast[1]),expr(ast[2]))
        assert ast[0]=='b';return comm(expr(ast[1]),expr(ast[2]))
    seeds=json.loads((HERE/'principal_seeds_025.json').read_bytes());rows=json.loads((HERE/'transverse_words_025.json').read_bytes())
    cs=[]
    for ds,key in zip(seeds,('24','36','48')):
        roots=list(map(expr,ds['seeds']))
        cs.append(compose(*(conj(word(p),roots[j-1] if j>0 else inv(roots[-j-1])) for j,p in rows[key])))
    ids={name:i for i,name in enumerate(('U','S','D','L',*(f't{a}{b}' for a in (1,2) for b in range(8))),1)}
    oldlines=ast.literal_eval((HERE/'congruence_words_024.out').read_text().splitlines()[2].split(':',1)[1]);w=compose(*(conj(word([ids[s] for s in p]),power(gen[ids[j]],6)) for j,p in oldlines))
    b=power(word([8,8,8,1,5,5,5,-1]),3);w=compose(w,conj(gen[6],b),conj(gen[9],b))
    w144=compose(power(compose(cs[2],cs[0]),9),power(cs[1],4),w)
    target=np.array(transverse(6),dtype=np.int64);result=compose(correction,w144)
    assert np.array_equal(result[0]%720,target%720) and np.array_equal(compose(result,inv(result))[0],EY)
    assert (int(result[0][0,0]%7),int(target[0,0]%7))==(6,5)
    # The displayed first-layer scalar coefficient of E D E is sum r(4-r)=10.
    rng=np.random.default_rng(270026);e=EY[:,[2]]@EY[[17]]
    for _ in range(32):
        lift=EY+e+5*rng.integers(0,5,(20,20));v=EY
        for _ in range(5):v=v@lift%25
        assert np.array_equal(v,(EY+5*e)%25)
    print('Independent signed evaluations: dual determinants',da,db,'full mod-five targets 3; nested 400/400 mod 720, mod-seven (1,1) 6/5.')
    print('32 integral lifts of a transvection reproduce the exact fifth-power tangent modulo 25.')


if __name__=='__main__':
    receipts();independent()
