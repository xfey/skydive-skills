---
name: fl-studio-quantize
title: "Quick Quantize and groove templates"
description: "Snap starts or ends independently and mix template timing and velocity into notes."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Quick quantize", "Groove template", "Start times"]
sources:
  - title: "Image-Line · Piano roll Quantizer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_qnt.htm"
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# Quick Quantize and groove templates

1. In the Piano Roll (**F7**) select notes and set the main Snap interval. `Tools > Quick quantize` (**⌥⌘Q**, **Ctrl+Q**) aligns starts and lengths. No selection applies the tool to the whole score.

2. Use **⇧Q** for `Quick quantize start times` to preserve durations. Choose `Tools > Quantize` (**⌥Q**, **Alt+Q**) for a variable-strength preview.

3. Load a score from the Groove Template folder. Increase Start time toward the template and Sensitivity to include notes farther from the targets.

![Input → Loose starts · Start times → Keep lengths · Full grid → Align both edges](./assets/diagram.svg)

4. `Leave duration` moves the end with the start. `Leave end time` anchors the release. To snap lengths or ending positions choose Quantize duration or Quantize end time.

5. Turn Levels > VEL left to retain played accents, right to borrow template velocities. Click Accept to commit the preview.
