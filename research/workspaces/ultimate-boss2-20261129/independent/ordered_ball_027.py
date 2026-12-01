"""Integral radius-four ordered-conic orbit with full Schreier matrices and paths."""
from collections import Counter
from pathlib import Path
import json
import numpy as np
from conic_stabilizer_025 import factor
from congruence_review_026 import EYE, matrices

RADIUS=4
LETTERS=(*range(1,21),*range(-1,-21,-1))
HERE=Path(__file__).resolve().parent


def row_norm(mat):
    return max(sum(abs(int(x)) for x in row) for row in mat)


def left_batch(g,values):
    # Most generators fix most rows. The dense pair U,U^-1 use ordinary products.
    diff=g-EYE
    changed=np.flatnonzero(np.any(diff,axis=1))
    if len(changed)>12:
        return g@values
    result=values.copy()
    for k in changed:
        row=g[k]
        cols=np.flatnonzero(row)
        result[:,k]=sum((int(row[j])*values[:,j] for j in cols))
    return result


def compute():
    gens=matrices()
    _,_,c1,s1=factor(0)
    _,_,c2,s2=factor(1)
    c=np.column_stack((np.array(c1,dtype=np.int64).ravel(),np.array(c2,dtype=np.int64).ravel()))
    deck=[EYE,*(np.array(x,dtype=np.int64) for x in (s1,s2,s1*s2))]
    assert all(np.array_equal(d@c,c) and np.array_equal(d@e,deck[i^j])
               for i,d in enumerate(deck) for j,e in enumerate(deck))
    guard=max(map(row_norm,gens.values()))**(RADIUS+1)*max(map(row_norm,[c,*deck]))
    assert guard<2**63
    # First occurrence in parent order, then signed-generator order. Store exact keys.
    keys=[c.tobytes()]
    at={keys[0]:0}
    parent=[-1]
    move=[0]
    bounds=[0,1]
    for _ in range(RADIUS):
        for start in range(bounds[-2],bounds[-1],256):
            end=min(start+256,bounds[-1])
            source=np.frombuffer(b''.join(keys[start:end]),dtype=np.int64).reshape(-1,20,2)
            images=np.stack([g@source for g in (gens[a] for a in LETTERS)],axis=1)
            for k,row in enumerate(images):
                for a,image in zip(LETTERS,row):
                    key=image.tobytes()
                    if key not in at:
                        at[key]=len(keys)
                        keys.append(key)
                        parent.append(start+k)
                        move.append(a)
        bounds.append(len(keys))
    print('shells',[j-i for i,j in zip(bounds,bounds[1:])],'total',len(keys),'signed-64 absolute summand bound',guard,flush=True)
    def path(i):
        w=[]
        while i:
            w.append(move[i]); i=parent[i]
        return w
    def arbitrary(w):
        ans=EYE.astype(object)
        for a in w:
            ans=ans@gens[a].astype(object)
        return ans
    def batches():
        for start in range(0,len(keys),512):
            yield start,min(start+512,len(keys))
    # One matrix per canonical shortest path. Build level by level to respect dependencies.
    words=np.empty((len(keys),20,20),dtype=np.int64)
    words[0]=EYE
    parents=np.array(parent,dtype=np.int32)
    moves=np.array(move,dtype=np.int8)
    for lo,hi in zip(bounds[1:-1],bounds[2:]):
        for a in LETTERS:
            ids=np.flatnonzero(moves[lo:hi]==a)+lo
            for start in range(0,len(ids),512):
                batch=ids[start:start+512]
                words[batch]=left_batch(gens[a],words[parents[batch]])
    # Directed edges in compact per-vertex storage. Columns are exact generator labels.
    target=np.full((len(keys),len(LETTERS)),-1,dtype=np.int32)
    label=np.zeros(target.shape,dtype=np.uint8)
    extras=[]
    counts=Counter()
    for start,end in batches():
        states=np.frombuffer(b''.join(keys[start:end]),dtype=np.int64).reshape(-1,20,2)
        assert np.array_equal(words[start:end]@c,states)
        for ai,a in enumerate(LETTERS):
            hit=np.array([at.get(x.tobytes(),-1) for x in gens[a]@states],dtype=np.int32)
            target[start:end,ai]=hit
            sel=np.nonzero(hit>=0)[0]
            if len(sel)==0: continue
            z=hit[sel]
            lhs=left_batch(gens[a],words[start+sel]); rhs=words[z]
            left=np.arange(len(sel))
            for j,d in enumerate(deck):
                if not len(left): break
                right=rhs[left] if j==0 else rhs[left]@d
                good=np.all(lhs[left]==right,axis=(1,2))
                label[start+sel[left[good]],ai]=j
                counts[j]+=int(np.sum(good)); left=left[~good]
            for p in left:
                i=int(start+sel[p]); j=int(z[p]); wi,wj=path(i),path(j)
                loop=[-s for s in reversed(wj)]+[a]+wi
                d=arbitrary(loop)
                assert np.array_equal(d@c,c) and np.array_equal(arbitrary(wj)@d,arbitrary([a]+wi))
                extras.append(dict(source=wi,letter=a,destination=wj,loop=loop,matrix=d.tolist()))
                counts['other']+=1
    print('internal directed edges',sum(counts.values()),'label counts',[counts[i] for i in range(4)],'other',len(extras),flush=True)
    if extras:
        (HERE/'ordered_ball_extra_027.json').write_text(json.dumps(extras,separators=(',',':'))+'\n')
        return
    # Every shortest transport at fixed deck label, breadth first in the finite induced graph.
    # layer contains IDs of the pair (vertex,label); order is stable, so witnesses are deterministic.
    size=4*len(keys)
    pred=np.full(size,-1,dtype=np.int32); step=np.zeros(size,dtype=np.int8); pred[0]=0
    layer=np.array([0],dtype=np.int32)
    distances={0:0}
    for dist in range(1,2*RADIUS+2):
        pieces=[]
        for aindex,a in enumerate(LETTERS):
            dest=target[layer//4,aindex]
            valid=dest>=0
            src=layer[valid]; dest=4*dest[valid]+(label[src//4,aindex]^(src%4))
            fresh=pred[dest]<0
            src,dest=src[fresh],dest[fresh]
            # A generator is bijective on lifted pairs, even when restricted to the ball.
            pred[dest]=src; step[dest]=a; pieces.append(dest)
        layer=np.concatenate(pieces)
        for j in range(4):
            if j not in distances and pred[j]>=0: distances[j]=dist
    for j,distance in sorted(distances.items()):
        k=j; w=[]
        while k:
            w.append(int(step[k])); k=int(pred[k])
        assert len(w)==distance and np.array_equal(arbitrary(w),deck[j])
        print('return',j,'distance',distance,'matrix word',w)


if __name__=='__main__':
    compute()
