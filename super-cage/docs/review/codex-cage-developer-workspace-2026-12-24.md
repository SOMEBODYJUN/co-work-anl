# Developer workspace revision

The reported interface stranded the user in a large ChatGPT launch-failure
page beside Firefox. The source also prevented displaying any project
terminal while either desktop application was visible. Moving homepage
buttons did not address that limitation.

## Behavior

- A stable Cage project bar exposes the selected folder, files, terminal,
  official ChatGPT/Codex, and Firefox. The project selector controls Cage's
  tools; it does not claim to change the official application's project.
- A project terminal can remain visible below either application or the
  two-application split. The existing terminal instance stays mounted when
  its panel is hidden, expanded, or shown again. A mature panel component
  controls the divider.
- Project switches close the visible terminal panel while leaving its task
  running. New commands use the newly selected project. Late creation
  replies cannot reopen the old panel.
- ChatGPT failures use a concise recovery card with retry and operation
  details. Users can expand Firefox without discarding the failed app's
  state. Repair is secondary unless files are actually missing.
- The desktop home distinguishes terminal sessions from conversations
  owned by the official application.

## Validation status

Local frontend lint, 632 unit tests, and the production build pass. The
new developer-workspace browser scenario is included in the existing
Windows-workday integration entry point. Browser and Windows integration
results are pending until the workflow runs against the submitted commit.

This environment has no usable local Chromium executable, and its browser
download was denied. The separate cloud browser cannot reach this local
development server. No local browser interaction has been counted as
passing. The environment's `go` executable is not a Go compiler, so Go
compilation is delegated to the existing CI job.

An independent source review found no supported new backend startup defect
from these screenshots. The real startup/state scripts passed 28 isolated
fixture cases. The machine-specific ChatGPT launch cause and physical
microphone/Windows input-method behavior remain unverified. The changes
do not alter network, login, or isolation policy.
