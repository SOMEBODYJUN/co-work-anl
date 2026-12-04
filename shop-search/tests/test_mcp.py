import asyncio
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


@unittest.skipUnless(find_spec("mcp"), "MCP integration requires the optional [mcp] dependency")
class MCPTests(unittest.TestCase):
    def test_local_session_runs_and_reopens_a_research_report(self):
        from mcp.shared.memory import create_connected_server_and_client_session

        from shop_search.mcp_server import build_server

        async def exercise(state_dir):
            async with create_connected_server_and_client_session(build_server(state_dir)) as client:
                tools = await client.list_tools()
                self.assertEqual(
                    {tool.name for tool in tools.tools},
                    {"get_research_schema", "research_product", "get_research_report", "resume_research"},
                )
                result = await client.call_tool("research_product", {
                    "request": {
                        "need": "轻便手动螺丝刀",
                        "category": "螺丝刀",
                        "market": "cn",
                        "depth": "quick",
                        "budget": {"max_queries": 0},
                        "requirements": [],
                    }
                })
                self.assertFalse(result.isError, result.content)
                self.assertIsInstance(result.structuredContent, dict)
                report = await client.call_tool("get_research_report", {
                    "run_id": result.structuredContent["run_id"],
                })
                self.assertFalse(report.isError, report.content)
                self.assertEqual(report.structuredContent, result.structuredContent)
                resumed = await client.call_tool("resume_research", {
                    "run_id": result.structuredContent["run_id"],
                    "added_candidates": [{
                        "id": "demo", "brand": "示例品牌", "model": "螺丝刀", "variant": "短柄"
                    }],
                })
                self.assertFalse(resumed.isError, resumed.content)
                self.assertEqual(resumed.structuredContent["request"]["candidates"][0]["id"], "demo")
                invalid_id = await client.call_tool("get_research_report", {"run_id": "../../config"})
                self.assertTrue(invalid_id.isError)

        with TemporaryDirectory() as workspace:
            asyncio.run(exercise(Path(workspace)))

    def test_http_transport_keeps_saved_runs_private(self):
        from mcp.shared.memory import create_connected_server_and_client_session

        from shop_search.mcp_server import build_server

        async def exercise(state_dir):
            async with create_connected_server_and_client_session(
                build_server(state_dir, local=False)
            ) as client:
                tools = await client.list_tools()
                self.assertEqual([tool.name for tool in tools.tools], ["get_research_schema", "research_product"])
                schema = await client.call_tool("get_research_schema")
                self.assertFalse(schema.isError, schema.content)
                self.assertIn("need", schema.structuredContent["properties"])

        with TemporaryDirectory() as workspace:
            asyncio.run(exercise(Path(workspace)))
