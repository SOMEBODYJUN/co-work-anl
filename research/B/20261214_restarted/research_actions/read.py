from discover import *
def cases(i):
    s=sources[i] if isinstance(i,int) else i
    return list(db.execute("select application_id,school,campus,department,program,direction,degree,phase,activity_entry_value,attendance_value,excellent_value,offer_value from application_analysis_wide where source_docs like ? order by application_id",('%'+s+'%',)))
if __name__=='__main__':
 for n in sys.argv[1:]:
    i=int(n) if n.isnumeric() else n
    s=sources[i] if isinstance(i,int) else i
    print('#####',i,s,docs[s]['title']); print(docs[s]['text'])
    print(*[(j,'/'.join(str(y) for y in r if y!=None)) for j,r in enumerate(cases(i))],sep='\n')
