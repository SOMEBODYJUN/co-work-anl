# Super-Cage Codex sandbox

This branch contains the Super-Cage integration work for the official ChatGPT desktop application and Codex on the isolated guest desktop.

The source tree is under [`super-cage/`](super-cage/). Its upstream license and notices are preserved there.

## Build and test

Read [`super-cage/README.md`](super-cage/README.md) for the upstream project instructions. The Codex integration and its tests are in `super-cage/internal/cage`, `super-cage/internal/workbench`, and `super-cage/ui`.

The Windows workflow builds the unsigned preview installer and runs the available Linux and Windows contract tests. Real guest boot, official application login, proxy switching, packet capture, and OpenAI desktop telemetry still require a target Windows machine with virtualization enabled.
