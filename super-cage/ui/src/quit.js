// Only the stop requested by this window can authorize its automatic exit.
export function stopExitState(status, jobId) {
  const job = status?.job;
  if (!jobId || job?.id !== jobId || job.kind !== "stop") return "waiting";
  if (job.error || job.canceled) return "failed";
  return job.running === false && status.vm_running === false ? "exit" : "waiting";
}

// The page's normal poll can be paused or disconnected. Bound the request
// and the verification together so the user always gets a way to retry.
export async function stopAndExit({
  stop,
  readStatus,
  exit,
  isCancelled,
  onStatus,
  delay = () => new Promise((resolve) => setTimeout(resolve, 350)),
  timeout = 120_000,
}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(new Error("等待环境停止超时，请核对状态后重试。")), timeout);
  try {
    const job = await stop(controller.signal);
    if (!job?.id) throw new Error("停止请求未返回任务编号，请重试。");
    let seen = false;
    while (!isCancelled()) {
      controller.signal.throwIfAborted();
      const status = await readStatus(controller.signal);
      if (isCancelled()) return false;
      controller.signal.throwIfAborted();
      if (!status) throw new Error("未收到环境状态，请重新连接并重试。");
      onStatus(status);
      const current = status.job?.id === job.id && status.job.kind === "stop";
      if (seen && !current) throw new Error("停止任务已变更，请核对当前任务后重试。");
      seen ||= current;
      const state = stopExitState(status, job.id);
      if (state === "failed") throw new Error(status.job.error || "停止任务已取消，请核对环境状态。");
      if (state === "exit") {
        clearTimeout(timer);
        await exit();
        return true;
      }
      await delay();
    }
    return false;
  } finally {
    clearTimeout(timer);
  }
}
