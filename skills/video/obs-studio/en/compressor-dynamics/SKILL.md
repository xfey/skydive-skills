---
name: obs-studio-compressor-dynamics
title: "Compressor threshold and makeup gain"
description: "Calculate steady gain reduction and tune attack and release for changing speech levels."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Compressor", "Ratio", "Output Gain"]
sources:
  - title: "Compressor Filter"
    url: "https://obsproject.com/kb/compressor-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Compressor threshold and makeup gain

Compression reduces excursions above a threshold. The ratio specifies how many input decibels produce one additional output decibel.

1. Open `Filters` from the source menu in `Audio Mixer`. Add `Compressor` and leave `Sidechain/Ducking Source` at `None` so the source controls its own gain.

2. Set `Threshold` near the level where louder phrases need control. For a steady level L above threshold T at `Ratio` R, output is **T + (L−T)/R** before makeup.

3. At −18 dB and 4∶1, a −6 dB input settles near −15 dB. The reduction is 9 dB. A signal below −18 dB sees no steady reduction.

![A 4∶1 compressor maps −6 dB to −15 dB above a −18 dB threshold](./assets/diagram.svg)

4. Shorten `Attack` to catch peaks. Lengthen `Release` if the background swells between syllables. A speech starting point is 6 ms and 100 ms.

5. `Output Gain` lifts the entire result, including quiet passages. A +3 dB boost moves the example to −12 dB and uses 3 dB of headroom.
