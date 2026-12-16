---
name: after-effects-template-media-overrides
title: "Essential Properties and per-instance media replacement"
description: "Publish media and text controls, override them on nested layers and manage source links with Pull and Push."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Essential Properties", "Media Replacement", "precomp", "MOGRT"]
sources:
  - title: "Create a Motion Graphics template with replaceable media."
    url: "https://helpx.adobe.com/after-effects/desktop/motion-graphics/work-with-motion-graphics-templates/replace-media-motion-graphics-templates.html"
  - title: "Work with Essential Properties"
    url: "https://helpx.adobe.com/after-effects/desktop/motion-graphics/essential-properties/essential-properties.html"
---

# Essential Properties and per-instance media replacement

A nested layer inherits exposed values until an instance overrides them. Animation inside the source remains shared.

1. In `Window > Essential Graphics`, set **Primary** to the source composition. Select the media layer or property to expose in its Timeline.

2. Drag a footage **layer** into the panel for a media replacement thumbnail. Drag a **property** such as **Source Text** separately to publish its value.

![One source composition · Source · Instance A · Instance B](./assets/diagram.svg)

3. Nest the source in another comp and duplicate its layer with **Cmd+D** (Windows **Ctrl+D**). Expand **Essential Properties** on the instance you want to modify.

4. Drag compatible footage from **Project** onto the thumbnail until it outlines in blue. For text, **Control-click** (Windows **right-click**) the exposed property and choose **Edit Value**.

5. **Pull** discards the local override and restores the source. **Push** writes the override back to the source and updates other linked instances. Both actions relink that property.
