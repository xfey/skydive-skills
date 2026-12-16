---
name: reaper-razor-edits
title: "Razor areas for media and envelopes"
description: "Move, copy or stretch bounded material across tracks without splitting first."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Razor edits", "Area selection", "Envelopes", "Stretch"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 125"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=125"
  - title: "REAPER Videos · Razor Editing"
    url: "https://www.reaper.fm/videos.php#dl8OWuMVN8s"
---

# Razor areas for media and envelopes

1. In arrange view **⌥-right-drag** (**Alt-right-drag**) across item lanes. The dashed rectangle selects content by track and time, including gaps between items.

2. **⇧⌥-right-drag** (**Shift+Alt-right-drag**) adds a separate rectangle. Draw in an envelope lane to isolate it. For media areas check `Options > Razor edits > Razor edits in media item lane affect all track envelopes`.

3. Left-drag inside a rectangle to move its contents. **⌘-drag** (**Ctrl-drag**) copies. Check `Options > Always trim content behind razor edits` before dropping over other material.

![Two independent areas](./assets/diagram.svg)

4. Drag an edge to resize the selection. **⌥-drag** (**Alt-drag**) that edge to stretch the material instead. Add **Shift** to ignore snap.

5. By default envelope moves match parameter types. **⌥-drag** (**Alt-drag**) inside an envelope area to move across types. Add **⌘** (**Ctrl**) for a copy.

6. **⇧-click** (**Shift-click**) inside to split at the boundaries. **⌥-click** (**Alt-click**) removes one rectangle and **⇧⌥-click** (**Shift+Alt-click**) clears them all.
