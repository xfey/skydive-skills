---
name: fl-studio-event-editor
title: "Pattern events and conversion to clips"
description: "Draw controller events within a pattern and simplify them into a Playlist envelope."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Edit events", "Event Editor", "Turn into automation clip"]
sources:
  - title: "Image-Line · Event Editor"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_eventeditor.htm"
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# Pattern events and conversion to clips

1. Choose the destination pattern and right-click a control > `Edit events`. For VST/AU controls move the parameter and choose `Tools > Last tweaked > Edit events`.

2. Draw (**P**) with the left button for freehand changes or right-drag for straight lines. Paint (**B**) bypasses snap for denser edits.

3. Choose Interpolate (**I**) to connect data with straight segments. Drag Erase across unwanted events and release to remove the marked range.

![Pattern events → Repeated data · Interpolate → Straight segments · Conversion → Editable curve](./assets/diagram.svg)

4. The events follow this pattern wherever its clips repeat. To span several patterns open `Event Editor menu > Edit > Turn into automation clip`.

5. Adjust Sensitivity to trade fewer control points for closer tracking of fast changes. In the Playlist (**F5**) move or extend the resulting envelope independently of the Pattern Clips.
