---
name: premiere-pro-auto-reframe-vertical
title: "Reframe a landscape edit to vertical and fix tracking jumps"
description: "Create a 9:16 sequence, preserve existing moves and correct shots where the tracker changes subjects."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Auto Reframe", "9:16", "vertical video", "motion tracking"]
sources:
  - title: "Add Auto Reframe effect to sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-sequence.html"
  - title: "Add Auto Reframe effect to video clips in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-clip.html"
---

# Reframe a landscape edit to vertical and fix tracking jumps

A 1920 × 1080 interview needs a vertical cut. Keep the original sequence and correct each shot in the generated copy.

1. Select the sequence in **Project**. Choose **Sequence > Auto Reframe Sequence**, name the copy and set **Target Aspect Ratio** to vertical **9:16**.
2. Set **Motion Tracking > Slower Motion** for a seated subject. For sports use **Faster Motion**. Check the generated resolution separately if delivery requires 1080 × 1920.

![Motion determines keyframe density](./assets/tracking.svg)

3. Use **Clip Nesting** for existing motion keyframes or speed changes. If dissolves need handles, inspect those joins after nesting or use the non-nested option for simpler edits.
4. In the new sequence select the problem shot and press **Shift+5**. Under **Auto Reframe**, animate **Reframe Offset** just before and after a false pan to keep the speaker centered.
5. For a wholly wrong path enable **Overwrite Generated Path** and rebuild with **Adjust Position**. Reposition titles separately in **Properties** so they clear the vertical edges.

![Bring the face back into the crop](./assets/before-after.png)
