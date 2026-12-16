---
name: audacity-punch-roll
title: "Punch and Roll recording at a splice"
description: "Audition the lead-in, replace the tail of a take and smooth the splice with a short crossfade."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Punch and Roll Record", "Pre-roll", "Crossfade"]
sources:
  - title: "Audacity Manual · Punch and Roll Record"
    url: "https://manual.audacityteam.org/man/punch_and_roll_record.html"
  - title: "Audacity Manual · Recording Preferences"
    url: "https://manual.audacityteam.org/man/recording_preferences.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Punch and Roll recording at a splice

Punch and Roll replaces everything from the cursor onward. A selection end cannot stop the replacement.

1. In `Audacity > Preferences > Recording` (`Edit > Preferences > Recording` on Windows/Linux), find `Punch and Roll Recording`.

2. `Pre-roll` sets the lead-in in seconds, initially 5. `Crossfade` sets the splice blend in milliseconds, initially 10.

3. Stop with **Space**. Click in the recording at a quiet point just before the part to replace. Use headphones to keep the cue out of the input.

![Pre-roll 5 s · Crossfade 10 ms · New tail Until stop](./assets/diagram.svg)

4. Press **⇧D** (**Shift+D**) for `Transport > Recording > Punch and Roll Record`. Follow the cue and resume at the cursor.

5. Press **Space** to end the new take. If the splice consistently lands late, calibrate recording latency before changing the blend length.
