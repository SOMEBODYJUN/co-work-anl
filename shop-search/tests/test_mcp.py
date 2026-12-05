import asyncio
from contextlib import redirect_stderr, redirect_stdout
from importlib.util import find_spec
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


class InterfaceTests(unittest.TestCase):
    def test_cli_workflow_exposes_the_complete_packaged_instructions(self):
        from importlib.resources import files
        from shop_search.cli import main

        packaged = files("shop_search").joinpath("data", "workflow.md").read_text("utf-8")
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(["workflow"]), 0)
        self.assertEqual(output.getvalue().rstrip(), packaged.rstrip())
        self.assertIn("搜索与阅读循环", packaged)
        self.assertIn("记录与交付", packaged)
        self.assertIn("工具适配", packaged)

    def test_cli_journal_round_trip_displays_ai_assessment(self):
        from shop_search.cli import main

        with TemporaryDirectory() as workspace:
            state = Path(workspace) / "state"
            output = StringIO()
            with redirect_stdout(output):
                status = main(["--state-dir", str(state), "search", "不要电池的有线鼠标", "--offline"])
            self.assertEqual(status, 0)
            started = json.loads(output.getvalue())
            self.assertIsNone(started["decision"])
            self.assertEqual(started["queries"], [])
            self.assertNotIn("risk", started["request"])
            records = [{
                "id": "assessment-1", "kind": "assessment", "author": "test-ai",
                "content": {
                    "status": "insufficient", "summary": "测试 AI 尚未读取原文，不能建议下单。",
                    "recommended": [], "unresolved": ["当前价格和发货条件"]
                }, "references": []
            }]
            entry_file = Path(workspace) / "entries.json"
            entry_file.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                status = main(["--state-dir", str(state), "resume", started["run_id"], "--entries", str(entry_file), "--offline", "--format", "markdown"])
            self.assertEqual(status, 0)
            self.assertIn(records[0]["content"]["summary"], output.getvalue())
            self.assertIn("test-ai", output.getvalue())
            output = StringIO()
            with redirect_stdout(output):
                status = main(["--state-dir", str(state), "audit", started["run_id"]])
            self.assertEqual(status, 0)
            audited = json.loads(output.getvalue())
            self.assertEqual(audited["entry_count"], 1)
            self.assertEqual(audited["decision_author"], "test-ai")

    def test_report_distinguishes_no_assessment_from_ai_insufficient(self):
        from shop_search.reporting import render
        from shop_search.service import resume, search

        with TemporaryDirectory() as workspace:
            state = Path(workspace)
            report = search({"need": "采购测试"}, state_dir=state)
            self.assertIn("等待 AI", render(report))
            self.assertNotIn("暂缓推荐", render(report))
            report = resume(report["run_id"], state_dir=state, entries=[{
                "id": "a", "kind": "assessment", "author": "test-agent",
                "content": {"status": "insufficient", "summary": "缺少证据", "recommended": []}
            }])
            self.assertIn("暂缓推荐", render(report))
            report = resume(report["run_id"], state_dir=state, entries=[{
                "id": "new-source", "kind": "source", "author": "test-agent",
                "content": {"title": "测试来源", "url": "javascript:alert(1)"}
            }])
            rendered = render(report)
            self.assertIn("等待 AI 更新结论", rendered)
            self.assertNotIn("](javascript:", rendered)

    def test_cli_rejects_removed_program_decision_commands(self):
        from shop_search.cli import main

        with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as caught:
            main(["eval"])
        self.assertEqual(caught.exception.code, 2)


