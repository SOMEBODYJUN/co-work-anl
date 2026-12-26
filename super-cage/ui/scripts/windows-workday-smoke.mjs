// Run each scenario in a fresh Chromium context against the same built UI.
// Guest endpoints are controlled fixtures. No external account or device.
await import("./windows-home-smoke.mjs");
await import("./original-codex-smoke.mjs");
await import("./project-continue-smoke.mjs");
await import("./developer-workspace-smoke.mjs");
await import("./project-actions-smoke.mjs");
await import("./terminal-preview-smoke.mjs");
await import("./preview-input-smoke.mjs");
await import("./terminal-files-smoke.mjs");
await import("./terminal-suspend-smoke.mjs");
await import("./terminal-resume-smoke.mjs");
await import("./terminal-desktop-return-smoke.mjs");
await import("./browser-files-smoke.mjs");
await import("./desktop-downloads-smoke.mjs");
await import("./firefox-downloads-smoke.mjs");
await import("./microphone-smoke.mjs");
await import("./offline-quit-smoke.mjs");
