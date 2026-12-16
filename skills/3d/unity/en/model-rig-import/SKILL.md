---
name: unity-model-rig-import
title: "FBX scale, rig type and Avatar source"
description: "Resolve source units and root selection before sharing animation between imported models."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Model Importer", "Rig", "Generic", "Humanoid"]
sources:
  - title: "Unity 6 · Rig tab Import Settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/FBXImporter-Rig.html"
  - title: "Unity 6 · Model tab Import Settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/FBXImporter-Model.html"
---

# FBX scale, rig type and Avatar source

**Project → FBX → Inspector → Model**

Resolve source units and root selection before sharing animation between imported models.

- Compare a known dimension with Unity units. **Convert Units** accounts for file units and **Scale Factor** adds a multiplier.

- In **Rig → Animation Type** choose **None** for an unanimated mesh. **Legacy** targets the older Animation component.

- **Generic** preserves arbitrary hierarchies. Choose **Create From This Model** and a **Root node** for separating overall motion from bone movement.

![Model Unit conversion · Generic Root node · Humanoid Bone mapping](./assets/controls.svg)

- **Humanoid** maps a biped to human muscles. Apply and inspect **Configure** for missing required bones before retargeting.

- For an animation-only file exported from the same skeleton use **Avatar Definition → Copy From Other Avatar** and assign **Source**.

- **Optimize Game Objects** hides bone Transforms from the normal hierarchy. Expose attachment paths under **Extra Transforms to Expose** and apply.
