---
name: powertoys-always-on-top
title: "Pin windows with Always On Top"
description: "Identify pinned windows by border and sound and limit activation by app or game mode."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Always On Top", "Pin window", "Border"]
sources:
  - title: "Always On Top · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/always-on-top"
---

# Pin windows with Always On Top

Identify pinned windows by border and sound and limit activation by app or game mode.

1. Focus a window and press **Win+Ctrl+T**. It stays above ordinary windows when focus changes. Repeat on that window or close it to unpin.

2. In **PowerToys Settings > Always On Top**, enable the title bar context menu option for a right-click toggle.

3. Turn on **Show a border around the pinned window**. Choose Windows default or a custom color and adjust opacity, pixel thickness and rounded corners.

![Pin — Win + Ctrl + T → Indicator — Border + sound → Exception — Game Mode](./assets/diagram.svg)

4. Enable sound to hear both transitions. The Game Mode suppression setting prevents activation while playing.

5. In **Excluded apps** use one executable per line. A partial name like `Notepad` also matches Notepad++. Other topmost windows can still cover a pin.
