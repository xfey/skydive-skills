---
name: unity-animator-layers
title: "Animator layer weights, Avatar Masks and IK Pass"
description: "Restrict motion to selected bones and distinguish replacement poses from additive deltas."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animator Layers", "Override", "Additive", "Avatar Mask", "IK Pass"]
sources:
  - title: "Unity 6 · Animation Layers"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/AnimationLayers.html"
  - title: "Unity 6 · Avatar Mask window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-AvatarMask.html"
---

# Animator layer weights, Avatar Masks and IK Pass

**Animator → Layers → + → gear**

Restrict motion to selected bones and distinguish replacement poses from additive deltas.

- Add a layer above the base animation and set **Weight**. At zero the new layer contributes nothing. Start at one to inspect its full effect.

- **Override** interpolates from the previous result toward the layer pose on included channels. Weight one replaces those channels.

- **Additive** adds weighted differences from a reference pose. Match animated properties and set the imported clip's additive reference pose to a neutral frame.

![Override Replace pose · Additive Add delta · Mask Upper body](./assets/controls.svg)

- In Project use **Create → Animation → Avatar Mask** (or **Create → Avatar Mask** in ungrouped menus). In Humanoid toggle body regions. For a Transform mask import the skeleton and select paths.

- Assign the asset in layer **Mask**. Exclude root motion when an upper-body layer must leave locomotion intact. Preview with the layer weight slider.

- **IK Pass** enables the layer's Humanoid IK callback stage. It requires supplied IK goals for procedural targeting. Foot IK on a state is a separate control.
