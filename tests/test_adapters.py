import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from pp_test_paths import private_temp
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
        self.tmp=private_temp();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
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

    def test_colab_windows_does_not_start_an_unsupported_cli(self):
        with patch('resources.sys.platform','win32'), patch('resources.subprocess.run') as run:
            with self.assertRaisesRegex(registry.RegistryError, 'WSL2'):
                resources.refresh('colab',self.root/'colab.json')
            run.assert_not_called()

    def test_isolated_generated_entry_and_resource_preview(self):
        python = [sys.executable, "-I", "-X", "utf8"]
        def cli(script, *args):
            return json.loads(subprocess.check_output(
                [*python, ROOT / "scripts" / script, *args], cwd=self.root, timeout=15))

        preview = cli("resources.py", "projects")
        self.assertEqual(preview["argv"][:3], ["gcloud", "projects", "list"])
        server = cli("connect.py")["mcpServers"]["personal-proxy"]
        self.assertEqual(server["args"][:3], ["-I", "-X", "utf8"])
        argv = cli("connect.py", "--host", "hermes")["argv"]
        self.assertEqual(argv[argv.index("--args") + 1:], server["args"])
        init = {"jsonrpc": "2.0", "id": "hello", "method": "initialize",
                "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                           "clientInfo": {"name": "test", "version": "1"}}}
        output = subprocess.check_output([server["command"], *server["args"]], cwd=self.root,
                                         input=json.dumps(init).encode() + b"\n", timeout=15)
        self.assertEqual(json.loads(output)["result"]["protocolVersion"], "2025-06-18")

    def test_configuration_preview_no_writes_or_silent_overwrites(self):
        path = self.root / "新 目录" / "mcp.json"
        connect.merge(path, connect.entry())
        self.assertFalse(path.parent.exists())
        path.parent.mkdir()
        for raw in ('{"mcpServers":{"personal-proxy":null}}',
                    '{"mcpServers":{},"mcpServers":{}}',
                    '{"unrelated":{"a":1,"a":2}}'):
            path.write_text(raw, encoding="utf-8")
            with self.assertRaises(registry.RegistryError):
                connect.merge(path, connect.entry(), apply=True)
            self.assertEqual(path.read_text(encoding="utf-8"), raw)

    def test_wrong_framing_and_invalid_numbers_do_not_end_stdio(self):
        data = (b'{"jsonrpc":"2.0","id":NaN,"method":"ping"}\n'
                + b"[" * 2048 + b"]" * 2048 + b"\n"
                + b'{"jsonrpc":"2.0","id":true,"method":"ping"}\n'
                + b'{"jsonrpc":"2.0","id":4,"method":"ping"}\n')
        output = subprocess.check_output(
            [sys.executable, "-I", "-X", "utf8", ROOT / "adapters/pp_mcp.py"],
            cwd=self.root, input=data, timeout=15)
        replies = [json.loads(line) for line in output.splitlines()]
        self.assertEqual(replies[0]["error"]["code"], -32700)
        # Python versions have different JSON nesting limits.
        self.assertIn(replies[1]["error"]["code"], (-32700, -32600))
        self.assertEqual(replies[2]["error"]["code"], -32600)
        self.assertIsNone(replies[2]["id"])
        self.assertEqual(replies[3]["result"], {})

    def test_workflow_template_never_returns_private_ledger(self):
        path = self.root / "workflows/task.json"
        registry.atomic_json(path, {"schema_version": 1, "messages": [{"text": "private fixture"}], "steps": []})
        response = self.server().call_tool("workflow_template", {"id": "task"})
        self.assertTrue(response["isError"])
        self.assertNotIn("private fixture", str(response))

if __name__=='__main__':unittest.main()
