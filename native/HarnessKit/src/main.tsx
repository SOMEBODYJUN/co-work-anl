// Modified for the Windows workstation edition. See NOTICE.md.
import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./lib/i18n";
import { consumeUrlToken } from "./lib/transport";

// Apply a `?token=` login param (printed by `hk serve`) before anything renders
// or fires a request.
consumeUrlToken();
if (!location.hash) location.hash = "#/extensions";

// biome-ignore lint/style/noNonNullAssertion: standard React entry — index.html guarantees a #root mount point.
ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
