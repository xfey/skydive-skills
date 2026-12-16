---
name: fl-studio-internal-controllers
title: "Formula and Envelope Controllers"
description: "Combine normalized sources mathematically or retrigger modulation from Piano Roll notes."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fruity Formula Controller", "Fruity Envelope Controller", "Articulator"]
sources:
  - title: "Image-Line · Fruity Formula Controller - Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Formula%20Controller.htm"
  - title: "Image-Line · Fruity Envelope Controller - Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Envelope%20Controller.htm"
  - title: "Image-Line · Internal Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_internal.htm"
---

# Formula and Envelope Controllers

1. Load Fruity Formula Controller into a Mixer effect slot (**F9**). Enter `a*b` as a multiplication expression using the two lowercase knob variables and press Enter to compile.

2. Right-click a and b to link separate sources. At a = 0.8 and b = 0.5, the monitor reads 0.4. Output beyond 0–1 is clipped.

3. On the target choose `Link to controller > Internal controller > Formula ctrl - Out`. To blend sources equally, compile `(a+b)/2` instead.

![a × b → Formula output · Keys → Trigger notes · Envelope → Per-note motion](./assets/diagram.svg)

4. For note-triggered movement use `Add > Fruity Envelope Controller`. Choose one of eight articulators, enable its Envelope, draw the contour and enter trigger notes in that Channel’s Piano Roll (**F7**).

5. Link the destination to the matching articulator under Internal controller. Set BASE for offset and ENV for signed depth. Disable unused mappings when Velocity or Keyboard also shapes the output.
