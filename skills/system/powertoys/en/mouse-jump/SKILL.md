---
name: powertoys-mouse-jump
title: "Jump to a point or monitor with Mouse Jump"
description: "Select an exact destination from the preview or center the pointer by keyboard."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse utilities", "Mouse Jump", "Thumbnail size"]
sources:
  - title: "Mouse utilities · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-utilities"
  - title: "MouseJumpProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/MouseJumpProperties.cs"
---

# Jump to a point or monitor with Mouse Jump

Select an exact destination from the preview or center the pointer by keyboard.

1. Turn on **PowerToys Settings > Mouse utilities > Mouse Jump** and press **Win+Shift+D** to show the desktop overview.

2. Click inside a monitor thumbnail at the desired relative position. The pointer lands at the corresponding desktop point.

3. In the WinUI 3 preview, press **1–9** or a matching numpad digit to jump to a numbered display’s center. **P** selects the primary display.

![Open — Win + Shift + D → Click — Exact point → Number key — Monitor center](./assets/diagram.svg)

4. Use **Left/Right** to cycle monitors or **Home/End** for the first or last. Keyboard selection targets a center point.

5. Set **Thumbnail size** to limit the preview, initially 1600 × 1200 px. Under **Appearance**, copy a style to Custom to adjust borders and bezel depth.
