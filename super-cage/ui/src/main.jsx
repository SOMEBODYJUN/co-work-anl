import { shortcut, primaryModifier } from "./platform.mjs";
import React, { Suspense, lazy, useEffect, useRef, useState } from "react";
import { Group, Panel, Separator } from "react-resizable-panels";
import {
  Clock3,
  LoaderCircle,
  MapPin,
  MoreHorizontal,
  Power,
  RefreshCw,
  RotateCcw,
  Maximize2,
  Plus,
  TerminalSquare,
  X,
} from "lucide-react";
import { api, normalizeURL, native, nativeAvailable } from "./api";
import { clientKeyboard, clientStorageKey, getClientContext, isCloudWorkbench, isRemoteClient, runtimeURL, runtimeSocketURL } from "./client-context.mjs";
import { shareClipboard } from "./shared-clipboard.mjs";
import { Modal } from "./modal";
import {
  isPendingTerminal, loginTerminalKind, markPendingTab, pendingTerminalTab, renamePendingLayout, settlePendingTab,
} from "./terminal-pending.mjs";
import { keepSame, reuseItems, terminalListDue } from "./poll-state.mjs";
import { readTerminalFocus, terminalFocusAction, terminalFocusFor, writeTerminalFocus } from "./terminal-focus.mjs";
import { usePasswordVault } from "./password-vault";
import { validGuestChoice } from "./guest-system-picker";
import { AppearanceProvider } from "./appearance";
import { WorkspaceSidebar } from "./workspace-sidebar";
import { sidebarDrawer, useSidebarDrawer } from "./sidebar-drawer.mjs";
import { useCLISessions, sessionsChanged, SessionListView, useSessionSnapshot } from "./cli-sessions";
import { archiveCopy, codexMenuLabel, codexSessionAccountLabel, codexSessionAction, isCodexSession, isCodexTab, READONLY_REASONS } from "./session-provider.mjs";
import { CodexOpening, CodexTerminalActions, CodexTerminalDetail, codexOutputArrived } from "./codex-terminal-header";
import { NetworkStatusButton } from "./network-explanation";
import { ReceiptButton, useTerminalReceipts } from "./terminal-receipts";
import { TerminalMenu } from "./terminal-menu";
import { InitializationGate } from "./initialization";
import { CodexAccountsPanel, useCodexAccounts } from "./codex-accounts";
import { codexSurfaces, codexTerminalDetail, codexTerminalLabel } from "./codex-accounts-state.mjs";
import { useAgents, useHerdr, useMagpie, useOrca, useT3Code } from "./use-agents";
import { T3CodeHeader, isT3CodeDirectAvailable, isT3CodeTab } from "./t3code-panel";
import { MagpieHeader, isMagpieDirectAvailable, isMagpieTab } from "./magpie-panel";
import { OrcaPairModal } from "./orca-panel";
import { AccountProvider, AccountGate, useAccount } from "./account";
import { BrowserHeader, BrowserTabRail, TerminalHeader, ExpandSidebar, ExpandPane } from "./pane-headers";
import { browserAfterEvent, browserAfterPoll, browserFocusIsLogin, extendLoginReturns, loginReturnTerminal, pruneLoginReturns } from "./login-terminals.mjs";
import { browserHeartbeatTimeout, browserStreamExpired } from "./browser-stream.mjs";
import { BrowserDataHost, openBrowserData } from "./browser-data-launcher";
import { useDownloadNotifications, useDesktopFiles } from "./browser-downloads";
import { BrowserUploads } from "./browser-uploads";
import { AudioControls, useAudioOutput } from "./audio";
import { useAudioInput } from "./audio-input";
import { EnvironmentClock } from "./environment-clock";
import {
  readLocal,
  orderedTabs,
  focusTab,
  splitTab,
  projectName,
  projectTabContext,
  projectGroups,
  tabName,
} from "./workspace-state.mjs";
import { EnvironmentRestartContext, SafetyChecklistContext, SafetyMessage } from "./safety-message";
import { networkState, isGuestLocalURL, needsEnvironmentRestart, withLeaseClock } from "./safety-state.mjs";
import { needsProxySetup } from "./onboarding-state.mjs";
import { NetworkLatency } from "./network-latency";
import { WorkbenchHome } from "./workbench-home";
import { BrandMark } from "./brand";
import { Drawing } from "./drawings";
import { useWindowVisibility } from "./window-visibility";
import { statusPollDelay } from "./idle-poll.mjs";
import { AppUpdateButton, useAppUpdates } from "./app-updates";
import "./appearance.css";
import { previewLink, previewTerminal, rememberPreview, forgetClosedPreviews } from "./terminal-preview.mjs";
import { stopAndExit } from "./quit";
import { guestCapability } from "./guest-capabilities.mjs";
import { DesktopSurfaceSwitcher, DesktopWorkspace } from "./desktop-workspace";
import { DeveloperToolbar } from "./developer-toolbar";

// Rarely used or heavy views load on first use (audit UI-3): the terminal
// and remote display (xterm, noVNC) once the home has painted, the others
// when opened.
// A loader keeps its module once it has arrived, so a view whose code is
// already here renders in the same pass, as an eager import did, instead of
// suspending for a tick (a synchronous thenable resolves React.lazy at once).
const loader = (importer) => {
  let module = null, pending = null;
  const load = () => pending ||= importer().then((value) => (module = value), (error) => { pending = null; throw error; });
  load.loaded = () => module;
  return load;
};
const lazyNamed = (load, name) => lazy(() => load.loaded()
  ? { then: (resolve) => resolve({ default: load.loaded()[name] }) }
  : load().then((module) => ({ default: module[name] })));
const loadViews = loader(() => import("./views"));
const TerminalView = lazyNamed(loadViews, "TerminalView");
const RemoteView = lazyNamed(loadViews, "RemoteView");
const TerminalPending = lazyNamed(loadViews, "TerminalPending");
const SettingsPanel = lazyNamed(loader(() => import("./settings")), "SettingsPanel");
const TailscalePanel = lazyNamed(loader(() => import("./tailscale")), "TailscalePanel");
const MacOSAppWindow = lazyNamed(loader(() => import("./macos-claude-window")), "MacOSAppWindow");
const loadChatGPTDesktop = loader(() => import("./chatgpt-desktop"));
const ChatGPTDesktop = lazyNamed(loadChatGPTDesktop, "ChatGPTDesktop");
const loadFirefox = loader(() => import("./firefox"));
const Firefox = lazyNamed(loadFirefox, "Firefox");
const BrowserSettingsPage = lazyNamed(loader(() => import("./browser-settings")), "BrowserSettingsPage");
const ProjectDialog = lazyNamed(loader(() => import("./project-dialog")), "ProjectDialog");
const SafetyPanel = lazyNamed(loader(() => import("./safety")), "SafetyPanel");

const CodexSessionPane = lazyNamed(loader(() => import("./codex-session-pane")), "CodexSessionPane");
// Fetch the terminal and display code while the workbench is idle, so opening
// one does not wait for it.
const preloadViews = () => {
  const start = () => {
    void loadViews().catch(() => {});
    if (nativeAvailable() && !isCloudWorkbench()) void Promise.allSettled([loadChatGPTDesktop(), loadFirefox()]);
  };
  if (typeof requestIdleCallback === "function") requestIdleCallback(start, { timeout: 2000 });
  else setTimeout(start, 300);
};
const quiet = <div className="client-loading" role="status">正在载入…</div>;
// The read-only pane of a Codex session is a management page "session:<id>":
// opening anything else closes it, as for the other pages.
const sessionPanePrefix = "session:";

