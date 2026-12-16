---
name: libreoffice-draw-gluepoints
title: "Custom gluepoints and exit directions"
description: "Set connector ports and decide how they move on resize."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Gluepoints", "Exit Direction", "Relative Position"]
sources:
  - title: "Using Gluepoints"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/gluepoints.html"
  - title: "Gluepoints Bar"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/02/10030200.html"
---

# Custom gluepoints and exit directions

Choose `Edit > Gluepoints` in Draw or Impress to display the gluepoint tools.

1. Enable **Insert Gluepoint**, select the shape and click at the desired attachment location. Filled shapes accept interior points.

2. Select a point and allow one or more exit directions. Constraining exit to one side directs a connector away from that edge.

![Point · Exit · Resize](./assets/draw-gluepoints.svg)

3. **Gluepoint Relative** keeps the same proportional position as the shape resizes. Turn it off to use an edge or center alignment.

4. Leave point editing and drag a connector endpoint onto the custom point. Its exit settings affect the attached route.
