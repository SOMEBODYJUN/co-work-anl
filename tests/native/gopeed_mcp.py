"""Exercise the upstream Gopeed v2 MCP against a slow, loopback-only file.
Pass the official gopeed-web executable. No user profile or account is involved.
"""
import hashlib, json, os, secrets, socket, subprocess, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

sample=bytes(range(256))*16384
class LocalFile(BaseHTTPRequestHandler):
    def do_GET(self):
        start,end=0,len(sample)-1
        if self.headers.get('Range'):
            left,right=self.headers['Range'][6:].split('-')
            start,end=int(left or 0),int(right or end)
            self.send_response(206)
            self.send_header('Content-Range',f'bytes {start}-{end}/{len(sample)}')
        else:self.send_response(200)
        self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Type','application/octet-stream')
        self.send_header('Content-Length',str(end-start+1))
        self.end_headers()
        if self.command=='HEAD':return
        try:
            for offset in range(start,end+1,8192):
                self.wfile.write(sample[offset:min(offset+8192,end+1)])
                time.sleep(.008)
        except (BrokenPipeError,ConnectionResetError):pass
    do_HEAD=do_GET
    def log_message(self,*args):pass

def run(exe,base):
    with socket.socket() as s:
        s.bind(('127.0.0.1',0))
        port=s.getsockname()[1]
    token=secrets.token_hex(16)
    def rpc(method,params,authenticated=True):
        body=json.dumps(dict(jsonrpc='2.0',id=1,method=method,params=params)).encode()
        headers={'Accept':'application/json, text/event-stream','Content-Type':'application/json'}
        if authenticated:headers['Authorization']='Bearer '+token
        with urlopen(Request(f'http://127.0.0.1:{port}/mcp',body,headers),timeout=8) as r:
            data=json.load(r)
        if 'error' in data:raise RuntimeError(data['error'])
        return data['result']
    def tool(name,**args):
        result=rpc('tools/call',{'name':name,'arguments':args})
        if result.get('isError'):raise RuntimeError(result)
        return result.get('structuredContent')
    with ThreadingHTTPServer(('127.0.0.1',0),LocalFile) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        files=base/'inbox';files.mkdir()
        env={**os.environ,'GOPEED_PASSWORD':secrets.token_hex(12),'GOPEED_APITOKEN':token,'HOME':str(base)}
        proc=subprocess.Popen([exe,'-A','127.0.0.1','-P',str(port),'--mcp-enable','-d',str(base/'state'),'--white-download-dirs',str(files)],cwd=base,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            for _ in range(60):
                if proc.poll() is not None:raise RuntimeError('Gopeed quit before launch')
                try:
                    with socket.create_connection(('127.0.0.1',port),timeout=1):break
                except OSError:time.sleep(.15)
            try:
                rpc('tools/list',{},False)
                raise RuntimeError('Expected authentication')
            except HTTPError as e: assert e.code==401
            info=rpc('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'acceptance','version':'1'}})
            print(info['serverInfo'])
            names=sorted(i['name'] for i in rpc('tools/list',{})['tools'])
            print(names); assert 'create_task' in names and 'pause_task' in names
            dest=f'http://127.0.0.1:{server.server_port}/example.bin'
            task=tool('create_task',req={'url':dest},opts={'path':str(files)})
            task_id=task['id']
            time.sleep(.12)
            tool('pause_task',id=task_id)
            paused=tool('get_task_status',id=task_id)
            assert paused['status']['status']=='pause'
            print('after pause',str(paused)[:320])
            tool('continue_task',id=task_id)
            for _ in range(180):
                if (files/'example.bin').is_file() and (files/'example.bin').read_bytes()==sample:break
                time.sleep(.1)
            else:raise RuntimeError(f'could not complete: {list(files.iterdir())}')
            result=tool('get_task_status',id=task_id)
            assert result['status']['status']=='done'
            print('after resume',str(result)[:320])
            print('downloaded',len(sample),'bytes matching',hashlib.sha256(sample).hexdigest())
        finally:
            server.shutdown();proc.terminate();proc.wait(timeout=10)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:run(str(Path(sys.argv[1]).resolve()),Path(d))
