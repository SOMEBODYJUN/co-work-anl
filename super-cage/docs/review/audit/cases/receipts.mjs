import { createHash } from "node:crypto";
import { mkdtemp, readFile, readdir, rename, rm, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { stopAndExit } from "../../../../ui/src/quit.js";

const ownJob = { id: "requested-stop", kind: "stop", running: false };
const unrelatedJob = { id: "next-settings", kind: "settings", running: false };

async function quitScenario(fault) {
  const observation = { stops: 0, reads: 0, waits: 0, exits: 0, terminal: "" };
  let running = true;
  const result = await stopAndExit({
    stop: async () => {
      observation.stops++;
      return { id: ownJob.id };
    },
    readStatus: async () => {
      observation.reads++;
      if (observation.reads === 1) return { vm_running: running, job: { ...ownJob, running: true } };
      running = false;
      if (fault === "status-503" && observation.reads === 2) {
        throw Object.assign(new Error("Status returned 503"), { status: 503 });
      }
      return { vm_running: running, job: fault === "replaced" ? unrelatedJob : ownJob };
    },
    exit: async () => { observation.exits++; },
    isCancelled: () => observation.waits >= 8,
    onStatus: () => {},
    delay: async () => { observation.waits++; },
  }).catch(error => {
    observation.error = error.message;
  });
  if (result === true) observation.terminal = "completed";
  else if (result === false) observation.terminal = observation.waits >= 8 ? "fixture canceled" : "unresolved";
  else if (/\b(unknown|unconfirmed)\b|未确认|无法确认|尚未确认/.test(observation.error ?? "")) observation.terminal = "unresolved";
  else observation.terminal = "rejected";
  observation.vmStoppedInFixture = !running;
  return observation;
}

function check(id, expected, observed, passed) {
  return { id, status: passed ? "PASS" : "FAIL", expected, observed };
}

async function runStopChecks() {
  const baseline = await quitScenario();
  const unavailable = await quitScenario("status-503");
  const replaced = await quitScenario("replaced");
  return [
    check("L-01.control", "Exit once after confirming this stop and shutdown.", baseline,
      baseline.stops === 1 && baseline.exits === 1 && baseline.vmStoppedInFixture),
    check("L-01.status-503", "Confirm the same stop after a transient status error, then exit once.", unavailable,
      unavailable.stops === 1 && unavailable.exits === 1 && unavailable.vmStoppedInFixture),
    check("L-01.replaced", "Finish the wait with an unresolved result without letting the replacement authorize exit.", replaced,
      replaced.stops === 1 && replaced.exits === 0 && replaced.vmStoppedInFixture && replaced.terminal === "unresolved"),
  ];
}

const sha256 = data => createHash("sha256").update(data).digest("hex");

async function uploadScenario(files, fault) {
  const directory = await mkdtemp(join(process.env.AUDIT_TMPDIR ?? process.cwd(), ".receipts-"));
  const stage = join(directory, "upload.part");
  const target = join(directory, "summary.txt");
  const payload = Buffer.from("Daily review summary\nThree reports saved.\n");
  const file = new File([payload], "summary.txt");
  const requests = [];
  let opened = false;
  let committed = false;
  let faultInjected = false;
  let abortCleanup;
  const respond = (body, status = 200) => Response.json(body, { status });
  const originalFetch = globalThis.fetch;
  globalThis.fetch = async (url, options) => {
    const action = url.slice("/api/mobile/files/upload/".length);
    requests.push(action);
    const body = JSON.parse(options.body);
    switch (action) {
      case "start":
        if (committed) return new Response("已有同名文件", { status: 409 });
        if (body.name !== "summary.txt" || body.size !== payload.length) throw new Error("Unexpected fixture upload metadata");
        opened = true;
        return respond({ id: "fixture-upload" });
      case "chunk":
        if (!opened || body.offset !== 0 || body.id !== "fixture-upload") throw new Error("Unexpected fixture chunk");
        await writeFile(stage, Buffer.from(body.data, "base64"));
        if (fault === "chunk") {
          faultInjected = true;
          throw new TypeError("Fixture disconnected before finishing the upload");
        }
        return respond({ received: payload.length });
      case "finish":
        if (!opened || body.id !== "fixture-upload") return respond({}, 404);
        if (sha256(await readFile(stage)) !== body.sha256) throw new Error("Fixture upload hash did not match");
        await rename(stage, target);
        committed = true;
        opened = false;
        if (fault === "finish") {
          faultInjected = true;
          throw new TypeError("Fixture dropped the finish response after publishing");
        }
        return respond({ name: file.name, path: file.name, size: payload.length });
      case "abort":
        if (opened) abortCleanup = rm(stage, { force: true });
        opened = false;
        await abortCleanup;
        return new Response(null, { status: 204 });
      default:
        return new Response("Fixture route unavailable", { status: 404 });
    }
  };
  try {
    const outcome = await files.upload("fixture-project", "", file).then(
      receipt => ({ receipt }),
      error => ({ error: error.message }),
    );
    const firstAttempt = [...requests];
    await abortCleanup;
    let sameNameRetryStatus = null;
    if (outcome.error && committed) {
      sameNameRetryStatus = await files.upload("fixture-project", "", file).then(() => 200, error => error.status);
    }
    const result = await readFile(target).catch(error => {
      if (error.code !== "ENOENT") throw error;
      return null;
    });
    return {
      ...outcome,
      firstAttempt,
      faultInjected,
      sameNameRetryStatus,
      diskEntries: (await readdir(directory)).sort(),
      diskBytes: result?.length ?? null,
      diskSHA256: result ? sha256(result) : null,
      expectedSHA256: sha256(payload),
    };
  } finally {
    globalThis.fetch = originalFetch;
    await rm(directory, { recursive: true, force: true });
  }
}

async function runUploadChecks() {
  globalThis.location = { pathname: "/" };
  const { files } = await import("../../../../ui/src/mobile-cli/services.mjs");
  const normal = await uploadScenario(files);
  const interrupted = await uploadScenario(files, "chunk");
  const lost = await uploadScenario(files, "finish");
  const singleIntactCopy = result => result.diskSHA256 === result.expectedSHA256 &&
    result.diskEntries.length === 1 && result.diskEntries[0] === "summary.txt";
  return [
    check("F-07.control", "Return a receipt for one byte-identical file without a staged copy.", normal,
      normal.receipt?.size === normal.diskBytes && singleIntactCopy(normal)),
    check("F-07.abort-control", "After a failed chunk, abort once and leave no final or staged file.", interrupted,
      interrupted.faultInjected && Boolean(interrupted.error) && interrupted.firstAttempt.join(",") === "start,chunk,abort" && interrupted.diskEntries.length === 0),
    check("F-07", "Reconcile a lost finish reply with the single intact file, without requiring a new upload.", lost,
      lost.faultInjected && Boolean(lost.receipt) && singleIntactCopy(lost)),
  ];
}

try {
  process.stdout.write(JSON.stringify([...await runStopChecks(), ...await runUploadChecks()], null, 2) + "\n");
} catch (error) {
  console.error(error);
  process.exitCode = 2;
}
