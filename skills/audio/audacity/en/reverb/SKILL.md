---
name: audacity-reverb
title: "Reverb tails and a wet-only return"
description: "Control room decay, preserve the dry attack and mix a separate reverb track."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Reverb", "Wet Only", "Pre-delay (ms)"]
sources:
  - title: "Audacity Manual · Reverb"
    url: "https://manual.audacityteam.org/man/reverb.html"
  - title: "Audacity Manual · Edit Menu"
    url: "https://manual.audacityteam.org/man/edit_menu.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Reverb tails and a wet-only return

A rendered reverb ends at the selection boundary. Include silence after the source for an audible tail.

1. Select the source and following silence, then open `Effect > Delay and Reverb > Reverb`. If needed append silence with `Generate > Silence`.

2. `Room Size (%)` changes the apparent space. `Pre-delay (ms)` separates the first reflection from the attack, up to 200 ms.

3. Increase `Reverberance (%)` for a longer tail. Raise `Damping (%)` to shorten high-frequency decay and darken the reflections.

![Dry attack Direct sound · Pre-delay Reflection starts later · Wet Only Decay into silence](./assets/diagram.svg)

4. Balance `Dry Gain (dB)` against `Wet Gain (dB)`. Their sum can clip even when each signal alone stays below full scale.

5. For separate control duplicate the source with **⌘D** (**Ctrl+D**), apply `Wet Only` to the copy and adjust its track gain alongside the dry original.
