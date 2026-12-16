---
name: affinity-designer-dash-patterns
title: "Dash pairs, phase and balanced corners"
description: "Set repeating dash and gap pairs, then fit corners or shift the start manually."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Dash Pattern", "Phase", "Balanced Dash Pattern", "Round Cap"]
sources:
  - title: "Affinity Designer 2 · Dot/dash line styles"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/dot_dash_lines.html"
  - title: "Affinity Designer 2 · Stroke panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/strokePanel.html"
---

# Dash pairs, phase and balanced corners

Set repeating dash and gap pairs, then fit corners or shift the start manually.

1. Select a path and choose **Window > Stroke > Style > Dash Line Style**. The six **Dash** fields alternate painted length and gap. For a uniform repeat try **3, 2, 0, 0, 0, 0**.

2. Use the next pairs for a longer cycle such as **4, 2, 1, 2, 0, 0**. Drag the white dash or black gap strips below the numbers for 0.1 increments.

![Dash pairs, phase and balanced corners · Dash Pattern · Phase · Balanced Dash Pattern](./assets/controls.svg)

3. Choose **Butt Cap** for flat dash ends. **Round Cap** extends each end and turns very short dashes into dots. Increase the gap if the rounded ends meet.

4. Enable **Balanced Dash Pattern** to fit the outline with symmetrical corners. Clear it to start from the path’s first node and adjust **Phase** to slide the pattern along the path.
