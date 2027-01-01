from decimal import Decimal as D
import json,sys
with open(sys.argv[1],encoding="utf8") as f:
    c=json.load(f)
with open(sys.argv[2],encoding="utf8") as f:
    d=json.load(f)
w,u=d["anonymous"]["gpa_weight"],d["anonymous"]["special_weight"]
a,b,g,h,old,new=(D(c["first"][s])for s in ["high_gpa","low_gpa","third_gpa","advantage","H1","H2"])
assert a>b>g>0 and new>old>=h>0
def gap(den):
    return w*(b-a)/a+u*h/den
assert gap(old)>0>gap(new) and w*g/a+u<w
(x,t),(y,r)=([D(z)for z in p] for p in c["second"])
assert t>x>y>0 and r>y and x*r<y*t
v=d["cross_major"]["factor"]
print(json.dumps({"metrics":{"gap_before":float(gap(old)),"gap_after":float(gap(new)),
"gap_with_frozen_denominator":float(gap(old)),"third_max_relative_to_first":float(w*g/a+u-w),
"tie_denominator":float(u*h*a/(w*(a-b))),"secondary_X":float(x*v/t),"secondary_Y":float(y*v/r),
"secondary_Y_when_both_divide_by_X_threshold":float(y*v/t)},"note":"Synthetic examples for two independent formulas. No observed applicant outcomes."}))
