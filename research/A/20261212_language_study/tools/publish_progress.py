"""Small scoped wrapper over existing checkpoint; preserve a receipt per push."""
import argparse,datetime,json,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
STUDY=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--actor',required=True);p.add_argument('-m','--message',required=True);p.add_argument('paths',nargs='+');a=p.parse_args()
    for n in range(16):
        r=subprocess.run(['python3',str(ROOT/'work.py'),'checkpoint',*a.paths,'-m',a.message],cwd=ROOT,capture_output=True,text=True)
        if r.returncode and any(s in r.stderr.lower() for s in ('正在提交','another checkpoint','writer lock','work directory is busy')):
            if n<15:time.sleep(2);continue
        break
    directory=STUDY/'logs/publications'/a.actor;directory.mkdir(parents=True,exist_ok=True)
    now=datetime.datetime.now(datetime.timezone.utc).isoformat();receipt=directory/(now.replace(':','-')+'.json')
    raw={'recorded_utc':now,'actor':a.actor,'paths':a.paths,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
    receipt.write_text(json.dumps(raw,ensure_ascii=False,indent=2)+'\n')
    if r.returncode:
        print(json.dumps({'status':'checkpoint_failed_local_work_retained','error':r.stderr[-1600:],'receipt':str(receipt.relative_to(ROOT))},ensure_ascii=False));return r.returncode
    data=json.loads(r.stdout[r.stdout.index('{'):]);print(json.dumps({k:data.get(k) for k in ('status','commit','remote_tip','pushed_head')},ensure_ascii=False));return 0
if __name__=='__main__':raise SystemExit(main())
