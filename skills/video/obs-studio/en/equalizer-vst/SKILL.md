---
name: obs-studio-equalizer-vst
title: "Three-band EQ and VST 2.x effects"
description: "Shape broad frequency ranges or insert a compatible external processor in the source filter chain."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["3-Band Equalizer", "VST 2.x Plug-in", "Open Plug-in Interface"]
sources:
  - title: "Filters Guide"
    url: "https://obsproject.com/kb/filters-guide"
  - title: "Plugins Guide"
    url: "https://obsproject.com/kb/plugins-guide"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
  - title: "OBS Studio · obs-vst · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-vst/data/locale/en-US.ini"
---

# Three-band EQ and VST 2.x effects

The built-in EQ exposes three gain bands. A VST effect can supply adjustable frequencies, bandwidth or other processing through its own editor.

1. Open `Filters` from a source in `Audio Mixer`. Click + and choose `3-Band Equalizer`. Begin with all three controls at 0 dB.

2. Use `Low` for bass weight, `Mid` for the body of speech and `High` for brightness. Start with 2–3 dB changes. Boosting any band consumes peak headroom.

3. For finer control add `VST 2.x Plug-in` and select an installed effect compatible with the OBS process architecture. A VST3-only or Audio Unit installation will not appear in this VST2 list.

![Low, mid and high gains at −3, 0 and +2 dB](./assets/diagram.svg)

4. Use `Open Plug-in Interface` to edit the plug-in. `Close Plug-in Interface` closes its editor while the effect keeps processing. Toggle the filter’s eye to bypass it.

5. Put corrective EQ before compression to change what drives the detector. Place tone shaping after compression for an independent tonal adjustment and keep peak limiting last.
