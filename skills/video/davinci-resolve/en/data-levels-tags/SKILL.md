---
name: davinci-resolve-data-levels-tags
title: "Video and Full data levels versus color space tags"
description: "Distinguish source interpretation, monitoring range, encoded levels and color metadata to diagnose contrast shifts."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Data Levels", "Video", "Full", "Gamma Tag", "Deliver"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 220–223, 4050–4051"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=220"
---

# Video and Full data levels versus color space tags

For nominal 10-bit luma, Video uses **64–940** and Full spans **0–1023**. The 8-bit equivalents are **16–235** and **0–255**. Chroma limits differ.

1. In the Media Pool right-click the source → `Clip Attributes > Video > Data Levels`. Use Auto for the normal codec convention. Override only when the source’s actual range differs.

2. Video interpreted as Full raises black and lowers white. Full interpreted as Video expands contrast and can clip extremes. Compare known black and white patches on Waveform.

3. **Shift+9** → `Master Settings > Video Monitoring` configures the external output range. Match the monitor input. This setting is independent of file rendering.

![Nominal 10-bit video luma range inside the full code range](./assets/diagram.svg)

4. On Deliver (**Shift+8**) open `Video > Advanced Settings > Data Levels`. Select Auto or the range required by the receiver. Avoid adding a second range conversion in a grade.

5. `Color Space Tag` and `Gamma Tag` signal primaries and transfer function in supported containers. They do not convert the pixels. Reimport and compare the waveform with matching levels.
