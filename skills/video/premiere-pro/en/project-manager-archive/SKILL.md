---
name: premiere-pro-project-manager-archive
title: "Consolidate a locked edit with handles for revisions"
description: "Simplify a finishing copy, flatten approved multicam choices and transcode used media with trim handles."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Project Manager", "archive", "transcode", "handles", "Simplify Sequence"]
sources:
  - title: "Simplify sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/simplify-sequence.html"
  - title: "Consolidate and archive Premiere projects | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/create-projects/consolidate-and-archive-projects.html"
  - title: "Object Masking in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/object-masking.html"
  - title: "Replace clips with After Effects compositions in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/replace-clips-with-a-dynamically-linked-after-effects-composition.html"
---

# Consolidate a locked edit with handles for revisions

At 25 fps, 50 extra frames on each side give the finishing editor up to two seconds of trim room per edge.

1. Select the locked sequence and choose **Sequence > Simplify Sequence**. In the dialog, enable **Flatten Multi-Camera clips** only when the angle choices are final.
2. Keep markers used for color notes. Leave **Close vertical gaps on video tracks** off if track numbers carry meaning. Click **Simplify** and compare the copy’s running time with the original.

![Prepare a finishing copy](./assets/handoff.svg)

3. In **File > Project Manager**, select the handoff sequence and any required nested sequences. Choose **Consolidate and Transcode**, **Source > Individual Clips**, and a suitable QuickTime intermediate preset.
4. Enable **Exclude Unused Clips** and set **Include Handles** to **50**. Browse to a new folder, read the **Disk Space** estimate and click **OK**. Handles stop at physical source limits.
5. Open the archived project and try a short roll with **N**. Package linked .aep files and their assets separately. For offline object masks use **Locate** or **Restore all masks** on reopen.

![Retain two seconds on each side](./assets/handles.svg)
