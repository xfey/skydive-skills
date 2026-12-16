---
name: unity-timeline-bindings
title: "Timeline bindings, Activation and Control tracks"
description: "Separate reusable track timing from scene bindings and distinguish activation from nested playback."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Timeline", "Playable Director", "Activation Track", "Control Track"]
sources:
  - title: "Timeline 1.8 · Create a Timeline asset and Timeline instance"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/wf-create-instance.html"
  - title: "Timeline 1.8 · Activation track properties"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/insp-trk-act.html"
  - title: "Timeline 1.8 · Control clip properties"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/insp-clip-control.html"
---

# Timeline bindings, Activation and Control tracks

**Window → Sequencing → Timeline**

Separate reusable track timing from scene bindings and distinguish activation from nested playback.

- Select a scene GameObject and click **Create**. Saving the Timeline asset creates a Playable Director binding that instance to the asset.

- Use **+ → Animation Track** and drag an Animator onto the track header. Drag a compatible clip onto the track body. Lock Timeline to keep this Director visible.

- Clip timing belongs to the shared asset. Track bindings live on each **Playable Director**. Rebind missing scene references when reusing the same asset.

![Animation Bind Animator · Activation Active interval · Control Nested playback](./assets/controls.svg)

- Bind **Activation Track** to a GameObject. Clips activate it, gaps deactivate it. Select the track and set **Post-playback state → Revert** to restore its initial state on stop.

- Drag another Director or Particle System object onto a **Control Track** to create a Control clip. Inspect **Source Game Object** and the controlled component options.

- Trim the Control clip to limit nested playback. Keep the hosting Director outside its own controlled branch to avoid recursive playback or deactivation.
