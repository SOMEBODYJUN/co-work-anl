import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import connect
import registry
import resources
spec=importlib.util.spec_from_file_location('pp_mcp',ROOT/'adapters/pp_mcp.py')
mcp=importlib.util.module_from_spec(spec);spec.loader.exec_module(mcp)

class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.card={'id':'pp-demo','name':'中文卡片','description':'读资料','category':'学习','type':'skill','tags':['中文'],'path':'skills/pp-demo/SKILL.md','actions':[{'id':'read','label':'阅读','description':'读取原文','prompt':'保留用户原话。'}]}
        registry.atomic_json(self.root/'catalogs/capabilities.json',{'schema_version':1,'capabilities':[self.card]})
        registry.atomic_json(self.root/'catalogs/stations.json',{'schema_version':1,'stations':[]})
        folder=self.root/'skills/pp-demo';folder.mkdir(parents=True);(folder/'SKILL.md').write_text('# 示例\n原话重要。',encoding='utf-8')
    def server(self):
        server=mcp.Server(self.root)
        reply=server.handle({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'test','version':'1'}}})
        self.assertIn('result',reply)
        server.handle({'jsonrpc':'2.0','method':'notifications/initialized'})
        return server
    def test_tools_and_prompt_keep_original(self):
        server=self.server()
        result=server.call_tool('get_skill',{'id':'pp-demo'})
        self.assertIn('原话重要',result['content'][0]['text'])
        response=server.handle({'jsonrpc':'2.0','id':3,'method':'prompts/get','params':{'name':'pp-demo.read','arguments':{'request':'仅仅是管家'}}})
        self.assertIn('仅仅是管家',response['result']['messages'][0]['content']['text'])
    def test_unknown_ids_and_traversal(self):
        server=self.server()
        for name,args in [('get_skill',{'id':'../../etc/passwd'}),('workflow_template',{'id':'../secret'})]:
            self.assertTrue(server.call_tool(name,args)['isError'])
        response=server.handle({'jsonrpc':'2.0','id':2,'method':'tools/call','params':{'name':'get_skill','arguments':{'id':[]}}})
        self.assertEqual(response['error']['code'],-32602)
    def test_stdio_with_parse_error_and_notifications(self):
        msgs=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'test','version':'1'}}},{'jsonrpc':'2.0','method':'notifications/initialized'},{'jsonrpc':'2.0','id':2,'method':'tools/call','params':{'name':'find_skills','arguments':{'query':'中文'}}}]
        data='bad-json\n'+'\n'.join(json.dumps(m,ensure_ascii=False) for m in msgs)+'\n'
        p=subprocess.run([sys.executable,str(ROOT/'adapters/pp_mcp.py'),'--root',str(self.root)],input=data,text=True,encoding='utf-8',capture_output=True,timeout=10)
        self.assertEqual(p.returncode,0,p.stderr);replies=[json.loads(line) for line in p.stdout.splitlines()]
        self.assertEqual(len(replies),3);self.assertEqual(replies[0]['error']['code'],-32700);self.assertIn('pp-demo',replies[2]['result']['content'][0]['text'])
    def test_merge_preserves_other_servers_and_empty_file(self):
        path=self.root/'mcp.json';path.write_text('')
        connect.merge(path,connect.entry(),True)
        value=json.loads(path.read_text());value['mcpServers']['existing']={'command':'existing-tool','env':{'EXAMPLE':'fixture'}};registry.atomic_json(path,value)
        result=connect.merge(path,connect.entry(),True)
        self.assertIn('existing',result['server_names']);self.assertEqual(json.loads(path.read_text())['mcpServers']['existing']['env']['EXAMPLE'],'fixture')
    def test_query_failure_writes_no_snapshot(self):
        output=self.root/'result.json'
        with patch('resources.shutil.which',return_value=None):
            with self.assertRaises(registry.RegistryError):resources.refresh('projects',output)
        self.assertFalse(output.exists())
        with self.assertRaises(registry.RegistryError):resources.query_argv('drive','--config=bad')

if __name__=='__main__':unittest.main()
