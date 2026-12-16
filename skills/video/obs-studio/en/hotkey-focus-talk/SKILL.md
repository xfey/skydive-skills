---
name: obs-studio-hotkey-focus-talk
title: "Hotkey focus and push-to-talk timing"
description: "Separate editor shortcuts from global actions and tune microphone release delays."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Hotkeys", "Hotkey Focus Behavior", "Push-to-talk", "Push-to-mute"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/kb/keyboard-shortcuts"
  - title: "macOS Permissions Guide"
    url: "https://obsproject.com/kb/macos-permissions-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Hotkey focus and push-to-talk timing

Editor shortcuts act on the current selection. Configurable hotkeys can trigger actions while another application has focus.

1. In `Settings > Hotkeys` select an action field and press a combination. Use + for another binding and `Filter by Hotkey` to locate conflicts.

2. Pair `Start Recording` and `Stop Recording` on one key for a toggle, or use separate keys when repeated presses must preserve the requested state.

3. In `Settings > Advanced > Hotkey Focus Behavior` choose `Never disable hotkeys` for background use or `Disable hotkeys when main window is not in focus` for foreground only. macOS needs permission for `Input Monitoring` in the background. Wayland may restrict global shortcuts.

![Talk and mute states persist for 200 ms after key release](./assets/diagram.svg)

4. In `Settings > Audio` enable `Enable Push-to-talk` or `Enable Push-to-mute` for the input. Bind the matching action under `Hotkeys`. Holding the key opens or silences that input respectively.

5. `Push-to-talk delay` or `Push-to-mute delay` extends that state after release. At 200 ms the last syllable can pass after releasing a talk key.
