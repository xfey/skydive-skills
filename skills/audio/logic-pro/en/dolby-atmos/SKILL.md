---
name: logic-pro-dolby-atmos
title: "Dolby Atmos beds, objects and ADM export"
description: "Route surround beds and independent 3D objects, monitor the render and export a spatial master."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Dolby Atmos", "Spatial Audio", "3D Object Panner", "ADM BWF"]
sources:
  - title: "Apple · Logic Pro · Create a Spatial Audio with Dolby Atmos project"
    url: "https://support.apple.com/guide/logicpro/create-a-spatial-audio-dolby-atmos-project-lgcp47c1ef2c/mac"
  - title: "Apple · Logic Pro · Surround bed and 3D objects"
    url: "https://support.apple.com/guide/logicpro/surround-bed-and-3d-objects-lgcp401a83f1/mac"
  - title: "Apple · Logic Pro · Export a Spatial Audio project to a Dolby Atmos ADM BWF master file"
    url: "https://support.apple.com/guide/logicpro/export-a-spatial-audio-project-dolby-atmos-lgcp258ed132/mac"
---

# Dolby Atmos beds, objects and ADM export

Bed tracks sum to speaker channels. Objects retain separate audio and position metadata for the renderer.

1. Choose `File > Project Settings > Audio > General > Spatial Audio > Dolby Atmos`. Logic selects a 7.1.2 bed and adds the Dolby Atmos plug-in to the master.

2. Keep surround outputs for bed tracks. For an object open the channel strip’s `Output > 3D Object Panner`. Double-click the panner to edit position, elevation and size.

3. Open Dolby Atmos on the master. Select a speaker layout or binaural monitoring for headphones. The object viewer displays positions independently of the monitoring format.

![Bed and object signal paths](./assets/diagram.svg)

4. Inserts before Dolby Atmos process only the bed. Inserts after it affect monitoring and channel-based bounces and are excluded from ADM export.

5. Choose `File > Export > Project as Spatial Audio` and select `Dolby Atmos ADM BWF` for the master. A binaural bounce prints a two-channel headphone render.
