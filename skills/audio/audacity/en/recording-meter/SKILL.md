---
name: audacity-recording-meter
title: "Recording meters, headroom and dropout labels"
description: "Monitor input before capture and distinguish overloaded samples from missing audio blocks."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Recording Meter", "Enable Silent Monitoring", "Detect dropouts"]
sources:
  - title: "Audacity Manual · Meter Toolbars"
    url: "https://manual.audacityteam.org/man/meter_toolbar.html"
  - title: "Audacity Manual · Audio Setup Toolbar"
    url: "https://manual.audacityteam.org/man/audio_setup_toolbar.html"
  - title: "Audacity Manual · Recording Preferences"
    url: "https://manual.audacityteam.org/man/recording_preferences.html"
  - title: "Audacity Manual · Audio Settings Preferences"
    url: "https://manual.audacityteam.org/man/audio_settings_preferences.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Recording meters, headroom and dropout labels

An overloaded input clips peaks. A recording dropout loses part of the stream even when the level stays well below zero.

1. In `Audio Setup`, set `Recording Device` and `Recording Channels`. Use one channel for a single mono input or two for an actual left/right pair.

2. Right-click the microphone meter and choose `Enable Silent Monitoring`. This displays incoming peaks without recording or sending the input to speakers.

3. Play the loudest expected input. Aim for peaks around −6 dBFS with the input slider or interface gain. The speaker slider only changes listening volume.

![Input peak −6 dBFS · Overload Flattened peaks · Dropouts Missing interval](./assets/diagram.svg)

4. A red overload indicator points to excessive input. Lower the hardware gain if peaks are already flattened before reaching Audacity.

5. In `Preferences > Recording` (**⌘,** or **Ctrl+P**), enable `Detect dropouts`. Inspect the `Dropouts` labels after stopping. If gaps recur, increase `Audio Setup > Audio Settings > Buffer length`.
