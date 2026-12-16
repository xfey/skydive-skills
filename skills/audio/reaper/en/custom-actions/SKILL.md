---
name: reaper-custom-actions
title: "Custom actions and SWS Cycle Actions"
description: "Run an ordered sequence per invocation or advance to a different step on each press."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Custom actions", "Cycle Actions", "SWS", "Undo"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 307"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=307"
  - title: "REAPER Videos · Custom Actions"
    url: "https://www.reaper.fm/videos.php#15Evzb7rWCo"
  - title: "SWS Extension · Cycle Actions"
    url: "https://www.sws-extension.org/"
---

# Custom actions and SWS Cycle Actions

1. Press **?**, select `Main` and click `New action… > New custom action…`. Enter a descriptive `Custom action name`.

2. Filter the left list and double-click actions to append them on the right. Drag to reorder. Each command sees the cursor, selection and mode left by the preceding command.

3. For a temporary mode change place a specific mode-setting action before the edit and a known end state after it. Two toggles restore the start but the intermediate mode depends on the start.

![One press versus successive presses](./assets/diagram.svg)

4. Enable `Consolidate undo points` for a single undo entry. Confirm, select the named action and use `Add…` to assign a key. Each press runs the full list.

5. With the optional SWS extension installed, open `Extensions > Cycle Action editor`. Right-click the left pane and choose `Add cycle action`. Add commands to the right pane from the action list.

6. Use `Add step` between command groups. Click `Apply` and bind the registered action in REAPER. Each invocation runs one step and advances, wrapping after the last.
