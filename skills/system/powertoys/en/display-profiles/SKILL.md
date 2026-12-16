---
name: powertoys-display-profiles
title: "Save and recall Power Display profiles"
description: "Store per-monitor values and choose how they return after startup or theme changes."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Power Display", "Profiles", "Color temperature"]
sources:
  - title: "Power Display · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/power-display"
  - title: "Light Switch · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/light-switch"
---

# Save and recall Power Display profiles

Store per-monitor values and choose how they return after startup or theme changes.

1. Go to **PowerToys Settings > Power Display > Profiles** and create a named profile. Include the monitors and settings to restore together.

2. Save brightness, contrast, volume and supported color temperature values. Uncheck a field to remove it. A disconnected display’s saved values survive editing.

3. Enable **Show profile switcher button** and press **Win+Ctrl+Shift+P** to apply a profile from the flyout. Applying turns off linked brightness before restoring individual levels.

![Profile — Saved values → Apply — Unlink brightness → Displays — Individual levels](./assets/diagram.svg)

4. Drag the handle to reorder profiles or use **… > Move up / Move down** when Settings runs elevated. Reordering preserves Light Switch assignments.

5. Use the launch restore option for brightness and color temperature. For theme-driven changes select saved profiles under **Light Switch > Apply monitor settings to**.
