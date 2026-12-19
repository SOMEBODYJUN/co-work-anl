// A TCP connection can remain OPEN while the browser event stream has stopped
// delivering data. The named heartbeat lets the workbench distinguish that
// half-open state from a healthy stream without trusting readyState alone.
export const browserHeartbeatTimeout = 25_000;

export function browserStreamExpired(lastHeartbeat, now = Date.now(), timeout = browserHeartbeatTimeout) {
  return !Number.isFinite(lastHeartbeat) || now - lastHeartbeat >= timeout;
}
