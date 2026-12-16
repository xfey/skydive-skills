---
name: unreal-engine-control-rig
title: "Control Rig keys, baking and layered tracks"
description: "Edit controls directly in Sequencer or add corrections over animation playback."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Control Rig", "Sequencer", "Backwards Solve"]
sources:
  - title: "Epic Games · Animating with Control Rig in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animating-with-control-rig-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Creating Animation Keyframes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.6"
---

# Control Rig keys, baking and layered tracks

**Sequencer → Skeletal Mesh binding → + Track → Control Rig**

Edit controls directly in Sequencer or add corrections over animation playback.

- Pick a compatible rig class. Expand its track to see controls. Select a viewport control shape to highlight the corresponding channels.

- Move the playhead, transform selected controls in Animation Mode and press **S** to key them. Key the control channels for pose changes and the actor transform for placement.

- To convert existing motion right-click the skeletal mesh binding → **Bake To Control Rig**. The rig needs a working Backwards Solve to recover controls from bone poses.

![Control / Pose · S / Key · Layered / Correction](./assets/controls.svg)

- Set the bake range and key reduction tolerance where available. Higher tolerance removes more keys and can change contact precision.

- For non-destructive edits enable **Control Rig → Layered** on a compatible track. Backwards Solve reads the incoming pose. Adjust layer weight and track order.
