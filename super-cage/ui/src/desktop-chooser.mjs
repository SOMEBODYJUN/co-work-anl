// The guest accumulates every streamed file under a chooser ID. Once a
// selection has started we may only finish it or discard it, never append a
// fresh selection to that ID (even if a cancel/finish response was lost).
export async function settleDesktopChooser(request, pending, { api, native, check, notify }) {
  const body = { target: "desktop", id: request.id };
  check();
  let action = pending.get(request.id);
  if (!action) {
    action = "cancel";
    pending.set(request.id, action);
    try {
      const selection = await native("chooseUploadFiles", { multiple: request.multiple });
      check();
      if (!selection.canceled) {
        await native("uploadHostFiles", { ...body, selection: selection.fileSelection });
        action = "finish";
        pending.set(request.id, action);
      }
    } catch (error) {
      check();
      notify(`${error.message}。本批文件未交付，请在应用中重新选择。`);
    }
  }
  check();
  await api("/input/files/" + action, body);
  pending.delete(request.id);
  if (action === "finish") notify("所选文件已交给 Codex 桌面应用");
}
