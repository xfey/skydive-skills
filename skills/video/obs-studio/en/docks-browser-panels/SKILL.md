---
name: obs-studio-docks-browser-panels
title: "Dock layouts and custom browser panels"
description: "Tab, float and restore panels and embed an operator page outside the video canvas."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Docks", "Custom Browser Docks", "Lock Docks"]
sources:
  - title: "OBS Studio Overview Guide"
    url: "https://obsproject.com/kb/obs-studio-overview"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Dock layouts and custom browser panels

Docks belong to the operator workspace. A page in a dock stays outside the composition even when it has keyboard focus.

1. Uncheck `Docks > Lock Docks`. Drag a title bar to an edge for a split, over another dock’s center for tabs, or outside the main window to float.

2. Where browser support is present, open `Docks > Custom Browser Docks`. Fill `Dock Name` and the page URL on the same row, then click `Apply`.

3. Toggle the named panel from `Docks`. Closing its tab hides it. Remove the corresponding row in `Custom Browser Docks` to forget the entry.

![Browser dock beside the preview and four panels below it](./assets/diagram.svg)

4. To composite a web page, add a browser in `Sources`. Capturing the entire OBS display can also expose operator panels.

5. Use `Docks > Reset Docks` to recover off-screen panels after disconnecting a display. Reposition them before re-enabling `Lock Docks`.
