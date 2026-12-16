---
name: unity-play-mode-reload
title: "Play Mode domain and scene reload settings"
description: "Compare startup latency with state isolation when entering Play Mode repeatedly."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Enter Play Mode", "Domain Reload", "Scene Reload", "Editor"]
sources:
  - title: "Unity 6 · Configuring how Unity enters Play mode"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/configurable-enter-play-mode.html"
  - title: "Unity 6 · Editor project settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-EditorManager.html"
---

# Play Mode domain and scene reload settings

**Edit → Project Settings → Editor → Enter Play Mode Settings**

Compare startup latency with state isolation when entering Play Mode repeatedly.

- Open **When entering play mode**. Each choice determines which initialization steps run when the Editor starts playback.

- **Reload Domain and Scene** resets managed state and recreates the scene objects. Use this default to compare startup behavior across repeated runs.

- **Reload Scene Only** rebuilds scene objects while retaining the scripting domain. Static values and registered handlers can persist between sessions.

![Both Full reload · Scene only Keep domain · Domain only Reuse scene](./assets/controls.svg)

- **Reload Domain Only** resets managed state while avoiding a full scene reconstruction. It can shorten entry for scenes with large object hierarchies.

- **Do not reload Domain or Scene** skips both steps. Compare the second run with the first if a counter, event or initialization behaves differently.

- Use **⌘P** (Ctrl+P) to enter and exit. These options govern Editor iteration. Disabling reload does not make Play Mode scene edits permanent.
