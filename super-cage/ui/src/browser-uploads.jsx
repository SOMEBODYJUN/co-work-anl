import React, { useEffect, useRef, useState } from "react";
import { api, uploadFile, native, nativeAvailable } from "./api";
import { getClientContext } from "./client-context.mjs";
import { retryableNativeSelection } from "./browser-upload-retry.mjs";
import { Modal } from "./modal";

export function BrowserUploads({ requests = [], onStatus }) {
  const [hidden, setHidden] = useState("");
  const request = requests.find((item) => !item.directory && item.id !== hidden && (!item.kind || item.kind === "chooser"));
  const [progress, setProgress] = useState("");
  const [error, setError] = useState("");
  const [percent, setPercent] = useState(0);
  const [retrySelection, setRetrySelection] = useState(null);
  const transfer = useRef();
  const { client_platform: platform, connection_id: connectionId } = getClientContext();
  useEffect(() => {
    setProgress("");
    setError("");
    return () => transfer.current?.abort();
  }, [request?.id, connectionId]);
  if (!request) return null;
  const target = request.target || "browser";
  const action = (name) => target === "browser" ? `/browser/upload-${name}` : `/input/files/${name}`;
  const body = { id: request.id, ...(target === "browser" ? {} : { target }) };
  const reusableSelection = retryableNativeSelection(retrySelection, request, platform, connectionId);
  const cancel = async () => {
    transfer.current?.abort();
    setRetrySelection(null);
    try {
      await api(action("cancel"), body);
      setHidden(request.id);
    } catch (error) {
      // Keep the request visible when the cancellation receipt is unknown.
      // The next render can retry the same cancellation instead of hiding a
      // server-side upload that may still own temporary files.
      setError(error.message || "取消上传未确认，请重试");
      onStatus("取消上传未确认，请重试");
    }
  };
  const select = async (files) => {
    if (!files.length) return;
    if (
      files.length > (request.multiple ? 100 : 1) ||
      files.some((file) => file.size > 2 * 1024 ** 3)
    ) {
      setError("每个文件不能超过 2 GB；多选最多 100 个文件。");
      return;
    }
    const controller = new AbortController();
    transfer.current = controller;
    setError("");
    try {
      for (let i = 0; i < files.length; i++) {
        const file = files[i];
        setProgress(`正在传递 ${i + 1}/${files.length}：${file.name}`);
        setPercent(0);
        await uploadFile(
          `/input/files/${target}/${request.id}?${new URLSearchParams({ name: file.name })}`,
          file,
          {
            signal: controller.signal,
            onProgress: (loaded, total) =>
              setPercent(
                total ? Math.min(100, Math.floor((loaded * 100) / total)) : 100,
              ),
          },
        );
      }
      setProgress("正在交给应用…");
      await api(action("finish"), body);
      onStatus("所选文件已交给应用，请在应用中确认上传结果");
    } catch (error) {
      if (!controller.signal.aborted) {
        setError(error.message);
        setProgress("");
        // A failed batch must not retain half of the selected files.
        await api(action("cancel"), body).catch(() => {});
        onStatus(`${error.message}；请重新点击上传按钮`);
      }
    }
  };
  const choose = async (previous = null) => {
    if (progress || getClientContext().connection_id !== connectionId) return;
    const controller = new AbortController();
    transfer.current = controller;
    const active = () => !controller.signal.aborted && getClientContext().connection_id === connectionId;
    setError("");
    setRetrySelection(null);
    setProgress("正在选择本机文件…");
    let selection = previous;
    try {
      if (!selection) {
        const picked = await native("chooseUploadFiles", { multiple: request.multiple });
        if (!active()) return;
        if (picked.canceled) { setProgress(""); await cancel(); return; }
        selection = {
          selection: picked.fileSelection, count: picked.count, connectionId,
          tabId: request.tabId, chooserId: request.chooserId, target,
          multiple: Boolean(request.multiple),
        };
      }
      setProgress("正在传递所选文件…");
      await native("uploadHostFiles", { target, id: request.id, selection: selection.selection });
      // The host consumes the token on success. Never retry it if only the
      // finish response is lost, or finish a canceled native transfer.
      selection = null;
      if (!active()) return;
      setProgress("正在交给应用…");
      await api(action("finish"), body);
      setHidden(request.id);
      onStatus("所选文件已交给应用，请在应用中确认上传结果");
    } catch (error) {
      if (!active()) return;
      setError(error.message);
      setProgress("");
      if (selection && platform === "windows" && request.chooserId && !/过期/.test(error.message))
        setRetrySelection({ ...selection, requestId: request.id });
      await api(action("cancel"), body).catch(() => {});
      onStatus(`${error.message}；请重新点击上传按钮`);
    }
  };
  return (
    <Modal
      title="上传本机文件"
      onClose={cancel}
      footer={<button onClick={cancel}>取消上传</button>}
    >
      <div className="modal-body browser-upload-body">
        <p>
          选择要上传的图片、视频或文档。仅传递所选文件，目标网页或应用负责处理附件。
        </p>
        <p className="field-help">支持的格式自动清理定位、时区等元数据。无法安全清理时，可在设置→通用中明确开启“允许未支持格式原样传递”；原样文件可能保留元数据。</p>
        {nativeAvailable() ? <>
          <button className="primary" disabled={Boolean(progress)} onClick={() => void choose()}>选择本机文件</button>
          {reusableSelection && (
            <button type="button" disabled={Boolean(progress)} onClick={() => void choose(reusableSelection)}>
              {reusableSelection.count ? `重试上传上次选择的 ${reusableSelection.count} 个文件` : "重试上次所选文件"}
            </button>
          )}
        </> : <label className="field">
          选择本机文件
          <input
            type="file"
            multiple={request.multiple}
            disabled={Boolean(progress)}
            onChange={(event) =>
              void select(Array.from(event.target.files || []))
            }
          />
        </label>}
        {progress && (
          <>
            <p role="status">
              {progress}{nativeAvailable() ? "" : ` · ${percent}%`}
            </p>
            <progress aria-label="文件传递进度" max="100" value={nativeAvailable() ? undefined : percent} />
          </>
        )}
        {error && <p role="alert">{error}</p>}
      </div>
    </Modal>
  );
}
