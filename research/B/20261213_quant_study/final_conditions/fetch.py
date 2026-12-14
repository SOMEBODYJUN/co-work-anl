"""Download supporting public sources only to a user-specified working directory."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
import csv,sys

def sources():
    sources={}
    for fn in ['sources.psv','attachments.psv']:
        with Path(__file__).with_name(fn).open() as f:
            sources.update({r['key']:r for r in csv.DictReader(f,delimiter='|')})
    return sources

def fetch(directory):
    directory.mkdir(exist_ok=True,parents=True)
    def one(row):
        file=directory/row['key']
        if file.exists():return
        for attempt in range(2):
            try:
                raw=urlopen(row['url'],timeout=45).read()
                if len(raw)<1000:raise ValueError('short response')
                file.write_bytes(raw)
                print(row['key'],len(raw),flush=True)
                break
            except OSError as e:
                print(row['key'],type(e).__name__,flush=True)
    list(ThreadPoolExecutor(4).map(one,sources().values()))

if __name__=='__main__':fetch(Path(sys.argv[1]))
