---
name: audacity-record-triggers
title: "Sound activation and Timer Record"
description: "Limit capture by input level, clock time or both and schedule automatic output."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Sound Activated Recording", "Timer Record", "Set sound activation level"]
sources:
  - title: "Audacity Manual · Transport Menu: Transport Options"
    url: "https://manual.audacityteam.org/man/transport_menu_transport_options.html"
  - title: "Audacity Manual · Timer Record"
    url: "https://manual.audacityteam.org/man/timer_record.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Sound activation and Timer Record

The timer defines the available window. When enabled, sound activation pauses capture below threshold, shortening the recording.

1. Under `Transport > Transport Options`, use `Set sound activation level`. Place the threshold above the idle meter reading and below the quietest wanted input.

2. Check `Enable sound activated recording`. Press **R** to arm. Below threshold recording pauses automatically. **Space** ends the session.

3. For a timed window, save pending edits and keep only one project open. Choose `Transport > Recording > Timer Record` **⇧T** (**Shift+T**).

![Clock window 0–10 s · Above threshold 1–3 s + 6–9 s · Recorded span 5 s](./assets/diagram.svg)

4. Set `Start Date and Time`, then `End Date and Time` or `Duration`. Changing either of the last two updates the other.

5. `Enable Automatic Save?` writes a project. `Enable Automatic Export?` encodes audio. Disable sound activation for an uninterrupted time record.
