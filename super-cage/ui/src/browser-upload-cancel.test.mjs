import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const source = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "browser-uploads.jsx"), "utf8");

test("cancellation hides a browser upload only after the server receipt", () => {
  const cancel = source.match(/const cancel = async \(\) => \{([\s\S]*?)\n  \};/);
  assert.ok(cancel);
  assert.match(cancel[1], /await api\(action\("cancel"\), body\)/);
  assert.match(cancel[1], /setHidden\(request\.id\)/);
  assert.ok(cancel[1].indexOf("await api(action(\"cancel\"), body)") < cancel[1].indexOf("setHidden(request.id)"));
  assert.match(cancel[1], /onStatus\("取消上传未确认，请重试"\)/);
});
