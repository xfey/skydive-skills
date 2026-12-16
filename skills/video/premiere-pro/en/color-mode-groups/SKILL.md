---
name: premiere-pro-color-mode-groups
title: "Color Mode: Custom Groups and Shared Operations"
description: "Share color operations across noncontiguous clips and preserve group membership when copying grades."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "27.0"
category: video
lang: en
os: [macos, windows]
tags: ["Color Mode", "Custom Groups", "Clip Grid", "grade management"]
sources:
  - title: "Color Mode in Adobe Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-mode-fundamentals/color-mode-basics.html"
  - title: "Use Custom Groups for color grading in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-mode-fundamentals/using-custom-groups.html"
  - title: "Use the Clip Grid in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-mode-fundamentals/about-the-clip-grid.html"
---

# Color Mode: Custom Groups and Shared Operations

In Premiere 27.0 a group carries shared operations. Clips can belong to overlapping groups while retaining individual adjustments.

1. Open the active sequence in **Color** mode. In **Clip Grid** use **Filter** and **Sort** to gather clips by source media, date or scene metadata.

2. **Cmd-click** (Windows **Ctrl-click**) separate thumbnails or **Shift-click** a range. Locate **Selection** in **Color Controls**.

3. Click **+** inside the selection and add an **Adjust** or **Style** operation. The selection becomes a group. Double-click its name to rename it.

![Overlapping color groups](./assets/controls.svg)

4. Hover over a group operation to see membership badges on thumbnails. A change inside the group affects every member. Use a clip operation outside it for an individual correction.

5. Copy a grade with **Cmd+C** (Windows **Ctrl+C**). Right-click the destination > **Paste Grade to This Clip > Paste to Preserve Group Relationships** to keep shared links.
