---
name: macos-finder-spring-loading
title: "Spring-loaded folders during a drag"
description: "Descend through several folders in one drag and adjust the hover delay."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Spring-loading", "Pointer Control", "Drag and drop"]
sources:
  - title: "Change Pointer Control settings · Apple Support"
    url: "https://support.apple.com/guide/mac-help/change-pointer-control-settings-accessibility-unac899/26/mac/26"
  - title: "Drag and drop items · Apple Support"
    url: "https://support.apple.com/guide/mac-help/drag-and-drop-items-mh35852/mac"
---

# Spring-loaded folders during a drag

Descend through several folders in one drag and adjust the hover delay.

1. Open `System Settings > Accessibility > Pointer Control`. Turn on **Spring-loading** under **Mouse & Trackpad**.

2. Adjust **Spring-loading speed**. Choose a slower response if folders open as you cross them, or faster for deep paths.

3. Drag a selection over a destination folder in Finder. Pause on the highlighted folder while keeping the mouse or trackpad pressed.

![Hover → Open parent · Hold → Enter subfolder · Release → Drop at destination](./assets/diagram.svg)

4. When it opens, hover over the next folder. Press Space while hovering to open it without waiting for the delay.

5. Release over empty space inside the destination to place the selection at that level. Releasing over a highlighted child puts the items inside that child.

6. To force a copy, keep `⌥` down through the drop and look for the green plus. Press Esc during the drag to cancel.
