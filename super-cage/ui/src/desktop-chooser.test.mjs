import test from "node:test";
import assert from "node:assert/strict";
import { settleDesktopChooser } from "./desktop-chooser.mjs";

function fixture({ uploadFails, loseResponse, switchDuringSelection, canceled } = {}) {
  const calls = [], notices = [], pending = new Map();
  let changed = false;
  const run = id => settleDesktopChooser({ id, multiple: true }, pending, {
    check() { if (changed) throw new Error("connection changed"); },
    notify: message => notices.push(message),
    async native(name, args) {
      calls.push(name);
      if (name === "chooseUploadFiles") {
        changed = switchDuringSelection;
        return { canceled, fileSelection: "two-csvs" };
      }
      assert.equal(args.selection, "two-csvs");
      if (uploadFails) throw new Error("second.csv 上传失败");
    },
    async api(path, body) {
      calls.push([path, body.target, body.id]);
      if (loseResponse) {
        loseResponse = false;
        throw new Error("lost reply");
      }
    },
  });
  return { run, calls, notices, pending };
}

test("partial desktop batch retries cancellation only, never the picker or a mixed finish", async () => {
  const f = fixture({ uploadFails: true, loseResponse: true });
  await assert.rejects(f.run("original"), /lost reply/);
  await f.run("original");
  const cancel = ["/input/files/cancel", "desktop", "original"];
  assert.deepEqual(f.calls, ["chooseUploadFiles", "uploadHostFiles", cancel, cancel]);
  assert.equal(f.pending.size, 0);
  assert.match(f.notices[0], /second.csv.*未交付/);
});

test("a missing finish receipt retries only that step on the original request", async () => {
  const f = fixture({ loseResponse: true });
  await assert.rejects(f.run("one"), /lost reply/);
  await f.run("two");
  await f.run("one");
  const finish = id => ["/input/files/finish", "desktop", id];
  assert.deepEqual(f.calls, [
    "chooseUploadFiles", "uploadHostFiles", finish("one"),
    "chooseUploadFiles", "uploadHostFiles", finish("two"), finish("one"),
  ]);
  assert.equal(f.pending.size, 0);
});

test("cancelled or stale pickers cannot open again or deliver to another environment", async () => {
  const canceled = fixture({ canceled: true, loseResponse: true });
  await assert.rejects(canceled.run("closed"), /lost reply/);
  await canceled.run("closed");
  const cancel = ["/input/files/cancel", "desktop", "closed"];
  assert.deepEqual(canceled.calls, ["chooseUploadFiles", cancel, cancel]);
  const switched = fixture({ switchDuringSelection: true });
  await assert.rejects(switched.run("old"), /connection changed/);
  assert.deepEqual(switched.calls, ["chooseUploadFiles"]);
});