@unittest.skipUnless(find_spec("mcp"), "MCP integration requires the optional [mcp] dependency")
class MCPTests(unittest.TestCase):
    def test_ai_drives_queries_and_authors_the_persisted_assessment(self):
        from mcp.shared.memory import create_connected_server_and_client_session

        from shop_search.mcp_server import build_server

        class Provider:
            name = "test-only"

            def __init__(self):
                self.requests_made = 0
                self.queries = []

            def search(self, query, *, market, limit):
                self.requests_made += 1
                self.queries.append(query)
                return [{"title": "Fictional source", "url": "https://example.test/spec", "snippet": "Offline fixture only."}]

        async def exercise(state_dir):
            provider = Provider()
            async with create_connected_server_and_client_session(build_server(state_dir, provider=provider)) as client:
                tools = await client.list_tools()
                self.assertEqual(
                    {tool.name for tool in tools.tools},
                    {"get_research_workflow", "get_research_schema", "get_search_status", "research_product",
                     "get_research_report", "resume_research", "read_research_source"},
                )
                status = await client.call_tool("get_search_status")
                self.assertEqual(status.structuredContent, {"provider": "test-only", "configured": True})
                self.assertEqual(provider.requests_made, 0)
                workflow = await client.call_tool("get_research_workflow")
                self.assertFalse(workflow.isError, workflow.content)
                self.assertIn("搜索与阅读循环", workflow.structuredContent["workflow"])
                self.assertIn("工具适配", workflow.structuredContent["workflow"])
                entry_schema = await client.call_tool("get_research_schema", {"kind": "entry"})
                self.assertFalse(entry_schema.isError, entry_schema.content)
                self.assertIn("author", entry_schema.structuredContent["properties"])
                result = await client.call_tool("research_product", {
                    "request": {"need": "轻便手动螺丝刀", "market": "cn", "depth": "quick", "budget": {"max_queries": 2}}
                })
                self.assertFalse(result.isError, result.content)
                started = result.structuredContent
                self.assertIsNone(started["decision"])
                self.assertEqual(provider.requests_made, 0)
                self.assertEqual(started["queries"], [])
                run_id = started["run_id"]
                queried = await client.call_tool("resume_research", {"run_id": run_id, "queries": ["由测试 AI 自己选择的完整查询"]})
                self.assertFalse(queried.isError, queried.content)
                self.assertEqual(provider.queries, ["由测试 AI 自己选择的完整查询"])
                self.assertIsNone(queried.structuredContent["decision"])
                records = [
                    {"id": "candidate-1", "kind": "candidate", "author": "test-ai", "content": {"name": "虚构工具 A", "model": "A-1"}},
                    {"id": "source-1", "kind": "source", "author": "test-ai", "content": {"url": "https://example.test/spec", "title": "测试原文", "text": "离线测试材料"}},
                    {"id": "evidence-1", "kind": "evidence", "author": "test-ai", "content": {"finding": "此处只测试保存，不评价实际产品"}, "references": ["candidate-1", "source-1"]},
                    {"id": "assessment-1", "kind": "assessment", "author": "test-ai", "content": {"status": "recommended", "summary": "测试 AI 自行作出的测试结论", "recommended": ["candidate-1"], "limitations": ["虚构材料，不能用于购买"]}, "references": ["candidate-1", "evidence-1"]}
                ]
                assessed = await client.call_tool("resume_research", {"run_id": run_id, "entries": records})
                self.assertFalse(assessed.isError, assessed.content)
                self.assertEqual(assessed.structuredContent["decision"]["summary"], records[-1]["content"]["summary"])
                self.assertEqual(assessed.structuredContent["decision"]["author"], "test-ai")
                self.assertTrue(assessed.structuredContent["assessment_current"])
                saved = await client.call_tool("get_research_report", {"run_id": run_id})
                self.assertFalse(saved.isError, saved.content)
                self.assertEqual(saved.structuredContent, assessed.structuredContent)
                stale = await client.call_tool("resume_research", {"run_id": run_id, "entries": [{"id": "new-info", "kind": "checkpoint", "author": "test-ai", "content": {"note": "新增材料待 AI 重评"}}]})
                self.assertFalse(stale.isError, stale.content)
                self.assertIsNone(stale.structuredContent["decision"])
                invalid_id = await client.call_tool("get_research_report", {"run_id": "../../config"})
                self.assertTrue(invalid_id.isError)

        with TemporaryDirectory() as workspace:
            asyncio.run(exercise(Path(workspace)))

    def test_http_transport_keeps_saved_runs_private(self):
        from mcp.shared.memory import create_connected_server_and_client_session

        from shop_search.mcp_server import build_server

        async def exercise(state_dir):
            async with create_connected_server_and_client_session(build_server(state_dir, local=False)) as client:
                tools = await client.list_tools()
                self.assertEqual([tool.name for tool in tools.tools], [
                    "get_research_workflow", "get_research_schema", "get_search_status", "research_product"
                ])
                workflow = await client.call_tool("get_research_workflow")
                self.assertFalse(workflow.isError, workflow.content)
                self.assertIn("记录与交付", workflow.structuredContent["workflow"])
                schema = await client.call_tool("get_research_schema")
                self.assertFalse(schema.isError, schema.content)
                self.assertIn("need", schema.structuredContent["properties"])

        with TemporaryDirectory() as workspace:
            asyncio.run(exercise(Path(workspace)))

    def test_stdio_process_returns_complete_workflow_and_saves_ai_assessment(self):
        from importlib.resources import files
        import os
        import sys
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        expected_workflow = files("shop_search").joinpath("data", "workflow.md").read_text("utf-8")

        async def exercise(state_dir):
            environment = dict(os.environ)
            environment["PYTHONPATH"] = str(Path(__file__).resolve().parents[1] / "src")
            server = StdioServerParameters(
                command=sys.executable,
                args=["-m", "shop_search.mcp_server", "--state-dir", str(state_dir)],
                env=environment,
            )
            async with stdio_client(server) as (read, write):
                async with ClientSession(read, write) as client:
                    initialized = await client.initialize()
                    self.assertIn("get_research_workflow", initialized.instructions)
                    workflow = await client.call_tool("get_research_workflow")
                    self.assertFalse(workflow.isError, workflow.content)
                    self.assertEqual(workflow.structuredContent["workflow"], expected_workflow)
                    started = await client.call_tool("research_product", {"request": {"need": "stdio transport test only"}})
                    self.assertFalse(started.isError, started.content)
                    self.assertIsNone(started.structuredContent["decision"])
                    self.assertEqual(started.structuredContent["queries"], [])
                    run_id = started.structuredContent["run_id"]
                    assessed = await client.call_tool("resume_research", {
                        "run_id": run_id,
                        "entries": [{"id": "a", "kind": "assessment", "author": "transport-test-ai", "content": {"status": "insufficient", "summary": "Transport test only; no product research performed.", "recommended": []}}],
                    })
                    self.assertFalse(assessed.isError, assessed.content)
                    reopened = await client.call_tool("get_research_report", {"run_id": run_id})
                    self.assertFalse(reopened.isError, reopened.content)
                    self.assertEqual(reopened.structuredContent, assessed.structuredContent)

        with TemporaryDirectory() as workspace:
            asyncio.run(exercise(Path(workspace)))
