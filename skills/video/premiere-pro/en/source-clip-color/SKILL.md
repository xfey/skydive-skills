---
name: premiere-pro-source-clip-color
title: "Correct every use of a camera roll with a source effect"
description: "Apply a camera-wide white balance fix at source level and keep individual exposure trims local."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["source clip", "Lumetri", "white balance", "multicam"]
sources:
  - title: "Apply effects to source clips in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/apply-effects-to-source-clips.html"
  - title: "Create and edit multiple Lumetri Color effects in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "Adjust basic color correction in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/basic-color-correction-options.html"
  - title: "Use track targeting in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
---

# Correct every use of a camera roll with a source effect

One continuous B-camera take appears in twelve cuts across two sequences. All are cool, but only one is underexposed.

1. On a cut from B, target its track and press **F** for **Match Frame**. Identify the original recording in **Project**. For a multicam clip, first open its source sequence and locate the camera recording inside.
2. Press **Shift+7**, search **Lumetri Color** and drag the effect directly onto that Project item. Open **Effect Controls** via **Shift+5** and switch to **Source**.

![Neutralize a cool camera roll](./assets/before-after.png)

3. In **Basic Correction** sample a neutral card and refine **Temperature** and **Tint**. Check another cut from the same take to see the inherited correction.
4. For the dark excerpt select its timeline instance and add a separate Lumetri effect to that clip. Start **Exposure** at **+0.3**. Toggle this instance to compare the local change.
5. If lighting changes halfway through the recording, leave only the constant camera bias on **Source**. Correct the later lighting on the affected edits or a trimmed adjustment layer.

![Source balance and a local exposure trim](./assets/instances.svg)
