---
name: powertoys-settings-admin
title: "Match PowerToys permissions to elevated windows"
description: "Diagnose shortcuts or window movement that fail only in administrator apps."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["General settings", "Administrator mode", "Elevated apps"]
sources:
  - title: "General settings · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/general"
  - title: "Administrator mode · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/administrator"
---

# Match PowerToys permissions to elevated windows

Diagnose shortcuts or window movement that fail only in administrator apps.

1. In **PowerToys Settings > General > Administrator mode**, enable **Warnings for elevated apps** to surface privilege mismatches.

2. Compare a normal window with the elevated target. A working **Win+Ctrl+T** pin or **Shift** drag in just the normal window points to an elevation boundary.

3. Select **Restart as administrator** in General and confirm the Windows prompt. The restarted instance can interact with elevated windows.

![Ordinary window — Standard access → Elevated window — Restricted input → Restart — Administrator](./assets/diagram.svg)

4. Keyboard Manager mappings and FancyZones positioning can both depend on this boundary. A disabled module still needs its own enable switch.

5. **Always run as administrator** persists across launches for the whole suite. Leave it off when a single elevated session is sufficient.