function App() {
  const { account } = useAccount();
  const focusKey = clientStorageKey("cage-terminal-focus");
  const [savedTerminalFocus] = useState(() => readTerminalFocus(focusKey));
  const terminalFocus = useRef(savedTerminalFocus);
  const recoveryAttempt = useRef(null);
  const [terminalRecoveryNotice, setTerminalRecoveryNotice] = useState("");
  const [, refreshClientPreferences] = useState(0);
  useEffect(() => {
    const refresh = () => refreshClientPreferences((value) => value + 1);
    window.addEventListener("cage-client-preferences", refresh);
    return () => window.removeEventListener("cage-client-preferences", refresh);
  }, []);
  const [managementPage, setManagementPage] = useState(() => savedTerminalFocus?.pane ? sessionPanePrefix + savedTerminalFocus.pane : "");
  const [tailnetLogin, setTailnetLogin] = useState(null);
  const [desktopOpen, setDesktopOpen] = useState(false);
  const [originalDesktop, setOriginalDesktop] = useState(false);
  const [cageToolsHome, setCageToolsHome] = useState(() => {
    try { return sessionStorage.getItem(clientStorageKey("cage-home-mode")) === "tools"; }
    catch { return false; }
  });
  // Keep a visited desktop mounted across ordinary workbench navigation. The
  // display session already has a warm retention path, and keeping the React
  // owner alive prevents Firefox/ChatGPT from rebuilding their toolbar and
  // losing local focus state every time the user returns to a terminal.
  const [desktopMounted, setDesktopMounted] = useState(false);
  const [desktopApp, setDesktopApp] = useState("chatgpt");
  const [preferredDesktopSplit, setDesktopSplit] = useState(() => readLocal(clientStorageKey("cage-desktop-split"), false) === true);
  const desktopSplit = !originalDesktop && preferredDesktopSplit;
  const [desktopTerminal, setDesktopTerminal] = useState("");
  const [desktopTerminalFocused, setDesktopTerminalFocused] = useState(false);
  const projectDockKey = clientStorageKey("cage-project-docks");
  const projectDocks = useRef(null);
  if (!projectDocks.current) projectDocks.current = new Map(Object.entries(readLocal(projectDockKey, {})));
  const [continuingWork, setContinuingWork] = useState(null);
  const continueRequest = useRef(null);
  const dockDivider = useRef(null);
  const dockResizeFocus = useRef(null);
  useEffect(() => {
    // The panel library focuses the handle in document capture. Preserve
    // the actual input in window capture, before that focus change occurs.
    const start = event => {
      if (event.target !== dockDivider.current || event.button || !event.isPrimary) return;
      const input = document.activeElement;
      dockResizeFocus.current = { pointer: event.pointerId, input: input?.closest(".remote-view, .terminal-view") ? input : null };
    };
    const release = event => {
      const saved = dockResizeFocus.current;
      if (!saved || saved.pointer !== event.pointerId) return;
      dockResizeFocus.current = null;
      requestAnimationFrame(() => {
        if (saved.input?.isConnected && !saved.input.closest("[hidden], .concealed") &&
          (document.activeElement === dockDivider.current || document.activeElement === document.body)) saved.input.focus();
      });
    };
    const cancel = () => { dockResizeFocus.current = null; };
    window.addEventListener("pointerdown", start, true);
    window.addEventListener("pointerup", release);
    window.addEventListener("pointercancel", cancel);
    window.addEventListener("blur", cancel);
    return () => {
      window.removeEventListener("pointerdown", start, true);
      window.removeEventListener("pointerup", release);
      window.removeEventListener("pointercancel", cancel);
      window.removeEventListener("blur", cancel);
    };
  }, []);
  const chatgptRemote = useRef(null);
  const firefoxRemote = useRef(null);
  const desktopRemote = desktopApp === "firefox" ? firefoxRemote : chatgptRemote;
  const desktopFocusRevision = useRef(0);
  const [firefoxLogin, setFirefoxLogin] = useState({ terminal: "", retry: false });
  const pendingDeviceLogin = useRef(null);
  const [browserStreamEpoch, setBrowserStreamEpoch] = useState(0);
  const browserStreamGeneration = useRef(0);
  const [terminalChoice, setTerminalChoice] = useState(null);
  const [openingSession, setOpeningSession] = useState("");
  const [sessionOpenError, setSessionOpenError] = useState(null);
  const sessionOpenRequest = useRef(null);
  useEffect(() => () => {
    const request = sessionOpenRequest.current;
    sessionOpenRequest.current = null;
    request?.controller.abort();
  }, []);
  const terminalTrigger = useRef(null);
  const homeTerminalTrigger = useRef(null);
  const appUpdates = useAppUpdates();
  useEffect(preloadViews, []);
  const [recoveringEditor, setRecoveringEditor] = useState(false);
  const windowVisible = useWindowVisibility();
  const windowVisibleRef = useRef(windowVisible);
  windowVisibleRef.current = windowVisible;
  const [serverStatus, setStatus] = useState(null),
    [settings, setSettings] = useState(null),
    [proxy, setProxy] = useState(null),
    [tabs, setTabs] = useState([]),
    [layout, setLayout] = useState(() => ({ active: savedTerminalFocus?.terminal ? "terminal:" + savedTerminalFocus.terminal : localStorage.getItem(clientStorageKey("cage-active")) || "" })),
    [browser, setBrowser] = useState({ tabs: [] }),
    [browserSettingsRevision, setBrowserSettingsRevision] = useState(0),
    [settingsOpen, setSettingsOpen] = useState(false),
    [guestSystem, setGuestSystem] = useState(undefined),
    [startRequest, setStartRequest] = useState(null),
    [settingsSection, setSettingsSection] = useState("keyboard"),
    [home, setHome] = useState(true),
    [sidebarCollapsed, setSidebarCollapsed] = useState(
      sidebarDrawer() || readLocal(clientStorageKey("cage-sidebar-collapsed"), false),
    ),
    [browserTabLayout, setBrowserTabLayout] = useState(
      readLocal(clientStorageKey("cage-browser-tab-layout"), "horizontal"),
    ),
    [selectedProject, setSelectedProject] = useState(() => {
      const saved = readLocal(clientStorageKey("cage-project"), "");
      return typeof saved === "string" ? saved : "";
    }),
    [savedTabs, setSavedTabs] = useState(readLocal(clientStorageKey("cage-tab-layout"), {})),
    [privateTabMetadata, setPrivateTabMetadata] = useState({}),
    [projectDialog, setProjectDialog] = useState(null),
    [rename, setRename] = useState(null),
    [toast, setToast] = useState(""),
    [toastAction, setToastAction] = useState(null),
    [localTerminal, setLocalTerminal] = useState(null),
    [, setLocalTerminalShown] = useState(0),
    [projectRefreshing, setProjectRefreshing] = useState(false),
    [fatal, setFatal] = useState(""),
    [connectionError, setConnectionError] = useState(""),
    [browserError, setBrowserError] = useState(""),
    [dialog, setDialog] = useState(null),
    [transfer, setTransfer] = useState(null),
    [details, setDetails] = useState(false),
    [safetyOpen, setSafetyOpen] = useState(false),
    [quitting, setQuitting] = useState(null);
  // Keep feedback continuous until polling observes the accepted start job.
  const clientStatus = serverStatus && { ...serverStatus, keyboard: clientKeyboard(serverStatus.keyboard) };
  const status = clientStatus && startRequest
    ? { ...clientStatus, job: { running: true, kind: "start", message: "正在启动 Codex Cage 环境…" } }
    : clientStatus;
  const system = status?.guest_system || account?.guest_system || guestSystem?.guest_system ||
    (status && !status.guest_system_error ? "debian-13" : undefined);
  const debianDesktop = system === "debian-13" && !status?.guest_system_error;
  const pairedDesktop = debianDesktop && nativeAvailable() && !isCloudWorkbench();
  const windowsDesktopHome = pairedDesktop && !isRemoteClient() && getClientContext().client_platform === "windows";
  useEffect(() => {
    if (!debianDesktop || (desktopApp === "firefox" && !pairedDesktop)) {
      setDesktopOpen(false);
      setDesktopMounted(false);
      setOriginalDesktop(false);
    }
  }, [debianDesktop, pairedDesktop, desktopApp]);
  // Codex surfaces follow presence (choice C); unknown shows them as before.
  const codexUI = codexSurfaces(status, system, getClientContext());
  const codexProfiles = useCodexAccounts(codexUI.accounts);
  const macGuest = system === "macos";
  const nativeGuestLabel = {macos: "macOS", "windows-11": "Windows", "windows-remote": "Windows 云端"}[system];
  const { active } = layout;
  const setActive = id => setLayout(previous => focusTab(previous, id));
  const browserActivationEpoch = useRef(0);
  const browserActivationPending = useRef(null);
  const browserActivationChain = useRef(Promise.resolve());
  const acceptBrowserActive = id => {
    const pending = browserActivationPending.current;
    if (pending && id && id !== pending.id) return false;
    if (pending && id === pending.id) browserActivationPending.current = null;
    if (id) setActive(id);
    return true;
  };
  const rememberTerminalFocus = (value, { keepForReload = false } = {}) => {
    const request = sessionOpenRequest.current;
    if (request?.recovery) request.controller.abort();
    terminalFocus.current = value;
    if (!keepForReload) writeTerminalFocus(focusKey, value);
    setTerminalRecoveryNotice("");
  };
  // A browser open can arrive three times: HTTP, the event stream, and
  // fallback polling. Leaving the browser cancels activation on all three.
  const dismissBrowser = () => {
    browserDismissed.current = true;
    browserActivationPending.current = null;
    browserActivationEpoch.current++;
  };
  const goHome = () => {
    desktopFocusRevision.current++;
    // Home may already be visible while a list/start request is pending.
    // Clear the intent now even when React has no other state to change.
    continueRequest.current = null;
    setContinuingWork(null);
    dismissBrowser();
    rememberTerminalFocus(null);
    setHome(true);
  };
  const workspaceBox = useRef(null);
  const [dropSide, setDropSide] = useState(null);
  const terminalControls = useRef(new Map());
  // One session object per tab object, so an unchanged tab passes the same props.
  const terminalSessions = useRef(new WeakMap());
  const terminalSession = (tab) => {
    let session = terminalSessions.current.get(tab);
    if (!session) terminalSessions.current.set(tab, session = { ...tab, id: tab.sessionId, ...(isCodexTab(tab) && { cli_session_id: undefined }) });
    return session;
  };
  const remote = useRef(),
    activeRef = useRef(active),
    lastBrowserTab = useRef(""),
    readyRef = useRef(false),
    browserIds = useRef(new Set()),
    initialized = useRef(false),
    browserStreamReady = useRef(false),
    browserStreamClosed = useRef(false),
    browserSnapshot = useRef({ tabs: [] }),
    refreshStatus = useRef(null),
    launchAcknowledged = useRef(false),
    lastJob = useRef(""),
    quitAfterStop = useRef(null);
  activeRef.current = active;
  readyRef.current = Boolean(status?.ready);
  const storageRecovery = status?.storage_recovery?.required;
  const browserAvailable = guestCapability(status, "browser");
  const projectsAvailable = guestCapability(status, "projects");
  const editorAvailable = guestCapability(status, "editor");
  const clipboardAvailable = guestCapability(status, "clipboard");
  const desktopAvailable = guestCapability(status, "desktop");
  const current = tabs.find((t) => t.id === active),
    terminal = !desktopOpen && current?.kind === "terminal",
    busy = Boolean(status?.job?.running),
    showHome = storageRecovery || !desktopOpen && (home || !status?.vm_running || !current);
  const originalHome = windowsDesktopHome && showHome && !cageToolsHome && !managementPage;
  const originalWindow = originalDesktop && desktopOpen;
  // Home, Settings and account management can hide a terminal without
  // changing its tab ID. Leaving it cancels only the pending focus change.
  const focusedLoginTerminal = desktopOpen
    ? desktopTerminalFocused && tabs.some(tab => tab.id === desktopTerminal && tab.kind === "terminal") ? desktopTerminal : ""
    : terminal ? active : "";
  const deviceLoginOrigin = status?.ready && !showHome && !settingsOpen && !managementPage ? focusedLoginTerminal : "";
  React.useLayoutEffect(() => () => { pendingDeviceLogin.current = null; }, [deviceLoginOrigin]);
  const firefoxReturn = firefoxLogin.terminal && tabs.find(tab => tab.id === firefoxLogin.terminal && tab.kind === "terminal");
  // An optional client's install, update or removal reports progress too (phase "agent"): it is no environment install.
  const setupProgress = status?.job?.setup_progress && status.job.setup_progress.phase !== "agent" && (busy || status.job.error);
  const sessionList = useCLISessions(Boolean(status && !busy && !storageRecovery && guestCapability(status, "terminal")), windowVisible, "codex");
  const sessionCapabilities = useSessionSnapshot(sessionList, (list) => list.capabilities);
  const sessionsHeld = useSessionSnapshot(sessionList, (list) => list.held);
  const sessionPane = managementPage.startsWith(sessionPanePrefix) ? managementPage.slice(sessionPanePrefix.length) : "";
  const isAccountsPage = managementPage === "codex-accounts";
  const agentCatalog = useAgents({ vmRunning: Boolean(status?.vm_running), ready: Boolean(status?.ready), job: status?.job });
  const t3code = useT3Code({ enabled: false, vmRunning: Boolean(status?.vm_running), ready: Boolean(status?.ready), job: status?.job });
  const magpie = useMagpie({ enabled: false, vmRunning: Boolean(status?.vm_running), ready: Boolean(status?.ready), job: status?.job });
  const herdr = useHerdr({ enabled: false, vmRunning: Boolean(status?.vm_running), ready: Boolean(status?.ready), job: status?.job });
  const orca = useOrca({ enabled: false, vmRunning: Boolean(status?.vm_running), ready: Boolean(status?.ready), job: status?.job });
  const [orcaPairOpen, setOrcaPairOpen] = useState(false);
  const [t3codeShowBrowserBar, setT3codeShowBrowserBar] = useState(false);
  const [magpieShowBrowserBar, setMagpieShowBrowserBar] = useState(false);
  const browserHeaderRefs = useRef(new Map());
  const t3codeFocusFrame = useRef(0);
  const magpieFocusFrame = useRef(0);
  useEffect(() => () => {
    cancelAnimationFrame(t3codeFocusFrame.current);
    cancelAnimationFrame(magpieFocusFrame.current);
  }, []);
  const toggleT3CodeBrowserBar = (tabId, showBrowserBar) => {
    setT3codeShowBrowserBar(showBrowserBar);
    cancelAnimationFrame(t3codeFocusFrame.current);
    t3codeFocusFrame.current = requestAnimationFrame(() => {
      const container =
        browserHeaderRefs.current.get(tabId) ||
        [...document.querySelectorAll("[data-browser-tab]")].find(
          (node) => node.dataset.browserTab === tabId,
        );
      if (!container) return;
      const target = showBrowserBar
        ? (container.querySelector(".browser-more-trigger") ||
           container.querySelector(".address-bar input") ||
           container.querySelector("button:not(:disabled)"))
        : (container.querySelector('[data-t3code-chrome-toggle="true"]') ||
           container.querySelector("button:not(:disabled)"));
      target?.focus();
    });
  };
  const toggleMagpieBrowserBar = (tabId, showBrowserBar) => {
    setMagpieShowBrowserBar(showBrowserBar);
    cancelAnimationFrame(magpieFocusFrame.current);
    magpieFocusFrame.current = requestAnimationFrame(() => {
      const container =
        browserHeaderRefs.current.get(tabId) ||
        [...document.querySelectorAll("[data-browser-tab]")].find(
          (node) => node.dataset.browserTab === tabId,
        );
      if (!container) return;
      const target = showBrowserBar
        ? (container.querySelector(".browser-more-trigger") ||
           container.querySelector(".address-bar input") ||
           container.querySelector("button:not(:disabled)"))
        : (container.querySelector('[data-magpie-chrome-toggle="true"]') ||
           container.querySelector("button:not(:disabled)"));
      target?.focus();
    });
  };
  const allAgentOAuthDomains = React.useMemo(() => {
    const out = [];
    for (const entry of agentCatalog.agents) {
      for (const domain of entry.spec?.auth?.oauth_domains || []) out.push(domain);
    }
    return [...new Set(out)];
  }, [agentCatalog.agents]);
  const totalReadyAccounts = (codexProfiles.accounts || []).filter(account => account.status === "ready" || account.ready).length;
  // A touch tablet held upright has the sidebar as a drawer (sidebar-drawer.mjs).
  useSidebarDrawer(sidebarCollapsed, setSidebarCollapsed, clientStorageKey("cage-sidebar-collapsed"), [layout.active, managementPage, showHome, desktopOpen, desktopApp, settingsOpen]);
  useEffect(() => {
    if (storageRecovery) {
      setDesktopOpen(false);
      setDesktopMounted(false);
      setHome(true);
      setStartRequest(null);
    }
  }, [storageRecovery]);
  const other = tabs.find(tab => tab.id === layout.other);
  const split = Boolean(other && current && !showHome && !desktopOpen);
  const panes = !split ? [current].filter(Boolean)
    : layout.side === "left" ? [current, other] : [other, current];
  const webPanes = panes.filter(tab => tab.kind !== "terminal");
  const browserShown = !managementPage && !settingsOpen && !storageRecovery && !desktopOpen && !showHome && webPanes.length > 0;
  const passwordVault = usePasswordVault(Boolean(status?.ready && !macGuest && browserAvailable), browser.active, browserShown);
  const dualBrowser = split && webPanes.length === 2;
  const leftId = dualBrowser ? panes[0].id : "";
  const rightId = dualBrowser ? panes[1].id : "";
  const nativeSplit = browser.split;
  const splitReady = dualBrowser
    ? nativeSplit?.left === leftId && nativeSplit?.right === rightId
    : !nativeSplit;
  const liveBrowser = webPanes.find(tab => tab.id === browser.active) || webPanes[0];
  const liveBrowserVisible = !managementPage && !desktopOpen && !showHome && status?.ready &&
    liveBrowser && splitReady && (!split || browser.active === liveBrowser.id);
  const viewBeforeBrowser = useRef(null);
  const browserDismissed = useRef(false);
  const browserVisible = !desktopOpen && !showHome && webPanes.length > 0;
  const browserWasVisible = useRef(false);
  useEffect(() => {
    // Preserve the return destination until the last tab's removal is handled,
    // including removals received through events or fallback polling. The
    // same event may already have selected Firefox or ChatGPT instead.
    if (browserWasVisible.current && !desktopOpen && !tabs.some(tab => tab.kind !== "terminal")) closeBrowser();
    else if (!browserVisible) viewBeforeBrowser.current = {
      layout, home: showHome, desktopOpen, selectedProject,
    };
    browserWasVisible.current = browserVisible;
  }, [browserVisible, layout, showHome, desktopOpen, selectedProject, tabs]);
  const closeBrowser = () => {
    const previous = viewBeforeBrowser.current;
    dismissBrowser();
    const available = id => tabs.some(tab => tab.id === id);
    const restored = previous?.layout;
    const id = [restored?.active, restored?.other].find(available);
    setLayout(id ? { ...restored, active: id,
      other: restored.other !== id && available(restored.other) ? restored.other : undefined,
    } : { active });
    rememberTerminalFocus(previous?.home || previous?.desktopOpen ? null : terminalFocusFor(tabs.find(tab => tab.id === id)));
    setHome(Boolean(previous?.home || !previous?.desktopOpen && !id));
    setDesktopOpen(Boolean(previous?.desktopOpen));
    if (previous?.selectedProject) setSelectedProject(previous.selectedProject);
  };
  const splitQueue = useRef(Promise.resolve());
  const requestedSplit = useRef(false);
  const nativeSplitRef = useRef(null);
  nativeSplitRef.current = nativeSplit;
  useEffect(() => {
    if (!status?.ready || !browserAvailable) { requestedSplit.current = false; return; }
    if (!leftId && !requestedSplit.current && !nativeSplitRef.current) return;
    requestedSplit.current = Boolean(leftId);
    let cancelled = false;
    const apply = async () => {
      if (cancelled) return;
      const id = activeRef.current;
      try {
        const result = await api("/browser/split", { left: leftId, right: rightId,
          id: leftId ? (id === rightId ? rightId : leftId) : id });
        if (!cancelled) setBrowser(previous => ({ ...previous, split: result.split }));
      } catch {
        if (!cancelled) {
          setToast(tabs.some(tab => [leftId, rightId].includes(tab.id) && tab.incognito)
            ? "无痕标签可与终端分屏；两个网页分屏目前仅支持普通标签。"
            : "无法调整浏览器分屏。请确认环境组件已更新，两个网页属于同一浏览器配置，且客机 Chromium 为 155 或更高版本。");
          setLayout(previous => ({ active: previous.active }));
        }
      }
    };
    splitQueue.current = splitQueue.current.then(apply);
    return () => { cancelled = true; };
  }, [leftId, rightId, status?.ready, browserAvailable, Boolean(!leftId && nativeSplit)]);
  const layoutRef = useRef(layout);
  layoutRef.current = layout;
  useEffect(() => {
    if (!layout.other) return;
    if (!status?.vm_running || !other || !current) {
      const survivor = current || other;
      setLayout({ active: survivor?.id || "" });
      if (!current && survivor && survivor.kind !== "terminal" && status?.ready) {
        api("/browser/activate", { id: survivor.id }).catch(error => setToast(error.message));
      }
    }
  }, [layout, other, current, status?.vm_running, status?.ready]);
  const paneSide = id => !split ? "" : id === active ? layout.side :
    layout.side === "left" ? "right" : "left";
  const running = Boolean(status?.vm_running);
  const mixedBrowserId = split && !dualBrowser ? webPanes[0]?.id : null;
  useEffect(() => {
    if (status?.ready && mixedBrowserId && mixedBrowserId !== browser.active)
      api("/browser/activate", { id: mixedBrowserId }).catch(error => setToast(error.message));
  }, [mixedBrowserId, status?.ready, browser.active]);
  const finishedCodexLogins = tabs.filter((tab) => tab.terminalKind === "codex-login" && tab.closed).map((tab) => tab.id).sort().join(",");
  useEffect(() => {
    if (finishedCodexLogins) codexProfiles.load();
  }, [finishedCodexLogins, codexProfiles.load]);
  const finishedAgentLogins = tabs.filter((tab) => tab.terminalKind === "agent-login" && tab.closed).map((tab) => tab.id).sort().join(",");
  useEffect(() => {
    if (finishedAgentLogins) {
      void agentCatalog.refresh(false);
    }
  }, [finishedAgentLogins, agentCatalog.refresh]);
  const audio = useAudioOutput(running && guestCapability(status, "audio") && !storageRecovery && !status?.environment_update_required && !connectionError);
  const microphone = useAudioInput(running && system === "debian-13" && getClientContext().client_platform === "windows" && guestCapability(status, "audio") && !storageRecovery && !status?.environment_update_required && !connectionError);
  useEffect(() => {
    if (audio.error) setToast(audio.error);
    if (microphone.error) setToast(microphone.error);
  }, [audio.error, microphone.error]);
  const previewKey = clientStorageKey("cage-preview-sources");
  const [previewLinks, setPreviewLinks] = useState(() => {
    const links = readLocal(previewKey, {});
    return links && typeof links === "object" && !Array.isArray(links) ? links : {};
  });
  const receipts = useTerminalReceipts(tabs);
  const previousPreviewTabs = useRef(tabs);
  useEffect(() => {
    const previous = previousPreviewTabs.current;
    previousPreviewTabs.current = tabs;
    setPreviewLinks(links => forgetClosedPreviews(links, previous, tabs));
  }, [tabs]);
  useEffect(() => {
    try { localStorage.setItem(previewKey, JSON.stringify(previewLinks)); } catch { /* Keep this window usable. */ }
  }, [previewKey, previewLinks]);
  const sourceOf = tab => previewTerminal(tab, previewLinks, tabs);
  const groups = projectGroups(status);
  const projects = groups.map(group => group.workspace);
  const selectedWorkspace = groups.some(group => group.workspace === selectedProject || group.folders.includes(selectedProject))
    ? selectedProject : status?.workspace;
  const workspace = groups.find(group => group.folders.includes(selectedWorkspace))?.workspace || selectedWorkspace;
  const contentWorkspace = !showHome && !desktopOpen
    ? ((current?.kind === "editor" || terminal ? current.workspace : sourceOf(current)?.workspace) || workspace)
    : workspace;
  const projectPaths = groups.find(group => group.workspace === contentWorkspace || group.folders.includes(contentWorkspace))?.folders || [contentWorkspace];
  const projectTerminals = tabs.filter(tab => tab.kind === "terminal" && projectPaths.includes(tab.workspace));
  const dockTab = desktopOpen && projectTerminals.find(tab => tab.id === desktopTerminal);
  const dockOpen = Boolean(pairedDesktop && dockTab && running && !storageRecovery && !originalWindow);
  const rememberProjectDock = (tab, visible) => {
    if (!workspace || !tab) return;
    // A temporary authorization pane is not the project's working terminal.
    const temporary = tab.pending || tab.terminalKind?.endsWith("-login");
    if (visible && temporary) return;
    const previous = projectDocks.current.get(workspace);
    const id = temporary ? previous?.id : tab.id;
    if (!id || (previous?.id === id && previous.visible === visible)) return;
    projectDocks.current.set(workspace, { id, visible });
    try { localStorage.setItem(projectDockKey, JSON.stringify(Object.fromEntries(projectDocks.current))); }
    catch { /* This window still remembers its panels. */ }
  };
  const saveVisibleDock = React.useEffectEvent(() => {
    if (dockOpen) rememberProjectDock(dockTab, true);
  });
  React.useLayoutEffect(() => { saveVisibleDock(); }, [dockOpen, dockTab, workspace]);
  const recalledProjectDock = (path, visibleOnly = false) => {
    const group = groups.find(item => item.workspace === path || item.folders.includes(path));
    const record = projectDocks.current.get(group?.workspace || path);
    if (!record?.id || (visibleOnly && !record.visible)) return undefined;
    const folders = group?.folders || [path];
    return tabs.find(tab => tab.kind === "terminal" && tab.id === record.id &&
      !tab.terminalKind?.endsWith("-login") && folders.includes(tab.workspace));
  };
  const setupProxy = !nativeGuestLabel && needsProxySetup(settings, status, proxy);
  const continueContext = useRef(null);
  continueContext.current = { ready: running && status?.ready && !busy && !connectionError && !storageRecovery && !status?.environment_update_required,
    atHome: showHome && !desktopOpen && !settingsOpen && !managementPage && !projectDialog && !dialog && !rename && !transfer && !details && !safetyOpen,
    workspace };
  const network = connectionError
    ? { mode: "unknown", label: "外网状态待确认" }
    : networkState(status);
  const runtimeLabel = connectionError
    ? "连接中断"
    : busy
      ? network.mode === "checking" || status?.job?.kind === "safety"
        ? "检查中"
        : status?.job?.kind === "stop"
          ? "停止中"
          : running
            ? "应用中"
            : "启动中"
      : status?.ready
        ? network.mode === "open"
          ? "运行中"
          : "离线可用"
        : running
          ? status?.environment_update_required ? "环境待更新" : "浏览器待恢复"
          : "已停止";
  const notify = (text) => setToast(text);
  // A Linux environment keeps what it learned about project files for a while.
  const projectFilesCached = settings?.project_file_cache === true &&
    !/^(windows|macos)/.test(account?.guest_system || status?.guest_system || "");
  const refreshProjectFiles = async () => {
    setProjectRefreshing(true);
    try {
      await api("/projects/refresh", {});
      setToast("项目文件已刷新");
    } catch (error) {
      setToast(error.message);
    } finally {
      setProjectRefreshing(false);
    }
  };
  const clipboardConnection = getClientContext().connection_id;
  const clipboardRef = useRef(null);
  useEffect(() => {
    if (!status?.ready || !clipboardAvailable || !nativeAvailable()) return;
    const clipboard = shareClipboard({
      connect: () => new WebSocket(runtimeSocketURL("/clipboard")), native,
      visible: windowVisibleRef.current,
      onStatus: setToast,
      setActive: active => { window.cageSharedClipboardActive = active; },
    });
    clipboardRef.current = clipboard;
    window.cageSyncClipboard = () => clipboard.sync();
    return () => { clipboardRef.current = null; clipboard.dispose(); delete window.cageSyncClipboard; };
  }, [status?.ready, clipboardAvailable, clipboardConnection]);
  useEffect(() => {
    clipboardRef.current?.setVisible?.(windowVisible);
  }, [windowVisible]);
  const desktopFiles = useDesktopFiles(Boolean(status?.ready && desktopAvailable), notify, desktopOpen && desktopApp !== "firefox" && !settingsOpen && !managementPage && !storageRecovery && windowVisible, windowVisible);
  const chatgptDirectoryOpen = desktopOpen && desktopApp === "chatgpt" && desktopFiles.uploads.some((request) => request.directory);
  const downloads = [...(browser.downloads || []), ...desktopFiles.downloads];
  // A native Save As dialog is a user-visible focus change. Keep completed
  // downloads queued while the user is in Firefox, ChatGPT, a terminal,
  // settings, or a hidden Cage window, then prompt on return to a browser pane.
  const canPromptDownload = browserShown && current?.kind !== "terminal" && windowVisible;
  useDownloadNotifications(downloads, notify, Boolean(browser.uploads?.length || desktopFiles.uploads.length), canPromptDownload);
  const refreshSettings = async () => {
    const results = await Promise.allSettled([api("/settings"), api("/proxy")]);
    if (results[0].status === "fulfilled") setSettings(results[0].value);
    else notify(results[0].reason.message);
    if (results[1].status === "fulfilled") setProxy(results[1].value);
    else setProxy(null);
  };
  const confirm = (options) =>
    new Promise((resolve) => setDialog({ ...options, resolve }));
  const openSettings = (section = "keyboard") => {
    setSafetyOpen(false);
    setSettingsSection(section);
    setSettingsOpen(true);
  };
  const showDesktop = (app, retryLogin, returnTerminal = pendingDeviceLogin.current?.id, handoff = false) => {
    if (!debianDesktop || (app === "firefox" && !pairedDesktop)) return;
    if (!desktopOpen) {
      // Carry the editor/preview's project into Cage's desktop tools. The
      // official application still owns its independent project chooser.
      if (contentWorkspace) setSelectedProject(contentWorkspace);
      const previousDock = projectTerminals.find(tab => tab.id === desktopTerminal);
      if (!previousDock || previousDock.terminalKind?.endsWith("-login")) {
        setDesktopTerminal(recalledProjectDock(contentWorkspace, true)?.id || "");
      }
    }
    if (app === "firefox" || app === "chatgpt") {
      setDesktopTerminalFocused(false);
      // The login hint can arrive before the initial terminal list or during
      // session recovery. Drop the old focus without closing the terminal.
      desktopFocusRevision.current++;
      // A pending browser action may also send a focus event or appear in a
      // poll before its HTTP reply. Explicit browser opens clear this flag.
      dismissBrowser();
      // Looking up material in a desktop app suspends live recovery without
      // losing our return point. A login handoff must clear it permanently.
      rememberTerminalFocus(null, { keepForReload: !handoff && !returnTerminal });
      pendingDeviceLogin.current = null;
      setFirefoxLogin(previous => {
        if (app === "chatgpt") {
          return previous.terminal || !previous.retry ? previous : { ...previous, retry: false };
        }
        return { terminal: returnTerminal ?? previous.terminal, retry: retryLogin ?? previous.retry };
      });
      setDesktopApp(app);
      setManagementPage("");
    }
    setSettingsOpen(false);
    setHome(false);
    setDesktopMounted(true);
    setDesktopOpen(true);
  };
  const openCodexDeviceLogin = async (id, url) => {
    const request = { id };
    pendingDeviceLogin.current = request;
    let retry = false;
    try {
      const result = await api("/firefox/codex-device", url ? { url } : {});
      if (!result?.opened) throw new Error("未收到 Firefox 打开授权页的确认，请重试。");
    } catch (error) {
      if (pendingDeviceLogin.current !== request) return;
      if (error.status !== 502 || !pairedDesktop) {
        pendingDeviceLogin.current = null;
        throw error;
      }
      retry = true;
    }
    if (pendingDeviceLogin.current !== request || !readyRef.current || isCloudWorkbench()) return;
    showDesktop("firefox", retry, undefined, true);
  };
  // 设置 → 环境与恢复, scrolled to 计算资源 (the gate's advice can point there).
  // The settings load on first use, so the section is looked for a little while.
  const openResourceSettings = () => {
    openSettings("project");
    let tries = 0;
    const reveal = () => {
      const section = document.querySelector('.settings-content section[aria-label="计算资源"]');
      if (section) section.scrollIntoView({ block: "start" });
      else if (++tries < 40) setTimeout(reveal, 50);
    };
    setTimeout(reveal, 0);
  };
  const select = async (id, focusContent = true, mode = "select") => {
    setTailnetLogin(null);
    setManagementPage("");
    const tab = tabs.find((t) => t.id === id);
    const intent = ++browserActivationEpoch.current;
    // Every explicit tab selection is a navigation boundary.  Slow browser,
    // terminal, or session replies must not reclaim focus after the user has
    // moved to another tab.
    const navigationRevision = ++desktopFocusRevision.current;
    const previousActive = activeRef.current;
    const browserTarget = tab && tab.kind !== "terminal" && tab.kind !== "browser-settings";
    browserActivationPending.current = browserTarget ? { epoch: intent, id } : null;
    rememberTerminalFocus(terminalFocusFor(tab));
    if (tab) browserDismissed.current = tab.kind === "terminal";
    setDesktopOpen(false);
    setHome(false);
    if (tab?.kind === "browser-settings") {
      setLayout({ active: id });
      if (!tab.incognito) localStorage.setItem(clientStorageKey("cage-active"), id);
    } else {
      const source = sourceOf(tab);
      setLayout(previous => {
        const next = focusTab(previous, id);
        // Follow the source only in a pair the user opened via 并排看日志.
        // An independently arranged terminal must keep its own position.
        if (!previous.followPreview || !next.other) return next;
        if (source) return { ...next, other: source.id, followPreview: true };
        if (id === previous.other || id === previous.active) return { ...next, followPreview: true };
        return { ...next, followPreview: false };
      });
    }
    if (tab?.kind === "terminal") {
      browserActivationPending.current = null;
      if (!tab.incognito) localStorage.setItem(clientStorageKey("cage-active"), id);
      setSelectedProject(tab.workspace);
    }
    if (tab && tab.kind !== "terminal" && tab.kind !== "browser-settings") {
      try {
        const activation = browserActivationChain.current
          .catch(() => {})
          .then(() => api("/browser/activate", { id, mode }));
        browserActivationChain.current = activation.catch(() => {});
        await activation;
        if (intent !== browserActivationEpoch.current || navigationRevision !== desktopFocusRevision.current) return;
        if (activeRef.current === id) {
          browserActivationPending.current = null;
          setBrowser(previous => ({ ...previous, active: id }));
          if (!tab.incognito) localStorage.setItem(clientStorageKey("cage-active"), id);
          if (focusContent) remote.current?.focus();
        }
      } catch (e) {
        if (intent !== browserActivationEpoch.current || navigationRevision !== desktopFocusRevision.current) return;
        browserActivationPending.current = null;
        const restored = tabs.find(item => item.id === previousActive);
        if (restored) {
          browserDismissed.current = restored.kind === "terminal";
          rememberTerminalFocus(terminalFocusFor(restored));
          setActive(previousActive);
          setBrowser(previous => ({ ...previous, active: previousActive }));
        }
        notify(e.message);
      }
    }
  };
  const destination = (id, x, y) => {
    const box = workspaceBox.current?.getBoundingClientRect();
    if (!box || busy || !running || desktopOpen || tabs.length < 2 ||
        document.elementFromPoint(x, y)?.closest(".chrome") ||
        !tabs.some(tab => tab.id === id) || tabs.find(tab => tab.id === id)?.kind === "browser-settings" ||
        current?.kind === "browser-settings" || x < box.left || x > box.right ||
        y < box.top || y > box.bottom) return null;
    return x < box.left + box.width * (dualBrowser && nativeSplit?.fraction || 0.5) ? "left" : "right";
  };
  const splitDrag = {
    clear: () => setDropSide(null),
    hover(id, x, y) {
      const side = destination(id, x, y);
      setDropSide(side);
      return side;
    },
    drop(id, x, y) {
      const side = destination(id, x, y);
      if (!side) return false;
      setLayout(previous => splitTab(previous, tabs, id, side));
      void select(id);
      return true;
    },
  };
  const action = async (path, body = {}) => {
    try {
      return await api(path, body);
    } catch (e) {
      notify(e.message);
      return null;
    }
  };
  const starting = useRef(false);
  const updateEnvironment = async () => {
    if (!await confirm({
      title: "更新环境组件？",
      body: ["macos", "windows-11"].includes(system)
        ? "请先保存工作并结束正在运行的终端和 Codex 任务。更新会重启浏览器、编辑器和文件共享连接。项目文件和登录资料会保留。" +
          (system === "windows-11" ? "请在系统提示中确认主机管理授权，并验证已绑定客机的管理员账户。" : "")
        : "请先保存浏览器和编辑器中的内容。两者将短暂重启，编辑器内的终端可能结束。工作台终端、项目文件和登录状态会保留。",
      confirm: "更新组件",
    })) return;
    if (await action("/environment/update", {})) refreshStatus.current?.();
  };
  const startEnvironment = async (options = {}) => {
    if (starting.current) return;
    starting.current = true;
    setStartRequest({ id: null });
    try {
      const result = await action("/start", options);
      setStartRequest(result?.id ? { id: result.id, previous: status?.job?.id } : null);
      if (result) refreshStatus.current?.();
      return result;
    } finally {
      starting.current = false;
    }
  };
  const openBrowserTab = async (endpoint, body, initialTab) => {
    const desktopRevision = ++desktopFocusRevision.current;
    setTailnetLogin(null);
    const result = await action(endpoint, body);
    if (!result?.id) return result;
    // The browser stream may already have supplied a more complete tab.
    setTabs(list => list.some(tab => tab.id === result.id) ? list : [...list, { id: result.id, ...initialTab }]);
    if (desktopRevision === desktopFocusRevision.current) {
      browserDismissed.current = false;
      rememberTerminalFocus(null);
      setManagementPage("");
      setDesktopOpen(false);
      setHome(false);
      setActive(result.id);
    }
    return result;
  };
  const openBrowserPage = async (
    url = status?.guest_system === "windows-remote" && !guestCapability(status, "network")
      ? "about:blank" : settings?.browser_home_url || "https://www.bing.com/",
    incognito = Boolean(current?.incognito),
  ) => {
    if (!browserAvailable) {
      notify("此 Windows 云端环境的浏览器尚未接通。当前可使用隔离 PowerShell 终端。");
      return null;
    }
    return openBrowserTab("/browser/new", { url, incognito }, { incognito, kind: "web", url, title: "新标签页" });
  };
  const openTerminalLink = async (tab, url) => {
    const link = previewLink(tab, url);
    const page = await openBrowserPage(url, false);
    if (link && page?.id) setPreviewLinks(previous => rememberPreview(previous, page.id, link));
    return page;
  };
  const newPage = () => openBrowserPage();
  const showBrowserResult = (result, focus = true) => {
    if (!result?.id) return;
    setTabs(previous => previous.some(tab => tab.id === result.id)
      ? previous.map(tab => tab.id === result.id ? { ...tab, ...result } : tab)
      : [...previous, result]);
    if (!focus) return;
    browserDismissed.current = false;
    rememberTerminalFocus(null);
    setTailnetLogin(null);
    setManagementPage(""); setDesktopOpen(false); setHome(false);
    setLayout({ active: result.id });
  };
  const openBrowserSettings = async (section = "general") => {
    const desktopRevision = ++desktopFocusRevision.current;
    const result = await action("/browser/settings", { mode: section });
    showBrowserResult(result, desktopRevision === desktopFocusRevision.current);
  };
  const openInternalPage = async (mode, id) => {
    const desktopRevision = ++desktopFocusRevision.current;
    const result = await action("/browser/internal-page", { mode, id });
    showBrowserResult(result, desktopRevision === desktopFocusRevision.current);
  };
  // Settings can look up an extension or history entry before calling back.
  // After a desktop handoff, keep an already opened tab without taking focus.
  const settingsRevision = desktopFocusRevision.current;
  const openSettingsInternal = (mode, id) =>
    settingsRevision === desktopFocusRevision.current && openInternalPage(mode, id);
  const openSettingsPageResult = result => {
    const focus = settingsRevision === desktopFocusRevision.current;
    if (result.id) return showBrowserResult(result, focus);
    if (focus) return openBrowserPage(result.url, false);
  };
  const openBrowser = () => {
    const tab =
      tabs.find(
        (t) => t.id === lastBrowserTab.current && t.kind !== "terminal",
      ) ||
      tabs.find((t) => t.id === browser.active && t.kind !== "terminal") ||
      tabs.find((t) => t.kind !== "terminal");
    return tab ? select(tab.id) : newPage();
  };
  const newTerminal = (path = workspace, anchor = terminalTrigger.current) => {
    if (system === "windows-remote" && !guestCapability(status, "terminal")) {
      createTerminal(status.workspace || "", "shell").catch((e) => notify(e.message));
      return;
    }
    if (!path && system !== "windows-remote") { setProjectDialog({}); return; }
    setTerminalChoice((previous) =>
      previous?.anchor === anchor ? null : { path, anchor },
    );
  };
  // The tab of a new terminal appears at once and the server's record
  // replaces it in place; a failure is shown there (terminal-pending.mjs).
  const pendingClosed = useRef(new Set());
  // An earlier list may still be in flight when a terminal opens or closes.
  const terminalListVersion = useRef(0);
  // Authorization page tab id -> the login terminal it was opened from, so
  // the page can lead back there with the code it shows (login-terminals.mjs).
  const [loginReturns, setLoginReturns] = useState({});
  const previousLoginTabs = useRef(tabs);
  useEffect(() => {
    const live = pruneLoginReturns(loginReturns, previousLoginTabs.current, tabs);
    previousLoginTabs.current = tabs;
    if (live !== loginReturns) setLoginReturns(live);
  }, [tabs, loginReturns]);
  const showLoginTab = (terminalId, id, focus) => {
    if (!id) return;
    const snapshot = browserSnapshot.current;
    const published = snapshot.tabs.find(tab => tab.id === id);
    if (published && !published.login) return;
    // A focused login handoff is a new user-intent boundary. Invalidate older
    // settings/browser replies before they can reclaim the pane.
    if (focus) desktopFocusRevision.current++;
    setLoginReturns(previous => previous[id] === terminalId ? previous : { ...previous, [id]: terminalId });
    if (!focus) return;
    if (published) return showBrowserResult(published);
    // A poll may already be waiting on the terminal list. Include the
    // acknowledged page in its snapshot until the browser publishes it.
    const page = { id, kind: "web", login: true, incognito: true, title: "账号授权", pendingLogin: true };
    browserSnapshot.current = { ...snapshot, tabs: [...snapshot.tabs, page] };
    browserIds.current.add(id);
    showBrowserResult(page);
  };
  // Herdr tab id -> how many times it was attached again (its view's key).
  const [herdrViews, setHerdrViews] = useState({});
  const createTerminal = async (path, kind, options, retrying, inDock = false) => {
    const desktopRevision = ++desktopFocusRevision.current;
    setTerminalChoice(null);
    const codex = kind === "codex" || kind === "codex-login";
    const isAgentLogin = kind === "agent-login";
    const extra = typeof options === "string"
      ? { codex_account_id: options }
      : (options && typeof options === "object" ? options : {});
    let pending = !loginTerminalKind(kind) && !isAgentLogin && (retrying || pendingTerminalTab(path, kind));
    if (pending && !retrying && extra.agent_id) {
      pending = {
        ...pending,
        agent_id: extra.agent_id,
        ...(extra.account_id ? { account_id: extra.account_id } : {}),
        title: `${agentCatalog.byId.get(extra.agent_id)?.spec?.short_name || extra.agent_id} 终端`,
      };
    }
    if (retrying) setTabs(list => markPendingTab(list, retrying.id, ""));
    else if (pending) openTerminalTab(pending, !inDock);
    if (inDock && pending) {
      setDesktopTerminal(pending.id);
      setDesktopTerminalFocused(true);
      desktopRemote.current?.releaseKeys();
    }
    let result;
    try {
      result = await api(kind === "codex" && sessionCapabilities.sessions ? "/terminals?providers=codex" : "/terminals", {
        workspace: path, kind,
        ...extra,
      });
    } catch (error) {
      if (!pending) throw error;
      pendingClosed.current.delete(pending.id);
      setTabs(list => markPendingTab(list, pending.id, error.message));
      return;
    }
    if (pending && pendingClosed.current.delete(pending.id)) {
      // Closed while it was being created.
      api("/terminals/" + result.id, undefined, "DELETE").then(() => {
        terminalListVersion.current++;
        refreshStatus.current?.();
      }).catch(() => {});
      return;
    }
    showTerminal(result, { placeholder: pending?.id, focus: !inDock && desktopRevision === desktopFocusRevision.current });
    if (inDock) setDesktopTerminal(previous => previous === pending?.id ? "terminal:" + result.id : previous);
    sessionsChanged();
    if (codex && result.codex_account_id &&
        !codexProfiles.accounts?.some((profile) => profile.id === result.codex_account_id)) {
      codexProfiles.load();
    }
    if (kind === "agent") {
      void agentCatalog.refresh(false);
    }
    return result;
  };
  const finishContinue = request => {
    if (continueRequest.current !== request) return;
    continueRequest.current = null;
    setContinuingWork(null);
  };
  const enterProjectWork = async request => {
    if (request.entering) return;
    request.entering = true;
    const currentRequest = () => continueRequest.current === request && request.revision === desktopFocusRevision.current;
    const canEnter = () => currentRequest() && continueContext.current.ready && continueContext.current.atHome &&
      (request.original || continueContext.current.workspace === request.path);
    try {
      if (request.original) {
        if (!canEnter()) return;
        setOriginalDesktop(true);
        showDesktop("chatgpt");
        return;
      }
      // ready arrives before the initial terminal poll. Read the authoritative
      // list before deciding whether this project needs a new shell.
      const existing = await api("/terminals");
      if (!canEnter()) return;
      const live = existing.filter(item => !item.closed && request.folders.includes(item.workspace));
      const isShell = item => !item.kind || item.kind === "shell";
      const isCodex = item => item.kind === "codex" || item.kind === "agent" && item.agent_id === "codex";
      // Prefer the terminal already docked for this project, then a running
      // Codex task. Login terminals and other projects are never work targets.
      const lastDock = projectDocks.current.get(request.path)?.id || desktopTerminal;
      let task = live.find(item => "terminal:" + item.id === lastDock &&
        (isShell(item) || isCodex(item))) ??
        live.findLast(isCodex) ?? live.findLast(isShell);
      if (!task) {
        // Terminal admission and application startup share the environment
        // operation lock. Publish the shell before mounting the auto-starting
        // app. A late acknowledgement only records its background process.
        task = await api("/terminals", { workspace: request.path, kind: "shell" });
        showTerminal(task, { focus: false });
        sessionsChanged();
        if (!canEnter()) return;
      } else showTerminal(task, { focus: false });
      setSelectedProject(request.path);
      setOriginalDesktop(false);
      // Project work opens the app and its terminal. A previously saved
      // two-app research layout must not add a third surface to this entry.
      setDesktopSplit(false);
      try { localStorage.setItem(clientStorageKey("cage-desktop-split"), "false"); }
      catch { notify("当前项目布局已打开，但未能保存到下次启动。"); }
      showDesktop("chatgpt");
      setDesktopTerminal("terminal:" + task.id);
      setDesktopTerminalFocused(true);
      desktopRemote.current?.releaseKeys();
    } catch (error) {
      if (currentRequest()) notify(error.message);
    } finally {
      finishContinue(request);
    }
  };
  const requestWork = async (target) => {
    if (continueRequest.current?.revision === desktopFocusRevision.current) return;
    if (!pairedDesktop || busy || connectionError || storageRecovery || status.environment_update_required ||
      (!running && (setupProxy || !status.local_vm_storage || guestSystem !== null))) return;
    rememberTerminalFocus(null);
    const request = { ...target, previousJob: serverStatus?.job?.id, revision: ++desktopFocusRevision.current };
    continueRequest.current = request;
    setContinuingWork(request);
    if (running && status.ready) return enterProjectWork(request);
    const result = await startEnvironment();
    if (continueRequest.current !== request) return;
    if (!result?.id) return finishContinue(request);
    request.job = result.id;
    setContinuingWork({ ...request });
  };
  const continueProjectWork = path => {
    if (!path) { setProjectDialog({ path: "" }); return; }
    const folders = groups.find(group => group.workspace === path || group.folders.includes(path))?.folders;
    if (folders) void requestWork({ path, folders });
  };
  const switchHomeMode = tools => {
    setCageToolsHome(tools);
    try { sessionStorage.setItem(clientStorageKey("cage-home-mode"), tools ? "tools" : "codex"); }
    catch { /* The current window can still switch views. */ }
    setOriginalDesktop(false);
    setDesktopOpen(false);
    goHome();
  };
  const continueWhenReady = React.useEffectEvent(() => {
    const request = continueRequest.current;
    if (!request) return;
    const job = serverStatus?.job;
    const superseded = request.job && job?.id && job.id !== request.job && job.id !== request.previousJob;
    if (request.revision !== desktopFocusRevision.current || !continueContext.current.atHome || (!request.original && workspace !== request.path) ||
      connectionError || storageRecovery || status?.environment_update_required ||
      superseded || (request.job && job?.id === request.job && !job.running && (!running || job.error))) {
      finishContinue(request);
    } else if (continueContext.current.ready) void enterProjectWork(request);
  });
  useEffect(() => {
    continueWhenReady();
  }, [serverStatus, startRequest, continuingWork, desktopOpen, home, selectedProject, managementPage, settingsOpen, projectDialog, dialog, rename, transfer, details, safetyOpen, connectionError, storageRecovery]);
  const openAgentAccounts = () => setManagementPage("codex-accounts");
  const launchAgentTerminal = (_agentId, accountId = "", targetWorkspace = workspace) =>
    createTerminal(targetWorkspace || workspace, "codex", accountId || undefined);
  // page "settings" opens T3 Code's own settings page (official_settings.go).
  const openT3Code = async (forceMode = "", page = "") => {
    const directAvailable = isT3CodeDirectAvailable(t3code);
    // Settings open in a workbench tab: only it can be moved on after pairing.
    const effectiveForceMode = !directAvailable || page ? "workbench" : forceMode;
    const wantDirect = (effectiveForceMode || t3code.open_mode) === "direct" && directAvailable;
    let popup = null;
    if (wantDirect) {
      popup = window.open("about:blank", "_blank");
      if (popup) {
        try {
          popup.opener = null;
        } catch {
          // Ignore if opener cannot be cleared in this environment.
        }
      }
    }
    const closeReservedPopup = () => {
      if (popup && !popup.closed) {
        try {
          popup.close();
        } catch {
          // Ignore if popup could not be closed.
        }
      }
      popup = null;
    };
    try {
      const result = await t3code.open({
        workspace: contentWorkspace || workspace,
        ...(effectiveForceMode ? { force_mode: effectiveForceMode } : {}),
        ...(page ? { page } : {}),
      });
      if (page && result?.settings_opened === false) notify("T3 Code 已打开；配对完成后，在它的侧栏打开「设置」");
      if (result?.mode === "direct" && result.direct_url) {
        if (popup && !popup.closed) {
          popup.location.replace(result.direct_url);
          popup.focus();
          notify("已在新窗口极速直连打开 T3 Code");
          return result;
        }
        const opened = window.open(result.direct_url, "_blank", "noopener");
        if (opened) {
          notify("已在新窗口极速直连打开 T3 Code");
          return result;
        }
        const fallback = await t3code.open({
          workspace: contentWorkspace || workspace,
          force_mode: "workbench",
        });
        if (!fallback?.tab_id) {
          throw new Error("新窗口弹窗被拦截，且未能在工作台标签中打开 T3 Code，请允许弹窗或重试");
        }
        showBrowserResult({
          id: fallback.tab_id,
          kind: "t3code",
          url: fallback.url,
          title: fallback.title || "T3 Code",
        });
        notify("当前窗口拦截了新窗口弹窗，已自动在工作台标签中打开 T3 Code");
        return fallback;
      }
      closeReservedPopup();
      if (result?.tab_id) {
        showBrowserResult({
          id: result.tab_id,
          kind: "t3code",
          url: result.url,
          title: result.title || "T3 Code",
        });
      }
      return result;
    } catch (error) {
      closeReservedPopup();
      notify(error.message);
      throw error;
    }
  };
  const restartT3Code = async (tab) => {
    try {
      await t3code.restart();
      notify("T3 Code 服务已重启");
      if (tab?.id && status?.ready) {
        await action("/browser/reload", { id: tab.id });
      }
    } catch (error) {
      notify(error.message);
    }
  };
  // page "settings" opens Magpie's own Settings › General (official_settings.go).
  const openMagpie = async (forceMode = "", page = "") => {
    const directAvailable = isMagpieDirectAvailable(magpie);
    const effectiveForceMode = !directAvailable ? "workbench" : forceMode;
    const wantDirect = (effectiveForceMode || magpie.open_mode) === "direct" && directAvailable;
    let popup = null;
    if (wantDirect) {
      popup = window.open("about:blank", "_blank");
      if (popup) {
        try {
          popup.opener = null;
        } catch {
          // Ignore if opener cannot be cleared in this environment.
        }
      }
    }
    const closeReservedPopup = () => {
      if (popup && !popup.closed) {
        try {
          popup.close();
        } catch {
          // Ignore if popup could not be closed.
        }
      }
      popup = null;
    };
    try {
      const result = await magpie.open({
        workspace: contentWorkspace || workspace,
        ...(effectiveForceMode ? { force_mode: effectiveForceMode } : {}),
        ...(page ? { page } : {}),
      });
      if (result?.mode === "direct" && result.direct_url) {
        if (popup && !popup.closed) {
          popup.location.replace(result.direct_url);
          popup.focus();
          notify("已在新窗口极速直连打开 Magpie");
          return result;
        }
        const opened = window.open(result.direct_url, "_blank", "noopener");
        if (opened) {
          notify("已在新窗口极速直连打开 Magpie");
          return result;
        }
        const fallback = await magpie.open({
          workspace: contentWorkspace || workspace,
          force_mode: "workbench",
          ...(page ? { page } : {}),
        });
        if (!fallback?.tab_id) {
          throw new Error("新窗口弹窗被拦截，且未能在工作台标签中打开 Magpie，请允许弹窗或重试");
        }
        showBrowserResult({
          id: fallback.tab_id,
          kind: "magpie",
          url: fallback.url,
          title: fallback.title || "Magpie",
        });
        notify("当前窗口拦截了新窗口弹窗，已自动在工作台标签中打开 Magpie");
        return fallback;
      }
      closeReservedPopup();
      if (result?.tab_id) {
        showBrowserResult({
          id: result.tab_id,
          kind: "magpie",
          url: result.url,
          title: result.title || "Magpie",
        });
      }
      return result;
    } catch (error) {
      closeReservedPopup();
      notify(error.message);
      throw error;
    }
  };
  const restartMagpie = async (tab) => {
    try {
      await magpie.restart();
      notify("Magpie 服务已重启");
      if (tab?.id && status?.ready) {
        await action("/browser/reload", { id: tab.id });
      }
    } catch (error) {
      notify(error.message);
    }
  };
  const openMagpieTUI = async (targetWorkspace = "") => {
    const ws = targetWorkspace || contentWorkspace || workspace;
    if (!ws && system !== "windows-remote") {
      setProjectDialog({});
      return null;
    }
    return await createTerminal(ws, "magpie-tui");
  };
  const openHerdr = async (targetWorkspace = "") => {
    const ws = targetWorkspace || contentWorkspace || workspace;
    const existing = tabs.find(
      (t) =>
        t.kind === "terminal" &&
        t.terminalKind === "herdr" &&
        !t.closed &&
        !t.pending &&
        (!targetWorkspace || t.workspace === ws),
    );
    if (existing) {
      await select(existing.id);
      return existing;
    }
    if (!ws && system !== "windows-remote") {
      setProjectDialog({});
      return null;
    }
    const created = await createTerminal(ws, "herdr");
    void herdr.refresh(false);
    return created;
  };
  const openOrca = async (options = {}) => {
    if (!orca.can_auto_pair) {
      setOrcaPairOpen(true);
      return null;
    }
    const res = await orca.open({ workspace: contentWorkspace || workspace, ...options });
    if (res?.newly_paired) {
      notify(`已自动配对并打开 Orca（${res.environment_name || orca.server_name || "Codex Cage"}）`);
    } else if (res?.opened) {
      notify("已打开本机 Orca 客户端");
    }
    if (res?.opened && res.environment_id && res.guest_workspace) {
      try {
        const { externalSessionAPI } = await import("./external_session_restore.jsx");
        await externalSessionAPI({ action: "watch_orca", connection: res.environment_id, workspace: res.guest_workspace });
      } catch (error) {
        notify(error.message);
      }
    }
    return res;
  };
  const showTerminal = (result, { placeholder, focus = true } = {}) => {
    terminalListVersion.current++;
    const tab = {
      ...result, id: "terminal:" + result.id, sessionId: result.id,
      terminalKind: result.kind, kind: "terminal",
    };
    if (!placeholder) return openTerminalTab(tab, focus);
    if (focus && activeRef.current === placeholder) rememberTerminalFocus(terminalFocusFor(tab));
    // The user may have moved on meanwhile: only the placeholder changes.
    setTabs(list => settlePendingTab(list, placeholder, tab));
    setLayout(previous => renamePendingLayout(previous, placeholder, tab.id));
  };
  const openTerminalTab = (tab, focus = true) => {
    // A requested terminal may finish opening during a desktop handoff.
    // Keep it in the sidebar without interrupting the newer selection.
    setTabs((list) => [...list.filter((t) => t.id !== tab.id && (!tab.cli_session_id || t.cli_session_id !== tab.cli_session_id)), tab]);
    if (!focus) return;
    dismissBrowser();
    rememberTerminalFocus(terminalFocusFor(tab));
    setTailnetLogin(null);
    setManagementPage("");
    setSelectedProject(tab.workspace);
    setDesktopOpen(false);
    setHome(false);
    setActive(tab.id);
  };
  const showSessionPane = session => {
    dismissBrowser();
    rememberTerminalFocus({ pane: session.id });
    setTailnetLogin(null);
    setManagementPage(sessionPanePrefix + session.id);
    if (session.workspace) setSelectedProject(session.workspace);
  };
  // Resolves the error text when the session could not be opened.
  const openSessionTerminal = async (session, recovery = null) => {
    const desktopRevision = desktopFocusRevision.current;
    const codex = isCodexSession(session);
    if (!recovery && codex) {
      // Codex rows stay clickable while another device writes: read-only then.
      const choice = codexSessionAction(session, tabs);
      if (choice.action === "focus") { void select(choice.tabId); return ""; }
      if (choice.action === "readonly") { showSessionPane(session); return ""; }
    } else if (session.running) return "";
    if (sessionOpenRequest.current?.id === session.id) return "";
    sessionOpenRequest.current?.controller.abort();
    const controller = new AbortController();
    const request = { id: session.id, controller, recovery };
    sessionOpenRequest.current = request;
    setOpeningSession(session.id);
    setSessionOpenError(null);
    const timer = setTimeout(() => controller.abort(new Error("打开会话超时，历史已保留。请重新打开；若仍失败，请在设置中导出诊断包。")), 60000);
    try {
      const view = await api("/cli/sessions/" + session.id + "/open", recovery ? { recover_terminal_id: recovery.terminal } : {}, undefined, {}, { signal: controller.signal });
      let terminals;
      try {
        terminals = await api("/terminals", undefined, undefined, {}, { signal: controller.signal });
      } catch (firstError) {
        if (controller.signal.aborted) throw firstError;
        // A successful session open can be followed by one stale terminal
        // snapshot while the guest publishes the new tab. Re-read once before
        // reporting failure so a short controller interruption does not lose
        // the resumable terminal.
        terminals = await api("/terminals", undefined, undefined, {}, { signal: controller.signal });
      }
      if (sessionOpenRequest.current !== request || recovery && terminalFocus.current !== recovery) return;
      const terminal = terminals.find(item => item.id === view.desktop_terminal_id && item.cli_session_id === session.id);
      if (!terminal) throw new Error("终端状态已变化，请重新打开会话");
      showTerminal(terminal, { focus: desktopRevision === desktopFocusRevision.current });
      sessionsChanged();
      return "";
    } catch (error) {
      if (sessionOpenRequest.current === request && error.code !== "connection_changed" && (!recovery || terminalFocus.current === recovery)) {
        if (recovery && error.status === 409 && !controller.signal.aborted) {
          const terminals = await api("/terminals", undefined, undefined, {}, { signal: controller.signal }).catch(() => []);
          const attached = terminals.find(item => item.cli_session_id === session.id && (!item.closed || item.herdr_live));
          if (attached && sessionOpenRequest.current === request && terminalFocus.current === recovery) {
            showTerminal(attached);
            return "";
          }
        }
        if (sessionOpenRequest.current !== request || recovery && terminalFocus.current !== recovery) return "";
        const reason = (controller.signal.aborted ? controller.signal.reason : error).message;
        // The list was older than the owner: show the session read-only.
        if (codex && error.status === 409 && Object.values(READONLY_REASONS).includes(reason) && !managementPage.startsWith(sessionPanePrefix) && desktopRevision === desktopFocusRevision.current) {
          showSessionPane(session);
          sessionsChanged();
          return "";
        }
        const message = codex ? "无法打开 Codex 会话：" + reason : reason;
        setSessionOpenError({ id: session.id, message });
        return message;
      }
      return "";
    } finally {
      clearTimeout(timer);
      if (sessionOpenRequest.current === request) {
        sessionOpenRequest.current = null;
        setOpeningSession("");
      }
    }
  };
  const archiveSession = async (session, anchor, closing = false) => {
    await confirm({...archiveCopy(session, { closing }), pendingLabel:"正在归档…", anchor,
      submit: async () => {
        await api("/cli/sessions/" + session.id + "/archive", {});
        terminalListVersion.current++;
        if (terminalFocus.current?.pane === session.id || terminalFocus.current?.conversation === session.id) rememberTerminalFocus(null);
        setTabs(list => list.filter(tab => tab.cli_session_id !== session.id));
        if (managementPage === sessionPanePrefix + session.id) setManagementPage("");
        sessionsChanged();
        refreshStatus.current?.();
      },
    });
  };
  const pinSession = async session => {
    try {
      await api("/cli/sessions/" + session.id + "/metadata", {pinned:!session.pinned});
      sessionsChanged();
    } catch (error) { notify(error.message); }
  };
  const newTerminalHere = (event) =>
    newTerminal(contentWorkspace, event?.currentTarget?.tagName === "BUTTON"
      ? event.currentTarget : showHome ? homeTerminalTrigger.current : terminalTrigger.current);
  // In a terminal's heading the item opens that terminal; elsewhere a new
  // terminal in the menu's project.
  const localTerminalItem = (location) => {
    const tab = home ? null : location === "heading" ? (terminal ? current : null) : location.startsWith("heading-") ? tabs.find(item => item.id === location.slice(8)) : null;
    const target = tab?.kind === "terminal" ? { kind: "terminal", id: tab.id } : { kind: "project", path: terminalChoice.path, run: "shell" };
    const item = localTerminal?.item(target);
    return item?.visible ? { ...item, onSelect: () => {
      setTerminalChoice(null);
      void localTerminal.open(target, { confirm, notify: (text, action) => { setToastAction(action ? { ...action, text } : null); setToast(text); } });
    } } : null;
  };
  const terminalMenuAt = (location) => terminalChoice?.anchor?.dataset.terminalLocation === location && (
    <TerminalMenu choice={terminalChoice} busy={busy} codex={codexUI.menu} codexLabel={codexMenuLabel(sessionCapabilities)}
            local={localTerminalItem(location)}
      onClose={() => setTerminalChoice(null)}
      onInstallMore={() => openSettings("agents")}
      onSelect={(kind, agentId) => (
        kind === "agent"
          ? launchAgentTerminal(agentId, "", terminalChoice.path)
          : createTerminal(terminalChoice.path, kind)
      ).catch((e) => notify(e.message))} />
  );
  const openEditor = async (path = workspace) => {
    if (!browserAvailable || !editorAvailable) {
      notify("此 Windows 云端环境的文件编辑器尚未接通。当前可在隔离 PowerShell 中操作文件。");
      return;
    }
    if (!path) { setProjectDialog({}); return; }
    await openBrowserTab("/browser/editor", { workspace: path }, {
      kind: "editor", workspace: path, title: "文件编辑器",
      url: `http://127.0.0.1:18080/?folder=${encodeURIComponent(path)}`,
    });
  };
  const closeTab = async (tab, anchor) => {
    const desktopRevision = ++desktopFocusRevision.current;
    if (macGuest && tab.native_window) { closeBrowser(); return; }
    // A live bound Codex tab archives on close; one whose Codex has quit only goes.
    if (tab.cli_session_id && !(isCodexTab(tab) && tab.closed)) return archiveSession({id:tab.cli_session_id, title:tab.title,
      ...(isCodexTab(tab) && { provider:"codex", owner:"desktop" })}, anchor, isCodexTab(tab));
    // Nothing runs yet; a terminal that still arrives is closed then.
    if (tab.pending) { if (!tab.error) pendingClosed.current.add(tab.id); }
    else if (tab.kind === "terminal") {
      // A Herdr terminal ends in Herdr too, even when this tab no longer views it.
      if (
        (!tab.closed || tab.herdr_live) &&
        !(await confirm({
          title: "关闭这个终端会话？",
          body: tab.herdr_imported
            ? "这个终端来自其他 Herdr 客户端，关闭会结束其中的程序。"
            : tab.herdr_backed
              ? "关闭会结束 Herdr 里这个终端的程序。只想暂时离开的话，切到别的标签即可。"
              : "该终端中的交互命令可能被中断。网页和其他终端不受影响。",
          confirm: "关闭终端",
        }))
      )
        return;
      try {
        await api("/terminals/" + tab.sessionId, undefined, "DELETE");
        terminalListVersion.current++;
      } catch (e) {
        notify(e.message);
        return;
      }
    } else {
      if (
        tab.kind === "editor" &&
        !(await confirm({
          title: "关闭文件编辑器？",
          body: "请先保存未完成的修改。文件仍保留在共享项目中。",
          confirm: "关闭编辑器",
        }))
      )
        return;
      if (!(await action("/browser/close", { id: tab.id }))) return;
      // A request made before the close may still carry the removed tab.
      const snapshot = browserSnapshot.current;
      browserSnapshot.current = {
        ...snapshot, tabs: snapshot.tabs.filter(item => item.id !== tab.id),
        active: snapshot.active === tab.id ? "" : snapshot.active,
      };
      if (tab.id === tailnetLogin?.tabId) setTailnetLogin(null);
    }
    if (terminalFocus.current?.terminal === tab.sessionId) rememberTerminalFocus(null);
    setTabs((list) => list.filter((t) => t.id !== tab.id));
    if (tab.incognito) setPrivateTabMetadata(previous => Object.fromEntries(Object.entries(previous).map(([key, value]) => [key,
      Object.fromEntries(Object.entries(value).filter(([id]) => id !== tab.id).map(([id, item]) =>
        [id, id === "order" ? item.filter(id => id !== tab.id) : item])),
    ])));
    // A close still removes the tab, but selecting its neighbour must not
    // interrupt a desktop handoff that arrived while the close was pending.
    if (desktopOpen || desktopRevision !== desktopFocusRevision.current) return;
    // The browser visibility effect restores the previous view for an empty
    // browser. Do not overwrite it when a close response follows its event.
    if (tab.kind !== "terminal" && !tabs.some(item => item.id !== tab.id && item.kind !== "terminal")) return;
    if (split && (tab.id === active || tab.id === other.id)) {
      const remaining = tab.id === active ? other.id : active;
      setLayout({ active: remaining });
      await select(remaining, true, "fallback");
    } else if (active === tab.id) {
      const group = displayTabs.filter((item) =>
        tab.kind === "terminal"
          ? item.kind === "terminal" && item.workspace === tab.workspace
          : item.kind !== "terminal",
      );
      const at = group.findIndex((item) => item.id === tab.id);
      const next = group[at + 1] || group[at - 1];
      if (next) await select(next.id, true, "fallback");
      else setActive("");
    }
  };
  const navigate = async (id, address) => {
    try {
      const internal = /^cage:\/\/settings(?:#(general|appearance|privacy|extensions|about))?\/?$/.exec(address.trim());
      if (internal) { await openBrowserSettings(internal[1] || "general"); return; }
      const url = normalizeURL(address);
      if (network.mode !== "open" && !isGuestLocalURL(url)) {
        // With the server's explanation the status bar's popover says why; the
        // toast only says what did not happen.
        if (network.explanation) window.dispatchEvent(new Event("cage-network-explain"));
        else setSafetyOpen(true);
        notify(network.explanation ? "外网暂未放行，暂时不能打开外部网站。" : "请先完成关键检查，再访问外部网站。");
        return;
      }
      await action("/browser/navigate", { id, url });
      remote.current?.focus();
    } catch (error) {
      notify(error.message);
    }
  };
  const restarting = useRef(null);
  const stop = async () => {
    if (
      await confirm({
        title: setupProgress ? "停止安装环境？" : "停止当前环境？",
        body: setupProgress ? "当前安装任务会停止。下次启动环境时可以继续安装。" : "请先保存文件。当前终端会话会结束，浏览器登录和项目文件会保留。",
        confirm: setupProgress ? "停止安装" : "停止环境",
        danger: true,
      })
    ) {
      restarting.current = null;
      await action("/stop");
    }
  };
  // Stop, wait for the stop job, then start again: the one-click way out of
  // "needs an environment restart" errors.
  const restartEnvironment = async () => {
    if (restarting.current) return;
    if (
      !(await confirm({
        title: "重启环境？",
        body: "请先保存文件。环境会停止后重新启动，当前终端会话会结束；浏览器登录和项目文件会保留，重新检测通过前外网保持关闭。",
        confirm: "重启环境",
      }))
    )
      return;
    const request = {};
    restarting.current = request;
    try {
      await stopAndExit({
        stop: (signal) => api("/stop", {}, undefined, {}, { signal }),
        readStatus: async (signal) => withLeaseClock(await api("/status", undefined, undefined, {}, { signal })),
        exit: () => startEnvironment(),
        isCancelled: () => restarting.current !== request,
        onStatus: setStatus,
      });
    } catch (error) {
      if (restarting.current === request) notify(error.message);
    } finally {
      if (restarting.current === request) restarting.current = null;
    }
  };
  const cancelAutomaticExit = () => {
    quitAfterStop.current = null;
    setQuitting(null);
  };
  // Once stopping has succeeded, an account lock or native close failure
  // must retry only the final handoff. The guest may already be stopped.
  const closeWindow = async () => {
    const request = {};
    quitAfterStop.current = request;
    setQuitting({ closing: true, error: "" });
    try {
      await native("quitNow");
      setQuitting(null);
    } catch (error) {
      setQuitting({ closing: true, error: error.message });
    } finally {
      if (quitAfterStop.current === request) quitAfterStop.current = null;
    }
  };
  const stopAndQuit = async () => {
    // A stop joins an existing stop job. Revoke the original caller's
    // permission to restart before both waiters observe the VM stopping.
    restarting.current = null;
    const request = {};
    quitAfterStop.current = request;
    setQuitting({ error: "" });
    try {
      await stopAndExit({
        stop: (signal) => api("/stop", {}, undefined, {}, { signal }),
        readStatus: async (signal) => withLeaseClock(await api("/status", undefined, undefined, {}, { signal })),
        exit: closeWindow,
        isCancelled: () => quitAfterStop.current !== request,
        onStatus: setStatus,
      });
    } catch (error) {
      if (quitAfterStop.current === request) {
        quitAfterStop.current = null;
        setQuitting({ error: error.message });
      }
    }
  };
  useEffect(() => {
    let live = true,
      timer,
      inflight = null,
      queued = null;
    // The last terminal list, read again only when the status reports that
    // it changed (see terminalListDue).
    let terminalItems = null, terminalRevision, terminalPolls = 0, cachedVersion = 0;
    const run = async (force) => {
      clearTimeout(timer);
      let jobRunning = false;
      try {
        // The lease is kept on this window's clock (safety-state.mjs withLeaseClock).
        const next = withLeaseClock(await api("/status"));
        if (!live) return;
        jobRunning = next.job.running;
        setStatus(previous => keepSame(previous, next));
        // An event stream the browser closed for good (it answered with an
        // error while its controller restarted) is opened again.
        if (next.ready && browserStreamClosed.current) { browserStreamClosed.current = false; setBrowserStreamEpoch(epoch => epoch + 1); }
        // Older polls can still report the previous job. A new stop job
        // supersedes start, so waiting solely for the start ID can strand Home.
        setStartRequest(pending => pending?.id && next.job.id &&
          (pending.id === next.job.id || pending.previous !== next.job.id) ? null : pending);
        setConnectionError("");
        if (
          !next.job.running &&
          next.job.id &&
          lastJob.current !== next.job.id
        ) {
          lastJob.current = next.job.id;
          await refreshSettings();
          if (next.job.kind === "guest-install" && !next.job.error) {
            const install = await api("/environment/guest-systems");
            if (live && install.activate) setGuestSystem(previous => ({ ...previous, activate:true }));
          }
          // A clear reports its outcome in the browser data window that runs it.
          // A failed agent job says so in its row (Settings → 其他客户端); a toast would say it twice.
          if (next.job.error && next.job.kind !== "browser-clear" && !/^agent-(install|update|remove):/.test(next.job.kind || "")) notify(next.job.error);
        }
        if (next.ready) {
          const supportsBrowser = guestCapability(next, "browser");
          const browserAtPoll = browserSnapshot.current;
          const fetchBrowser = supportsBrowser && !next.environment_update_required &&
            (!browserStreamReady.current || !initialized.current || browserAtPoll.tabs.some(tab => tab.pendingLogin));
          if (!supportsBrowser) setBrowserError("");
          terminalPolls++;
          const version = terminalListVersion.current;
          const readTerminals = terminalListDue({ force, cached: Boolean(terminalItems) && cachedVersion === version,
            revision: next.terminals_revision, lastRevision: terminalRevision, polls: terminalPolls });
          const [browserResult, fetched] = await Promise.all([
            fetchBrowser ? api("/browser/tabs").then(result => {
              if (live) setBrowserError("");
              return result;
            }).catch(error => {
              if (live && browserSnapshot.current === browserAtPoll) setBrowserError(next.guest_system === "macos" ? "请在环境设置中同步 macOS 组件，并确认已登录客机图形账户。" : error.message);
              return null;
            }) : null,
            readTerminals ? api("/terminals") : null,
          ]);
          if (!live) return;
          if (fetched) {
            cachedVersion = version;
            terminalItems = fetched;
            terminalRevision = next.terminals_revision;
            terminalPolls = 0;
          }
          const t = terminalItems;
          const legacyMetadata = readLocal(clientStorageKey("cage-tab-layout"), {})[next.environment_identity_directory || next.environment_directory || next.workspace] || {};
          for (const item of t) {
            if (!live || terminalListVersion.current !== version) break;
            const saved = legacyMetadata["terminal:" + item.id];
            if (!item.cli_session_id || item.metadata_set || !saved || (!saved.title && !saved.pinned)) continue;
            try {
              const updated = await api("/terminals/" + item.id + "/metadata", {
                ...(saved.title ? {title:saved.title} : {}), pinned:Boolean(saved.pinned),
              });
              Object.assign(item, {title:updated.title, custom_title:updated.custom_title, pinned:updated.pinned, metadata_set:true});
            } catch { /* Keep the existing local label until the host accepts it. */ }
          }
          if (!live) return;
          if (terminalListVersion.current !== version) {
            // Refresh before reconciling tabs or attempting terminal recovery.
            refreshStatus.current?.();
            return;
          }
          const b = !supportsBrowser ? { tabs: [] }
            : browserAfterPoll(browserAtPoll, browserSnapshot.current, browserResult);
          browserSnapshot.current = b;
          setLoginReturns(previous => extendLoginReturns(previous, b.tabs));
          setBrowser(previous => keepSame(previous, b));
          const all = [
            ...b.tabs,
            ...t.map((item) => ({
              ...item,
              id: "terminal:" + item.id,
              sessionId: item.id,
              terminalKind: item.kind,
              kind: "terminal",
            })),
          ];
          setTabs((previous) => {
            const map = new Map(all.map((item) => [item.id, item]));
            return reuseItems(previous, [
              ...previous
                .filter((item) => map.has(item.id) || item.pending)
                .map((item) => map.get(item.id) || item),
              ...all.filter((item) => !previous.some((p) => p.id === item.id)),
            ]);
          });
          const focused = terminalFocus.current;
          if (fetched && focused?.terminal) {
            const recovery = terminalFocusAction(focused, t);
            if (recovery.terminal && (!initialized.current || recovery.terminal.id !== focused.terminal)) {
              showTerminal(recovery.terminal);
              initialized.current = true;
              browserIds.current = new Set(b.tabs.map((item) => item.id));
              return;
            }
            if (recovery.recover && recoveryAttempt.current !== focused) {
              recoveryAttempt.current = focused;
              void openSessionTerminal({ id: recovery.recover }, focused).then((message) => {
                if (!live || terminalFocus.current !== focused || !message) return;
                setTerminalRecoveryNotice(message);
              });
              return;
            }
            if (recovery.missing) {
              goHome();
              setTerminalRecoveryNotice("上次的终端进程已结束，无法恢复。");
            }
          }
          if (!browserDismissed.current && initialized.current && b.active && b.active !== activeRef.current && !browserIds.current.has(b.active)) {
            setDesktopOpen(false);
            setHome(false);
          }
          // A terminal still being created is not on the server yet.
          const listed = all.some((item) => item.id === activeRef.current) || isPendingTerminal(activeRef.current);
          if (
            !activeRef.current ||
            !listed ||
            (!browserDismissed.current && initialized.current &&
              b.active &&
              !browserIds.current.has(b.active))
          ) {
            if (browserDismissed.current && !listed) setHome(true);
            // Let split reconciliation promote the remaining pane on close.
            if (!layoutRef.current.other || listed)
              acceptBrowserActive(b.active || all[0]?.id || "");
          }
          browserIds.current = new Set(b.tabs.map((item) => item.id));
          initialized.current = true;
        }
      } catch (e) {
        if (live) setConnectionError(e.message);
      } finally {
        if (live) {
          // While a job runs (start, stop, checks) the page follows it closely:
          // the status handler reads local state only (container state and
          // Windows components are cached server-side), audit LC-1.
          // When idle and hidden, stop scheduling timers; the visibility effect
          // triggers an immediate refresh as soon as the window is shown again.
          const nextDelay = statusPollDelay({ jobRunning, windowVisible: windowVisibleRef.current });
          if (nextDelay !== null) timer = setTimeout(poll, nextDelay);
        }
      }
    };
    // Timer polls join one in flight. A requested refresh (after an action
    // or when the window is shown) runs a fresh poll once it has finished.
    const poll = (force = false) => {
      if (!live) return Promise.resolve();
      if (!inflight) {
        inflight = run(force).finally(() => { inflight = null; });
        return inflight;
      }
      if (!force) return inflight;
      queued ||= inflight.then(() => { queued = null; return poll(true); });
      return queued;
    };
    (async () => {
      try {
        const token = location.hash.slice(1);
        if (token) {
          await api("/session", { token });
          history.replaceState(null, "", location.pathname);
        }
        const config = await api("/settings");
        window.dispatchEvent(new Event("cage-session-ready"));
        if (!live) return;
        setSettings(config);
        try {
          const proxyState = await api("/proxy");
          if (!live) return;
          setProxy(proxyState);
        } catch {
          // Network settings remain available when the core cannot be read.
        }
        refreshStatus.current = () => poll(true);
        await poll(true);
      } catch (e) {
        if (live) setFatal(e.message);
      }
    })();
    return () => {
      live = false;
      refreshStatus.current = null;
      clearTimeout(timer);
    };
  }, []);
  useEffect(() => {
    if (windowVisible) refreshStatus.current?.();
  }, [windowVisible]);
  useEffect(() => {
    if (!settings || !status || fatal || connectionError || launchAcknowledged.current || !nativeAvailable()) return;
    // Effects run after the workbench render commits. HTML navigation alone
    // cannot confirm a successful upgrade when session/API startup failed.
    let live = true;
    native("workbenchReady").then((accepted) => {
      if (live && accepted === true) launchAcknowledged.current = true;
    }).catch(() => {});
    return () => { live = false; };
  }, [settings, status, fatal, connectionError]);
  useEffect(() => {
    if (!status?.ready || !browserAvailable) return;
    let live = true;
    const stream = new EventSource(runtimeURL("/browser/events"));
    const generation = ++browserStreamGeneration.current;
    let lastHeartbeat = Date.now();
    let watchdog;
    const armWatchdog = () => {
      clearTimeout(watchdog);
      watchdog = setTimeout(() => {
        if (!live || browserStreamGeneration.current !== generation) return;
        if (!browserStreamExpired(lastHeartbeat)) {
          armWatchdog();
          return;
        }
        // A half-open TCP connection can stay OPEN forever. Close only this
        // generation, let the status poll fetch a complete snapshot, then
        // reconnect through the epoch effect without an old timer touching it.
        browserStreamReady.current = false;
        stream.close();
        setBrowserStreamEpoch(epoch => epoch + 1);
        refreshStatus.current?.();
      }, browserHeartbeatTimeout);
    };
    const isCurrentStream = () => live && browserStreamGeneration.current === generation;
    const noteHeartbeat = () => {
      if (!isCurrentStream()) return;
      lastHeartbeat = Date.now();
      browserStreamReady.current = true;
      browserStreamClosed.current = false;
      armWatchdog();
    };
    stream.addEventListener("clipboard", (event) => {
      if (!isCurrentStream()) return;
      remote.current?.receiveCopy?.(JSON.parse(event.data));
    });
    stream.addEventListener("heartbeat", noteHeartbeat);
    stream.onopen = noteHeartbeat;
    stream.onerror = () => {
      if (!isCurrentStream()) return;
      browserStreamReady.current = false;
      if (stream.readyState === EventSource.CLOSED) browserStreamClosed.current = true;
    };
    armWatchdog();
    stream.onmessage = (event) => {
      if (!isCurrentStream()) return;
      const b = browserAfterEvent(browserSnapshot.current, JSON.parse(event.data));
      setBrowserError("");
      // A CLI broadcast identifies neither terminal nor attempt. Only the
      // matching HTTP reply can select Firefox or report a device-login retry.
      if (b.desktopFocus === true && (b.desktopApp !== "firefox" || (!isCloudWorkbench() && b.deviceLogin !== true))) {
        // Older guests omit deviceLogin, so keep their pending CLI return.
        if (document.querySelector('[aria-modal="true"], .settings-page, [data-browser-dialog]')) {
          notify(b.desktopApp === "firefox" ? "请在 Firefox 中继续授权。" : "请返回 ChatGPT / Codex 查看登录结果。");
        } else {
          showDesktop(b.desktopApp, b.retryLogin === true, b.deviceLogin === false ? "" : undefined, true);
        }
      }
      const previousPair = browserSnapshot.current.split;
      const local = layoutRef.current;
      if (previousPair && !b.split && [local.active, local.other].includes(previousPair.left) &&
          [local.active, local.other].includes(previousPair.right)) {
        const survivor = b.tabs.some(tab => tab.id === local.active) ? local.active : local.other;
        setLayout({ active: survivor });
      }
      browserSnapshot.current = b;
      setBrowser((previous) => ({ ...previous, ...b }));
      setTabs((previous) => {
        const map = new Map(b.tabs.map((t) => [t.id, t]));
        return [
          ...previous
            .filter((t) => t.kind === "terminal" || map.has(t.id))
            .map((t) => map.get(t.id) || t),
          ...b.tabs.filter((t) => !previous.some((p) => p.id === t.id)),
        ];
      });
      // Chromium login tabs do not expose native_window in publicState. The
      // login flag is the authoritative browser-agent classification; requiring
      // native_window left Windows WebView2 users staring at the old pane while
      // the OAuth page stayed behind it.
      const focusLogin = browserFocusIsLogin(b);
      if (focusLogin || (b.focus && b.desktopLink === true)) browserDismissed.current = false;
      setLoginReturns(previous => extendLoginReturns(previous, b.tabs));
      if (!browserDismissed.current && b.active && b.focus) {
        setDesktopOpen(false);
        setHome(false);
      }
      if (
        b.active &&
        ((!browserDismissed.current && b.focus) ||
          !activeRef.current ||
          (!layoutRef.current.other && !activeRef.current.startsWith("terminal:") &&
            !b.tabs.some(tab => tab.id === activeRef.current && tab.pendingLogin)))
      )
        acceptBrowserActive(b.active);
      browserIds.current = new Set(b.tabs.map((t) => t.id));
    };
    return () => {
      live = false;
      clearTimeout(watchdog);
      browserStreamReady.current = false;
      stream.close();
    };
  }, [status?.ready, browserAvailable, browserStreamEpoch, debianDesktop, pairedDesktop]);
  useEffect(() => {
    if (current && current.kind !== "terminal")
      lastBrowserTab.current = current.id;
    document.title =
      (current?.title && current.title !== "新标签页"
        ? current.title + " · "
        : "") + "Codex Cage";
    if (active && !current?.incognito) localStorage.setItem(clientStorageKey("cage-active"), active);
  }, [current?.url, current?.title, current?.incognito, active]);
  useEffect(() => {
    if (!toast) return;
    const timer = setTimeout(() => setToast(""), toastAction?.text === toast ? 12000 : 4500);
    return () => clearTimeout(timer);
  }, [toast, toastAction]);
  // "在本机终端中打开": the desktop app only, loaded apart from the first chunk.
  useEffect(() => {
    if (!getClientContext().desktop_gateway) return;
    let live = true;
    import("./local-terminal-open.mjs")
      .then(module => module.localTerminalOpener(() => live && setLocalTerminalShown(n => n + 1)))
      .then(opener => live && setLocalTerminal(opener))
      .catch(() => {});
    return () => { live = false; };
  }, []);
  useEffect(() => {
    if (!tailnetLogin) return;
    if (!status?.ready || managementPage || showHome || desktopOpen) {
      setTailnetLogin(null);
      return;
    }
    if (settingsOpen) return;
    const controller = new AbortController();
    let timer;
    const check = async () => {
      try {
        const state = await api("/tailscale", undefined, undefined, {}, { signal: controller.signal });
        if (controller.signal.aborted) return;
        if (!state.enabled) { setTailnetLogin(null); return; }
        if (["Running", "NeedsMachineAuth"].includes(state.backend) || state.return_id && state.return_id !== tailnetLogin.returnID) {
          setTailnetLogin(null);
          setManagementPage("tailscale");
          return;
        }
      } catch { /* A temporary connection failure can recover during authorization. */ }
      if (!controller.signal.aborted) timer = setTimeout(check, 1500);
    };
    void check();
    return () => { controller.abort(); clearTimeout(timer); };
  }, [tailnetLogin, managementPage, settingsOpen, desktopOpen, showHome, status?.ready]);
  const managementPageGroup = isAccountsPage ? "accounts" : managementPage;
  useEffect(() => {
    if (!managementPageGroup) return;
    document.getElementById(managementPageGroup + "-title")?.focus();
    const close = () => {
      if (!document.querySelector('[role="dialog"], .settings-page')) setManagementPage("");
    };
    document.addEventListener("cage-close-modal", close);
    return () => document.removeEventListener("cage-close-modal", close);
  }, [managementPageGroup]);
  // Audio resume or a visibility change can commit a render in an earlier
  // capture listener. Replacing ours mid-dispatch skips that keystroke. Keep
  // one registration per window and read the latest committed pane and menu.
  const onWorkbenchKey = React.useEffectEvent(
    (event) => {
      if (originalWindow && event.target.closest?.(".remote-view") && !settingsOpen && !managementPage &&
        !chatgptDirectoryOpen && !document.querySelector("[data-browser-dialog], [data-environment-dialog]")) return;
      // Workbench shortcuts can stop the event before remote input sees it.
      window.dispatchEvent(new Event("cage-input-interrupted"));
      if (document.querySelector("[data-environment-dialog]") || !primaryModifier(event)) return;
      const k = event.key.toLowerCase();
      if (document.querySelector("[data-browser-dialog], .mac-login-fullscreen") || chatgptDirectoryOpen) {
        if (k === "w") {
          event.preventDefault();
          event.stopImmediatePropagation();
          document.dispatchEvent(new Event("cage-close-modal"));
        }
        return;
      }
      if (dialog) {
        if (k === "w") {
          event.preventDefault();
          event.stopImmediatePropagation();
          void finishDialog(false);
        }
        return;
      }
      // Inside either desktop app even Ctrl+, belongs to the guest. The
      // workbench settings shortcut remains available from its own chrome.
      if (desktopOpen && event.target.closest?.(".remote-view")) return;
      if (k === "," && !projectDialog && !rename) {
        event.preventDefault();
        event.stopImmediatePropagation();
        openSettings();
        return;
      }
      if (
        settingsOpen ||
        managementPage ||
        transfer ||
        details ||
        safetyOpen ||
        projectDialog ||
        chatgptDirectoryOpen ||
        terminalChoice ||
        rename
      ) {
        if (k === "w") {
          event.preventDefault();
          event.stopImmediatePropagation();
          document.dispatchEvent(new Event("cage-close-modal"));
        }
        return;
      }
      // The native menu reserves this one chord even while xterm has
      // focus. Never let its Enter reach a shell with an unfinished command.
      if (k === "enter" && event.shiftKey && !event.altKey && (!desktopOpen || dockOpen && desktopTerminalFocused)) {
        event.preventDefault();
        event.stopImmediatePropagation();
        if (!event.repeat && running && !busy) {
          if (desktopOpen) void createTerminal(contentWorkspace, "shell", undefined, undefined, true).catch(error => notify(error.message));
          else newTerminalHere();
        }
        return;
      }
      // A focused terminal owns its other modifier chords. Ctrl+L, Ctrl+D, and
      // Ctrl+W are shell commands there, so the workbench must not turn them
      // into address-bar, favorite, or tab-close actions.
      if (event.target.closest?.(".terminal-view")) return;
      if (macGuest && !showHome && !desktopOpen && !terminal && event.target.closest?.(".mac-claude-frame")) return;
      let handle;
      if (k === "o") {
        event.preventDefault();
        event.stopImmediatePropagation();
        if (event.shiftKey) {
          document.dispatchEvent(new Event("cage-show-favorites"));
          return;
        }
        if (projectsAvailable && !busy && running) setProjectDialog({ path: "" });
        return;
      }
      if (k === "t" && !event.shiftKey) handle = newPage;
      if (k === "n" && event.shiftKey) handle = () => openBrowserPage(undefined, true);
      if (k === "d") handle = () => document.dispatchEvent(new Event("cage-add-favorite"));
      if (event.shiftKey && (k === "backspace" || k === "delete") && browserAvailable && status?.ready && !busy && !terminal && !desktopOpen) handle = () => openBrowserData({ view: "clear", tab: liveBrowser });
      if (k === "l")
        handle = () => {
          const input = [...document.querySelectorAll("[data-browser-tab]")].find(node => node.dataset.browserTab === active)?.querySelector(".address-bar input");
          input?.focus();
          input?.select();
        };
      if (k === "w" && !desktopOpen) {
        if (showHome) {
          event.preventDefault();
          event.stopImmediatePropagation();
          return;
        }
        if (current) handle = () => closeTab(current);
      }
      if (/^[1-9]$/.test(k)) {
        const tab = k === "9" ? switchTabs.at(-1) : switchTabs[Number(k) - 1];
        if (tab) handle = () => select(tab.id);
      }
      if (event.shiftKey && ["[", "]", "{", "}"].includes(k)) {
        const direction = ["[", "{"].includes(k) ? -1 : 1,
          at = switchTabs.findIndex((t) => t.id === active),
          tab =
            switchTabs[
              (at + direction + switchTabs.length) % switchTabs.length
            ];
        if (tab) handle = () => select(tab.id);
      }
      if (handle) {
        event.preventDefault();
        event.stopImmediatePropagation();
        if (
          !busy &&
          (status?.ready ||
            (k === "w" && terminal))
        )
          void handle();
      }
    },
  );
  useEffect(() => {
    const key = event => onWorkbenchKey(event);
    window.addEventListener("keydown", key, true);
    return () => window.removeEventListener("keydown", key, true);
  }, []);
  useEffect(() => {
    window.cageEditAction = (command) => {
      if (document.querySelector(".mac-login-fullscreen, [data-browser-dialog]") || chatgptDirectoryOpen) return false;
      if (
        settingsOpen ||
        managementPage ||
        transfer ||
        dialog ||
        details ||
        safetyOpen ||
        projectDialog ||
        terminalChoice ||
        rename ||
        showHome
      )
        return false;
      if (dockOpen && desktopTerminalFocused)
        return terminalControls.current.get(desktopTerminal)?.edit(command) || false;
      if (terminal)
        return terminalControls.current.get(current.id)?.edit(command) || false;
      return (desktopOpen ? desktopRemote : remote).current?.edit(command) || false;
    };
    window.cageWorkbenchCanQuit = () => Boolean(status && !connectionError && !fatal && !document.querySelector("[data-environment-dialog]"));
    window.cageWorkbenchAction = async (command) => {
      if (originalWindow && !settingsOpen && !managementPage && !chatgptDirectoryOpen &&
        !document.querySelector("[data-browser-dialog], [data-environment-dialog]") &&
        ["openProject", "newTab", "newTerminal", "closeTab", "settings"].includes(command)) {
        desktopRemote.current?.forwardHostShortcut(command);
        return;
      }
      window.dispatchEvent(new Event("cage-input-interrupted"));
      if (document.querySelector(".mac-login-fullscreen")) {
        if (command === "closeTab" || command === "quit") document.dispatchEvent(new Event("cage-close-modal"));
        if (command !== "quit") return;
      }
      if (document.querySelector("[data-environment-dialog]")) {
        if (command === "closeTab") document.dispatchEvent(new Event("cage-close-modal"));
        return;
      }
      if (command === "settings") {
        if (!projectDialog && !rename && !dialog) openSettings();
        return;
      }
      if (storageRecovery && ["openProject", "newTab", "newTerminal"].includes(command)) {
        openSettings("project");
        return;
      }
      if (command === "openProject") {
        if (
          projectsAvailable &&
          !busy &&
          running &&
          !settingsOpen &&
          !managementPage &&
          !dialog &&
          !projectDialog &&
          !chatgptDirectoryOpen &&
          !rename
        )
          setProjectDialog({ path: "" });
        return;
      }
      if (
        (settingsOpen || managementPage || dialog || projectDialog || chatgptDirectoryOpen || terminalChoice || rename) &&
        ["newTab", "newTerminal"].includes(command)
      )
        return;
      if (command === "newTab" && status?.ready) await newPage();
      if (command === "newTerminal" && status?.vm_running && !busy) {
        if (desktopOpen && pairedDesktop && contentWorkspace)
          await createTerminal(contentWorkspace, "shell", undefined, undefined, true);
        else await newTerminalHere();
      }
      if (command === "closeTab") {
        if (document.querySelector("[data-browser-dialog], .mac-login-fullscreen") || chatgptDirectoryOpen) {
          document.dispatchEvent(new Event("cage-close-modal"));
          return;
        }
        if (dialog) {
          void finishDialog(false);
        } else if (
          settingsOpen ||
          managementPage ||
          transfer ||
          details ||
          safetyOpen ||
          projectDialog ||
          chatgptDirectoryOpen ||
          terminalChoice ||
          rename
        )
          document.dispatchEvent(new Event("cage-close-modal"));
        else if (dockOpen && desktopTerminalFocused) hideDock();
        else if (desktopOpen) setDesktopOpen(false);
        else if (macGuest && current && !terminal && !showHome) remote.current?.closeNativeTab?.();
        else if (!showHome && current) await closeTab(current);
      }
      if (command === "quit") {
        if (quitAfterStop.current) return;
        if (isRemoteClient() || (!connectionError && !fatal && status?.vm_running === false && !busy)) {
          await closeWindow();
          return;
        }
        if (connectionError || fatal) {
          setDialog({
            title: "退出 Codex Cage",
            body: "工作台连接已中断，暂时无法确认环境状态。仍在运行的后台任务会继续。",
            confirm: "仅退出桌面应用",
            resolve: (confirmed) => confirmed && closeWindow(),
          });
          return;
        }
        setDialog({
          title: "退出 Codex Cage",
          body: "退出前请保存文件和设置。可以保留环境，让后台任务继续运行；下次打开会重新连接。",
          confirm: "停止环境并退出",
          secondary: "保留运行并退出",
          resolve: async (result) => {
            if (result === "secondary") {
              await closeWindow();
            } else if (result) {
              await stopAndQuit();
            }
          },
        });
      }
    };
    return () => {
      delete window.cageWorkbenchAction;
      delete window.cageWorkbenchCanQuit;
      delete window.cageEditAction;
    };
  }, [
    status,
    settingsOpen,
    managementPage,
    safetyOpen,
    details,
    transfer,
    dialog,
    current,
    tabs,
    busy,
    active,
    connectionError,
    fatal,
    projectDialog,
    rename,
    showHome,
    savedTabs,
    selectedProject,
    previewLinks,
    macGuest,
    desktopOpen,
    originalWindow,
    desktopApp,
    desktopTerminal,
    desktopTerminalFocused,
    dockOpen,
    terminalChoice,
    chatgptDirectoryOpen,
  ]);
  const project = projectName(contentWorkspace, groups);
  const tabLayoutKey = status?.environment_identity_directory || status?.environment_directory || status?.workspace;
  const metadata = { ...(savedTabs[tabLayoutKey] || {}), ...(privateTabMetadata[tabLayoutKey] || {}) };
  for (const tab of tabs) {
    if (tab.cli_session_id && tab.metadata_set) metadata[tab.id] = {
      ...metadata[tab.id], title:tab.custom_title || tab.title, pinned:Boolean(tab.pinned),
    };
  }
  const numberSessions = sessions => sessions.filter(isCodexSession).map(session => ({
    ...session, codexAccountLabel: codexSessionAccountLabel(session, codexProfiles.accounts),
  }));
  const displayTabs = orderedTabs(tabs, metadata).map((tab) => {
    const source = sourceOf(tab);
    if (tab.kind === "editor" && tab.workspace) return { ...tab, ...projectTabContext(tab.workspace, groups) };
    if (source) {
      const context = projectTabContext(source.workspace, groups);
      return { ...tab, ...context, title: context.projectLabel + " · " + (tab.title || "本地预览") };
    }
    const agentSpec = tab.agent_id ? agentCatalog.byId.get(tab.agent_id)?.spec : null;
    const isT3 = tab.kind !== "terminal" && isT3CodeTab(tab, t3code);
    const isMP = tab.kind !== "terminal" && !isT3 && isMagpieTab(tab, magpie);
    const codexLabel = codexTerminalLabel(tab, codexProfiles.accounts);
    if (!codexLabel && !agentSpec && !isT3 && !isMP) return tab;
    return {
      ...tab,
      ...(codexLabel ? { claudeLabel: "Codex · " + codexLabel } : {}),
      ...(agentSpec ? {
        agentGlyph: agentSpec.glyph,
        agentAccentColor: agentSpec.accent_color,
      } : {}),
      ...(isT3 ? { isT3Code: true } : {}),
      ...(isMP ? { isMagpie: true } : {}),
    };
  });
  const activeIsT3Code = Boolean(!desktopOpen && !showHome && !managementPage && current && isT3CodeTab(current, t3code));
  const activeIsMagpie = Boolean(!desktopOpen && !showHome && !managementPage && current && !activeIsT3Code && isMagpieTab(current, magpie));
  const activeIsHerdr = Boolean(!desktopOpen && !showHome && !managementPage && current?.kind === "terminal" && current.terminalKind === "herdr");
  const browserTabs = displayTabs.filter((tab) => tab.kind !== "terminal");
  const switchTabs =
    terminal && !showHome
      ? displayTabs.filter(
          (tab) =>
            tab.kind === "terminal" && tab.workspace === current.workspace,
        )
      : dualBrowser ? browserTabs.filter(tab => current.id === rightId ? tab.id === rightId : tab.id !== rightId) : browserTabs;
  const renameTab = (tab) => !tab.pending &&
    setRename({ id: tab.id, title: tabName({ ...tab, incognito: false }, metadata, project) });
  const updateSharedMetadata = async (tab, changes) => {
    const updated = await api("/terminals/" + tab.sessionId + "/metadata", changes);
    terminalListVersion.current++;
    setTabs(list => list.map(item => item.id === tab.id ? {
      ...item, title:updated.title, custom_title:updated.custom_title, pinned:updated.pinned, metadata_set:true,
    } : item));
  };
  const pinTab = (id) => {
    if (isPendingTerminal(id)) return;
    const tab = tabs.find(tab => tab.id === id);
    if (tab?.cli_session_id) {
      void updateSharedMetadata(tab, {pinned:!metadata[id]?.pinned}).catch(error => notify(error.message));
      return;
    }
    changeTabMetadata({
      ...metadata,
      [id]: { ...metadata[id], pinned: !metadata[id]?.pinned },
    });
  };
  const persist = (key, value, setter) => {
    try {
      localStorage.setItem(clientStorageKey(key), JSON.stringify(value));
      setter(value);
    } catch {
      notify("未能保存界面偏好，请检查本地存储空间。");
    }
  };
  const changeTabMetadata = (next) => {
    const currentPrivateIDs = new Set(tabs.filter(tab => tab.incognito).map(tab => tab.id));
    const privateIDs = new Set([...currentPrivateIDs, ...Object.keys(privateTabMetadata[tabLayoutKey] || {}).filter(id => id !== "order" && id !== "sessionOrder")]);
    const persistent = Object.fromEntries(Object.entries(next).filter(([id]) => !privateIDs.has(id)));
    if (next.order) persistent.order = next.order.filter(id => !privateIDs.has(id) && tabs.some(tab => tab.id === id));
    setPrivateTabMetadata(previous => ({ ...previous, [tabLayoutKey]: {
      ...Object.fromEntries(Object.entries(next).filter(([id]) => currentPrivateIDs.has(id))),
      ...(next.order ? { order: next.order } : {}),
    } }));
    persist(
      "cage-tab-layout",
      { ...savedTabs, [tabLayoutKey]: persistent },
      setSavedTabs,
    );
  };
  const reorder = (from, to, scopeOrder) => {
    if (scopeOrder) {
      const ids = new Set(scopeOrder);
      let index = 0;
      const order = displayTabs.map((tab) => ids.has(tab.id) ? scopeOrder[index++] : tab.id);
      changeTabMetadata({ ...metadata, order });
      return;
    }
    if (from === to) return;
    const order = displayTabs.map((tab) => tab.id).filter((id) => id !== from);
    order.splice(order.indexOf(to), 0, from);
    changeTabMetadata({ ...metadata, order });
  };
  const openedProject = async (path) => {
    await refreshSettings();
    await refreshStatus.current?.();
    desktopFocusRevision.current++;
    setSelectedProject(path);
    setProjectDialog(null);
    setManagementPage("");
    setDesktopOpen(false);
    goHome();
  };
  useEffect(() => {
    if (!workspace) return;
    // Validate a remembered project against the current environment before it
    // can become the context for files or a newly started terminal.
    setSelectedProject(workspace);
    try { localStorage.setItem(clientStorageKey("cage-project"), JSON.stringify(workspace)); }
    catch { /* Project selection remains usable in this window. */ }
  }, [workspace]);
  const finishDialog = async (value) => {
    if (!dialog || dialog.pending) return;
    if (value === true && dialog.submit) {
      setDialog({ ...dialog, pending: true, error: "" });
      try { await dialog.submit(); }
      catch (error) {
        setDialog({ ...dialog, pending: false, error: error.message });
        return;
      }
    }
    const resolve = dialog.resolve;
    setDialog(null);
    resolve(value);
  };
  const sidebarButton = side => sidebarCollapsed && side !== "right" &&
    <ExpandSidebar onClick={() => persist("cage-sidebar-collapsed", false, setSidebarCollapsed)} />;
  const expandButton = tab => split && tab && <ExpandPane onClick={() => {
    setLayout({ active: tab.id });
    void select(tab.id);
  }} />;
  const focusHeader = tab => {
    if (desktopOpen && tab?.id === desktopTerminal) {
      setDesktopTerminalFocused(true);
      desktopRemote.current?.releaseKeys();
      return;
    }
    if (tab && tab.id !== activeRef.current) void select(tab.id, false);
  };
  const terminalHeader = tab => {
    const path = tab?.workspace || workspace;
    const detail = codexTerminalDetail(tab, codexProfiles.accounts);
    const location = split && tab ? `heading-${tab.id}` : "heading";
    // A bound Codex terminal: its account and state, stop, rename, pin and reopen.
    const codexBound = isCodexTab(tab) && tab.cli_session_id;
    return <TerminalHeader tab={tab} project={projectName(path, groups)} metadata={metadata}
      contentWorkspace={path} terminalDetail={codexBound ? <CodexTerminalDetail store={sessionList} tab={tab}
        label={codexTerminalLabel(tab, codexProfiles.accounts)} /> : detail} terminalDetailHint={detail}
      receipts={tab && <ReceiptButton key={tab.id} entries={receipts.forTab(tab)} clear={() => receipts.clear(tab)} />}
      busy={busy} onHome={goHome}
      sidebarButton={sidebarButton(paneSide(tab?.id))} exitButton={codexBound ? <>
        <CodexTerminalActions store={sessionList} tab={tab} pinned={Boolean(metadata[tab.id]?.pinned)} busy={busy}
          onPin={() => pinTab(tab.id)} onRename={() => renameTab(tab)}
          onReopen={() => openSessionTerminal({ id: tab.cli_session_id, provider: "codex", workspace: tab.workspace, title: tab.title })} />
        {expandButton(tab)}</> : expandButton(tab)}
      location={location} triggerRef={!tab || tab.id === active ? terminalTrigger : undefined}
      menu={terminalMenuAt(location)} onClose={() => closeTab(tab)} />;
  };
  const recoverEditor = async tab => {
    if (!(await confirm({ title: "重启编辑器？", body: "请先保存文件。浏览器、终端和环境会继续运行。", confirm: "重启编辑器" }))) return;
    setRecoveringEditor(true);
    try { await api("/browser/editor-restart", { workspace: tab.workspace || workspace }); notify("编辑器已恢复"); }
    catch (error) { notify(error.message); }
    finally { setRecoveringEditor(false); }
  };
  const paneTabs = tab => !dualBrowser ? browserTabs : browserTabs.filter(item =>
    item.id === tab.id || (tab.id === leftId && item.id !== rightId));
  const browserHeader = tab => {
    const source = sourceOf(tab);
    const isT3 = isT3CodeTab(tab, t3code);
    const isMP = !isT3 && isMagpieTab(tab, magpie);
    if (isT3 && t3code.focus_chrome !== false && !t3codeShowBrowserBar) {
      return <T3CodeHeader
        tab={tab}
        t3code={t3code}
        ready={status.ready}
        busy={busy}
        compact={split}
        sidebarButton={sidebarButton(paneSide(tab.id))}
        exitButton={expandButton(tab)}
        onReload={() => action("/browser/reload", { id: tab.id })}
        onOpenDirect={() => { void openT3Code("direct").catch(() => {}); }}
        onRestart={() => restartT3Code(tab)}
        onToggleBrowserBar={() => toggleT3CodeBrowserBar(tab.id, true)}
        onOfficialSettings={() => { void openT3Code("", "settings").catch(() => {}); }}
        onSettings={() => openSettings("t3code")}
        onClose={() => closeTab(tab)}
        menu={terminalMenuAt(split ? `heading-${tab.id}` : "heading")}
      />;
    }
    if (isMP && magpie.focus_chrome !== false && !magpieShowBrowserBar) {
      return <MagpieHeader
        tab={tab}
        magpie={magpie}
        ready={status.ready}
        busy={busy}
        compact={split}
        sidebarButton={sidebarButton(paneSide(tab.id))}
        exitButton={expandButton(tab)}
        onReload={() => action("/browser/reload", { id: tab.id })}
        onOpenDirect={() => { void openMagpie("direct").catch(() => {}); }}
        onOpenTUI={() => { void openMagpieTUI().catch((e) => notify(e.message)); }}
        onRestart={() => restartMagpie(tab)}
        onToggleBrowserBar={() => toggleMagpieBrowserBar(tab.id, true)}
        onOfficialSettings={() => { void openMagpie("workbench", "settings").catch(() => {}); }}
        onSettings={() => openSettings("agents")}
        onClose={() => closeTab(tab)}
        menu={terminalMenuAt(split ? `heading-${tab.id}` : "heading")}
      />;
    }
    return <BrowserHeader vault={passwordVault} onManageVault={() => openSettings("vault")} tab={tab} tabs={paneTabs(tab)} metadata={metadata}
      agentsById={agentCatalog.byId}
      onFocusT3CodeChrome={isT3 ? () => toggleT3CodeBrowserBar(tab.id, false) : undefined}
      onFocusMagpieChrome={isMP ? () => toggleMagpieBrowserBar(tab.id, false) : undefined}
      vertical={browserTabLayout === "vertical"}
      ready={status.ready} busy={busy} focused={active === tab.id} compact={split} splitDrag={splitDrag}
      sidebarButton={sidebarButton(paneSide(tab.id))} exitButton={expandButton(tab)}
      triggerRef={tab.id === active ? terminalTrigger : undefined}
      location={split ? `heading-${tab.id}` : "heading"} menu={terminalMenuAt(split ? `heading-${tab.id}` : "heading")}
      back={tab.kind !== "browser-settings" && (browser.split?.history?.[tab.id]?.back ?? (tab.id === browser.active && browser.back))}
      forward={tab.kind !== "browser-settings" && (browser.split?.history?.[tab.id]?.forward ?? (tab.id === browser.active && browser.forward))}
      action={action} onSelect={select} onClose={closeTab} onRename={renameTab} onPin={pinTab} onReorder={reorder}
      onNew={newPage} onNavigate={address => navigate(tab.id, address)} onOpen={openBrowserPage}
      onNewPrivate={() => openBrowserPage(undefined, true)} onNewRegular={() => openBrowserPage(undefined, false)}
      onSettings={openBrowserSettings}
      preview={source && {
        project: projectName(source.workspace, groups), path: source.workspace, title: tabName(source, metadata),
        ended: source.closed && !source.herdr_live,
        showTerminal: () => { void select(source.id); },
        showBoth: panes.includes(source) ? null : () => {
          setLayout({ active: tab.id, other: source.id, side: "left", followPreview: true });
          void select(tab.id);
        },
      }}
      onReturnToLogin={(() => {
        const terminal = loginReturnTerminal(loginReturns, tab.id, tabs);
        return terminal ? () => { void select(terminal.id); } : undefined;
      })()}
      onReload={() => tab.kind === "browser-settings" ? setBrowserSettingsRevision(value => value + 1) : action("/browser/reload", { id: tab.id })}
      onCloseBrowser={!dualBrowser || tab.id === rightId ? closeBrowser : undefined}
      downloads={downloads} onStatus={notify}
      onEditor={() => openEditor(tab.workspace || source?.workspace || workspace)} recoveringEditor={recoveringEditor}
      onRecover={() => recoverEditor(tab)} />;
  };
  const dialogs = (
    <>
      <BrowserDataHost tabs={browserTabs} timeZone={settings?.timezone || "UTC"} capabilityKey={`${getClientContext().connection_id || "disconnected"}:${status?.guest_system || ""}`} onSettings={openBrowserSettings} onInternal={openInternalPage} onVault={() => openSettings("vault")} />
      {dialog && (
        <Modal
          title={dialog.title}
          anchor={dialog.anchor}
          onClose={dialog.pending ? undefined : () => finishDialog(false)}
          footer={
            <>
              <button disabled={dialog.pending} onClick={() => finishDialog(false)}>取消</button>
              {dialog.secondary && (
                <button disabled={dialog.pending} onClick={() => finishDialog("secondary")}>
                  {dialog.secondary}
                </button>
              )}
              <button className={dialog.danger ? "danger-fill" : "primary"} disabled={dialog.pending} onClick={() => finishDialog(true)}>
                {dialog.pending ? dialog.pendingLabel : dialog.confirm}
              </button>
            </>
          }
        >
          <div className="modal-body">
            <p>{dialog.body}</p>
            {dialog.error && <div className="error-message" role="alert">{dialog.error}</div>}
          </div>
        </Modal>
      )}
      {quitting && (
        <Modal
          title={quitting.error ? "未能完成退出" : quitting.closing ? "正在退出 Codex Cage" : "正在停止环境"}
          onClose={quitting.closing && !quitting.error ? undefined : cancelAutomaticExit}
          footer={(!quitting.closing || quitting.error) &&
            <>
              <button onClick={cancelAutomaticExit}>
                {quitting.error ? "留在 Codex Cage" : "取消自动退出"}
              </button>
              {quitting.error && (
                <button className="primary" onClick={quitting.closing ? closeWindow : stopAndQuit}>
                  {quitting.closing ? "重试退出" : "重试停止并退出"}
                </button>
              )}
            </>
          }
        >
          <div
            className="modal-body"
            role={quitting.error ? "alert" : "status"}
          >
            <p>
              {quitting.error || (quitting.closing && "正在锁定本机会话并关闭窗口…") ||
                (connectionError
                  ? "正在恢复工作台连接，恢复后会继续确认停止结果。"
                  : "停止完成后 Codex Cage 会自动退出。取消自动退出只保留窗口，环境仍会停止。")}
            </p>
            {!quitting.error && !quitting.closing && (
              <p>
                <LoaderCircle size={16} className="spin" />{" "}
                {status?.job?.running
                  ? status.job.message
                  : "正在确认环境已停止…"}
              </p>
            )}
          </div>
        </Modal>
      )}
    </>
  );
  if (fatal)
    return (
      <>
        <div className="boot-screen">
          <Drawing name="plug" className="boot-drawing" />
          <h1>连接 Codex Cage 工作台</h1>
          <p>{fatal}</p>
          <p className="muted">
            请从 Codex Cage 应用打开，或在终端运行 <code>cage desktop</code>。
          </p>
          <button
            className="primary"
            onClick={() =>
              nativeAvailable() ? native("reconnect") : location.reload()
            }
          >
            重新连接
          </button>
        </div>
        {dialogs}
      </>
    );
  if (!status || !settings)
    return (
      <>
        <div className="boot-screen">
          <BrandMark size={56} />
          <h1>Codex Cage</h1>
          <p>
            <LoaderCircle size={16} className="spin" />
            正在连接工作区…
          </p>
        </div>
        {dialogs}
      </>
    );
  const locationLabel = status.network_error ? "出口待确认" :
    [status.safety?.exit_ip || status.location?.ip, status.location?.country, status.location?.city]
      .filter(Boolean).join(" · ") || "指定代理出口";
  const timezoneLabel = (settings.timezone || "") + (settings.auto_timezone ? " · 自动" : "");
  const showSurfaceSwitcher = !managementPage && !settingsOpen && !storageRecovery && pairedDesktop;
  const hideCageChrome = originalHome || originalWindow;
  const surface = desktopOpen ? desktopApp : browserShown ? "browser" : "";
  const changeDesktopSplit = (app, split) => {
    setDesktopSplit(split);
    try { localStorage.setItem(clientStorageKey("cage-desktop-split"), JSON.stringify(split)); }
    catch { notify("未能保存桌面布局，当前窗口仍可继续使用。"); }
    showDesktop(app);
  };
  const selectSurface = (next) => {
    if (next === "split") return changeDesktopSplit(desktopApp, true);
    if (next === "browser") {
      openBrowser();
      return;
    }
    showDesktop(next);
  };
  const openDesktopHomeEntry = (entry) => {
    if (entry === "browser") openBrowser();
    else changeDesktopSplit(entry === "firefox" ? "firefox" : "chatgpt", entry === "split");
  };
  const focusDesktop = () => {
    setDesktopTerminalFocused(false);
    desktopRemote.current?.focus();
  };
  const hideDock = () => {
    rememberProjectDock(dockTab, false);
    setDesktopTerminal("");
    setDesktopTerminalFocused(false);
    // Release terminal input before returning to a guest; commands keep running.
    window.dispatchEvent(new Event("cage-input-interrupted"));
    requestAnimationFrame(() => desktopRemote.current?.focus());
  };
  const openProjectTerminal = (forceNew = false) => {
    if (!contentWorkspace) { setProjectDialog({ path: "" }); return; }
    if (!desktopOpen) {
      const existing = tabs.find(tab => tab.kind === "terminal" && !tab.closed && !tab.pending && (!tab.terminalKind || tab.terminalKind === "shell") && projectPaths.includes(tab.workspace));
      if (!forceNew && existing) void select(existing.id);
      else void createTerminal(contentWorkspace, "shell").catch(error => notify(error.message));
      return;
    }
    if (!forceNew && dockOpen) { hideDock(); return; }
    const existing = !forceNew && (recalledProjectDock(contentWorkspace) || projectTerminals.findLast(tab =>
      !tab.closed && !tab.pending && (!tab.terminalKind || tab.terminalKind === "shell" || tab.terminalKind === "codex")));
    if (existing) {
      setDesktopTerminal(existing.id);
      setDesktopTerminalFocused(true);
      desktopRemote.current?.releaseKeys();
    } else void createTerminal(contentWorkspace, "shell", undefined, undefined, true).catch(error => notify(error.message));
  };
  const chooseProject = path => {
    if (path !== contentWorkspace) {
      desktopFocusRevision.current++;
      setDesktopTerminal(desktopOpen ? recalledProjectDock(path, true)?.id || "" : "");
      setDesktopTerminalFocused(false);
      window.dispatchEvent(new Event("cage-input-interrupted"));
      if (!desktopOpen) goHome();
    }
    setSelectedProject(path);
  };
  const toggleSidebar = (event, collapsed) => {
    persist("cage-sidebar-collapsed", collapsed, setSidebarCollapsed);
    // Toggling a docked sidebar removes the button under the pointer. Keep
    // typing in the selected guest, including Firefox beside the GPT header.
    if (event?.detail > 0 && pairedDesktop && desktopOpen && !settingsOpen && !managementPage && !sidebarDrawer())
      desktopRemote.current?.focus();
  };
  const expandDesktopSidebar = event => toggleSidebar(event, false);
  const openDesktopFromSidebar = (event, app) => {
    if (event?.detail > 0 && (app === "firefox" || pairedDesktop)) {
      event.currentTarget.blur();
      if (desktopOpen && desktopApp === app && !settingsOpen && !managementPage) desktopRemote.current?.focus();
    }
    showDesktop(app, app === "firefox" ? false : undefined);
  };
  const desktopPane = (app, paneActive, commands, jobs) => {
    const visible = paneActive && !settingsOpen && !managementPage;
    const focused = visible && app === desktopApp && !(dockOpen && desktopTerminalFocused);
    if (app === "firefox") return <Firefox
      status={status} active={paneActive} visible={visible} focused={focused} split={desktopSplit} commands={commands} jobs={jobs}
      remoteRef={firefoxRemote} onStatus={notify} retryLogin={firefoxLogin.retry}
      onReturn={firefoxReturn ? () => {
        setFirefoxLogin({ terminal: "", retry: false });
        void select(firefoxReturn.id);
      } : undefined}
    />;
    return <ChatGPTDesktop
      uploads={desktopFiles.uploads} downloads={desktopFiles.downloads} workspace={workspace} onProjectOpened={() => refreshStatus.current?.()}
      status={status} active={paneActive} visible={visible} commands={commands} unifiedToolbar={pairedDesktop}
      focused={focused} split={pairedDesktop && desktopSplit} jobs={jobs}
      remoteRef={chatgptRemote} onStatus={notify} onFallback={(text, message) => setTransfer({ text, message, desktop: true })}
      onConfirm={confirm} onDetails={() => setDetails(true)}
      onUseFirefox={pairedDesktop ? () => originalWindow ? showDesktop("firefox") : changeDesktopSplit("firefox", false) : undefined}
      sidebarCollapsed={sidebarCollapsed} onExpand={expandDesktopSidebar}
    />;
  };

  return (
    <SafetyChecklistContext.Provider value={() => setSafetyOpen(true)}>
    <EnvironmentRestartContext.Provider value={running && !busy && !startRequest ? restartEnvironment : null}>
    <div className={`app ${sidebarCollapsed || hideCageChrome ? "sidebar-collapsed" : ""}`}>
      <div
        className="workbench-shell"
        inert={settingsOpen || undefined}
      >
        {!sidebarCollapsed && !hideCageChrome && (
          <SessionListView store={sessionList}>{(list) => <WorkspaceSidebar
            onAccounts={() => { if (!isAccountsPage) openAgentAccounts(); }}
            accountsOpen={isAccountsPage}
            accountsReadyCount={totalReadyAccounts}
            agentsById={agentCatalog.byId}
            t3codeActive={activeIsT3Code}
            onOpenT3Code={(forceMode) => { void openT3Code(forceMode).catch(() => {}); }}
            magpieActive={activeIsMagpie}
            onOpenMagpie={(forceMode) => { void openMagpie(forceMode).catch(() => {}); }}
            herdrActive={activeIsHerdr}
            onOpenHerdr={() => { void openHerdr().catch((e) => notify(e.message)); }}
            onOpenOrca={() => { void openOrca().catch((e) => notify(e.message)); }}
            onShowOrcaPair={() => setOrcaPairOpen(true)}
            onInstallAgents={() => openSettings("agents")}
            tailscaleOpen={managementPage === "tailscale"}
            updateAction={<AppUpdateButton updates={appUpdates} />}
            workspace={contentWorkspace}
            guestSystem={status.guest_system_error && system === "debian-13" ? undefined : system}
            projects={projects}
            projectGroups={groups}
            tabs={displayTabs}
            sessions={numberSessions(list.sessions)}
            sessionError={list.error}
            sessionRefreshing={list.loading}
            onSessionRefresh={() => sessionList.refresh({ user: true })}
            onProjectRefresh={projectFilesCached ? refreshProjectFiles : undefined}
            projectRefreshing={projectRefreshing}
            onSessionOpen={openSessionTerminal}
            openingSession={openingSession}
            sessionOpenError={sessionOpenError}
            onSessionArchive={archiveSession}
            onSessionPin={pinSession}
            onSessionRename={session => setRename({id:session.id, title:session.title, session:true})}
            saved={metadata}
            active={sessionPane ? sessionPanePrefix + sessionPane : managementPage ? "" : active}
            home={!managementPage && showHome}
            busy={busy || storageRecovery}
            ready={status.ready}
            running={running}
            runtimeLabel={runtimeLabel}
            network={network}
            onHome={() => { setManagementPage(""); setDesktopOpen(false); goHome(); }}
            browserAvailable={browserAvailable}
            editorAvailable={editorAvailable}
            projectsAvailable={projectsAvailable}
            onOpenProject={(path = "") => setProjectDialog({ path })}
            onSelect={select}
            onClose={closeTab}
            onRename={renameTab}
            onPin={pinTab}
            splitDrag={splitDrag}
            onReorder={reorder}
            onSessionReorder={(path, order) => changeTabMetadata({ ...metadata,
              sessionOrder: { ...metadata.sessionOrder, [path]: order } })}
            onProjectSelect={chooseProject}
            onNewTerminal={newTerminal}
            terminalMenuAt={terminalMenuAt}
            onBrowser={openBrowser}
            onTailscale={() => {
              setManagementPage("tailscale");
              if (window.matchMedia("(max-width: 520px)").matches) setSidebarCollapsed(true);
            }}
            desktopOpen={!managementPage && desktopOpen}
            desktopApp={desktopApp}
            onChatGPTDesktop={event => openDesktopFromSidebar(event, "chatgpt")}
            onFirefox={pairedDesktop ? event => openDesktopFromSidebar(event, "firefox") : undefined}
            onEditor={openEditor}
            onSettings={openSettings}
            onAccountConfirm={confirm}
            onAccountStatus={notify}
            onSafety={() => setSafetyOpen(true)}
            onCollapse={event => toggleSidebar(event, true)}
          />}</SessionListView>
        )}
        <div className="workbench-main">
          {pairedDesktop && running && !managementPage && !storageRecovery && !hideCageChrome && !(windowsDesktopHome && showHome) && <DeveloperToolbar
            workspace={contentWorkspace} projects={projects} groups={groups} disabled={busy || !status.ready || Boolean(connectionError)}
            terminalDisabled={busy || Boolean(connectionError)}
            editorAvailable={editorAvailable} active={current?.kind === "editor" && !desktopOpen && !showHome ? "files" : surface}
            appsHidden={desktopOpen} terminalOpen={dockOpen || Boolean(terminal && !showHome)}
            showSidebarButton={showHome && sidebarCollapsed} onExpand={expandDesktopSidebar}
            onHome={() => { setDesktopOpen(false); goHome(); }}
            onProject={chooseProject}
            onOpenProject={() => setProjectDialog({ path: "" })} onFiles={() => openEditor(contentWorkspace)}
            onTerminal={() => openProjectTerminal()} onApp={app => showDesktop(app)} />}
          {!managementPage && showHome && !windowsDesktopHome && !(pairedDesktop && running) && terminalHeader(null)}
          {showSurfaceSwitcher && !desktopOpen && !windowsDesktopHome && <DesktopSurfaceSwitcher
            active={surface} browserAvailable={browserAvailable} disabled={busy || !status.ready} onSelect={selectSurface} />}
          {status.guest_system_error && !connectionError && <div className="connection-banner" role="alert">
            <span>无法确认客机系统。{status.guest_system_error}</span>
            <button onClick={() => refreshStatus.current?.()}>重试</button>
          </div>}
          {!managementPage && status.ready && status.guest_system === "windows-remote" && !status.workload_ready && !connectionError && <div className="remote-capability-banner" role="status">
            <span>{browserAvailable
              ? `Windows 云端：隔离 PowerShell 和浏览器已接通，外网${guestCapability(status, "network") ? "已开放" : "尚未开放"}；桌面和外部项目仍在适配。`
              : "Windows 云端适配中：隔离 PowerShell 已接通，浏览器、桌面和外部项目尚未接通。"}</span>
            {browserAvailable && <button disabled={!status.ready || busy} onClick={() => openBrowser()}>打开浏览器</button>}
            <button disabled={!status.ready || busy} onClick={() => createTerminal(status.workspace || "", "shell").catch(e => notify(e.message))}>打开 PowerShell</button>
          </div>}
          {browserAvailable && browserError && running && !connectionError && !hideCageChrome && <div className="connection-banner" role="status">
            <span>客机浏览器暂时无法连接。{browserError}</span>
            <button onClick={() => refreshStatus.current?.()}>重试</button>
          </div>}
          {connectionError && (
            <div className="connection-banner" role="alert">
              工作台连接中断，后台状态暂时未知。
              <button
                onClick={() =>
                  nativeAvailable() ? native("reconnect") : location.reload()
                }
              >
                重新连接工作台
              </button>
            </div>
          )}
          {sessionPane && (
            <Suspense fallback={<main className="management-page" aria-busy="true"><div className="client-loading" role="status">正在打开会话…</div></main>}>
              <CodexSessionPane key={sessionPane} id={sessionPane} store={sessionList} held={sessionsHeld} accounts={codexProfiles.accounts}
                projectOf={(path) => projectName(path, groups)} titleId={managementPage + "-title"} sidebarButton={sidebarButton()}
                busy={busy || Boolean(storageRecovery)} onContinue={openSessionTerminal} onArchive={(session, anchor) => archiveSession(session, anchor)}
                onBack={() => { setManagementPage(""); goHome(); }}
                onOpenWeb={(url) => openBrowserPage(url, false)} />
            </Suspense>
          )}
          {managementPage && !sessionPane && (
            <main className="management-page" aria-labelledby={managementPageGroup + "-title"}>
              <header className="chrome management-header">
                {sidebarButton()}
                <h1 id={managementPageGroup + "-title"} tabIndex={-1}>{managementPage === "tailscale" ? "Tailscale" : "账号管理"}</h1>
              </header>
              <div className="management-content">
                <Suspense fallback={quiet}>
                {managementPage === "tailscale" && status.guest_system === "windows-remote" ? (
                  <p role="status">远程 Windows 客机暂不支持 Cage Tailscale。此入口已停用，请使用远程客机自身支持的网络工具。</p>
                ) : managementPage === "tailscale" ? <TailscalePanel status={status}
                  onOpenBrowser={async url => Boolean(await openBrowserPage(url, false))}
                  onOpenLogin={async (value) => {
                    const tab = await openBrowserPage(value.auth_url, false);
                    if (tab?.id) setTailnetLogin({ tabId: tab.id, returnID: value.return_id });
                    return Boolean(tab?.id);
                  }}
                  onConfirm={confirm} onInstall={async () => {
                    const nativeGuest = ["macos", "windows-11"].includes(status.guest_system);
                    if (nativeGuest && !await confirm({ title: "更新环境组件？", body: "更新会重新连接浏览器和显示组件，请先保存工作。设备身份、公钥和个人数据保留。", confirm: "更新组件" })) return;
                    await action(nativeGuest ? "/environment/update" : "/tailscale/install", {});
                  }} /> : codexUI.accounts ? (
                  <CodexAccountsPanel store={codexProfiles} tabs={tabs} running={status.vm_running}
                    environmentBusy={busy || storageRecovery} onConfirm={confirm}
                    login={id => createTerminal(workspace, "codex-login", id)} />
                ) : (
                  <p>安装 Codex CLI 后可在此登录和管理账号。<button onClick={() => openSettings("agents")}>打开 Codex CLI 设置</button></p>
                )}
                </Suspense>
              </div>
            </main>
          )}
          <main className={`workspace ${split ? "workspace-split" : ""}`} ref={workspaceBox} hidden={Boolean(managementPage)}
            style={{ "--split-left": `${100 * (dualBrowser && nativeSplit?.fraction || 0.5)}%` }}>
            {dropSide && <div aria-hidden="true" className={`split-drop split-${dropSide}`}>{dropSide === "left" ? "放到左侧" : "放到右侧"}</div>}
            <Group orientation="vertical" className="developer-stage" data-docked={dockOpen} disabled={!dockOpen}>
            <Panel id="desktop-stage" hidden={!desktopOpen} defaultSize="65%" minSize="25%">
            {!storageRecovery && debianDesktop && (desktopOpen || desktopMounted) && (pairedDesktop ? <DesktopWorkspace
              active={desktopApp} visible={desktopOpen} onSelect={app => showDesktop(app)}
              compact={originalWindow} onTools={() => switchHomeMode(true)}
              compactControls={originalWindow && <AudioControls audio={audio} microphone={microphone} />}
              externalFocus={dockOpen && desktopTerminalFocused}
              split={desktopSplit} onSplit={changeDesktopSplit}
              onBrowser={browserAvailable ? openBrowser : undefined}
              onFocusActive={focusDesktop} onReleaseKeys={() => desktopRemote.current?.releaseKeys()} fallback={quiet}
              sidebarCollapsed={sidebarCollapsed} onExpand={expandDesktopSidebar}>
              {desktopPane}
            </DesktopWorkspace> : <div className="desktop-workspace-host" hidden={!desktopOpen}>
              <Suspense fallback={quiet}>{desktopPane(desktopApp, desktopOpen)}</Suspense>
            </div>)}
            </Panel>
            {dockOpen && <Separator elementRef={dockDivider} className="developer-terminal-divider" aria-label="调整项目终端高度" title="拖动或用方向键调整终端高度" />}
            <Panel id="project-stage" hidden={desktopOpen && !dockOpen} defaultSize="35%" minSize={dockOpen ? "20%" : "0%"}>
            <div className={`developer-content ${split ? "workspace-split" : ""}`}>
            {!showHome && status.environment_update_required && !busy && (
              <div className="environment-update-banner" role="status">
                <span>{status.environment_update_error || "环境组件需要更新。请先保存编辑器中的文件。"}</span>
                <button onClick={updateEnvironment}>查看并更新</button>
              </div>
            )}
            {terminalRecoveryNotice && (
              <div className="environment-update-banner" role="status">
                <span>{terminalRecoveryNotice}</span>
                <button onClick={() => setTerminalRecoveryNotice("")}>知道了</button>
              </div>
            )}
            {!storageRecovery && (status.vm_running || terminal) && (
              <>
                {macGuest && !desktopOpen && !showHome && webPanes.length > 0 && (
                  <section className={`pane-lane browser-lane split-${paneSide(webPanes[0].id)}`}>
                    <Suspense fallback={null}>
                    {status.ready && <MacOSAppWindow key="chrome" browser onOpenPage={openBrowserPage} visible={!settingsOpen} uploads={desktopFiles.uploads}
                      keyboard={status.keyboard} remoteRef={remote} onStatus={notify}
                      sidebarCollapsed={sidebarCollapsed} onExpand={() => persist("cage-sidebar-collapsed", false, setSidebarCollapsed)}
                      onFallback={(text, message) => setTransfer({ text, message })} />}
                    </Suspense>
                  </section>
                )}
                {!macGuest && !desktopOpen && !showHome && webPanes.length > 0 && (() => {
                  const t3FocusSingle = webPanes.length === 1 && isT3CodeTab(webPanes[0], t3code) && t3code.focus_chrome !== false && !t3codeShowBrowserBar;
                  const magpieFocusSingle = webPanes.length === 1 && !isT3CodeTab(webPanes[0], t3code) && isMagpieTab(webPanes[0], magpie) && magpie.focus_chrome !== false && !magpieShowBrowserBar;
                  const showVerticalRail = browserTabLayout === "vertical" && !t3FocusSingle && !magpieFocusSingle;
                  return (
                  <section className={`pane-lane browser-lane ${showVerticalRail ? "vertical-browser" : ""} ${dualBrowser ? "" : "split-" + paneSide(webPanes[0].id)}`}>
                    {showVerticalRail && <BrowserTabRail tabs={browserTabs} metadata={metadata}
                      agentsById={agentCatalog.byId}
                      active={liveBrowser?.id} ready={status.ready} busy={busy} splitDrag={splitDrag}
                      sidebarButton={sidebarButton(paneSide(webPanes[0].id))}
                      onSelect={select} onClose={closeTab} onRename={renameTab} onPin={pinTab} onReorder={reorder}
                      onNew={newPage} />}
                    <div className="browser-headers">{webPanes.map(tab =>
                      <div key={paneSide(tab.id) || "single"} className="browser-header-cell" data-focused={active === tab.id}
                        ref={(node) => {
                          if (node) browserHeaderRefs.current.set(tab.id, node);
                          else browserHeaderRefs.current.delete(tab.id);
                        }}
                        onPointerDownCapture={() => focusHeader(tab)} onFocusCapture={() => focusHeader(tab)}>
                        {browserHeader(tab)}
                      </div>)}</div>
                    <div className="pane-body" onPointerDownCapture={() => {
                      if (!dualBrowser && liveBrowser?.id !== active) focusHeader(liveBrowser);
                    }}>
                      <Suspense fallback={null}>
                      {status.ready && liveBrowser?.kind === "browser-settings" && <BrowserSettingsPage
                        key={`${liveBrowser.id}:${browserSettingsRevision}`} tab={liveBrowser} tabs={tabs}
                        currentHome={settings.browser_home_url} layout={browserTabLayout} timeZone={settings.timezone} capabilityKey={`${getClientContext().connection_id || "disconnected"}:${status.guest_system || ""}`}
                        onLayoutChange={value => persist("cage-browser-tab-layout", value, setBrowserTabLayout)}
                        onSectionChange={openBrowserSettings}
                        onSaved={next => setSettings(previous => ({ ...previous, ...next }))}
                        onInternal={openSettingsInternal} onOpenPage={openSettingsPageResult} onConfirm={confirm} />}
                      </Suspense>
                      {/* Its own boundary: a page loading beside it must not hide a live display. */}
                      <Suspense fallback={null}>
                      {status.ready && <RemoteView ref={remote} visible={Boolean(liveBrowserVisible && !settingsOpen && liveBrowser?.kind !== "browser-settings")}
                        copyScope={webPanes.map(tab => `${tab.id}:${tab.document || ""}`).join("|")}
                        focused={dualBrowser || liveBrowser?.id === active} keyboard={status.keyboard}
                        guestPlatform={status.guest_system} systemClipboard={browser.capabilities?.systemClipboard !== false}
                        tabId={liveBrowser?.id} onStatus={notify}
                        onFallback={(text, message) => setTransfer({ text, message })} />}
                      </Suspense>
                      {!status.ready && <div className="view-overlay">
                        <RefreshCw /><h3>浏览器连接暂时不可用</h3>
                        <p>环境和终端仍可运行；恢复浏览器不会停止现有终端。</p>
                        <button className="primary" disabled={busy} onClick={() => startEnvironment({})}>恢复浏览器</button>
                      </div>}
                      {status.ready && !splitReady && <div className="view-overlay">正在调整浏览器布局…</div>}
                    </div>
                  </section>
                  );
                })()}
                {tabs.filter(t => t.kind === "terminal").map(tab => {
                  const inDock = dockOpen && tab.id === desktopTerminal;
                  const visible = inDock || !desktopOpen && !showHome && panes.some(pane => pane.id === tab.id);
                  const agentEntry = agentCatalog.byId.get(tab.agent_id || "codex");
                  return <section key={tab.id} className={`pane-lane terminal-lane split-${paneSide(tab.id)}`}
                    data-focused={inDock ? desktopTerminalFocused : active === tab.id} hidden={!visible}
                    onPointerDownCapture={() => focusHeader(tab)} onFocusCapture={() => focusHeader(tab)}>
                    {inDock ? <header className="chrome developer-terminal-header">
                      <TerminalSquare size={15} aria-hidden="true" />
                      <select aria-label="面板终端" value={tab.id} title={tab.workspace}
                        onChange={event => { setDesktopTerminal(event.target.value); setDesktopTerminalFocused(true); }}>
                        {projectTerminals.map(item => <option key={item.id} value={item.id}>{tabName(item, metadata)} · {item.workspace}{item.closed ? " · 已结束" : ""}</option>)}
                      </select>
                      <div className="developer-terminal-actions">
                        <button type="button" className="icon-button" aria-label="新建面板终端" title="在当前项目新建终端" disabled={busy} onClick={() => openProjectTerminal(true)}><Plus size={15} /></button>
                        <button type="button" className="icon-button" aria-label="展开项目终端" title="单独显示当前终端" onClick={() => { void select(tab.id); }}><Maximize2 size={14} /></button>
                        <button type="button" className="icon-button" aria-label="收起项目终端" title="收起面板，任务继续运行" onClick={hideDock}><X size={15} /></button>
                      </div>
                    </header> : visible && terminalHeader(tab)}
                    <div className="pane-body">
                      <Suspense fallback={null}>
                      {tab.pending && <TerminalPending error={tab.error}
                        onRetry={() => createTerminal(
                          tab.workspace,
                          tab.terminalKind,
                          tab.agent_id ? { agent_id: tab.agent_id, ...(tab.account_id ? { account_id: tab.account_id } : {}) } : undefined,
                          tab, inDock,
                        )} />}
                      {!tab.pending && isCodexTab(tab) && tab.cli_session_id && !tab.closed && visible && <CodexOpening id={tab.id} />}
                      {!tab.pending && <TerminalView
                        key={herdrViews[tab.id] || 0}
                        session={terminalSession(tab)}
                        agentSpec={agentEntry?.spec || null}
                        agentConfig={agentEntry ? {
                          image_paste: typeof agentEntry.config?.image_paste === "boolean"
                            ? agentEntry.config.image_paste
                            : agentEntry.spec?.terminal?.image_paste_shortcut !== false,
                          shift_enter_mode: agentEntry.config?.shift_enter_mode || agentEntry.spec?.terminal?.shift_enter_mode || "bracketed_newline",
                        } : null}
                        agentOAuthDomains={allAgentOAuthDomains}
                        onLaunchAgent={(id, accountId, ws) => launchAgentTerminal(id, accountId, ws || tab.workspace).catch((e) => notify(e.message))}
                        onOpenAgentAccounts={openAgentAccounts}
                        onReattachHerdr={() => {
                          // Its hc terminal still runs: a new view of the same tab
                          // asks for its stream, which attaches again (herdr_terminals.go).
                          setTabs((list) => list.map((item) => item.id === tab.id ? { ...item, closed: false, herdr_live: false } : item));
                          setHerdrViews((previous) => ({ ...previous, [tab.id]: (previous[tab.id] || 0) + 1 }));
                        }}
                        onOutput={isCodexTab(tab) && tab.cli_session_id ? () => codexOutputArrived(tab.id) : undefined}
                        onCodexDeviceLogin={pairedDesktop
                          ? url => openCodexDeviceLogin(tab.id, url) : undefined}
                        onLoginTab={({ id }, focus) => showLoginTab(tab.id, id, focus)}
                        onOpenBrowserLink={url => openTerminalLink(tab, url)}
                        onFilesReceived={(paths, files) => receipts.add(tab, paths, files)}
                        onControls={(control) =>
                          control
                            ? terminalControls.current.set(tab.id, control)
                            : terminalControls.current.delete(tab.id)
                        }
                        visible={visible && !settingsOpen && !managementPage}
                        focused={inDock ? desktopTerminalFocused : active === tab.id}
                        onStatus={notify}
                        onAccountChanged={view => { if (view?.desktop_terminal_id && view.desktop_terminal_id !== tab.sessionId) void openSessionTerminal({id:tab.cli_session_id}); }}
                      />}
                      </Suspense>
                    </div>
                  </section>;
                })}
              </>
            )}
            {showHome && (
              <SessionListView store={sessionList}>{(list) => <WorkbenchHome
                status={status}
                storageRecovery={storageRecovery}
                setupProgress={setupProgress}
                busy={busy}
                running={running}
                setupProxy={setupProxy}
                network={network}
                runtimeLabel={runtimeLabel}
                nativeGuestLabel={nativeGuestLabel}
                guestSystem={guestSystem}
                onGuestSystem={setGuestSystem}
                account={account}
                connectionError={connectionError}
                workspace={workspace}
                projectsAvailable={projectsAvailable}
                macGuest={macGuest}
                editorAvailable={editorAvailable}
                contentWorkspace={contentWorkspace}
                groups={groups}
                projects={projects}
                sessions={numberSessions(list.sessions)}
                sessionError={list.error}
                sessionLoading={list.loading}
                sessionLoaded={list.loaded}
                timezone={settings.timezone}
                onSessionRefresh={() => sessionList.refresh({ user: true })}
                tabs={tabs}
                openingSession={openingSession}
                sessionOpenError={sessionOpenError}
                canRecheck={Boolean(status.ready && status.safety?.gate && !busy)}
                onRechecked={() => refreshStatus.current?.()}
                onNetworkDetails={() => setSafetyOpen(true)}
                onResources={openResourceSettings}
                onSessionOpen={openSessionTerminal}
                onSettings={openSettings}
                onDetails={() => setDetails(true)}
                onStop={stop}
                onRetrySetup={() => startEnvironment(status.job.kind === "guest-install" ? { guest_system: status.job.setup_progress.system } : {})}
                primaryDisabled={busy || Boolean(connectionError) || (!running && !setupProxy &&
                  ((!account?.guest_system && status.local_vm_storage && !isRemoteClient() && guestSystem === undefined) || !validGuestChoice(guestSystem)))}
                onPrimary={(event) => {
                  if (running && status.environment_update_required) void updateEnvironment();
                  else if (!running && guestSystem?.activate) {
                    api("/environment/guest-systems/activate", {}).then(() => native("reconnect")).catch((e) => setToast(e.message));
                  } else if (!running && setupProxy) openSettings("network");
                  else if (!running || !status.ready)
                    startEnvironment(!running && guestSystem?.guest_system === "debian-13" && !guestSystem.clone ? { guest_system: "debian-13" } : !running && guestSystem ? {
                      guest_system: guestSystem.guest_system, media: guestSystem.media, sha256: guestSystem.sha256,
                      clone_key: guestSystem.clone_key,
                      editor_terms: guestSystem.editor_terms,
                    } : {});
                  else if (!workspace && projectsAvailable)
                    setProjectDialog({ path: "" });
                  else newTerminal(workspace, event.currentTarget);
                }}
                onNewTerminal={newTerminal}
                onNewTerminalHere={newTerminalHere}
                onDesktopEntry={windowsDesktopHome ? openDesktopHomeEntry : undefined}
                originalHome={originalHome}
                onOpenOriginal={windowsDesktopHome ? () => void requestWork({ original: true }) : undefined}
                onCageTools={windowsDesktopHome ? () => switchHomeMode(true) : undefined}
                onCodexHome={windowsDesktopHome ? () => switchHomeMode(false) : undefined}
                selectedProject={workspace}
                onContinueWork={continueProjectWork}
                openingWork={Boolean(continuingWork)}
                onTerminalOpen={tab => select(tab.id)}
                onProjectSelect={chooseProject}
                showDesktopAlternatives={sidebarCollapsed}
                showSidebarButton={sidebarCollapsed}
                onExpand={expandDesktopSidebar}
                homeTerminalTrigger={homeTerminalTrigger}
                onEditor={openEditor}
                onOpenProject={(path) => setProjectDialog({ path })}
                terminalMenuAt={terminalMenuAt}
              />}</SessionListView>
            )}
            </div>
            </Panel>
            </Group>
          </main>
          {!hideCageChrome && <footer className="status-bar">
            {sidebarCollapsed && <AppUpdateButton updates={appUpdates} />}
            <NetworkStatusButton network={network} running={running} healthy={status.ready && network.mode === "open"}
              canRecheck={Boolean(status.ready && status.safety?.gate && !busy)} onRechecked={() => refreshStatus.current?.()}
              onDetails={() => setSafetyOpen(true)} onResources={openResourceSettings} />
            <span className="status-divider" />
            <button className="status-location" title={locationLabel} aria-label={locationLabel} onClick={() => openSettings("network")}>
              <MapPin size={12} />
              <span className="status-label">{locationLabel}</span>
            </button>
            <span className="status-divider" />
            <button className="status-timezone" title={timezoneLabel} aria-label={timezoneLabel || "时区"} onClick={() => openSettings("region")}>
              <Clock3 size={12} />
              <span className="status-label">{timezoneLabel}</span>
            </button>
            <span className="status-divider" />
            <NetworkLatency
              key={`${proxy?.selected}:${proxy?.revision}:${running}:${busy}:${Boolean(connectionError)}`}
              enabled={running && !busy && !connectionError}
              revision={proxy?.revision}
              selected={proxy?.selected}
            />
            <span className="status-spacer" />
            <AudioControls audio={audio} microphone={microphone} />
            <EnvironmentClock timezone={settings.timezone} clock12Hour={settings.clock_12_hour} />
            <span className="status-feedback" role="status">
              {/* The footer's own restart button sits beside this text. */}
              <EnvironmentRestartContext.Provider value={null}>
              <SafetyMessage message={(busy
                  ? status.job.message
                  : running
                    ? needsEnvironmentRestart(status.job?.error)
                      ? status.job.error
                      : status.ready
                        ? isCloudWorkbench() ? "文件保存在云端" : "文件与本机同步"
                        : "环境运行中 · 浏览器待恢复"
                    : "")} />
              </EnvironmentRestartContext.Provider>
            </span>
            {status.job?.log && (
              <button title="操作详情" onClick={() => setDetails(true)}>
                <MoreHorizontal size={15} />
              </button>
            )}
            <button
              className="status-restart"
              aria-label="重启环境"
              onClick={restartEnvironment}
              disabled={Boolean(startRequest) || !running || busy}
              title="停止并重新启动当前环境"
            >
              <RotateCcw size={12} />
              <span className="status-label">重启环境</span>
            </button>
            <button
              className="status-stop"
              aria-label="停止环境"
              onClick={stop}
              disabled={
                Boolean(startRequest) || (!running && !busy) || (status?.job?.kind === "stop" && busy)
              }
              title="停止当前环境"
            >
              <Power size={12} />
              <span className="status-label">停止环境</span>
            </button>
          </footer>}
        </div>
      </div>
      <BrowserUploads requests={status.ready ? browser.uploads : []} onStatus={notify} />
      <Suspense fallback={null}>
      {settingsOpen && (
        <SettingsPanel
          current={settings}
          status={status}
          agents={agentCatalog}
          initialSection={settingsSection}
          onClose={() => setSettingsOpen(false)}
          onSaved={refreshSettings}
          onConfirm={confirm}
          onOpenAgentAccounts={openAgentAccounts}
          onLaunchAgent={(id) => launchAgentTerminal(id).catch((e) => notify(e.message))}
          onOpenT3Code={openT3Code}
          onOpenMagpie={openMagpie}
          onOpenMagpieTUI={() => openMagpieTUI().catch((e) => notify(e.message))}
          onOpenHerdr={() => openHerdr().catch((e) => notify(e.message))}
          onOpenOrca={(opts) => openOrca(opts)}
          onShowOrcaPair={() => setOrcaPairOpen(true)}
        />
      )}
      <OrcaPairModal
        open={orcaPairOpen}
        onClose={() => setOrcaPairOpen(false)}
        store={orca}
      />
      </Suspense>
      <Suspense fallback={null}>
      {projectDialog && (
        <ProjectDialog
          current={settings}
          status={status}
          initialPath={projectDialog.path}
          onClose={() => setProjectDialog(null)}
          onSettings={() => { setProjectDialog(null); openSettings("project"); }}
          onOpened={openedProject}
          onRemoved={async (removed, workspace) => {
            await refreshSettings();
            await refreshStatus.current?.();
            if ((groups.find(group => group.workspace === removed)?.folders || [removed]).includes(selectedProject)) setSelectedProject(workspace);
          }}
        />
      )}
      </Suspense>
      {rename && (
        <Modal
          title="重命名标签"
          onClose={() => setRename(null)}
          footer={
            <>
              <span className="save-note">仅修改工作台中显示的名称</span>
              <button onClick={() => setRename(null)}>取消</button>
              <button
                className="primary"
                form="rename-tab"
                type="submit"
                disabled={!rename.title.trim()}
              >
                保存名称
              </button>
            </>
          }
        >
          <form
            className="modal-body project-form"
            id="rename-tab"
            onSubmit={async (event) => {
              event.preventDefault();
              if (!rename.title.trim()) return;
              if (rename.session) {
                try {
                  await api("/cli/sessions/" + rename.id + "/metadata", {title:rename.title.trim()});
                  sessionsChanged(); setRename(null);
                } catch (error) { notify(error.message); }
                return;
              }
              const tab = tabs.find(tab => tab.id === rename.id);
              if (tab?.cli_session_id) {
                try {
                  await updateSharedMetadata(tab, {title:rename.title.trim()});
                  setRename(null);
                } catch (error) { notify(error.message); }
                return;
              }
              changeTabMetadata({
                ...metadata,
                [rename.id]: {
                  ...metadata[rename.id],
                  title: rename.title.trim(),
                },
              });
              setRename(null);
            }}
          >
            <label htmlFor="tab-title">标签名称</label>
            <input
              id="tab-title"
              autoFocus
              maxLength={100}
              value={rename.title}
              onChange={(event) =>
                setRename({ ...rename, title: event.target.value })
              }
            />
          </form>
        </Modal>
      )}
      {transfer && (
        <Modal
          title="文本传递"
          onClose={() => setTransfer(null)}
          footer={
            <>
              <span className="save-note">仅在你的操作下传递文本</span>
              <button onClick={() => setTransfer(null)}>关闭</button>
              <button
                className="primary"
                onClick={() => {
                  (transfer.desktop ? chatgptRemote : remote).current?.pasteText(transfer.text);
                  setTransfer(null);
                }}
              >
                粘贴到 Codex Cage
              </button>
            </>
          }
        >
          <div className="modal-body">
            <p>{transfer.message}</p>
            <textarea
              aria-label="待传递文本"
              className="transfer-text"
              value={transfer.text}
              onChange={(e) =>
                setTransfer({ ...transfer, text: e.target.value })
              }
            />
          </div>
        </Modal>
      )}
      {details && (
        <Modal title="操作详情" wide onClose={() => setDetails(false)}>
          <div className="modal-body">
            <p><SafetyMessage message={status.job.message} /></p>
            {status.job.error && (
              <div className="error-message"><SafetyMessage message={status.job.error} /></div>
            )}
            <pre className="job-log">{status.job.log || "暂无日志"}</pre>
          </div>
        </Modal>
      )}
      <Suspense fallback={null}>
      {safetyOpen && (
        <SafetyPanel
          status={
            connectionError
              ? {
                  ...status,
                  safety: {
                    ...status.safety,
                    gate: null,
                    error: "控制服务连接中断，无法确认当前外网状态",
                  },
                }
              : status
          }
          onClose={() => setSafetyOpen(false)}
          onSettings={openSettings}
          onOpenPage={openBrowserPage}
          onConfirm={confirm}
        />
      )}
      </Suspense>
      {toast && (
        <div className="toast" role="status" key={toast}>
          <EnvironmentRestartContext.Provider value={null}>
            <SafetyMessage message={toast} />
          </EnvironmentRestartContext.Provider>
          {toastAction?.text === toast && <button className="toast-action" onClick={() => { void Promise.resolve(toastAction.run()).then(() => setToast("已复制命令"), () => setToast("无法写入剪贴板")); }}>{toastAction.label}</button>}
        </div>
      )}
      {dialogs}
    </div>
    </EnvironmentRestartContext.Provider>
    </SafetyChecklistContext.Provider>
  );
}
export default function Workbench() {
  return <AccountProvider><AppearanceProvider><AccountGate><InitializationGate><App /></InitializationGate></AccountGate></AppearanceProvider></AccountProvider>;
}
