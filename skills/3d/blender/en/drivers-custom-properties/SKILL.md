---
name: blender-drivers-custom-properties
title: "Custom property drivers and expression variables"
description: "Connect one numeric control to multiple properties, remap units and resolve data paths."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Drivers", "Custom Properties", "Scripted Expression", "Single Property"]
sources:
  - title: "Blender 4.5 · Custom Properties"
    url: "https://docs.blender.org/manual/en/4.5/files/custom_properties.html"
  - title: "Blender 4.5 · Usage"
    url: "https://docs.blender.org/manual/en/4.5/animation/drivers/usage.html"
  - title: "Blender 4.5 · Drivers Panel"
    url: "https://docs.blender.org/manual/en/4.5/animation/drivers/drivers_panel.html"
---

# Custom property drivers and expression variables

A driver evaluates a property from its inputs. Animate the source control to keep dependent values synchronized.

- On a control object open **Object Properties → Custom Properties → New**. Edit the property as a float named `amount` with limits **0…1**.

- Right-click its value and choose **Copy as New Driver**. Right-click the destination number and choose **Paste Driver**. For manual setup hover the destination and press **Ctrl+D**.

- In **Edit Driver** use a **Single Property** variable `v`. Select the source object and path `["amount"]`. Use **Copy Data Path** on the source for nested properties.

![Property to rotation](./assets/controls.svg)

- Choose **Scripted Expression**. For a rotation use `v * pi / 2` to map 0…1 to 0…90°. Driver rotations use radians even when fields display degrees.

- For evaluated motion choose **Transform Channel** and specify the space. Open **Drivers Editor** to inspect invalid paths or an F-curve remap. Keep the source independent of driven transforms to avoid dependency cycles.
