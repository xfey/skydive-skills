---
name: kicad-length-tuning
title: "Track length targets and meander handles"
description: "Add length to a point-to-point route and adjust the available tuning envelope."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Length Tuning", "Meander", "Amplitude", "Spacing"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Length tuning"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#length-tuning"
  - title: "KiCad 9.0 · PCB Editor · Editing tuning patterns"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#editing_tuning_patterns"
  - title: "KiCad 9.0 · PCB Editor · Setting target length and skew"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#setting_target_length_and_skew"
---

# Track length targets and meander handles

In **Route** choose **Tune Length of a Single Track** with **7** or **Tune Length of a Differential Pair** with **8**. Hover to see actual and target lengths.

- **Click** the segment and move along it to generate meanders. Paired tuning requires a coupled section. Branches limit the measured path.

- **1 / 2** increase or decrease spacing. **3 / 4** increase or decrease amplitude. Click again to commit an editable pattern.

![Original length · Added length · Pattern limits](./assets/controls.svg)

- **End handles** change the available run. A corner handle changes maximum amplitude. A small box can leave the result below target even at full amplitude.

- **E** edits a local target. An applicable `length` rule takes priority unless overridden. After changing rules use **Edit → Update All Tuning Patterns**.
