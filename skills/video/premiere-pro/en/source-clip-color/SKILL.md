---
name: premiere-pro-source-clip-color
title: "Source Clip Effects: Shared Lumetri and Local Corrections"
description: "Set the processing scope of a color correction at source, timeline clip or adjustment layer level."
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

# Source Clip Effects: Shared Lumetri and Local Corrections

Source effects apply before timeline clip effects and follow the same Project item across sequences.

1. Target the video track and press **F** for **Match Frame**. Locate the original in **Project**. For a multicam edit, open its source sequence to reach the underlying camera clip.

2. Press **Shift+7**, search **Lumetri Color** and drag the effect directly onto that Project item. Open **Effect Controls** via **Shift+5** and switch to **Source**.

![Source white balance before and after correction](./assets/before-after.png)

3. In **Basic Correction** sample a neutral card and refine **Temperature** and **Tint**. Check another cut from the same take to see the inherited correction.

4. For a local change select a timeline instance and add a separate Lumetri effect. Adjust **Exposure** there. Bypassing this instance leaves the shared correction active.

5. For a time range spanning several sources, trim an adjustment layer above those clips. Changes on **Source** instead affect every use of that source, including later insertions.

![Source balance and a local exposure trim](./assets/instances.svg)
