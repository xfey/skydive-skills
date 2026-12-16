---
name: gimp-brush-dynamics
title: "Dynamics mapping and pressure response"
description: "Connect stylus pressure, speed or fade distance to brush outputs."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Paint Dynamics", "Pressure", "Velocity", "Fade", "Input Devices"]
sources:
  - title: "GIMP 3.0 — Dynamics"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-dynamics.html"
  - title: "GIMP 3.0 — Input Devices"
    url: "https://docs.gimp.org/3.0/en/gimp-prefs-input-devices.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# Dynamics mapping and pressure response

The dynamics matrix connects inputs to outputs. Its curves reshape the response for each connection.

`Windows > Dockable Dialogs > Paint Dynamics`

1. Duplicate a supplied dynamics preset and edit the copy. In the matrix enable pressure for size and test that mapping alone.
2. Select the size output in the editor. Lift the low-pressure part of its curve for a thicker starting stroke.
3. Map velocity to opacity for mouse input, or map Fade to size and set fade length in Tool Options.

![Mapping · Response curve · Pressure stroke](./assets/diagram.svg)

4. Choose the preset in Paintbrush options. In 3.0 turn on **Enable dynamics**. In 2.10 select the dynamics-off preset to bypass mappings.
5. If pressure stays constant, check the stylus under `GIMP > Input Devices` (Windows/Linux `Edit > Input Devices`). Compare a light and heavy stroke at the same speed.
