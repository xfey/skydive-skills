---
name: unity-build-profiles
title: "Unity 6 Build Profiles, scene order and overrides"
description: "Separate target configurations, override shared scenes and identify the startup scene for a build."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Build Profiles", "Scene List", "Switch Profile", "Development Build"]
sources:
  - title: "Unity 6 · Create and manage build profiles"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/create-build-profile.html"
  - title: "Unity 6 · Manage scenes in a build"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/build-profile-scene-list.html"
  - title: "Unity 6 · Build Profiles window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/build-profiles-reference.html"
---

# Unity 6 Build Profiles, scene order and overrides

**File → Build Profiles → Add Build Profile**

Separate target configurations, override shared scenes and identify the startup scene for a build.

- Choose a target in Platform Browser. If its module is missing, **Install with Unity Hub** exposes the required platform support.

- Choose **Add Build Profile** and name the asset. **Switch Profile** moves the Active badge and can trigger platform reimport.

- Open **Platforms → Scene List**. Drag scene assets from Project or use **Add Open Scenes**. Drag rows to reorder. The first enabled scene starts at index 0.

![Profile Active target · Scene List First enabled = 0 · Build Player output](./assets/controls.svg)

- Clear a checkbox to exclude a scene while retaining its row. **Remove Selection** removes list entries without deleting assets.

- Enable **Override Global Scene List** on a profile for an independent set. Use **Player Settings Overrides → Customize player settings** for profile-specific application settings.

- On the active profile choose **Build** for output only or **Build And Run** to launch. Keep **Development Build** and profiler options confined to diagnostic profiles.
