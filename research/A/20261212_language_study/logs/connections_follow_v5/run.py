"""Run from R with A_SEARCH_DB=/path/to/all.sqlite and sibling delta.sqlite free."""
from follow import v3, L, O, sha
import sys
if __name__=='__main__':
    assert sha(O/'plan.lock.json')=='f4149ab2ce2d5a535328e3a744f9dc314e97ab72f33afd2012cbfbb2ed6fef78'
    stage=sys.argv[1]
    if stage in ('old','update'):
        if stage=='update':assert (O/'old.lock.json').exists()
        v3.build(stage)
    for name in sys.argv[2:] or ['plan']:
        v3.queries(stage,name+'.lock.json')
