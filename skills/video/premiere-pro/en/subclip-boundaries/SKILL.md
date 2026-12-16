---
name: premiere-pro-subclip-boundaries
title: "Subclips: Source Bounds and Trim Restrictions"
description: "Create reusable source ranges, control available handles and revise a subclip’s media start and end."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["subclip", "source", "trim limits", "handles"]
sources:
  - title: "Create subclips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/create-a-subclip-from-the-project-panel.html"
  - title: "Create subclips from Timeline in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/create-a-subclip-from-the-timeline.html"
  - title: "Adjust media start and end times in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/adjust-media-start-and-end-times-of-subclip.html"
  - title: "Convert subclips to source clips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/convert-subclip-to-master-clip.html"
---

# Subclips: Source Bounds and Trim Restrictions

A subclip is a named Project item referencing an interval of the original media. It creates no new media file.

1. Open the clip in **Source Monitor**. Mark **I / O** with at least one boundary inside the source. Press **Cmd+U** (Windows **Ctrl+U**) for **Clip > Make Subclip**.

2. Name the item. Enable **Restrict Trims To Subclip Boundaries** for hard limits. Clear it to trim beyond the marked interval within the original media.

3. For a timeline range, **Cmd-drag** (Windows **Ctrl-drag**) the trimmed clip into a Project bin or right-click it and choose **Make Subclip**.

![Source handles outside subclip bounds](./assets/controls.svg)

4. Select the subclip in **Project** and choose **Clip > Edit Subclip** to change start and end timecodes. Existing sequence uses limit how far these bounds can move inward.

5. In **Edit Subclip** use **Convert to Master Clip** to remove subclip status. The item continues to reference its media.
