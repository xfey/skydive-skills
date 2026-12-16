---
name: powertoys-mouse-hide
title: "Hide the pointer during typing or inactivity"
description: "Combine keyboard and idle triggers and understand what restores the pointer."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse utilities", "Auto Hide Cursor", "Idle delay"]
sources:
  - title: "Mouse utilities · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-utilities"
---

# Hide the pointer during typing or inactivity

Combine keyboard and idle triggers and understand what restores the pointer.

1. Open **PowerToys Settings > Mouse utilities > Auto Hide Cursor > Activation**. Enable at least one of the two triggers.

2. **Hide after keyboard input** reacts to typing. Modifier-only presses such as **Ctrl** and generated keyboard events are ignored.

3. Enable **Hide after pointer inactivity** and set **Idle delay** from 1 to 60 seconds. The initial delay is 5 seconds.

![Typing — Hide on input → Idle — 1–60 seconds → Restore — Move or scroll](./assets/diagram.svg)

4. Move deliberately, click or roll the wheel to restore the pointer. Small movements below the noise threshold are ignored.

5. The utility temporarily changes the system cursor shapes. Disabling it restores the cursor scheme. Apps drawing their own pointers can remain visible.
