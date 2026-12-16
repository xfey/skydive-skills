---
name: premiere-pro-transition-handles
title: "Video Transitions: Handles, Alignment and Default Duration"
description: "Calculate which extra frames a transition needs and avoid repeated edge frames."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["transition handles", "dissolve", "alignment", "default transition"]
sources:
  - title: "Create video transitions using clip handles in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/video-transitions-using-clip-handles.html"
  - title: "Clip handles settings in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/clip-handles-settings.html"
  - title: "Set and apply default transitions in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/set-and-apply-default-transitions.html"
  - title: "Align and reposition transitions in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/align-transitions.html"
---

# Video Transitions: Handles, Alignment and Default Duration

A two-sided transition overlaps the outgoing and incoming images. Handles are unused frames beyond each visible edit.

1. In **Effects** (**Shift+7**) right-click a video transition > **Set Selected as Default Transition**. Select the edit and press **Cmd+D** (Windows **Ctrl+D**) to apply it.

2. Set **Video Transition Default Duration** in **Premiere > Settings > Timeline** (Windows **Edit > Preferences > Timeline**). Double-click an existing transition to change only that instance.

3. In **Effect Controls** (**Shift+5**) set **Alignment**. A 20-frame **Center at Cut** uses 10 frames before the incoming In and 10 after the outgoing Out.

![Extra frames for a 20-frame transition](./assets/controls.svg)

4. **Start at Cut** needs the entire duration after the outgoing Out. **End at Cut** needs it before the incoming In. Place a single-sided dissolve on an exposed edge to fade to the layer below.

5. Diagonal stripes indicate repeated frames. Shorten or shift the transition, or trim the source edges inward to free more handles.
