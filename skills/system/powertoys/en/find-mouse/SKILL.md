---
name: powertoys-find-mouse
title: "Locate the pointer with Find My Mouse"
description: "Choose a spotlight trigger and tune shake detection or double-Ctrl activation."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse utilities", "Find My Mouse", "Spotlight"]
sources:
  - title: "Mouse utilities · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-utilities"
---

# Locate the pointer with Find My Mouse

Choose a spotlight trigger and tune shake detection or double-Ctrl activation.

1. In **PowerToys Settings > Mouse utilities > Find My Mouse**, choose **Press Left Ctrl twice** and tap left **Ctrl** twice. Right Ctrl and a custom shortcut are alternative triggers.

2. For either double-Ctrl mode require **Win** to be held if other shortcuts trigger the spotlight accidentally.

3. For **Shake mouse**, lower the minimum distance or sensitivity factor to trigger on smaller movements. The default detection interval is 1000 ms.

![Trigger — Left Ctrl twice → Spotlight — 100 px radius → Dismiss — Click or type](./assets/diagram.svg)

4. Set the spotlight radius, initial zoom and animation duration. Background alpha dims the desktop independently of the spotlight color.

5. Click or press any key to dismiss. Suppress activation in Game Mode or list one executable per line under **Excluded apps**.
