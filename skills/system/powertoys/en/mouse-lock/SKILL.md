---
name: powertoys-mouse-lock
title: "Latch mouse buttons for long drags"
description: "Distinguish a stationary hold from an ordinary drag using time and distance thresholds."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse utilities", "Mouse Button Lock", "Drag threshold"]
sources:
  - title: "Mouse utilities · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-utilities"
---

# Latch mouse buttons for long drags

Distinguish a stationary hold from an ordinary drag using time and distance thresholds.

1. Enable **PowerToys Settings > Mouse utilities > Mouse Button Lock**. Under **Buttons and behavior** choose which buttons can latch. Only right is selected initially.

2. Set **Hold duration** between 200 and 2200 ms. Keep the enabled button pressed and the mouse still for that period, initially 1200 ms.

3. Release the physical button and move the pointer to continue dragging. Press any mouse button to end the lock.

![Hold still — 1200 ms → Release — Drag stays active → Click — Unlock](./assets/diagram.svg)

4. Motion beyond **Drag threshold** during the hold produces a regular drag. The default is 5 px within a 0–100 px range.

5. For primary clicks check Windows **Control Panel > Mouse > Buttons > Turn on ClickLock** for overlapping behavior. Elevated targets require elevated PowerToys.
