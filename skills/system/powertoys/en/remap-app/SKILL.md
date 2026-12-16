---
name: powertoys-remap-app
title: "Limit Keyboard Manager shortcuts to a process"
description: "Route a shortcut by foreground executable and distinguish extra modifiers."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Keyboard Manager", "Target app", "Exact Match"]
sources:
  - title: "Keyboard Manager · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# Limit Keyboard Manager shortcuts to a process

Route a shortcut by foreground executable and distinguish extra modifiers.

1. Open **PowerToys Settings > Keyboard Manager > Open editor > New remapping**. In the legacy editor choose **Remap a shortcut**.

2. Record a source beginning with **Ctrl**, **Alt**, **Shift** or **Win** and ending in an action key. The legacy editor accepts up to four keys for ordinary shortcuts.

3. For example, map **Ctrl+F** to **Ctrl+E** for Outlook. Enable **Only apply to a specific app**. Use a process name such as `outlook.exe` in **App name** or `outlook` in the legacy **Target app** field.

![Input — Ctrl + F → Target process — outlook → Send — Ctrl + E](./assets/diagram.svg)

4. Press **Ctrl+Shift+Esc** and use **Details** in Task Manager to identify the executable. Turn off app targeting for a global shortcut.

5. When sending a single key, select **Exact Match** to reject extra held keys. Elevated targets require PowerToys at the same privilege level.
