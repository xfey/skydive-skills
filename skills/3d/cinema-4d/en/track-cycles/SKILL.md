---
name: cinema-4d-track-cycles
title: "Track extrapolation before and after keys"
description: "Choose whether a completed interval restarts, reverses or accumulates displacement."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Track Properties", "Repeat", "Oscillate", "Offset Repeat"]
sources:
  - title: "Cinema 4D 2026 · Track · Track Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CTBASE-ID_CTRACK_PROPERTIES.html"
  - title: "Cinema 4D 2026 · F-Curves"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/10617.html"
---

# Track extrapolation before and after keys

Choose whether a completed interval restarts, reverses or accumulates displacement.

- Press **⇧F3** and select the parameter track name in the Timeline. Under **Track Properties** set Before and After separately. Constant holds the endpoint, Continue extends its tangent.

- **Repeat** returns to the start value. Match the first and last values to eliminate a jump. Match tangent slopes too for continuous speed.

![Repeat (0 → 10 · 0 → 10) · Oscillate (0 → 10 → 0) · Offset Repeat (0 → 10 → 20)](./assets/controls.svg)

- **Oscillate** mirrors successive passes in time. Flatten the turning tangents for a smooth reversal. **Offset Repeat** adds the end-minus-start difference each pass.

- For keys 2 → 12, the next offset interval runs 12 → 22. Set **Repetitions** to 0 for an unlimited cycle. Check X, Y and Z individually when only one axis should accumulate.
