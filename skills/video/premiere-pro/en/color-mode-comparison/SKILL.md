---
name: premiere-pro-color-mode-comparison
title: "Color Mode: Clip Grid, Comparison View and Reference Markers"
description: "Compare a grade with its original, another clip or a pinned reference frame in Premiere 27.0."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "27.0"
category: video
lang: en
os: [macos, windows]
tags: ["Color Mode", "Clip Grid", "Comparison View", "Color Reference"]
sources:
  - title: "Color Mode in Adobe Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-mode-fundamentals/color-mode-basics.html"
  - title: "Open a sequence in Color mode in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-mode-fundamentals/open-a-sequence-in-color-mode.html"
  - title: "Use Comparison View for color matching in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-mode-fundamentals/about-comparison-view.html"
---

# Color Mode: Clip Grid, Comparison View and Reference Markers

Premiere 27.0 moves Comparison View to **Color** mode. Existing Lumetri Color effects remain editable in **Properties**.

1. Activate a sequence in **Edit** and select **Color** in the application header. Click one thumbnail in **Clip Grid** to make it current.

2. Enable **Comparison View** from the monitor wrench menu. With one clip selected, the original is on the left and the grade on the right. Source effects remain visible in the original.

3. Select multiple grid clips. Choose a secondary clip in **Reference List** on the left. The current clip on the right receives adjustments.

![Reference source for the left half](./assets/controls.svg)

4. Hover over the monitor to expose the split controls. Move the divider across corresponding regions and compare shadow and highlight levels in the scopes.

5. Choose **Markers > Add Color Reference Marker** at a frame. In **Window > Markers** right-click it > **Pin as Comparison**. It remains in the reference list as the current clip changes.
