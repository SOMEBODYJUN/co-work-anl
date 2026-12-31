# HarnessKit · Workstation edition

Based on [RealZST/HarnessKit](https://github.com/RealZST/HarnessKit/tree/1573269b3e572d3891db726ab53fcc6bba2384d7), v1.19.0, released under the Apache License 2.0. The upstream authors retain their rights. This independent modification is not endorsed by the upstream authors. The original reserved artwork in public/icons and src/components/shared/agent-mascot has been excluded. All bundled application icons and letter marks are independent replacements. Product names identify their respective owners.

The workstation edition changes Windows packaging, app identity, local branding, the default landing page, update links and Chinese search. It adds a restricted launcher, read-only Antigravity discovery and native workflow indexing. Upstream material unrelated to building these components, including its website, promotional media and original release pipelines, is omitted. New or modified files include the following.

- crates/hk-core/src/adapter/antigravity.rs
- crates/hk-desktop/Cargo.toml
- crates/hk-desktop/capabilities/default.json
- crates/hk-desktop/icons/icon.ico
- crates/hk-desktop/icons/icon.png
- crates/hk-desktop/src/main.rs
- crates/hk-desktop/src/references.rs
- crates/hk-desktop/src/workstation.rs
- crates/hk-desktop/tauri.conf.json
- crates/hk-desktop/tauri.windows.conf.json
- index.html
- public/workstation.svg
- src/App.tsx
- src/components/extensions/extension-detail.tsx
- src/components/extensions/extension-filters.tsx
- src/components/extensions/extension-table.tsx
- src/components/extensions/tool-rows.tsx
- src/components/onboarding/onboarding.tsx
- src/components/shared/agent-mascot/agent-mascot.tsx
- src/lib/i18n/locales/zh/extensions.json
- src/lib/i18n/locales/zh/navigation.json
- src/lib/labels.json
- src/lib/open-tools.ts
- src/lib/purpose.ts
- src/main.tsx
- src/pages/extensions.tsx
- src/pages/settings.tsx
- src/stores/extension-helpers.ts
- src/stores/ui-store.ts
