---
name: unreal-engine-sequence-curves
title: "Transform keying, interpolation and tangent handles"
description: "Key selected transform channels and shape acceleration between frames."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Auto Key", "Curve Editor", "Tangents"]
sources:
  - title: "Epic Games · Creating Animation Keyframes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Animation Curve Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-curve-editor-in-unreal-engine?application_version=5.6"
---

# Transform keying, interpolation and tangent handles

**Sequencer → actor binding → Transform → add key diamond**

Key selected transform channels and shape acceleration between frames.

- With the actor selected press **S** in Sequencer to key Transform. **⇧W / ⇧E / ⇧R (Shift+W / E / R)** key location, rotation or scale separately.

- Set an initial key before relying on **Auto Key**. Choose Key All, Group or Changed to control how many related channels receive keys.

- Right-click keys → **Interpolation**. Constant holds to the next key, Linear uses a fixed slope and Cubic uses tangents.

![Keys / Time · Linear / Fixed slope · Cubic / Ease](./assets/controls.svg)

- Open **Curve Editor**, select a channel and press **F** to frame selected keys. Horizontal position is time, vertical position is value. Steeper slopes mean faster change.

- **Auto** recalculates tangents, **User** keeps aligned handles and **Break** allows different arrival and departure slopes. Flatten handles to ease into a stop.
