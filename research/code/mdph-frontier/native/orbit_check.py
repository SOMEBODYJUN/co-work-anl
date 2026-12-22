"""Sufficient distance test in the rotation-edge embedding, no oracle."""
import csv
import sys
from rotation import *

def image(R, edges):
    return R[edges[:,0]].transpose(0,2,1) @ R[edges[:,1]]

def run(tag, out):
    edges,meas=graph(tag)
    inc,lap,fac=solve_graph(edges)
    R0=initial_point(edges,meas,lap.diagonal())
    start={'chordal':R0}
    if tag.startswith('garage'):
        path=Path(os.environ['GRAPH_DATA'])/'mola/datasets/g2o/parking-garage.g2o'
        with path.open() as stream:
            q={int(s.split()[1]):s.split()[5:9] for s in stream if s.startswith('VERTEX_SE3:QUAT ')}
        start['vertices']=Rotation.from_quat(np.array([q[k] for k in range(len(R0))],float)).as_matrix()
    for tol in (1e-6,1e-10):
        R,steps,rej=solve(R0,edges,meas,inc,fac,'unit',tol=tol)
        gap,err,pivot=certificate(R,edges,meas,inc,lap,fac,delta=.25)
        bound=None if gap is None else np.sqrt(8*gap/.25)
        blocks,loss=evaluate(R,edges,meas)
        grad=np.max(abs(field(blocks,inc,fac)[0]))
        for name,X in start.items():
            d=np.linalg.norm(image(X,edges)-image(R,edges))
            assert abs(d-np.linalg.norm(inc @ (X @ R.transpose(0,2,1)).reshape(-1,9)))<1e-9
            ratio=bound/(d-bound) if bound is not None and d>bound else None
            out.writerow([tag,name,tol,len(steps),rej,grad,pivot,err,gap,bound,d,ratio,int(ratio is not None and ratio<1)])

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('data start tol steps rejects grad_inf min_pivot row_error gap_bound radius distance ratio passed'.split())
    for tag in ('garage','stereo','sphere2500','smallnoise','garage_outlier','sphere2500_outlier'):
        run(tag,out)
