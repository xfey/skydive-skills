---
name: audacity-sample-rates
title: "Track rate, resampling and project rate"
description: "Correct a misdeclared sample clock or convert a track’s sample count while preserving pitch and duration."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Rate", "Resample", "Project Sample Rate"]
sources:
  - title: "Audacity Manual · Audio Track Dropdown Menu"
    url: "https://manual.audacityteam.org/man/audio_track_dropdown_menu.html"
  - title: "Audacity Manual · Tracks Menu"
    url: "https://manual.audacityteam.org/man/tracks_menu.html"
  - title: "Audacity Manual · Audio Settings Preferences"
    url: "https://manual.audacityteam.org/man/audio_settings_preferences.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Track rate, resampling and project rate

Duration equals sample count divided by sample rate. Changing only the denominator changes speed and pitch together.

1. Open the track’s three-dot menu and inspect `Rate`. A one-second 44.1 kHz mono clip has 44,100 samples.

2. Use `Rate` to correct a wrong rate assignment. Reading those same samples at 48 kHz takes 0.91875 s and raises pitch by about 1.47 semitones.

3. For a real conversion select the track and use `Tracks > Resample`. Enter 48000 for a 48 kHz track. The new one-second clip has 48,000 samples at the original pitch.

![Original 44,100 · 1 s · Rate · 48 kHz 44,100 · 0.919 s · Resample · 48 kHz 48,000 · 1 s](./assets/diagram.svg)

4. In `Audio Setup > Audio Settings`, `Project Sample Rate` sets the project clock for mixing tracks at different rates. `Default Sample Rate` initializes new projects.

5. When only the outgoing file needs conversion, set `Sample Rate` in `File > Export Audio`. Upsampling cannot recover frequencies absent in the original.
