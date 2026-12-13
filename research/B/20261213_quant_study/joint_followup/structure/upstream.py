"""Run installed 1.8.0 upstream doc examples verbatim. Save source hashes, dependencies and example output."""
from pathlib import Path
import warnings, contextlib, argparse, io, doctest, inspect, json, sys
from importlib.metadata import distribution
import numpy as np
from threadpoolctl import threadpool_limits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from measure import sha

def run(out):
    lib=distribution('scikit-learn')
    assert lib.version=='1.8.0' and lib.metadata.get('License-Expression')=='BSD-3-Clause'
    res={'provider':'installed wheel in Python environment, original sklearn implementation, unmodified',
         'project':'https://github.com/scikit-learn/scikit-learn/tree/1.8.0',
         'license':lib.metadata.get('License-Expression'),'python':sys.version.split()[0],
         'dependencies':{p:distribution(p).version for p in ('scikit-learn','numpy','scipy','pandas','joblib','threadpoolctl')}}
    res['sha256']={k.__name__:sha(Path(inspect.getsourcefile(k))) for k in [GroupKFold,LogisticRegression,OneHotEncoder,StandardScaler]}
    with threadpool_limits(limits=1), warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter("always")
        for k in [GroupKFold,LogisticRegression]:
            env={}
            outputs=[]
            for step in doctest.DocTestParser().get_examples(k.__doc__):
                with contextlib.redirect_stdout(io.StringIO()) as buf:
                    exec(compile(step.source,'<upstream>','single'),env)
                outputs.append(buf.getvalue())
            res[k.__name__]={'calls':len(outputs),'nonempty_stdout':[a for a in outputs if a]}
            if k is GroupKFold:
                for train,test in env['group_kfold'].split(env['X'],env['y'],env['groups']):
                    assert set(env['groups'][train]).isdisjoint(env['groups'][test])
            if k is LogisticRegression:
                assert abs(env['clf'].score(env['X'],env['y'])-.97)<.005
                assert np.array_equal(env['clf'].predict(env['X'][:2]),[0,0])
        res['warnings']=[{'type':w.category.__name__,'message':str(w.message)} for w in seen]
    out.write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('out',type=Path)
    run(ap.parse_args().out)
