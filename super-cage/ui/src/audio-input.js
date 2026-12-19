import { useEffect, useRef, useState } from "react";
import { runtimeSocketURL } from "./client-context.mjs";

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
    let stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: {
        channelCount: 1, sampleRate: SAMPLE_RATE, echoCancellation: true, noiseSuppression: true, autoGainControl: true,
      } });
      if (generation !== this.generation) { stream.getTracks().forEach(track => track.stop()); return; }
      const context = new AudioContext({ sampleRate: SAMPLE_RATE, latencyHint: "interactive" });
      this.stream = stream; this.context = context;
      await context.resume();
      const socket = new WebSocket(runtimeSocketURL("/audio/input"));
      this.socket = socket;
      socket.binaryType = "arraybuffer";
      let ready = false;
      let failure = "";
      const source = context.createMediaStreamSource(stream);
      const processor = context.createScriptProcessor(4096, 1, 1);
      const silent = context.createGain(); silent.gain.value = 0;
      processor.onaudioprocess = event => {
        if (generation !== this.generation || !ready || socket.readyState !== WebSocket.OPEN) return;
        socket.send(pcm16(event.inputBuffer.getChannelData(0), context.sampleRate));
      };
      source.connect(processor); processor.connect(silent); silent.connect(context.destination);
      socket.onopen = () => {
        if (generation !== this.generation) { socket.close(); return; }
      };
      socket.onmessage = event => {
        if (generation !== this.generation || ready) return;
        if (typeof event.data !== "string") {
          failure = "客机麦克风返回格式无效";
          socket.close();
          return;
        }
        let header;
        try { header = JSON.parse(event.data); } catch {
          failure = "客机麦克风返回格式无效";
          socket.close();
          return;
        }
        if (!audioInputHeaderMatches(header)) {
          failure = "客机麦克风格式不兼容";
          socket.close();
          return;
        }
        ready = true;
        this.active = true;
        this.onState("active");
      };
      socket.onerror = () => {
        if (generation === this.generation && !failure) failure = "麦克风连接未能建立";
      };
      socket.onclose = () => {
        if (generation === this.generation) this.stop(failure || "麦克风连接已断开");
      };
      this.source = source; this.processor = processor; this.silent = silent;
    } catch (error) {
      if (generation === this.generation) {
        this.stop();
        this.onState("error");
        this.onError(error?.name === "NotAllowedError" ? "麦克风权限未授予，请点击开启并允许本窗口使用麦克风" : "麦克风未能启动，请检查 Windows 输入设备");
      }
    } finally { if (generation === this.generation) this.starting = false; }
  }
  stop(reason = "") {
    this.generation++;
    this.starting = false; this.active = false;
    this.socket?.close(); this.socket = null;
    this.processor?.disconnect(); this.source?.disconnect(); this.silent?.disconnect();
    this.stream?.getTracks().forEach(track => track.stop()); this.stream = null;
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
    const hidden = () => { if (document.visibilityState === "hidden") value.stop("窗口已隐藏，麦克风已关闭"); };
    document.addEventListener("visibilitychange", hidden);
    return () => { document.removeEventListener("visibilitychange", hidden); value.close(); input.current = null; };
  }, []);
  useEffect(() => { if (!enabled) input.current?.stop(); }, [enabled]);
  return { enabled, state, error, active: state === "active", start: () => input.current?.start(), stop: () => input.current?.stop(), toggle: () => input.current?.active ? input.current.stop() : input.current?.start() };
}
