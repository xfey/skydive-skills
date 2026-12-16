---
name: libreoffice-impress-motion-paths
title: "Motion paths and Morph alternatives"
description: "Move objects along editable paths and distinguish motion from shape interpolation."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Impress", "Motion Paths", "Morph", "Animation"]
sources:
  - title: "Animating Objects in Presentation Slides"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/animated_objects.html"
  - title: "Animation Pane"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/06060000.html"
  - title: "Cross-Fading Two Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/cross_fading.html"
---

# Motion paths and Morph alternatives

Impress 25.x/26.x has no native Morph transition. For a similar move on one slide, select the object and open `View > Animation`.

1. Add an effect in **Motion Paths**. Select a preset or draw a custom curve. The drawn line becomes the trajectory.

2. Select the path overlay to reposition or resize it. Double-click to edit points. Align successive endpoints to avoid a jump.

![Start · Motion path · End](./assets/impress-motion-paths.svg)

3. Set duration and a start relative to the previous effect. To simulate a change of form, fade one object out while another fades in.

4. For intermediate outlines, Draw’s `Shape > Cross-fading` generates static intermediate shapes you can bring into Impress.
