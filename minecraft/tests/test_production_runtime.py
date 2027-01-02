"""Black-box production protocol tests. No GitHub, user book or real client involved."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
RUNTIME = Path("minecraft/agent-system/runtime")
BRANCH = "work/ai-workstation"
NOTICE = ("--summary", "找到可复现的差异", "--check", "在隔离样本核对输入和输出", "--next", "交由下一位复核条件")
SAMPLE = "路标上写了一个新地名，运木料的船工仍把它叫旧名。再往上游有两处同名的渡口。"
ENV = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "WCG_"))}
ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0")


def git(root, *args):
    return subprocess.run(["git", "-c", "user.name=Production test", "-c", "user.email=test@localhost",
                           *map(str, args)], capture_output=True, cwd=root, env=ENV,
                          check=True, timeout=40).stdout.decode().strip()


def book_fixtures(folder):
    path = folder / "original.epub"
    with ZipFile(path, "w") as archive:
        archive.writestr("META-INF/container.xml",
                         '<container><rootfiles><rootfile full-path="book.opf"/></rootfiles></container>')
        archive.writestr("book.opf", """
            <package><manifest>
                <item id="a" href="a.xhtml" media-type="application/xhtml+xml"/>
                <item id="b" href="b.xhtml" media-type="application/xhtml+xml"/>
            </manifest><spine><itemref idref="a"/><itemref idref="b"/></spine></package>""")
        archive.writestr("a.xhtml", "<html><body><p>第一次看见渡口，看到一只空船。</p></body></html>")
        archive.writestr("b.xhtml", "<html><body><p>第二个渡口的那只船才是他说的。</p></body></html>")
    rows = [dict(id="river", path=str(path))]
    for i in range(36):
        volume = folder / f"unshared-raw-{i}"
        volume.write_text(f"第1章 误认\n{SAMPLE}\n第{i+1}段记录\n一根浮木\n第2章 上游\n有两个渡口\n")
        rows.append(dict(id=f"book-{i}", path=str(volume), format="txt"))
    manifest = folder / "private-list.json"
    manifest.write_text(json.dumps(rows))
    return manifest


class ProductionRuntime(unittest.TestCase):
    def setUp(self):
        base = ROOT / ".state"
        base.mkdir(exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=base)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.a, self.b, self.remote = [self.root / p for p in ("first", "second", "central.git")]
        git(self.root, "init", "-q", "--bare", "-b", BRANCH, self.remote)
        git(self.root, "init", "-q", "-b", BRANCH, self.a)
        files = [Path("agent_work.py"), *[p.relative_to(ROOT) for p in (ROOT / RUNTIME).glob("*.py")],
                 RUNTIME / "focus.json", Path("minecraft/tools/studio_sources.py"),
                 Path("minecraft/design/studio-v1/source-index.json"),
                 Path("minecraft/design/research-expansion/model-freeze.json"), Path(".gitignore")]
        for path in files:
            (self.a / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, self.a / path)
        (self.a / "minecraft/README.md").write_text("上下游消费的参考")
        git(self.a, "add", ".")
        git(self.a, "commit", "-qm", "seed")
        git(self.a, "remote", "add", "origin", self.remote)
        git(self.a, "push", "-qu", "origin", BRANCH)
        git(self.root, "clone", "-q", self.remote, self.b)

    @staticmethod
    def process(folder, *args):
        return subprocess.Popen([sys.executable, "-B", "agent_work.py", *map(str, args)],
                                cwd=folder, env=ENV, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def invoke(self, folder, *args, error=None):
        proc = self.process(folder, *args)
        stdout, stderr = proc.communicate(timeout=60)
        if error is not None:
            self.assertNotEqual(proc.returncode, 0, stdout)
            self.assertIn(error, stderr)
            return
        self.assertEqual(proc.returncode, 0, stderr)
        return json.loads(stdout)

    def local(self, *args, worker="author", **kwargs):
        return self.invoke(self.a, "--local", "--worker", worker, *args, **kwargs)

    def race(self, left, right):
        # Git's pre-push hook runs after both candidates have been prepared.
        # Neither writer can complete before the other reaches this barrier.
        for own, other in ((self.a, self.b), (self.b, self.a)):
            hook = own / ".git/hooks/pre-push"
            hook.write_text("""#!/bin/sh
touch "../$1-ready"
""".replace("$1", own.name) + f"""
i=0
until test -f "../{other.name}-ready"; do
  i=$((i+1))
  test "$i" -le 400 || exit 1
  sleep 0.025
