---
name: powertoys-settings-shortcuts
title: "Find PowerToys settings and resolve shortcut conflicts"
description: "Jump to a control, distinguish utility toggles from activation and resolve duplicate bindings."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["General settings", "Quick Access", "Shortcut conflicts"]
sources:
  - title: "General settings · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/general"
---

# Find PowerToys settings and resolve shortcut conflicts

Jump to a control, distinguish utility toggles from activation and resolve duplicate bindings.

1. Open **PowerToys Settings** from the notification area. Type a control or utility name in the top search box. Choose a match or press **Enter** for all results.

2. Use **General > Run at startup** to keep shortcuts available after sign-in. Enable **Show system tray icon** to keep the flyout accessible.

3. Under **General > Quick Access flyout**, enable Quick Access and assign its shortcut. The flyout switches utilities on or off. Each utility has its own activation controls.

![Settings search — Enter → Conflict — Same combination → Resolve — Reassign one](./assets/diagram.svg)

4. When **PowerToys shortcut conflicts** appears, compare the modules sharing each combination. Reassign one hotkey or remove an unused binding in that window.

5. Ignoring a conflict silences that warning and leaves both bindings unchanged. A collision with another Windows app may require checking that app separately.
