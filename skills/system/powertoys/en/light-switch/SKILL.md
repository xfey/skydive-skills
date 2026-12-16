---
name: powertoys-light-switch
title: "Schedule Light Switch for Windows and apps"
description: "Set separate theme targets and synchronize changes with daylight or Night Light."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Light Switch", "Schedule Mode", "Night Light"]
sources:
  - title: "Light Switch · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/light-switch"
  - title: "Power Display · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/power-display"
  - title: "LightSwitchProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/LightSwitchProperties.cs"
---

# Schedule Light Switch for Windows and apps

Set separate theme targets and synchronize changes with daylight or Night Light.

1. Enable **PowerToys Settings > Light Switch**. Under **Apply dark mode to**, choose **System** for Start and taskbar, **Apps** for supported apps or both.

2. In **Schedule Mode > Fixed hours**, enter separate dark and light start times. These are daily local clock times.

3. For **Sunset to Sunrise**, sync Windows location or provide coordinates and set minute offsets before or after each event.

![Fixed hours — Two start times → Solar — Sunset → sunrise → Windows — Follow Night Light](./assets/diagram.svg)

4. **Follow Night Light** tracks the Windows Night Light schedule. **Off** preserves manual switching with **Win+Ctrl+Shift+D**.

5. With Power Display enabled, choose a **Dark mode profile** and **Light mode profile** under **Apply monitor settings to** to change monitor values with the theme.