done
""")
            hook.chmod(0o700)
        first, second = self.process(self.a, *left), self.process(self.b, *right)
        results = []
        for process in (first, second):
            out, err = process.communicate(timeout=60)
            results.append((process.returncode, json.loads(out) if out else {}, err))
        for folder in (self.a, self.b):
            (folder / ".git/hooks/pre-push").unlink()
            (self.root / (folder.name + "-ready")).unlink()
        return results

    def test_independent_clones_recompute_push_race_and_recover(self):
        added = self.race(("add", "one", "design", "回程方向", "--accept", "检查标识"),
                          ("add", "two", "design", "入口方向", "--accept", "检查净空"))
        self.assertEqual([r[0] for r in added], [0, 0], added)
        self.assertGreaterEqual(sum(r[1]["retries"] for r in added), 1)
        race = self.race(("claim", "one"), ("claim", "one"))
        self.assertEqual(sum(code == 0 for code, _, _ in race), 1, race)
        winner, loser = (self.a, self.b) if not race[0][0] else (self.b, self.a)
        first = next(result for code, result, _ in race if not code)
        draft = winner / first["draft"]
        (draft / "progress.md").write_text("前厅的第五根柱子在回头时遮挡了原先的方向标。")
        self.invoke(winner, "release", "one", "请从返回侧重查", "--report", "progress.md")
        second = self.invoke(loser, "claim", "one")
        self.assertNotEqual(first["draft"], second["draft"])
        path = second["job"]["history"][-2]["progress"]["report"]
        self.assertIn("第五根柱子", (loser / path).read_text())
        (loser / second["draft"] / "note.md").write_text("重查发现方向标的上端仍然可见，可改为上层对齐。")
        result = self.invoke(loser, "submit", "one", "note.md", *NOTICE)
        self.assertEqual(result["status"], "recorded")
        (draft / "note.md").write_text("旧稿不得覆盖后交文件。")
        self.invoke(winner, "submit", "one", "note.md", *NOTICE, error="失效")
        self.assertIn("上层对齐", (winner / result["latest"]["report"]).read_text())
        self.assertEqual(self.invoke(winner, "audit")["checked"], 2)
        self.assertFalse(git(winner, "status", "--porcelain"))

    def test_rebind_handoff_missing_book_and_private_path(self):
        path = self.root / "only-this-clone.txt"
        path.write_text(SAMPLE + "\n下一处就是渡口。\n")
        self.invoke(self.a, "register", "private", path)
        self.invoke(self.a, "add", "study", "read", "哪只船先到", "--accept", "比较假说",
                    "--window", "private@u1:p1-2")
        self.invoke(self.a, "claim", "study")
        ref = "private@u1:p1-1"
        self.invoke(self.a, "read", "study", ref)
        self.invoke(self.a, "observe", "study", ref, "异名与同名地标并存，需要继续查证")
        self.invoke(self.a, "release", "study", "还有一段未读")
        fresh = self.invoke(self.b, "start")
        self.assertFalse(fresh["books"][0]["local_binding"])
        self.assertEqual(fresh["jobs"]["items"][0]["status"], "needs_source")
        self.invoke(self.b, "claim", "study", error="原件缺失")
        self.invoke(self.b, "add", "side", "design", "先做其他设计", "--accept", "能用仓库推进")
        self.invoke(self.b, "claim", "side")
        other = self.root / "copy.txt"
        other.write_text("不同版本。")
        self.invoke(self.b, "register", "private", other, error="不一致")
        shutil.copyfile(path, other)
        self.invoke(self.b, "register", "private", other)
        claim = self.invoke(self.b, "claim", "study")
        self.assertEqual(claim["unread"], ["private@u1:p2-2"])
        exported = git(self.b, "log", "-p", "--", RUNTIME / "jobs", RUNTIME / "books")
        for secret in (SAMPLE, path.name, other.name, str(self.root)):
            self.assertNotIn(secret, exported)

    def test_batch_cross_chapter_discovery_holes_and_multiple_lenses(self):
        manifest = book_fixtures(self.root)
        self.assertEqual(self.local("register-set", manifest)["new"], 37)
        self.assertEqual(self.local("register-set", manifest)["new"], 0)
        for code, first in (("book-0", "船工仍把它叫旧名"), ("river", "第一次")):
            found = self.local("browse", code, "--text", "渡口")["private_matches"]
            self.assertEqual([h["window"] for h in found], [code + "@u1:p1-1", code + "@u2:p1-1"])
            self.assertIn(first, found[0]["context"])
            self.assertEqual(self.local("coverage", code)["observed"], 0)
        bare = ("add", "voyage", "read", "谁误认了地点", "--accept", "明确指代")
        for bad in ("book-0@u1:p1", "book-0@u1:page", "book-0@u1:p1-4", "book-0@u3:p1-1"):
            self.local(*bare, "--window", bad, error="定位" if bad.endswith(":p1") else "页" if bad.endswith("page") else "越界")
        self.local(*bare, "--window", "book-0@u1:p1-3")
        claimed = self.local("claim", "voyage")
        ref = "book-0@u1:p1-1"
        self.local("observe", "voyage", ref, "没有先读", error="实际取回")
        self.local("read", "voyage", ref)
        self.local("observe", "voyage", ref, SAMPLE, error="复制")
        self.local("observe", "voyage", ref, "地名的异同还不能证实两次停靠的是同一岸")
        self.local("extend", "voyage", "--window", "river@u2:p1-1", "--reason", "查对称呼")
        self.local("read", "voyage", "river@u2:p1-1")
        self.local("observe", "voyage", "river@u2:p1-1", "后一个岸边才符合说话者指向的地点")
        self.assertEqual(self.local("coverage", "river")["gaps"], ["river@u1:p1-1"])
        self.local("submit", "voyage", "note.md", *NOTICE, error="未确认阅读")
        self.local("checkpoint", "voyage", "保存歧义与两个定位")
        self.local("release", "voyage", "续查中间未读段")
        more = self.local("claim", "voyage", worker="new")
        self.assertEqual(more["unread"], ["book-0@u1:p2-3"])
        self.local("read", "voyage", "book-0@u1:p2-3", worker="new")
        self.local("observe", "voyage", "book-0@u1:p2-3", "水面漂浮物并不能单独辨明哪一岸", worker="new")
        (self.a / more["draft"] / "note.md").write_text("让玩家用两个视点比对岸边台阶，水流方位仅提供次要提示。")
        self.local("submit", "voyage", "note.md", *NOTICE, worker="new")
        self.assertEqual(self.local("coverage", "book-0")["observed"], 3)
        again = ("add", "wood", "read", "浮木的作用", "--window", ref, "--accept", "查证水流")
        self.local(*again, error="重叠")
        self.local(*again, "--lens", "currents")
        self.local("claim", "wood")
        self.local("read", "wood", ref)
        self.local("observe", "wood", ref, "专看运输，先核木料的走向再排除误判")
        self.assertEqual(self.local("coverage", "book-0", "--lens", "currents")["observed"], 1)
        self.assertNotEqual(more["draft"], claimed["draft"])
        self.assertNotIn(SAMPLE, (self.a / RUNTIME / "jobs/voyage.json").read_text())

    @unittest.skipUnless(importlib.util.find_spec("pymupdf"), "PDF reader missing")
    def test_scanned_plate_and_following_text_require_render_confirmation(self):
        import pymupdf
        path = self.root / "plate.pdf"
        with pymupdf.open() as pdf:
            page = pdf.new_page(width=120, height=90)
            page.draw_rect((15, 10, 40, 25))
            page.insert_text((20, 55), "Ferry A")
            scan = page.get_pixmap().tobytes("png")
            picture = pdf.new_page(width=120, height=90)
            picture.insert_image(picture.rect, stream=scan)
            pdf.save(path)
        self.local("register", "plan", path)
        a, b = "plan@u1:p1-1", "plan@u2:page"
        self.local("add", "pair", "read", "图文能否互证", "--window", a, "--window", b, "--accept", "比较")
        claim = self.local("claim", "pair")
        self.assertEqual(len(self.local("browse", "plan", "--text", "Ferry")["private_matches"]), 1)
        for ref in (a, b):
            data = self.local("read", "pair", ref)
            self.assertTrue(data["visual_required"])
            render = self.a / data["private_window"]["render"]
            self.assertTrue(render.read_bytes().startswith(b"\x89PNG"))
            self.local("observe", "pair", ref, "只取回不算见图", error="查看")
            self.local("observe", "pair", ref, "合成的图文定位测试，非真实目视判断", "--visual")
        draft = self.a / claim["draft"]
        shutil.copyfile(render, draft / "leak.png")
        (draft / "note.md").write_text("该试验只检查窗口关联与隐私处理。")
        self.local("submit", "pair", "note.md", *NOTICE, "--evidence", "leak.png", error="提取图")
        self.assertEqual(self.local("coverage", "plan")["observed"], 2)

    def test_stale_goal_inputs_and_transitive_impact(self):
        self.local("add", "a", "design", "调整透视图", "--accept", "查看尺寸", "--input", "minecraft/README.md")
        self.local("add", "b", "deepen", "深化取景点", "--accept", "确认遮挡", "--depends", "a")
        self.local("add", "c", "combine", "合成前后组", "--accept", "比较差异", "--depends", "a", "--depends", "b")
        self.local("claim", "b", error="waiting")
        a = self.local("claim", "a")
        path = self.a / a["draft"] / "note.md"
        self.local("submit", "a", "note.md", *NOTICE, error="缺文件")
        for text, message in (("PASS", "状态词"), ("私有信息 /workspace/scratch/session", "私有")):
            path.write_text(text)
            self.local("submit", "a", "note.md", *NOTICE, error=message)
        path.write_text("从第二处回看入口，遮挡恰好使前厅的立面倒影消失。")
        original = self.local("submit", "a", "note.md", *NOTICE)
        self.assertEqual(original["status"], "recorded")
        b = self.local("claim", "b")
        self.assertEqual(len(self.local("impact", "a")["affected"]), 3)
        current = self.a / original["latest"]["report"]
        current.write_text("交付后被覆盖")
        self.assertEqual(self.local("context", "a")["current"]["status"], "broken")
        self.assertEqual(self.local("context", "b")["current"]["status"], "stale")
        current.write_bytes(path.read_bytes())
        (self.a / b["draft"] / "note.md").write_text("前厅线索需要另一条回程来对照。")
        (self.a / "minecraft/README.md").write_text("参考已改变")
        self.local("submit", "b", "note.md", *NOTICE, error="参考文件")
        self.local("revise", "a", "design", "修改观看角度", "--expect", original["head"],
                   "--reason", "现场尺度有变", "--accept", "复验尺寸")
        self.assertEqual(self.local("context", "b")["current"]["status"], "stale")
        self.local("claim", "a")
        initial = self.local("start")
        self.local("goal", "修订目标", "--expect", initial["goal"], "--reason", "用户更正")
        self.local("goal", "又改一次", "--expect", initial["goal"], "--reason", "已过时", error="目标已更新")
        self.local("submit", "a", "note.md", *NOTICE, error="目标已变")
        self.assertEqual(len(self.local("audit")["attention"]), 3)
        self.assertFalse(self.local("search", "观看角度")["hits"]["items"])

    def test_expiry_failure_retry_and_cancel(self):
        self.local("add", "field", "research", "小范围观察", "--accept", "能在隔离数据重查")
        claim = self.local("claim", "field")
        task = self.a / RUNTIME / "jobs/field.json"
        row = json.loads(task.read_bytes())
        row["lease"]["until"] = 1  # Simulated expiry, no waiting for the production two-hour lease.
        task.write_text(json.dumps(row))
        self.local("checkpoint", "field", "不能继续", error="expired")
        next_claim = self.local("claim", "field", worker="replacement")
        self.assertNotEqual(claim["draft"], next_claim["draft"])
        self.local("release", "field", "迟到的释放", error="失效")
        blocked = self.local("fail", "field", "没有可用的测试版", worker="replacement")
        self.local("claim", "field", error="failed")
        ready = self.local("retry", "field", "--expect", blocked["head"], "--reason", "已切换可用版")
        self.local("cancel", "field", "--expect", blocked["head"], "--reason", "迟到取消", error="工作已更新")
        self.local("cancel", "field", "--expect", ready["head"], "--reason", "实际需求已撤销")
        self.local("claim", "field", error="cancelled")

    def test_real_candidate_review_and_conflicting_integration(self):
        self.invoke(self.a, "add", "work", "build", "原创代码", "--accept", "独立复跑核对输出")
        claim = self.invoke(self.a, "claim", "work")
        area = self.a / claim["draft"]
        (area / "note.md").write_text("试做本地坐标偏移的计算，交由独立执行者核对结果。")
        self.invoke(self.a, "submit", "work", "note.md", *NOTICE, error="真实工程文件")
        self.invoke(self.a, "stage", "work")
        name = "minecraft/tools/offset.py"
        (area / "tree" / name).write_text("print(2 * 3)\n")
        proposed = self.invoke(self.a, "submit", "work", "note.md", "--install", name, *NOTICE)
        self.assertEqual(proposed["status"], "proposed")
        self.assertFalse((self.a / name).exists())
        self.invoke(self.a, "inspect", "work", "--expect", proposed["head"], error="作者")
        self.invoke(self.a, "integrate", "work", "--expect", proposed["head"], error="独立核对")
        self.invoke(self.b, "add", "client", "play", "检验行为", "--accept", "有图与可重跑路径", "--depends", "work")
        self.invoke(self.b, "claim", "client", error="waiting")
        check = self.invoke(self.b, "inspect", "work", "--expect", proposed["head"])
        source = check["context"]["job"]["result"]["install"][name]["source"]
        self.assertEqual(subprocess.check_output([sys.executable, source], cwd=self.b), b"6\n")
        review = self.b / check["review_draft"]
        (review / "verify.md").write_text("独立运行候选文件，进程正常退出，标准输出 6。")
        accepted = self.invoke(self.b, "assess", "work", "accept", "verify.md", "--expect", proposed["head"],
                               "--observed", "结果为六，试验只涵盖文件交付与运行")
        self.assertEqual(accepted["status"], "recorded")
        self.invoke(self.b, "claim", "client", error="缺少参考文件")
        (self.b / name).write_text("print('conflict')\n")
        self.local_integration_conflict(accepted["head"], name)
        (self.b / name).unlink()
        result = self.invoke(self.b, "integrate", "work", "--expect", accepted["head"])
        self.assertEqual(result["latest"]["files"], [name])
        play = self.invoke(self.a, "claim", "client")
        self.assertEqual((self.a / name).read_bytes(), (self.b / source).read_bytes())
        (self.a / play["draft"] / "result.md").write_text("仅为合成样本，不涉及游戏实机。")
        self.invoke(self.a, "submit", "client", "result.md", *NOTICE, error="现场 PNG")
        (self.a / name).write_text("print(3)\n")
        self.assertEqual(self.local("context", "client")["current"]["status"], "stale")

    def local_integration_conflict(self, expected, name):
        self.invoke(self.b, "--local", "integrate", "work", "--expect", expected, error="目标已改变")
        self.assertEqual((self.b / name).read_text(), "print('conflict')\n")

    def test_build_can_replace_its_own_pinned_input(self):
        name = 'minecraft/tools/base.py'
        (self.a / name).write_text('print(2)\n')
        git(self.a, 'add', name)
        git(self.a, 'commit', '-qm', 'existing implementation')
        git(self.a, 'push', '-q', 'origin', BRANCH)
        self.invoke(self.a, 'add', 'replace', 'build', '改进原工具',
                    '--accept', '独立运行新版输出', '--input', name)
        job = self.invoke(self.a, 'claim', 'replace')
        area = self.a / job['draft']
        self.invoke(self.a, 'stage', 'replace')
        (area / 'note.md').write_text('原工具输出二，新版输出六；原输入只作更新前置。')
        (area / 'tree' / name).write_text('print(6)\n')
        proposal = self.invoke(self.a, 'submit', 'replace', 'note.md', '--install', name, *NOTICE)
        check = self.invoke(self.b, 'inspect', 'replace', '--expect', proposal['head'])
        candidate = check['context']['job']['result']['install'][name]['source']
        self.assertEqual(subprocess.check_output([sys.executable, candidate], cwd=self.b), b'6\n')
        (self.b / check['review_draft'] / 'verify.md').write_text('运行拟更新文件，实际输出六；保留原版作为更新前置。')
        accepted = self.invoke(self.b, 'assess', 'replace', 'accept', 'verify.md',
                               '--expect', proposal['head'], '--observed', '新候选输出六')
        actual = self.invoke(self.b, 'integrate', 'replace', '--expect', accepted['head'])
        self.assertEqual(actual['status'], 'recorded')
        self.assertEqual(self.invoke(self.a, 'context', 'replace')['current']['status'], 'recorded')
        (self.a / name).write_text('print(9)\n')
        self.assertEqual(self.local('context', 'replace')['current']['status'], 'stale')

    def test_dirty_checkout_and_disconnected_origin_never_grant_write(self):
        self.invoke(self.a, "add", "q", "design", "可否在离线保有写权", "--accept", "必须先确认共享分支")
        path = self.b / "minecraft/README.md"
        path.write_text("本机未保存的普通变更")
        self.invoke(self.b, "claim", "q", error="本地改动")
        self.assertEqual(path.read_text(), "本机未保存的普通变更")
        path.write_text("上下游消费的参考")
        git(self.b, "remote", "set-url", "origin", self.root / "no-remote")
        self.invoke(self.b, "claim", "q", error="fetch")
        self.assertFalse((self.b / RUNTIME / "jobs/q.json").exists())
        git(self.b, "remote", "set-url", "origin", self.remote)
        self.assertEqual(self.invoke(self.b, "context", "q")["current"]["status"], "ready")
        self.assertFalse(git(self.b, "stash", "list"))

    def test_sparse_partial_clone_write_keeps_unrelated_blobs_missing(self):
        payload = self.a / 'unrelated/payload.dat'
        payload.parent.mkdir()
        payload.write_bytes(bytes(range(256)) * 16384)
        git(self.a, 'add', 'unrelated/payload.dat')
        git(self.a, 'commit', '-qm', 'outside sparse scope')
        oid = git(self.a, 'rev-parse', 'HEAD:unrelated/payload.dat')
        git(self.a, 'push', '-q', 'origin', BRANCH)
        git(self.remote, 'config', 'uploadpack.allowFilter', 'true')
        filtered = self.root / 'filtered'
        git(self.root, 'clone', '-q', '--no-checkout', '--filter=blob:none', self.remote.as_uri(), filtered)
        git(filtered, 'sparse-checkout', 'set', '--no-cone', '/agent_work.py', '/minecraft/', '/.gitignore')
        git(filtered, 'checkout', '-q', BRANCH)
        self.assertIn('?' + oid, git(filtered, 'rev-list', '--objects', '--all', '--missing=print'))
        self.invoke(filtered, 'start')
        result = self.invoke(filtered, 'add', 'sparse-work', 'design', '只处理本项目范围',
                             '--accept', '写回仍不获取无关资产')
        self.assertEqual(result['mode'], 'pushed')
        self.assertIn('?' + oid, git(filtered, 'rev-list', '--objects', '--all', '--missing=print'))

    def test_failed_window_reassigned_before_retry(self):
        path = self.root / "part.txt"
        path.write_text(SAMPLE)
        self.local("register", "first", path)
        params = ("--window", "first@u1:p1-1", "--accept", "可核对观察")
        self.local("add", "old", "read", "第一种解释", *params)
        self.local("claim", "old")
        failed = self.local("fail", "old", "等待另一处比对")
        self.local("add", "new", "read", "另一种解释", *params)
        self.local("retry", "old", "--expect", failed["head"], "--reason", "现在可以恢复", error="接手")
        self.assertEqual(self.local("claim", "new")["current"]["status"], "busy")
        self.assertEqual(self.local("context", "old")["current"]["status"], "failed")

    def test_new_job_must_not_silently_bind_to_unseen_goal(self):
        initial = self.invoke(self.a, "start")
        self.invoke(self.a, "goal", "已明确改变的目标", "--expect", initial["goal"], "--reason", "现场纠正")
        self.invoke(self.b, "add", "from-old", "design", "来自原始目标的计划", "--accept", "旧判据",
                    error="目标已更新")
        fresh = self.invoke(self.b, "start")
        self.assertEqual(fresh["jobs"]["total"], 0)
        self.assertNotEqual(fresh["goal"], initial["goal"])
        self.invoke(self.b, "add", "after-review", "design", "复核后重新选题", "--accept", "适配新目标")

    def test_push_confirmed_after_interrupted_readback(self):
        # Interrupt local readback after central Git has accepted the commit.
        hook = self.remote / "hooks/post-receive"
        hook.write_text("#!/bin/sh\necho interruption >> ../first/minecraft/README.md\n")
        hook.chmod(0o700)
        self.invoke(self.a, "add", "recover", "design", "核对未决提交", "--accept", "保留唯一一份",
                    error="本地改动")
        pending = self.a / ".state/production/pending.json"
        expected = json.loads(pending.read_text())["commit"]
        (self.a / "minecraft/README.md").write_text("上下游消费的参考")
        result = self.invoke(self.a, "start")
        self.assertEqual(result["recovered"]["commit"], expected)
        self.assertEqual(result["jobs"]["total"], 1)
        self.assertFalse(pending.exists())
        self.assertIsNone(self.invoke(self.a, "start")["recovered"])

    def test_goal_change_historical_adoption_without_recounting_reading(self):
        book = self.root / "ed.txt"
        book.write_text(SAMPLE)
        self.local("register", "past", book)
        ref = "past@u1:p1-1"
        self.local("add", "memo", "read", "原始地名查核", "--window", ref, "--accept", "有无异名")
        old = self.local("claim", "memo")
        self.local("read", "memo", ref)
        self.local("observe", "memo", ref, "不同称呼不能直接当作两个地点")
        (self.a / old["draft"] / "source.md").write_text("玩家应能凭岸标交叉检查地名。")
        record = self.local("submit", "memo", "source.md", *NOTICE)
        first = self.local("start")
        self.local("goal", "改验无图标寻路", "--expect", first["goal"], "--reason", "新体验目标")
        book.unlink()
        self.assertEqual(self.local("search", "岸标")["hits"]["total"], 0)
        self.assertEqual(self.local("search", "岸标", "--history")["hits"]["total"], 1)
        self.local("adopt", "memo", "current", "新玩法还需要双名吗", "--expect", record["head"],
                   "--accept", "核对地标存在与缺失两种情形")
        self.local("add", "next", "deepen", "深化现行方案", "--depends", "current", "--accept", "检验前置")
        self.local("claim", "next", error="waiting")
        attempt = self.local("claim", "current", worker="reviewer")
        self.assertEqual(attempt["historical_only"]["observations"][0]["window"], ref)
        self.assertEqual(attempt["job"]["adopted"]["previous_focus"], first["focus"])
        report = self.a / attempt["draft"] / "use.md"
        old_file = self.a / record["latest"]["report"]
        shutil.copyfile(old_file, report)
        self.local("submit", "current", "use.md", *NOTICE, worker="reviewer", error="counterexample")
        useful = ("--counterexample", "涨水遮住两处岸标就无从判别", "--verdict", "use")
        self.local("submit", "current", "use.md", *NOTICE, *useful, worker="reviewer", error="原样复制")
        report.write_text("只在双岸都可回看时复用异名关系。水位上升改比较树冠。")
        result = self.local("submit", "current", "use.md", *NOTICE, *useful, worker="reviewer")
        self.assertEqual(result["status"], "recorded")
        self.assertEqual(self.local("coverage", "past")["observed"], 0)
        self.assertEqual(self.local("claim", "next")["current"]["status"], "busy")
        self.assertEqual(len(self.local("impact", "memo")["affected"]), 3)
        self.local("adopt", "memo", "discard", "完全没有外部地标时能用吗", "--expect", record["head"],
                   "--accept", "没有交叉验证地标就不复用")
        discard = self.local("claim", "discard")
        (self.a / discard["draft"] / "exclude.md").write_text("完全无外部地标，无法验证同名异地。")
        decision = self.local("submit", "discard", "exclude.md", *NOTICE, "--verdict", "exclude",
                              "--counterexample", "无可见参照物")
        self.assertEqual(decision["status"], "rejected")
        old_file.write_text("已被改动的旧报告")
        self.assertEqual(self.local("context", "next")["current"]["status"], "stale")

    def player_fixture(self):
        # Plain text fixtures exercise the handoff, never start a game.
        for name in ("workstation.py", "minecraft/tools/workstation.py",
                     "minecraft/tools/audio_capture.py", "minecraft/mod/build.gradle"):
            (self.a / name).parent.mkdir(exist_ok=True, parents=True)
            (self.a / name).write_text("fixture only\n")
        env = self.a / "minecraft/locks/environment.lock.json"
        env.parent.mkdir()
        shutil.copyfile(ROOT / "minecraft/locks/environment.lock.json", env)
        self.local("add", "spoiler-build", "build", "SPOILER 作者的意图", "--accept", "SPOILER 机关的解法")
        build = self.local("claim", "spoiler-build")
        draft = self.a / build["draft"]
        name = "minecraft/mod/src/main/java/SPOILER.java"
        code = draft / "tree" / name
        code.parent.mkdir(parents=True)
        code.write_text("class SPOILER {}\n")
        (draft / "spoiler.md").write_text("SPOILER 仅供作者核对，首次体验不得显示。")
        result = self.local("submit", "spoiler-build", "spoiler.md", "--install", name, *NOTICE)
        check = self.local("inspect", "spoiler-build", "--expect", result["head"], worker="engineer")
        (self.a / check["review_draft"] / "review.md").write_text("SPOILER 合成源码路径存在。")
        approved = self.local("assess", "spoiler-build", "accept", "review.md", "--expect", result["head"],
                              "--observed", "SPOILER 合成候选仅测试交接", worker="engineer")
        return approved["head"], self.a / name, env

    def test_blind_player_handoff_no_spoilers_and_fresh_bytes(self):
        build_head, code, env = self.player_fixture()
        self.local("add", "elsewhere", "design", "SPOILER 另一个题名", "--accept", "不能透给玩家")
        trial = self.local("add", "walk", "play", "SPOILER 初见", "--accept", "SPOILER 预期",
                           "--depends", "spoiler-build", "--tag", "SPOILER")
        prepare = ("player-handoff", "walk", "--expect", trial["head"], "--world", "copy", "--mix")
        self.local(*prepare, "--entry", "spawn", error="尚未整合")
        self.local("integrate", "spoiler-build", "--expect", build_head)
        self.local(*prepare, "--entry", "spawn\nSPOILER 参考答案", error="仅填")
        handoff = self.local(*prepare, "--entry", "/visit begin")
        player_args = ("player-context", "walk", "--expect", handoff["head"])
        preview = self.local(*player_args, worker="visitor")
        self.assertFalse(preview["player"]["claimed"])
        self.assertEqual(preview["player"]["entry"], "/visit begin")
        self.assertEqual(preview["player"]["build"]["versions"]["minecraft"], "1.21.1")
        self.assertEqual(len(preview["player"]["build"]["dependencies"]), 1)
        self.assertIn("restore-world", preview["player"]["launch"]["world"])
        self.assertIn("--mix", preview["player"]["launch"]["play"])
        self.assertNotIn("--effects", preview["player"]["launch"]["play"])
        self.assertIn("MC_MIX", preview["player"]["launch"]["mix"]["mark"])
        result = self.local(*player_args, "--claim", worker="visitor")
        self.assertTrue(result["player"]["claimed"])
        self.assertNotEqual(result["player"]["head"], handoff["head"])
        self.assertEqual(result["player"]["build"], preview["player"]["build"])
        for packet in (preview, result):
            self.assertEqual(set(packet), {"mode", "player"})
            for secret in ("spoiler", "elsewhere", ".md", ".java", ".state/", str(self.a),
                           "question", "history", "accept", "summary", "report.md", "tags", "prerequisites"):
                self.assertNotIn(secret, json.dumps(packet, ensure_ascii=False).lower())
        owner_args = ("player-context", "walk", "--expect", result["player"]["head"])
        self.local(*player_args, worker="visitor", error="盲评交接不可用")
        self.local(*owner_args, worker="second", error="盲评交接不可用")
        self.local("checkpoint", "walk", "个人路径为 .state/do-not-publish",
                   worker="visitor", error="只能留在本机")
        # Any working-tree change must block the handoff, even if it does not
        # touch a dependency's recorded receipt or the checked-out git HEAD.
        for path in (env, code, code.parent / "untracked.java"):
            saved = path.read_bytes() if path.exists() else None
            path.write_bytes((saved or b"") + b"\n")
            proc = self.process(self.a, "--local", "--worker", "visitor", *owner_args)
            out, err = proc.communicate(timeout=60)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("盲评交接不可用", err)
            self.assertEqual(out, "")
            self.assertNotIn("spoiler", err.lower())
            self.assertNotIn(str(path), err)
            if saved is not None:
                path.write_bytes(saved)
            else:
                path.unlink()
        self.assertEqual(self.local(*owner_args, worker="visitor"), result)
        end = self.local("cancel", "walk", "--expect", result["player"]["head"], "--reason", "测试撤回")
        self.local("player-context", "walk", "--expect", end["head"], worker="visitor", error="盲评交接不可用")

    def test_blind_review_remote_claim_and_transitive_build(self):
        build_head, _, _ = self.player_fixture()
        self.local("integrate", "spoiler-build", "--expect", build_head)
        another = self.local("add", "follow", "deepen", "SPOILER 追踪已整合内容", "--depends", "spoiler-build",
                             "--accept", "SPOILER 追踪结果")
        self.local("player-handoff", "follow", "--expect", another["head"], "--entry", "spawn",
                   "--world", "new", error="只用于")
        work = self.local("claim", "follow")
        (self.a / work["draft"] / "note.md").write_text("SPOILER 不向首次体验者显示。")
        self.local("submit", "follow", "note.md", *NOTICE)
        review = self.local("add", "trial", "review", "SPOILER 验收", "--accept", "SPOILER 审查",
                            "--depends", "follow")
        handoff = self.local("player-handoff", "trial", "--expect", review["head"],
                             "--entry", "12,64,-3", "--world", "new")
        git(self.a, "add", "minecraft", "workstation.py")
        git(self.a, "commit", "-qm", "coordinator publishes one approved version")
        git(self.a, "push", "-q", "origin", BRANCH)
        packet = self.invoke(self.b, "player-context", "trial", "--expect", handoff["head"], "--claim")
        self.assertEqual(packet["mode"], "pushed")
        self.assertIn("commit", packet)
        self.assertEqual(len(packet["player"]["build"]["dependencies"]), 2)
        self.assertNotIn("spoiler", json.dumps(packet).lower())
        self.assertNotIn("mix", packet["player"]["launch"])
        self.assertEqual(packet["player"]["entry"], "12,64,-3")
        received = self.invoke(self.a, "context", "trial")["current"]
        self.assertEqual(received["head"], packet["player"]["head"])
        self.assertEqual(received["status"], "busy")

    def guided_trial(self):
        build_head, _, env = self.player_fixture()
        self.local("integrate", "spoiler-build", "--expect", build_head)
        trial = self.local("add", "gate", "play", "SPOILER 初次独立体验",
                           "--accept", "SPOILER 实际反馈", "--depends", "spoiler-build")
        page = self.a / "minecraft/worlds/Harbor.md"
        page.parent.mkdir()
        page.write_text("# 入口\n管理员仅首次在空副本执行 /harbor prepare。已安放后直接重进。\n")
        prepare = ("player-handoff", "gate", "--expect", trial["head"], "--entry", "spawn", "--world", "copy")
        return page, env.with_name("effects.lock.json"), prepare

    def revised_candidate(self, key, code, parent=None):
        name = code.relative_to(self.a).as_posix()
        depends = ("--depends", parent, "--input", name) if parent else ()
        self.local("add", key, "build", f"版本调整 {key}", "--accept", "核对替换文件", *depends)
        claimed = self.local("claim", key)
        draft = self.a / claimed["draft"]
        source = draft / "tree" / name
        source.parent.mkdir(parents=True)
        source.write_text(f"class SPOILER {{ /* {key} */ }}\n")
        (draft / "updates.md").write_text("仅更新一处实现，其他文件沿用旧版。")
        proposal = self.local("submit", key, "updates.md", "--install", name, *NOTICE)
        check = self.local("inspect", key, "--expect", proposal["head"], worker="engineering")
        (self.a / check["review_draft"] / "verify.md").write_text("合成更新与声明相符。")
        return self.local("assess", key, "accept", "verify.md", "--expect", proposal["head"],
                          "--observed", "替换文件中保留本版标识", worker="engineering")

    def test_install_chain_uses_latest_bytes_and_keeps_old_receipts(self):
        head, code, _ = self.player_fixture()
        name = code.relative_to(self.a).as_posix()
        self.local("integrate", "spoiler-build", "--expect", head)
        git(self.a, "add", "minecraft", "workstation.py")
        git(self.a, "commit", "-qm", "first installed build")
        old = self.local("context", "spoiler-build")["job"]["result"]
        previous = old["files"][old["install"][name]["source"]]
        # The new build sorts *before* its parent. It updates an explicit input.
        fixed = self.revised_candidate("a-change", code, "spoiler-build")
        applied = self.local("integrate", "a-change", "--expect", fixed["head"])
        self.assertEqual(applied["latest"]["preconditions"][name], previous)
        expected = hashlib.sha256(code.read_bytes()).hexdigest()
        self.assertEqual(applied["latest"]["postconditions"][name], expected)
        self.local("add", "ordinary", "review", "核对新版", "--accept", "实际版本", "--depends", "a-change")
        self.assertEqual(self.local("claim", "ordinary")["job"]["inputs"][name], expected)
        play = self.local("add", "first", "play", "重试新版", "--accept", "现场反馈", "--depends", "a-change")
        ready = self.local("player-handoff", "first", "--expect", play["head"], "--entry", "spawn", "--world", "new")
        active = self.local("player-context", "first", "--expect", ready["head"], "--claim", worker="player")
        self.assertEqual(len(active["player"]["build"]["dependencies"]), 2)
        self.assertNotIn("spoiler", json.dumps(active).lower())
        # A third revision must also supersede the previous build's own
        # integrated postcondition, but never a prior player's observations.
        git(self.a, "add", "minecraft")
        git(self.a, "commit", "-qm", "second installed build")
        third = self.revised_candidate("third", code, "a-change")
        installed = self.local("integrate", "third", "--expect", third["head"])
        self.assertEqual(installed["status"], "recorded")
        self.assertEqual(self.local("context", "ordinary")["current"]["status"], "stale")
        self.local("player-context", "first", "--expect", active["player"]["head"],
                   worker="player", error="盲评交接不可用")
        trial = self.local("add", "next", "review", "再验更新", "--accept", "锁定新旧依赖",
                           "--depends", "third", "--depends", "spoiler-build")
        ready = self.local("player-handoff", "next", "--expect", trial["head"], "--entry", "spawn", "--world", "new")
        latest = self.local("player-context", "next", "--expect", ready["head"], "--claim", worker="newcomer")
        self.assertEqual(len(latest["player"]["build"]["dependencies"]), 3)
        recheck = ("player-context", "next", "--expect", latest["player"]["head"])
        saved = code.read_bytes()
        code.write_text("class SPOILER {}\n")
        self.local(*recheck, worker="newcomer", error="盲评交接不可用")
        code.write_bytes(saved)
        self.assertEqual(self.local(*recheck, worker="newcomer"), latest)
        old_source = self.a / old["install"][name]["source"]
        old_source.unlink()
        self.local(*recheck, worker="newcomer", error="盲评交接不可用")

    def test_install_chain_rejects_unrelated_and_discontinuous_updates(self):
        head, code, _ = self.player_fixture()
        self.local("integrate", "spoiler-build", "--expect", head)
        git(self.a, "add", "minecraft", "workstation.py")
        git(self.a, "commit", "-qm", "first installed build")
        independent = self.revised_candidate("other", code)
        self.local("integrate", "other", "--expect", independent["head"])
        git(self.a, "add", "minecraft")
        git(self.a, "commit", "-qm", "unrelated implementation")
        play = self.local("add", "both", "play", "核对两个分支", "--accept", "不能交叉替代",
                          "--depends", "spoiler-build", "--depends", "other")
        self.local("claim", "both", error="同一安装路径")
        self.local("player-handoff", "both", "--expect", play["head"], "--entry", "spawn",
                   "--world", "new", error="同一安装路径")
        # This candidate declares the old parent but its real checkout was
        # based on an unrelated replacement. The review may not bridge that gap.
        mismatch = self.revised_candidate("no-link", code, "spoiler-build")
        before = code.read_bytes()
        self.local("integrate", "no-link", "--expect", mismatch["head"], error="前置字节")
        self.assertEqual(code.read_bytes(), before)

    def test_reviewed_guide_first_setup_rejoin_and_effects(self):
        page, lock, prepare = self.guided_trial()
        original = page.read_bytes()
        name = page.relative_to(self.a).as_posix()
        reviewed = hashlib.sha256(original).hexdigest()
        handoff = (*prepare, "--guide", name, "--guide-sha256", reviewed)
        self.local(*handoff, error="须同时给出")
        self.local(*handoff, "--setup", "once", error="必须已提交")
        git(self.a, "add", name)
        git(self.a, "commit", "-qm", "reviewed player page")
        self.local(*prepare, "--guide", name, "--guide-sha256", "0" * 64, "--setup", "once", error="审查版本")
        handoff = (*handoff, "--setup", "once", "--mix", "--effects")
        self.local(*handoff, error="缺少基础音效版本锁")
        lock.write_text('{"objects":[]}\n')
        ready = self.local(*handoff)
        preview = ("player-context", "gate", "--expect", ready["head"])
        self.local(*preview, "--rejoin", worker="guest", error="盲评交接不可用")
        first = self.local(*preview, "--claim", worker="guest")["player"]
        self.assertEqual(first["guide"], dict(path=name, sha256=reviewed, markdown=original.decode()))
        self.assertNotIn("spoiler", json.dumps(first).lower())
        self.assertEqual(first["launch"]["setup"], "once")
        self.assertIn("管理员准备", first["launch"]["before_play"])
        self.assertIn("restore-world", first["launch"]["world"])
        self.assertIn("play --effects --mix", first["launch"]["play"])
        resume = ("player-context", "gate", "--expect", first["head"], "--rejoin")
        again = self.local(*resume, worker="guest")["player"]
        self.assertEqual(first["guide"], again["guide"])
        self.assertEqual(first["head"], again["head"])
        self.assertEqual(again["launch"]["setup"], "ready")
        self.assertNotIn("before_play", again["launch"])
        self.assertNotIn("restore-world", again["launch"]["world"])
        self.assertIn("play --effects --mix", again["launch"]["play"])
        for path in (page, lock):
            data = path.read_bytes()
            path.write_bytes(data + b"\n")
            self.local(*resume, worker="guest", error="盲评交接不可用")
            path.unlink()
            self.local(*resume, worker="guest", error="盲评交接不可用")
            path.write_bytes(data)
        self.assertEqual(self.local(*resume, worker="guest")["player"], again)
        page.write_bytes(original + b"\n")
        git(self.a, "commit", "-qm", "different page in HEAD", "--", name)
        page.write_bytes(original)
        self.local(*resume, worker="guest", error="盲评交接不可用")

    def test_guide_boundary_sparse_and_prepared_world(self):
        page, _, prepare = self.guided_trial()
        name = page.relative_to(self.a).as_posix()
        guide = (*prepare, "--setup", "ready", "--guide-sha256", "0" * 64, "--guide")
        self.local(*guide, "minecraft/README.md", error="原创 Markdown")
        self.local(*guide, "minecraft/worlds/other.py", error="原创 Markdown")
        public_page = page.read_bytes()
        page.unlink()
        page.symlink_to("../README.md")
        self.local(*guide, name, error="符号链接")
        page.unlink()
        prepare = (*prepare, "--setup", "ready", "--guide", name, "--guide-sha256")
        for content, problem in [("另读 minecraft/agent-system/START.md", "普通任务入口"),
                                 ("现场路径 .state/client", "本机状态")]:
            page.write_text(content)
            git(self.a, "add", name)
            git(self.a, "commit", "-qm", "disallowed page")
            self.local(*prepare, hashlib.sha256(page.read_bytes()).hexdigest(), error=problem)
        page.write_bytes(public_page)
        git(self.a, "add", name)
        git(self.a, "commit", "-qm", "approved page")
        ready = self.local(*prepare, hashlib.sha256(public_page).hexdigest())
        git(self.a, "add", "minecraft", "workstation.py")
        git(self.a, "commit", "-qm", "coordinator handoff")
        git(self.a, "push", "-q", "origin", BRANCH)
        git(self.b, "sparse-checkout", "set", "--no-cone", "/*", "!/minecraft/worlds/")
        claim = ("player-context", "gate", "--expect", ready["head"], "--claim")
        self.invoke(self.b, *claim, error="盲评交接不可用")
        self.assertFalse((self.b / name).exists())
        git(self.b, "sparse-checkout", "add", "--", "/minecraft/worlds/")
        player = self.invoke(self.b, *claim)["player"]
        self.assertEqual(player["guide"]["markdown"].encode(), public_page)
        self.assertEqual(player["launch"]["setup"], "ready")
        self.assertNotIn("restore-world", player["launch"]["world"])
        self.assertNotIn("--effects", player["launch"]["play"])
        self.assertNotIn("spoiler", json.dumps(player).lower())
