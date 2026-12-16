---
name: unity-multi-scene
title: "Additive scenes, active scene and shared bakes"
description: "Choose the destination for new roots, save individual scenes and distinguish unloading from removal."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Multi-Scene Editing", "Set Active Scene", "Lighting"]
sources:
  - title: "Unity 6 · Set up multiple scenes"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/setupmultiplescenes.html"
  - title: "Unity 6 · Bake data in multiple scenes"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/bakemultiplescenes.html"
---

# Additive scenes, active scene and shared bakes

**Project → Scene asset → Open Scene Additive**

Choose the destination for new roots, save individual scenes and distinguish unloading from removal.

- Right-click a scene asset or drag several into Hierarchy. Each scene has a separate header and dirty marker.

- Open the scene header menu and choose **Set Active Scene**. The bold entry supplies environment settings and the default destination for new roots.

- Drag a root onto another scene header to transfer it. Expand both trees to distinguish moving a root from parenting it under another object.

![Additive Loaded scenes · Active New roots · Bake Shared lighting](./assets/controls.svg)

- Use **Save Scene** on one header or **Save All** for the open set. A transfer changes both the source and destination scenes.

- **Unload Scene** keeps a header for reloading. **Remove Scene** closes the entry and leaves its asset in Project.

- For mutual shadows, load the participating scenes together and use **Window → Rendering → Lighting → Generate Lighting**. Save all affected scenes.
