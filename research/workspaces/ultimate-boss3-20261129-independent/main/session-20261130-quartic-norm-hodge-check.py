from fractions import Fraction
import json
import sympy as s

a,b,c,d=s.symbols("a b c d")
v=s.Matrix([a,b,c,d])
P=s.expand((a*a+2*b*b-3*c*c-6*d*d)**2-8*(a*b-3*c*d)**2)
e=s.Matrix([s.Rational(1,4),s.Rational(1,10),s.Rational(1,12),-s.Rational(1,16)])
h={a:1,b:0,c:0,d:0}
directional=sum(e[i]*s.diff(P,v[i]) for i in range(4))
G=s.hessian(directional,v).subs(h)/24
minors=[s.factor(G[:i,:i].det()) for i in range(1,5)]
pivots=[minors[0]]+[s.factor(minors[i]/minors[i-1]) for i in range(1,4)]
assert pivots[0]>0 and all(x<0 for x in pivots[1:])
EH3=(sum(e[i]*s.diff(P,v[i]) for i in range(4)).subs(h)/4)
E2H2=(e.T*s.hessian(P,v).subs(h)*e)[0]/12
E4=P.subs(dict(zip(v,e)))
assert EH3>0 and E2H2>0 and E4<0
print(json.dumps({"field":"Q(sqrt(2),sqrt(3))","basis":["1","sqrt(2)","sqrt(3)","sqrt(6)"],"norm_polynomial":str(P),"e_coordinates":[str(x) for x in e],"G":[[str(x) for x in G.row(i)] for i in range(4)],"leading_minors":[str(x) for x in minors],"LDL_pivots":[str(x) for x in pivots],"signature":[1,3],"E_H3":str(EH3),"E2_H2":str(E2H2),"E4":str(E4),"scope":"Exact algebra only; no geometric effective divisor or Calabi-Yau example is constructed."},indent=2))
