from scout import *
waves=[['XH-46433E12F2','XH-FD3D463485'],['XH-C6B2C3E162','ZH-4EAE62905F']]
ids=sum(waves,[])
assert len({find(s) for s in ids})==4
assert not ({find(m['source_id']) for m in json.loads((A/'protocol/materials.json').read_text())['materials']}&{find(s) for s in ids})
common=[d.parent/'SHARED_CONTEXT_v1.md',R/'AGENTS.md',R/'prompts/CURRENT_DECISIONS.md',*sorted((R/'research/knowledge_transfer').glob('0[12]_*.md')),V/'output/A_B_Review_20261214.md',V/'output/ROOT_EVIDENCE_NOTES.md']
assert len(common)==7
for p in common: assert not any(s in p.read_text() for s in ids)
ex=exposure()
diag={'sources':{},'wave':{},'common_sha256':{p.name:sha(p.read_bytes()) for p in common},'source_hashes':{f.name:sha(f.read_bytes()) for f in (R/'data/sources').glob('*.jsonl')}}
def verify_or_create(path,content):
    if path.exists():assert path.read_bytes()==content,path
    else:
        with path.open('xb') as f:f.write(content)
for i,w in enumerate(waves,1):
    payload=b''
    for s in w:
        subset=[articles[s],*cc[s]]
        for rec in subset:
            orig=(R/f"data/sources/{rec['kind']}s.jsonl").read_bytes().split(b'\n')
            line=next(x for x in orig if (b'"source_id":"'+rec['source_id'].encode()+b'"') in x)
            assert json.loads(line)==rec
            payload+=line+b'\n'
        diag['sources'][s]={'wave':i,'family':find(s),'family_members':fams[find(s)],'titles':len(articles[s]['title']),'body':len(articles[s]['text']),'comments':len(cc[s]),'comment_chars':sum(len(c['text']) for c in cc[s]),'raw_sha':[r['sha'] for r in subset],'id_matches':ex[find(s)]}
    out=d/f'reader/raw/w{i}.jsonl'
    verify_or_create(out,payload)
    diag['wave'][str(i)]={'sha256':sha(payload),'input_chars_no_metadata':sum(size(s) for s in w),'raw_bytes':len(payload)}
# Matching A's actual old first-read instructions (verbatim extracts). Paths, files, budget, context and output transport intentionally adapted.
common_read=''
for k,l in [('READING_CONTRACT.md',(4,6)),('DEV2_OPERATIONS.md',(6,13)),('HOLDOUT_METHOD_v3.md',(4,9))]:
    p=A/'protocol'/k
    diag.setdefault('prompt_sources',{})[k]={'sha256':sha(p.read_bytes()),'python_slice':list(l)}
    common_read+='\n'+('\n'.join(p.read_text().split('\n')[slice(*l)])).strip()+'\n'
print(common_read)
base='''# 独立研究任务

你是独立读者。使用调度给定席号，按 case_packet.md 分两波执行。研究问题是这些材料能帮助申请者或研究者作出哪些更好的判断。第一波用给定原文自行发问，锁定独立判断。第二波视为同批到达的增补证据，写出对新材料的理解，并结合先前的判断说明得到哪些新认识、哪些应保留或修改及其实际用途。不限定议题，材料若无关可以说明。两波都不另搜全库。

## 共同阅读操作

下文沿用项目既有读法。“篇内阶段”指各材料首次读原文，分波与跨篇按本轮范围执行，不调用历史工具。
'''+common_read
step='''
## 增补阅读操作

写第一波判断前，找出哪一条证据若缺失，读者就可能理解成另一种经过，按当时可知信息回看。把最值得追的一条认识写成可被新材料改变的说法，想清什么观察会让它收窄或失效。

新材料到了，先独立还原新经过，再按旧说法的适用条件找最不合的一处，回读新旧依据，检查两处是否真在回答同一问题。若改变，就指出原判断哪部分仍成立，哪部分要改，改后会怎样用。若另有更好的新问题，找一条旧材料检验它，找不到就保留为待查。没有变化时也可以原样保留，避免为改而改。
'''
for seat,append in [('R',step),('S','')]:
    verify_or_create(d/f'reader/{seat}.md',(base+append+'\n请按 case_packet.md 统一格式和预算执行并锁稿。\n').encode())
verify_or_create(d/'judge/sources.json',(json.dumps(diag,ensure_ascii=False,indent=2)+'\n').encode())
print(diag['wave']);print('elapsed_seconds',time.perf_counter()-t,'end',datetime.datetime.now(datetime.timezone.utc))
