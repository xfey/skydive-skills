---
name: powertoys-palette-search
title: "Search and act on Command Palette results"
description: "Route a query to a built-in command and choose a result without leaving the keyboard."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Command Palette", "Commands", "Quick actions"]
sources:
  - title: "Command Palette · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/command-palette/overview"
  - title: "Command Palette settings · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/command-palette/settings"
---

# Search and act on Command Palette results

Route a query to a built-in command and choose a result without leaving the keyboard.

1. Enable **PowerToys Settings > Home > Command Palette**. Press **Win+Alt+Space** and enter an app name. **Enter** runs the selection.

2. Type `file` followed by a space and a name for **Search files**, `??` for web search or `$` for Windows Settings. In compact view **Down** or **Tab** expands the list.

3. Use `> Shell:startup` to open the startup folder or `= sqrt(256)` for a calculation. Search for **Switch windows** to activate an existing window.

![Open palette — Win + Alt + Space → File search — file + name → Select row — Alt + Shift + 1](./assets/diagram.svg)

4. By default **Alt+1** through **Alt+9** run visible rows. **Alt+Shift+number** selects a row for inspection. **Ctrl+K** opens its actions.

5. Use **Ctrl+Enter** for the secondary command or **Ctrl+Shift+Enter** for administrator launch on supported results. Change number-key behavior in **Settings > General**.
