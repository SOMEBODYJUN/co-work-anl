"""Build the offline professional-method package from pinned upstream source."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,zipfile
SELECTION={
'goal-skills':['.'], 'comprehensive-search':['.'],
'context-engineering':['.']+['skills/'+x for x in ['context-fundamentals','context-compression','evidence-reconciliation','mid-run-steering','runtime-continuity','multi-agent-patterns','tool-design','harness-engineering','evaluation']],
'impeccable':['.agents/skills/impeccable'],
'superpowers':['skills/'+x for x in ['brainstorming','writing-plans','executing-plans','subagent-driven-development','systematic-debugging','requesting-code-review','receiving-code-review','verification-before-completion','test-driven-development','using-git-worktrees','finishing-a-development-branch']],
'find-skills':['skills/find-skills'],
'adk':['.agents/skills/'+x for x in ['adk-agent-builder','adk-architecture','adk-debug','adk-setup']],
'obsidian-skills':['plugins/obsidian/skills/'+x for x in ['obsidian-markdown','obsidian-bases','json-canvas','obsidian-cli','defuddle','knap']],
'orchestra':['0-autoresearch-skill','20-ml-paper-writing/academic-plotting','20-ml-paper-writing/ml-paper-writing','21-research-ideation/brainstorming-research-ideas','21-research-ideation/creative-thinking-for-research','22-agent-native-research-artifact/research-manager','22-agent-native-research-artifact/rigor-reviewer'],
'marketing':['skills/seo-audit','skills/site-architecture','skills/content-strategy']}
TITLES={'goal-skills':'目标与意图保真','comprehensive-search':'系统性专业调查','context-engineering':'上下文与持续工程','impeccable':'专业界面设计','superpowers':'软件工程','find-skills':'发现成熟能力','adk':'Google Agent 工程','obsidian-skills':'Obsidian 原生方法','orchestra':'科研方法库','marketing':'网站内容与运营'}
def sha(data): return hashlib.sha256(data).hexdigest()
def put(z, name, data, mode=0o644):
 info=zipfile.ZipInfo(name, date_time=(2026,12,31,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
 info.external_attr=(0o100000 | mode) << 16;z.writestr(info,data)
def main():
 p=argparse.ArgumentParser();p.add_argument('--sources',type=Path,required=True);p.add_argument('--runtime',type=Path,required=True);p.add_argument('--payloads',type=Path,required=True);a=p.parse_args()
 root=Path(__file__).resolve().parents[1];a.payloads.mkdir(parents=True,exist_ok=True)
 rows={x['id']:x for x in json.loads((a.sources.parent.parent/'professional-sources-inventory.json').read_text())};sources=[];hashes={};dest=a.payloads/'professional-methods.zip'
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for key,selected in SELECTION.items():
   src=a.sources/key;row=rows[key];files=subprocess.check_output(['git','ls-files','-z'],cwd=src).decode().split('\0')
   if key=='impeccable':
    files=[x for x in files if x.startswith('.agents/skills/impeccable/') or x in ('LICENSE','NOTICE.md','README.md')]
    files += [str(x.relative_to(src)) for x in (src/'.agents/skills/impeccable/scripts/bin').rglob('*') if x.is_file()]
   if key=='adk': files=[x for x in files if x.startswith(('.agents/skills/','src/')) or x in ('LICENSE','README.md','pyproject.toml')]
   members=[]
   for name in sorted(set(files)):
    if not name: continue
    f=src/name
    if not f.is_file(): continue
    if not f.resolve().is_relative_to(src.resolve()): raise ValueError('Source link escapes '+str(f))
    if f.suffix.lower() in {'.mp3','.mp4','.wav','.ogg','.flac','.m4a','.mov','.webm'}: continue
    arc='upstream/'+key+'/'+name;data=f.read_bytes();put(z,arc,data,f.stat().st_mode & 0o777);hashes[arc]=sha(data);members.append(name)
   available=[]
   for name in members:
    if not name.endswith('SKILL.md'): continue
    path=Path(name).parent.as_posix()
    if key=='impeccable' and path!='.agents/skills/impeccable': continue
    text=(src/name).read_text(encoding='utf-8-sig');m=re.search(r'^name:\s*[\'"]?([^\r\n\'"]+)',text,re.M)
    if m: available.append({'path':path,'name':m.group(1).strip(),'selected':path in selected,'sha256':sha((src/name).read_bytes())})
   missing=set(selected)-{x['path'] for x in available}
   if missing: raise ValueError(key+' missing '+str(missing))
   sources.append({'id':key,'title':TITLES[key],'repo':'https://github.com/'+row['repo'],'commit':row['sha'],'licenseFiles':row['licenses'],'skills':available})
  for f in sorted(a.runtime.rglob('*')):
   if f.is_file() and '.cache' not in f.parts:
    arc='runtime/'+f.relative_to(a.runtime).as_posix();data=f.read_bytes();put(z,arc,data,f.stat().st_mode & 0o777);hashes[arc]=sha(data)
  put(z,'FILES.sha256.json',json.dumps(hashes,ensure_ascii=False,indent=2))
 manifest={'schema':1,'file':dest.name,'bytes':dest.stat().st_size,'sha256':sha(dest.read_bytes()),'sources':sources,'cli':{'skills':'runtime/node_modules/skills/bin/cli.mjs','version':'1.13.1'},'notes':['原作者方法正文未改写，按任务加载。','不包含演示影音文件。','重型模型、ADK 部署及付费服务按实际业务另行启用。']}
 (root/'delivery/professional.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'file':str(dest),'bytes':manifest['bytes'],'sources':len(sources),'selected':sum(s['selected'] for r in sources for s in r['skills']),'files':len(hashes)},ensure_ascii=False))
if __name__=='__main__': main()
