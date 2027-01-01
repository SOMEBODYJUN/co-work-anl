"""Independent check by sorting synthetic witnesses. No inference of empirical frequency."""
from decimal import Decimal as D
import json, sys
with open(sys.argv[1],encoding="utf-8") as f:
    c=json.load(f)
with open(sys.argv[2],encoding="utf-8") as f:
    data=json.load(f)
a,b,k=data["A"],data["B"],data["seats"]
ga,gb=D(a["gpa"]),D(b["gpa"])
w,u=D(data["weight"]),D(data["other_weight"])/data["divisor"]
assert (a["rank_gpa"],b["rank_gpa"],k)==(32,30,31)
v=c["simulation_only"]
results=[]
for absent in range(c["absent_above_B"][0],c["absent_above_B"][1]+1):
    for middle in c["middle"]:
        # Fill all ranks to 62. Only A and B are the article's scores.
        cohort={30:(gb,D(b["credit"])),32:(ga,D(a["credit"]))}
        for i in range(1,30):
            cohort[i]=(gb+D(v["higher_step"])*(30-i),D(v["other_credits"]))
        cohort[31]=((gb+ga)/2,D(v["middle_winner_credit"] if middle=="won" else v["other_credits"]))
        # Vary the count of lower-ranked winners until the two reported composite ranks match.
        fits=[]
        for many in range(v["lower_count"]+1):
            for j in range(1,v["lower_count"]+1):
                cohort[32+j]=(ga-j*D(v["lower_step"]),D(v["lower_winner_credit"] if j<=many else v["other_credits"]))
            present={i for i in cohort if i>absent and (i!=31 or middle!="absent")}
            def ordered(credit_weight, remove_a=False):
                scores={i:cohort[i][0]*w+((0 if i==32 and remove_a else credit_weight)*cohort[i][1]) for i in present}
                assert len(set(scores.values()))==len(scores)
                return sorted(scores,key=scores.get,reverse=True)
            actual=ordered(u)
            if actual[k-1:k+1]!=[32,30]:
                continue
            plain=ordered(0)
            single=ordered(u,True)
            assert 30 in plain[:k] and 32 not in single[:k] and 30 in single[:k]
            m=sum(cohort[i][0]<ga for i in actual[:k])
            rank=plain.index(32)+1
            assert m==1+absent-int(middle=="won")
            assert rank==32-m+int(middle=="lost")
            fits.append(dict(m=m,middle=middle,absent=absent,a_pure=rank,b_pure=plain.index(30)+1))
        assert len(fits)==1
        results.extend(fits)
groups={}
for label, fn in [("none",lambda m:m==0),("one",lambda m:m==1),("many",lambda m:m>=2)]:
    ranks=[r["a_pure"] for r in results if fn(r["m"])]
    groups[label+"_minimum_A_rank"]=min(ranks)
    groups[label+"_maximum_A_rank"]=max(ranks)
print(json.dumps({"metrics":dict(witnesses=len(results),**groups),"examples":[r for r in results if r["m"]<=2],
"scope":"Synthetic witnesses for each participation state. Counts are neither empirical frequencies nor restrictions on actual cohort size."}))
