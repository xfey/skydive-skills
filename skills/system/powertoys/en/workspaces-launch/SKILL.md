---
name: powertoys-workspaces-launch
title: "Control Workspaces launch arguments and window reuse"
description: "Pass per-app options and preserve them while revising a layout."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Workspaces", "CLI arguments", "Move existing windows"]
sources:
  - title: "Workspaces · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/workspaces"
---

# Control Workspaces launch arguments and window reuse

Pass per-app options and preserve them while revising a layout.

1. Press `` Win+Ctrl+` `` and edit a saved workspace. Expand the app row to access its CLI arguments and window geometry.

2. Enter just the arguments the app accepts. For VS Code, `--reuse-window` requests the existing window. Quote paths containing spaces.

3. Enable **Move existing windows** to position running instances and start missing apps. Without it, each app determines whether a new instance opens.

![App arguments — --reuse-window → Workspace — Move existing → Recapture — Resets options](./assets/diagram.svg)

4. Single-instance apps can still move their only window. Edit coordinates directly to retain the saved arguments and per-app administrator choice.

5. **Launch & Edit** opens the arrangement for fresh capture. Recapturing clears previous arguments and options. Revert the capture to recover the old configuration.
