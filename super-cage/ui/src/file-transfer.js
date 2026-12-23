import { api, native, uploadFile } from "./api";

export const shellFilePaths = (paths) => paths.map(path => `'${path.replaceAll("'", /^[A-Za-z]:\\/.test(path) ? "''" : "'\\''")}'`).join(" ") + " ";

// Both native selection handles and browser File objects use the same guest
// upload window. A failed batch is canceled before it can be delivered.
export async function sendFiles(content, target, id, { valid = () => true, onProgress, windowTarget, terminalBatch } = {}) {
  const check = () => { if (!valid()) throw new Error("文件接收目标已切换，请返回原位置重试"); };
  check();
  const files = content.files || [];
  if (!content.fileSelection && (!files.length || files.length > 100 || files.some(file => file.size > 2 * 1024 ** 3)))
    throw new Error("每个文件不能超过 2 GB；一次最多 100 个文件。");
  // Only terminal ingress writes independently usable paths. Other targets
  // cancel their entire guest staging directory on any upload error.
  if (terminalBatch && (target !== "terminal" || terminalBatch.content !== content || terminalBatch.id !== id))
    throw new Error("请回到原终端重试这批附件");
  const request = await api("/input/files/start", { target, id, kind: content.kind || "paste", x: content.x, y: content.y, pid: windowTarget?.pid, window: windowTarget?.window, surface: windowTarget?.surface });
  const paths = terminalBatch?.paths || [];
  try {
    check();
    if (content.fileSelection && !paths.length) {
      const result = await native("uploadHostFiles", { target, id: request.id, selection: content.fileSelection });
      if (target === "terminal" && (!result.paths?.length || result.paths.some(path => !path) ||
          (result.count && result.count !== result.paths.length))) throw new Error("终端未确认全部文件路径，请核对后重试");
      paths.push(...(result.paths || []));
    } else {
      for (const file of files.slice(paths.length)) {
        check();
        const result = await uploadFile(`/input/files/${target}/${request.id}?${new URLSearchParams({ name: file.name })}`, file, { onProgress });
        if (target === "terminal" && !result.path) throw new Error("终端未确认文件路径，请核对后重试");
        if (result.path) paths.push(result.path);
        terminalBatch?.changed();
      }
    }
    check();
    await api("/input/files/finish", { target, id: request.id });
    return { paths };
  } catch (error) {
    if (target !== "terminal" || valid())
      await api("/input/files/cancel", { target, id: request.id }).catch(() => {});
    throw error;
  }
}
