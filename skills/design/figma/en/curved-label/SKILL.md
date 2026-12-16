---
name: figma-curved-label
title: "Text on a path and baseline placement"
description: "Attach editable text to a vector contour and control its position and distance from the original shape."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [text on a path, circular type, baseline, Figma Draw]
sources:
  - title: "Create an orange illustration using transforms, effects, and text on a path"
    url: "https://help.figma.com/hc/en-us/articles/32588834922391-Create-an-orange-illustration-using-transforms-effects-and-text-on-a-path"
  - title: "Explore text properties"
    url: "https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Text on a path and baseline placement

Text on a path uses the selected contour as the baseline and inherits its paints and effects.

- Keep a separate visible shape by duplicating the path with **Cmd+D** (Windows **Ctrl+D**). Use the copy as the text carrier.

- For concentric paths, press **K** to scale the copy, then **V** to return to the Move tool. The radial offset equals half the diameter difference. With both paths selected, search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for **Align horizontal centers** and **Align vertical centers**.

- Choose **Text** (**T**). Hover over the contour until the text-on-path cursor appears, then click and enter text.

![Concentric paths separate the visible contour from the text baseline](./assets/curved-label.svg)

- Adjust **Typography** for weight, size and letter spacing. Review inherited **Fill** and **Effects** on the text layer.

- Drag the text handle along the curve to reposition the run. Recheck placement when a font or string change alters the run length.
