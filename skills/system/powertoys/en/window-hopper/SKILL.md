---
name: powertoys-window-hopper
title: "Cycle same-app windows with Window Hopper"
description: "Preview, reverse or cancel a switch within the foreground application."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Window Hopper", "Same app", "Window previews"]
sources:
  - title: "Window Hopper · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/window-hopper"
---

# Cycle same-app windows with Window Hopper

Preview, reverse or cancel a switch within the foreground application.

1. Turn on **PowerToys Settings > Window Hopper**. The switcher stays hidden until the focused app has at least two eligible windows.

2. Hold **Alt** and tap the grave accent key, usually above **Tab**. Keep **Alt** held to inspect previews.

3. Repeat `` Alt+` `` to advance. Add **Shift** for `` Alt+Shift+` `` to step backward through the same list.

![Scope — Focused app → Reverse — Add Shift → Activate — Release Alt](./assets/diagram.svg)

4. Release **Alt** to activate the highlighted window. Press **Esc** before releasing **Alt** to keep the original window active.

5. Change **Next window** and **Previous window** independently if the physical key differs on your keyboard. **Alt+Tab** still spans applications.
