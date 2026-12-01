"""Exact bounded-word stabilizer of the ordered integral conic classes on the R016 model."""
from collections import Counter, deque

import numpy as np

from conic_stabilizer_025 import factor
from congruence_review_026 import EYE, matrices


def bounded(radius):
    gens = matrices()
    _,_,c1,s1 = factor(0)
    _,_,c2,s2 = factor(1)
    pencils = np.column_stack((np.array(c1,dtype=np.int64).ravel(),np.array(c2,dtype=np.int64).ravel()))
    deck = [EYE,*(np.array(x,dtype=np.int64) for x in (s1,s2,s1*s2))]
    assert len({x.tobytes() for x in deck})==4 and all(np.array_equal(x@pencils,pencils) for x in deck)
    letters = [*range(1,21),*range(-1,-21,-1)]
    norm = lambda a:max(sum(abs(int(x)) for x in row) for row in a)
    max_generator = max(map(norm,gens.values()))
    guard = max_generator**(radius+1)*max(1,norm(pencils),*map(norm,deck))
    assert guard < 2**63, guard
    states = [pencils]
    words = [EYE]
    indices = {pencils.tobytes():0}
    levels = [0,1]
    for d in range(radius):
        for i in range(levels[-2],levels[-1]):
            for l in letters:
                z = gens[l]@states[i]
                key = z.tobytes()
                if key not in indices:
                    indices[key] = len(states)
                    states.append(z)
                    words.append(gens[l]@words[i])
        levels.append(len(states))
    shell_sizes = [b-a for a,b in zip(levels,levels[1:])]
    print("Radius",radius,"shell sizes",shell_sizes,"vertices",len(states),"int64 bound",guard,flush=True)
    count = Counter()
    edges = [[] for _ in states]
    # For a detected edge compare g w_y with w_z times each actual deck map.
    for i,y in enumerate(states):
        for l in letters:
            j = indices.get((gens[l]@y).tobytes())
            if j is None:
                continue
            left = gens[l]@words[i]
            if np.array_equal(left,words[j]):
                count[0] += 1
                edges[i].append((j,0,l))
                continue
            for k in range(1,4):
                if np.array_equal(left,words[j]@deck[k]):
                    count[k] += 1
                    edges[i].append((j,k,l))
                    break
            else:
                raise AssertionError(("stabilizer outside deck four",i,l,j))
    print("Directed edges inside ball",sum(count.values()),"Schreier loops I,s1,s2,s1s2",[count[k] for k in range(4)])
    # Track the four exact deck labels in this finite induced graph, up to the length bound.
    assert all(np.array_equal(x@y,deck[a^b]) for a,x in enumerate(deck) for b,y in enumerate(deck))
    todo = deque([(0,0,())])
    seen = {(0,0)}
    base_returns = {0:()}
    while todo:
        i,a,path = todo.popleft()
        if len(path)==2*radius+1:
            continue
        for j,b,l in edges[i]:
            state = (j,a ^ b)
            if state in seen:
                continue
            seen.add(state)
            new = (l,)+path
            if j==0:
                base_returns[a^b] = new
            todo.append((j,a ^ b,new))
    for k,path in sorted(base_returns.items()):
        actual = EYE.astype(object)
        for ell in path:
            actual = actual@gens[ell]
        assert np.array_equal(actual,deck[k])
    print("Shortest words for deck labels reached through length",2*radius+1,sorted(base_returns.items()))
    print("Every integral word through that length fixing both ordered classes is on this list of deck elements.")


if __name__=="__main__":
    bounded(3)
