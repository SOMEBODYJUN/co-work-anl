import { useEffect, useRef, useState } from "react";
import { getClientContext, runtimeSocketURL } from "./client-context.mjs";
import { isWindowVisible, subscribeWindowVisibility } from "./window-visibility.js";

const SAMPLE_RATE = 48_000;

export function audioInputHeaderMatches(value) {
  return Boolean(value && typeof value === "object" &&
    value.format === "s16le" && value.sample_rate === SAMPLE_RATE &&
    value.channels === 1 && value.kind === "microphone");
}

export function pcm16(input, inputRate) {
  const outputLength = Math.max(1, Math.floor(input.length * SAMPLE_RATE / inputRate));
  const output = new Int16Array(outputLength);
  for (let i = 0; i < outputLength; i++) {
    const source = input[Math.min(input.length - 1, Math.floor(i * inputRate / SAMPLE_RATE))] || 0;
    output[i] = Math.max(-32768, Math.min(32767, Math.round(source * (source < 0 ? 32768 : 32767))));
  }
  return output.buffer;
}

export class AudioInput {
  constructor(onState, onError = () => {}) {
    this.onState = onState;
    this.onError = onError;
    this.generation = 0;
  }
  async start() {
    if (this.active || this.starting) return;
    if (!navigator.mediaDevices?.getUserMedia) {
      this.onState("unsupported"); this.onError("当前 Windows 窗口不支持麦克风输入"); return;
    }
    this.starting = true;
    const generation = ++this.generation;
    this.onState("requesting"); this.onError("");
    const connection = getClientContext().connection_id;
    const live = () => {
      if (generation !== this.generation) return false;
      if (connection === getClientContext().connection_id) return true;
      this.stop("环境已切换，麦克风已关闭");
      return false;
    };
    const timeout = (ms, message) => {
      clearTimeout(this.timer);
      this.timer = setTimeout(() => { if (live()) this.stop(message); }, ms);
    };
    timeout(30_000, "麦克风未能启动，请检查 Windows 麦克风权限后重试");
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: {
        channelCount: 1, sampleRate: SAMPLE_RATE, echoCancellation: true, noiseSuppression: true, autoGainControl: true,
      } });
      if (!live()) { stream.getTracks().forEach(track => track.stop()); return; }
      this.stream = stream;
      for (const track of stream.getTracks()) {
        track.onended = () => { if (live()) this.stop("麦克风已断开，请连接设备后重新开启"); };
      }
      timeout(12_000, "连接客机麦克风超时，请重新开启或更新环境组件");
      const context = new AudioContext({ sampleRate: SAMPLE_RATE, latencyHint: "interactive" });
      this.context = context;
      await context.resume();
      if (!live()) return;
      const socket = new WebSocket(runtimeSocketURL("/audio/input"));
      this.socket = socket;
      socket.binaryType = "arraybuffer";

      const source = context.createMediaStreamSource(stream);
      const processor = context.createScriptProcessor(4096, 1, 1);
      const silent = context.createGain(); silent.gain.value = 0;
      processor.onaudioprocess = event => {
        if (!live() || !this.active || socket.readyState !== WebSocket.OPEN) return;
        // Do not accumulate speech to replay later over a stalled connection.
        if (socket.bufferedAmount > SAMPLE_RATE * 2) {
          this.stop("麦克风传输中断，请恢复连接后重新开启");
          return;
        }
        socket.send(pcm16(event.inputBuffer.getChannelData(0), context.sampleRate));
      };
      source.connect(processor); processor.connect(silent); silent.connect(context.destination);
      socket.onmessage = event => {
        if (!live() || this.active) return;
        let header;
        try { header = JSON.parse(event.data); } catch {
          this.stop("客机麦克风返回格式无效");
          return;
        }
        if (!audioInputHeaderMatches(header)) {
          this.stop("客机麦克风格式不兼容，请更新环境组件");
          return;
        }
        clearTimeout(this.timer);
        this.starting = false;
        this.active = true;
        this.onState("active");
      };
      socket.onerror = () => {
        if (live()) this.stop("麦克风连接未能建立，请确认环境已启动且其他窗口未占用麦克风");
      };
      socket.onclose = () => {
        if (live()) this.stop(this.active ? "麦克风连接已断开，请重新开启" : "客机麦克风未就绪，请更新环境组件后重试");
      };
      this.source = source; this.processor = processor; this.silent = silent;
    } catch (error) {
      if (generation === this.generation) {
        this.stop();
        this.onState("error");
        this.onError(error?.name === "NotAllowedError" ? "麦克风权限未授予，请在 Windows 麦克风隐私设置中允许桌面应用访问后重试" : "麦克风未能启动，请检查 Windows 输入设备");
      }
    }
  }
  stop(reason = "") {
    this.generation++;
    clearTimeout(this.timer);
    this.starting = false; this.active = false;
    this.socket?.close(); this.socket = null;
    this.processor?.disconnect(); this.source?.disconnect(); this.silent?.disconnect();
    this.processor = this.source = this.silent = null;
    this.stream?.getTracks().forEach(track => { track.onended = null; track.stop(); });
    this.stream = null;
    this.context?.close().catch(() => {}); this.context = null;
    this.onState("idle"); if (reason) this.onError(reason);
  }
  close() { this.stop(); }
}

export function useAudioInput(enabled) {
  const [state, setState] = useState("idle");
  const [error, setError] = useState("");
  const input = useRef();
  useEffect(() => {
    const value = new AudioInput(setState, setError); input.current = value;
    const interrupted = () => {
      if (value.active || value.starting) value.stop("已离开工作台，麦克风已关闭");
    };
    // WebView loses DOM focus when the native IME activates. Only a real
    // host window deactivation or hidden window should stop dictation.
    // A minimized WebView can still report a visible document.
    const unsubscribe = subscribeWindowVisibility(() => { if (!isWindowVisible()) interrupted(); });
    window.addEventListener("cage-window-deactivated", interrupted);
    window.addEventListener("pagehide", interrupted);
    return () => {
      unsubscribe();
      window.removeEventListener("cage-window-deactivated", interrupted);
      window.removeEventListener("pagehide", interrupted);
      value.close();
      input.current = null;
    };
  }, []);
  useEffect(() => { if (!enabled) input.current?.stop(); }, [enabled]);
  const start = () => { if (enabled && isWindowVisible()) return input.current?.start(); };
  const stop = () => input.current?.stop();
  const toggle = () => input.current?.active || input.current?.starting ? stop() : start();
  return { enabled, state, error, active: state === "active", start, stop, toggle };
}
